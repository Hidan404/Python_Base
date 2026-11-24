import copy

produtos = [
    {"nome": "Abacate", "preco": 10.0, "quantidade": 5},
    {"nome": "Bacaba", "preco": 20.0, "quantidade": 3},
    {"nome": "Carne", "preco": 15.0, "quantidade": 8},
]   

porcentagem = float(input("Digite o valor: "))

for p in produtos:
    p["preco"]*= (1 + porcentagem / 100)

print(produtos)

novos_produtos = copy.deepcopy(produtos)
print(novos_produtos)

ordem_decrescente = sorted(novos_produtos, key=lambda x: x["nome"], reverse=True)
for p in ordem_decrescente:
    print(f"Nome: {p['nome']}, Preço: {p['preco']}, Quantidade: {p['quantidade']}")



preco_crescente  = copy.deepcopy(sorted(novos_produtos, key= lambda x: x["preco"]))
for p in preco_crescente:
    print(f"Nome: {p['nome']}, Preço: {p['preco']}, Quantidade: {p['quantidade']}")