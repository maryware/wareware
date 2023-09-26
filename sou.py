print("Volem calcular un sou base més un 10% extra per comissió "
      "de les seves vendes, el venedor vol saber quants diners obtindrà per concepte de comissions per les tres vendes que "
      "realitza en el mes i el total que rebrà al mes tenint en compte el seu sou base i comissions.")
sou = float(input("introdueix sou base: "))
v1 = float(input("introdueix la primera venda: "))
v2 = float(input("introdueix la segona venda: "))
v3 = float(input("introdueix la última venda: "))

comisionsv = 10*(v1 + v2 + v3)/100
total = sou + comisionsv

print(comisionsv)
print(total)