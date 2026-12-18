---
titulo: "Servidor HTTP com FastAPI"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "4 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Módulos 1 e 2"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Servidor HTTP com FastAPI

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Criar uma API com rotas para os métodos `GET`, `POST` e `DELETE`.
- Receber dados pelo caminho, pelos parâmetros de consulta e pelo corpo, com validação automática.
- Responder com o status certo para cada situação e testar a API sem precisar de interface.

---

## 1. Mapa do conceito

### O que é

No módulo 1, você foi o cliente. Agora, você escreve o **servidor**: um programa que fica esperando requisições em uma porta e,
para cada uma, decide o que responder. Cada combinação de método e caminho, como `GET /api/cardapio`, é uma **rota**, ligada a
uma função Python.

```mermaid
flowchart TD
    C[Cliente: navegador, curl, bot] -->|GET /api/cardapio/3| U[Uvicorn na porta 8000]
    U --> F[FastAPI escolhe a rota]
    F --> V{Dados válidos?}
    V -->|não| E[422 com o erro]
    V -->|sim| R[Sua função]
    R --> S[200, 201, 204 ou 404]
```

O **FastAPI** é o framework que liga rotas a funções. O **Uvicorn** é o programa que abre a porta e entrega as requisições ao
FastAPI. Os dois são muito usados na Pi Júnior.

### Por que importa na Pi Júnior

Quase todo projeto tem um servidor no meio: o chatbot recebe mensagens por uma rota, o painel busca dados de outra, e um parceiro
manda avisos para uma terceira. Saber escrever, validar e testar rotas é a base de todos eles.

### Como se conecta com o resto

- **Vem antes:** os módulos 1 (métodos, status, JSON) e 2 (o site da Cantina).
- **Vem depois:** no módulo 4, o chatbot é uma rota a mais em um servidor como este.

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| Rota | A ligação entre um método e um caminho e a função que responde. |
| Parâmetro de caminho | Uma parte variável do caminho, como o `3` em `/api/cardapio/3`. |
| Parâmetro de consulta | Um filtro opcional depois do `?`, como `?preco_max=40`. |
| Corpo | Os dados enviados em um `POST`, quase sempre em JSON. |
| Modelo (Pydantic) | Uma classe que descreve o formato esperado do corpo e valida os dados. |
| `HTTPException` | O jeito de interromper a função e responder um erro, como 404. |
| OpenAPI (`/docs`) | A documentação interativa que o FastAPI gera sozinho a partir das rotas. |

---

## 2. Mínimo para começar

### O essencial

- **Uma rota é uma função com um decorador.** Os parâmetros da função viram parâmetros da requisição, e o tipo deles é validado.
- **Status certo para cada caso:** `200` leu, `201` criou, `204` apagou sem corpo, `404` não achou, `422` dados inválidos.
- **Pydantic valida o corpo.** Se faltar um campo ou o tipo estiver errado, o FastAPI responde `422` sozinho, antes da sua função.
- **`/docs` testa tudo pelo navegador**, e o `curl` testa pelo terminal.
- **Dados em memória somem** quando o servidor reinicia. Neste módulo, isso é aceitável.

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Exemplo")
TAREFAS = {1: {"id": 1, "titulo": "Comprar café"}}


class NovaTarefa(BaseModel):
    titulo: str = Field(min_length=3)


@app.get("/api/tarefas/{tarefa_id}")
def ver_tarefa(tarefa_id: int):
    if tarefa_id not in TAREFAS:
        raise HTTPException(status_code=404, detail="tarefa não encontrada")
    return TAREFAS[tarefa_id]


@app.post("/api/tarefas", status_code=201)
def criar_tarefa(tarefa: NovaTarefa):
    novo_id = max(TAREFAS, default=0) + 1
    TAREFAS[novo_id] = {"id": novo_id, "titulo": tarefa.titulo}
    return TAREFAS[novo_id]
```

```bash
curl -i http://localhost:8000/api/tarefas/99
curl -i -X POST http://localhost:8000/api/tarefas \
     -H "Content-Type: application/json" -d '{"titulo": "Lavar a louça"}'
