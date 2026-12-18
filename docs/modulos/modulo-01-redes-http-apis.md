---
titulo: "Redes, HTTP e APIs"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "3 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Python básico e terminal"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Redes, HTTP e APIs

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Descrever o caminho de uma requisição, do endereço digitado até a resposta.
- Ler uma requisição e uma resposta HTTP: método, URL, status, cabeçalhos e corpo.
- Consumir uma API REST com `curl`, com o navegador e com Python.

---

## 1. Mapa do conceito

### O que é

A web é uma conversa entre dois programas. O **cliente** (um navegador, um script Python, um app) faz um pedido, e o **servidor**
responde. A língua dessa conversa é o **HTTP**. É como um balcão de atendimento: você entrega um formulário com o que quer, e
recebe de volta um papel com o resultado e um carimbo dizendo se deu certo.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant D as DNS
    participant S as Servidor
    C->>D: Qual é o IP de viacep.com.br?
    D-->>C: 104.21.x.x
    C->>S: GET /ws/30130000/json/ (porta 443, HTTPS)
    S-->>C: 200 OK + JSON com o endereço
```

Quando a resposta é feita para outro **programa** ler, e não uma pessoa, chamamos o servidor de **API**. Em vez de uma página
bonita, ela devolve dados, quase sempre em JSON.

### Por que importa na Pi Júnior

Todo serviço da carta passa por aqui. Um **chatbot** recebe mensagens por HTTP, um **dashboard** busca dados em uma API, e um
**web scraper** é um cliente HTTP que lê páginas feitas para pessoas. Quem lê requisições acha a causa de um erro em minutos.

### Como se conecta com o resto

- **Vem antes:** Python básico e uso do terminal.
- **Vem depois:** o site que busca dados (módulo 2), o servidor que responde a requisições (módulo 3) e a raspagem (módulos 5 e 6).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| IP e porta | O endereço do computador e a "porta" do programa dentro dele, como `127.0.0.1:8000`. |
| DNS | O serviço que traduz um nome, como `viacep.com.br`, em um IP. |
| URL | O endereço completo: protocolo, domínio, caminho e parâmetros. |
| Método | O tipo de pedido: `GET` lê, `POST` cria, `PUT` ou `PATCH` alteram, `DELETE` apaga. |
| Status | O número que diz como foi: 2xx deu certo, 4xx erro de quem pediu, 5xx erro do servidor. |
| Cabeçalho | Informação extra sobre a mensagem, como `Content-Type: application/json`. |
| API REST | Um estilo de API em que cada recurso tem uma URL e os métodos HTTP dizem o que fazer com ele. |

---

## 2. Mínimo para começar

### O essencial

- **Anatomia de uma URL:** `https://viacep.com.br/ws/30130000/json/?campo=1` tem protocolo (`https`), domínio (`viacep.com.br`),
  caminho (`/ws/30130000/json/`) e parâmetros de consulta (`?campo=1`).
- **Uma requisição** tem método, URL, cabeçalhos e, às vezes, um corpo. **Uma resposta** tem status, cabeçalhos e corpo.
- **HTTP não guarda memória:** cada requisição chega sozinha. Para o servidor "lembrar" de você, o cliente reenvia algo a cada
  pedido, como um cookie ou um token.
- **HTTPS** é HTTP com criptografia. Ninguém no caminho consegue ler o conteúdo, mas o domínio continua visível.
- **REST na prática:** `GET /pedidos` lista, `GET /pedidos/7` mostra um, `POST /pedidos` cria, `DELETE /pedidos/7` apaga.
- **Três jeitos de fazer a mesma requisição:** a aba **Network** do navegador, o `curl` no terminal e o `requests` no Python.

```bash
curl -i https://viacep.com.br/ws/30130000/json/      # -i mostra status e cabeçalhos
curl -s -o /dev/null -w "%{http_code}\n" https://viacep.com.br/ws/00000/json/
```

```python
import requests

resposta = requests.get("https://viacep.com.br/ws/30130000/json/", timeout=10)
print(resposta.status_code, resposta.headers["Content-Type"])
print(resposta.json()["logradouro"])
```

### Preparação do ambiente

Crie a pasta do módulo e instale o `requests`:

```bash
mkdir -p entregas/<seu-nome>/web/modulo-01/src
cd entregas/<seu-nome>/web/modulo-01
uv init --bare --python 3.12
uv add requests
uv run python -c "import requests; print(requests.get('https://viacep.com.br/ws/30130000/json/', timeout=10).status_code)"
```

