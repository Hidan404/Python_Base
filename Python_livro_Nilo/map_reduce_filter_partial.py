from functools import partial, reduce


produtos = [
    {'nome': 'Produto 1', 'preco': 10.0, 'quantidade': 2},
    {'nome': 'Produto 2', 'preco': 20.0, 'quantidade': 1},
    {'nome': 'Produto 3', 'preco': 15.0, 'quantidade': 3},
]


def aumanetar_preco(produto, percentual):
    produto['preco'] *= (1 + percentual / 100)
    return produto

aumentar_10_porcento = map(aumanetar_preco, produtos, [5] * len(produtos))
print(list(aumentar_10_porcento))


produtos_baixos = lambda produto: produto['preco'] < 15.0
produtos_filtrados = filter(produtos_baixos, produtos)
print(list(produtos_filtrados))



total_preco = lambda total, p: total + p['preco'] * p['quantidade']
total = reduce(total_preco, produtos, 0)
print(total)