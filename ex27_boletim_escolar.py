from array import array

notas = array('f', [])

for i in range(4):
    nota = float(input(f"Nota do {i + 1}º bimestre: "))
    notas.append(nota)

soma = 0
for n in notas:
    soma += n

media = soma / len(notas)
print(f"Média: {media:.2f}")

if media >= 7.0:
    print("Aprovado")
elif media >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")
