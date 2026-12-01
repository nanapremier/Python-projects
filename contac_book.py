
contacts = {}

def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")

    contacts[name] = {"phone": phone, "email": email}
    print("Contact added!")

def show_contacts():
    print("\n--- Contacts ---")
    for name, info in contacts.items():
        print(f"{name} - {info['phone']} - {info['email']}")
    print("----------------")

def search_contact():
    name = input("Search for: ")
    if name in contacts:
        print(f"Found: {name} - {contacts[name]['phone']} - {contacts[name]['email']}")
    else:
        print("Not found!")

def delete_contact():
    name = input("Name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Deleted!")
    else:
        print("Not found!")
menu=[
    add_contact,
    show_contacts,
    search_contact,
    delete_contact,
    exit
    ]   

# Main menu
while True:
    enum=["add_contact","show_contacts","search_contact","delete_contact","exit"]
    for i,j in enumerate(enum,1):
      print(f"{i}.{j}")

    choice = int(input("Choose: ").strip())
    if choice == "5":
        print("Bye!")
        break
    elif choice - 1 <= len(menu):
          menu[choice-1]()
    else:
        print("Invalid choice!")