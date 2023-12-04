#1. Escriu un programa que demani un nombre per teclat i que creï un diccionari les claus siguin des del número 1 fins al número indicat, i els valors siguin els quadrats de les claus.
user_number = int(input("Enter a number: "))
my_dict = {}
for i in range(1, user_number + 1):
    my_dict[i] = i**2
for i , a in my_dict.items():
    print(i, ":", a)