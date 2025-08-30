import json
import os

# File to store book data
FILE_NAME = "library.json"

# Load existing books from JSON file
def load_books():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []  # return empty list if file does not exist

# Save books to JSON file
def save_books(books):
    with open(FILE_NAME, "w") as file:
        json.dump(books, file, indent=4)

# 1. Add a new book
def add_book(books):
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author: ")
    quantity = int(input("Enter Quantity: "))

    # Check if book already exists
    for book in books:
        if book["Book ID"] == book_id:
            print("❌ Book ID already exists!")
            return books

    books.append({
        "Book ID": book_id,
        "Title": title,
        "Author": author,
        "Quantity": quantity
    })
    print("✅ Book added successfully!")
    return books

# 2. View all available books
def view_books(books):
    if not books:
        print("No books available in the library.")
        return
    print("\n📚 Available Books:")
    print("-" * 50)
    for book in books:
        print(f'ID: {book["Book ID"]}, Title: {book["Title"]}, Author: {book["Author"]}, Quantity: {book["Quantity"]}')
    print("-" * 50)

# 3. Borrow a book
def borrow_book(books):
    book_id = input("Enter Book ID to borrow: ")
    for book in books:
        if book["Book ID"] == book_id:
            if book["Quantity"] > 0:
                book["Quantity"] -= 1
                print(f'✅ You borrowed "{book["Title"]}"')
            else:
                print("❌ Book is not available right now.")
            return books
    print("❌ Book ID not found.")
    return books

# 4. Return a book
def return_book(books):
    book_id = input("Enter Book ID to return: ")
    for book in books:
        if book["Book ID"] == book_id:
            book["Quantity"] += 1
            print(f'✅ You returned "{book["Title"]}"')
            return books
    print("❌ Book ID not found.")
    return books

# Main Menu
def main():
    books = load_books()

    while True:
        print("\n===== 📖 Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            books = add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            books = borrow_book(books)
        elif choice == "4":
            books = return_book(books)
        elif choice == "5":
            save_books(books)
            print("📂 Data saved. Exiting program...")
            break
        else:
            print("❌ Invalid choice. Try again!")

# Run program
if __name__ == "__main__":
    main()
