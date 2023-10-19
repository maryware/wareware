#33. Dissenya un algorisme corresponent a un programa que donada una frase acabada en punt,
# compti el nombre de caràcters que hi apareixen, sense comptar el punt.
car = 0
frase = input("Introdueix una frase acabada en punt: ")
for a in frase:
    if a != ".":
        car += 1
    else:
        break
print(f"La frase {frase} te {car} caràcters.")

