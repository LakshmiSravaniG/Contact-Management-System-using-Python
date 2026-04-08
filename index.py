class Contact:
    def __init__(self, name, mobile, email):
        self.name = name
        self.mobile = mobile
        self.email = email

    def display(self):
        print(f"Name: {self.name}, Mobile: {self.mobile}, Email: {self.email}")


class ContactManager:
    def __init__(self):
        self.contacts = []

    def add_contact(self):
        name = input("Enter Name: ")
        mobile = input("Enter Mobile: ")
        email = input("Enter Email: ")

        contact = Contact(name, mobile, email)
        self.contacts.append(contact)
        print("Contact added successfully!\n")

    def list_contacts(self):
        if not self.contacts:
            print("No contacts available.\n")
        else:
            print("\nContact List:")
            for contact in self.contacts:
                contact.display()
            print()

    def update_contact(self):
        old_mobile = input("Enter OLD mobile number to update: ")

        for contact in self.contacts:
            if contact.mobile == old_mobile:
                new_mobile = input("Enter NEW mobile number: ")

                contact.mobile = new_mobile

                print("\nContact updated successfully!")
                print(f"Old Mobile Number : {old_mobile}")
                print(f"New Mobile Number : {new_mobile}\n")
                return

        print("Contact not found.\n")

    def delete_contact(self):
        mobile = input("Enter mobile number to delete: ")
        for contact in self.contacts:
            if contact.mobile == mobile:
                self.contacts.remove(contact)
                print("Contact deleted successfully!\n")
                return
        print("Contact not found.\n")


def main():
    manager = ContactManager()

    while True:
        print("===== Contact Management System =====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. List Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            manager.add_contact()
        elif choice == '2':
            manager.update_contact()
        elif choice == '3':
            manager.list_contacts()
        elif choice == '4':
            manager.delete_contact()
        elif choice == '5':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
