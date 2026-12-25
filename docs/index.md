# Trainee Web: da requisição à raspagem

Nesta trilha, você entende o que acontece entre o clique em um link e a página na tela, e usa isso para construir e coletar.
Ao final, você terá feito um site, uma API, um chatbot de WhatsApp e um programa que coleta dados de um site.

Tudo gira em torno de um cliente fictício, a **Cantina da Praça**, um restaurante de Belo Horizonte:

1. **Como a web funciona:** você investiga requisições reais e monta o site da Cantina.
2. **Servidor e chatbot:** você cria a API de pedidos e um chatbot que atende pelo WhatsApp.
3. **Raspagem de dados:** você coleta os cardápios dos concorrentes em um site de delivery.

Comece por [A trilha](modulos/index.md), com os seis módulos e o tempo de cada um.

## Pré-requisitos

- **Python:** funções, dicionários, JSON e exceções (trilha `trainee-python`).
- **Git e GitHub:** branch, commit e Pull Request (trilhas `trainee-git` e `trainee-github`).
- **Terminal:** navegar entre pastas e rodar comandos ([Terminal Bash](https://pijunior-ufmg.github.io/pi-lib/tools/terminal-bash/)).

Não é preciso saber HTML nem JavaScript.

## Preparação do ambiente

No Windows, use o terminal do Ubuntu, dentro do [WSL](https://pijunior-ufmg.github.io/pi-lib/tools/wsl-windows/). Você vai precisar de:

- **Python 3.12 e uv:** veja [Ambientes virtuais Python e uv](https://pijunior-ufmg.github.io/pi-lib/tools/python-uv/).
- **VS Code:** veja [VS Code](https://pijunior-ufmg.github.io/pi-lib/tools/vscode/).
- **Chrome, Edge ou Firefox:** com as ferramentas de desenvolvedor, abertas com `F12`.
- **curl:** confira com `curl --version`. Se faltar, instale com `sudo apt install curl`.

Cada módulo diz quais bibliotecas instalar.

## As duas ferramentas do repositório

O repositório traz dois programas prontos, que só usam a biblioteca padrão do Python. Rode-os a partir da raiz do repositório,
cada um em um terminal.

| Ferramenta | Comando | Endereço | Usada em |
|---|---|---|---|
| **Simulador de WhatsApp** | `python3 simulador/servidor.py` | <http://localhost:3001> | Módulo 4 |
| **Pi Delivery**, site de treino | `python3 site-treino/servidor.py` | <http://localhost:8001> | Módulos 5 e 6 |

Os dois usam dados fictícios. Você pode ler o código deles: são exemplos do que a trilha ensina. Só não altere os arquivos.

## Como entregar

Cada módulo tem a própria pasta e um Pull Request. Não há solução pronta para baixar.

```text
entregas/<seu-nome>/web/modulo-0X/
├── docs/nota-m0X.md          # sua nota (veja o modelo)
├── src/                      # código, quando houver
├── entregaveis/              # prints, CSVs e relatórios
├── pyproject.toml            # dependências com uv, quando houver código Python
└── README.md                 # como rodar
```

- **Branch:** `feat/web-m0X-<seu-nome>`. Os módulos 3 e 4 continuam o código do anterior: crie a branch **a partir da anterior** e
  copie o que for usar para a pasta nova.
- **Commits e título do PR:** `feat(web-m0X): descrição curta`
- **Nunca edite** os arquivos de `docs/`, `simulador/` e `site-treino/`, e nunca crie `.git` dentro da entrega.
- A nota segue o [modelo da nota](modelo-nota.md). O passo a passo de fork e Pull Request está em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/), na Pi lib.

!!! tip "Usar IA para fazer a trilha"
    Pode, desde que você consiga explicar cada linha que entregar. Registre na nota o que pediu e o que precisou corrigir.

## Material de apoio na Pi lib

[HTML e CSS](https://pijunior-ufmg.github.io/pi-lib/fundamentos/html-css/), [JavaScript](https://pijunior-ufmg.github.io/pi-lib/fundamentos/javascript/),
[Chrome DevTools](https://pijunior-ufmg.github.io/pi-lib/tools/devtools/) e [Python](https://pijunior-ufmg.github.io/pi-lib/fundamentos/python/).
Cada módulo indica o que ler.
