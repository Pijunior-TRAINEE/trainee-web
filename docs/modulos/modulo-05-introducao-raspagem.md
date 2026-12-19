---
titulo: "Introdução à raspagem de dados"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "3 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Módulos 1 e 2"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Introdução à raspagem de dados

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Decidir se dá para coletar dados de um site, e de que jeito, antes de escrever código.
- Baixar uma página com `requests` e extrair dados dela com BeautifulSoup e seletores CSS.
- Percorrer várias páginas com pausas e salvar o resultado em CSV.

---

## 1. Mapa do conceito

### O que é

**Raspagem** (*web scraping*) é usar um programa para coletar dados de páginas feitas para pessoas. O programa faz o que o
navegador faz no módulo 1, baixar o HTML, e depois faz o que você fez no módulo 2 ao contrário: em vez de escrever o HTML, ele
lê e tira dele o que interessa.

```mermaid
flowchart LR
    A[Antes: posso coletar?] --> B[Baixar a página<br/>requests]
    B --> C[Ler o HTML<br/>BeautifulSoup]
    C --> D[Extrair com seletores<br/>li.restaurante .nota]
    D --> E[Limpar e salvar<br/>CSV]
    D -->|próxima página| B
```

O primeiro passo não é código. Antes, pergunte: existe uma API oficial ou um arquivo para baixar? O site permite? Os dados são
pessoais? A raspagem é o último recurso, não o primeiro.

### Por que importa na Pi Júnior

Clientes pedem pesquisa de preços, monitoramento de concorrentes e bases de dados que não existem prontas. A Pi Júnior já fez
projetos assim, como o [Pi-Delivery](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/), e o cuidado com o que coletar e como coletar faz parte do serviço, tanto quanto o código.

### Como se conecta com o resto

- **Vem antes:** os módulos 1 (requisições, status e cabeçalhos) e 2 (HTML e seletores CSS).
- **Vem depois:** o módulo 6, com páginas que montam o conteúdo pelo JavaScript.

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| Raspagem | Coletar dados de páginas web com um programa. |
| `robots.txt` | O arquivo em que o site diz quais caminhos robôs não devem acessar. |
| Termos de uso | As regras do site, que podem proibir a coleta automática. |
| LGPD | A lei brasileira que protege dados pessoais, inclusive os publicados na internet. |
| Limite de requisições | O máximo que o site aceita em um intervalo. Acima disso, ele responde `429`. |
| `User-Agent` | O cabeçalho que diz quem está fazendo a requisição. |
| Paginação | Dados divididos em várias páginas, com um link para a próxima. |

---

## 2. Mínimo para começar

### O essencial

- **Antes de raspar, responda quatro perguntas:** existe API ou arquivo oficial? O `robots.txt` e os termos de uso permitem? Há
  dados pessoais? Quantas requisições vou fazer?
- **Seja gentil:** uma requisição por vez, com pausa entre elas, `timeout` e um `User-Agent` que diga quem você é.
- **`select` e `select_one`** usam os mesmos seletores CSS do módulo 2. O DevTools mostra o seletor de qualquer elemento.
- **Links relativos** como `/restaurante/x` precisam virar URLs completas, com `urljoin`.
- **Dados do site são sujos:** "★ 4,7" vira `4.7`, "Novo" vira vazio, e campos que faltam não podem quebrar o programa.

!!! warning "Regra de parada"
    Se o site pedir login, mostrar captcha, bloquear você ou exibir dados pessoais, **pare** e converse com a sua mentoria. 

```python
import requests
from bs4 import BeautifulSoup

sessao = requests.Session()
sessao.headers["User-Agent"] = "trainee-pi-junior (estudo)"

resposta = sessao.get("http://localhost:8001/", timeout=10)
resposta.raise_for_status()
sopa = BeautifulSoup(resposta.text, "html.parser")

for card in sopa.select("li.restaurante"):
    nome = card.select_one("h2").get_text(strip=True)
    nota = card.select_one(".nota").get_text(strip=True)
    print(nome, "|", nota)
```

### Preparação do ambiente

Suba o site de treino, na raiz do repositório, e prepare o projeto em outro terminal:

```bash
python3 site-treino/servidor.py
```

```bash
mkdir -p entregas/<seu-nome>/web/modulo-05/src
cd entregas/<seu-nome>/web/modulo-05
uv init --bare --python 3.12
uv add requests beautifulsoup4
```

Salve o exemplo acima em `src/explora.py` e rode `uv run src/explora.py`.

