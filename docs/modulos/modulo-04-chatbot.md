---
titulo: "Chatbot de WhatsApp"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "5 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Módulo 3 (Servidor HTTP com FastAPI)"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Chatbot de WhatsApp

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Explicar o que é um webhook e receber um em uma rota do FastAPI.
- Guardar o estado de cada conversa, para o bot saber em que passo cada cliente está.
- Enviar uma mensagem ativa, sem esperar o cliente escrever, chamando a API de outro serviço.

---

## 1. Mapa do conceito

### O que é

Um chatbot de WhatsApp é um servidor HTTP como o do módulo 3. A diferença é quem chama: não é um navegador, e sim a plataforma de
mensagens. Quando um cliente escreve, a plataforma faz um `POST` para uma URL que você cadastrou. Essa chamada se chama
**webhook**: em vez de você perguntar "chegou mensagem?" a cada segundo, a plataforma avisa quando chega.

O bot pode falar de dois jeitos:

- **Resposta passiva:** a resposta HTTP ao webhook já leva a mensagem. Só funciona enquanto o cliente está esperando.
- **Mensagem ativa:** o bot chama a API da plataforma por conta própria, como "seu pedido saiu para entrega".

```mermaid
sequenceDiagram
    participant Cl as Cliente
    participant Si as Simulador (:3001)
    participant Bo as Seu bot (:8000)
    Cl->>Si: "oi"
    Si->>Bo: POST /whatsapp (From, Body)
    Bo-->>Si: {"resposta": ["Olá! ..."]}
    Si-->>Cl: "Olá! ..."
    Note over Bo: minutos depois
    Bo->>Si: POST /api/webhook/receive {to, text}
    Si-->>Cl: "Seu pedido saiu para entrega"
```

Nesta trilha, o papel da plataforma é feito pelo **simulador** do repositório, que segue o formato de webhook da Twilio, um dos
provedores de WhatsApp mais usados.

### Por que importa na Pi Júnior

Chatbots de atendimento são um dos serviços mais pedidos pelos clientes da Pi Júnior. O assistente interno da empresa, o Helper,
e o projeto conceito [Pi-Importadora](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/) seguem esse mesmo desenho: um webhook recebe as mensagens, e um
servidor decide a resposta. E webhooks aparecem em todo lugar:
pagamentos, GitHub, formulários e sistemas de entrega.

### Como se conecta com o resto

