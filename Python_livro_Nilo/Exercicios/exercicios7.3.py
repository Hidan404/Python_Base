f1 = "cta"
f2 = "abc"

def letras_em_comum(f1, f2):
    letras_nao_comun= []
    for l in f1:
        if l not in f2:
            letras_nao_comun.append(l)
    for j in f2:
        if j not in f1:
            letras_nao_comun.append(j)
    letras_nao_comun = ''.join(letras_nao_comun)
    return letras_nao_comun        

print(letras_em_comum(f1, f2))