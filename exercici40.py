#40. Llegir tres nombres que denoten una data (dia, mes, any). Comprovar que és una data vàlida.
# Si no és vàlida dona un missatge d'error. Si és vàlida escriure la data canviant el número del mes pel seu nom.
dia = int(input("Introduce el día: "))
mes = int(input("Introduce el mes: "))
ano = int(input("Introduce un año:  "))
mes31 = [1, 3, 5, 7, 8, 10, 12]
mes30 = [4, 6, 9, 11]
resultado = False
if mes in mes30:
    if dia in range(1, 31):
        resultado = True
elif mes in mes31:
    if dia in range(1, 32):
        resultado = True
else:
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        if dia in range(1, 30):
            resultado = True
if mes == 1:
    mes = "enero"
elif mes == 2:
    mes = "febrero"
elif mes == 3:
    mes = "marzo"
elif mes == 4:
    mes = "abril"
elif mes == 5:
    mes = "mayo"
elif mes == 6:
    mes = "junio"
elif mes == 7:
    mes = "julio"
elif mes == 8:
    mes = "agosto"
elif mes == 9:
    mes = "septiembre"
elif mes == 10:
    mes = "octubre"
elif mes == 11:
    mes = "noviembre"
elif mes == 12:
    mes = "diciembre"
if resultado:
    print(f"La data {dia}/{mes}/{ano} correcta.")
else:
    print(f"La data {dia}/{mes}/{ano} incorrecta.")