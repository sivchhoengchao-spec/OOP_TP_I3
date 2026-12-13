# Class 1: Book
class Book:

    def __init__(self, title, author, ISBN):
        self.title = title
        self.author = author
        self.ISBN = ISBN
        self.is_available = True

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.ISBN}")



class Member:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully!")

    def add_member(self, member):
        self.members.append(member)
        print(f"Member '{member.name}' added successfully!")

    def borrow_book(self, member_id, ISBN):

        member = None

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        book = None

        for b in self.books:
            if b.ISBN == ISBN:
                book = b
                break

        if member is None:
            print("Member not found!")
            return

        if book is None:
            print("Book not found!")
            return

        if book.is_available:
            book.is_available = False
            member.borrowed_books.append(book)

            print(f"{member.name} borrowed '{book.title}' successfully!")

        else:
            print("Book is not available!")

    def return_book(self, member_id, ISBN):

        member = None

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        if member is None:
            print("Member not found!")
            return

        for book in member.borrowed_books:

            if book.ISBN == ISBN:

                book.is_available = True
                member.borrowed_books.remove(book)

                print(f"'{book.title}' returned successfully!")
                return

        print("This member has not borrowed this book!")

    def display_available_books(self):

        print("\n===== Available Books =====")

        found = False

        for book in self.books:

            if book.is_available:
                book.display_info()
                print("--------------------")
                found = True

        if not found:
            print("No available books!")



library = Library()


book1 = Book("Python Programming", "John", "ISBN001")
book2 = Book("Data Science", "David", "ISBN002")
book3 = Book("Machine Learning", "Alice", "ISBN003")


member1 = Member("Chao", "M001")
member2 = Member("Dara", "M002")


library.add_book(book1)
library.add_book(book2)
library.add_book(book3)


library.add_member(member1)
library.add_member(member2)


library.display_available_books()


library.borrow_book("M001", "ISBN001")
library.borrow_book("M002", "ISBN002")


library.display_available_books()


library.return_book("M001", "ISBN001")

library.display_available_books()
