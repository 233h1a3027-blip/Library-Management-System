
# LIBRARY MANAGEMENT SYSTEM

class Book:

    def __init__(self, book_id, title, author, price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price
        self.is_issued = False
        self.issued_to = None

    def display_details(self):

        status = "Issued" if self.is_issued else "Available"

        print("\n---------- BOOK DETAILS ----------")
        print("Book ID:", self.book_id)
        print("Book Title:", self.title)
        print("Author:", self.author)
        print("Price: Rs.", self.price)
        print("Status:", status)

        if self.is_issued:
            print("Issued To:", self.issued_to)

        print("----------------------------------")


class LibraryManagementSystem:

    def __init__(self):

        self.books = {}

        self.fine_per_day = 5

    # ADD NEW BOOK
    def add_book(self):

        print("\n---------- ADD NEW BOOK ----------")

        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        try:
            price = float(input("Enter Book Price: "))

            if price <= 0:
                print("Book price must be greater than zero.")
                return

            book = Book(book_id, title, author, price)

            self.books[book_id] = book

            print("\nBook added successfully!")

        except ValueError:
            print("Please enter a valid book price.")

    # VIEW ALL BOOKS
    def view_books(self):

        print("\n---------- ALL BOOKS ----------")

        if not self.books:
            print("No books available in the library.")

        else:
            for book in self.books.values():
                book.display_details()

    # SEARCH BOOK
    def search_book(self):

        print("\n---------- SEARCH BOOK ----------")

        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            self.books[book_id].display_details()

        else:
            print("Book not found!")

    # ISSUE BOOK
    def issue_book(self):

        print("\n---------- ISSUE BOOK ----------")

        book_id = input("Enter Book ID: ")

        if book_id not in self.books:
            print("Book not found!")
            return

        book = self.books[book_id]

        if book.is_issued:
            print("Sorry! This book is already issued.")

        else:

            student_name = input("Enter Student Name: ")

            if student_name.strip() == "":
                print("Student name cannot be empty.")
                return

            book.is_issued = True
            book.issued_to = student_name

            print("\nBook issued successfully!")
            print("Book Title:", book.title)
            print("Issued To:", student_name)

    # RETURN BOOK
    def return_book(self):

        print("\n---------- RETURN BOOK ----------")

        book_id = input("Enter Book ID: ")

        if book_id not in self.books:
            print("Book not found!")
            return

        book = self.books[book_id]

        if not book.is_issued:
            print("This book has not been issued.")

        else:

            print("Book Title:", book.title)
            print("Issued To:", book.issued_to)

            try:
                late_days = int(input("Enter Number of Late Days (0 if on time): "))

                if late_days < 0:
                    print("Late days cannot be negative.")
                    return

                fine = late_days * self.fine_per_day

                book.is_issued = False
                book.issued_to = None

                print("\nBook returned successfully!")
                print("Late Days:", late_days)
                print("Fine Amount: Rs.", fine)

                if fine > 0:
                    print("Please pay the fine.")

                else:
                    print("No fine. Thank you!")

            except ValueError:
                print("Please enter a valid number of days.")

    # VIEW ISSUED BOOKS
    def view_issued_books(self):

        print("\n---------- ISSUED BOOKS ----------")

        found = False

        for book in self.books.values():

            if book.is_issued:
                book.display_details()
                found = True

        if not found:
            print("No books are currently issued.")

    # CALCULATE FINE
    def calculate_fine(self):

        print("\n---------- CALCULATE LATE FINE ----------")

        try:
            late_days = int(input("Enter Number of Late Days: "))

            if late_days < 0:
                print("Late days cannot be negative.")
                return

            fine = late_days * self.fine_per_day

            print("Fine Per Day: Rs.", self.fine_per_day)
            print("Late Days:", late_days)
            print("Total Fine: Rs.", fine)

        except ValueError:
            print("Please enter a valid number.")

    # REMOVE BOOK
    def remove_book(self):

        print("\n---------- REMOVE BOOK ----------")

        book_id = input("Enter Book ID: ")

        if book_id in self.books:

            book = self.books[book_id]

            if book.is_issued:
                print("Cannot remove a book that is currently issued.")

            else:
                confirm = input("Are you sure? (yes/no): ").lower()

                if confirm == "yes":

                    del self.books[book_id]

                    print("Book removed successfully!")

                else:
                    print("Book removal cancelled.")

        else:
            print("Book not found!")

    # MAIN MENU
    def main_menu(self):

        while True:

            print("\n================================")
            print("      LIBRARY MANAGEMENT SYSTEM")
            print("================================")
            print("1. Add New Book")
            print("2. View All Books")
            print("3. Search Book")
            print("4. Issue Book")
            print("5. Return Book")
            print("6. View Issued Books")
            print("7. Calculate Late Return Fine")
            print("8. Remove Book")
            print("9. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.add_book()

            elif choice == "2":
                self.view_books()

            elif choice == "3":
                self.search_book()

            elif choice == "4":
                self.issue_book()

            elif choice == "5":
                self.return_book()

            elif choice == "6":
                self.view_issued_books()

            elif choice == "7":
                self.calculate_fine()

            elif choice == "8":
                self.remove_book()

            elif choice == "9":
                print("\nThank you for visiting the library!")
                print("Exiting application...")
                break

            else:
                print("Invalid choice! Please try again.")


# CREATE OBJECT AND START APPLICATION

library = LibraryManagementSystem()

library.main_menu()
