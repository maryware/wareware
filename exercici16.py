#La política de cobrament d'una companyia telefònica és: quan es realitza una trucada, el cobrament
# és pel temps que aquesta dura, de tal manera que els primers cinc minuts costen 1 euro, els següents
# 3, 80 cèntims, els següents dos minuts, 70 cèntims, i a partir del desè minut, 50 cèntims.
#A més a més, es carrega un impost de 3% quan és diumenge, i si és un altre dia, en torn de matí,
# 15%, i en torn de tarda, 10%. Feu un algoritme per determinar quant ha de pagar per cada concepte una
# persona que realitza una trucada.
temps = int(input("Introdueix el temps de la trucada en minuts: "))
dia = input("Introdueix el dia de la trucada: ")
mati_tarda = input("Introdueix si la trucada es fa mati o tarda: ")
while temps <= 0:
    temps = int(input("Introdueix el temps de la trucada en minuts: "))
    dia = input("Introdueix el dia de la trucada: ")
    mati_tarda = input("Introdueix si la trucada es fa mati o tarda: ")

cost = 0

if temps <= 5:
    cost = temps * 1.0
elif temps <= 8:
    cost = 5 + (temps - 5) * 0.80
elif temps <= 10:
    cost = 5 + 3 * 0.80 + (temps - 8) * 0.70
else:
    cost = 5 + 3 * 0.80 + 2 * 0.70 + (temps - 10) * 0.50

if dia == "diumenge":
    adicional = cost * 0.03
    cost += adicional
else:
    if mati_tarda == "mati":
        adicional = cost * 0.15
        cost += adicional
    if mati_tarda == "tarda":
        adicional = cost * 0.10
        cost += adicional

print(f"El cost d'aquesta trucada és de {cost} euros.")
