dia = int(input("Introduce el día: "))
mes = int(input("Introduce el mes: "))
ano = int(input("Introduce un año:  "))
mes31 = [1, 3, 5, 7, 8, 10, 12]
mes30 = [4, 6, 9, 11]
resultado = False
if mes in mes30:
    if dia in range(1, 30):
        resultado = True
elif mes in mes31:
    if dia in range(1, 31):
        resultado = True
else:
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        if dia in range(1, 29):
            resultado = True
if resultado:
    print("La data es correcta.")


