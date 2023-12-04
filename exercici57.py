#57.- Programa que demani les dates de naixement de 20 alumnes de la classe i ens digui qui és l'alumne més jove i el més vell.
# Dels dos alumnes resultants, ens haurà de dir si son del mateix any. Les dates de naixement dels alumnes emmagatzemades a un
# vector hauran de tenir el format aaaa/mm/dd, on aaaa és l'any, mm el més i dd el dia de naixement.

birth_dates = []

for i in range(20):
    date = input("Introdueix una data de naixament (aaaa/mm/dd): ")
    birth_dates.append(date)

birth_dates.sort()
alumnegran = birth_dates[0]
alumnepetit = birth_dates[19]

any_alumnegran = alumnegran[0:4]
any_alumnepetit = alumnepetit[0:4]

print(f"Alumne més gran: {alumnegran}")
print(f"Alumne més petit: {alumnepetit}")

if any_alumnepetit == any_alumnegran:
    print("Son del mateix any.")
else:
    print("No son del mateix any.")