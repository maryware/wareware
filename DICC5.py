#agenda: names, phone numbers
#menu: add/modify, search, delete, show all

phone_book = {}
while True:
    print("1. Add / Modify")
    print("2. Search")
    print("3. Delete")
    print("4. Show all")
    print("5. Exit")
    ch = int(input("Enter your choice: "))
    if ch == 1: #add / modify
        name = input("Enter the name: ")
        if name in phone_book:
            print("The name already exists")
            modify = input("Do you want to modify the phone number? (y/n): ")
            if modify == "y":
                phone = input("Enter the phone number again: ")
                phone_book[name] = phone
        else:
            phone = input("Enter the phone number: ")
            phone_book[name] = phone
    elif ch == 2: #search
        name = input("Enter the name: ")
        print("The phone number of", name, "is", phone_book[name])
    elif ch == 3: #delete
        name = input("Enter the name: ")
        sure = input("Are you sure you want to delete " + name + "? (y/n): ")
        if sure == "y":
            print("Deleted")
            del phone_book[name]
    elif ch == 4: #show all
        for name, phone in phone_book.items():
            print(name, ":", phone)
    elif ch == 5: #exit
        break

