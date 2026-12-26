---
name: varredura-artigo
description: Varredura completa de um artigo do repositório, do resumo à conclusão, com as regras do feedback-review aplicadas seção por seção, correção automática no fonte, revisão da correção e verificação final do PDF. Use quando o usuário pedir "varre o artigo", "revisa o artigo inteiro", "passa a skill em todas as seções", "deixa o artigo pronto para submeter", "/varredura-artigo". Para um parágrafo ou uma seção, use feedback-review direto.
---

# varredura-artigo

Orquestra a skill `feedback-review` sobre o artigo inteiro. Não tem regra
própria: o critério é o catálogo `../feedback-review/regras.md`, e o que esta
skill acrescenta é a ordem, a cobertura e a verificação final. Leia antes
`../REGRAS-PESQUISA.md`, o `CLAUDE.md` da raiz e o `SKILL.md` do
`feedback-review`.

## Passos

1. **Alvo e base.** Artigo, workdir, arquivo principal, bibliografia, língua e
   limite de páginas pela tabela do `CLAUDE.md`. Backup local da cópia, `pull`
   num diretório temporário e diff contra o backup (skill `overleaf-project`).
   Diferença é edição do usuário: a versão remota vira a base, e a varredura
   segue sobre ela.
2. **Mapa.** Rode o script, que passa o verificador no documento inteiro e em
   cada seção:

   ```bash
   python3 .claude/skills/varredura-artigo/sweep.py <workdir>/<main>.tex \
       --lang pt --bib <workdir>/<bib> \
       --out analysis/revisao/<artigo>-varredura-<data>.md
   ```

   A tabela diz onde estão os candidatos; cada linha ainda é candidata.
3. **Peças lidas isoladas primeiro.** Resumo, destaques e resumo gráfico, cada
   frase lida sozinha (C10, D04, D07, C09), porque são o que o editor e o
   revisor leem antes de tudo.
4. **Seção por seção, na ordem do texto.** Para cada seção, o fluxo Revisar
   do `feedback-review`: candidatos do mapa conferidos no texto, passada de
   leitura como leitor de fora e correção no fonte (passo 5 daquele fluxo).
   Ordem das regras dentro da seção: A e B, depois C, D e E. Termo e símbolo
   explicados numa seção não são explicados de novo nas seguintes (D06).
5. **Coerência entre seções**, que nenhuma seção isolada mostra:
   - cada pergunta da introdução tem método e resposta rotulada (A13);
   - cada experimento citado em Resultados, Discussão e Limitações tem
     método (A10);
   - cada número que aparece duas vezes é o mesmo, no texto, nas tabelas, no
     resumo e na conclusão (B06), e cada valor-p vem do teste e da unidade
     declarados (A16);
   - um nome por coisa no artigo todo (D02).
6. **Revise a correção.** Rode o `sweep.py` de novo; todo achado novo em
   trecho alterado é corrigido antes de seguir. O que sobrar é falso positivo
   conhecido e entra no relatório com o motivo.
7. **Verificação final** (skill `latex-verify`): `build` com 0 erro, 0
   referência ou citação indefinida e `overfull` não maior que antes; `lint`
   com 0 achado; contagem de páginas dentro do limite do veículo; páginas com
   figura ou tabela alterada renderizadas e olhadas (E05).
8. **Relatório e conversa.** Relatório em `analysis/revisao/`, com o que foi
   corrigido por seção, o que foi conferido em artefato e o que ficou como
   pergunta ao autor. Na conversa, o resumo e a pergunta do sync. Sync só
   quando o usuário mandar.
9. **Feedback que a varredura não pegou** vira regra no `feedback-review`
   (fluxo Registrar feedback novo), com verificação no `check.py` quando der.

## Limites

- Número novo ou alterado só sai de artefato (A01); o que o artefato não
  confirma fica fora do texto e vira pergunta.
- Artigo em EN e versão PT-BR do mesmo trabalho não se varrem na mesma
  passada: varra um, traduza, e só então varra o outro (`CLAUDE.md`).
- Artigo aceito com limite de páginas (ENIAC, camera-ready): toda correção é
  conferida contra o limite antes de entregar.
