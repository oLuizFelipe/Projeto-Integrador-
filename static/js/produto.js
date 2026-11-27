// PÁGINA DO PRODUTO
// As informações do produto já vêm prontas do servidor (Flask).
// Aqui só cuidamos do botão "Adicionar ao carrinho".

document.addEventListener("DOMContentLoaded", function () {

    const botaoCarrinho = document.getElementById("botaoCarrinho");
    const avisoCarrinho = document.getElementById("avisoCarrinho");

    const textoOriginal = botaoCarrinho.textContent;

    let temporizador;


    botaoCarrinho.addEventListener("click", function () {

        // função definida em base.js
        adicionarAoCarrinho(botaoCarrinho.dataset.produtoId);

        botaoCarrinho.textContent = "✓ Adicionado ao carrinho";
        avisoCarrinho.hidden = false;

        clearTimeout(temporizador);

        temporizador = setTimeout(function () {
            botaoCarrinho.textContent = textoOriginal;
        }, 1500);

    });

});
