---
name: paper-reviewer
description: Revisão crítica de um artigo do repositório antes da submissão ou depois dos pareceres, por um painel de revisores simulados (adequação ao periódico, metodologia, domínio, perspectiva externa e advogado do diabo) com síntese editorial e roteiro de revisão. Também confere se uma versão revisada atende aos pareceres. Use quando o usuário pedir "revisa o artigo como revisor", "simula a revisão", "o que um revisor criticaria", "confere se atendemos os pareceres", "review my paper", "re-review". Não use para verificar compilação (latex-verify) nem para escrever texto novo (paper-writing).
---

# paper-reviewer

Adaptação do `academic-paper-reviewer` de imbad0202/academic-research-skills
(CC BY-NC 4.0, ver `upstream/ORIGEM.md`). Leia antes `../REGRAS-PESQUISA.md`
e o `CLAUDE.md` da raiz.

## Modos

| Modo | Quando | Agentes (em `upstream/agents/`) |
|---|---|---|
| `full` | revisão completa antes de submeter | field_analyst, eic, methodology_reviewer, domain_reviewer, perspective_reviewer, devils_advocate_reviewer, editorial_synthesizer |
| `quick` | leitura rápida dos problemas principais | field_analyst, eic |
| `methodology-focus` | só desenho experimental, estatística e reprodutibilidade | field_analyst, eic, methodology_reviewer |
| `re-review` | conferir uma versão revisada contra os pareceres | ver `upstream/references/re_review_mode_protocol.md` |
| `guided` | discutir os problemas um a um com o usuário | todos, em diálogo |

## Como executar

1. Identifique o artigo alvo e o veículo pela tabela do `CLAUDE.md` (CEA
   Elsevier, IEEE/ACM UCC, DML-ICC, ENIAC SBC). Leia o `.tex` e a camada de
   texto do PDF (`bin/overleaf text`), não só o fonte.
2. Leia `upstream/agents/<agente>.md` antes de assumir cada papel. No Claude
   Code, os cinco revisores podem rodar como subagentes em paralelo (mostre a
   estimativa de chamadas antes); no opencode, rode-os em sequência.
3. Cada revisor, além dos critérios do upstream
   (`upstream/references/review_criteria_framework.md`,
   `upstream/references/statistical_reporting_standards.md`), confere as
   regras do `CLAUDE.md`: siglas, voz impessoal, travessão, afirmação
   categórica sobre a literatura, número sem artefato, legenda acima de 50
   palavras, fator sem grandeza, metadiscurso, consistência de nome e de
   itálico, chaves citadas contra chaves definidas.
4. Toda crítica aponta o trecho (seção e frase) e diz o que mudaria. Crítica a
   um número só é feita depois de conferir o artefato que o sustenta.
5. Saída: relatório em PT-BR em `analysis/revisao/<artigo>-<data>.md`, com os
   pareceres, a decisão simulada e o roteiro de revisão em ordem de
   prioridade. Não edite o `.tex`; aplicar o roteiro é outra tarefa, que o
   usuário autoriza.

## Diferenças em relação ao upstream

- Sem integração com `academic-paper`, `academic-pipeline` nem
  `tw-hei-intelligence`; sem os contratos de sprint e de proveniência em JSON
  como requisito (ficam em `upstream/shared/contracts/` só como referência).
- Lista de periódicos de `upstream/references/top_journals_by_field.md` é
  orientativa; o veículo é sempre o do artigo alvo.
- O modo `calibration` do upstream fica fora do fluxo padrão.
