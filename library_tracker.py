
books = []

def add_book(title):
    books.append({"title": title, "borrowed": False})

def list_books():
    if not books:
        print("No books yet")
    for i, book in enumerate(books, 1):
        status = "Borrowed" if book["borrowed"] else "Available"
        print(f"{i}. {book['title']} - {status}")

def borrow_book(number):
    if 1 <= number <= len(books):
        books[number - 1]["borrowed"] = True
    else:
        print("No such book")

while True:
    print("\n1. Add book  2. List books  3. Borrow book  4. Quit")
    choice = input("Choose: ")
    if choice == "1":
        add_book(input("Book title: "))
    elif choice == "2":
        list_books()
    elif choice == "3":
        borrow_book(int(input("Book number: ")))
    elif choice == "4":
        break
    else:
        print("Invalid choice")