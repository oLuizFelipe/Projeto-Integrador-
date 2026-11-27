// CARRINHO
// O carrinho guarda só o id e a quantidade de cada produto.
// Nome, preço e imagem vêm do CATALOGO enviado pelo Flask (ver carrinho.html).

document.addEventListener("DOMContentLoaded", function () {

    const listaCarrinho = document.getElementById("listaCarrinho");
    const carrinhoVazio = document.getElementById("carrinhoVazio");
    const carrinhoContainer = document.getElementById("carrinhoContainer");
    const quantidadeProdutos = document.getElementById("quantidadeProdutos");
    const totalCarrinho = document.getElementById("totalCarrinho");
    const botaoFinalizar = document.getElementById("botaoFinalizar");
    const botaoWhatsApp = document.getElementById("botaoWhatsApp");
    const erroPedido = document.getElementById("erroPedido");


    // CARREGAR O CARRINHO SALVO
    // (também converte carrinhos antigos, que guardavam o nome em vez do id)

    function carregarCarrinho() {

        const itens = [];

        lerCarrinho().forEach(function (item) {

            let id = item.id;

            if (!id && item.nome) {
                id = Object.keys(CATALOGO).find(function (chave) {
                    return CATALOGO[chave].nome === item.nome;
                });
            }

            const quantidade = Number(item.quantidade) || 0;

            if (id && CATALOGO[id] && quantidade > 0) {
                itens.push({ id: id, quantidade: quantidade });
            }

        });

        return itens;

    }

    let carrinho = carregarCarrinho();


    function atualizar() {

        salvarCarrinho(carrinho);   // função de base.js

        mostrarCarrinho();

    }


    // CRIAR O HTML DE UM ITEM

    function criarItem(item, indice) {

        const produto = CATALOGO[item.id];

        const elemento = document.createElement("div");
        elemento.className = "item-carrinho";

        elemento.innerHTML = `
            <a href="${produto.url}" class="item-imagem">
                <img src="${produto.imagem}" alt="">
            </a>

            <div class="informacoes-carrinho">
                <a href="${produto.url}" class="item-nome"></a>
                <p class="preco-carrinho">${formatarPreco(produto.preco)}</p>

                <div class="quantidade">
                    <button class="botao-quantidade" data-acao="menos" aria-label="Diminuir">−</button>
                    <span>${item.quantidade}</span>
                    <button class="botao-quantidade" data-acao="mais" aria-label="Aumentar">+</button>
                </div>
            </div>

            <div class="item-lateral">
                <div class="subtotal">${formatarPreco(produto.preco * item.quantidade)}</div>
                <button class="botao-remover" data-acao="remover">Remover</button>
            </div>
        `;

        // textContent evita problemas com caracteres especiais no nome
        elemento.querySelector(".item-nome").textContent = produto.nome;
        elemento.querySelector("img").alt = produto.nome;

        elemento.querySelectorAll("[data-acao]").forEach(function (botao) {

            botao.addEventListener("click", function () {

                const acao = botao.dataset.acao;

                if (acao === "mais" && carrinho[indice].quantidade < 99) {
                    carrinho[indice].quantidade++;
                } else if (acao === "menos" && carrinho[indice].quantidade > 1) {
                    carrinho[indice].quantidade--;
                } else if (acao === "remover" || acao === "menos") {
                    carrinho.splice(indice, 1);
                }

                atualizar();

            });

        });

        return elemento;

    }


    // MOSTRAR CARRINHO

    function mostrarCarrinho() {

        listaCarrinho.innerHTML = "";

        const vazio = carrinho.length === 0;

        carrinhoVazio.hidden = !vazio;
        carrinhoContainer.hidden = vazio;

        if (vazio) {
            return;
        }

        let total = 0;
        let quantidadeTotal = 0;

        carrinho.forEach(function (item, indice) {

            total += CATALOGO[item.id].preco * item.quantidade;
            quantidadeTotal += item.quantidade;

            listaCarrinho.appendChild(criarItem(item, indice));

        });

        quantidadeProdutos.textContent = quantidadeTotal;
        totalCarrinho.textContent = formatarPreco(total);

    }


    // FINALIZAR PEDIDO (envia para o Flask, que grava no banco)

    botaoFinalizar.addEventListener("click", async function () {

        if (carrinho.length === 0) {
            return;
        }

        if (!USUARIO_LOGADO) {
            window.location.href = URL_LOGIN;
            return;
        }

        botaoFinalizar.disabled = true;
        botaoFinalizar.textContent = "Enviando pedido...";
        erroPedido.hidden = true;

        try {

            const resposta = await fetch(URL_API_PEDIDOS, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ itens: carrinho })
            });

            const dados = await resposta.json();

            if (resposta.status === 401) {
                window.location.href = URL_LOGIN;
                return;
            }

            if (!resposta.ok) {
                throw new Error(dados.erro || "Não foi possível finalizar o pedido.");
            }

            // Pedido salvo: esvazia o carrinho e abre "Meus pedidos"
            carrinho = [];
            salvarCarrinho(carrinho);

            window.location.href = dados.redirecionar;

        } catch (erro) {

            erroPedido.textContent = erro.message || "Erro de conexão. Tente novamente.";
            erroPedido.hidden = false;

            botaoFinalizar.disabled = false;
            botaoFinalizar.textContent = "Finalizar pedido";

        }

    });


    // ENVIAR PELO WHATSAPP

    botaoWhatsApp.addEventListener("click", function () {

        if (carrinho.length === 0) {
            return;
        }

        let mensagem = "Olá! Tenho interesse em fazer um pedido na JMS Bolsas Grajaú.\n\n";

        carrinho.forEach(function (item) {

            const produto = CATALOGO[item.id];

            mensagem += "• " + produto.nome +
                " - Quantidade: " + item.quantidade +
                " - " + formatarPreco(produto.preco) + "\n";

        });

        mensagem += "\nTotal: " + totalCarrinho.textContent;

        window.open(
            "https://wa.me/" + WHATSAPP_LOJA + "?text=" + encodeURIComponent(mensagem),
            "_blank"
        );

    });


    // INICIAR

    atualizar();

});
