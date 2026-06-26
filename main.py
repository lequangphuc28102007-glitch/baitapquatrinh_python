from library import Library
from student import Book
from student import Student


def menu():
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")


library = Library()

while True:
    menu()

    try:
        choice = int(input("Choose: "))
    except ValueError:
        print("Please enter a number!")
        continue

    # 1. Add Book
    if choice == 1:
        try:
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            quantity = int(input("Quantity: "))

            book = Book(book_id, title, author, quantity)
            library.add_book(book)

        except ValueError as e:
            print(e)

    # 2. View Books
    elif choice == 2:
        library.view_books()

    # 3. Search Book
    elif choice == 3:
        book_id = input("Enter Book ID: ")

        book = library.search_book(book_id)

        if book:
            print("Book found:")
            book.show_info()
        else:
            print("Book not found!")

    # 4. Delete Book
    elif choice == 4:
        book_id = input("Enter Book ID: ")
        library.delete_book(book_id)

    # 5. Add Student
    elif choice == 5:
        student_id = input("Student ID: ")
        name = input("Full Name: ")
        class_name = input("Class: ")

        student = Student(student_id, name, class_name)
        library.add_student(student)

    # 6. View Students
    elif choice == 6:
        library.view_students()

    # 7. Search Student
    elif choice == 7:
        student_id = input("Enter Student ID: ")

        student = library.search_student(student_id)

        if student:
            print("Student found:")
            student.show_info()
        else:
            print("Student not found!")

    # 8. Delete Student
    elif choice == 8:
        student_id = input("Enter Student ID: ")
        library.delete_student(student_id)

    # 9. Borrow Book
    elif choice == 9:
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")

        library.borrow_book(student_id, book_id)

    # 10. Return Book
    elif choice == 10:
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")

        library.return_book(student_id, book_id)

    # Exit
    elif choice == 0:
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")