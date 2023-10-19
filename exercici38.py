#38. Tenint en compte que la clau és "eureka", escriure un algorisme que ens demani una clau.
# Únicament tenim 3 intents per encertar, si fallem els 3 intents ens mostraràun missatge indicant-nos
# que hem esgotat els intents. Si encertem la clau, sortirem directament.
cont = 0
for a in range(3):
    clau = input("Introdueix una clau: ")
    if clau != "eureka":
        print("Incorrecte!")
        cont += 1
        if cont == 3:
            print("Has esgotat tots els intents!!")
            break
    else:
        print("Correcte!!")
        break
