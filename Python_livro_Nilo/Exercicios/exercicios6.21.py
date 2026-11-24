lista1 = [1, 2, 3, 4, 5]
lista2 = [6, 2, 8, 9, 10]


elementos_comum = set(lista1) & set(lista2)
print(elementos_comum) 

elementos_nao_estao_1 = set(lista1) - set(lista2)
print(elementos_nao_estao_1)

elementos_nao_estao_2 = set(lista2) - set(lista1)
print(elementos_nao_estao_2)

elementos_nao_repetidos = set(lista1) ^ set(lista2)
print(elementos_nao_repetidos)