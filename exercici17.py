#17. Realitza un programa que demani per teclat el resultat (int) obtingut a llançar
# un dau de sis cares i mostri per pantalla el nombre en lletres (string) de la cara oposada a
# el resultat obtingut.
#Nota 1: En les cares oposades d'un dau de sis cares estan els números: 1-6, 2-5 i 3-4.
#Nota 2: Si el nombre de el dau introduït és menor que 1 o més gran que 6, es mostrarà el
# missatge: "ERROR: nombre incorrecte.".
#Introduïu nombre de el dau: 5
#A la cara oposada hi ha el "dos".
resultat = int(input("Introdueix el resultat al llençar el dau: "))
while resultat < 1 or resultat > 6:
    print("ERROR: nombre incorrecte.")
    resultat = int(input("Introdueix el resultat al llençar el dau: "))
if resultat == 1:
    resultat1 = "sis"
elif resultat == 2:
    resultat1 = "cinc"
elif resultat == 3:
    resultat1 = "quatre"
elif resultat == 4:
    resultat1 = "tres"
elif resultat == 5:
    resultat1 = "dos"
else:
    resultat1 = "ú"
print(f"A la cara oposada hi ha el {resultat1}")