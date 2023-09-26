print("Benvingut al programa de càlcul del perímetre i l'àrea d'un rectangle.")
base = float(input("Introdueix la base en cm. "))
altura = float(input("Introdueix l'altura en cm. "))

perimetre = 2*(base + altura)
area = base * altura

print(f"El perimetre del rectangle és {perimetre}cm i la seva àrea és {area}cm")

print("Ara calcularem la hipotenusa d'un triangle.")
cat1 = float(input("Diga'm el primer catet. "))
cat2 = float(input("Diga'm el segon catet. "))

hipocaudrado= pow(cat1,2) + pow(cat2,2)
hipo = pow(hipocaudrado,0.5)

print(hipo)