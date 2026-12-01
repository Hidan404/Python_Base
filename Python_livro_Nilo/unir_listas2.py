from itertools import zip_longest


def zipper(lista1, lista2):
    intervalo = min(len(lista1), len(lista2))
    print(intervalo)
    tupla = ()

    for i in range(intervalo):
        tupla += ((lista1[i], lista2[i]),)

    return tupla

lista1 = [1, 2, 3, 4, 5]
lista2 = ['a', 'b', 'c']

print(zipper(lista1, lista2))

print(list(zip(lista1, lista2)))
print(list(zip_longest(lista1, lista2, fillvalue="Não tem")))
