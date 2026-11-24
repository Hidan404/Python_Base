

class Despesas:
    def __init__(self):
        self.despesas = []

    def adicionar_despesa(self, id, descricao, valor):
        try:
            if isinstance(valor, (int, float)) and valor > 0 and isinstance(descricao, str) and len(descricao) > 2:
                self.despesas.append((id, descricao, valor))
            else:
                print("Valor inválido. A despesa não foi adicionada.")
        except ValueError as v:
            print(f"Digite somente numeros {v}")  


    def ler_despesas(self):
        if not self.despesas:
            print("Desepsas não cadastradas") 
        if self.despesas:
            print("Despesas")
            for id, descricao, valor in self.despesas:
                print(f"{id} - {descricao} : {valor:5.2f}")


    def atualizar_despesa(self, id, descricao, valor):
        for depesa in self.despesas:
            if depesa[0] == id:
                self.despesas.remove(depesa)
                self.adicionar_despesa(id, descricao, valor)
                print(f"Despesa {id} atualizada com sucesso.")
                return

    def remover_despesa(self, id):
        for despesa in self.despesa:
            if despesa[0] == id:
                self.despesas.remove(despesa)
                print(f"Despesa removida /{self.despesas[despesa[0]]} com sucesso.")
                return


