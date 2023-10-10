#Dissenya un algorisme corresponent a un programa que donada una
# sèrie de nombres, determini si la seqüència està formada exclusivament per valors positius.
#El bucle acaba amb el nombre 0.
positiu = True
num = int(input("Introdueix un nombre: "))
while num != 0:
    if num < 0:
        positiu = False
    num = int(input("Introdueix un nombre: "))
if positiu:
    print("La seqüència està formada exclusivament per valors positius.")
else:
    print("La seqüència conté valors negatius.")