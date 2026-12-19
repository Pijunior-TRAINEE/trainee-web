# A trilha

Três etapas, seis módulos e cerca de **24 horas**. Siga a ordem: cada módulo usa o que o anterior ensinou.

```mermaid
flowchart LR
    subgraph E1[Etapa 1: Como a web funciona]
        M1[1. Redes, HTTP<br/>e APIs] --> M2[2. Construção<br/>de sites]
    end
    subgraph E2[Etapa 2: Servidor e chatbot]
        M3[3. Servidor<br/>HTTP] --> M4[4. Chatbot de<br/>WhatsApp]
    end
    subgraph E3[Etapa 3: Raspagem de dados]
        M5[5. Introdução<br/>à raspagem] --> M6[6. Estratégias<br/>de raspagem]
    end
    E1 --> E2
    E1 --> E3
```

## Os módulos

| Etapa | Módulo | O que você entrega | Tempo |
|---|---|---|---|
| 1 | 1. [Redes, HTTP e APIs](modulo-01-redes-http-apis.md) | Um relatório de investigação de requisições reais | 3 h |
| 1 | 2. [Construção de sites](modulo-02-construcao-de-sites.md) | O site da Cantina, com cardápio carregado de um JSON | 4 h |
| 2 | 3. [Servidor HTTP com FastAPI](modulo-03-servidor-http.md) | A API de cardápio e pedidos, servindo também o site | 4 h |
| 2 | 4. [Chatbot de WhatsApp](modulo-04-chatbot.md) | Um bot que recebe pedidos pelo simulador | 5 h |
| 3 | 5. [Introdução à raspagem](modulo-05-introducao-raspagem.md) | Uma tabela com os restaurantes do site de treino | 3 h |
| 3 | 6. [Estratégias de raspagem](modulo-06-estrategias-raspagem.md) | Os cardápios coletados de três jeitos, comparados | 5 h |

As etapas 2 e 3 são independentes. Se travar em uma, avance na outra e peça ajuda.

## O que você leva para qualquer projeto

| Pergunta | Módulo |
|---|---|
| O que acontece entre o clique e a página na tela? | 1 |
| Como uma página busca dados sem recarregar? | 2 |
| Como receber e responder requisições, com erros claros? | 3 |
| Como um serviço avisa o meu sistema que algo aconteceu? | 4 |
| Posso coletar estes dados? Como, sem prejudicar o site? | 5 |
| Qual é o jeito mais simples e estável de coletar? | 6 |

## Para ir além da trilha

A Pi lib tem os fundamentos de [HTML e CSS](https://pijunior-ufmg.github.io/pi-lib/fundamentos/html-css/) e
[JavaScript](https://pijunior-ufmg.github.io/pi-lib/fundamentos/javascript/). Os guias de aprofundamento em Web estão em preparação.

Dois projetos conceito da Pi Júnior aplicam esta trilha em escala real:

| Projeto | O que mostra | Módulos |
|---|---|---|
| [Pi-Importadora](https://pijunior-ufmg.github.io/pi-lib/poc/piimportadora/) | Um chatbot de WhatsApp completo: webhook, resposta imediata e em segundo plano, máquina de estados e agentes de IA | 4 |
| [Pi-Delivery](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/) | Coleta de cardápios em uma plataforma real: mapeamento da API interna, três vias de coleta, ETL e classificação com IA | 5 e 6 |
