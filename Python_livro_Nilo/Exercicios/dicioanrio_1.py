akatsuki = {
    "Itachi": "Sharingan",
    "Kisame": "Samehada",
    "Deidara": "Clay",
    "Sasori": "Puppet",
    "Hidan": "Scythe",
    "Kakuzu": "Hearts",
    "Konan": "Paper",
    "Tobi": "Kamui",
}

for membro, habilidade in akatsuki.items():
    if akatsuki.get(membro) == "Sharingan":
        print(f"{membro} possui a habilidade {habilidade}.")



tabela = { "batata": 2.5, "arroz": 3.0, "feijão": 4.0, "macarrão": 1.5 }


'''while True:
    produto = input("Digite um produto: ").strip().lower()


    if produto in tabela:
        print(f"{tabela[produto]:5.2f}")
    if produto == "deletar":
        deletar = input("Digite um produto: ").strip().lower()
        if deletar in tabela:
            del tabela[deletar]
            print(f"{deletar} deletado da tabela.")
        for key, value in tabela.items():
            print(f"{key}: {value:5.2f}")        
    else:
        print("Produto não encontrado na tabela.")    

    if produto == "sair":
        break
   '''

estoque = {
    "batata": [{"quantidade": 10, "preco": 2.5}],
    "cenoura": [{"quantidade": 15, "preco": 3.0}],
    "feijão": [{"quantidade": 20, "preco": 4.0}]
}


total = 0
print("Vendas realizadas:")

for produto, detalhes in estoque.items():
    preco = detalhes[0]["preco"]
    quantidade = detalhes[0]["quantidade"]
    print(f"{produto}: {preco} x {quantidade} =  {preco * quantidade}")
    total+= preco * quantidade

print(f"Total: {total}")    

for produto in enumerate(estoque):
    print(f"{produto[0]}: {produto[1]} kkk")