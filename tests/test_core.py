import os
import time

from pentefino.db import Database
from pentefino.engine import process_item
from pentefino.report import build_rows, summarize, write_report
from pentefino.scanner import iter_files, sha256_file


class FakeClient:
    def __init__(self, known):
        self.known, self.calls, self.uploads = known, 0, 0

    def get_file(self, sha):
        self.calls += 1
        return self.known.get(sha)

    def upload_file(self, path):
        self.uploads += 1
        return "id"

    def wait_analysis(self, _):
        return {"malicious": 0, "suspicious": 0, "harmless": 60, "undetected": 10, "total": 70}


def make_tree(tmp_path):
    (tmp_path / "a.txt").write_text("aaa")
    (tmp_path / "b.exe").write_text("bbb")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "c.txt").write_text("aaa")  # mesmo conteúdo de a.txt
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "x").write_text("x")


def test_iter_files_filters(tmp_path):
    make_tree(tmp_path)
    names = {os.path.basename(p) for p, *_ in iter_files(tmp_path, ["txt"], [".git"])}
    assert names == {"a.txt", "c.txt"}


def test_flow_cache_and_resume(tmp_path):
    make_tree(tmp_path)
    db = Database(str(tmp_path / "t.db"))
    root = str(tmp_path)
    db.add_files(root, list(iter_files(root, None, [".git", "*.db"])), time.time())
    for item in db.pending(root):
        db.set_hash(item["path"], sha256_file(item["path"]))

    bad_sha = sha256_file(tmp_path / "b.exe")
    client = FakeClient({bad_sha: {"malicious": 9, "suspicious": 0, "harmless": 50,
                                   "undetected": 11, "total": 70}})
    for item in db.pending(root):
        process_item(item, db, client, upload=False, max_age_days=7)

    # a.txt e c.txt têm o mesmo hash: só 1 consulta para os dois
    assert client.calls == 2
    assert db.pending(root) == []

    rows = build_rows(db.report_rows(root))
    assert rows[0]["veredito"] == "malicioso" and rows[0]["deteccoes"] == "9/70"
    assert summarize(rows)["desconhecido"] == 2


def test_upload_requeues_unknown(tmp_path):
    make_tree(tmp_path)
    db = Database(str(tmp_path / "t.db"))
    root = str(tmp_path)
    db.add_files(root, list(iter_files(root, ["exe"], [".git"])), time.time())
    item = db.pending(root)[0]
    db.set_hash(item["path"], sha256_file(item["path"]))
    process_item(db.pending(root)[0], db, FakeClient({}), upload=False, max_age_days=7)
    assert db.pending(root) == []

    db.requeue(root, include_unknown=True)  # agora com --upload
    client = FakeClient({})
    process_item(db.pending(root)[0], db, client, upload=True, max_age_days=7)
    assert client.uploads == 1
    assert build_rows(db.report_rows(root))[0]["veredito"] == "limpo"


