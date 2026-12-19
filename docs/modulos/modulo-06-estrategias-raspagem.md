---
titulo: "Estratégias de raspagem"
trilha: "web"
nivel: "iniciante"
tempo_estimado: "5 horas (estimativa inicial; validar após resolução cronometrada pelo autor)"
pre_requisitos: "Módulo 5 (Introdução à raspagem de dados)"
autor: "Pendente: equipe de conteúdo Pi Júnior"
revisor: "Pendente: revisão humana da equipe Pi Júnior"
atualizado_em: "18/12/2026"
---

# Estratégias de raspagem

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Descobrir de onde vêm os dados de uma página: do HTML, de um JavaScript ou de uma API.
- Coletar a mesma informação de três jeitos: pela API, pelo DOM com Playwright e pela rede com Playwright.
- Comparar as estratégias em tempo, fragilidade e custo, e escolher a mais simples que funciona.

---

## 1. Mapa do conceito

### O que é

No módulo 5, os dados estavam no HTML. Em muitos sites, não estão: a página chega quase vazia, e um JavaScript busca os dados em
uma API e monta o conteúdo, como você fez no módulo 2. Para o `requests`, que não roda JavaScript, a página parece vazia.

Há três saídas, da mais simples à mais pesada:

```mermaid
flowchart TD
    P[O dado está no HTML<br/>que o requests baixa?] -->|sim| A[requests + BeautifulSoup<br/>módulo 5]
    P -->|não| N[Na aba Network, aparece<br/>uma API com os dados?]
    N -->|sim| B[1. Chamar a API direto<br/>com requests]
    N -->|não, ou ela exige algo<br/>que só o navegador tem| C[Abrir um navegador<br/>com Playwright]
    C --> D[2. Ler o DOM depois<br/>que a página carregou]
    C --> E[3. Escutar as respostas<br/>da rede]
```

O **Playwright** controla um navegador de verdade pelo Python: abre páginas, espera elementos, clica e lê o resultado. Ele vê o
que você vê, mas é lento e pesado.

### Por que importa na Pi Júnior

Na prática, a maioria dos sites modernos monta o conteúdo pelo JavaScript. Em projetos reais de coleta, como o
[Pi-Delivery](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/), a lição é a mesma deste módulo: olhar a aba **Network** antes de escrever código economiza horas, e a
estratégia mais simples costuma ser também a mais estável.

### Como se conecta com o resto

