f1 = "AACTBF"
f2 = "CBT"


def letras_em_comum(f1, f2):
    letras_set = []
    for letra in f1:
        if letra in f2:
            letras_set.append(letra)
    letras_set = ''.join(letras_set)
    return letras_set


print(letras_em_comum(f1, f2))