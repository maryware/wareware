cont = 0
num = int(input("Introdueix un nombre: "))
for i in range(1, num):
    if i % 3 == 0:
        cont +=1
        print(i)
print(f"Hi han {cont} nombres multiples de 3.")
