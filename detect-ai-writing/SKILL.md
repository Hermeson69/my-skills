---
name: detect-ai-writing
description: Analisa um texto em busca de sinais de escrita gerada por IA (LLMs como ChatGPT), com base no guia "Signs of AI writing" da WikiProject AI Cleanup (Wikipédia). Use sempre que o usuário pedir para verificar, auditar, revisar ou avaliar se um texto parece escrito por IA, pedir os "sinais" ou "padrões" de escrita de IA, quiser revisar o próprio texto para soar menos genérico, ou colar um artigo, rascunho, resposta, e-mail, trabalho acadêmico ou verbete e perguntar "isso foi feito por IA?", mesmo sem citar a Wikipédia.
---

# Detectar sinais de escrita por IA

Esta skill aplica o catálogo da WikiProject AI Cleanup (Wikipédia), construído a partir de milhares de textos gerados por IA. A ideia central: LLMs tendem à média estatística. Trocam fatos específicos por afirmações genéricas, positivas e solenes, e deixam marcas de formato e de ferramenta. Por isso o diagnóstico vem do **conjunto** de sinais, nunca de um sinal isolado.

## Fluxo

1. **Obtenha o texto.** Se o usuário disse que anexou um arquivo, confira que ele existe antes de analisar. Se o texto for muito longo, analise por seção.
2. **Leia `references/signs-catalog.md`** para consultar os 43 padrões, as palavras-alvo e os indicadores ineficazes.
3. **Varra o texto por categoria**, na ordem: marcas técnicas (resíduos de ferramenta, Markdown, citações), conteúdo, linguagem, estilo, comunicação com o usuário. Marcas técnicas e citações inventadas são os sinais mais objetivos; vocabulário e estilo são os mais fracos.
4. **Pese as evidências.** Conte quantos sinais independentes aparecem e quão fortes são. Vários sinais do mesmo tipo (ex.: dez palavras de "vocabulário de IA" no mesmo parágrafo) valem mais que um isolado.
5. **Entregue o relatório** no formato abaixo.

## Formato do relatório

- **Veredito**: baixa, média ou alta probabilidade de ter sido gerado ou fortemente editado por IA, em uma frase. Nunca afirme certeza.
- **Evidências**: lista dos sinais encontrados, cada um com o nome do padrão, um trecho curto do texto como exemplo e a força (forte, média, fraca).
- **Sinais ausentes ou contrários**: o que pesa a favor de autoria humana (detalhes específicos e verificáveis, voz própria, erros idiossincráticos).
- **Problemas de fundo**: fontes que não existem, afirmações sem apoio, tom promocional ou não neutro. Isso importa mais que a autoria.
- **Cautelas**: lembre em uma linha que os sinais são indícios, não prova.

Seja conciso: o usuário quer achar os sinais, não ler o catálogo inteiro de volta. Cite só os padrões que realmente aparecem.

## Princípios que evitam erros

- **Nenhum sinal prova autoria por IA.** Os LLMs aprenderam com escrita humana, e muitos padrões aparecem em editoriais, blogs e texto de marketing escritos por pessoas.
- **Não use os indicadores ineficazes** como evidência: gramática perfeita, prosa "robótica", palavras difíceis, formato de carta isolado, conjunções isoladas e wikitexto bizarro. A página os cita como falsos positivos comuns.
- **Não confie só em detectores automáticos** (GPTZero e similares): têm taxas de erro altas. Seu julgamento sobre o conjunto de sinais é a base.
- **Os sinais mudam com o modelo e a época.** Cada modelo tem idioleto próprio, e palavras como "delve" caíram de uso a partir de 2025. Sinais de ferramenta (resíduos como `turn0search0`, `oaicite`, `utm_source=openai`) são os mais confiáveis, mas só provam o uso da ferramenta, não que o texto inteiro foi gerado por ela.
- **Textos anteriores a 30/11/2022** (lançamento do ChatGPT) dificilmente foram gerados por LLM, mesmo que lembrem os padrões.
- **O catálogo foi feito para inglês e para a Wikipédia.** Padrões de pontuação e formatação podem não valer em outros contextos. Para textos em português, adapte a lógica (ênfase em importância, ressalvas didáticas, paralelismos negativos, regra de três, resumos redundantes) em vez de procurar as palavras em inglês literalmente.
- **Seja justo.** Acusar alguém de usar IA sem base afasta pessoas e cria desconfiança. Prefira linguagem de probabilidade e mostre as evidências para o usuário julgar.

## Se o usuário quiser revisar o próprio texto

Use os mesmos sinais como checklist, mas oriente a corrigir o problema de fundo, não só a superfície: troque afirmações genéricas e solenes por fatos específicos e verificáveis, cite fontes reais e confira cada referência, remova resumos e ressalvas redundantes, e reescreva com a voz própria. Trocar só as palavras da lista deixa o texto igualmente vazio.
