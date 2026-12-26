# Catálogo de sinais de escrita por IA

Fonte: Wikipedia:Signs of AI writing (WikiProject AI Cleanup), consultada em 16/11/2026. Descritivo, não prescritivo: são observações, não regras. Nenhum item prova sozinho autoria por IA.

## Índice
1. Conteúdo
2. Linguagem e gramática
3. Estilo
4. Comunicação dirigida ao usuário
5. Marcação e resíduos de ferramenta
6. Citações
7. Diversos
8. Indicadores ineficazes

---

## 1. Conteúdo

Causa de fundo: o modelo regride à média estatística e troca detalhes raros e específicos por descrições genéricas e positivas ("inventou o primeiro engate de trens" vira "um titã revolucionário da indústria").

1. **Ênfase indevida em simbolismo e importância.** Palavras-alvo: stands/serves as, is a testament/reminder, plays a vital/significant/crucial role, underscores/highlights its importance, reflects broader, enduring/lasting impact, key turning point, indelible mark, deeply rooted, profound heritage. Aparece até em temas banais, às vezes com preâmbulo ("Embora pouco conhecido, simboliza…"). Em biologia, ênfase excessiva no status de conservação.
2. **Ênfase indevida em notoriedade, atribuição e cobertura de mídia.** Palavras-alvo: independent coverage, local/regional/national media outlets. Lista veículos que cobriram o assunto, muitas vezes sem dizer o que disseram, e cita fontes no corpo do texto até para fatos triviais.
3. **Análises superficiais.** Palavras-alvo: ensuring, highlighting, emphasizing, reflecting, underscoring, showcasing, aligns with, contributing to. Oração em "-ing" no fim da frase. Sinal mais forte: o sujeito é um fato ou evento ("o fato destaca…"). Modelos com busca na web podem atribuir isso a fontes nomeadas que não dizem aquilo.
4. **Linguagem promocional e positivamente carregada.** Palavras-alvo: continues to captivate, groundbreaking, intricate, stunning natural beauty, enduring legacy, nestled, in the heart of, rich/vibrant/diverse, boasts a. Pior em temas de "patrimônio cultural".
5. **Ressalvas didáticas e editorializantes.** Palavras-alvo: it's important/critical/crucial to note/remember/consider, may vary. Avisos a um leitor imaginário sobre segurança, controvérsia ou variação entre jurisdições.
6. **Resumos de seção.** Palavras-alvo: In summary, In conclusion, Overall. Seção "Conclusão" e parágrafos que repetem a própria ideia.
7. **Conclusões em formato de esboço sobre desafios e perspectivas.** Palavras-alvo: Despite its… faces several challenges…, Despite these challenges, Future Outlook. A fórmula é o sinal, não a menção a desafios. Termina com avaliação vagamente positiva ou especulação sobre iniciativas futuras.
8. **Introdução que trata lista ou título genérico como nome próprio.** Ex.: "'A Lista de músicas sobre o México' é uma compilação curada…".

## 2. Linguagem e gramática

9. **Vocabulário típico de IA.** align with, crucial, delve (antes de 2025), emphasizing, enduring, enhance, fostering, garnered, highlight (verbo), interplay, intricate/intricacies, pivotal, showcase, tapestry (abstrato), underscore. Costumam aparecer juntos. Várias dessas palavras, várias vezes, em texto pós-2022, é um dos sinais mais fortes. Considere o contexto ("underscore" pode ser o caractere sublinhado).
10. **Paralelismos negativos.** "Not only… but…", "It's not just about X, it's Y". Também entre frases ("…, however, took a path that intertwined…").
11. **Listas de negações.** "No X. No Y. Just Z." / "Not A, not B — just C." Mais comum em mensagens de usuários.
12. **Regra de três.** Trios de adjetivos ou de frases curtas para parecer mais abrangente.
13. **Atribuições vagas de opinião.** Industry reports, Observers have cited, Some critics argue. Poucas fontes, às vezes a própria página do sujeito, generalizadas como opinião de um grupo.
14. **Variação elegante.** Troca de sinônimos para não repetir o nome do sujeito (protagonista, figura central, personagem homônimo). Pode não valer se vários trechos foram gerados em separado.
15. **Falsos intervalos.** "De X a Y" sem escala real entre os extremos (ex.: "da singularidade do Big Bang à teia cósmica, da vida das estrelas à matéria escura").

## 3. Estilo

16. **Title Case** em títulos de seção (todas as palavras principais em maiúscula).
17. **Excesso de negrito**, mecânico, em estilo "pontos-chave".
18. **Listas verticais com cabeçalho em linha**: marcador + **negrito** + dois-pontos + descrição. Marcadores podem aparecer como •, -, –, # ou emoji.
19. **Emojis** em títulos ou marcadores.
20. **Excesso de travessões (em dash)**, formulaico, no lugar de vírgulas, parênteses ou dois-pontos, imitando texto de vendas. Útil só em conjunto com outros sinais.
21. **Aspas e apóstrofos curvos** (“ ” ’), às vezes misturados com retos. Fraco: Word, macOS, iOS e jornais também usam.
22. **Linhas de assunto ("Subject: …")** no começo de mensagens que não são e-mails.

