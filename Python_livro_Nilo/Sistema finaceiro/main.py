from services import DespesasService


class Main:
    def __init__(self):
        self.despesas_service = DespesasService()

    def menu(self):
        print("1. Adicionar despesa")
        print("2. Ler despesas")
        print("3. Atualizar despesa")
        print("4. Remover despesa")
        print("5. Sairn\n")

    def run(self):
        while True:
            try:
                print("Sistema de Controle de Despesas")
                self.menu()

                opcao = input("Digite uma opçao:")
            except Exception as e:
                print(f"Ocorreu um erro: {e}")    