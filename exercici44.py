#44. Suposant que hem introduït una cadena per teclat que representa una frase
# (paraules separades per espais), realitza un programa que compti quantes paraules té.
frase = input("Introdueix una frase: ")
paraules = frase.split()
num_paraules = len(paraules)
print(f"La frase té {num_paraules} paraules.")
