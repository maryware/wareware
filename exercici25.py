#25. Dissenya un algorisme corresponent a un programa que donats 10 nombres ens calculi la seva mitjana aritmètica.
total = 0
contador = 0
while contador < 10:
    num = int(input("Introdueix un nombre: "))
    total += num
    contador += 1
    mitjana = total / 10
print(f"La mitjana aritmètica es: {mitjana}")