cero = True
parells = 0
senars = 0
max = 0
min = 10000000
sumap = 0
sumas= 0
while True:
    num = int(input("Introdueix un nombre positiu: "))
    if num == 0:
        break
    if num % 2 == 0:
        parells += 1
        sumap += num
    else:
        senars += 1
        sumas += num
    if num < min:
        min = num
    if num > max:
        max = num
print(f"Nombres parells introduits : {parells} \n"
      f"Nombres senars introduits: {senars} \n"
      f"Nombre màxim: {max} \n"
      f"Nombre mínim: {min} \n"
      f"Suma parells: {sumap} \n"
      f"Suma imparells: {sumas} \n")