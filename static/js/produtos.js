// BUSCA E FILTRO DO CATÁLOGO

document.addEventListener("DOMContentLoaded", function () {

    const campoBusca = document.getElementById("campoBusca");
    const botoesFiltro = document.querySelectorAll(".filtro");
    const lista = document.getElementById("listaProdutos");
    const produtos = lista.querySelectorAll(".card-produto");
    const semProdutos = document.getElementById("semProdutos");
    const resultadoBusca = document.getElementById("resultadoBusca");
    const limparFiltros = document.getElementById("limparFiltros");

    let categoriaSelecionada = "Todos";


    // A categoria de cada produto agora vem do próprio HTML
    // (atributo data-categoria), então não é mais preciso adivinhar pelo nome.

    function filtrarProdutos() {

        const textoBusca = campoBusca.value.toLowerCase().trim();

        let encontrados = 0;

        produtos.forEach(function (produto) {

            const correspondeBusca =
                produto.dataset.nome.includes(textoBusca);

            const correspondeCategoria =
                categoriaSelecionada === "Todos" ||
                produto.dataset.categoria === categoriaSelecionada;

            const mostrar = correspondeBusca && correspondeCategoria;

            produto.hidden = !mostrar;

            if (mostrar) {
                encontrados++;
            }

        });

        semProdutos.hidden = encontrados > 0;

        resultadoBusca.textContent =
            encontrados + (encontrados === 1 ? " produto encontrado" : " produtos encontrados");

    }


    function selecionarCategoria(categoria) {

        categoriaSelecionada = categoria;

        botoesFiltro.forEach(function (botao) {
            botao.classList.toggle("ativa", botao.dataset.categoria === categoria);
        });

        filtrarProdutos();

    }


    botoesFiltro.forEach(function (botao) {

        botao.addEventListener("click", function () {
            selecionarCategoria(botao.dataset.categoria);
        });

    });


    campoBusca.addEventListener("input", filtrarProdutos);


    limparFiltros.addEventListener("click", function () {
        campoBusca.value = "";
        selecionarCategoria("Todos");
    });


    // CATEGORIA VINDA DA PÁGINA INICIAL (ex.: /produtos?categoria=Malas)

    const categoriaInicial = lista.dataset.categoriaInicial;

    const existe = Array.from(botoesFiltro).some(function (botao) {
        return botao.dataset.categoria === categoriaInicial;
    });

    selecionarCategoria(existe ? categoriaInicial : "Todos");

});
