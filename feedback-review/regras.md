# Catálogo de regras do feedback-review

Cada regra veio de um feedback real: do autor, do orientador, de revisores de
periódico ou conferência, ou de um erro encontrado depois de entregue. O campo
**Origem** diz de onde, com data, para que a regra possa ser revista quando o
contexto mudar. O campo **Detecção** diz se o `check.py` acha a regra sozinho
(`auto`, com o código que ele imprime) ou se ela exige leitura (`leitura`).

Ordem das seções: o que derruba o artigo em revisão vem primeiro.

## Princípio: o leitor de fora

O artigo inteiro, e não só o resumo, é legível e entendível por qualquer
leitor sem conhecimento técnico prévio: o veterinário, o produtor, o
avaliador de outra área. Todo termo técnico é explicado em palavras comuns
na primeira vez que aparece (D04, D06), todo número diz o que mede e contra
o quê (C09), e o resumo cabe na página do título sem empilhar números (C10).
O teste de cada frase é a pergunta: alguém de fora do grupo entende o que
foi feito, o que foi medido e o que o número significa, sem precisar de
outra fonte? Rigor técnico continua obrigatório; ele vem junto da
explicação, não no lugar dela.
- **Origem:** autor, 09/11/2026 ("todo o artigo deve ser legível e
  entendível por qualquer leitor, sem exigir conhecimento técnico prévio"),
  depois de três rodadas sobre o resumo do CEA com termos vagos.

## A. Afirmação e rigor

### A01 Número sem artefato não entra
Nenhum valor entra no texto sem sair de artefato em disco ou de fonte primária.
Quando o dado não existe, o texto diz que não existe.
- **Origem:** autor, `CLAUDE.md` do repositório (auditorias com "quatro ordens
  de magnitude" que eram duas, Friedman que não reproduzia, sinal de LASSO
  invertido). Reforçado em 03/11/2026, quando o 29%/26% de instabilidade estava
  atribuído ao deslocamento errado (2% em vez de 5%).
- **Detecção:** leitura. Conferir cada número novo no artefato, não na memória.

### A02 Descrição do método igual ao artefato
O que o texto diz da configuração (balanceamento, épocas, lote, base usada)
precisa bater com o arquivo de configuração do run que gerou o número.
- **Origem:** erro encontrado em 03/11/2026. O CEA dizia "YOLO11n-cls com peso
  de classe" e o artefato da fusão era `balancing: none`, 50 épocas, lote 256.
- **Detecção:** leitura. Abrir o `config` do `data.json` que alimenta a tabela.

### A03 Controle não autoriza verbo causal
Controle de tamanho, ablação ou pareamento rendem "associa", "indica",
"sugere". "Atribui", "causa", "prova", "demonstra" só com desenho que isole o
fator. Teste de consistência não é demonstração de equivalência. Resultado de
experimento, sobretudo de controle, é apresentado como observação ("observou-se
que", "os resultados indicam que"), e não como afirmação seca de fato geral;
a forma de observação vale para o achado que sustenta a conclusão, sem virar
muleta em toda frase (o `CLAUDE.md` pede alternar passiva sintética, analítica
e sujeito não humano).
- **Origem:** orientador, 28/10/2026 (resumo do CEA); revisores do DML-ICC
  (verificação com oito imagens apresentada como equivalência). Reforço: autor,
  09/11/2026, sobre "Treino igualmente reduzido, sem retirar a coleta, não
  reproduz a perda" ("citar que foi observado, ao invés de afirmar de forma tão
  seca").
- **Detecção:** auto `A03` (lista os verbos para leitura).

### A04 Nunca determinístico sobre trabalho alheio
Quantificador universal sobre a literatura ("nenhum", "todos os trabalhos", "a
literatura", "sempre", "nunca", "ignoram") pede "costuma", "em geral",
"raramente", ou a lista fechada dos trabalhos contados. Afirmação forte só sobre
o que o próprio artigo mediu. Afirmação sobre o costume da área ("referência
usual", "prática comum", "amplamente usado") traz a citação na própria frase,
ou vira a razão técnica ("o que convém a bases pequenas").
- **Origem:** autor, `CLAUDE.md` (Tom, regra 7). Reforço: revisão dos
  Classificadores do CEA, 11/11/2026 ("referência usual para bases pequenas"
  sem citação).
- **Detecção:** auto `A04` (quantificador universal e costume da área sem
  `\cite` na frase).

### A05 Crítica a métrica é ao uso isolado
Não "F1 é inadequado", e sim "acurácia ou F1, isoladamente, não informam X".
- **Origem:** orientador, 28/10/2026.
- **Detecção:** leitura.

### A06 Ponto de operação diz onde o corte foi escolhido
Todo resultado com sensibilidade fixada diz que o corte foi escolhido fora do
fold (ou lote) avaliado; calibração e fusão dizem em que conjunto foram
ajustadas. Se foram ajustadas nos mesmos dados, o otimismo é declarado.
- **Origem:** orientador, 28/10/2026; revisores do UCC, 10/2026 (seleção e
  estimativa nos mesmos folds).
- **Detecção:** leitura.

### A07 Análise anunciada vem com o número
Se o resumo ou a introdução promete medir um eixo, o texto entrega a medida
(dispersão, intervalo, contagem), não só a pergunta.
- **Origem:** orientador, 28/10/2026.
- **Detecção:** leitura.

### A08 Afirmação calibrada à plataforma e ao N
Conclusão restrita à plataforma, à base e ao N medidos. Hipótese plausível
aparece como hipótese ("só a medição nesses aparelhos responde"), não como
achado. Observação e interpretação ficam separadas.
- **Origem:** revisores do DML-ICC, 10/2026 ("precisely", correspondência com
  aparelhos de 4 a 8 núcleos, mecanismo de spin-wait apresentado como causa);
  revisores do UCC, 10/2026 (provisionar por memória com N = 12).
- **Detecção:** leitura.

### A09 Estimativa não é medição
Grandeza calculada por modelo (energia por TDP, por exemplo) é declarada como
estimativa, com a fórmula; correlação que a própria fórmula impõe não é achado.
- **Origem:** autor, 08/09/2026; revisores do UCC (energia de CPU = latência
  vezes constante), motivo central da rejeição.
- **Detecção:** leitura.

### A10 Resultado tem método descrito
Todo experimento citado nos resultados aparece no método (ou numa tabela de
protocolo), com dados, repetição e medida.
- **Origem:** autor, 08/11/2026 (atenção das cinco escalas do YOLO11 citada sem
  método). Reforço: revisão de Metodologia a Conclusão do CEA, 10/11/2026: o
  método anunciava dois recursos de adaptação e os resultados testavam cinco;
  curva de decisão, leitura em campo e regime da ablação de região apareciam
  só na Discussão ou nas Limitações.
- **Detecção:** leitura. Procedimento: listar todo experimento citado em
  Resultados, Discussão e Limitações e achar a frase do Método que o
  descreve; contagem anunciada ("dois recursos") confere com a tabela.

### A11 Retratado não se cita
Resultado retratado no registro de experimentos não entra; ressalva de um
resultado válido vai junto da frase, não em nota.
- **Origem:** registro `data/article/experiments.yaml` do step-1, 11/2026 (sete
  retratações, entre elas o "teto humano" que era modelo contra especialista).
- **Detecção:** leitura, contra `docs/article/retratacoes.md`.

### A12 Uma semente não é comparação
Grade de uma semente entra como exploração; diferença dentro da variação entre
sementes não ordena modelos. Número absoluto de um fold só não representa a
validação cruzada.
- **Origem:** revisores do UCC e do DML-ICC, 10/2026 (fold 2 escolhido, uma
  semente); registro do step-1.
- **Detecção:** leitura.

### A13 Introdução com perguntas motivadoras, respondidas na conclusão
Toda introdução declara as perguntas que movem o trabalho, escritas como
perguntas e com rótulo (QP1, QP2; RQ1 em inglês), em linguagem do leitor de
fora. O método diz qual parte responde a cada pergunta, e a conclusão responde
a cada uma pelo rótulo, com o número que a resolve. Pergunta sem resposta na
conclusão ou resposta sem pergunta na introdução é defeito de estrutura.
- **Origem:** autor, 09/11/2026 ("toda introdução deve ter as perguntas
  motivadoras que movem o trabalho; nossa skill deve garantir isso"), ao
  revisar a introdução do CEA, que listava contribuições sem perguntas.
- **Detecção:** auto `A13` (introdução sem frase com "?" nem rótulo QP/RQ;
  rótulo declarado na introdução sem reaparecer na conclusão), mais leitura
  para conferir que a resposta da conclusão de fato responde.

### A14 Escolha de protocolo diz o porquê
Todo número escolhido no protocolo (repetições, sementes, limiares, épocas,
tamanho de partição) vem com a razão, na primeira vez que aparece ou por
remissão à seção que a dá: "oito divisões, o que permite a um teste pareado
declarar diferença quando ela se repete em todas". A razão descrita é a
propriedade que a escolha garante; motivo histórico só se estiver registrado.
- **Origem:** autor, 10/11/2026, sobre "a divisão das imagens foi sorteada
  oito vezes" na introdução do CEA ("por que 8 vezes?").
- **Detecção:** leitura.

### A15 Igualdade e ausência de efeito só com teste
"Iguala", "empata", "olham para o mesmo lugar", "inequívoca" e "evidência de
ausência de efeito" afirmam o que só um teste ou um intervalo sustenta. A
frase traz o valor-p, o intervalo ou a contagem de sementes, ou diz "fica no
nível de ... (x contra y), sem teste pareado". Não significativo não é igual:
"não diferem (Friedman, p = 0,634)". Intervalo estreito exclui efeitos
maiores que a sua largura, não todo efeito.
- **Origem:** revisão de Metodologia a Conclusão do CEA, 10/11/2026 (cinco
  casos, entre eles "iguala a fusão" sem teste e "evidência de ausência de
  efeito" contrariada por uma varredura de oito sementes).
- **Detecção:** auto `A15`, mais leitura.

### A16 Teste e unidade de análise iguais aos declarados
Todo valor-p do artigo vem do teste e da unidade que o Protocolo declara.
Ablação com outra unidade (semente por *fold*, *checkpoint*) diz por quê, e a
Discussão não condena o que uma tabela faz. Valor-p reproduzido de relatório
interno confere o teste usado (t contra Wilcoxon) antes de entrar.
- **Origem:** revisão do CEA, 10/11/2026 (ablação de regime com p de 20 pares
  semente por *fold* num artigo que declara a semente como unidade; 0,058 e
  0,027 da Discussão eram teste t, e o artigo só declara Wilcoxon).
- **Detecção:** leitura: para cada valor-p, achar o teste e a unidade no
  artefato.

## B. Números e estatística

### B01 Decimal com vírgula em PT-BR
`0{,}847`, milhar com ponto (`1.034`), unidade com espaço fino (`57\,s`).
- **Origem:** `CLAUDE.md`.
- **Detecção:** auto `B01` (decimal com ponto), `B02` (unidade sem espaço).

### B03 Porcento escapado
`%` sem barra abre comentário no LaTeX e apaga o resto da linha no PDF.
- **Origem:** erro de 28/10/2026 (resumo editado no Overleaf perdeu metade de
  uma frase).
- **Detecção:** auto `B03`.

### B04 Fator diz de que grandeza
"Um fator de 6,9 em tempo de treino", não "um fator de 6,9". Vale para
temperatura e escala: "superconfiantes por um fator de cinco" é "com
temperatura de cerca de cinco".
- **Origem:** `CLAUDE.md`. Reforço: Discussão do CEA, 10/11/2026.
- **Detecção:** auto `B04`, que dispensa o achado quando a grandeza ou a
  unidade aparece na linha anterior, na mesma ou na seguinte.

### B05 N e incerteza junto do número
Sementes, folds, intervalo ou valor-p, e quantas repetições concordam ("7 de
8"). Ponto percentual não é ponto.
- **Origem:** guia do artigo do step-1, 11/2026; revisores do UCC.
- **Detecção:** leitura.

### B06 Contagem consistente entre texto e tabela
Tamanho de base, partição e N de cada experimento batem entre método, tabelas
e resultados; base diferente é nomeada e explicada.
- **Origem:** autor, 08/11/2026 (tabela de experimentos com 597/165/84 e 849
  contra as 843 do método). Reforço: revisão do CEA, 10/11/2026: o mesmo
  YOLO11n-cls com especificidade 0,597 numa tabela e 0,593 noutra sem
  explicação; a tabela da literatura juntava o F1 de uma regra e a
  especificidade de outra; "26 linhas" que eram 24 no artefato.
- **Detecção:** leitura, com o inventário de números do `check.py`. Todo
  número que aparece duas vezes é o mesmo, ou a frase diz por que difere.

## C. Prosa e tom

### C01 Sem travessão nem meia-risca
Nada de `---`, `--`, `—`, `–`; intervalo é "de 50 a 150".
- **Origem:** autor, memória de 2026 ("cara de texto gerado").
- **Detecção:** auto `C01`.

### C02 Voz impessoal
Sem primeira pessoa (verbo ou possessivo). Em artigo duplo-cego é também risco
de identificação.
- **Origem:** `CLAUDE.md` (Tom, regra 6).
- **Detecção:** auto `C02`.

### C03 Sem metadiscurso, com frase-tópico de conteúdo
Não narrar a própria estrutura ("Primeira:", "por fim", "esta seção
discute"), não endereçar o leitor, não se defender da limitação que acabou de
declarar. Um assunto por bloco, com `\paragraph{}`. A orientação que o
metadiscurso tentaria dar vem de uma frase-tópico de conteúdo: toda seção abre
dizendo como o assunto se organiza e por quais eixos ele é tratado ("A
automação do FAMACHA tem seguido dois caminhos..., e os trabalhos diferem em
como delimitam a mucosa, que classificador usam e quantas classes preveem"),
nunca com remissão seca a tabela ("A Tabela 1 sintetiza...") nem com "esta
seção apresenta".
- **Origem:** autor, 08/2026 (Limitações do CEA "parecia um blog").
  Complemento: autor, 10/11/2026, sobre os Trabalhos Relacionados do CEA, que
  abriam pela tabela ("deveria ter uma introdução?"): a abertura certa é
  frase-tópico de conteúdo.
  Reforço: autor, 10/11/2026, sobre a Metodologia do CEA ("A Figura resume o
  desenho experimental" soou "seco"); o mesmo padrão estava em oito aberturas,
  inclusive de subseção. Vale para seção, subseção e `\paragraph`: a remissão
  vai entre parênteses ou no fim da frase que diz o achado ("Localizar a
  mucosa não limita o sistema (Tabela~\ref{x})").
- **Detecção:** auto `C03` (metadiscurso e primeira frase que começa por
  "A Tabela", "A Figura", "Table", "Figure"), `C04`.

### C05 Parágrafo de 100 a 150 palavras
Resumo é exceção: até o teto do veículo (250 na Elsevier e no IEEE), mas
dentro da página do título (C10). Fundir antes de expandir.
- **Origem:** autor, 14/09/2026.
- **Detecção:** auto `C05`.

### C10 Resumo cabe na página do título
O teto de palavras do veículo é máximo, não alvo. O resumo, com as
palavras-chave, cabe na página do título, conferido no PDF renderizado
(`bin/overleaf pages`), e cada número dele tem sujeito e termo de comparação
(C09). Resumo no teto tende a empilhar números até ficar ilegível; o
detalhe (segundo ponto de operação, intervalos) fica no corpo.
- **Origem:** autor, 09/11/2026, sobre o resumo do CEA com 249 palavras
  ("ficou muito maior do que deveria, estourando a primeira página e
  deixando elementos sem clareza"), que caiu para 187.
- **Detecção:** leitura da página do título renderizada.

### C06 Frase longa
Frase acima de 45 palavras é candidata a divisão; alvo de 7 a 8% delas.
- **Origem:** baseline medido nos artigos entregues, 14/09/2026.
- **Detecção:** auto `C06`.

### C07 Ênfase escassa e palavra repetida
`\emph` como exceção; sem palavra repetida em sequência.
- **Origem:** `CLAUDE.md`.
- **Detecção:** auto `C07` (repetição).

### C09 Comparação explícita, frase autossuficiente
Todo número diz o que mede e contra o quê, com o termo comparado nomeado e,
quando for o argumento, com o número dele: "desvio-padrão de 2,1 pontos, mais
que a vantagem de 1,1 ponto da YOLO sobre a Random Forest", e não "2,1
pontos, a escala das diferenças entre métodos". Três formas vagas a evitar:
aposto que carrega a conclusão ("a escala de", "a ordem de grandeza de"),
referente ausente ("do mesmo tamanho", "manteve a fração" sem dizer de quê,
numeral sem substantivo como "a fusão dos quatro") e par de números sem
sujeito ("50,4% contra 46,6%"). Teste: a frase, lida
isolada por alguém de fora, diz o que foi medido, em quê e contra o quê.
- **Origem:** autor, 09/11/2026, sobre o resumo do CEA ("esse trecho não
  ficou claro"), em frase produzida por uma correção anterior que trocou "a
  ordem das diferenças" por "a escala das diferenças" sem resolver a falta do
  termo comparado. Reforço: autor, 09/11/2026 ("a fusão dos quatro: fusão
  dos quatro quem? como assim?"), numeral sem substantivo e "fusão" sem
  explicação no resumo.
- **Detecção:** auto `C09` (aposto de escala ou ordem, "mesmo tamanho" sem
  referente, par de porcentagens sem sujeito, numeral sem substantivo),
  mais leitura frase a frase no resumo, na introdução e na conclusão.

### C11 Pergunta e procedimento legíveis
Pergunta de pesquisa é uma pergunta por rótulo, em frase completa que começa
com maiúscula ("(QP1) Quanto muda...?"), sem aposto encaixado entre o nome e a
oração que o qualifica. Valor concreto no lugar de referência vaga ("detectar
90% dos anêmicos", não "o nível que a triagem exige"), e operação descrita pelo
que faz ("decidir pela média das probabilidades", não "a combinação"). O
procedimento é escrito com verbos ("apagando partes da imagem, medindo as
regiões que mais pesam"), não como lista de substantivos ("por remoção de
partes da imagem, mapa de atenção"). No máximo um parêntese explicativo por
frase; jargão de protocolo que a introdução não precisa fica no Método.
- **Origem:** autor, 10/11/2026, sobre as perguntas e o parágrafo de método da
  introdução do CEA ("estranhos para leitura"; "fixada no nível que a triagem
  exige", "combinação de classificadores: juntando os resultados, fazendo um
  ranqueamento? não ficou claro").
  Reforço: autor, 10/11/2026, sobre "um controle que treina com o mesmo número
  de imagens sem retirar o lote" ("qual estratégia foi usada para repor as
  imagens?"): controle se descreve pelo que retira, de onde vem e o que fica
  igual ("retirando no lugar dele um grupo do mesmo tamanho sorteado entre os
  lotes"), e não só pelo número de imagens que sobra. Reforço: autor,
  10/11/2026, sobre "apagando partes da imagem" ("qual foi a estratégia para
  apagar partes da imagem?"): operação diz o que faz, sobre o quê e com base
  em quê ("pintados de preto, a partir do contorno anotado"; "deslocando a
  caixa que delimita a mucosa em 2 a 15% do seu tamanho"), e termo de método
  ainda opaco ganha a explicação prática ("rótulo intermediário, com
  probabilidade de anemia de 0,25 no escore 2"; "recusa, como se o aplicativo
  pedisse nova foto").
- **Detecção:** leitura, com apoio de C06 (frase longa) e C09.

### C08 "contra" e "cerca de" em PT-BR
Comparação com "contra"; aproximação com "cerca de", não `$\sim$` nem "vs.".
- **Origem:** `CLAUDE.md`.
- **Detecção:** auto `C08`.

## D. Siglas e termos

### D01 Sigla expandida na primeira ocorrência
Só na primeira, e de novo no resumo. Tabela conta como ocorrência. Nome
consagrado (ONNX, CUDA, GLCM) pode ficar sem expandir se usado uma vez.
- **Origem:** `CLAUDE.md` (Siglas).
- **Detecção:** auto `D01` (sigla usada antes da expansão).

### D02 Um nome por coisa
O mesmo modelo, método ou estratégia tem o mesmo nome e o mesmo rótulo em
prosa, tabela, legenda e figura. E uma palavra, um sentido: num artigo em
que "lote" é a coleta (lote de aquisição), o *batch* de treino é "imagens por
passo" e o de inferência, "uma imagem por vez"; "braço" fica para os
classificadores, e condição de ablação é "regime".
- **Origem:** `CLAUDE.md`. Reforço: revisão do CEA, 10/11/2026 ("lote de
  256" e "lote unitário" ao lado do LOBO; "braço" com três sentidos; três
  nomes para a mesma região do Grad-CAM; "lote retido", "lote novo" e
  "laboratório" para a mesma coisa).
- **Detecção:** auto `D02` (``lote`` no sentido de *batch* num artigo com
  lote de aquisição), mais leitura.

### D03 Itálico de estrangeirismo consistente
`\textit{fold}`, `\textit{pipeline}`, `\textit{backbone}` em toda ocorrência;
palavra naturalizada (pixel) sempre romana.
- **Origem:** `CLAUDE.md`.
- **Detecção:** auto `D03`.

### D04 Termo definido antes do uso
Vocabulário de sistemas ou de método é definido na primeira ocorrência
(configuração, custo, sessão, célula); expressão coloquial sai. No resumo,
que é lido fora do artigo, o termo técnico vem traduzido no que ele é na
prática: "partição" vira "divisão sorteada das imagens entre treino e
teste", "sensibilidade exigida" vira "detectar 90% dos anêmicos", "lote de
aquisição" vira "fotos de uma coleta". Termo do protocolo sem essa tradução
deixa a pergunta do artigo subjetiva.
- **Origem:** revisores do DML-ICC, 10/2026 (motivo principal das notas
  baixas de clareza). Reforço: autor, 08/11/2026, sobre o resumo do CEA
  ("não deixa claro o que é partição, ou lote de aquisição ausente do
  treino; ficou bem subjetivo").
- **Detecção:** leitura.

### D06 Jargão explicado na primeira ocorrência, no artigo inteiro
Termo de método ou de estatística (semente, *fold*, validação cruzada,
sensibilidade, especificidade, AUC, calibração, *stacking*, logit,
*embedding*, *checkpoint*, Grad-CAM, *bootstrap*, Wilcoxon, Bonferroni,
valor-p, κ, aprendizado confiante, quantização) vem, na primeira ocorrência
do corpo, com o que ele é na prática, numa oração curta ou entre
parênteses: "semente, o número que fixa o sorteio da divisão",
"especificidade, a fração dos saudáveis corretamente poupados". Nome de
teste estatístico também diz o que o teste compara. Depois de explicado,
o termo é usado sem repetir a explicação.
- **Origem:** autor, 09/11/2026 (princípio do leitor de fora); no CEA, 26
  termos apareciam pela primeira vez sem explicação.
  Reforço: autor, 11/11/2026 ("isso aqui foi explicado em algum lugar? a*"):
  símbolo matemático (κ, ρ, a*, L*) é termo como outro qualquer, e a primeira
  ocorrência que o leitor vê pode estar numa figura ou nos destaques, antes
  do texto que o define.
- **Detecção:** auto `D06` (glossário e símbolos, com a primeira ocorrência a
  partir do resumo; acusa quando a frase não traz parêntese, "isto é", "que
  mede" ou aposto definidor), mais leitura, porque a lista é finita.

### D07 Peça lida isolada sem símbolo nem sigla nova
Destaques, resumo gráfico e resumo são lidos fora do artigo. Neles vale o nome
por extenso ou a paráfrase ("limiar de cor", "vermelhidão da mucosa"), nunca o
símbolo que só o Método define.
- **Origem:** autor, 11/11/2026 (`a*` nos destaques e no resumo gráfico do
  CEA); `CLAUDE.md` (sigla no resumo gráfico).
- **Detecção:** auto `D07` (símbolo matemático dentro de `highlights` ou
  `graphicalabstract`).

### D05 Grandezas distintas com nomes distintos
Threads de execução, núcleos lógicos e núcleos físicos (ou partição por
imagem, por animal e por sessão) nunca se confundem no texto nem nos eixos.
- **Origem:** revisores do DML-ICC, 10/2026.
- **Detecção:** leitura.

## E. Tabelas e figuras

### E01 Legenda com até 50 palavras
A legenda diz o que a tabela é e define marcador e abreviação imposta pela
largura; a explicação vai no texto.
- **Origem:** autor, 25/08/2026.
- **Detecção:** auto `E01`.

### E02 Sem célula vazia sem significado
Célula sem valor recebe marcador definido na legenda (`n/c`, `n/a`).
- **Origem:** autor, 08/11/2026 (Tabela 9 do CEA).
- **Detecção:** auto `E02`.

### E03 Tabela coerente com o texto
O que a tabela classifica (delimitação manual, semiautomática) é o que o texto
diz do mesmo trabalho.
- **Origem:** autor, 08/11/2026 (Souza et al. semiautomático na tabela e
  manual no texto).
- **Detecção:** leitura.

### E04 Todo float citado no texto
Tabela e figura são referenciadas por `\ref` no corpo.
- **Detecção:** auto `E04`.

### E05 Figura legível e no padrão do artigo
Fonte serif do texto, eixos com a grandeza certa, legenda sem cobrir dados,
conferida na página renderizada.
- **Origem:** revisores do DML-ICC, 10/2026 (Figura 1 ilegível); legenda da
  Figura 6 do CEA cobrindo curvas, 03/11/2026.
- **Detecção:** leitura da página em PNG (`bin/overleaf pages`).

## F. Bibliografia

### F01 Nada de BibTeX de memória
Título, autores, veículo, páginas e ano conferidos na fonte (Crossref, DOI,
editora); o não confirmado entra como pendente.
- **Origem:** `REGRAS-PESQUISA.md`; erro de 08/11/2026 (duas entradas escritas
  de memória, depois confirmadas).
- **Detecção:** leitura.

### F02 Chaves citadas contra definidas
Nenhuma citação sem entrada, nenhuma entrada órfã relevante.
- **Detecção:** auto `F02`.

### F03 Trabalho rejeitado ou submetido citado com o estado real
Artigo rejeitado não é citado como "submetido"; aceito passa a "aceito".
- **Origem:** autor, 27/10/2026 (UCC rejeitado).
- **Detecção:** leitura.

## G. Entrega

### G01 Marcador de trabalho não vai para o PDF
`TODO`, `[FALTA]`, `>>`, placeholder de figura.
- **Origem:** `CLAUDE.md`.
- **Detecção:** auto `G01`.
