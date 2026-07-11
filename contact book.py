def find_contact(contacts, name):
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            return contact
    return None


def add_contact(contacts):
    count = int(input("Enter number of entries: "))

    for i in range(count):
        store_name = input("Enter store name: ")
        contact_no = input("Enter contact number: ")
        email_id = input("Enter email ID: ")
        address = input("Enter address: ")

        contact = {
            "Name": store_name,
            "Contact No": contact_no,
            "Email Id": email_id,
            "Address": address
        }
        contacts.append(contact)

    print("--- CONTACT ADDED ---")


def view_contact(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- CONTACT BOOK ---")
    for number, contact in enumerate(contacts, start=1):
        print(f"\nContact {number}")
        print("Name:", contact["Name"])
        print("Phone:", contact["Contact No"])
        print("Email:", contact["Email Id"])
        print("Address:", contact["Address"])


def search_contact(contacts):
    name = input("Enter name to search: ")
    contact = find_contact(contacts, name)

    if contact:
        print("\n--- CONTACT FOUND ---")
        print(contact)
    else:
        print("--- CONTACT NOT FOUND ---")


def update_contact(contacts):
    name = input("Enter name to update: ")
    contact = find_contact(contacts, name)

    if contact:
        contact["Contact No"] = input("Enter new number: ")
        contact["Email Id"] = input("Enter new email: ")
        contact["Address"] = input("Enter new address: ")
        print("--- CONTACT UPDATED ---")
    else:
        print("--- CONTACT NOT FOUND ---")


def delete_contact(contacts):
    name = input("Enter name to delete: ")
    contact = find_contact(contacts, name)

    if contact:
        contacts.remove(contact)
        print("--- CONTACT DELETED ---")
    else:
        print("--- CONTACT NOT FOUND ---")


def contact_book():
    contacts = []

    while True:
        print("\n--- SELECT AN OPTION ---")
        print("1. Add new contact")
        print("2. View contacts")
        print("3. Search contact")
        print("4. Update contact")
        print("5. Delete contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("--- GOODBYE ---")
            break
        else:
            print("--- INVALID CHOICE ---")


if __name__ == "__main__":
    contact_book()