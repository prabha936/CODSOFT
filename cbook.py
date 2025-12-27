import json
import os
from datetime import datetime


class ContactBook:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as f:
                    return json.load(f)
        except:
            pass
        return {}

    def save_contacts(self):
        """Save contacts to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.contacts, f, indent=2)

    def add_contact(self):
        """Add a new contact."""
        print("\n" + "=" * 50)
        print("ADD NEW CONTACT")
        print("=" * 50)
        name = input("Enter name: ").strip().title()
        if name in self.contacts:
            print("Contact already exists!")
            return
        phone = input("Enter phone number: ").strip()
        email = input("Enter email (optional): ").strip()
        address = input("Enter address (optional): ").strip()
        self.contacts[name] = {
            'phone': phone,
            'email': email,
            'address': address,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.save_contacts()
        print(f"Contact '{name}' added successfully!")

    def view_contacts(self):
        """Display all contacts."""
        if not self.contacts:
            print("No contacts found!")
            return
        print("\n" + "=" * 60)
        print("CONTACT LIST")
        print("=" * 60)
        print(f"{'Name':<20} {'Phone':<15} {'Email':<25}")
        print("-" * 60)
        for name, details in self.contacts.items():
            email = details['email'][:22] + "..." if details['email'] and len(details['email']) > 22 else details[
                'email']
            print(f"{name:<20} {details['phone']:<15} {email:<25}")
        print("=" * 60)

    def search_contact(self):
        """Search contacts by name or phone."""
        if not self.contacts:
            print("\n📭 No contacts to search!")
            return
        search_term = input("\n Enter name or phone to search: ").strip().lower()
        found = False
        print("\n SEARCH RESULTS:")
        print("-" * 50)
        for name, details in self.contacts.items():
            if (search_term in name.lower() or
                    search_term in details['phone'].lower() or
                    (details['email'] and search_term in details['email'].lower())):
                print(f"Name: {name}")
                print(f"Phone: {details['phone']}")
                print(f"Email: {details['email']}")
                print(f"Address: {details['address']}")
                print(f"Created: {details['created']}")
                print("-" * 50)
                found = True

        if not found:
            print("No contacts found matching your search!")

    def update_contact(self):
        """Update existing contact."""
        if not self.contacts:
            print("\n📭 No contacts to update!")
            return
        self.view_contacts()
        name = input("\nEnter name of contact to update: ").strip().title()
        if name not in self.contacts:
            print("Contact not found!")
            return
        print(f"\n Updating '{name}'")
        print("Leave blank to keep current value.")
        details = self.contacts[name]
        details['phone'] = input(f"Phone ({details['phone']}): ").strip() or details['phone']
        details['email'] = input(f"Email ({details['email']}): ").strip() or details['email']
        details['address'] = input(f"Address ({details['address']}): ").strip() or details['address']
        details['updated'] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.save_contacts()
        print("Contact updated successfully!")

    def delete_contact(self):
        """Delete a contact."""
        if not self.contacts:
            print("\n No contacts to delete!")
            return
        self.view_contacts()
        name = input("\nEnter name of contact to delete: ").strip().title()
        if name in self.contacts:
            confirm = input(f"  Delete '{name}'? (y/n): ").strip().lower()
            if confirm in ['y', 'yes']:
                del self.contacts[name]
                self.save_contacts()
                print(" Contact deleted successfully!")
            else:
                print(" Deletion cancelled.")
        else:
            print(" Contact not found!")

    def show_menu(self):
        """Display main menu."""
        print("\n" + "=" * 40)
        print(" CONTACT BOOK")
        print("=" * 40)
        print("1.  Add Contact")
        print("2.  View All Contacts")
        print("3.  Search Contact")
        print("4.  Update Contact")
        print("5.  Delete Contact")
        print("6.  Exit")
        print("=" * 40)


def main():
    """Main program loop."""
    contact_book = ContactBook()
    while True:
        contact_book.show_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        if choice == '1':
            contact_book.add_contact()
        elif choice == '2':
            contact_book.view_contacts()
        elif choice == '3':
            contact_book.search_contact()
        elif choice == '4':
            contact_book.update_contact()
        elif choice == '5':
            contact_book.delete_contact()
        elif choice == '6':
            print("\n Thanks for using Contact Book!")
            break
        else:
            print(" Invalid choice! Please enter 1-6.")
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
