from contact_engine.manager import ContactManager, DuplicateContactError, ContactNotFoundError
from contact_engine.storage import CSVStorage


def show(contacts):
    if not contacts:
        print("No contacts found.")
    for c in contacts:
        print(f"[{c.contact_id}] {c.name} | {c.phone} | {c.email or '-'}")


def main():
    manager = ContactManager(CSVStorage("contacts.csv"))
    while True:
        print("\n1. Add  2. View all  3. Search  4. Update  5. Delete  6. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                c = manager.add(input("Name: "), input("Phone: "), input("Email (optional): "))
                print(f"Saved {c.name} ({c.phone})")
            elif choice == "2":
                show(manager.list_all())
            elif choice == "3":
                show(manager.search(input("Search: ")))
            elif choice == "4":
                cid = input("Contact ID: ").strip()
                print("Press Enter to keep the current value.")
                name = input("New name: ").strip() or None
                phone = input("New phone: ").strip() or None
                email = input("New email: ").strip() or None
                manager.update(cid, name, phone, email)
                print("Updated.")
            elif choice == "5":
                manager.delete(input("Contact ID: ").strip())
                print("Deleted.")
            elif choice == "6":
                break
            else:
                print("Invalid choice.")
        except (ValueError, DuplicateContactError, ContactNotFoundError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()