class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        node = Node(contact)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def forward(self):
        current = self.head
        while current:
            print(current.contact)
            current = current.next

    def backward(self):
        current = self.tail
        while current:
            print(current.contact)
            current = current.prev


def naive_search(contacts_list, keyword):
    """Return contacts whose name contains keyword (case-insensitive)."""
    keyword = keyword.lower()
    matches = []
    current = contacts_list.head
    while current:
        name = current.contact.name.lower()
        # Naive substring search
        found = False
        for i in range(len(name) - len(keyword) + 1):
            if name[i:i + len(keyword)] == keyword:
                found = True
                break
        if found:
            matches.append(current.contact)
        current = current.next
    return matches


def main():
    contacts_list = DoublyLinkedList()
    hash_table = {}

    menu = (
        "\n1. Add Contact\n"
        "2. Search by Keyword\n"
        "3. Search by Exact Name\n"
        "4. View All (Forward)\n"
        "5. View All (Backward)\n"
        "6. Exit\n"
    )

    while True:
        print(menu)
        option = input("Enter option: ").strip()

        if option == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if not name or not phone:
                print("Name and phone cannot be empty.")
                continue
            contact = Contact(name, phone)
            contacts_list.append(contact)
            hash_table[name.lower()] = contact
            print("Contact added.")

        elif option == "2":
            keyword = input("Search keyword: ").strip()
            matches = naive_search(contacts_list, keyword)
            if matches:
                for c in matches:
                    print(f"Match found: {c}")
            else:
                print("No matches found.")

        elif option == "3":
            name = input("Enter exact name: ").strip()
            contact = hash_table.get(name.lower())
            if contact:
                print(f"Found: {contact}")
            else:
                print("Contact not found.")

        elif option == "4":
            if contacts_list.head is None:
                print("No contacts to display.")
            else:
                print("--- Contacts (Forward) ---")
                contacts_list.forward()

        elif option == "5":
            if contacts_list.tail is None:
                print("No contacts to display.")
            else:
                print("--- Contacts (Backward) ---")
                contacts_list.backward()

        elif option == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()
