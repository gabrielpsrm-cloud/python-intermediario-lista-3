from array import array

OURO_INICIAL = 100
heroi = ("Aventureiro", "Guilda de Bronze")
produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])
mochila = []

ouro = OURO_INICIAL

while True:
    print(f"\n=== Loja da Taverna === (Ouro: {ouro:.2f})")
    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]} (R$ {precos[i]:.2f})")

    escolha = int(input("Qual item deseja comprar? (-1 para sair): "))

    if escolha == -1:
        break

    if 0 <= escolha < len(produtos):
        if ouro >= precos[escolha]:
            ouro -= precos[escolha]
            mochila.append(produtos[escolha])
            print(f"Você comprou: {produtos[escolha]}")
        else:
            print("Ouro insuficiente!")
    else:
        print("Item inválido!")

print("\n=== Ficha do Herói ===")
print(f"Classe: {heroi[0]}")
print(f"Guilda: {heroi[1]}")
print("Itens comprados:", mochila)
print(f"Ouro restante: {ouro:.2f}")
