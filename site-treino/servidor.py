"""Pi Delivery: site fictício de restaurantes para praticar raspagem de dados.

Tem a mesma estrutura de muitos sites reais de delivery:

- ``/`` e ``/?pagina=2``: lista de restaurantes em HTML pronto, dividida em páginas.
- ``/restaurante/<slug>``: dados do restaurante em HTML. O **cardápio não vem no HTML**:
  o navegador o busca depois, com JavaScript, na API abaixo.
- ``/api/restaurantes/<slug>/cardapio``: o cardápio em JSON.
- ``/robots.txt``: as regras de coleta do site.
- ``/conta``: área restrita, que pede login. Raspagem para aqui.

O site limita o ritmo: mais de 20 requisições em 10 segundos, vindas do mesmo endereço,
recebem o status 429. Os dados são fictícios e têm inconsistências de propósito.

Uso, a partir da raiz do repositório:

    python3 site-treino/servidor.py            # http://localhost:8001

Só usa a biblioteca padrão do Python.
"""

import argparse
import html
import json
import re
import threading
import time
from collections import defaultdict, deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PASTA = Path(__file__).parent
RESTAURANTES = json.loads((PASTA / "dados.json").read_text(encoding="utf-8"))
POR_SLUG = {r["slug"]: r for r in RESTAURANTES}
POR_PAGINA = 5
LIMITE, JANELA = 20, 10.0

ROBOTS = """User-agent: *
Disallow: /conta
Disallow: /carrinho

# Seja gentil: espere ao menos 1 segundo entre as requisições.
"""

historico = defaultdict(deque)
trava = threading.Lock()


def dentro_do_limite(endereco):
    agora = time.monotonic()
    with trava:
        fila = historico[endereco]
        while fila and agora - fila[0] > JANELA:
            fila.popleft()
        if len(fila) >= LIMITE:
            return False
        fila.append(agora)
        return True


