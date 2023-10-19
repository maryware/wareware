#34. Dissenya un algorisme corresponent a un programa que donada una frase acabada en punt,
# compti el nombre de caràcters que hi apareixen a partir de la primera “a”.
cont = 0
tru = False
frase = input("Introdueix una frase acabada en punt: ")
for a in frase:
    if a == "a":
        tru = True
    if tru == True:
        cont += 1

print(f"La frase {frase} te {cont} caràcters.")