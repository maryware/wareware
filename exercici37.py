#37. Algorisme que compti el nombre de "LA" dins una seqüència de caràcters.
frase = input("Introdueix una frase: ")
cont = 0
la = False
for a in frase:
    if a == "l" or a == "L":
        la = True
        continue
    if la == True and (a == "a" or a == "A"):
        cont += 1
        la = False
    else:
        la = False
print(f"La frase {frase} te {cont} 'la'.")