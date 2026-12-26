---
name: paper-writing
description: Orientação para escrever ou reestruturar artigos científicos do repositório (aprendizado de máquina aplicado e medição de sistemas), com modelos de seção, padrões de escrita, listas de verificação de submissão, o que revisores procuram e um fluxo obrigatório de verificação de citações. Use quando o usuário pedir "escreve a seção", "reestrutura a introdução", "como organizar o artigo", "prepara para submissão", "camera-ready", "adiciona citação para", "busca referência sobre". Não use para compilar ou verificar o PDF (latex-verify) nem para operar o Overleaf (overleaf-project).
---

# paper-writing

Adaptação de `ml-paper-writing` e `systems-paper-writing` de
orchestra-research/AI-research-SKILLs (MIT, ver `upstream/ORIGEM.md`). Leia
antes `../REGRAS-PESQUISA.md` e o `CLAUDE.md` da raiz; eles prevalecem.

## Qual referência usar

| Artigo | Tipo | Referências |
|---|---|---|
| CEA (Elsevier) e ENIAC (SBC) | ML aplicado | `upstream/ml/references/writing-guide.md`, `checklists.md`, `reviewer-guidelines.md` |
| UCC e DML-ICC (IEEE/ACM) | medição de sistemas | `upstream/systems/references/section-blueprints.md`, `writing-patterns.md`, `checklist.md`, `reviewer-guidelines.md` |

Os modelos LaTeX de NeurIPS, ICML, OSDI e afins não foram importados: o modelo
é sempre o do projeto Overleaf do artigo alvo.

## Citações (obrigatório)

Siga `upstream/ml/references/citation-workflow.md` com estas restrições:

1. Nunca escreva BibTeX de memória. Busque (Crossref, Semantic Scholar, arXiv,
   OpenReview, página da editora), confirme que o trabalho existe e que diz o
   que a frase atribui a ele, e só então gere a entrada.
2. O que não puder ser confirmado entra como `\cite{PENDENTE_<chave>}` e é
   listado ao usuário; nunca como entrada plausível.
3. Depois de mexer no `.bib`, rode o cruzamento de chaves citadas contra
   definidas do `CLAUDE.md` e confira a lista de referências renderizada.

## Como escrever

- Peça ou leia a tese do artigo antes de redigir: qual é a contribuição e qual
  evidência a sustenta. Não invente enquadramento; quando houver mais de uma
  leitura possível, pergunte.
- O upstream recomenda entregar rascunho completo sem pedir aprovação a cada
  seção. **Aqui não**: edite só a seção pedida, por substituição mínima, e não
  reescreva parágrafo do usuário que está fora da tarefa.
- Escreva na língua do artigo alvo e com as convenções do `CLAUDE.md`. Os
  exemplos do upstream usam primeira pessoa ("we"); converta para voz
  impessoal.
- Termine com `latex-verify` (build, lint, páginas) e as varreduras de prosa
  do `CLAUDE.md`.
