---
name: overleaf-project
description: Manipular um projeto do Overleaf self-hosted (listar, selecionar, baixar, editar, enviar, compilar) pela CLI bin/overleaf, sem depender do navegador. Use quando a tarefa envolver ler ou alterar arquivos de um projeto Overleaf, trocar de projeto ativo, subir .tex/.bib/figuras, ou compilar no servidor.
---

# Overleaf self-hosted pela CLI

A stack Overleaf CE roda em Docker neste repositório. A CLI `bin/overleaf`
(Python 3, só stdlib, nada para instalar) fala com ela por dois canais: HTTP
contra o serviço web e `docker exec` contra os containers.

## Regra principal

**Nunca edite o projeto pelo navegador.** Automatizar o editor CodeMirror é
inconfiável: o Chrome bloqueia escrita no clipboard, então `Ctrl+V` cola o
clipboard do sistema operacional em vez do conteúdo pretendido, e a edição sai
truncada ou embaralhada sem aviso.

O fluxo confiável é: baixar, editar no disco, compilar local, enviar por upload
com sobrescrita.

## Fluxo de trabalho

```bash
bin/overleaf whoami                  # sessão válida? (rc=1 se não)
bin/overleaf login                   # autentica e grava cookie em .overleaf/
bin/overleaf projects                # lista id + nome; '*' marca o ativo
bin/overleaf use periodic            # seleciona por nome exato ou por id
bin/overleaf pull                    # baixa o zip e extrai em work/
# ... edite work/main.tex com as ferramentas normais de arquivo ...
bin/overleaf build                   # compila DENTRO do container (rápido)
bin/overleaf sync work/main.tex      # envia (sobrescreve) e compila no servidor
```

`bin/overleaf build` não toca o projeto remoto nem precisa de sessão: use-o para
iterar. Só chame `sync` (ou `push` + `compile`) quando a versão local já
compilar limpa. Detalhes de verificação do resultado estão na skill
`latex-verify`.

## Comandos

| Comando | Efeito |
|---|---|
| `login` | autentica com `OVERLEAF_EMAIL`/`OVERLEAF_PASSWORD` e persiste o cookie |
| `whoami` | valida a sessão, sai com 1 quando caiu |
| `projects` | lista projetos com id (lidos do MongoDB, pois a dashboard é renderizada no cliente) |
| `use <id\|nome>` | grava o projeto ativo em `.overleaf/project` |
| `clone <nome> [--source id]` | copia um projeto num novo, sem trocar o ativo |
| `pull [--force]` | baixa o zip do projeto e extrai em `work/` |
| `push <arquivos...> [--to caminho]` | upload com sobrescrita; cria pastas remotas que faltarem |
| `compile [--draft]` | compila no servidor, salva `output.pdf` e `output.log` em `.overleaf/out/` |
| `sync <arquivos...>` | `push` seguido de `compile` |
| `build [--main main.tex] [--engine pdflatex] [--verbose]` | compila `work/` no container via latexmk |
| `open` | imprime a URL do projeto ativo |
| `set-password <senha> [--email x]` | grava o hash bcrypt direto no MongoDB |

## Configuração

Lida de `.env` na raiz, sobreponível por variável de ambiente real:

| Variável | Default | Função |
|---|---|---|
| `OVERLEAF_SITE_URL` | `http://localhost:$OVERLEAF_PORT` | base das requisições HTTP |
| `OVERLEAF_EMAIL` | `$OVERLEAF_ADMIN_EMAIL` | usuário do login |
| `OVERLEAF_PASSWORD` | vazio | senha do login |
| `OVERLEAF_PROJECT_ID` | `.overleaf/project` | projeto ativo |
| `OVERLEAF_WORKDIR` | `work` | cópia local dos arquivos |
| `OVERLEAF_CONTAINER` | `tempest-overleaf` | container da aplicação |
| `OVERLEAF_MONGO_CONTAINER` | `tempest-overleaf-mongo` | container do banco |

Override pontual sem editar arquivo:

```bash
OVERLEAF_WORKDIR=outra-pasta bin/overleaf build
```

## Armadilhas conhecidas

- **Sessão expira.** Qualquer comando HTTP falha com `session may have expired`.
  `pull`, `push`, `compile` e `sync` tentam relogar sozinhos; se
  `OVERLEAF_PASSWORD` não estiver no `.env` isso é impossível e o comando falha
  pedindo credencial. Nesse caso peça a senha ao usuário em vez de tentar
  contornar pelo navegador.
- **Sem credencial nenhuma.** `set-password` grava o hash bcrypt (o mesmo que a
  aplicação gravaria, custo 12) direto no MongoDB, porque o Overleaf CE não tem
  script de troca de senha não interativa. É a única forma de destravar setup
  desassistido, e muda a senha real do usuário: confirme antes de rodar.
- **`pull` recusa diretório não vazio** sem `--force`, para não apagar edição
  local que nunca foi enviada.
- **Upload sobrescreve pelo nome** dentro da pasta de destino. Enviar
  `work/sub/a.tex` cria `/sub/a.tex` no projeto; para mandar para outro lugar use
  `--to`.
- **Projetos podem ter nome repetido.** `use` aborta em nome ambíguo e mostra os
  ids; escolha pelo id.
- **`build` copia o diretório de trabalho inteiro** para
  `/tmp/tempest-overleaf/<project_id>` no container e apaga o que estava lá.
  Arquivos que só existem no container somem entre builds.

## Onde ficam os artefatos

```text
.overleaf/
├── cookies.txt        sessão (modo 600)
├── project            id do projeto ativo
├── out/               main.pdf, main.log, output.pdf, output.log, main.txt
└── pages/             page-01.png, page-02.png ...
work/                  cópia local dos arquivos do projeto
```

Tudo isso é git ignored.
