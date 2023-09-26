
distancia = float(input("Ingressa la distància entre els dos vehicles (km): "))
velocitat1 = float(input("Ingressa la velocitat del vehicle que va davant (km/h): "))
velocitat2 = float(input("Ingressa la velocitat del vehicle que va darrere (km/h): "))

velocitat_relativa = (velocitat1 - velocitat2)

temps_minuts = (distancia / velocitat_relativa) * 60

print(f"El vehicle més ràpid arribarà al vehicle que va davant en {temps_minuts} minuts.")