"""Simulador de WhatsApp para testar chatbots sem conta no Twilio.

Imita o caminho de uma mensagem real:

1. Você digita na página do simulador (http://localhost:3001).
2. O simulador envia ao seu bot um POST de formulário com os campos ``From`` e ``Body``,
   no mesmo formato do webhook do Twilio.
3. O bot responde na própria requisição, com JSON ``{"resposta": "texto"}`` (ou uma lista
   de textos) ou com TwiML (XML).
4. Para mandar uma mensagem depois, sem o cliente ter escrito, o bot faz um POST JSON
   ``{"to": "whatsapp:+55...", "text": "..."}`` em http://localhost:3001/api/webhook/receive.

Uso, a partir da raiz do repositório:

    python3 simulador/servidor.py
    python3 simulador/servidor.py --bot http://localhost:8000/whatsapp --porta 3001

Só usa a biblioteca padrão do Python.
"""

import argparse
import json
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PASTA = Path(__file__).parent
TAMANHO_MAXIMO = 64 * 1024

mensagens = []
trava = threading.Lock()


def registrar(telefone, autor, texto):
    with trava:
        mensagem = {
            "id": len(mensagens) + 1,
            "telefone": telefone,
            "autor": autor,  # "cliente", "bot" ou "sistema"
            "texto": texto,
            "hora": time.strftime("%H:%M:%S"),
        }
        mensagens.append(mensagem)
        return mensagem


def textos_da_resposta(tipo, corpo):
    """Extrai os textos que o bot devolveu na resposta do webhook."""
    if not corpo.strip():
        return []
    if "json" in tipo:
        dados = json.loads(corpo)
        resposta = dados.get("resposta") if isinstance(dados, dict) else None
        if resposta is None:
            return []
        return [resposta] if isinstance(resposta, str) else [str(item) for item in resposta]
    if "xml" in tipo:
        raiz = ET.fromstring(corpo)
        textos = []
        for mensagem in raiz.iter("Message"):
            corpo_twiml = mensagem.find("Body")
            textos.append((corpo_twiml.text if corpo_twiml is not None else mensagem.text) or "")
        return textos
    return [corpo]


def enviar_ao_bot(url_bot, telefone, texto):
    formulario = urllib.parse.urlencode({"From": telefone, "Body": texto}).encode()
    requisicao = urllib.request.Request(
        url_bot,
        data=formulario,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(requisicao, timeout=15) as resposta:
            tipo = resposta.headers.get("Content-Type", "")
            corpo = resposta.read().decode("utf-8", errors="replace")
        for texto_bot in textos_da_resposta(tipo, corpo):
            if texto_bot.strip():
                registrar(telefone, "bot", texto_bot)
    except urllib.error.HTTPError as erro:
        registrar(telefone, "sistema", f"O bot respondeu com erro HTTP {erro.code}. Veja o terminal do bot.")
    except urllib.error.URLError as erro:
        registrar(telefone, "sistema", f"Não consegui falar com o bot em {url_bot} ({erro.reason}). Ele está rodando?")
    except TimeoutError:
        registrar(telefone, "sistema", "O bot demorou mais de 15 segundos para responder.")
    except (json.JSONDecodeError, ET.ParseError):
        registrar(telefone, "sistema", "O bot respondeu em um formato que o simulador não entendeu.")


class Simulador(BaseHTTPRequestHandler):
    url_bot = "http://localhost:8000/whatsapp"

    def log_message(self, formato, *args):
        print(f"[simulador] {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}")

    def responder(self, status, dados=None, tipo="application/json; charset=utf-8"):
        corpo = b"" if dados is None else (dados if isinstance(dados, bytes) else json.dumps(dados, ensure_ascii=False).encode())
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(corpo)

    def ler_json(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        if tamanho > TAMANHO_MAXIMO:
            raise ValueError("corpo grande demais")
        return json.loads(self.rfile.read(tamanho) or b"{}")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        if url.path == "/":
            self.responder(200, (PASTA / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif url.path == "/api/mensagens":
            depois = int(urllib.parse.parse_qs(url.query).get("depois", ["0"])[0] or 0)
            with trava:
                novas = [m for m in mensagens if m["id"] > depois]
            self.responder(200, {"bot": self.url_bot, "mensagens": novas})
        else:
            self.responder(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        try:
            dados = self.ler_json()
        except (ValueError, json.JSONDecodeError):
            self.responder(400, {"erro": "envie um JSON válido"})
            return

        if self.path == "/api/enviar":
            telefone, texto = dados.get("telefone", ""), dados.get("texto", "")
            if not telefone.startswith("whatsapp:+") or not texto.strip():
                self.responder(400, {"erro": "informe telefone (whatsapp:+55...) e texto"})
                return
            registrar(telefone, "cliente", texto)
            threading.Thread(target=enviar_ao_bot, args=(self.url_bot, telefone, texto), daemon=True).start()
            self.responder(202, {"ok": True})
        elif self.path == "/api/webhook/receive":
            destino, texto = dados.get("to", ""), dados.get("text", "")
            if not destino or not texto:
                self.responder(400, {"erro": "faltam os campos to e text"})
                return
            destino = destino if destino.startswith("whatsapp:") else f"whatsapp:{destino}"
            registrar(destino, "bot", texto)
            self.responder(200, {"success": True})
        elif self.path == "/api/limpar":
            with trava:
                mensagens.clear()
            self.responder(200, {"ok": True})
        else:
            self.responder(404, {"erro": "rota não encontrada"})


def main():
    parser = argparse.ArgumentParser(description="Simulador de WhatsApp para chatbots")
    parser.add_argument("--bot", default="http://localhost:8000/whatsapp", help="URL do webhook do seu bot")
    parser.add_argument("--porta", type=int, default=3001)
    args = parser.parse_args()

    Simulador.url_bot = args.bot
    servidor = ThreadingHTTPServer(("127.0.0.1", args.porta), Simulador)
    print(f"Simulador em http://localhost:{args.porta}")
    print(f"Mensagens vão para o bot em {args.bot}")
    print("Para encerrar: Ctrl + C")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nSimulador encerrado.")


if __name__ == "__main__":
    main()
