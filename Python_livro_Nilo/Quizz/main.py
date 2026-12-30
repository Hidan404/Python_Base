from jogo import Jogo
from ranking import Ranking


class Main:
    def __init__(self):
        self.jogo = None
        self.ranking = Ranking()

    def iniciar(self):
        while True:
            print("\nBem-vindo ao Quiz!")
            jogador = input("Digite o nome do jogador (ou 'sair' para encerrar): ").strip()
            if jogador.lower() == 'sair':
                break

            self.jogo = Jogo(jogador)
            self.jogo.jogar()

            pontuacao = self.jogo.pontuacao_jogo()
            print(f"\n{jogador}, sua pontuação final é: {pontuacao}")
            self.ranking.ranking_Pontuacao_salvar(jogador, pontuacao)   
            print("\nRanking atualizado:")
            ranking_atual = self.ranking.carregar_ranking()
            self.ranking.classificar_ranking(ranking_atual)

if __name__ == "__main__":
    main = Main()
    main.iniciar()            