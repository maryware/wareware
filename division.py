num1 = int(input("Dime el primer numero para hacer una división:  "))
num2 = int(input("Dime el segundo numero para la división:  "))
while num2 == 0:
    print("!!EL SEGUNDO NUMERO NO PUEDE SER 0!!")
    num2 = int(input("Dime el segundo numero para la división:  "))
print(num1 / num2)