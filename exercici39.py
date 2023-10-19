#39. Algorisme que llegeixi nombres enters fins trobar 0,
# i ens mostri el màxim, el mínim i la mitjana de tots ells. Pensa com haurem d'inicialitzar les variables.

cont = 0
min = 1000
max = 0
suma = 0
x = ""

num = input("Introdueix una serie de  nombres: ")
for i in num:
    if i == " ":
        if int(x) > max:
            max = int(x)
        if int(x) < min:
            min = int(x)
        cont += 1
        suma += int(x)
        x = ""
    x += i
mitjana = suma / cont
print(f"La mitjana és {mitjana}")
print(f"El maxim es {max}")
print(f"El minim es {min}")
print(f"La suma és {suma}")


