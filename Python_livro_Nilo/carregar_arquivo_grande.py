from pathlib import Path
import json


path = Path("/home/hidan/arquivo_grande.txt")


with open(path, "r", encoding="utf-8") as arquivo:
    for l in arquivo.readline():
        print(l)


dict_dados_pessoas = {
    "nome": "João",
    "idade": 30,
    "cidade": "São Paulo"
}       


with open(Path(__file__).parent / "dados.json", "w", encoding="utf-8") as arquivo_json:
    json.dump(dict_dados_pessoas, arquivo_json, ensure_ascii=False, indent=4)
    print("Arquivo JSON criado com sucesso!")