# Jiselle Martins — Currículo online

Site estático (GitHub Pages) em **PT-BR** (`/`) e **EN** (`/en/`).

## Como editar
1. Altere textos, links e datas em `content.py`.
2. Rode `python3 build.py` para regenerar `index.html`, `en/index.html`, `sitemap.xml` e `robots.txt`.
3. Faça commit e push — o GitHub Pages publica automaticamente.

O visual fica em `assets/style.css` e o comportamento em `assets/main.js`.

## Gerar o PDF do CV
No site, clique em **Baixar CV (PDF)** e escolha "Salvar como PDF" na janela de impressão
(há um CSS de impressão que gera um CV limpo, em uma ou duas páginas).

## URL
Se o repositório for renomeado para `jisellevms.github.io`, atualize `BASE_URL` em `content.py` e rode o build.
