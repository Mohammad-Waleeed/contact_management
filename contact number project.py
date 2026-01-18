contacts = {}

while True:
    print("welcome to the app")
    print("1: to create contact")
    print("2: to delete contact")
    print("3: to update contact")
    print("4: to view contact")
    print("5: to search contact")
    print("6: to count contact")
    print("7: to exit")

    choice = input("enter the number ")

    if choice == "1":
        name = input("enter the name")
        if name in contacts:
            print("name already exists")
        else:
            age = input("enter the age")
            phone_number = input("enter the phone number")
            contacts[name] = f"age:{age}, phone number:{phone_number}"
            print(f"contact {name} has been created")

    elif choice == "2":
        name = input("enter the name to delete")
        if name in contacts:
            del contacts[name]
            print(f"name {name} has been deleted successfully")
        else:
            print("name not fouund")

    elif choice == "3":
        name = input("enter the name to update")
        if name not in contacts:
            print("name not found")
        else:
            age = input("enter the new age")
            phone_number = input("enter new phone number")
            contacts[name] = f"age:{age}, phone number:{phone_number}"
            print(f"name {name} has been updated successfuly")

    elif choice == "4":
        name = input("enter the name to view")
        if name in contacts:
            print(f"name:{name}, {contacts[name]}")

    elif choice == "5":
        search_name = input("enter the name to search = ")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"found-name:{name}, {contact}")
                found = True
        if not found:
            print("no contact found with that name")

    elif choice == "6":
        print(f"the total no of contacts in ur book is:{len(contacts)}")

    elif choice == "7":
        print("app is closing....")
        break

    else:
        print("invalid number")