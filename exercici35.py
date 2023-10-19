#35. Dissenya un algorisme corresponent a un programa que donada una frase acabada en punt,
# determini si té més caràcters “b” que “c”.
frase = input("Introdueix una frase acabada en punt: ")
cont_b = 0
cont_c = 0

for c in frase:
    if c == "b":
        cont_b += 1
    elif c == "c":
        cont_c += 1

if cont_b > cont_c:
    print("La frase té més caràcters 'b' que 'c'.")
else:
    print("La frase no té més caràcters 'b' que 'c'.")