inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]

print("Inventário:", inventario)
indice = int(input("Número do índice do item que deseja usar (0 a 3): "))

item_usado = inventario.pop(indice)
print("Item consumido:", item_usado)
print("O que restou:", inventario)
