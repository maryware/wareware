# Ingressar l'hora de sortida
HH = int(input("Ingressa les hores de sortida: "))
MM = int(input("Ingressa els minuts de sortida: "))
SS = int(input("Ingressa els segons de sortida: "))

# Ingressar el temps de viatge en segons
T = int(input("Ingressa el temps de viatge en segons: "))

# Convertir l'hora de sortida a segons
temps_sortida_segons = HH * 3600 + MM * 60 + SS

# Sumar els segons de sortida amb el temps de viatge
temps_arribada_segons = temps_sortida_segons + T

# Calcular les hores, minuts i segons de l'hora d'arribada
arribada_hores = temps_arribada_segons // 3600
temps_arribada_segons %= 3600
arribada_minuts = temps_arribada_segons // 60
arribada_segons = temps_arribada_segons % 60

print(f"Hora d'arribada a la ciutat B: {arribada_hores:02}:{arribada_minuts:02}:{arribada_segons:02}")
