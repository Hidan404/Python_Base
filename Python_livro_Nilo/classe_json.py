class pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def __str__(self):
        return f'Nome: {self.nome}, Idade: {self.idade}'    

pessoas = pessoa("João", 30)

classe_em_dict = pessoas.__dict__
print(classe_em_dict)
print(pessoas)

import json
from pathlib import Path

caminho_arquivo = Path(__file__).parent / "pessoas.json"

with open(caminho_arquivo, "w", encoding="utf-8") as arquivo_json:
    json.dump(classe_em_dict, arquivo_json, ensure_ascii=False, indent=4)



def ler_json():
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo_json:
        dados = json.load(arquivo_json)
        return dados    

print(ler_json())    

 