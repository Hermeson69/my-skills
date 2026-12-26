# Histórico do feedback-review

Uma linha por feedback incorporado: data, fonte, o que mudou no catálogo.
Datas antes da criação da skill reconstituem a origem das regras iniciais.

| Data | Fonte | Mudança |
|---|---|---|
| 2026-08 | Autor, Limitações do CEA ("parecia um blog") | C03 |
| 2026-08-25 | Autor, legendas longas | E01 |
| 2026-09-08 | Autor, energia de CPU era estimativa por TDP | A09 |
| 2026-09-14 | Autor, tamanho de parágrafo e resumo | C05, C06 |
| 2026-10 | Revisores do DML-ICC (submissão 5740) | A03, A08, D04, D05, E05 |
| 2026-10 | Revisores do UCC (submissão 4534, rejeitada) | A06, A09, A12, B05 |
| 2026-10-27 | Autor, UCC rejeitado citado como submetido | F03 |
| 2026-10-28 | Orientador, resumo do CEA | A03, A05, A06, A07 |
| 2026-10-28 | Erro: `%` sem escape no resumo editado | B03 |
| 2026-11-03 | Erro: braço YOLO descrito com peso de classe que não tinha; instabilidade atribuída ao deslocamento errado | A01, A02 |
| 2026-11-03 | Registro de experimentos do step-1 (retratações) | A11, A12 |
| 2026-11-08 | Autor, observações sobre o CEA (contagens, célula vazia, tabela contra texto, resultado sem método) | A10, B06, E02, E03 |
| 2026-11-08 | Erro: BibTeX escrito de memória | F01 |
| 2026-11-08 | Criação da skill, com as regras do `CLAUDE.md` (siglas, itálico, números, marcadores) | B01, B02, B04, C01, C02, C07, C08, D01, D02, D03, E04, F02, G01 |
| 2026-11-08 | Autor, resumo do CEA vago ("partição", "lote de aquisição") | D04 reforçada: termo técnico traduzido no resumo |
| 2026-11-09 | Autor, frase vaga no resumo do CEA ("a escala das diferenças entre métodos"), que a skill deixou passar | C09 nova (auto e leitura); passo 6 do `SKILL.md`: revisar a correção |
| 2026-11-09 | Autor, resumo do CEA no teto de 250 palavras estourando a página do título e com números sem clareza | C10 nova; C05 ajustada (teto é máximo, não alvo) |
| 2026-11-09 | Autor, "todo o artigo deve ser legível e entendível por qualquer leitor, sem exigir conhecimento técnico prévio" | Princípio do leitor de fora no topo do catálogo; D06 nova (auto e leitura); passada de leitura como leitor de fora no artigo inteiro |
| 2026-11-09 | Autor, "a fusão dos quatro" no resumo do CEA (quatro o quê? fusão como?) | C09 reforçada: numeral sem substantivo (auto); D06: "fusão" no glossário |
| 2026-11-09 | Autor, achado de controle afirmado de forma seca no resumo do CEA | A03 reforçada: resultado apresentado como observação, sem virar muleta |
| 2026-11-09 | Autor, "toda introdução deve ter as perguntas motivadoras que movem o trabalho" | A13 nova (auto e leitura); passo de leitura confere perguntas, método e respostas |
| 2026-11-10 | Autor, perguntas e método da introdução do CEA "estranhos para leitura" (pergunta composta, "nível que a triagem exige", "combinação" sem dizer como, "por que 8 vezes?") | C11 e A14 novas; D01 aceita rótulos QP e RQ; D06 aceita parêntese a até 4 caracteres do termo |
| 2026-11-10 | Autor, controle de tamanho descrito só pelo número de imagens ("qual estratégia foi usada para repor as imagens?") | C11 reforçada: controle descrito pelo que retira e de onde vem |
| 2026-11-10 | Autor, "apagando partes da imagem" sem dizer como ("qual foi a estratégia?") | C11 reforçada: operação diz o que faz, sobre o quê e com base em quê |
| 2026-11-10 | Revisão dos Trabalhos Relacionados do CEA: termos sem explicação achados só na leitura | D06: glossário ganha segmentação, corte, pipeline, k-NN, SVM, partição, aprendizado profundo |
| 2026-11-10 | Autor, Trabalhos Relacionados do CEA abrindo pela tabela ("deveria ter uma introdução?") | C03 complementada: seção abre com frase-tópico de conteúdo, não com metadiscurso nem remissão seca a tabela |
| 2026-11-10 | Autor, abertura da Metodologia do CEA "seca" ("A Figura resume o desenho experimental"), que a skill deixou passar | C03 reforçada e automatizada: seção, subseção ou `\paragraph` que abre com remissão a tabela ou figura |
| 2026-11-10 | Revisão de Metodologia a Conclusão do CEA (iguala sem teste, lote em dois sentidos, resultado sem método, valor-p de outro teste e outra unidade, mesmo modelo com dois valores) | A15 e A16 novas; A10, B06 e D02 reforçadas; `check.py` acusa igualdade sem teste e lote no sentido de batch; B04 dispensa o achado com grandeza ou unidade na vizinhança |
| 2026-11-11 | Autor, "a* foi explicado em algum lugar?" e "referência usual" sem citação nos Classificadores do CEA | D06 reforçada (símbolos e glossário maior, automático); D07 nova (símbolo em peça lida isolada); A04 reforçada (costume da área sem citação, automático) |
| 2026-11-11 | Autor, "a skill precisa identificar estes problemas e corrigir automaticamente" | Passo 5 do `SKILL.md` passa de "não edite" a "corrija", com as regras da correção; nova skill `varredura-artigo` orquestra o artigo inteiro |
| 2026-11-11 | Varredura do CEA: "oito sementes" sem explicação passou porque ", e a que" era lido como aposto | D06: sinal de aposto não aceita conjunção (e, ou, mas, nem) |
| 2026-11-23 | Falso positivo na revisão do CEA: coordenada de TikZ dentro de `\providecommand{\lotebar}` virava B01, porque a macro fica fora do ambiente `tikzpicture` | `check.py` esvazia definição de comando cujo corpo tem primitiva de desenho |