- **Vem antes:** os módulos 2 (`fetch` que monta a página), 1 (aba Network) e 5 (raspagem com cuidado).
- **Vem depois:** os dados coletados viram análise na [trilha de Dados](https://pijunior-trainee.github.io/trainee-dados/).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
|-------|--------------------------------|
| Renderização no cliente | Quando o JavaScript monta o conteúdo no navegador, depois que a página chega. |
| API interna | A API que o próprio site usa, sem documentação pública. |
| Navegador *headless* | Um navegador sem janela, controlado por um programa. |
| Locator | O jeito do Playwright de encontrar elementos, como `page.locator("li.prato")`. |
| Espera explícita | Mandar o programa esperar um elemento aparecer, em vez de esperar um tempo fixo. |
| Interceptar respostas | Ler as respostas que a página recebe, enquanto ela carrega. |
| Fragilidade | O quanto o coletor quebra quando o site muda. |

---

## 2. Mínimo para começar

### O essencial

- **Primeiro, investigue.** Compare o HTML que o `requests` baixa com o que o inspetor mostra. Se o dado só aparece no inspetor,
  ele foi montado pelo JavaScript.
- **Na aba Network, filtre por `Fetch/XHR`** e recarregue a página. Se uma resposta tem os dados em JSON, chamar essa URL direto é
  quase sempre o melhor caminho.
- **Com Playwright, espere o elemento**, nunca um tempo fixo: `page.wait_for_selector("li.prato")`.
- **`page.on("response", funcao)`** chama a sua função a cada resposta que a página recebe. Filtre pela URL certa.
- **As regras do módulo 5 continuam:** pausa, `robots.txt` e a regra de parada.

!!! warning "Navegador automatizado não é passe livre"
    O Playwright serve para ler páginas que precisam de JavaScript, não para fingir ser uma pessoa. Se um site detecta o robô e
    bloqueia, **pare** e converse com a sua mentoria.

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page()
    pagina.goto("http://localhost:8001/restaurante/sabor-mineiro")
    pagina.wait_for_selector("#cardapio li.prato")
    for prato in pagina.locator("li.prato").all():
        print(prato.locator(".prato-nome").inner_text())
    navegador.close()
```

### Preparação do ambiente

Com o site de treino rodando, prepare o projeto e instale o navegador do Playwright:

```bash
mkdir -p entregas/<seu-nome>/web/modulo-06/src
cd entregas/<seu-nome>/web/modulo-06
uv init --bare --python 3.12
uv add requests beautifulsoup4 playwright
uv run playwright install --with-deps chromium
```

O `--with-deps` instala as bibliotecas do sistema que o Chromium precisa no Ubuntu e no WSL, e pode pedir a sua senha.

Salve o exemplo acima em `src/teste_playwright.py` e rode `uv run src/teste_playwright.py`.

Resultado esperado: os nomes dos pratos do Sabor Mineiro, depois de um a dois segundos.

### Material de apoio na Pi lib

!!! info "Conteúdo de base fica na Pi lib"
    - [Chrome DevTools](https://pijunior-ufmg.github.io/pi-lib/tools/devtools/): seções 4 e 5, sobre encontrar e ler requisições
      `Fetch/XHR`.
    - [JavaScript](https://pijunior-ufmg.github.io/pi-lib/fundamentos/javascript/): seção 4.9, para ler o código que busca os
      dados na página.
    - [Pi-Delivery](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/): um projeto real com as mesmas estratégias deste módulo. Leia "A ideia central: capturar a API,
      não o HTML", "Qual via de coleta usar" e "Primeira abordagem: leitura do DOM".
    - [Pi-Delivery: Engenharia reversa](https://pijunior-ufmg.github.io/pi-lib/poc/pidelivery/engenharia-reversa/#4-utilizacao-mapeando-a-api): seção 4, os quatro passos
      para mapear uma API interna pelo DevTools.

!!! warning "Não confunda"
    O **Pi Delivery** desta trilha é um site de treino que imita uma plataforma de delivery. O **Pi-Delivery** da Pi lib é o
    coletor que a Pi Júnior construiu para uma plataforma real. As estratégias contra bloqueio da página de engenharia reversa
    (seção 5) são para projetos com autorização e supervisão. Aqui vale a regra do módulo: se o site bloquear, **pare** e converse com a sua mentoria.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
|---------|------|--------|-------|------------------|
| [Playwright Python: Introdução](https://playwright.dev/python/docs/intro) | documentação oficial | en | 15 min | Instalação e o primeiro script. |
| [Playwright Python: Locators](https://playwright.dev/python/docs/locators) | documentação oficial | en | 20 min | `locator`, `inner_text` e "Lists". |
| [Playwright Python: Network](https://playwright.dev/python/docs/network) | documentação oficial | en | 15 min | "Network events": `page.on("response")`. |
| [Chrome DevTools: Inspecionar a atividade de rede](https://developer.chrome.com/docs/devtools/network?hl=pt-br) | tutorial | pt | 20 min | Filtrar por tipo, ver a resposta e copiar como `curl`. |

### Estou pronto para o desafio?

- [ ] Consigo explicar com minhas palavras o que o mapa do conceito descreve.
- [ ] Meu ambiente está funcionando (verificação acima).
- [ ] Sei onde consultar a documentação oficial quando travar.

---

## 3. Desafio aberto

### Contexto

Com a lista de concorrentes do módulo 5, a Cantina quer comparar preços. Mas, ao abrir a página de um restaurante no Pi Delivery,
você vai notar que o cardápio demora um instante para aparecer, e o programa do módulo 5 não encontra nenhum prato.

### Enunciado

Colete os cardápios dos restaurantes do Pi Delivery com três estratégias diferentes e escreva uma comparação que justifique qual
você usaria em um projeto.

### Requisitos e restrições

- **Investigação:** em `entregaveis/investigacao.md`, mostre por que o `requests` não acha os pratos e onde os dados estão de
  verdade, com print da aba Network.
- **Estratégia 1, API:** com `requests`, colete os cardápios de **todos** os restaurantes do seu CSV do módulo 5.
- **Estratégia 2, DOM:** com Playwright, abra a página de pelo menos 4 restaurantes e leia os pratos da tela.
- **Estratégia 3, rede:** com Playwright, capture as respostas da API enquanto as mesmas páginas carregam.
- As três geram o mesmo formato de saída: um CSV com restaurante, prato, descrição, preço (número ou vazio) e disponível.
- Limpe os dados: preço como número, itens duplicados removidos e campos vazios tratados.
- Meça o tempo de cada estratégia para os mesmos restaurantes.
- Em `entregaveis/comparacao.md`, compare as três em uma tabela: tempo, linhas de código, o que quebra se o site mudar e o que
  precisa estar instalado. Termine com a sua recomendação.
- Tempo sugerido: 4 horas.

### Pistas

??? tip "Pista 1: por onde começar"
    Abra a página de um restaurante com a aba **Network** aberta, filtre por `Fetch/XHR` e recarregue. Clique na requisição que
    aparece e veja a aba **Response**. Depois, abra o arquivo `.js` que a página carrega e procure o `fetch`.

??? tip "Pista 2: uma ferramenta ou conceito útil"
    O preço que aparece na tela vem formatado, como `R$ 42,90`, e o espaço depois do `R$` não é um espaço comum: é o caractere
    `\xa0`. Compare com o preço que vem da API e pense em qual dos dois dá menos trabalho.

??? tip "Pista 3: um ponto de atenção"
    Ao escutar a rede, filtre as respostas com cuidado: um filtro como `"cardapio" in url` também pega o arquivo `cardapio.js`,
    e o `.json()` dele dá erro. E se o site responder `429`, respeite o `Retry-After`.

### Critérios de pronto

O desafio está concluído quando:

- [ ] A investigação mostra onde estão os dados e por que o `requests` sozinho não vê os pratos.
- [ ] As três estratégias rodam e geram CSVs com o mesmo formato.
- [ ] Os CSVs estão limpos: preço numérico, sem duplicatas e com os casos especiais tratados.
- [ ] A comparação tem os tempos medidos e uma recomendação justificada.
- [ ] O programa respeita as pausas, e nenhuma estratégia acessa caminhos proibidos.
- [ ] O trabalho está em uma branch, com commits seguindo a convenção do time (Conventional Commits).

**Para ir além (opcional):** junte a lista do módulo 5 e os cardápios em uma análise: qual categoria tem o prato médio mais caro, e
como a Cantina se compara?

---

## 4. Pergunta de pesquisa

### A pergunta

Seu coletor funcionou hoje. Daqui a três meses, o site muda o nome de uma classe ou o formato da API. Como um projeto de raspagem
percebe que quebrou antes que o cliente perceba, e o que dá para fazer para quebrar menos?

### Por que essa pergunta

Coletas para clientes costumam rodar por meses. Manter um coletor dá mais trabalho do que escrevê-lo, e isso precisa entrar no
escopo e no preço do projeto.

### Por onde começar (opcional)

- Palavras-chave para buscar: `web scraping monitoring`, `scraper data validation`, `resilient selectors`.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. Os três programas em `src/`, os CSVs, a investigação e a comparação em `entregaveis/`.
2. Uma **nota em Markdown** que siga o [modelo da nota](../modelo-nota.md).

**Onde entregar:** no **seu fork** deste repositório, em `entregas/<seu-nome>/web/modulo-06/`, por meio de um **Pull Request** para a `main`.

- **Branch:** `feat/web-m06-<seu-nome>`
- **Título do PR e dos commits:** `feat(web-m06): descrição curta`
- **Nome da nota:** `docs/nota-m06.md`

### Estrutura de arquivos

```text
entregas/<seu-nome>/web/modulo-06/
├── docs/
│   └── nota-m06.md
├── src/
│   ├── cardapio_api.py
│   ├── cardapio_dom.py
│   └── cardapio_rede.py
├── entregaveis/
│   ├── investigacao.md
│   ├── comparacao.md
│   ├── network.png
│   ├── cardapios_api.csv
│   ├── cardapios_dom.csv
│   └── cardapios_rede.csv
├── pyproject.toml
├── uv.lock
└── README.md
```

O `README.md` diz como rodar cada estratégia.

---

Links verificados em: 18/12/2026
