num = int(input("Introdueix un nombre i et retornaré el nombre invertit:  "))
num1 = num // 10
num2 = num % 10
numfin = num2 * 10 + num1
print(f"El teu nombre al revés és {numfin} ")