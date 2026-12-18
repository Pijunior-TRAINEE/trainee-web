---
titulo: "Construção de sites"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "4 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Módulo 1 (Redes, HTTP e APIs)"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Construção de sites

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Montar uma página com HTML semântico e estilizá-la com CSS, adaptada ao celular.
- Usar JavaScript para buscar dados com `fetch` e desenhá-los na página.
- Ler a estrutura de qualquer site com o inspetor do navegador.

---

## 1. Mapa do conceito

### O que é

Um site é feito de três camadas, cada uma com um papel:

| Camada | Papel | Comparação |
|---|---|---|
| **HTML** | O conteúdo e a estrutura: títulos, listas, links, formulários. | O esqueleto da casa. |
| **CSS** | A aparência: cores, espaços, posição, tamanho em cada tela. | A pintura e os móveis. |
| **JavaScript** | O comportamento: reagir a cliques, buscar dados, mudar a página. | A parte elétrica. |

O navegador baixa o HTML, lê as tags e monta uma árvore de elementos, o **DOM**. O CSS diz como desenhar cada elemento, e o
JavaScript pode alterar o DOM depois que a página abriu.

```mermaid
flowchart LR
    A[index.html] --> D[DOM: árvore de elementos]
    B[estilo.css] --> D
    C[script.js] -->|fetch| J[cardapio.json]
    C -->|altera| D
    D --> T[Página na tela]
```

### Por que importa na Pi Júnior

Muitos projetos têm uma "cara": um painel, um formulário, uma página de produto. E toda raspagem (módulos 5 e 6) depende de ler
HTML: para coletar um preço, você precisa saber em qual elemento ele está e qual seletor o encontra.

### Como se conecta com o resto

- **Vem antes:** o módulo 1, que explica a requisição que o navegador faz ao abrir a página.
- **Vem depois:** no módulo 3, sua API vai servir este site e o cardápio. No módulo 5, os mesmos seletores CSS servem para raspar.

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| Tag e atributo | `<a href="/contato">` é uma tag `a` com o atributo `href`. |
| HTML semântico | Tags que dizem o papel do conteúdo, como `header`, `nav`, `main` e `footer`. |
| Seletor CSS | O padrão que escolhe elementos, como `.preco`, `#menu` ou `li.prato`. |
| Box model | Todo elemento é uma caixa: conteúdo, `padding`, borda e `margin`. |
| Flexbox e Grid | Dois jeitos de posicionar caixas: em uma direção ou em linhas e colunas. |
| DOM | A árvore de elementos que o navegador monta a partir do HTML. |
| `fetch` | A função do JavaScript que faz uma requisição HTTP sem recarregar a página. |

---

## 2. Mínimo para começar

### O essencial

- **O esqueleto de toda página:** `<!DOCTYPE html>`, `<html lang="pt-BR">`, um `<head>` com `charset`, `viewport` e título, e um
  `<body>` com o conteúdo.
- **Separe as camadas:** HTML em um arquivo, CSS em outro (com `<link rel="stylesheet">`) e JavaScript em outro (com
  `<script src="..." defer>`).
- **`class` para estilo, `id` para um elemento único.** Os mesmos seletores servem ao CSS, ao JavaScript e à raspagem.
- **Celular primeiro:** com a meta `viewport`, unidades relativas e uma `@media` para telas largas, o site funciona em qualquer
  tamanho.
- **`fetch` precisa de servidor.** Aberto como arquivo (`file://`), o navegador bloqueia a busca do JSON. Sirva a pasta com
  `python3 -m http.server`.

```javascript
const resposta = await fetch("cardapio.json");
if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
const pratos = await resposta.json();

const lista = document.querySelector("#cardapio");
for (const prato of pratos) {
  const item = document.createElement("li");
  item.textContent = `${prato.nome}: R$ ${prato.preco.toFixed(2)}`;
  lista.append(item);
}
```

### Preparação do ambiente

Crie a pasta do site e sirva-a localmente:

```bash
mkdir -p entregas/<seu-nome>/web/modulo-02/site
cd entregas/<seu-nome>/web/modulo-02/site
echo '<h1>Cantina da Praça</h1>' > index.html
python3 -m http.server 5500
```

