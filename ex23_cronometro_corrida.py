from array import array

volta1 = float(input("Tempo da volta 1 (s): "))
volta2 = float(input("Tempo da volta 2 (s): "))
volta3 = float(input("Tempo da volta 3 (s): "))

tempos = array('f', [volta1, volta2, volta3])

for i in range(len(tempos)):
    print(f"Volta {i + 1}: {tempos[i]:.2f} s")
