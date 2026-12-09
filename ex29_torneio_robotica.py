from array import array

equipes = ("Titãs", "Fênix", "Dragões")
pontos = array('i', [0, 0, 0])

for rodada in range(2):
    print(f"\n--- Rodada {rodada + 1} ---")
    for i in range(len(equipes)):
        valor = int(input(f"Pontos da equipe {equipes[i]}: "))
        pontos[i] += valor

print("\nPlacar oficial:")
for i in range(len(equipes)):
    print(f"{equipes[i]}: {pontos[i]} pontos")
