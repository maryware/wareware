print("Aquest programa et calcula la potencia de un nombre.")
num = int(input("Diga'm el numero base de la potencia: "))
ex = int(input("Diga'm el exponent de la potencia: "))
if ex >= 1:
    resultat = pow(num,ex)
    print(f"El resultat és {resultat}")
elif ex == 0:
    print("El resultat és 1")
else:
    resultatn = abs(1/(pow(num,ex)))
    print(f"El resultat és {resultatn}")
