#52.- Crea un programa que vagi demanant a l'usuari introduir números per teclat fins a introduir el número 0.
# Cada número introduït s'afegirà a una llista. Un cop introduïts tots els números, es mostrarà per pantalla
# tots ells en una única línia, així com la suma de tots ells en una altra línia i la quantitat de números introduïts en una altra.
# S'haurà de validar que l'usuari no introdueixi caràcters no numèrics.
nums = []
num = int(input("Introdueix un número: "))
while num != 0:
    if num in range(0, 10000000):
        nums.append(num)
    else:
        print("Introdueix un número i no una altre cosa.")
    num = int(input("Introdueix un número: "))
print(nums)
print(sum(nums))
print(len(nums))