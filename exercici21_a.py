# Algorisme que trobi la suma dels 5 primers nombres imparells entrats per teclat.
# Exemple:
#2 3 5 1 7 6 3 → 19

suma = 0
contador = 0
num = int(input("Introdueix un nombre: "))
while num != 0:
    num = int(input("Introdueix un nombre: "))
    if num % 2 != 0:
        contador += 1
        if contador == 6:
            continue
        suma += num
    else:
        continue
print(f"La suma dels 5 primers imparells es: {suma}")