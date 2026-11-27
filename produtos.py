"""
Catálogo de produtos da JMS Bolsas Grajaú.

Antes os produtos ficavam repetidos no produtos.html e no produto.js.
Agora ficam em um único lugar: as páginas e o carrinho leem daqui,
e o servidor usa estes preços para calcular o total dos pedidos.
"""

CATEGORIAS = ["Bolsas", "Mochilas", "Executivas", "Infantil", "Malas", "Carteiras", "Estojos"]

# "contain": True  -> imagem com fundo transparente (PNG), exibida sem cortar.
PRODUTOS = [
    {"id": "bolsa-feminina-caramelo", "nome": "Bolsa Feminina - Caramelo", "categoria": "Bolsas", "preco": 99.90,
     "imagem": "imagens/bolsa_femininas/bolsaFeminina.jpg", "contain": False,
     "descricao": "Bolsa feminina na cor caramelo, ideal para o dia a dia."},
    {"id": "bolsa-feminina-marrom", "nome": "Bolsa Feminina - Marrom", "categoria": "Bolsas", "preco": 79.90,
     "imagem": "imagens/bolsa_femininas/bolsaFemininaCasual.jpg", "contain": False,
     "descricao": "Bolsa feminina casual na cor marrom."},
    {"id": "bolsa-feminina-casual-vermelha", "nome": "Bolsa Feminina Casual - Vermelha", "categoria": "Bolsas", "preco": 79.90,
     "imagem": "imagens/bolsa_femininas/bolsa_marca_s.png", "contain": True,
     "descricao": "Bolsa feminina casual na cor vermelha."},
    # PREÇO A CONFIRMAR
    {"id": "bolsa-feminina-palha-laranja", "nome": "Bolsa Feminina Palha - Laranja", "categoria": "Bolsas", "preco": 129.90,
     "imagem": "imagens/bolsa_femininas/bolsa_casual_s.png", "contain": True,
     "descricao": "Bolsa feminina de mão com corpo em palha trançada e aba lisa na cor laranja. Acompanha alça transversal."},

    {"id": "mochila-infantil-tigre", "nome": "Mochila Infantil Tigre", "categoria": "Infantil", "preco": 109.90,
     "imagem": "imagens/mochilas_infantil/mochilaInfantilTigre.jpg", "contain": False,
     "descricao": "Mochila infantil com estampa de tigre."},
    {"id": "mochila-infantil-dino", "nome": "Mochila Infantil Dino", "categoria": "Infantil", "preco": 109.90,
     "imagem": "imagens/mochilas_infantil/mochilaInfantilRoxaDino.jpg", "contain": False,
     "descricao": "Mochila infantil com estampa de dinossauro."},
    {"id": "mochila-bob-esponja", "nome": "Mochila Bob Esponja", "categoria": "Infantil", "preco": 159.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_bob.png", "contain": True,
     "descricao": "Mochila infantil do Bob Esponja."},
    {"id": "mochila-stitch", "nome": "Mochila Stitch", "categoria": "Infantil", "preco": 209.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_colecao_stitch_azul.png", "contain": True,
     "descricao": "Mochila infantil inspirada no personagem Stitch."},
    {"id": "mochila-stitch-havaiano", "nome": "Mochila Stitch Havaiano", "categoria": "Infantil", "preco": 249.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_stitch.png", "contain": True,
     "descricao": "Mochila Stitch com estilo havaiano."},
    {"id": "mochila-angel", "nome": "Mochila Angel", "categoria": "Infantil", "preco": 209.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_colecao_angel.png", "contain": True,
     "descricao": "Mochila infantil inspirada na personagem Angel."},
    {"id": "mochila-discovery-truck", "nome": "Mochila Discovery Truck", "categoria": "Infantil", "preco": 109.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_discovery_truck.png", "contain": True,
     "descricao": "Mochila infantil com tema Discovery Truck."},
    {"id": "mochila-foguete", "nome": "Mochila Foguete", "categoria": "Infantil", "preco": 109.90,
     "imagem": "imagens/mochilas_infantil/mochila_crianca_space_action.png", "contain": True,
     "descricao": "Mochila infantil com tema espacial."},

    {"id": "mochila-masculina-azul", "nome": "Mochila Masculina - Azul", "categoria": "Mochilas", "preco": 109.90,
     "imagem": "imagens/mochilas_masculinas/MochilaMasculinaAzul.jpg", "contain": False,
     "descricao": "Mochila masculina na cor azul."},
    {"id": "mochila-masculina-cinza", "nome": "Mochila Masculina - Cinza", "categoria": "Mochilas", "preco": 129.90,
     "imagem": "imagens/mochilas_masculinas/MochilaMasculinaCinza.jpg", "contain": False,
     "descricao": "Mochila masculina na cor cinza."},
    {"id": "mochila-masculina-preta", "nome": "Mochila Masculina - Preta", "categoria": "Mochilas", "preco": 149.90,
     "imagem": "imagens/mochilas_masculinas/MochilaMasculinaPreta.jpg", "contain": False,
     "descricao": "Mochila masculina na cor preta."},

    {"id": "mochila-executiva-preta", "nome": "Mochila Executiva - Preta", "categoria": "Executivas", "preco": 249.90,
     "imagem": "imagens/mochilas_executivas/mochila_executiva_preta.png", "contain": True,
     "descricao": "Mochila executiva na cor preta."},
    {"id": "mochila-executiva-cinza", "nome": "Mochila Executiva - Cinza", "categoria": "Executivas", "preco": 249.90,
     "imagem": "imagens/mochilas_executivas/mochila_executiva_cinza.png", "contain": True,
     "descricao": "Mochila executiva na cor cinza."},
    {"id": "mochila-executiva-verde", "nome": "Mochila Executiva - Verde", "categoria": "Executivas", "preco": 249.90,
     "imagem": "imagens/mochilas_executivas/mochila_executiva_verde.png", "contain": True,
     "descricao": "Mochila executiva na cor verde."},

    {"id": "mochila-juvenil-azul", "nome": "Mochila Juvenil - Azul", "categoria": "Mochilas", "preco": 99.90,
     "imagem": "imagens/mochilas_juvenis/mochila_juvenil_azul.png", "contain": True,
     "descricao": "Mochila juvenil na cor azul."},
    {"id": "mochila-juvenil-preta", "nome": "Mochila Juvenil - Preta", "categoria": "Mochilas", "preco": 99.90,
     "imagem": "imagens/mochilas_juvenis/mochila_juvenil_preta.png", "contain": True,
     "descricao": "Mochila juvenil na cor preta."},
    {"id": "mochila-juvenil-vermelha", "nome": "Mochila Juvenil - Vermelha", "categoria": "Mochilas", "preco": 99.90,
     "imagem": "imagens/mochilas_juvenis/mochila_juvenil_vermelha.png", "contain": True,
     "descricao": "Mochila juvenil na cor vermelha."},
    {"id": "mochila-palmeiras", "nome": "Mochila Palmeiras", "categoria": "Mochilas", "preco": 99.90,
     "imagem": "imagens/mochila_times/Mochila_palmeiras_S.png", "contain": True,
     "descricao": "Mochila com tema do Palmeiras."},
    {"id": "mochila-corinthians", "nome": "Mochila Corinthians", "categoria": "Mochilas", "preco": 249.90,
     "imagem": "imagens/mochila_times/mochila_corinthians.png", "contain": True,
     "descricao": "Mochila com tema do Corinthians."},
    {"id": "mochila-flamengo", "nome": "Mochila Flamengo", "categoria": "Mochilas", "preco": 149.90,
     "imagem": "imagens/mochila_times/mochila_flamengo.png", "contain": True,
     "descricao": "Mochila com tema do Flamengo."},
    {"id": "mochila-rabisk", "nome": "Mochila Rabisk", "categoria": "Mochilas", "preco": 189.90,
     "imagem": "imagens/mochila_rabisk_s.png", "contain": True,
     "descricao": "Mochila Rabisk."},
    {"id": "mochila-bola-de-basquete", "nome": "Mochila Bola de Basquete", "categoria": "Mochilas", "preco": 149.90,
     "imagem": "imagens/Mochila_shock_S.png", "contain": True,
     "descricao": "Mochila com design inspirado em basquete."},

    # PREÇOS A CONFIRMAR (Yepp)
    {"id": "mochila-yepp-com-estojo-bege", "nome": "Mochila Yepp com Estojo - Bege", "categoria": "Mochilas", "preco": 199.90,
     "imagem": "imagens/mochilas_yepp/mochila_com_estojo_yepp_bege.png", "contain": True,
     "descricao": "Mochila Yepp na cor bege com fitas frontais, bolso lateral em tela e estojo combinando."},
    {"id": "mochila-yepp-com-estojo-preta", "nome": "Mochila Yepp com Estojo - Preta", "categoria": "Mochilas", "preco": 199.90,
     "imagem": "imagens/mochilas_yepp/mochila_com_estojo_yepp_preto.png", "contain": True,
     "descricao": "Mochila Yepp na cor preta com fitas frontais, bolso lateral em tela e estojo combinando."},
    {"id": "mochila-yepp-com-estojo-verde", "nome": "Mochila Yepp com Estojo - Verde", "categoria": "Mochilas", "preco": 199.90,
     "imagem": "imagens/mochilas_yepp/mochila_com_estojo_yepp_verde.png", "contain": True,
     "descricao": "Mochila Yepp na cor verde com fitas frontais, bolso lateral em tela e estojo combinando."},

    {"id": "mala-tecido-cinza", "nome": "Mala Tecido - Cinza", "categoria": "Malas", "preco": 300.00,
     "imagem": "imagens/malas/malaTecidoCinza.jpg", "contain": False,
     "descricao": "Mala de tecido na cor cinza."},
    {"id": "mala-tecido-preta", "nome": "Mala Tecido - Preta", "categoria": "Malas", "preco": 300.00,
     "imagem": "imagens/malas/malaTecidoPreta.jpg", "contain": False,
     "descricao": "Mala de tecido na cor preta."},
    {"id": "mala-fibra-preta", "nome": "Mala Fibra - Preta", "categoria": "Malas", "preco": 349.90,
     "imagem": "imagens/malas/mala_preta_S.png", "contain": True,
     "descricao": "Mala de fibra na cor preta."},
    {"id": "mala-fibra-azul", "nome": "Mala Fibra - Azul", "categoria": "Malas", "preco": 349.90,
     "imagem": "imagens/malas/mala_azul_S.png", "contain": True,
     "descricao": "Mala de fibra na cor azul."},
    {"id": "mala-fibra-rose-gold", "nome": "Mala Fibra - Rose Gold", "categoria": "Malas", "preco": 349.90,
     "imagem": "imagens/malas/mala_rosa_S.png", "contain": True,
     "descricao": "Mala de fibra na cor rose gold."},

    # PREÇOS A CONFIRMAR (carteiras)
    {"id": "carteira-ferracini", "nome": "Carteira Ferracini - Preta", "categoria": "Carteiras", "preco": 119.90,
     "imagem": "imagens/carteiras/carteira_ferracini.png", "contain": True,
     "descricao": "Carteira masculina Ferracini na cor preta, com fecho de pressão."},
    {"id": "carteira-levis-slim", "nome": "Carteira Levi's Slim - Preta", "categoria": "Carteiras", "preco": 149.90,
     "imagem": "imagens/carteiras/carteira_levis_slim.png", "contain": True,
     "descricao": "Carteira Levi's modelo slim na cor preta, fina e fácil de levar no bolso."},
    {"id": "carteira-mangang", "nome": "Carteira Manbang - Marrom", "categoria": "Carteiras", "preco": 89.90,
     "imagem": "imagens/carteiras/carteira_mangang.png", "contain": True,
     "descricao": "Carteira masculina Manbang na cor marrom, com acabamento envernizado."},
    {"id": "carteira-mitty", "nome": "Carteira Mitty - Preta", "categoria": "Carteiras", "preco": 99.90,
     "imagem": "imagens/carteiras/carteira_mitty.png", "contain": True,
     "descricao": "Carteira masculina Mitty na cor preta, com fecho de pressão. Acompanha caixa."},
    {"id": "carteira-tommy-hilfiger", "nome": "Carteira Tommy Hilfiger - Preta", "categoria": "Carteiras", "preco": 199.90,
     "imagem": "imagens/carteiras/carteira_tommy_hilfiger.png", "contain": True,
     "descricao": "Carteira Tommy Hilfiger na cor preta, modelo dobrável."},

    # PREÇOS A CONFIRMAR (estojos)
    {"id": "estojo-for-girls", "nome": "Estojo For Girls - Lilás", "categoria": "Estojos", "preco": 59.90,
     "imagem": "imagens/estojos/estojo_for_girls.png", "contain": True,
     "descricao": "Estojo Xeryus For Girls lilás com frente holográfica e fivela."},
    {"id": "estojo-luluca", "nome": "Estojo Luluca", "categoria": "Estojos", "preco": 69.90,
     "imagem": "imagens/estojos/estojo_luluca.png", "contain": True,
     "descricao": "Estojo Luluca matelassê na cor azul-marinho com zíper rosa."},
    {"id": "estojo-preto-divisorias", "nome": "Estojo com Divisórias - Preto", "categoria": "Estojos", "preco": 49.90,
     "imagem": "imagens/estojos/estojo_preto_divisorias.png", "contain": True,
     "descricao": "Estojo preto com divisórias internas e alça de mão."},
    {"id": "estojo-simples-preto", "nome": "Estojo Simples - Preto", "categoria": "Estojos", "preco": 19.90,
     "imagem": "imagens/estojos/estojo_simples_preto.png", "contain": True,
     "descricao": "Estojo simples na cor preta com zíper."},
    {"id": "estojo-stitch", "nome": "Estojo Stitch", "categoria": "Estojos", "preco": 59.90,
     "imagem": "imagens/estojos/estojo_stitch.png", "contain": True,
     "descricao": "Estojo Stitch azul com três zíperes."},
]

PRODUTOS_POR_ID = {produto["id"]: produto for produto in PRODUTOS}


def buscar_produto(produto_id):
    return PRODUTOS_POR_ID.get(produto_id)


def produtos_relacionados(produto, limite=4):
    return [
        p for p in PRODUTOS
        if p["categoria"] == produto["categoria"] and p["id"] != produto["id"]
    ][:limite]
