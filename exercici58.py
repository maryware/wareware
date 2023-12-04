#58.-  Fer un programa que demani per teclat les següents dades
#Els ingressos que Joan ha rebut durant els dotze mesos de l'any.
#La quantitat a cercar a dintre del vector
#om a resultat de la cerca el programa ens ha de dir si Joan ha rebut o no aquesta quantitat, i en cas positiu, ens digui
# en quin mes l'ha cobrat (gener, febrer, ...).
ingressos = []
mesos = ["gener", "febrer", "març", "abril", "maig", "juny", "juliol", "agost", "setembre", "octubre", "novembre", "desembre"]

for mes in mesos:
    ingres = int(input(f"Ingressos de Joan al mes de {mes}: "))
    ingressos.append(ingres)

quantitat = int(input("Quantitat a cercar: "))

if quantitat in ingressos:
    index = ingressos.index(quantitat)
    print(f"Joan ha rebut la quantitat {quantitat} al mes de {mesos[index]}.")
else:
    print("Joan no ha rebut aquesta quantitat.")