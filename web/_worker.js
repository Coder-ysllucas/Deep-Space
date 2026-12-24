// Repassa /vt/* ao VirusTotal com a chave do próprio visitante. Nada é salvo aqui.
const OK = { GET: /^(files\/[a-f0-9]{64}|files\/upload_url|urls\/[\w-]+|domains\/[\w.-]+|ip_addresses\/[0-9a-fA-F.:]+|analyses\/[\w=-]+)$/, POST: /^(files|urls)$/ };
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (!u.pathname.startsWith("/vt/")) return env.ASSETS.fetch(req);
    const path = u.pathname.slice(4);
    if (req.headers.get("Sec-Fetch-Site") !== "same-origin" || !OK[req.method]?.test(path))
      return new Response("proibido", { status: 403 });
    const h = { "x-apikey": req.headers.get("x-apikey") || "" };
    const type = req.headers.get("Content-Type");
    if (type) h["Content-Type"] = type;
    return fetch("https://www.virustotal.com/api/v3/" + path, { method: req.method, headers: h, body: req.body });
  },
};
