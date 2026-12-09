fila = []

while True:
    print("\n1 - Adicionar pessoa")
    print("2 - Chamar próximo")
    print("3 - Mostrar fila")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome da pessoa: ")
        fila.append(nome)
    elif opcao == "2":
        if len(fila) > 0:
            print("Chamando:", fila.pop(0))
        else:
            print("A fila está vazia!")
    elif opcao == "3":
        print("Fila:", fila)
    elif opcao == "4":
        print("Encerrando...")
        break
    else:
        print("Opção inválida!")
