print("Un alumne vol saber quin serà el seu qualificació final en la matèria de Algorismes. "
      "Aquesta qualificació es compon dels següents percentatges: "
"55% de la mitjana dels seus tres qualificacions parcials."
"30% de la qualificació de l'examen final."
"15% de la qualificació d'un treball final.")

p1 = float(input("introdueix parcial 1 : "))
p2 = float(input("introdueix parcial 2 : "))
p3 = float(input("introdueix parcial 3 : "))
mitjanaparcials = 55 * ((p1 + p2 + p3) / 3) / 100

final = float(input("nota del examen final: "))
notafinal = 30 * final / 100

treball = float(input("introdueix la nota del treball: "))
notatreball = 15 * treball /100

notacurs = mitjanaparcials + notatreball + notafinal
print(notacurs)

