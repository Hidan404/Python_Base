

class Despesas:
    def __init__(self):
        self.despesas = []

    def adicionar_despesa(self, descricao, valor):
        try:
            if isinstance(valor, (int, float)) and valor > 0 and isinstance(descricao, str) and len(descricao) > 2:
                self.despesas.append((descricao, valor))
            else:
                print("Valor inválido. A despesa não foi adicionada.")
        except ValueError as v:
            print(f"Digite somente numeros {v}")  


    def ler_despesas(self):
        if not self.despesas:
            print("Desepsas não cadastradas") 
        if self.despesas:
            print()             
