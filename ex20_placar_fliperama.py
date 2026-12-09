from array import array

placares = array('i', [150, 320, 480, 900])

nova = int(input("Nova pontuação: "))
placares.append(nova)

print("Pontuações registradas:")
for p in placares:
    print(p)
