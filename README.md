# Contact Search System Using Data Structures

A simple command-line contact management system built in Python that demonstrates the practical use of core data structures: doubly linked lists, hash tables, and naive string matching.

## Features

- Add contacts with a name and phone number
- Search contacts by keyword using substring matching
- Look up a contact instantly by exact name using a hash table
- View all contacts in forward or backward order via a doubly linked list

## Data Structures Used

| Structure | Purpose |
|---|---|
| Doubly Linked List | Stores contacts in insertion order; supports forward and backward traversal |
| Hash Table (`dict`) | Maps contact names to objects for O(1) exact-name lookup |
| Naive String Matching | Slides a window across each name to find substring matches |

## Project Structure

```
contact_search.py   # Main application — all classes and menu logic
README.md
```

## How to Run

Make sure you have Python 3 installed, then run:

```bash
python contact_search.py
```

## Usage Example

```
1. Add Contact
2. Search by Keyword
3. Search by Exact Name
4. View All (Forward)
5. View All (Backward)
6. Exit

Enter option: 1
Name: Alice
Phone: 1234567890
Contact added.

Enter option: 1
Name: Alan
Phone: 0987654321
Contact added.

Enter option: 2
Search keyword: Al
Match found: Alice - 1234567890
Match found: Alan - 0987654321

Enter option: 3
Enter exact name: Alice
Found: Alice - 1234567890

Enter option: 4
--- Contacts (Forward) ---
Alice - 1234567890
Alan - 0987654321

Enter option: 5
--- Contacts (Backward) ---
Alan - 0987654321
Alice - 1234567890
```

## How It Works

### Doubly Linked List
Each contact is wrapped in a `Node` with `prev` and `next` pointers. Traversing from `head` gives forward order; traversing from `tail` gives backward order.

### Hash Table
When a contact is added, it is also stored in a Python `dict` keyed by the lowercase name. This gives constant-time lookup when the user knows the exact name.

### Naive Substring Search
The search function slides a window of `len(keyword)` characters across each contact's name. If the window matches the keyword at any position, the contact is included in the results. Both the name and keyword are lowercased for case-insensitive comparison.

### Shared Object References
Each contact is created once. The linked list node and the hash table entry both point to the same `Contact` object — no data is duplicated.

## Requirements

- Python 3.x
- No external libraries required
