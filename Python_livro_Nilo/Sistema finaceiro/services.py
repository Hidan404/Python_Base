from repositories import DespesasRepository



class DespesasService:
    def __init__(self):
        self.despesas = DespesasRepository()

    def adicionar_despesa(self, id, descricao, valor):
        try:
            if isinstance(valor, (int, float)) and valor > 0 and isinstance(descricao, str) and len(descricao) > 2:
                self.despesas.adicionar_despesa((id, descricao, valor))
            else:
                print("Valor inválido. A despesa não foi adicionada.")
        except ValueError as v:
            print(f"Digite somente numeros {v}")

    def ler_despesas(self):
        despesas = self.despesas.listar_despesas()        
        if not despesas:
            print("Despesas não encontradas") 
        else:
            for despesa in despesas:
                print(f"ID: {despesa[0]}, Descrição: {despesa[1]}, Valor: {despesa[2]}")  


    def atualizar_despesa(self, id, descricao, valor):
        if self.despesas.atualizar_despesa(id, descricao, valor):
            print(f"Despesa {id} atualizada com sucesso.")
        else:
            print(f"Despesa {id} não encontrada.")