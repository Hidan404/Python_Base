import random
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

def caminho_arquivo():
    caminho = Path(__file__).parent / "palavras.txt"
    return caminho
def criar_arquivo_palavras():
    caminho = caminho_arquivo()
    path = str(caminho)
    
    while True:
        try:
            with open(path, "w") as arquivo:
                while True:
                    palavra = input("Digite uma palavra para adicionar ao arquivo (ou 'sair' para encerrar): ").lower().strip()
                    if palavra == 'sair':
                        break
                    if not palavra.isalpha():
                        raise ValueError("A palavra deve conter apenas letras.")
                    arquivo.write(palavra + "\n")
            logging.info("Arquivo 'palavras.txt' criado com sucesso!")
            break
        except ValueError as e:
            logging.error(e)
            continue


def ler_arquivo_palvars():
    caminho = caminho_arquivo()
    path = str(caminho)
    escolher = input("Deseja criar um arquivo de palavras? (s/n): ").lower().strip()
    if escolher == 's':
        criar_arquivo_palavras()

    try:
        with open(path, "r") as arquivo:
            palavras = []
            for linha in arquivo.readlines():
                palavra = linha.strip()
                if palavra:
                    palavras.append(palavra)
            return palavras
    except FileNotFoundError:
        logging.error("Arquivo 'palavras.txt' não encontrado.")
        return []

def palavra_secreta() -> str:
    palavra = ler_arquivo_palvars()
    palavra_escolhida = random.choice(palavra)
    return palavra_escolhida

def nome_jogador() -> str:
    return input("Digite seu nome: ").strip()

def inicio():
    print("Jogo da forca simples\n")
    nome = nome_jogador()
    print(f"Bem-vindo(a), {nome}! Vamos começar o jogo.")

    
    digitados = []
    erros = 0
    contador = 0
    palavra = palavra_secreta()
    sombra = ["_" for _ in palavra]
    while contador < len(palavra):
        print(f"Palavra: {sombra}\n")
        deseja_chutar_palavra = input("Deseja chutar a palavra? (s/n): ").lower().strip()
        if deseja_chutar_palavra == 's':
            chute_palavra = input("Digite a palavra: ").lower().strip()
            if chute_palavra == palavra:
                print(f"Parabéns! Você acertou a palavra '{palavra}'.")
                break
            else:
                erros += 1
                print(f"Ops! A palavra '{chute_palavra}' não é a correta.") 
        alternativa = input("Deseja jogar com a palavra escolhida? (s/n): ").lower().strip()
        if alternativa == 'n':
            palavra = palavra_secreta()
            sombra = ["_" for _ in palavra]

            break
        else:
            contador += 1
            print(f"Você tem {len(palavra) - contador} tentativas restantes para escolher uma palavra válida.")
            chute = input("Digite uma letra para tentar adivinhar: ").lower().strip()

            if chute in digitados:
                print("Você já tentou essa letra!")
                continue
            digitados.append(chute)

            if chute in palavra and (len(palavra) - contador) > 0:
                for i in range(len(palavra)):
                    if chute == palavra[i]:
                        sombra[i] = chute
                print(f"{logging.info(f'Parabéns! A letra "{chute}" está na palavra.')}")
            else:
                erros += 1
                print(f"Ops! A letra '{chute}' não está na palavra.")
            if contador == len(palavra):
                print(f"Fim de jogo! A palavra era '{palavra}'.")
                break    



inicio()


