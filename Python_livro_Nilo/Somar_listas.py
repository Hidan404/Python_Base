from itertools import zip_longest


lista1 = [1, 2, 3, 4, 5]
lista2 = [1, 2, 3]

soma = [x + y for x, y in  zip(lista1, lista2)]
print(soma)

soma_valores_nao = [x +y for x, y in zip_longest(lista1, lista2, fillvalue=0)]
print(soma_valores_nao)
soma_ = []
for x, y in zip(lista1, lista2):
    soma_.append(x + y)
print(soma_)