Resultado esperado: em <http://localhost:5500>, o título aparece, e o terminal mostra a linha `"GET / HTTP/1.1" 200`.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    - [HTML e CSS](https://pijunior-ufmg.github.io/pi-lib/fundamentos/html-css/): seções 3 e 4 (esqueleto, semântica,
      formulários, seletores, box model, Flexbox, Grid e celular). O guia prático do catálogo é um bom aquecimento.
    - [JavaScript](https://pijunior-ufmg.github.io/pi-lib/fundamentos/javascript/): seções 4.6 a 4.9 (arrays, objetos, JSON,
      DOM, eventos e `fetch`).

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [MDN: Estrutura de documentos e sites](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Structuring_content/Structuring_documents) | tutorial | pt | 20 min | Os elementos semânticos e o exemplo de layout. |
| [MDN: Flexbox](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/CSS_layout/Flexbox) | tutorial | pt | 30 min | `display: flex`, `gap`, `flex-wrap` e alinhamento. |
| [MDN: Usando Fetch](https://developer.mozilla.org/pt-BR/docs/Web/API/Fetch_API/Using_Fetch) | documentação | pt | 20 min | "Fazendo uma requisição" e "Verificando se a busca foi bem-sucedida". |
| [web.dev: Formulários](https://web.dev/learn/forms/) | curso | en | 30 min | Os capítulos de campos, rótulos e validação. |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

A Cantina da Praça ainda não tem site. O dono quer uma página simples, que mostre o cardápio do dia, funcione bem no celular e
receba mensagens de clientes. O cardápio muda toda semana, então ele não quer editar HTML: só um arquivo de dados.

### Enunciado

Construa o site da Cantina da Praça, com o cardápio carregado de um arquivo `cardapio.json` pelo JavaScript.

### Requisitos e restrições

- Use só HTML, CSS e JavaScript, sem frameworks nem bibliotecas.
- A página tem, no mínimo: cabeçalho com nome e navegação, seção "Sobre", seção do cardápio, formulário de contato e rodapé, com
  tags semânticas.
- O `cardapio.json` tem ao menos 6 pratos, cada um com `id`, `nome`, `descricao`, `preco` e `categoria`. O JavaScript busca o
  arquivo e monta os cartões dos pratos.
- Cada prato na página usa classes claras, como `.prato`, `.prato-nome` e `.prato-preco`. Você vai reaproveitar esse padrão.
- Se o JSON não carregar, a página mostra uma mensagem amigável no lugar do cardápio.
- O formulário tem nome, e-mail e mensagem, com rótulos e validação do navegador (`required`, `type="email"`). Ele não precisa
  enviar para lugar nenhum ainda.
- O layout se adapta: uma coluna de pratos no celular e duas ou mais em telas largas.
- Tempo sugerido: 3 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Escreva primeiro só o HTML, sem estilo, e confira se a página faz sentido de cima a baixo. Depois, estilize. Por último,
    troque os pratos escritos à mão pelo `fetch`.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    O modo de dispositivo do DevTools (`Ctrl+Shift+M`) mostra a página em tamanhos de celular. A aba **Network** mostra a
    requisição do `cardapio.json`, com o status.

??? tip "Pista 3: um ponto de atenção"
    Se o cardápio não aparece, olhe a aba **Console**. Os erros mais comuns são abrir o arquivo direto (sem servidor), um
    caminho errado para o JSON e uma vírgula sobrando no JSON. Para pôr texto na página, prefira `textContent` a `innerHTML`.

### Critérios de pronto

O desafio está concluído quando:

- [ ] O site abre pelo servidor local e mostra todas as seções pedidas.
- [ ] Os pratos vêm do `cardapio.json`: mudar o arquivo muda a página, sem mexer no HTML.
- [ ] Com o JSON renomeado, a página mostra a mensagem de erro, não uma área vazia.
- [ ] O layout funciona em 375 px e em 1280 px de largura.
- [ ] O formulário não aceita e-mail inválido nem campos vazios.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** adicione botões que filtram o cardápio por categoria, sem recarregar a página.

---

## 4. Pergunta de pesquisa

### A pergunta

Seu cardápio é montado pelo JavaScript depois que a página abre. O que um programa que baixa só o HTML da página, como um
buscador ou um raspador, enxerga dele? Como um site pode resolver isso?

### Por que essa pergunta

No módulo 6, você vai enfrentar o mesmo problema do outro lado, coletando um cardápio que também é montado pelo JavaScript.

### Por onde começar (opcional)

- Teste: `curl http://localhost:5500` e procure um prato no resultado.
- Palavras-chave para buscar: `client-side rendering vs server-side rendering`, `SEO JavaScript rendering`.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. O site em `site/` e prints da página no celular e no computador.
2. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-02/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m02-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m02): descrição curta`
- **Nome da nota:** `docs/nota-m02.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-02/
├── docs/
│   └── nota-m02.md
├── site/
│   ├── index.html
│   ├── estilo.css
│   ├── script.js
│   └── cardapio.json
├── entregaveis/
│   ├── celular.png
│   └── computador.png
└── README.md
```

O `README.md` diz como abrir o site: `python3 -m http.server 5500 -d site`.

---

Links verificados em: 18/12/2026
