lista_pecas = []
lista_qntd = []

while True:
    print("\n" + "="*15)
    print("Inventario de peças")
    print("="*15)
    print("1 - Cadastrar peça")
    print("2 - Exibir peças disponiveis")
    print("3 - Remover quantidade")
    print("4 - Sair")    

    opcao = input("==Escolha uma das opçoes== ")

    if opcao == "1":
        nome = input("Digite o nome da peça: ").title()
        quantidade = int(input("Quantidade a ser adicionada? "))

        lista_pecas.append(nome)
        lista_qntd.append(quantidade)
        print(f"Adicionado: {quantidade}x {nome}")

    elif opcao == "2":
        print("\n--- RELATÓRIO DE ESTOQUE ---")
        for i in range(len(lista_pecas)):
            print(f"Produto: {lista_pecas[i]} | Qtd: {lista_qntd[i]}")
    
    elif opcao == "3":
        print(f"Essas sao as peças disponives {lista_pecas}")
        peca_busca = input("Qual peça você deseja retirar: ").title()
        
        if peca_busca in lista_pecas:
            indice = lista_pecas.index(peca_busca)
            tirar_valor = int(input(f"Existem {lista_qntd[indice]} unidades. Quantas quer tirar? "))
            
            lista_qntd[indice] = lista_qntd[indice] - tirar_valor
            print(f"Novo saldo de {peca_busca}: {lista_qntd[indice]}")
        else:
            print("Peça não encontrada no sistema.")

    elif opcao == "4":
        print("Saindo...")
        break
    
    else:
        print("Opção inválida!")