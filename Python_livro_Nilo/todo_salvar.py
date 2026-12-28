import os
import json
from pathlib import Path


def criar_arquivo_json():
    caminho_arquivo = Path(__file__).parent / "tarefas.json"
    if not caminho_arquivo.exists():
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo_json:
            json.dump([], arquivo_json, ensure_ascii=False, indent=4)
            print("Arquivo JSON criado com sucesso!")

    return caminho_arquivo


def carregar_tarefas():
    caminho_arquivo = criar_arquivo_json()
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo_json:
        tarefas = json.load(arquivo_json)
        return tarefas


def salvar_tarefas(tarefas):    
    caminho_arquivo = criar_arquivo_json()
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo_json:
        json.dump(tarefas, arquivo_json, ensure_ascii=False, indent=4)
        print("Tarefas salvas com sucesso!")    


def listar(tarefas):
    print()
    if not tarefas:
        print('Nenhuma tarefa para listar')
        return

    print('Tarefas:')
    for tarefa in tarefas:
        print(f'\t{tarefa}')
    print()


def desfazer(tarefas, tarefas_refazer):
    print()
    if not tarefas:
        print('Nenhuma tarefa para desfazer')
        return

    tarefa = tarefas.pop()
    print(f'{tarefa=} removida da lista de tarefas.')
    tarefas_refazer.append(tarefa)
    print()
    listar(tarefas)


def refazer(tarefas, tarefas_refazer):
    print()
    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return

    tarefa = tarefas_refazer.pop()
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)


def adicionar(tarefa, tarefas):
    print()
    tarefa = tarefa.strip()
    if not tarefa:
        print('Você não digitou uma tarefa.')
        return
    salvar_tarefas(tarefas)
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)


tarefas = []
tarefas_refazer = []

tarefas = carregar_tarefas()
print(tarefas)

while True:
    print('Comandos: listar, desfazer e refazer')
    tarefa = input('Digite uma tarefa ou comando: ')

    comandos = {
        'listar': lambda: listar(tarefas),
        'desfazer': lambda: desfazer(tarefas, tarefas_refazer),
        'refazer': lambda: refazer(tarefas, tarefas_refazer),
        'clear': lambda: os.system('clear'),
        'adicionar': lambda: adicionar(tarefa, tarefas),
    }
    comando = comandos.get(tarefa) if comandos.get(tarefa) is not None else \
        comandos['adicionar']
    comando()
