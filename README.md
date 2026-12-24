# Deep-Space

Escaneie **pastas inteiras** no [VirusTotal](https://www.virustotal.com), pela linha de comando ou por uma interface web local, respeitando os limites da API gratuita (4 requisições/min, 500/dia).

<!-- Adicione prints em docs/ e descomente:
![Interface](docs/interface.png)
![Relatório](docs/relatorio.png)
-->

## O que ele faz

- Calcula o **SHA-256 localmente** e consulta o VirusTotal **só pelo hash**: nada é enviado por padrão.
- Fila com controle de taxa, **cache em SQLite** e **retomada** (se a cota acabar ou você parar, rode de novo para continuar).
- **Detalhes por arquivo**: quais antivírus detectaram e com qual nome de ameaça (sem gastar cota extra).
- **Assinatura digital** dos executáveis (Windows): detecta arquivos adulterados depois de assinados e pode **pular** arquivos assinados por editoras conhecidas, economizando cota.
- **Prioridade na fila**: executáveis e scripts primeiro, e entre eles os sem assinatura válida.
- **Comparação com a varredura anterior**: arquivos novos, alterados, removidos e que ganharam detecções.
- **Upload opcional** de arquivos desconhecidos (com confirmação e limite de tamanho).
- Verificação de **URLs, domínios e IPs**.
- Relatórios em HTML, CSV e JSON.

## Instalação

```bash
git clone https://github.com/SEU_USUARIO/pentefino && cd pentefino
pip install -e .
cp .env.example .env   # coloque sua chave de API no .env
```

Chave de API: <https://www.virustotal.com/gui/my-apikey>. No Windows, o `iniciar.bat` faz tudo isso e abre a interface com dois cliques.

O `.env` e o banco `pentefino.db` ficam na pasta do projeto (ou em `%APPDATA%\pentefino` no `.exe`). Dá para mudar com a variável `PENTEFINO_HOME`.

## Interface web

```bash
pentefino web
```

Escolha a pasta (botão **Escolher pasta…**), marque os tipos de arquivo e as opções, e acompanhe o progresso. Clique em uma linha para ver as engines que detectaram, a ameaça sugerida e a assinatura. A cota do dia aparece no topo e o navegador avisa quando o escaneamento termina. A aba **URLs, domínios e IPs** consulta esses alvos.

Roda **só na sua máquina** (127.0.0.1); a chave de API nunca vai para o navegador.

### Menu do botão direito (Windows)

```bash
pentefino context-menu install     # para remover: uninstall
```

Depois é só clicar com o botão direito em qualquer pasta e escolher **Escanear com Pente-fino** (no Windows 11: *Mostrar mais opções*).

### Executável (.exe)

Rode `build_exe.bat` para gerar `dist\pentefino.exe`, sem precisar do Python. Ao publicar uma tag (`git tag v0.2.0 && git push --tags`), o GitHub Actions gera o `.exe` e o anexa à Release automaticamente.

## Linha de comando

```bash
pentefino scan ~/Downloads --dry-run                 # estima tempo e cota
pentefino scan ~/Downloads --signatures --skip-trusted
pentefino scan ~/Downloads --ext exe dll --upload    # envia desconhecidos (pede confirmação)
pentefino diff ~/Downloads                           # o que mudou desde a última varredura
pentefino report ~/Downloads -o relatorio.csv        # regera o relatório
pentefino check example.com https://site.xyz/a.exe 8.8.8.8
```

Opções úteis do `scan`: `--ignore '*.log'`, `--max-size 100`, `--max-age 7`, `--threshold 3`, `--rescan`, `--fail-on-malicious`.

Para confiar em outras editoras além das padrão, crie `trusted_publishers.txt` na pasta de dados (um nome por linha, igual ao campo CN do certificado).

## Veredito

| Veredito | Significado |
|---|---|
| malicioso | detecções ≥ `--threshold` (padrão 3) |
| suspeito | algumas detecções, ou assinatura digital adulterada |
| limpo | nenhuma detecção |
| assinado | assinatura válida de editora conhecida (não consultado, com `--skip-trusted`) |
| desconhecido | o VirusTotal não conhece o hash (use `--upload` para analisar) |
| em análise | enviado, mas a análise não terminou; rode de novo mais tarde |
| erro / ignorado / pendente | falha de leitura ou rede / acima do limite de envio / ainda na fila |

Poucas detecções (1 ou 2 entre ~70 engines) costumam ser falsos positivos. Uma assinatura válida não garante que o arquivo é seguro (certificados podem ser roubados), por isso `--skip-trusted` é opcional.

## Use no GitHub Actions

Escaneie os artefatos de build e falhe o job se algo for malicioso:

```yaml
- uses: SEU_USUARIO/pentefino@main
  with:
    path: dist
    api-key: ${{ secrets.VT_API_KEY }}
    extensions: "exe dll msi"
```

O relatório HTML vira artefato do job e o resumo aparece na página da execução. Lembre da cota gratuita: use em projetos com poucos artefatos.

## Privacidade e termos

- **O padrão não envia arquivos.** Com upload, o arquivo fica acessível a terceiros no VirusTotal. Nunca envie documentos pessoais ou confidenciais.
- A API gratuita é **só para uso não comercial**, e criar várias contas para multiplicar a cota é proibido.
- Nunca suba o `.env` para o GitHub (já está no `.gitignore`).

## Testes

```bash
pip install pytest && pytest
```

## Licença

MIT. Edite o nome em `LICENSE`.
