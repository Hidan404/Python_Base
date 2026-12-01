texto1 = "AABBEFAATT"
texto2 = "BE"

def verificar_string(texto1, texto2):
    if texto1.find(texto2) != -1:
        print(f"resultado: {texto2} encontrado em {texto1} na posição {texto1.find(texto2)}")
    else:
        print(f"resultado: {texto2} não encontrado em {texto1}")

verificar_string(texto1, texto2)        