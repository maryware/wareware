#59.- Demanem per teclat un llistat d'assignatures i les seves respectives notes ( en una altra llista).
# Al final del programa mostrarem la assignatura amb la seva respectiva nota. Es valorarà que s'alterni la
# introducció de les assignatures amb les notes.

assignatures = []
notes = []
entrada = True
while entrada:
    assignatura = input("Introdueix una assignatura: ")
    if assignatura == "":
        entrada = False
    else:
        assignatures.append(assignatura)
        note = int(input("Introdueix una nota: "))
        notes.append(note)

for i in range(len(assignatures)):
    print(f"{assignatures[i]}: {notes[i]}")