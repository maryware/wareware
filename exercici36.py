#36. Algorisme que determini quina és la primera vocal que trobem en una frase acabada en punt.
frase = input("Introdueix una frase acabada en punt: ")
for a in frase:
    if a == "a" or a == "e" or a == "i" or a == "o" or a == "u":
        vocal = a
        break
print(f"Aquesta è la primera vocal de la frase: {vocal}")