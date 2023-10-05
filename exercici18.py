#Realitza un programa que demani el dia de la setmana
# (de l'1 a l'7) i escriviu el dia corresponent. Si introduïm un altre número ens dóna un error.
dia = int(input("Introdueix el dia de la setmana: "))
while dia < 1 or dia > 7:
    print("ERROR: nombre incorrecte.")
    dia = int(input("Introdueix el nombre del dia de la setmana : "))
if dia == 1:
    dia = "dilluns"
elif dia == 2:
    dia = "dimarts"
elif dia == 3:
    dia = "dimecres"
elif dia == 4:
    dia = "dijous"
elif dia == 5:
    dia = "divendres"
elif dia == 6:
    dia = "dissabte"
else:
    dia = "diumenge"
print(f"El dia corresponent és el {dia}")