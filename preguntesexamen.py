print("Aquest és un programa que et calcularà la nota final a partir de les respostes correctes,"
      " incorrectes i no contestades del examen.")
correctes = float(input("Introdueix el nombre de respostes correctes:  "))
incorrectes = float(input("Introduetix el nombre de respostes incorrectes:  "))
blanc = float(input("Introdueix el nombre de respostes en blanc:  "))

totalrespostes = correctes + incorrectes + blanc
totalnota = totalrespostes * 5
puntuacio1 = correctes * 5
puntuacio2 = puntuacio1 - incorrectes
notafinal = puntuacio2 * 10 / totalnota

print(f"La teva nota final és {notafinal}")
