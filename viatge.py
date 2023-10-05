alumnes = 0
cost = 0
alumnes = int(input("Introdueix el nombre d'alumnes: "))
while alumnes == 0
    alumnes = int(input("Introdueix el nombre d'alumnes: "))
    if alumnes >= 100:
        cost = 65
    elif alumnes in range(50, 99):
        cost = 70
    elif alumnes in range(30, 49):
        cost = 95
    elif alumnes < 30:
        cost = 4000 / alumnes
costotal = cost * alumnes
print(f"El cost total per {alumnes} alumnes és de {costotal} euros i cada alumne ha de pagar {cost} euros")