carrinho = []

while True:
    produto = input("Produto (ou 'fim' para encerrar): ")
    if produto == "fim":
        break
    carrinho.append(produto)

print("\nItens comprados:")
for item in carrinho:
    print("-", item)
