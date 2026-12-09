from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])

codigo = int(input("Código do lanche (0 a 3): "))
dinheiro = float(input("Dinheiro que você tem: R$ "))

if dinheiro >= precos[codigo]:
    print(f"Troco: R$ {dinheiro - precos[codigo]:.2f}")
else:
    print(f"Faltam R$ {precos[codigo] - dinheiro:.2f}")
