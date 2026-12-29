phonebook = {}

while True:

    print("\n--- PHONEBOOK ---")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Search Contact")
    print("4. Display All Contacts")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter name: ")
        number = input("Enter phone number: ")

        phonebook[name] = number

        print("Contact added successfully")

    elif choice == 2:
        name = input("Enter name to delete: ")

        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice == 3:
        name = input("Enter name to search: ")

        if name in phonebook:
            print("Phone number:", phonebook[name])
        else:
            print("Contact not found")

    elif choice == 4:
        if phonebook:
            for name, number in phonebook.items():
                print(name, ":", number)
        else:
            print("Phonebook is empty")

    elif choice == 5:
        print("Exiting phonebook")
        break

    else:
        print("Invalid choice")