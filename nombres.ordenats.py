num1=int(input("escribe el primer numero: "))
num2=int(input("escribe el segundo numero: "))
num3=int(input("escribe el tercer numero: "))
if num1 > num2 > num3:
    print(num1,num2,num3)
elif num2 > num1 > num3:
    print(num2,num1,num3)
elif num1 > num3 > num2:
    print(num1,num3,num2)
elif num2 > num3 > num1:
    print(num2,num3,num1)
elif num3 > num2 > num1:
    print(num3,num2,num1)
else:
    print(num3,num1,num2)
