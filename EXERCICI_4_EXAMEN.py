cadena = input("Introdueix una cadena acabada en punt: ")
a = False
ab = False
cont = 0
for i in cadena:
    if i == "a":
        a = Tru
    if i == "b" and a:
        ab = True
        continue
    if i == "c" and ab:
        cont += 1
        continue
    else:
        a = False
        ab = False
print(f"En la cadena que heu introdiut surt {cont} cops la combinació 'abc'.")