def preco_br(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def pagina_html(titulo, corpo, script=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(titulo)} | Pi Delivery</title>
  <link rel="stylesheet" href="/static/estilo.css">
  {script}
</head>
<body>
  <header class="topo">
    <a class="marca" href="/">Pi Delivery</a>
    <nav><a href="/">Restaurantes</a> <a href="/conta">Minha conta</a></nav>
  </header>
  <main class="conteudo">
{corpo}
  </main>
  <footer class="rodape">Site de treino da Pi Júnior. Dados fictícios.</footer>
</body>
</html>"""


def pagina_lista(numero):
    total = (len(RESTAURANTES) + POR_PAGINA - 1) // POR_PAGINA
    if not 1 <= numero <= total:
        return None
    inicio = (numero - 1) * POR_PAGINA
    cartoes = []
    for r in RESTAURANTES[inicio:inicio + POR_PAGINA]:
        nota = f'<span class="nota">★ {str(r["nota"]).replace(".", ",")}</span>' if r["nota"] else '<span class="nota novo">Novo</span>'
        taxa = "Entrega grátis" if r["taxa_entrega"] == 0 else f"Entrega {preco_br(r['taxa_entrega'])}"
        situacao = "" if r["aberto"] else '<span class="fechado">Fechado agora</span>'
        cartoes.append(f"""    <li class="restaurante" data-slug="{r['slug']}">
      <h2><a href="/restaurante/{r['slug']}">{html.escape(r['nome'])}</a></h2>
      <p class="categoria">{html.escape(r['categoria'])}</p>
      <p class="detalhes">{nota} · <span class="tempo">{r['entrega_min']}-{r['entrega_min'] + 10} min</span> · <span class="taxa">{taxa}</span></p>
      {situacao}
    </li>""")
    links = []
    if numero > 1:
        links.append(f'<a rel="prev" href="/?pagina={numero - 1}">Anterior</a>')
    links.append(f'<span class="atual">Página {numero} de {total}</span>')
    if numero < total:
        links.append(f'<a rel="next" class="proxima" href="/?pagina={numero + 1}">Próxima</a>')
    corpo = f"""    <h1>Restaurantes perto de você</h1>
    <ul class="lista-restaurantes">
{chr(10).join(cartoes)}
    </ul>
    <nav class="paginacao">{' '.join(links)}</nav>"""
    return pagina_html("Restaurantes", corpo)


def pagina_restaurante(r):
    nota = f"{str(r['nota']).replace('.', ',')} ({r['avaliacoes']} avaliações)" if r["nota"] else "Sem avaliações"
    corpo = f"""    <article class="perfil" data-slug="{r['slug']}">
      <h1>{html.escape(r['nome'])}</h1>
      <dl class="informacoes">
        <dt>Categoria</dt><dd class="categoria">{html.escape(r['categoria'])}</dd>
        <dt>Avaliação</dt><dd class="nota">{nota}</dd>
        <dt>Endereço</dt><dd class="endereco">{html.escape(r['endereco'])}</dd>
        <dt>Horário</dt><dd class="horario">{html.escape(r['horario'])}</dd>
        <dt>Situação</dt><dd class="situacao">{'Aberto' if r['aberto'] else 'Fechado agora'}</dd>
      </dl>
      <h2>Cardápio</h2>
      <p id="carregando">Carregando cardápio...</p>
      <ul id="cardapio" class="cardapio"></ul>
    </article>"""
    return pagina_html(r["nome"], corpo, '<script src="/static/cardapio.js" defer></script>')


class Site(BaseHTTPRequestHandler):
    def log_message(self, formato, *args):
        print(f"[site-treino] {self.client_address[0]} {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}")

    def responder(self, status, corpo, tipo="text/html; charset=utf-8", extras=None):
        dados = corpo.encode("utf-8") if isinstance(corpo, str) else corpo
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        for nome, valor in (extras or {}).items():
            self.send_header(nome, valor)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(dados)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        url = urlparse(self.path)
        caminho = url.path

        if caminho.startswith("/static/"):
            arquivo = PASTA / "static" / Path(caminho).name
            if arquivo.is_file():
                tipo = "text/css; charset=utf-8" if arquivo.suffix == ".css" else "text/javascript; charset=utf-8"
                self.responder(200, arquivo.read_bytes(), tipo)
            else:
                self.responder(404, "Arquivo não encontrado", "text/plain; charset=utf-8")
            return

        if not dentro_do_limite(self.client_address[0]):
            self.responder(429, "Muitas requisições. Espere alguns segundos.", "text/plain; charset=utf-8", {"Retry-After": "10"})
            return

        if caminho == "/robots.txt":
            self.responder(200, ROBOTS, "text/plain; charset=utf-8")
        elif caminho == "/":
            try:
                numero = int(parse_qs(url.query).get("pagina", ["1"])[0])
            except ValueError:
                numero = 0
            conteudo = pagina_lista(numero)
            if conteudo:
                self.responder(200, conteudo)
            else:
                self.responder(404, pagina_html("Não encontrada", "    <h1>Página não encontrada</h1>"))
        elif (achado := re.fullmatch(r"/restaurante/([a-z0-9-]+)/?", caminho)) and achado[1] in POR_SLUG:
            self.responder(200, pagina_restaurante(POR_SLUG[achado[1]]))
        elif (achado := re.fullmatch(r"/api/restaurantes/([a-z0-9-]+)/cardapio", caminho)):
            r = POR_SLUG.get(achado[1])
            if r is None:
                self.responder(404, json.dumps({"erro": "restaurante não encontrado"}), "application/json; charset=utf-8")
            else:
                dados = {"restaurante": r["slug"], "atualizado_em": "2027-01-10", "itens": r["cardapio"]}
                self.responder(200, json.dumps(dados, ensure_ascii=False), "application/json; charset=utf-8")
        elif caminho in ("/conta", "/carrinho"):
            corpo = '    <h1>Entre na sua conta</h1>\n    <form><label>E-mail <input type="email"></label> <label>Senha <input type="password"></label> <button>Entrar</button></form>'
            self.responder(401, pagina_html("Entrar", corpo))
        else:
            self.responder(404, pagina_html("Não encontrada", "    <h1>Página não encontrada</h1>"))


def main():
    parser = argparse.ArgumentParser(description="Site de treino para raspagem")
    parser.add_argument("--porta", type=int, default=8001)
    args = parser.parse_args()
    servidor = ThreadingHTTPServer(("127.0.0.1", args.porta), Site)
    print(f"Pi Delivery em http://localhost:{args.porta}")
    print("Para encerrar: Ctrl + C")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nSite encerrado.")


if __name__ == "__main__":
    main()
