texto = "TTAAC"

letras = {}
for l in texto:
    letras[l] = letras.get(l, 0) + 1
    print(f"{l}: {letras[l]}x")
