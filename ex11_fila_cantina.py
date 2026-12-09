fila = ["Ana", "Pedro", "João"]

novo = input("Nome do novo aluno: ")
fila.append(novo)

saiu = fila.pop(0)
print(f"{saiu} saiu para lanchar.")
print("Fila atual:", fila)
