print("Aquest programa esta dissenyat per contar els diners que tens a partir de"
      "les monedes intoduïdes.")

euros2 = float(input("Introdueix monedes de 2 euros:  "))
euros1 = float(input("Introdueix monedes de 1 euro:  "))
cent50 = float(input("Introdieix monedes de 50cts :   "))
cent20 = float(input("Introdieix monedes de 20cts :   "))
cent10 = float(input("Introdieix monedes de 10cts :   "))

euros1 = euros1 * 100
euros2 = euros2 * 200
cent50 = cent50 * 50
cent20 = cent20 * 20
cent10 = cent10 * 10

ct = euros2 + euros1 + cent50 + cent20 + cent10
total = ct // 100
totalcts = ct % 100

print(f"En total tenim {total} euros i {totalcts} centims.")