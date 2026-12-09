ponto_inicial = (10, 20)
bau_tesouro = (85, 140)

horizontal = bau_tesouro[0] - ponto_inicial[0]
vertical = bau_tesouro[1] - ponto_inicial[1]

print(f"Distância horizontal: {horizontal} passos")
print(f"Distância vertical: {vertical} passos")
print(f"O herói precisa dar {horizontal + vertical} passos no total.")
