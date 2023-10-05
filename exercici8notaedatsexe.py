nota = int(input("Diga'm la teva nota: "))
edat = int(input("Diga'm la teva edat: "))
sexe = input("Diga'm el teu sexe (F/M): ")
if nota >= 5 and edat >= 18 and sexe == "F":
    print("ACCEPTADA")
elif nota >= 5 and edat >= 18 and sexe == "M":
    print("POSSIBLE")
else:
    print("NO ACCEPTADA")