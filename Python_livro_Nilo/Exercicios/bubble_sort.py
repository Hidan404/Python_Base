lista = [3, 2, 3, 1, 10]
fim = 5

while fim > 1:
    trocou = False
    x = 0
    while x < (fim - 1):
        trocou = True
        if  lista[x] < lista[x + 1]:
            lista[x] = lista[x + 1]
            lista[x + 1] = lista[x]

        x += 1
    if not trocou:
        break
    fim -= 1


print(f"Lista ordenada: {lista}")


# foi sdsdsd
'''
ererere
sdsdsds
sdsdsds
'''

