#Algorisme que trobi la suma dels n primers nombres imparells.
#Exemple:
#n=5
#1 3 5 7 9 → 25
suma = 0
contador = 0
num = int(input("Introdueix un nombre: "))
for i in range(1, 10000):
    if i % 2 != 0:
        suma += i
        contador += 1
        if contador == num:
            break
print(f"La suma dels {num} primers imparells es: {suma}")