- **Vem antes:** o módulo 3, com rotas, validação e testes.
- **Vem depois:** o próximo passo é a [trilha de IA](https://pijunior-trainee.github.io/trainee-ia/), em que um modelo de
  linguagem pode escolher as respostas no lugar das regras fixas.

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| Webhook | Uma requisição HTTP que um serviço faz para o seu sistema quando algo acontece. |
| `From` e `Body` | Os campos do webhook: quem enviou (`whatsapp:+55...`) e o texto da mensagem. |
| Formulário (`form-encoded`) | O formato do corpo do webhook, como o de um formulário HTML, e não JSON. |
| Estado da conversa | O que o bot lembra de cada cliente, como "está escolhendo o prato". |
| Máquina de estados | Um conjunto de etapas e das regras para passar de uma à outra. |
| Mensagem ativa | Uma mensagem que o bot envia sem ter recebido uma antes. |
| TwiML | O formato XML que a Twilio usa para a resposta passiva. O simulador aceita também JSON. |

---

## 2. Mínimo para começar

### O essencial

- **O webhook chega como formulário.** No FastAPI, leia os campos com `Form`, não com um modelo Pydantic.
- **O simulador aceita duas respostas:** JSON `{"resposta": "texto"}` ou `{"resposta": ["msg 1", "msg 2"]}`, ou o XML TwiML da
  Twilio. Comece pelo JSON.
- **Cada cliente tem o próprio estado.** Use o `From` como chave de um dicionário: `sessoes["whatsapp:+5531..."]`.
- **Responda rápido.** A plataforma espera poucos segundos. Tarefas longas vão para depois, com uma mensagem ativa.
- **HTTP não guarda memória** (módulo 1). Por isso o estado fica no seu servidor, não na conversa.

```python
from fastapi import FastAPI, Form

app = FastAPI()
sessoes = {}


@app.post("/whatsapp")
def receber(From: str = Form(...), Body: str = Form("")):
    sessao = sessoes.setdefault(From, {"mensagens": 0})
    sessao["mensagens"] += 1
    return {"resposta": f"Recebi '{Body}'. É a sua mensagem número {sessao['mensagens']}."}
```

Para enviar uma mensagem ativa, faça um `POST` com JSON para o simulador:

```python
import requests

requests.post(
    "http://localhost:3001/api/webhook/receive",
    json={"to": "whatsapp:+5531999990001", "text": "Seu pedido saiu para entrega!"},
    timeout=5,
)
```

### Preparação do ambiente

Crie a branch a partir da do módulo 3, copie a API e suba o simulador e o bot, cada um em um terminal:

```bash
git switch feat/web-m03-<seu-nome>
git switch -c feat/web-m04-<seu-nome>
cp -r entregas/<seu-nome>/web/modulo-03 entregas/<seu-nome>/web/modulo-04
rm entregas/<seu-nome>/web/modulo-04/docs/nota-m03.md

# terminal 1, na raiz do repositório
python3 simulador/servidor.py

# terminal 2, na pasta do módulo, com o exemplo acima em src/bot.py
cd entregas/<seu-nome>/web/modulo-04
uv run fastapi dev src/bot.py
```

Resultado esperado: em <http://localhost:3001>, escreva "oi" para um contato, e o bot responde com o número da mensagem. Se o bot
estiver desligado, o simulador avisa que não conseguiu falar com ele.

!!! note "O endereço do bot"
    O simulador manda as mensagens para `http://localhost:8000/whatsapp`. Para usar outra porta ou caminho, rode
    `python3 simulador/servidor.py --bot http://localhost:<porta>/<caminho>`.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    [Pi-Importadora](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/): um chatbot de vendas completo da Pi Júnior, sobre o mesmo formato de webhook do simulador.

    - [Visão geral, "Arquitetura"](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/#arquitetura): como um bot real separa o recebimento das mensagens da
      decisão da resposta.
    - [Webhook e estados, "Duas formas de responder"](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/webhook-e-estados/#duas-formas-de-responder): resposta
      imediata (TwiML) e resposta depois, pela API, quando a IA demora.
    - [Webhook e estados, "Problemas comuns"](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/webhook-e-estados/#6-problemas-comuns): o que acontece sem validar
      quem enviou a requisição, e por que um cache em memória esquece a conversa.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [GitHub: Sobre webhooks](https://docs.github.com/pt/webhooks/about-webhooks) | documentação | pt | 10 min | O que é um webhook e quando usar. |
| [Twilio: Messaging webhooks](https://www.twilio.com/docs/usage/webhooks/messaging-webhooks) | documentação oficial | en | 15 min | Os campos que chegam (`From`, `Body`) e o que responder. |
| [Twilio: TwiML para mensagens](https://www.twilio.com/docs/messaging/twiml) | documentação oficial | en | 10 min | O formato `<Response><Message>`. |
| [FastAPI: Dados de formulário](https://fastapi.tiangolo.com/pt/tutorial/request-forms/) | tutorial oficial | pt | 10 min | `Form` e por que ele precisa do `python-multipart`. |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

Os clientes da Cantina preferem pedir pelo WhatsApp. Hoje, alguém da equipe lê cada mensagem e anota à mão. O dono quer um bot
que mostre o cardápio, monte o pedido, confirme e avise quando o pedido sair para entrega.

### Enunciado

Construa o bot de pedidos da Cantina da Praça, ligado à sua API do módulo 3 e testado pelo simulador.

### Requisitos e restrições

- O bot recebe o webhook em `POST /whatsapp` e responde pelo formato JSON ou TwiML.
- A conversa tem, no mínimo, estas etapas: saudação com menu, cardápio, escolha de um ou mais pratos com quantidade, confirmação
  e pedido registrado.
- O cardápio vem da sua API do módulo 3, e o pedido confirmado é registrado nela. Bot e API podem ser o mesmo servidor ou dois.
- Duas pessoas conversando ao mesmo tempo não se misturam: teste com dois contatos no simulador.
- Mensagens inesperadas não quebram o bot: ele explica o que espera e oferece um comando para voltar ao início, como `menu`.
- Depois da confirmação, o bot envia **sozinho** uma mensagem ativa, como "Seu pedido saiu para entrega", alguns segundos depois.
- Escolha livre: as palavras, os comandos, o tom e o desenho das etapas são seus. Desenhe o fluxo antes de programar.
- Tempo sugerido: 4 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Desenhe o fluxo em um diagrama de estados (pode ser em mermaid, no README): cada etapa, o que o cliente pode responder e para
    onde vai. Depois, programe uma função `responder(telefone, texto)` que devolve a lista de mensagens, sem FastAPI. Ela é fácil
    de testar sozinha.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    A mensagem ativa não pode travar a resposta ao webhook. Uma `threading.Thread` com `time.sleep` resolve no simulador. Em
    produção, esse trabalho vai para uma fila ou um agendador.

??? tip "Pista 3: um ponto de atenção"
    Pessoas escrevem "Sim", " sim ", "SIM!" e "s". Normalize o texto antes de comparar. E desconfie de tudo que chega no webhook:
    quantidade "mil", prato "99" e mensagens vazias precisam de resposta.

### Critérios de pronto

O desafio está concluído quando:

- [ ] Uma conversa completa, do "oi" à mensagem ativa, funciona no simulador.
- [ ] O pedido confirmado aparece em `GET /api/pedidos/{id}` da sua API.
- [ ] Dois contatos fazendo pedidos ao mesmo tempo recebem respostas certas.
- [ ] Mensagens fora do esperado recebem uma resposta útil, e o bot não devolve erro 500.
- [ ] O README tem o diagrama do fluxo e diz como subir simulador, API e bot.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** guarde as sessões em um arquivo SQLite, para que um pedido pela metade sobreviva a uma reinicialização
do bot.

---

## 4. Pergunta de pesquisa

### A pergunta

Sua rota `/whatsapp` aceita qualquer `POST`. Se ela estivesse na internet, como alguém poderia se passar pela plataforma e fazer
pedidos falsos? Como a Twilio permite verificar que o webhook veio mesmo dela?

### Por que essa pergunta

Em produção, a URL do webhook é pública. Validar a origem é o primeiro cuidado de segurança de qualquer bot.

### Por onde começar (opcional)

- Leia: [Twilio: Webhooks security](https://www.twilio.com/docs/usage/webhooks/webhooks-security).
- Palavras-chave para buscar: `X-Twilio-Signature`, `HMAC webhook signature`.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. O bot em `src/`, junto com a API do módulo 3.
2. Prints de uma conversa completa e de dois contatos ao mesmo tempo.
3. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-04/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m04-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m04): descrição curta`
- **Nome da nota:** `docs/nota-m04.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-04/
├── docs/
│   └── nota-m04.md
├── src/
│   ├── main.py
│   └── bot.py
├── site/
├── entregaveis/
│   ├── conversa.png
│   └── dois-contatos.png
├── pyproject.toml
├── uv.lock
└── README.md
```

O `README.md` tem o diagrama do fluxo e a ordem para subir tudo.

---

Links verificados em: 18/12/2026
