#24. Algorisme que va sumant 2 nombres fins que es detecta una suma de zeros.
suma = 1
while suma != 0:
    num1 = int(input("Introdueix un nombre: "))
    num2 = int(input("Introdueix un altre nombre: "))
    suma = num1 + num2
    print(f"La suma de los dos números es: {num1} + {num2} = {suma}")

print("Acabat!")