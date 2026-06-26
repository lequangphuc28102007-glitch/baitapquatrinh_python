from student import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # BOOK

    def add_book(self, book: Book):
        for b in self.books:
            if b.id == book.id:
                print("Book ID already exists!")
                return
        self.books.append(book)
        print("Add book successfully!")

    def view_books(self):
        if not self.books:
            print("No books in library.")
            return

        print("\n========== BOOK LIST ==========")
        for book in self.books:
            book.show_info()

    def search_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.search_book(book_id)

        if book is None:
            print("Book not found!")
            return

        self.books.remove(book)
        print("Delete book successfully!")

    # STUDENT

    def add_student(self, student: Student):
        for s in self.students:
            if s.id == student.id:
                print("Student ID already exists!")
                return

        self.students.append(student)
        print("Add student successfully!")

    def view_students(self):
        if not self.students:
            print("No students.")
            return

        print("\n========== STUDENT LIST ==========")
        for student in self.students:
            student.show_info()

    def search_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id)

        if student is None:
            print("Student not found!")
            return

        self.students.remove(student)
        print("Delete student successfully!")

    # BORROW BOOK

    def borrow_book(self, student_id, book_id):

        student = self.search_student(student_id)

        if student is None:
            print("Student not found!")
            return

        book = self.search_book(book_id)

        if book is None:
            print("Book not found!")
            return

        try:
            book.borrow()
            print(f"{student.name} borrowed '{book.title}' successfully!")

        except ValueError as e:
            print(e)

    # RETURN BOOK

    def return_book(self, student_id, book_id):

        student = self.search_student(student_id)

        if student is None:
            print("Student not found!")
            return

        book = self.search_book(book_id)

        if book is None:
            print("Book not found!")
            return

        book.return_book()

        print(f"{student.name} returned '{book.title}' successfully!")