# Algorisme que sumi tots els números parells compresos entre 2 i 100.
suma = 0
for num in range(2, 100):
    if num % 2 == 0:
        suma += num
print(f"La suma de tots els números parells compresos entre 2 i 100 es: {suma}")