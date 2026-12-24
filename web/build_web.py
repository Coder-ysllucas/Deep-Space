"""Gera web/dist e web/site.zip para o Cloudflare Pages:  python web/build_web.py"""
import json, re, shutil, sys, zipfile
from pathlib import Path

here = Path(__file__).parent
sys.path.insert(0, str(here.parent))
from pentefino.assets import IMAGES
from pentefino.webpage import PAGE

def sub(pattern, new, text):
    text, n = re.subn(pattern, lambda _: new, text, flags=re.S)
    assert n, f"trecho não encontrado: {pattern}"
    return text

page = sub(r"async function api\(url,body\)\{.*?\n\}\n", (here / "web.js").read_text("utf-8"), PAGE)
page = sub(r"const ping=\(\)=>.*?\}\)\)\);\n|const ping=\(\)=>.*?application/json\"\}\)\)\);", "", page)
page = sub(r"Aqui ela fica salva em texto no arquivo \.env, neste computador\.",
           "Aqui ela fica salva apenas neste navegador e passa pelo servidor do site só para consultar o VirusTotal.", page)
page = re.sub(r"(?<=[.] )[^.\"<]*\.env[^\"<]*?computer\.",
              "Here it is stored only in this browser and passes through the site's server just to query VirusTotal.", page)

# privacidade (PT e EN)
TITULO = ("Privacidade", "Privacy")
TEXTOS = [
    ("Sua chave fica salva neste navegador. A cada consulta, ela passa pelo servidor do site (Cloudflare) até o VirusTotal. O código do site não a armazena no servidor.",
     "Your key is saved in this browser. On each query it passes through the site's server (Cloudflare) to VirusTotal. The site's code does not store it on the server."),
    ("A impressão digital (SHA-256) dos arquivos é calculada no seu aparelho e enviada ao VirusTotal. O arquivo só é enviado se você marcar a opção de envio e confirmar.",
     "File fingerprints (SHA-256) are computed on your device and sent to VirusTotal. A file is uploaded only if you turn on uploading and confirm."),
    ("Arquivos, URLs, domínios e IPs enviados ao VirusTotal podem ficar acessíveis a terceiros. Não envie nada pessoal ou confidencial.",
     "Files, URLs, domains and IPs sent to VirusTotal may become accessible to third parties. Do not send anything personal or confidential."),
    ("O navegador também guarda o idioma e a contagem de consultas do dia. A Cloudflare e o Google Fonts recebem dados técnicos do acesso, como o endereço IP. Para apagar o que fica salvo, limpe os dados deste site no navegador.",
     "The browser also keeps your language and today's query count. Cloudflare and Google Fonts receive technical access data, such as your IP address. To erase what is saved, clear this site's data in your browser."),
    ("Em computador compartilhado, limpe os dados do site ao terminar para remover sua chave.",
     "On a shared computer, clear this site's data when you finish to remove your key."),
]
html = f"<p><b>{TITULO[0]}</b></p>" + "".join(f"<p>{pt}</p>" for pt, _ in TEXTOS)
start = page.index('<dialog id="about"')
close = page.index("</ol>", start) + len("</ol>")
page = page[:close] + html + page[close:]
en = "".join(f"{json.dumps(a, ensure_ascii=False)}: {json.dumps(b)}, " for a, b in [TITULO, *TEXTOS])
page = sub(r"const EN=\{", "const EN={" + en, page)


# assinatura digital não existe no navegador: esconde as duas opções só no site
page = page.replace("</style>", ".opts label:has(#sig),.opts label:has(#trust){display:none}</style>", 1)

dist = here / "dist"
shutil.rmtree(dist, ignore_errors=True)
dist.mkdir()
(dist / "index.html").write_text(page, "utf-8")
for route, data in IMAGES.items():
    (dist / route.lstrip("/")).write_bytes(data)
shutil.copy(here / "_worker.js", dist)
(dist / "_routes.json").write_text('{"version":1,"include":["/vt/*"],"exclude":[]}')
with zipfile.ZipFile(here / "site.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in dist.iterdir():
        z.write(f, f.name)
print("pronto:", here / "site.zip")
