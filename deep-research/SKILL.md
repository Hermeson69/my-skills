---
name: deep-research
description: Pesquisa bibliográfica rigorosa para os artigos do repositório (revisão de literatura, verificação de fatos e de fontes, varredura comparativa de artigos, revisão sistemática com PRISMA, orientação socrática para definir a pergunta de pesquisa). Use quando o usuário pedir "pesquisa a literatura sobre", "revisão de literatura", "revisão sistemática", "confere essa afirmação", "verifica essas fontes", "me ajuda a definir a pergunta de pesquisa", "literature review", "systematic review", "fact-check". Não use para escrever o artigo (paper-writing), revisar manuscrito (paper-reviewer) nem triar registros exportados de bases (sr-screener).
---

# deep-research

Adaptação do `deep-research` de imbad0202/academic-research-skills (CC BY-NC
4.0, ver `upstream/ORIGEM.md`). Leia antes `../REGRAS-PESQUISA.md` e o
`CLAUDE.md` da raiz; eles prevalecem sobre `upstream/`.

## Modos

| Modo | Quando | Agentes (em `upstream/agents/`) | Saída |
|---|---|---|---|
| `lit-review` | o tema e a pergunta já existem; precisa da literatura | bibliography, source_verification, synthesis | bibliografia anotada + síntese |
| `fact-check` | conferir afirmações ou números de um texto | source_verification | relatório por afirmação: confirmada, contestada, sem fonte |
| `three-way-scan` | comparar rápido um conjunto de artigos | bibliography, source_verification | quadro WHY/HOW/WHAT + síntese |
| `quick` | panorama curto de um tema | research_question, bibliography, source_verification, report_compiler | resumo de 500 a 1.500 palavras |
| `socratic` | a pergunta de pesquisa ainda não está clara | socratic_mentor, research_question, devils_advocate | resumo do plano de pesquisa |
| `systematic-review` | revisão sistemática com protocolo e PRISMA 2020 | research_question, research_architect, bibliography, source_verification, risk_of_bias, meta_analysis, synthesis, report_compiler, editor_in_chief, devils_advocate | relatório PRISMA |
| `full` | relatório de pesquisa completo | todos os centrais | relatório de 3.000 a 8.000 palavras |

Na dúvida entre `socratic` e `full`, prefira `socratic`. A escolha de fazer ou
não uma revisão sistemática é do usuário: mencione que ela existe quando ele
confirmar a pergunta de pesquisa ou pedir `lit-review`, e não a imponha.

## Como executar

1. Leia o arquivo do agente em `upstream/agents/<agente>.md` antes de assumir o
   papel dele. No Claude Code, agentes independentes (por exemplo, verificação
   de fontes e advogado do diabo) podem rodar como subagentes; no opencode,
   rode-os em sequência na mesma sessão, declarando a troca de papel.
2. Busca: use as ferramentas de busca disponíveis e registre, para cada fonte,
   a consulta, a data e o identificador (DOI, arXiv, OpenReview, URL).
3. Verificação: toda fonte citada é aberta na origem antes de entrar no
   relatório. Fonte que não foi aberta entra marcada como `[NÃO VERIFICADA]`.
   Afirmação que as fontes não sustentam vira `[LACUNA]`, não frase atenuada.
4. Síntese: use `upstream/shared/references/claim_strength_ladder.md` para
   calibrar a força de cada afirmação e não generalize além do conjunto de
   trabalhos efetivamente lido (regra 2 de `REGRAS-PESQUISA.md`).
5. Saída em Markdown no diretório pedido pelo usuário (por padrão
   `analysis/pesquisa/<tema>.md`), com as referências também em BibTeX
   verificado, prontas para entrar no `.bib` do artigo alvo. O estilo de
   referência é o do artigo alvo (`elsarticle-num`, `IEEEtran`, `sbc`), e não
   APA 7.0, que o upstream usa por padrão.

## Diferenças em relação ao upstream

- Sem o roteamento entre skills `ars-*`, sem handoff para `academic-paper` e
  sem os protocolos de comitê de ética com seres humanos e de pacote de
  submissão (não se aplicam aos artigos deste repositório).
- APA 7.0 substituído pelo estilo do artigo alvo; relatório em PT-BR, salvo
  pedido contrário.
- `monitoring_agent` (alertas contínuos) e calibração de estilo foram
  deixados fora do fluxo padrão.
- Modo `review` do upstream foi substituído pela skill `paper-reviewer`.

## Referências úteis em `upstream/`

- `references/mode_selection_guide.md`, `references/socratic_questioning_framework.md`
- `templates/prisma_protocol_template.md`, `templates/prisma_report_template.md`,
  `templates/literature_matrix_template.md`, `templates/evidence_assessment_template.md`
- `examples/systematic_review.md`, `examples/fact_check_mode.md`
