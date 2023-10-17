#26. Calcular les qualificacions d'un grup d'alumnes. La nota final de cada alumne es calcula seguint el criteri:
# la part pràctica val el 10%; la part de problemes val un 50% i la part teòrica el 40%.
# Llegirà tres notes de cada alumne fins trobar les tres notes com a 0. Les notes han d'estar entre 1 i 10,
# si no ho estan, no imprimirà les notes, donarà error i llegirà les d'un altre alumne.
nota = True
while True:
    nota1 = float(input("Introdueix la primera nota: "))
    nota2 = float(input("Introdueix la segona nota: "))
    nota3 = float(input("Introdueix la terçera nota: "))
    if nota1 == 0 and nota2 == 0 and nota3 == 0:
        break
    elif nota1 > 10 or nota2 > 10 or nota3 > 10:
        print("Les notes han de estar entre 1 i 10")
        continue
    else:
        nota1 = nota1 * 0.1
        nota2 = nota2 * 0.5
        nota3 = nota3 * 0.4
        total = nota1 + nota2 + nota3
        print(f"La nota final dels alumnes es: {total}")
print("Acabat!")
