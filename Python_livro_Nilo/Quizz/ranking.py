from pathlib import Path

from jogo import Jogo
import json


class Ranking: 
    def __init__(self):
        self.classificar = {"rapido": 10, "medio": 5, "lento": 2}


    def ranking_Pontuacao_salvar(self, jogador: str, pontuacao: int):  
        ranking_arquivo = Path(__file__).parent / "ranking.json"
    
        if ranking_arquivo.exists():
            with open(ranking_arquivo, "r", encoding="utf-8") as arquivo_json:
                ranking = json.load(arquivo_json)
        else:
            ranking = {}
    
        if jogador in ranking:
            ranking[jogador] += pontuacao
        else:
            ranking[jogador] = pontuacao
    
        with open(ranking_arquivo, "w", encoding="utf-8") as arquivo_json:
            json.dump(ranking, arquivo_json, ensure_ascii=False, indent=4) 

    def classificar_ranking(self, ranking: dict):
            for jogador, pontuacao in ranking.items():
                if pontuacao >= self.classificar["rapido"]:
                    classificacao = "Rápido"
                elif pontuacao >= self.classificar["medio"]:
                    classificacao = "Médio"
                else:
                    classificacao = "Lento"
    
                print(f"Jogador: {jogador}, Pontuação: {pontuacao}, Classificação: {classificacao}")           
