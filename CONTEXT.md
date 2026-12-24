# Contexto do projeto: Pente-fino

## O que é
Ferramenta em Python que verifica arquivos e pastas com a API v3 do VirusTotal (também URLs, domínios e IPs). Tem interface web local e linha de comando. Usada no Windows (`iniciar.bat`; `.exe` via `build_exe.bat`). Idioma da interface, do código e da conversa: português (Brasil). Nome antigo: `vtfolder`.

## Estrutura (`pentefino/`)
- `webapp.py`: servidor local (biblioteca padrão), rotas `/api/*`, seletor de arquivo/pasta (tkinter)
- `webpage.py`: HTML, CSS e JS em uma única string
- `cli.py`: comandos `scan`, `report`, `diff`, `check`, `context-menu`, `web`
- `scanner.py`: listagem, SHA-256, leitura do `.env`
- `client.py`: API do VirusTotal (envio direto até 32 MB, `upload_url` até 650 MB, controle de taxa)
- `engine.py`: cache, consulta por hash e envio opcional
- `db.py`: SQLite (fila, cache, histórico, cota)
- `assets.py`: imagens da interface em base64
- `report.py`, `indicators.py`, `signatures.py`, `paths.py`, `winmenu.py`
- Testes: `tests/test_core.py` (`python -m pytest`)

## Já feito nesta conversa
1. Selecionar um único arquivo (tela e CLI).
2. Arquivos acima de 650 MB são ignorados antes do hash e aparecem como "ignorado".
3. Aba "Chave de API": testa a chave, salva no `.env` e mostra um tutorial.
4. Botão "Sobre" no canto inferior direito.
5. Tabela mostra quais antivírus detectaram e o que detectaram.
6. Visual "Deep Space": a interface inteira virou uma experiência espacial (imagem em camadas em `assets.py`, Terra girando via WebGL, partículas, curiosidades; sem parallax do mouse e sem mapa, a pedido; Lua girando, Sol pulsando, estrelas cintilando (o cintilar das cidades foi removido a pedido); idioma PT (padrão) e EN no canto superior esquerdo, traduções no fim de `webpage.py`. Ferramentas em tela separada (`#app`), aberta por "Explorar"; sem menu no topo, transição de "dobra espacial", texto não selecionável (exceto campos)). Título em inglês, ferramentas em português.
7. Tela das ferramentas com fundo dourado pulsante em chamas (canvas `#fire`, WebGL, em `webpage.py`); "Voltar ao início" faz o efeito reverso (`unwarp`): a luz recolhe ao Sol e as estrelas voltam aos lugares. O logo "DEEP SPACE" não aparece nessa tela (voltar só pelo botão).
8. Barras de rolagem finas nas cores do tema.
9. Curiosidades do universo: 60 itens (PT/EN), seção centralizada com uma animação em canvas por curiosidade (`SCENES`, chave = título em PT) e um botão de dado que sorteia, sem repetir até acabar (`FACTS` em `webpage.py`).

Tudo isso está em `pentefino_deep_space_v18.zip` (extrair por cima da pasta `Virus Analiser`).

10. Animação do astronauta (pé e cabeça) testada e removida: o usuário não gostou. Ele fica parado.

11. Frase da tela inicial: "Nem tudo que chega do espaço é amigo. Verifique antes de abrir." Ícone da aba: Saturno.

12. Janela "Sobre" abria rolada até o fim (foco no botão "Fechar"): corrigido em `webpage.py` (`scrollTop=0`) para as duas versões; o remendo antigo saiu de `build_web.py`.
13. Na versão web, as duas opções de assinatura digital ficam escondidas (CSS injetado por `build_web.py`); no Windows continuam as três opções.

As alterações 12 e 13 estão em `pentefino_web_ajustes.zip` (extrair por cima da pasta `Virus Analiser`).

## Versão web (Cloudflare Pages, plano gratuito)
Publicada com o projeto `deepspace`; o usuário confirmou que funcionou. A versão do Windows continua como estava.

Pasta `web/`:
- `web.js`: substitui o servidor Python no navegador (função `api()`)
- `_worker.js`: repassa `/vt/*` ao VirusTotal, sem salvar nada
- `build_web.py`: gera `web/dist/` e `web/site.zip` a partir de `webpage.py` e `assets.py`; também insere o texto de privacidade (PT/EN)

Como funciona: cada visitante usa a própria chave (salva no navegador); envio de arquivos até 32 MB; arquivos acima de 650 MB ignorados; sem assinatura digital nem comparação com verificações anteriores; a aba precisa ficar aberta; a contagem de cota é por navegador.

Publicar (na pasta `Virus Analiser`):
1. `python web/build_web.py`
2. `npx wrangler pages deploy web/dist --project-name deepspace` (branch de produção: `main`)

Não usar o envio de Worker do painel: ele recusa o `_routes.json` (tem de ser Pages).

O `build_web.py` insere o texto de privacidade no "Sobre". Em 24/12/2026 foi conferido que `web/dist` não leva `.env`, `.db` nem relatórios, e o usuário deu o projeto como pronto.

Falta confirmar: visual no celular.

## Situação
- Versão Windows: 20 testes passando (antes da versão web; não rodados após os ajustes 12 e 13); chave e VirusTotal testados só com simulação.
- Na versão Windows, falta conferir: visual no navegador, seletor de arquivo e uso com chave real.

## Pendências e ideias (não pedidas ainda)
- Ajustes para celular, se necessário.
- Endereço próprio (domínio pago).
- Menu do botão direito também para arquivos (hoje só pastas).
- Com envio ativado, o limite padrão da tela é 32 MB (ajustável até 650).

## Cuidados
- Nunca enviar `.env` (chave), `.venv`, `*.db` nem relatórios.
- O `.env` com a chave foi junto em zips enviados (o primeiro e o de 24/12/2026): trocar a chave, caso ainda não tenha trocado.
- A API gratuita permite 4 requisições/min e 500/dia, sem uso comercial.

## Para continuar em outro chat
Envie este arquivo e o projeto em `.zip` (já com as alterações aplicadas, sem os itens acima) e diga o que quer fazer.
