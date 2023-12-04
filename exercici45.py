#45. Si tenim una cadena amb un nom i cognoms, realitzar un programa que mostri les inicials en majúscul
nomm = ""
nom = input("Introdueix un nom: ")
paraules = nom.split()
for paraula in paraules:
    nomm += paraula.capitalize() + " "
print(nomm)