---
name: rigor-review
description: Auditoria epistêmica de um artigo ou relatório do repositório em seis dimensões (relevância da evidência, possibilidade de refutação, calibração do escopo, coerência do argumento, integridade da exploração, rigor metodológico), com nota de 1 a 5 por dimensão e achados ordenados por gravidade. Use quando o usuário pedir "audita o rigor", "as afirmações estão sustentadas?", "o escopo das conclusões está calibrado?", "rigor review". Para revisão no formato de periódico, use paper-reviewer.
---

# rigor-review

Adaptação do `ara-rigor-reviewer` de orchestra-research/AI-research-SKILLs
(MIT, ver `upstream/ORIGEM.md`). Leia antes `../REGRAS-PESQUISA.md` e o
`CLAUDE.md` da raiz.

O upstream audita um "Agent-Native Research Artifact" (pasta `ara/`). Aqui o
objeto é o `.tex` de um artigo, mais os artefatos de experimento que ele cita.
Use só a rubrica: `upstream/references/review-dimensions.md` (âncoras de nota e
lista de verificações por dimensão) e os passos 4 a 7 de
`upstream/UPSTREAM-SKILL.md`. A camada estrutural do ARA (nível 1) não se
aplica.

## Como executar

1. Monte o inventário de afirmações do artigo: cada frase que declara
   resultado, comparação ou generalização, com seção e número.
2. Para cada afirmação, localize a evidência: tabela ou figura do próprio
   artigo e o artefato de origem (JSON, CSV, relatório) no projeto de
   experimentos. Afirmação sem artefato é achado, não suposição.
3. Pontue as seis dimensões com as âncoras do upstream. Em D3, compare o
   quantificador da frase com o que foi medido (regra 2 de
   `REGRAS-PESQUISA.md`). Em D5, verifique se resultados negativos e
   retratações relevantes ao argumento estão declarados nas limitações.
4. Relatório em PT-BR em `analysis/rigor/<artigo>-<data>.md`: nota por
   dimensão, achados por gravidade com trecho, evidência e correção
   proposta. Não edite o artigo.
