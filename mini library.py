import json
FILE_NAME = 'books.json'
def load_books():
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: Could not decode JSON from the file.")
        return 
def add_book(books):
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    if not title or not author:
        print("Title and Author cannot be empty.")
        return
    book_id = generate_book_id(books)
    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }
    books.append(new_book)
    save_books(books)
    print(f"Book '{title}' by {author} added successfully with ID = {book_id}.")
def generate_book_id(books):
    if not books:
        return 1
    return max(book['id'] for book in books) + 1
def list_books(books):
    if not books:
        print("No books available.")
        return
    for book in books:
        status = "Available" if book['available'] else "Checked Out"
        print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Status: {status}")
def borrow_book(books):
    try:
        book_id = int(input("Enter the ID of the book to borrow: "))
    except ValueError:
        print("Invalid input. Please enter a valid book ID.")
        return
    for book in books:
        if book['id'] == book_id:
            if book['available']:
                book['available'] = False
                save_books(books)
                print(f"You have borrowed '{book['title']}' by {book['author']}.")
            else:
                print(f"Sorry, '{book['title']}' is currently not available.")
            return
    print("Book ID not found.")
def save_books(books):
    try:
        with open(FILE_NAME, 'w') as file:
            json.dump(books, file, indent=4)
    except IOError:
        print("Error: Could not save books to the file.")
def return_book(books):
    try:
        book_id = int(input("Enter the ID of the book to return: "))
    except ValueError:
        print("Invalid input. Please enter a valid book ID.")
        return
    for book in books:
        if book['id'] == book_id:
            if not book['available']:
                book['available'] = True
                save_books(books)
                print(f"You have returned '{book['title']}' by {book['author']}.")
            else:
                print(f"'{book['title']}' was not borrowed.")
            return
    print("Book ID not found.")
def return_book(books):
    try:
        book_id = int(input("Enter the ID of the book to return: "))
    except ValueError:
        print("Invalid input. Please enter a valid book ID.")
        return
    for book in books:
        if book['id'] == book_id:
            if not book['available']:
                book['available'] = True
                save_books(books)
                print(f"You have returned '{book['title']}' by {book['author']}.")
            else:
                print(f"'{book['title']}' was not borrowed.")
            return
    print("Book ID not found.")
def remove_book(books):
    try:
        book_id = int(input("Enter the ID of the book to remove: "))
    except ValueError:
        print("Invalid input. Please enter a valid book ID.")
        return
    for i, book in enumerate(books):
        if book['id'] == book_id:
            removed_book = books.pop(i)
            save_books(books)
            print(f"Book '{removed_book['title']}' by {removed_book['author']} removed successfully.")
            return
    print("Book ID not found.")
while True:
    print("\nMini Library Management System")
    print("1. Add Book")
    print("2. List Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Remove Book")
    print("6. Exit")
    choice = input("Choose an option: ")
    books = load_books()
    if choice == "1":
        add_book(books)
    elif choice == "2":
        list_books(books)
    elif choice == "3":
        borrow_book(books)
    elif choice == "4":
        return_book(books)
    elif choice == "5":
        remove_book(books)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")