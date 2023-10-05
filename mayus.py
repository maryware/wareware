import string

texto_usuario = input ("Introduzca un texto:  ")

for letra in texto_usuario:
    if letra in string.ascii_uppercase:
        print(f"La letra {letra} es una mayusucla")
    else:
        print("No hay ninguna mayuscula.")