Resultado esperado: cinco linhas, uma por restaurante da primeira página, com nome e nota.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    - [HTML e CSS](https://pijunior-ufmg.github.io/pi-lib/fundamentos/html-css/): seção 4.6, sobre seletores CSS.
    - [Chrome DevTools](https://pijunior-ufmg.github.io/pi-lib/tools/devtools/): para inspecionar o HTML e as requisições do site.
    - [Pi-Delivery: ETL](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/etl/): como um projeto real transforma os dados coletados em CSV limpo. Veja "Os filtros, em
      ordem" e o problema 2, sobre filtros de texto que apagam dados válidos.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [Beautiful Soup: documentação](https://www.crummy.com/software/BeautifulSoup/bs4/doc.ptbr/) | documentação oficial | pt | 30 min | "Navegando pela árvore", `find_all` e "Seletores CSS". |
| [Google: Introdução ao robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro?hl=pt-br) | documentação | pt | 10 min | O que o arquivo faz e o que ele não garante. |
| [ANPD: Autoridade Nacional de Proteção de Dados](https://www.gov.br/anpd/pt-br) | site oficial | pt | 15 min | O que é dado pessoal e os princípios da LGPD. |
| [MDN: 429 Too Many Requests](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status/429) | referência | pt | 5 min | O status e o cabeçalho `Retry-After`. |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

A Cantina quer entrar em um app de delivery e precisa saber com quem vai competir: quais restaurantes estão lá, de que tipo, com
que nota e quanto cobram de entrega. O **Pi Delivery**, o site de treino do repositório, faz o papel desse app.

### Enunciado

Colete a lista de todos os restaurantes do Pi Delivery e salve em um CSV limpo, pronto para análise.

### Requisitos e restrições

- Antes do código, escreva em `entregaveis/analise-previa.md` as respostas às quatro perguntas do "essencial" para o Pi Delivery,
  incluindo o que o `robots.txt` dele diz.
- O programa percorre **todas** as páginas da lista seguindo o link de próxima página, sem saber quantas são.
- O CSV tem, para cada restaurante: identificador, nome, categoria, nota (número ou vazio), tempo de entrega, taxa de entrega
  (número), se está aberto e a URL completa da página dele.
- Respeite o `robots.txt` e a pausa que ele pede. Use `User-Agent` e `timeout`.
- Um campo faltando ou estranho em um restaurante não derruba o programa.
- Tempo sugerido: 2 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Abra o site, clique com o botão direito em um restaurante e use **Inspecionar**. Anote quais classes guardam cada dado. Só
    depois escreva o código, uma informação de cada vez.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    `urllib.parse.urljoin(url_atual, href)` monta a URL completa a partir de um link relativo. E o `csv.DictWriter` grava uma
    lista de dicionários direto em CSV.

??? tip "Pista 3: um ponto de atenção"
    Nem todo restaurante tem nota, e nem todo está aberto. A taxa pode vir como "Entrega grátis". Se o site responder `429`, você foi rápido
    demais: leia o cabeçalho `Retry-After` e espere esse tempo.

### Critérios de pronto

O desafio está concluído quando:

- [ ] A análise prévia responde às quatro perguntas, com o que o `robots.txt` diz.
- [ ] O CSV tem todos os restaurantes do site, sem repetições, com nota e taxa como números.
- [ ] O programa não acessa caminhos proibidos e espera entre as requisições.
- [ ] Rodar o programa duas vezes dá o mesmo CSV.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** em vez de seguir o link, descubra o padrão da URL das páginas e explique na nota qual dos dois
jeitos quebraria primeiro se o site mudasse.

---

## 4. Pergunta de pesquisa

### A pergunta

O `robots.txt` é uma lei? Se um site não proíbe nada no `robots.txt`, qualquer coleta está liberada? O que a LGPD diz sobre
coletar dados pessoais que estão públicos na internet, como nomes e telefones em avaliações?

### Por que essa pergunta

Em um projeto real, a primeira pergunta do cliente pode ser "dá para pegar tudo?". A resposta envolve técnica, contrato e lei, e
você precisa saber onde termina cada uma.

### Por onde começar (opcional)

- Palavras-chave para buscar: `robots.txt valor jurídico`, `LGPD dados públicos web scraping`, `legítimo interesse LGPD`.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. A análise prévia, o programa em `src/` e o CSV em `entregaveis/restaurantes.csv`.
2. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-05/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m05-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m05): descrição curta`
- **Nome da nota:** `docs/nota-m05.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-05/
├── docs/
│   └── nota-m05.md
├── src/
│   └── lista_restaurantes.py
├── entregaveis/
│   ├── analise-previa.md
│   └── restaurantes.csv
├── pyproject.toml
├── uv.lock
└── README.md
```

O `README.md` diz como rodar: suba o site de treino e use `uv run src/lista_restaurantes.py`.

---

Links verificados em: 18/12/2026
