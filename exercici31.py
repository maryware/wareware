#31. Imprimeix els nombres imparells fins el 100 i els compti i ens digui quants n'hi ha.
cont = 0
for num in range(1, 101):
    if num % 2 != 0:
        cont += 1
print(f"Hi ha {cont} nombres imparells fins al 100.")