def test_changed_file_is_requeued(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("1")
    db = Database(str(tmp_path / "t.db"))
    root = str(tmp_path)
    db.add_files(root, list(iter_files(root, None, ["*.db"])), 1.0)
    db.finish(str(f), "done")
    f.write_text("conteudo maior")
    db.add_files(root, list(iter_files(root, None, ["*.db"])), 2.0)
    assert len(db.pending(root)) == 1


def test_report_formats(tmp_path):
    make_tree(tmp_path)
    db = Database(str(tmp_path / "t.db"))
    root = str(tmp_path)
    db.add_files(root, list(iter_files(root, None, [".git", "*.db"])), time.time())
    rows = build_rows(db.report_rows(root))
    for name in ("r.html", "r.csv", "r.json"):
        write_report(rows, tmp_path / name)
        assert (tmp_path / name).stat().st_size > 0


def test_web_job_with_fake_client(tmp_path, monkeypatch):
    from pentefino import webapp
    make_tree(tmp_path)
    monkeypatch.setattr(webapp, "VTClient", lambda *a, **k: FakeClient({}))
    job = webapp.Job(str(tmp_path / "w.db"))
    job._run(str(tmp_path), ["txt", "exe"], "k")
    s = job.snapshot()
    assert s["state"] == "done" and s["total"] == 3
    rows = build_rows(Database(str(tmp_path / "w.db")).report_rows(str(tmp_path)))
    assert len(rows) == 3


def test_web_job_upload_and_size_limit(tmp_path, monkeypatch):
    from pentefino import webapp
    (tmp_path / "pequeno.txt").write_text("x" * 10)
    (tmp_path / "grande.txt").write_text("y" * 3000)
    fake = FakeClient({})
    monkeypatch.setattr(webapp, "VTClient", lambda *a, **k: fake)
    db_path = str(tmp_path / "u.db")
    job = webapp.Job(db_path)
    job._run(str(tmp_path), ["txt"], "k", upload=True, upload_max=1024)
    assert fake.uploads == 1  # só o pequeno; o grande passou do limite
    rows = {r["arquivo"].split(os.sep)[-1]: r for r in
            build_rows(Database(db_path).report_rows(str(tmp_path)))}
    assert rows["pequeno.txt"]["veredito"] == "limpo"
    assert rows["grande.txt"]["veredito"] == "ignorado"


def test_hash_only_then_upload_skips_second_lookup(tmp_path, monkeypatch):
    from pentefino import webapp
    (tmp_path / "a.txt").write_text("conteudo unico 123")
    fake = FakeClient({})
    monkeypatch.setattr(webapp, "VTClient", lambda *a, **k: fake)
    job = webapp.Job(str(tmp_path / "u.db"))
    job._run(str(tmp_path), ["txt"], "k")                 # só hash
    assert fake.calls == 1 and fake.uploads == 0
    job._run(str(tmp_path), ["txt"], "k", upload=True)    # agora com envio
    assert fake.calls == 1 and fake.uploads == 1          # sem nova consulta


def test_pick_folder_fallback(monkeypatch):
    from pentefino import webapp
    monkeypatch.setattr(webapp.subprocess, "run",
                        lambda *a, **k: type("R", (), {"returncode": 1, "stdout": b""})())
    path, err = webapp.pick_path()
    assert path is None and "manualmente" in err


# ---------------------------------------------------------------- novidades
def test_signature_helpers(monkeypatch):
    from pentefino import signatures as sg
    assert sg.common_name('CN=Valve, O=Valve, L=Bellevue') == "Valve"
    assert sg.common_name('CN="Foo, Inc.", O=Foo') == "Foo, Inc."
    assert sg.is_trusted("valve", ["Valve"]) and not sg.is_trusted("Valve Evil", ["Valve"])
    assert not sg.is_trusted("", ["Valve"])

    class P:
        stdout = ('\ufeff[{"path":"a.exe","status":"Valid","signer":"CN=Valve, O=Valve"},'
                  '{"path":"b.dll","status":"NotSigned","signer":""}]').encode()
    monkeypatch.setattr(sg.subprocess, "run", lambda *a, **k: P())
    res = sg.check_signatures(["a.exe", "b.dll"])
    assert res["a.exe"] == {"status": "Valid", "signer": "Valve"}
    assert res["b.dll"]["status"] == "NotSigned"


def test_job_signatures_skip_trusted_and_priority(tmp_path, monkeypatch):
    from pentefino import signatures as sg, webapp
    (tmp_path / "confiavel.exe").write_text("1")
    (tmp_path / "estranho.dll").write_text("2")
    (tmp_path / "leia.txt").write_text("3")
    monkeypatch.setattr(sg, "is_supported", lambda: True)
    monkeypatch.setattr(sg, "check_signatures", lambda paths, batch=40: {
        p: ({"status": "Valid", "signer": "Valve"} if p.endswith("confiavel.exe")
            else {"status": "HashMismatch", "signer": "Fake"}) for p in paths})
    fake = FakeClient({})
    monkeypatch.setattr(webapp, "VTClient", lambda *a, **k: fake)
    db_path = str(tmp_path / "s.db")
    webapp.Job(db_path)._run(str(tmp_path), ["exe", "dll", "txt"], "k",
                              signatures_on=True, skip_trusted=True)
    assert fake.calls == 2  # o .exe da Valve foi dispensado
    rows = {os.path.basename(r["arquivo"]): r for r in
            build_rows(Database(db_path).report_rows(str(tmp_path)))}
    assert rows["confiavel.exe"]["veredito"] == "assinado"
    assert rows["estranho.dll"]["veredito"] == "suspeito"  # assinatura adulterada
    assert "adulterada" in rows["estranho.dll"]["observacao"]


def test_old_database_is_migrated(tmp_path):
    import sqlite3
    path = str(tmp_path / "old.db")
    c = sqlite3.connect(path)
    c.executescript("""CREATE TABLE results (sha256 TEXT PRIMARY KEY, state TEXT NOT NULL,
        malicious INT, suspicious INT, harmless INT, undetected INT, total INT, checked_at REAL NOT NULL);
        CREATE TABLE queue (path TEXT PRIMARY KEY, root TEXT NOT NULL, size INT, mtime REAL, seen REAL,
        sha256 TEXT, state TEXT NOT NULL DEFAULT 'pending', note TEXT);""")
    c.commit(); c.close()
    db = Database(path)
    db.save_result("abc", "found", {"malicious": 1, "total": 5,
                                    "details": {"engines": [{"e": "X", "c": "malicious", "r": "T"}]}})
    assert "engines" in db.get_result("abc")["details"]


def test_diff_between_runs(tmp_path):
    db = Database(str(tmp_path / "d.db"))

    def snap(items):
        db.save_snapshot("/r", [{"arquivo": p, "sha256": s, "_m": m, "veredito": "x"} for p, s, m in items])
        time.sleep(0.01)
    assert db.diff("/r") is None
    snap([("a", "h1", 0), ("b", "h2", 0), ("c", "h3", 1)])
    snap([("a", "h1", 0), ("b", "h9", 0), ("c", "h3", 5), ("d", "h4", 0)])
    d = db.diff("/r")
    assert d["new"] == ["d"] and d["changed"] == ["b"] and d["removed"] == []
    assert d["worse"] == [{"path": "c", "before": 1, "after": 5}]


def test_indicators_and_details():
    from pentefino.client import summarize
    from pentefino.indicators import classify, vt_link
    assert classify("8.8.8.8") == ("ip", "8.8.8.8")
    assert classify("Example.COM.") == ("domain", "example.com")
    assert classify("example.com/x") == ("url", "http://example.com/x")
    assert classify("https://a.b/c")[0] == "url"
    try:
        classify("isso nao e alvo")
        assert False
    except ValueError:
        pass
    assert vt_link("domain", "a.com").endswith("/domain/a.com")
    s = summarize({"malicious": 2, "harmless": 3}, {"last_analysis_results": {
        "AvA": {"category": "malicious", "result": "Trojan.X"}, "AvB": {"category": "harmless", "result": None}},
        "popular_threat_classification": {"suggested_threat_label": "trojan.x/gen"}})
    assert s["details"]["engines"] == [{"e": "AvA", "c": "malicious", "r": "Trojan.X"}]
    assert s["details"]["label"] == "trojan.x/gen"


def test_menu_command_and_paths(monkeypatch, tmp_path):
    from pentefino import paths, winmenu
    assert winmenu.build_command().endswith('-m pentefino web --path "%V"')
    monkeypatch.setenv("PENTEFINO_HOME", str(tmp_path / "home"))
    assert paths.home_dir().is_dir()


def test_legacy_names_still_work(monkeypatch, tmp_path):
    from pentefino import paths
    home = tmp_path / "h"
    home.mkdir()
    monkeypatch.delenv("PENTEFINO_HOME", raising=False)
    monkeypatch.setenv("VTFOLDER_HOME", str(home))  # variável do nome antigo
    assert paths.home_dir() == home
    (home / "vtfolder.db").write_text("dados antigos")
    db = paths.default_db()  # renomeia o banco antigo e mantém o histórico
    assert db.endswith("pentefino.db") and (home / "pentefino.db").read_text() == "dados antigos"
    assert not (home / "vtfolder.db").exists()


def test_powershell_path_as_object_and_failure_is_not_fatal(tmp_path, monkeypatch):
    from pentefino import signatures as sg, webapp

    class P:  # formato do PowerShell 5: o caminho vem como objeto
        stdout = ('[{"path":{"value":"a.exe","PSPath":"x","ReadCount":1},"status":"Valid",'
                  '"signer":"CN=Valve, O=Valve"}]').encode()
    monkeypatch.setattr(sg.subprocess, "run", lambda *a, **k: P())
    assert sg.check_signatures(["a.exe"])["a.exe"]["signer"] == "Valve"

    (tmp_path / "x.exe").write_text("1")
    monkeypatch.setattr(sg, "is_supported", lambda: True)
    monkeypatch.setattr(sg, "check_signatures", lambda *a, **k: (_ for _ in ()).throw(TypeError("boom")))
    fake = FakeClient({})
    monkeypatch.setattr(webapp, "VTClient", lambda *a, **k: fake)
    job = webapp.Job(str(tmp_path / "e.db"))
    job._run(str(tmp_path), ["exe"], "k", signatures_on=True)
    assert job.snapshot()["state"] == "done" and fake.calls == 1


def test_single_file_ignores_filters(tmp_path):
    make_tree(tmp_path)
    one = tmp_path / "a.txt"
    assert [p for p, *_ in iter_files(str(one), ["exe"], ["*.txt"])] == [str(one)]


def test_skip_oversized_never_hashed(tmp_path):
    make_tree(tmp_path)
    (tmp_path / "big.bin").write_text("x" * 100)
    db = Database(str(tmp_path / "t.db"))
    root = str(tmp_path)
    db.add_files(root, list(iter_files(root, None, [".git", "*.db"])), time.time())
    db.skip_oversized(root, 50)
    assert "big.bin" not in {os.path.basename(i["path"]) for i in db.pending(root)}
    verdicts = {os.path.basename(r["arquivo"]): r["veredito"] for r in build_rows(db.report_rows(root))}
    assert verdicts["big.bin"] == "ignorado"


def test_save_api_key_keeps_other_lines(tmp_path, monkeypatch):
    from pentefino import webapp
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PENTEFINO_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("VT_API_KEY", "")
    (tmp_path / "home").mkdir()
    env = tmp_path / "home" / ".env"
    env.write_text("OUTRA=1\nVT_API_KEY=velha\n")
    webapp.save_api_key("nova")
    assert env.read_text().splitlines() == ["OUTRA=1", "VT_API_KEY=nova"]
