from art import text2art

def contar_vogais(texto):
    titulo = text2art("Contador de Vogais", font="small")
    print(titulo)

    vogais = "AEIOU"
    contador = 0
    letras = {}

    for l in texto:
        if l.upper() in vogais:
            contador+= 1
            letras[l.upper()] = letras.get(l.upper(), 0) + 1

    return f"Total de vogais: {contador}\n{letras}"      




if __name__ == "__main__":
    texto = input("Digite um texto: ")
    resultado = contar_vogais(texto)
    print(resultado)
