from array import array

golpe1 = int(input("Dano do ataque 1: "))
golpe2 = int(input("Dano do ataque 2: "))
golpe3 = int(input("Dano do ataque 3: "))

danos = array('i', [golpe1, golpe2, golpe3])

total = 0
for d in danos:
    total += d

print("Dano total do combo:", total)
