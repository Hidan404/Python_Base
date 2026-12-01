palavra = "Hidan"

print(palavra.center(20, "-"))
print(f"{palavra:-^20}")
print(f"{palavra:->20}")
print(f"{palavra:-<20}")


frase = "Eu alcancarei meu eu superior e eu vou subir em um pedestal de aço".lower()

print(frase.replace("eu", "Eu", 2))