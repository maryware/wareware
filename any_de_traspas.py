any = int(input("Introdueix un any:  "))
if any % 4 == 0:
    if any % 100 != 0 or any % 400 == 0:
        print("És un any de traspas.")
    else:
        print("No és un any de traspas.")
else:
     print("No és un any de traspas.")

