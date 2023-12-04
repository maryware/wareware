import random

palabras = ["sport", "drums", "office", "devil", "angel", "autist",
            "power", "bagel", "python", "pandas", "coding", "world",
            "dead", "orange", "pizza", "burger"]

palabra_aleatoria = random.choice(palabras)
palabra = []
resultado = []
fail = []
intentos = 0
ronda = 1
abc = ["a", "b", "c", "ç", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n",
       "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
print("Bienvenido al juego del ahorcado ENGLISH VERSION!!\n")
while intentos == 0:
    dificultad = input("Introduce la dificultad: (facil, medio o dificil): \n")
    if dificultad == "facil":
        intentos = 10
    elif dificultad == "medio":
        intentos = 6
    elif dificultad == "dificil":
        intentos = 3
    else:
        print("Dificultad no valida (facil, medio o dificil)")

for i in range(0, len(palabra_aleatoria)):
    resultado.append("_")

for letras in palabra_aleatoria:
    palabra.append(letras)

while intentos > 0:
    letra = input("Introduce una letra: \n")
    letra = letra.lower()
    if letra in abc:
        if letra in resultado:
            print("Ya has introducido esta letra!!!!! Estupid@!!!\n")
            continue
        elif letra in palabra:
            for i in range(0, len(palabra_aleatoria)):
                if palabra[i] == letra:
                    resultado[i] = letra
            print("Correcto\n")
            if palabra == resultado:
                if ronda == 1:
                    print(f"Has ganado!!! Fin de la primera ronda!!")
                    print(f"La palabra era {palabra_aleatoria}\n")
                if ronda == 2:
                    print(f"Has ganado!!! Fin de la segunda ronda!!\n")
                    print(f"La palabra era {palabra_aleatoria}\n")
                if ronda == 3:
                    print(f"Has ganado!!! Fin de la tercera ronda!!\n")
                    print(f"La palabra era {palabra_aleatoria}\n")
                    print(f"Fin de la partida")
                    break
                palabra_aleatoria = random.choice(palabras)
                palabra = []
                resultado = []
                fail = []
                ronda += 1
                for i in range(0, len(palabra_aleatoria)):
                    resultado.append("_")
                for letras in palabra_aleatoria:
                    palabra.append(letras)
                continue
        else:
            print("Incorrecto\n")
            if letra in fail:
                print("Ya has introducido esta letra Estupid@!!!\n")
            else:
                fail.append(letra)
                intentos -= 1
        print(f"Te quedans {intentos} intentos.")
        print(f"Tu palabra {resultado}")
        print(f"Tus letras falladas {fail}\n")
    else:
        print("Incorrecto, no intentes introducir nada que no sea una letra!!!!!!\n")

    if intentos == 9:
        print(f"|")
        print(f"|")
    if intentos == 8:
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 7:
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 6:
        print(f"|--")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 5:
        print(f"|----")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 4:
        print(f"|----")
        print(f"|    |")
        print(f"|")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 3:
        print(f"|----")
        print(f"|    |")
        print(f"|    O")
        print(f"|")
        print(f"|")
        print(f"|")
    if intentos == 2:
        print(f"|----")
        print(f"|    |")
        print(f"|    O")
        print(f"|   /|\\")
        print(f"|")
        print(f"|")
    if intentos == 1:
        print(f"|----")
        print(f"|    |")
        print(f"|    O")
        print(f"|   /|\\")
        print(f"|   /")
        print(f"|")
    if intentos == 0:
        print(f"|----")
        print(f"|    |")
        print(f"|    O")
        print(f"|   /|\\")
        print(f"|   / \\")
        print(f"|")
        print(f"Has perdido, la palabra era {palabra_aleatoria}")
        print(f"Fin de la partida")
