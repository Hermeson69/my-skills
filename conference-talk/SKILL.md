---
name: conference-talk
description: Gera a apresentação de conferência a partir de um artigo compilado do repositório, em Beamer (PDF) ou PPTX editável, com notas do apresentador e roteiro de fala cronometrado. Use quando o usuário pedir "faz os slides", "prepara a apresentação do artigo", "apresentação oral", "pôster", "conference talk".
---

# conference-talk

Adaptação do `presenting-conference-talks` de
orchestra-research/AI-research-SKILLs (MIT, ver `upstream/ORIGEM.md`). Leia
antes `../REGRAS-PESQUISA.md` e o `CLAUDE.md` da raiz. Estrutura de slides por
tipo de apresentação, notas do apresentador e paletas estão em
`upstream/UPSTREAM-SKILL.md` e `upstream/references/slide-templates.md`.

## Como executar

1. Confirme com o usuário o evento, o tipo (oral, spotlight, pôster) e o tempo.
2. Extraia o conteúdo do artigo compilado (`bin/overleaf text`) e das tabelas
   e figuras do `.tex`; todo número no slide sai do artigo ou do artefato,
   com o mesmo valor e a mesma convenção decimal da língua da apresentação.
3. Beamer: escreva em `talks/<artigo>/` (fora de `work*/`), compile no
   container do Overleaf pela mesma via do `latex-verify` e confira as páginas
   renderizadas. PPTX: `python-pptx`, instalado em ambiente descartável
   (`uvx` ou venv temporário), nunca no ambiente do projeto.
4. Figuras reaproveitam as do artigo (PNG, TikZ); não gere diagrama por
   serviço de imagem pago.
5. Entregue slides, notas e roteiro com o tempo por slide; o usuário revisa
   antes de qualquer envio.
