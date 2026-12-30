from pathlib import Path
import json
import random


class Jogo:
    def __init__(self, jogador):
        self.jogador = jogador
        self.acertos = 0
        self.erros = 0
        self.classificar = {"rapido": 10, "medio": 5, "lento": 2}

    def carregar_json(self) -> dict:
        carregar_arquivo = Path(__file__).parent / "perguntas.json"

        if carregar_arquivo.exists():
            with open(carregar_arquivo, "r", encoding="utf-8") as arquivo_json:
                return json.load(arquivo_json)
        
        estrutura_padrao = {"perguntas": []}
        with open(carregar_arquivo, "w", encoding="utf-8") as arquivo_json:
            json.dump(estrutura_padrao, arquivo_json, ensure_ascii=False, indent=4)
            
        return estrutura_padrao


    

    def embaralhar_perguntas(self, dados: dict) -> list:
        perguntas_lista = dados.get("perguntas", [])
        random.shuffle(perguntas_lista)
        return perguntas_lista

    def pontuacao_jogo(self) -> int:
        return self.acertos

    def jogar(self):
        dados = self.carregar_json()
        perguntas_embaralhadas = self.embaralhar_perguntas(dados=dados)
        total_perguntas = len(perguntas_embaralhadas)

        print(f"Bem-vindo ao jogo, {self.jogador}!")
        print(f"Você tem {total_perguntas} perguntas para responder.")

        for pergunta in perguntas_embaralhadas:
            while self.erros < 3:
                try:
                    resposta_usuario = input(f"{pergunta['pergunta']} (Digite a letra da resposta correta): ").strip().lower()

                    for letra, resposta in pergunta['alternativas'].items():
                        print(f"{letra} : {resposta}")
                        if resposta_usuario == letra.upper():
                            if resposta_usuario == pergunta['resposta_correta'].lower():
                                print("Resposta correta!")
                                self.acertos += 1
                            else:
                                print(f"Resposta incorreta! A resposta correta era: {pergunta['resposta_correta']}")
                                self.erros += 1
                            break
                    else:
                        print("Opção inválida. Por favor, escolha uma das alternativas fornecidas.") 
                except KeyboardInterrupt:
                    print("\nJogo interrompido pelo usuário.")
                    break


#print(perguntas_embaralhadas)



j = Jogo("ronald")
dados = j.carregar_json()
#print(dados)
j.embaralhar_perguntas(dados)

j.jogar()
