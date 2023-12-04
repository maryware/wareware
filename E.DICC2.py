#2. Escriu un programa que llegeixi una cadena i retorni un diccionari amb la quantitat d'aparicions de cada caràcter en la cadena.
user_string = input("Enter a string: ")
my_dict = {}
for i in user_string:
    if i in my_dict:
        my_dict[i] += 1
    else:
        my_dict[i] = 1
for i, a in my_dict.items():
    print(i, ":", a)