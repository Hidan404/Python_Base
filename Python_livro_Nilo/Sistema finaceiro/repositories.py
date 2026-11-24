from models import Despesas

class DespesasRepository:
    def __init__(self):
        self.despesas = Despesas().despesas

    def adicionar_despesa(self, despesa):
        self.despesas.append(despesa)

    def listar_despesas(self):
        return self.despesas

    def remover_despesa(self, despesa):
        if despesa in self.despesas:
            self.despesas.remove(despesa)

    def atualizar_despesa(self, id, nova_descricao, novo_valor):
        for i, despesa in enumerate(self.despesas):
            if despesa[0] == id:
                self.despesas[i] = (id, nova_descricao, novo_valor)
                return True
        return False        