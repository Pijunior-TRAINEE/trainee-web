# trainee-web

Material didático (MkDocs, tema Material) e repositório de entregas do Programa de Trainee da diretoria de Projetos da **Pi Júnior UFMG**, trilha de **Web**.

Em seis módulos (cerca de 24 horas), divididos em três etapas, o trainee entende como a web funciona e usa isso para construir e coletar, sempre para um cliente fictício, a **Cantina da Praça**:

1. **Como a web funciona:** redes, HTTP e APIs; construção de sites com HTML, CSS e JavaScript.
2. **Servidor e chatbot:** uma API com FastAPI e um chatbot de WhatsApp, testado em um simulador.
3. **Raspagem de dados:** coleta com `requests` e BeautifulSoup, e depois pela API interna e com Playwright, em um site de treino.

Acesse o conteúdo formatado online: **[trainee-web](https://pijunior-trainee.github.io/trainee-web/).**

---

## Como entregar suas atividades (Fluxo de Fork + Pull Request)

Você **não** deve alterar os arquivos de `docs/`, `simulador/` e `site-treino/`. Todas as suas entregas ficam isoladas na sua pasta pessoal em `entregas/`.

### Padrão de entregas

| Item | Padrão |
|---|---|
| Pasta | `entregas/<seu-nome>/web/modulo-0X/`, uma por módulo |
| Nota | `docs/nota-m0X.md` |
| Branch | `feat/web-m0X-<seu-nome>` |
| Commit e título do PR | `feat(web-m0X): descrição curta` |
| Ambiente Python | `uv`, Python `>=3.12` |

`<seu-nome>` é `nome-sobrenome`, em minúsculas e sem acentos.

### Passo a passo

1. **Faça um Fork** deste repositório para a sua conta pessoal do GitHub.
2. **Clone o seu fork** e crie uma branch para o módulo que vai entregar:

   ```bash
   git clone https://github.com/<seu-usuario>/trainee-web.git
   cd trainee-web
   git switch -c feat/web-m01-<seu-nome>
   ```

3. **Crie a pasta do módulo** em `entregas/<seu-nome>/web/modulo-0X/`:

   ```text
   entregas/<seu-nome>/web/modulo-0X/
   ├── docs/nota-m0X.md          # Sua nota
   ├── src/                      # Código, quando houver
   ├── entregaveis/              # Prints, CSVs e relatórios
   ├── pyproject.toml            # Dependências com uv, quando houver código Python
   └── README.md                 # Como rodar
   ```

4. **Commit e Push** seguindo Conventional Commits:

   ```bash
   git add entregas/<seu-nome>/
   git commit -m "feat(web-m01): adiciona entrega do módulo 01"
   git push -u origin feat/web-m01-<seu-nome>
   ```

5. **Abra um Pull Request** da sua branch para a `main` do repositório oficial da Pi Júnior, preenchendo o template de PR.
6. **Nos módulos 3 e 4, crie a nova branch a partir da anterior**, porque eles continuam o código do módulo anterior:

   ```bash
   git switch feat/web-m02-<seu-nome>
   git switch -c feat/web-m03-<seu-nome>
   ```

> O entregável é **criado por você**: não há arquivo pronto para baixar.
> **Nunca crie uma pasta `.git` dentro da sua entrega** (gera um submódulo quebrado no PR).

> Arquivos `.env` e bancos `.sqlite3` **nunca** entram no Git.

### Como é o retorno

Não há nota numérica. Quem corrige olha a **completude** da entrega e deixa **comentários** sobre pontos específicos.

### As duas ferramentas da trilha

Programas prontos, só com a biblioteca padrão do Python. Rode a partir da raiz do repositório:

| Ferramenta | Comando | Endereço | Módulo |
|---|---|---|---|
| Simulador de WhatsApp | `python3 simulador/servidor.py` | <http://localhost:3001> | 4 |
| Pi Delivery (site de treino) | `python3 site-treino/servidor.py` | <http://localhost:8001> | 5 e 6 |

O simulador envia as mensagens para `http://localhost:8000/whatsapp`. Para mudar, use `--bot <url>`. Os dois usam dados fictícios.

### Rodar a documentação localmente (com uv)

```bash
uv sync
uv run mkdocs serve
```

O site abre em `http://127.0.0.1:8000`. Para validar o build exatamente como a CI faz:

```bash
uv run mkdocs build --strict
```

> A documentação e o bot do módulo 4 usam a porta 8000. Para ter os dois ao mesmo tempo, rode `uv run mkdocs serve -a 127.0.0.1:8080`.

### Material de apoio

O conteúdo de base (HTML e CSS, JavaScript, DevTools, Python, `uv`, Git…) fica na [**Pi lib**](https://pijunior-ufmg.github.io/pi-lib/). Cada módulo indica o que ler em "Material de apoio na Pi lib".

---

### Estrutura do repositório

```text
.
├── .github/                  # Workflows de CI/Pages e template de Pull Request (entregas)
├── docs/                     # Material didático publicado no GitHub Pages (não alterar nas entregas)
│   ├── index.md              # Visão geral, preparação do ambiente e como entregar
│   ├── modelo-nota.md        # Modelo da nota e como é o retorno
│   └── modulos/              # Visão geral e módulos 1 a 6
├── simulador/                # Simulador de WhatsApp (módulo 4; não alterar nas entregas)
├── site-treino/              # Pi Delivery, site de treino para raspagem (módulos 5 e 6; não alterar)
├── entregas/                 # Exclusivo para as entregas dos trainees via Fork + PR
├── interno/                  # Material da equipe (não publicado no site)
│   ├── template-modulo-pi.md # Template para escrever módulos
│   ├── checklist-modulo.md   # Checklist de PR para autores de módulo
│   ├── pendencias.md         # Pendências antes de publicar
│   ├── respostas-pesquisa.exemplo.md
│   ├── respostas-pesquisa.md # Gabarito (local, ignorado pelo Git)
│   └── mapa-projetos.md      # Guia de leitura dos projetos (local, ignorado pelo Git)
├── mkdocs.yml                # Configuração do MkDocs
├── pyproject.toml            # Dependências do site (uv)
├── uv.lock
└── README.md
```

> **`interno/` é material da equipe.** Não é publicado pelo MkDocs. `respostas-pesquisa.md` (gabarito) e `mapa-projetos.md` (caminhos de repositórios privados) são ignorados pelo Git e **nunca** devem ser commitados.

## Escrevendo um novo módulo

1. Copie `interno/template-modulo-pi.md` para `docs/modulos/`.
2. Preencha o frontmatter e as seções obrigatórias.
3. Adicione o módulo ao `nav` do `mkdocs.yml` e rode `uv run mkdocs build --strict`.
4. Abra o PR de autoria usando `interno/checklist-modulo.md`.
