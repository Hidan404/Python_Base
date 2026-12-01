t1 = "AATTGGAA"
t2 = "TG"
t3 = "AC"

def substituir_letras(t1, t2, t3):
    for l in t1:
        if l in t2:
            t1 = t1.replace(l, t3[t2.index(l)])
    return t1

print(substituir_letras(t1, t2, t3))

print(t1.index("A"), t1.replace)