```

### Preparação do ambiente

Crie a branch do módulo a partir da branch do módulo 2 e prepare o projeto:

```bash
git switch feat/web-m02-<seu-nome>
git switch -c feat/web-m03-<seu-nome>
mkdir -p entregas/<seu-nome>/web/modulo-03/src
cp -r entregas/<seu-nome>/web/modulo-02/site entregas/<seu-nome>/web/modulo-03/
cd entregas/<seu-nome>/web/modulo-03
uv init --bare --python 3.12
uv add "fastapi[standard]"
```

Salve o exemplo acima em `src/main.py` e rode:

```bash
uv run fastapi dev src/main.py
```

Resultado esperado: em <http://localhost:8000/docs>, aparecem as duas rotas, e `GET /api/tarefas/1` devolve `200`.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    - [Ambientes virtuais Python e uv](https://pijunior-ufmg.github.io/pi-lib/tools/python-uv/): criar o projeto e adicionar
      dependências.
    - [Chrome DevTools](https://pijunior-ufmg.github.io/pi-lib/tools/devtools/): para ver as requisições que o site faz à API.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [FastAPI: Primeiros passos](https://fastapi.tiangolo.com/pt/tutorial/first-steps/) | tutorial oficial | pt | 20 min | A página inteira, com o `/docs`. |
| [FastAPI: Parâmetros de caminho](https://fastapi.tiangolo.com/pt/tutorial/path-params/) e [de consulta](https://fastapi.tiangolo.com/pt/tutorial/query-params/) | tutorial oficial | pt | 30 min | Tipos, valores padrão e parâmetros opcionais. |
| [FastAPI: Corpo da requisição](https://fastapi.tiangolo.com/pt/tutorial/body/) | tutorial oficial | pt | 20 min | Modelos Pydantic e o erro 422. |
| [FastAPI: Manipulação de erros](https://fastapi.tiangolo.com/pt/tutorial/handling-errors/) | tutorial oficial | pt | 15 min | `HTTPException`. |
| [FastAPI: Arquivos estáticos](https://fastapi.tiangolo.com/pt/tutorial/static-files/) | tutorial oficial | pt | 5 min | `app.mount` com `StaticFiles`. |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

O site da Cantina ficou bom, mas o cardápio é um arquivo, e os pedidos chegam por telefone. O dono quer uma API: o site busca o
cardápio nela, e, no próximo módulo, o chatbot vai registrar pedidos por ela.

### Enunciado

Crie a API da Cantina da Praça com FastAPI, com cardápio e pedidos, e faça o mesmo servidor entregar o site do módulo 2.

### Requisitos e restrições

- **Cardápio:** `GET /api/cardapio` lista os pratos e aceita um filtro opcional, como `categoria` ou `preco_max`.
  `GET /api/cardapio/{id}` devolve um prato ou `404`.
- **Pedidos:** `POST /api/pedidos` recebe o nome do cliente e uma lista de itens (prato e quantidade), calcula o total e responde
  `201`. `GET /api/pedidos/{id}` mostra o pedido, e `DELETE /api/pedidos/{id}` cancela, com `204`.
- Pedido com prato inexistente, quantidade zero ou negativa, ou sem itens, é recusado com um status 4xx e uma mensagem clara.
- O site do módulo 2 é servido pela mesma aplicação, na raiz `/`, e passa a buscar o cardápio em `/api/cardapio`.
- Dados em memória (dicionários Python). Sem banco de dados.
- Um script `src/testa_api.py`, com `requests`, faz as chamadas principais e mostra o status de cada uma, incluindo os erros.
- Tempo sugerido: 3 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Comece por `GET /api/cardapio`, com os pratos do seu `cardapio.json`, e teste no `/docs`. Uma rota funcionando de ponta a
    ponta vale mais do que cinco pela metade.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    Um modelo Pydantic pode conter uma lista de outro modelo, como `itens: list[ItemPedido]`. Com `Field`, você exige quantidade
    maior que zero e uma lista com pelo menos um item, sem escrever nenhum `if`.

??? tip "Pista 3: um ponto de atenção"
    A ordem importa: monte os arquivos estáticos na raiz **depois** de declarar as rotas da API. Se montar antes, o `/` captura
    tudo, e `/api/cardapio` passa a responder `404`.

### Critérios de pronto

O desafio está concluído quando:

- [ ] As cinco rotas respondem pelo `/docs` e pelo `curl`.
- [ ] Os casos de erro respondem 4xx com mensagem: prato inexistente, quantidade inválida, pedido vazio e pedido inexistente.
- [ ] O site abre em <http://localhost:8000> e mostra o cardápio que vem da API.
- [ ] O `testa_api.py` roda do início ao fim e mostra o status de cada chamada.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** troque o formulário de contato do site por um formulário de pedido que faz `POST` na sua API.

---

## 4. Pergunta de pesquisa

### A pergunta

O que é CORS? Se o seu site estivesse em `localhost:5500` e a API em `localhost:8000`, o que aconteceria com o `fetch`, e por que
o `curl` não tem esse problema?

### Por que essa pergunta

Separar o site da API é comum em projetos reais, e o primeiro erro que aparece quase sempre é de CORS. Entender a causa evita
"soluções" que abrem a API para qualquer site.

### Por onde começar (opcional)

- Teste: sirva o site do módulo 2 na porta 5500 e aponte o `fetch` para a sua API.
- Leia: [FastAPI: CORS](https://fastapi.tiangolo.com/pt/tutorial/cors/).

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. A API em `src/main.py`, o site em `site/` e o script de teste em `src/testa_api.py`.
2. Um print do `/docs` com as rotas.
3. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-03/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m03-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m03): descrição curta`
- **Nome da nota:** `docs/nota-m03.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-03/
├── docs/
│   └── nota-m03.md
├── src/
│   ├── main.py
│   └── testa_api.py
├── site/
├── entregaveis/
│   └── docs.png
├── pyproject.toml
├── uv.lock
└── README.md
```

O `README.md` diz como subir a API e rodar o teste.

---

Links verificados em: 18/12/2026
