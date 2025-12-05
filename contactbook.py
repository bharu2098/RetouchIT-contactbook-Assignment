import json
import os

CONTACTS_FILE = "contacts.json"


# ----------- Load and Save JSON --------------

def load_contacts():
    """Load contacts from a JSON file."""
    if not os.path.exists(CONTACTS_FILE):
        return {}
    with open(CONTACTS_FILE, "r") as file:
        return json.load(file)


def save_contacts(contacts):
    """Save contacts to a JSON file."""
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


# ----------- Contact Operations --------------

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contacts[name] = {
        "phone": phone,
        "email": email
    }
    print("Contact added successfully!")


def update_contact(contacts):
    name = input("Enter the name to update: ")

    if name not in contacts:
        print("Contact not found!")
        return

    phone = input("Enter new phone number: ")
    email = input("Enter new email: ")

    contacts[name]["phone"] = phone
    contacts[name]["email"] = email

    print("Contact updated successfully!")


def delete_contact(contacts):
    name = input("Enter the name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found!")


def search_contact(contacts):
    name = input("Enter a name to search: ")

    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
    else:
        print("Contact not found!")


# ----------- Main Program --------------

def main():
    contacts = load_contacts()

    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. Show All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            update_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            search_contact(contacts)
        elif choice == "5":
            print(json.dumps(contacts, indent=4))
        elif choice == "6":
            save_contacts(contacts)
            print("Contacts saved. Exiting program...")
            break
        else:
            print("Invalid choice, try again!")


# Run program
main()
