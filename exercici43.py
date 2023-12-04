#43. Demana una cadena i un caràcter per teclat (valida que sigui un caràcter)
# i mostra totes les vegades que apareix el caràcter en la cadena.
cadena = input("Introdueix una cadena: ")
caracter = input("Introdueix un caràcter: ")
a = cadena.count(caracter)
print(f"El caràcter {caracter} apareix {a} vegades en la cadena.")