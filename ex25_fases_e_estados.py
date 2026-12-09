fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]
concluidas = [True, True, False, False]

for i in range(len(fases)):
    if concluidas[i]:
        print(f"{fases[i]}: Concluída")
    else:
        print(f"{fases[i]}: Bloqueada")
