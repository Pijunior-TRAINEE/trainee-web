// Busca o cardápio na API depois que a página carrega, como muitos sites reais fazem.
const perfil = document.querySelector(".perfil");
const lista = document.querySelector("#cardapio");
const aviso = document.querySelector("#carregando");
const moeda = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });

async function carregarCardapio() {
  // Uma pequena espera, como em um site real com a rede lenta
  await new Promise((pronto) => setTimeout(pronto, 600));
  try {
    const resposta = await fetch(`/api/restaurantes/${perfil.dataset.slug}/cardapio`);
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const dados = await resposta.json();
    lista.replaceChildren(...dados.itens.map((item) => {
      const li = document.createElement("li");
      li.className = item.disponivel ? "prato" : "prato esgotado";
      li.dataset.id = item.id;
      const nome = document.createElement("h3");
      nome.className = "prato-nome";
      nome.textContent = item.nome;
      const descricao = document.createElement("p");
      descricao.className = "prato-descricao";
      descricao.textContent = item.descricao;
      const preco = document.createElement("span");
      preco.className = "prato-preco";
      preco.textContent = item.preco === null ? "Consulte" : moeda.format(item.preco);
      li.append(nome, descricao, preco);
      if (!item.disponivel) {
        const esgotado = document.createElement("span");
        esgotado.className = "selo";
        esgotado.textContent = "Esgotado";
        li.append(esgotado);
      }
      return li;
    }));
    aviso.remove();
  } catch (erro) {
    aviso.textContent = "Não foi possível carregar o cardápio.";
  }
}

carregarCardapio();
