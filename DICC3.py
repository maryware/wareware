#3. Crearem un programa on anem a declarar un diccionari per guardar els preus de les diferents fruites.
# El programa demanarà el nom de la fruita i la quantitat que s'ha venut i ens mostrarà el preu final de la fruita a partir de les dades guardades al diccionari.
# Si la fruita no existeix ens donarà un error. Després de cada consulta el programa ens preguntarà si volem fer una altra consulta.
fruits = {
    "banana": 1.6,
    "apple": 2,
    "orange": 1.5,
    "pear": 1.2,
    "grape": 5,
    "cherry": 3 }
finish = True
while finish:
    user_fruit = input("Enter a fruit: \n")
    user_quantity = float(input("Enter quantity: \n"))
    if user_fruit in fruits:
        again =input(f"The price of {user_fruit} is {user_quantity * fruits[user_fruit]} \n"
              f"Thank you for using our program. Do yo want to continue?.\n")
        if again == "no":
            finish = False
            print("Thank you for using my program. \n")
        else:
            continue
    else:
        print("Error please try again with another fruit. \n")
