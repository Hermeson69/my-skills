---
name: latex-verify
description: Verificar se um documento LaTeX está publicável, compilando no container e lendo o resultado (erros, referências e citações indefinidas, pacotes faltando, contagem de páginas, páginas em PNG, camada de texto do PDF, convenções de prosa). Use depois de qualquer edição em .tex, antes de enviar ao Overleaf ou de declarar a tarefa concluída.
---

# Verificar um documento LaTeX

Compilar sem erro não é o mesmo que estar correto. `bin/overleaf` separa as duas
coisas: `build` produz o PDF, e os comandos abaixo provam o que saiu.

## Laço de verificação

```bash
bin/overleaf build           # compila work/ no container, imprime o veredito
bin/overleaf lint            # convenções de prosa nos .tex
bin/overleaf pages --first 1 --last 3   # PNG das páginas, para olhar o layout
bin/overleaf text            # camada de texto do PDF, para diff
```

`build`, `check` e `lint` saem com **código 1** quando o documento não está
publicável, então servem direto em `&&` ou em hook. `pages` e `text` são
inspeção, sempre 0.

## Como ler o veredito

```text
[OK] local main.log | pages=34 errors=0 undef_refs=0 undef_cites=0 missing_files=0 overfull=3
```

- `errors` são erros de TeX, com a linha `l.NNN` do log quando existe.
- `missing_files` é `.sty`/`.cls`/figura que o TeX não achou. Pacote LaTeX
  faltando se resolve com `make install-pkg PKG='nome'` para testar e, se for
  para valer, adicionando ao `Dockerfile` seguido de `make build`.
- `undef_refs` e `undef_cites` são `\ref`/`\cite` sem alvo. Aparecem quando falta
  uma passada de bibtex ou quando a chave está errada. `build` usa latexmk com
  `-bibtex`, então já roda as passadas necessárias: se persistir, a chave está
  errada mesmo.
- `overfull` é cosmético e **não** derruba o veredito. Só corrija o que passa de
  uns 5pt ou o que visivelmente vaza da margem.
- `pages=0` significa que nenhum PDF saiu, ou seja, a compilação morreu antes do
  fim, mesmo que a lista de erros esteja curta.

`bin/overleaf check` reimprime o veredito do log mais recente em
`.overleaf/out/` sem recompilar. Use quando quiser reexaminar sem gastar os
segundos da compilação.

## Verificação visual

```bash
bin/overleaf pages --first 1 --last 2 --dpi 110
```

Renderiza em `.overleaf/pages/page-NN.png` (poppler roda no container, o host não
precisa ter). Leia os PNGs quando a mudança afetar layout: tabela larga, figura
flutuante, quebra de página, alinhamento de fórmula. Log limpo não prova que a
tabela caiba na coluna.

## Provar que uma reescrita mecânica não mudou o resultado

Para mudanças que deveriam ser invisíveis no PDF (troca de escapes de acento por
UTF-8, normalização de espaço, reordenação de pacotes):

```bash
bin/overleaf text --out /tmp/antes.txt     # com o arquivo original
# ... aplique a mudança e recompile ...
bin/overleaf text --out /tmp/depois.txt
diff /tmp/antes.txt /tmp/depois.txt        # deve sair vazio
```

Diff vazio é a evidência de que só a fonte mudou. Se sair diferença, a mudança
não era mecânica.

## O que o `lint` cobre

- **Nenhum travessão em prosa.** `---`, `--`, `—` e `–` são proibidos, inclusive
  em intervalo numérico: escreva "de 50 a 60 ms". Comentários (`%`) e os
  ambientes `verbatim`, `lstlisting`, `minted`, `Verbatim`, `alltt` e
  `tikzpicture` são isentos, e o argumento de `\url`, `\href`, `\path`, `\verb`
  e `\lstinline` é ignorado. O `tikzpicture` entra na lista porque `--` ali é
  operador de caminho, não prosa; o custo é que a prosa dentro de um `\node`
  deixa de ser verificada.
- **Chaves balanceadas.** Conta `{` contra `}` ignorando os escapados. Esse é o
  detector do acidente clássico: um regex com chave opcional é guloso e come a
  chave de fechamento, transformando `state={Piauí},` em `state={Piauí,` e
  quebrando o bloco inteiro sem erro óbvio de compilação.

`chktex` também está instalado no container, para checagem de estilo mais ampla:

```bash
docker exec -w /tmp/tempest-overleaf/<project_id> tempest-overleaf chktex main.tex
```

## Ao editar o `.tex` por script

Scripts de reescrita em massa devem **abortar quando alguma substituição não
casar exatamente uma vez**. Substituição parcial silenciosa é o pior modo de
falha: o documento continua compilando e a incoerência só aparece na revisão
humana. Rode `bin/overleaf lint` e o diff da camada de texto depois de qualquer
script desses.

Como enviar o resultado para o Overleaf está na skill `overleaf-project`.
