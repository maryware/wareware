preukg = float(input("Introdueix el preu del kg (en euros): "))
kg = float(input("Introdueix els kgs: "))
tipus = input("Introdueix el tipus de raim: ")
mida = int(input("Introdueix la mida de raim: "))

preuinicial = preukg * kg

if tipus == "A":
    if mida == 1:
        preukg += 0.20
        preufinal = preukg * kg
        diferencia = preufinal - preuinicial
        print(f"El benefici del raim tipus A i mida 1 es de {diferencia} euros")
    elif mida == 2:
        preukg += 0.30
        preufinal = preukg * kg
        diferencia = preufinal - preuinicial
        print(f"El benefici del raim tipus A i mida 2 es de {diferencia} euros")
elif tipus  == "B":
    if mida == 1:
        preukg -= 0.30
        preufinal = preukg * kg
        diferencia = preuinicial - preufinal
        print(f"El benefici del raim tipus B i mida 1 es de {diferencia} euros")
    elif mida == 2:
        preukg -= 0.50
        preufinal = preukg * kg
        diferencia = preuinicial - preufinal
        print(f"El benefici del raim tipus B i mida 2 es de {diferencia} euros")
