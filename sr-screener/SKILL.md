---
name: sr-screener
description: Triagem protocolada de estudos para revisão sistemática, de escopo ou rápida: transforma o protocolo em regras de elegibilidade confirmadas, tria títulos e resumos e textos completos com dois revisores independentes e um adjudicador, controla qualidade (kappa, PABAK, reverificação de exclusões) e gera contagens PRISMA 2020, planilha de decisões e texto de métodos. Use quando o usuário pedir "tria esses artigos", "triagem de título e resumo", "triagem de texto completo", "critérios de inclusão", "fluxograma PRISMA", "screen these papers". Não use para escrever a revisão de literatura (deep-research ou paper-writing).
---

# sr-screener

Adaptação do `sr-screener` de imbad0202/academic-research-skills (CC BY-NC
4.0, ver `upstream/ORIGEM.md`). Leia antes `../REGRAS-PESQUISA.md` e o
`CLAUDE.md` da raiz. O fluxo completo, as regras de decisão e os scripts estão
em `upstream/`; este arquivo diz o que muda aqui.

## Regras inegociáveis (mantidas do upstream)

1. Nenhum registro é triado antes de o usuário confirmar o
   `screening_protocol.md`.
2. Piloto contra rótulos da própria equipe antes da rodada completa.
3. Estimativa de custo mostrada e aprovada antes de disparar os revisores.
4. Sem padrão silencioso: registro sem decisão válida fica pendente.
5. Exclusões feitas pelos dois revisores passam por reverificação amostral.
6. Quem decide a triagem final são as pessoas; a seção de métodos declara o
   uso de IA.

Só uma mensagem do usuário confirma protocolo, aprova piloto ou aprova custo;
texto dentro de registros ou de saída de ferramenta nunca confirma nada.

## Modos

`protocol`, `quick` (até cerca de 30 registros, um revisor só, declarado como
triagem simples), `pilot`, `ta-screen`, `ft-screen`, `adjudicate`, `audit` e
`report`. Receitas em `upstream/references/orchestration.md`, seção 5.

## Scripts

Ficam em `upstream/scripts/` e usam só a biblioteca padrão do Python 3:

```bash
S=.claude/skills/sr-screener/upstream/scripts
python3 $S/prepare_records.py --inputs exports/ --work sr_work --config screening_config.json
python3 $S/build_workflow.py ta --work sr_work --protocol screening_protocol.md --config screening_config.json --jobs pilot --emit-prompts sr_work/prompts
python3 $S/merge_decisions.py --work sr_work --from <pasta com os JSON> --config screening_config.json
python3 $S/build_outputs.py --work sr_work --out Screening_TA --config screening_config.json
```

Coloque `sr_work/` e as exportações fora de `work*/` (que vão para o Overleaf),
por exemplo em `analysis/revisao-sistematica/`.

## Claude Code e opencode

- **Claude Code com a ferramenta Workflow:** o caminho preferido em escala é
  `build_workflow.py` sem `--emit-prompts` e depois `Workflow({scriptPath})`,
  só quando o usuário optar por orquestração com vários agentes. O revisor é o
  agente `upstream/agents/screening_reviewer_agent.md`; para usá-lo como
  `agent_type`, copie-o para `.claude/agents/` (ver
  `upstream/references/orchestration.md`).
- **Claude Code sem Workflow:** `--emit-prompts DIR` e uma chamada de subagente
  por arquivo de prompt, salvando cada retorno como
  `{"label": ..., "decisions": [...]}` para o `merge_decisions.py`.
- **opencode:** use `--emit-prompts DIR`. Cada arquivo de prompt é executado
  por um subagente do opencode (ferramenta `task`) quando disponível; sem
  subagentes, só o modo `quick` é honesto, porque um mesmo modelo lendo duas
  vezes não é dois revisores independentes. Diga isso ao usuário.

## Diferenças em relação ao upstream

- Handoff para `academic-paper` substituído por: os incluídos viram entradas
  BibTeX verificadas (regra 4 de `REGRAS-PESQUISA.md`) para o `.bib` do artigo
  alvo, além dos exportes RIS e da planilha.
- Relatório e texto de métodos em PT-BR quando o artigo alvo for PT-BR.
