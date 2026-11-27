// FUNÇÕES USADAS EM TODAS AS PÁGINAS

// O carrinho fica salvo no navegador (localStorage) no formato:
// [ { id: "mochila-stitch", quantidade: 2 }, ... ]

const CHAVE_CARRINHO = "carrinhoJMS";


function lerCarrinho() {

    try {
        return JSON.parse(localStorage.getItem(CHAVE_CARRINHO)) || [];
    } catch (erro) {
        return [];
    }

}


function salvarCarrinho(carrinho) {

    localStorage.setItem(CHAVE_CARRINHO, JSON.stringify(carrinho));

    atualizarContadorCarrinho();

}


function adicionarAoCarrinho(produtoId) {

    const carrinho = lerCarrinho();

    const existente = carrinho.find(function (item) {
        return item.id === produtoId;
    });

    if (existente) {
        existente.quantidade++;
    } else {
        carrinho.push({ id: produtoId, quantidade: 1 });
    }

    salvarCarrinho(carrinho);

}


function formatarPreco(valor) {

    return valor.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
    });

}


// NÚMERO DE ITENS NO ÍCONE DO CARRINHO

function atualizarContadorCarrinho() {

    const contador = document.getElementById("contadorCarrinho");

    if (!contador) {
        return;
    }

    const total = lerCarrinho().reduce(function (soma, item) {
        return soma + (Number(item.quantidade) || 0);
    }, 0);

    contador.textContent = total;
    contador.hidden = total === 0;

}


document.addEventListener("DOMContentLoaded", function () {

    atualizarContadorCarrinho();


    // MENU NO CELULAR

    const menuBotao = document.getElementById("menuBotao");
    const menu = document.getElementById("menu");

    menuBotao.addEventListener("click", function () {

        const aberto = menu.classList.toggle("aberto");

        menuBotao.setAttribute("aria-expanded", aberto);

    });

});
