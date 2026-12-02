from itertools import zip_longest


def com_zipper(lista1, lista2):
    def decorator(func):
        def wrapper(*args, **kwargs):
            resultado = func(*args, **kwargs)
            # faz algo com resultado + zipper(lista1, lista2), se quiser
            return resultado
        return wrapper
    return decorator

lista1 = [1, 2, 3, 4, 5]
lista2 = ['a', 'b', 'c']

#print(zipper(lista1, lista2))

#print(list(zip(lista1, lista2)))
#print(list(zip_longest(lista1, lista2, fillvalue="Não tem")))


@com_zipper(lista1, lista2)
def unir_listas(lista1, lista2):
    return list(zip_longest(lista1, lista2, fillvalue="Não tem"))   

for i in unir_listas(lista1, lista2):
    print(i)