## 4. Comunicação dirigida ao usuário

23. **Comunicação colaborativa.** Palavras-alvo: I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like…, let me know, here is a…. Texto de correspondência ou conselho colado como conteúdo, às vezes citando regras da própria plataforma. Pode ficar em comentários `<!-- -->`.
24. **Avisos de corte de conhecimento e especulação sobre lacunas nas fontes.** Palavras-alvo: as of [data], as of my last knowledge update, While specific details are limited/scarce, not widely documented, in the provided sources/search results, based on available information. A parte "provavelmente" que segue costuma ser especulação ou invenção.
25. **Recusas de prompt.** "As an AI language model…", "I'm sorry…". Hoje raras. Pode indicar que o usuário não revisou o texto ou não domina o idioma.
26. **Modelos com lacunas e texto de preenchimento.** "[Nome do artista]", "[Descreva a seção]", datas como `2025-xx-xx`.

## 5. Marcação e resíduos de ferramenta

27. **Markdown no lugar da marcação nativa** (`##`, `**negrito**`, crases triplas, `---`). Sozinho é fraco, porque muita gente usa Markdown; marcação mista é forte.
28. **Marcação quebrada** (sintaxe inválida, código garbled de modelos).
29. **`turn0search0`** e variantes (`turn0image0`, `turn0news0`, `turn1file0`), com caracteres de área de uso privado. ChatGPT, desde fev/2025.
30. **`contentReference`, `oaicite`, `oai_citation`, `attached_file`**, e tags como `[web:1]` ou `[attached_file:1]` (possivelmente do Perplexity).
31. **`attribution` / `attributableIndex`**: JSON no fim das frases.
32. **Categorias e "Ver também" inexistentes ou genéricos.** Categorias em vermelho, três ou mais links genéricos por obrigação.

## 6. Citações

33. **Links externos quebrados**, sobretudo se também não estão em arquivos da web.
34. **DOIs e ISBNs inválidos.** DOIs que levam a artigos não relacionados, ISBN com checksum errado, livros citados sem página. Revistas e volumes que não contêm o artigo, autores já falecidos na data.
35. **Uso incorreto ou atípico de referências.** Reuso de referência com sintaxe errada, fonte irrelevante, marcadores como "+1" colados nas frases, o caractere ↩ em notas.
36. **`utm_source=openai`** ou `utm_source=chatgpt.com` em URLs. Prova ChatGPT, mas não que ele escreveu o texto (pode ter só achado a fonte). Gemini e Claude usam UTM menos.
37. **Referências nomeadas declaradas mas não usadas no corpo** (seção ainda incompleta na página original).

## 7. Diversos

38. **Cortes abruptos**, às vezes com `<|endoftext|>`. Pode ser colagem malfeita ou violação de direitos autorais.
39. **Discrepâncias de estilo e de variedade do inglês.** Mudança brusca para gramática impecável, ou inglês americano em tema com vínculo regional (britânico, indiano etc.). Nativos de outros idiomas misturam variedades, então só vale mudança súbita e completa.
40. **Idade do texto.** Antes de 30/11/2022 (lançamento do ChatGPT), IA pode ser descartada.
41. **Resumos de edição excessivamente verbosos**, em parágrafos formais, primeira pessoa, sem abreviações.
42. **"Declarações de submissão" em rascunhos** explicando por que o tema é notável.
43. **Modelos de revisão já "recusados"**, vazios, vindos de `{{AfC submission|d}}`.

## 8. Indicadores ineficazes (não usar como prova)

- **Gramática perfeita**: muitos humanos escrevem bem.
- **Prosa "insossa" ou "robótica"**: LLMs costumam ser efusivos e verbosos, não secos.
- **Palavras "difíceis" ou raras**: LLMs favorecem certas palavras, não todas as sofisticadas; palavras raras são estatisticamente menos prováveis.
- **Formato de carta, isoladamente**: cartas e e-mails sempre tiveram essa forma.
- **Conjunções, isoladamente**: típicas de ensaio humano.
- **Wikitexto ou HTML bizarro**: costuma vir de extensões, do editor visual ou de bugs, não de LLM.

## Nota sobre detecção humana e automática

- Detectores (GPTZero etc.) têm taxas de erro não triviais e são frágeis a paráfrase e a modelos novos.
- Um estudo de 2025 relata que usuários frequentes de ChatGPT identificam texto de IA com cerca de 90% de acerto, mas ainda assim não se deve confiar demais no próprio julgamento. Pessoas ajustam o comportamento para evitar acusações, e podem se defender com os mesmos "cacoetes".
