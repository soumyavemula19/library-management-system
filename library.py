books = []

def add_book():
    name = input("Enter book name: ")
    author = input("Enter author name: ")
    books.append({"name": name, "author": author, "issued": False})
    print("Book added successfully!")

def view_books():
    if not books:
        print("No books available.")
        return
    for i, book in enumerate(books, start=1):
        status = "Issued" if book["issued"] else "Available"
        print(f"{i}. {book['name']} by {book['author']} - {status}")

def search_book():
    name = input("Enter book name to search: ").lower()
    found = False
    for book in books:
        if name in book["name"].lower():
            status = "Issued" if book["issued"] else "Available"
            print(f"{book['name']} by {book['author']} - {status}")
            found = True
    if not found:
        print("Book not found.")

def issue_book():
    name = input("Enter book name to issue: ").lower()
    for book in books:
        if book["name"].lower() == name:
            if book["issued"]:
                print("Book already issued.")
            else:
                book["issued"] = True
                print("Book issued successfully!")
            return
    print("Book not found.")

def return_book():
    name = input("Enter book name to return: ").lower()
    for book in books:
        if book["name"].lower() == name:
            book["issued"] = False
            print("Book returned successfully!")
            return
    print("Book not found.")

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")
