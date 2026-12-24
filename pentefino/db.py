"""Cache de resultados, fila de arquivos (retomada), histórico e contador de cota diária."""
from __future__ import annotations

import json
import sqlite3
import time
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS results (
  sha256 TEXT PRIMARY KEY, state TEXT NOT NULL,
  malicious INT, suspicious INT, harmless INT, undetected INT, total INT,
  checked_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS queue (
  path TEXT PRIMARY KEY, root TEXT NOT NULL, size INT, mtime REAL, seen REAL,
  sha256 TEXT, state TEXT NOT NULL DEFAULT 'pending', note TEXT);
CREATE TABLE IF NOT EXISTS usage (day TEXT PRIMARY KEY, count INT NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS history (
  run_ts REAL, root TEXT, path TEXT, sha256 TEXT, malicious INT, verdict TEXT);
"""

# colunas adicionadas depois (bancos antigos recebem via ALTER TABLE)
MIGRATIONS = {"results": [("details", "TEXT")],
              "queue": [("sig_status", "TEXT"), ("sig_signer", "TEXT")]}

_CHANGED = "(queue.size IS NOT excluded.size OR queue.mtime IS NOT excluded.mtime)"
UPSERT = f"""
INSERT INTO queue(path, root, size, mtime, seen) VALUES(?,?,?,?,?)
ON CONFLICT(path) DO UPDATE SET
  state = CASE WHEN {_CHANGED} THEN 'pending' ELSE queue.state END,
  sha256 = CASE WHEN {_CHANGED} THEN NULL ELSE queue.sha256 END,
  sig_status = CASE WHEN {_CHANGED} THEN NULL ELSE queue.sig_status END,
  sig_signer = CASE WHEN {_CHANGED} THEN NULL ELSE queue.sig_signer END,
  size = excluded.size, mtime = excluded.mtime, root = excluded.root, seen = excluded.seen
"""


class Database:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        for table, cols in MIGRATIONS.items():
            have = {r["name"] for r in self.conn.execute(f"PRAGMA table_info({table})")}
            for name, typ in cols:
                if name not in have:
                    self.conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {typ}")
        self.conn.commit()

    # --- fila -----------------------------------------------------------
    def add_files(self, root, entries, seen):
        self.conn.executemany(UPSERT, [(p, root, s, m, seen) for p, s, m in entries])
        self.conn.commit()

    def prune(self, root, seen):
        """Remove da fila arquivos que sumiram da pasta."""
        self.conn.execute("DELETE FROM queue WHERE root=? AND (seen IS NULL OR seen < ?)",
                          (root, seen))
        self.conn.commit()

    def reset_root(self, root):
        self.conn.execute("UPDATE queue SET state='pending', note=NULL WHERE root=?", (root,))
        self.conn.commit()

    def requeue(self, root, include_unknown=False, include_trusted=False):
        """Recoloca na fila erros e arquivos "em análise"; com upload, também os
        desconhecidos e ignorados por tamanho; e, se pedido, os "assinados"."""
        self.conn.execute(
            """UPDATE queue SET state='pending', note=NULL WHERE root=? AND (
                 state='error'
                 OR sha256 IN (SELECT sha256 FROM results WHERE state='analyzing')
                 OR (? AND state='trusted')
                 OR (? AND (state='skipped' OR sha256 IN
                      (SELECT sha256 FROM results WHERE state='unknown'))))""",
            (root, 1 if include_trusted else 0, 1 if include_unknown else 0))
        self.conn.commit()

    def skip_oversized(self, root, limit):
        """Tira da fila, antes do hash, o que passa do limite do VirusTotal."""
        self.conn.execute(
            "UPDATE queue SET state='skipped', note=? WHERE root=? AND size>?",
            (f"maior que {limit // (1024 * 1024)} MB: ignorado", root, limit))
        self.conn.commit()

    def pending(self, root):
        return self.conn.execute(
            "SELECT * FROM queue WHERE root=? AND state='pending' ORDER BY path", (root,)
        ).fetchall()

    def unsigned_candidates(self, root):
        return [r["path"] for r in self.conn.execute(
            "SELECT path FROM queue WHERE root=? AND sig_status IS NULL AND state!='error'", (root,))]

    def set_hash(self, path, sha):
        self.conn.execute("UPDATE queue SET sha256=? WHERE path=?", (sha, path))
        self.conn.commit()

    def set_signature(self, path, status, signer):
        self.conn.execute("UPDATE queue SET sig_status=?, sig_signer=? WHERE path=?",
                          (status, signer, path))
        self.conn.commit()

    def finish(self, path, state, note=None):
        self.conn.execute("UPDATE queue SET state=?, note=? WHERE path=?", (state, note, path))
        self.conn.commit()

    # --- resultados -----------------------------------------------------
    def get_result(self, sha):
        return self.conn.execute("SELECT * FROM results WHERE sha256=?", (sha,)).fetchone()

    def save_result(self, sha, state, stats=None):
        s = stats or {}
        details = json.dumps(s["details"], ensure_ascii=False) if s.get("details") else None
        self.conn.execute(
            "INSERT OR REPLACE INTO results(sha256,state,malicious,suspicious,harmless,"
            "undetected,total,checked_at,details) VALUES(?,?,?,?,?,?,?,?,?)",
            (sha, state, s.get("malicious"), s.get("suspicious"), s.get("harmless"),
             s.get("undetected"), s.get("total"), time.time(), details))
        self.conn.commit()

    def report_rows(self, root, path=None):
        sql = """SELECT q.path, q.size, q.sha256, q.state AS qstate, q.note,
                        q.sig_status, q.sig_signer,
                        r.state AS rstate, r.malicious, r.suspicious, r.total, r.details
                 FROM queue q LEFT JOIN results r ON q.sha256 = r.sha256 WHERE q.root=?"""
        args = [root]
        if path:
            sql += " AND q.path=?"
            args.append(path)
        return self.conn.execute(sql, args).fetchall()

    # --- histórico (comparação entre varreduras) --------------------------
    def save_snapshot(self, root, rows, keep=5):
        ts = time.time()
        self.conn.executemany(
            "INSERT INTO history VALUES(?,?,?,?,?,?)",
            [(ts, root, r["arquivo"], r["sha256"], r["_m"], r["veredito"]) for r in rows])
        self.conn.execute(
            """DELETE FROM history WHERE root=? AND run_ts NOT IN
               (SELECT DISTINCT run_ts FROM history WHERE root=? ORDER BY run_ts DESC LIMIT ?)""",
            (root, root, keep))
        self.conn.commit()
        return ts

    def diff(self, root):
        runs = [r[0] for r in self.conn.execute(
            "SELECT DISTINCT run_ts FROM history WHERE root=? ORDER BY run_ts DESC LIMIT 2", (root,))]
        if len(runs) < 2:
            return None

        def load(ts):
            return {r["path"]: r for r in self.conn.execute(
                "SELECT * FROM history WHERE root=? AND run_ts=?", (root, ts))}
        cur, prev = load(runs[0]), load(runs[1])
        both = [p for p in cur if p in prev]
        return {
            "previous": runs[1], "current": runs[0],
            "new": sorted(p for p in cur if p not in prev),
            "removed": sorted(p for p in prev if p not in cur),
            "changed": sorted(p for p in both if cur[p]["sha256"] and prev[p]["sha256"]
                              and cur[p]["sha256"] != prev[p]["sha256"]),
            "worse": [{"path": p, "before": prev[p]["malicious"] or 0, "after": cur[p]["malicious"] or 0}
                      for p in sorted(both) if cur[p]["sha256"] == prev[p]["sha256"]
                      and (cur[p]["malicious"] or 0) > (prev[p]["malicious"] or 0)],
        }

    # --- cota -----------------------------------------------------------
    @staticmethod
    def _today():
        return datetime.now(timezone.utc).strftime("%Y-%m-%d")  # a cota zera às 00:00 UTC

    def used_today(self):
        row = self.conn.execute("SELECT count FROM usage WHERE day=?", (self._today(),)).fetchone()
        return row["count"] if row else 0

    def bump(self):
        self.conn.execute(
            "INSERT INTO usage(day, count) VALUES(?,1) "
            "ON CONFLICT(day) DO UPDATE SET count = count + 1", (self._today(),))
        self.conn.commit()
