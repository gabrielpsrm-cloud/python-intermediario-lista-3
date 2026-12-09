convidados = ["Ana", "Bia", "Caio", "Davi", "Eva"]

nome = input("Digite o seu nome: ")

if nome in convidados:
    print("Entrada liberada!")
else:
    print("Entrada barrada!")

print("Total de convidados:", len(convidados))
