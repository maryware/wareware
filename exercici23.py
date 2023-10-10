#Algorisme que donades les hores setmanals i el preu hora treballades,
# si aquestes passen de 40 hores les hores extraordinàries es pagaran 1,5 vegades la hora ordinària.
hores = int(input("Introdueix les hores de treball: "))
preu_hora = int(input("Introdueix el preu de l'hora: "))
pagament = hores * preu_hora
if hores > 40:
    hores_extra = hores - 40
    hores_extra = hores_extra * 1.5
    total = pagament + hores_extra
else:
    total = pagament
print(f"El pagament total es de: {total}")