Resultado esperado: `200`.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    [Chrome DevTools](https://pijunior-ufmg.github.io/pi-lib/tools/devtools/), seções 3 a 5: abrir a aba **Network**, filtrar
    requisições e ler os detalhes de cada uma, inclusive uma requisição `GET` com parâmetros.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [MDN: Como a Web funciona](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works) | tutorial | pt | 15 min | A página inteira: cliente, servidor, DNS e pacotes. |
| [MDN: Uma visão geral do HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Guides/Overview) | documentação | pt | 20 min | "Mensagens HTTP" e "HTTP é sem estado, mas não sem sessão". |
| [MDN: Códigos de status](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status) | referência | pt | 10 min | Os grupos 2xx a 5xx, e os códigos 200, 201, 301, 400, 401, 404, 429 e 500. |
| [Requests: Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) | documentação oficial | en | 20 min | "Make a Request", "Passing Parameters In URLs", "JSON Response Content" e "Timeouts". |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

A Cantina da Praça quer um cadastro de clientes que preencha o endereço a partir do CEP. Antes de escolher uma API, a equipe
precisa saber como ela se comporta: o que devolve quando dá certo, quando o CEP não existe e quando o pedido vem errado.

### Enunciado

Produza um **relatório de investigação** de duas APIs públicas de CEP, a [ViaCEP](https://viacep.com.br/) e a
[BrasilAPI](https://brasilapi.com.br/docs), e um script Python que consulte um CEP e trate os erros.

### Requisitos e restrições

- Para cada API, registre ao menos três situações: CEP válido, CEP inexistente e CEP em formato inválido. Anote o método, a URL,
  o status, o `Content-Type` e um trecho do corpo de cada uma.
- Faça pelo menos uma das requisições pela aba **Network** do navegador (com print) e as outras com `curl` ou Python.
- Explique o caminho da requisição: o que o DNS devolveu para o domínio e qual porta foi usada.
- O script `src/consulta_cep.py` recebe um CEP, consulta uma das APIs e mostra o endereço ou uma mensagem clara para cada tipo de
  erro, inclusive falta de internet e demora na resposta.
- Ao final, recomende uma das APIs para a Cantina, com base no que você observou.
- Tempo sugerido: 2 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Comece pelo navegador: abra a URL da API direto na barra de endereço, com a aba Network aberta. Depois, repita a mesma
    requisição no terminal e compare o que cada ferramenta mostra.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    O `curl` tem opções para mostrar só os cabeçalhos, só o status ou o caminho inteiro da conexão. Para o DNS, procure os
    comandos `dig` ou `nslookup`.

??? tip "Pista 3: um ponto de atenção"
    As duas APIs **não** tratam o CEP inexistente do mesmo jeito: uma responde com sucesso e avisa o erro dentro do corpo. Seu
    script precisa olhar o status **e** o conteúdo. E sem `timeout`, o `requests` pode esperar para sempre.

### Critérios de pronto

O desafio está concluído quando:

- [ ] O relatório tem as seis situações (três por API), com método, URL, status, `Content-Type` e corpo.
- [ ] Há ao menos um print da aba Network e a explicação de DNS e porta.
- [ ] O script mostra o endereço de um CEP válido e mensagens diferentes para CEP inexistente, formato inválido e falha de rede.
- [ ] A recomendação de API está justificada pelo que foi observado.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** quando uma API falhar, faça o script tentar a outra.

---

## 4. Pergunta de pesquisa

### A pergunta

Quando uma API deve responder com erro no status HTTP, como 404, e quando faz sentido responder 200 com o erro no corpo? Quais
problemas cada escolha causa para quem consome a API?

### Por que essa pergunta

No módulo 3, você vai escrever uma API. A forma de sinalizar erros define o trabalho de todo mundo que usar o seu serviço.

### Por onde começar (opcional)

- Palavras-chave para buscar: `REST error status codes`, `problem details RFC 9457`, `API error handling best practices`.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. O relatório em `entregaveis/relatorio-ceps.md`, com os prints, e o script em `src/consulta_cep.py`.
2. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-01/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m01-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m01): descrição curta`
- **Nome da nota:** `docs/nota-m01.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-01/
├── docs/
│   └── nota-m01.md
├── src/
│   └── consulta_cep.py
├── entregaveis/
│   ├── relatorio-ceps.md
│   └── network.png
├── pyproject.toml
├── uv.lock
└── README.md
```

O `README.md` diz como rodar o script, por exemplo: `uv sync` e `uv run src/consulta_cep.py 30130000`.

---

Links verificados em: 18/12/2026
