# Monster combat

monster = {
    "1": {
        "number": 1,
        "name": "PYROFIRE",
        "type": "Fire",
        "strength": 10,
        "endurance": 6,
        "life": 10
    },
    "2": {
        "number": 2,
        "name": "FLAME",
        "type": "Fire",
        "strength": 10,
        "endurance": 6,
        "life": 10
    },
    "3": {
        "number": 3,
        "name": "HYDROIA",
        "type": "Water",
        "strength": 6,
        "endurance": 10,
        "life": 10
    },
    "4": {
        "number": 4,
        "name": "SWIMMER",
        "type": "Water",
        "strength": 6,
        "endurance": 10,
        "life": 10
    },
    "5": {
        "number": 5,
        "name": "BEAST",
        "type": "Sand",
        "strength": 8,
        "endurance": 8,
        "life": 10
    }
}
enter = "Press enter to continue..."
play = True

while play:
    print("\nMONSTERS\n")
    print("1. Show monsters")
    print("2. Fight")
    print("3. Restart points")
    print("4. Exit\n")
    ch = input("Choose an option: ")

    if ch == "1":
        for mo in monster:
            name = monster.get(mo)["name"]
            typ = monster.get(mo)["type"]
            print(f"\n{mo}) {name} --> {typ}")
        input(enter)

    elif ch == "2":
        options = ["1", "2", "3", "4", "5"]
        player1 = ""
        player2 = ""
        print("\nFIGHT\n")
        while player1 not in options or player2 not in options:
            player1 = input("PLAYER 1 Choose your monster: ")
            player2 = input("PLAYER 2 Choose your monster: ")
            if player2 not in options or player1 not in options:
                print("Wrong option!\n")
                continue
        p1_n = monster.get(player1)["name"]
        p2_n = monster.get(player2)["name"]
        p1_l = monster.get(player1)["life"]
        p2_l = monster.get(player2)["life"]
        p1_s = monster.get(player1)["strength"]
        p2_s = monster.get(player2)["strength"]
        p1_e = monster.get(player1)["endurance"]
        p2_e = monster.get(player2)["endurance"]
        print("***************************\n")
        print(f"{p1_n}:  Strength: {p1_s} Endurance: {p1_e} Life: {p1_l}")
        print(f"{p2_n}:  Strength: {p2_s} Endurance: {p2_e} Life: {p2_l}\n")
        input(enter)
# type fire attack: -3 life, -2 endurance
# type water attack: -2 life, -3 strength
# type sand attack: -2 life, -2 endurance, -1 strength
# #First monster attack:
        round = 1
        while p1_l > 0 and p2_l > 0:
            if round % 2 != 0:
                if monster[player1]["type"] == "fire":
                    p2_l -= 3
                    p2_e -= 2
                elif monster[player1]["type"] == "water":
                    p2_l -= 2
                    p2_e -= 3
                else:
                    p2_l -= 2
                    p2_e -= 2
                    p2_s -= 1
                print(p1_n, " attacks to ", p2_n)
                print(f"{p1_n}:  Strength: {p1_s} Endurance: {p1_e} Life: {p1_l}")
                print(f"{p2_n}:  Strength: {p2_s} Endurance: {p2_e} Life: {p2_l}\n")
                input(enter)
                if p2_s <= 0 or p2_e <= 0 or p2_l <= 0:
                    print(p2_n, " died, PLAYER 1 WINS\n")
                    input(enter)
                    break
            else:
                if monster[player2]["type"] == "fire":
                    p1_l -= 3
                    p1_e -= 2
                elif monster[player2]["type"] == "water":
                    p1_l -= 2
                    p1_e -= 3
                else:
                    p1_l -= 2
                    p1_e -= 2
                    p1_s -= 1
                print(p2_n, " attacks to ", p1_n)
                print(f"{p1_n}:  Strength: {p1_s} Endurance: {p1_e} Life: {p1_l}")
                print(f"{p2_n}:  Strength: {p2_s} Endurance: {p2_e} Life: {p2_l}")
                input(enter)
                if p1_s <= 0 or p1_e <= 0 or p1_l <= 0:
                    print(p1_n, " died, PLAYER 2 WINS\n")
                    input(enter)
                    break
            round += 1
    # restart points
    elif ch == "3":
        print("You restarted all the points!\n")

    elif ch == "4":
        play = False
    else:
        print("Wrong option!")
        input(enter)
        continue
print("Thanks for playing. Goodbye!")
