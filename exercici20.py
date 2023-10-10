#Dissenya un algorisme corresponent a un programa que donat un nombre, determini si és parell o imparell.
num = int(input("Introdueix un nombre: "))
while num != 0:
    if num % 2 == 0:
        print("El nombre és parell.")
    else:
        print("El nombre és imparell.")
    num = int(input("Introdueix un nombre: "))
print("Aquest programa ha finalitzat.")
