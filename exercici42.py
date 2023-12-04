#42. Realitzar un programa que comprova si una cadena llegida per teclat
# comença per una subcadena introduïda per teclat.
cadena = input("Introdueix una cadena: ")
subcadena = input("Introdueix una subcadena: ")
if cadena.startswith(subcadena):
    print("La cadena comença per la subcadena.")
else:
    print("La cadena no comença per la subcadena.")
