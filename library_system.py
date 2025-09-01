import datetime
from tkinter import *
from tkinter import ttk, messagebox

class LogManager:
    def __init__(self):
        self.logs = []

    def add_log(self, action):
        current_time = datetime.datetime.now()
        formatted_time = current_time.strftime("%I:%M:%S %p")
        formatted_date = current_time.strftime("%m/%d/%Y")
        log_entry = f"[{formatted_date} {formatted_time}] {action}"
        self.logs.append(log_entry)
        return log_entry


class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.is_borrowed = False
        self.due_date = None

    def borrow(self):
        self.is_borrowed = True
        self.due_date = datetime.datetime.now() + datetime.timedelta(days=7)

    def return_book(self):
        self.is_borrowed = False
        self.due_date = None

    def __str__(self):
        status = f"(Borrowed, Due: {self.due_date.strftime('%Y-%m-%d %I:%M:%S %p')})" if self.is_borrowed else "(Available)"
        return f"{self.title} by {self.author} ({self.genre}) {status}"


class Student:
    def __init__(self, name, student_number):
        self.name = name
        self.student_number = student_number
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)
        book.borrow()

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.return_book()

    def __str__(self):
        return f"{self.name} (Student Number: {self.student_number}, Borrowed Books: {len(self.borrowed_books)})"


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book added: {book}")

    def register_student(self, student):
        self.students.append(student)
        print(f"Student Registered: {student}")

    def borrow_book(self, student_name, student_number, book_title):
        student = self.find_student(student_name, student_number)
        book = self.find_book(book_title)
        if student and book and not book.is_borrowed:
            student.borrow_book(book)
            print(f"\n{student_name} successfully borrowed:")
            print(f"  Title : {book.title}")
            print(f"  Author: {book.author}")
            print(f"  Genre : {book.genre}\n")
            return book
        else:
            print("Cannot borrow book. Either student or book not found, or said book is already borrowed.\n")
            return None

    def return_book(self, student_name, student_number, book_title):
        student = self.find_student(student_name, student_number)
        book = self.find_book(book_title)

        if student and book and book.is_borrowed:
            if book.due_date is not None:
                is_late = datetime.datetime.now() > book.due_date
                student.return_book(book)  # This resets the due_date to None
                if is_late:
                    print(f"Book returned late! Due date was: {book.due_date.strftime('%Y-%m-%d %I:%M:%S %p')}")
                else:
                    print(f"{student_name} returned a book")
                    print(f"  Title : {book.title}")
                    print(f"  Author: {book.author}")
                    print(f"  Genre : {book.genre}\n")
            else:
                print("Book has no due date. It might not have been borrowed properly.")
        else:
            print("Cannot return book. Either student or book not found, or book wasn't borrowed.")

    def list_books(self):
        print("\nBooks in the library:")
        for book in self.books:
            print(book)
        print()

    def list_students(self):
        print("\nRegistered Students:")
        for student in self.students:
            print(student)
        print()

    def find_student(self, name, student_number):
        for student in self.students:
            if student.name == name and student.student_number == student_number:
                return student
        return None

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None


class LibraryGUI:
    def __init__(self, window):
        self.window = window
        self.window.title("Library Management System")
        self.log_manager = LogManager()
        
        # Login Frame
        self.login_frame = ttk.Frame(window)
        self.login_frame.pack(padx=20, pady=20)
        
        ttk.Label(self.login_frame, text="Username:").grid(row=0, column=0, padx=5, pady=5)
        self.username_entry = ttk.Entry(self.login_frame)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(self.login_frame, text="Password:").grid(row=1, column=0, padx=5, pady=5)
        self.password_entry = ttk.Entry(self.login_frame, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(self.login_frame, text="Login", command=self.login).grid(row=2, column=0, columnspan=2, pady=10)
        
        self.main_frame = None
        self.library = None

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == "admin" and password == "password123":
            self.login_frame.destroy()
            self.library = Library()
            self.create_main_interface()
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    def create_main_interface(self):
        self.main_frame = ttk.Notebook(self.window)
        self.main_frame.pack(padx=10, pady=10, expand=True, fill="both")
        
        # Create tabs
        self.create_books_tab()
        self.create_students_tab()
        self.create_borrow_tab()
        self.create_log_tab()  # Add this line
        
        # Add sample books
        self.library.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", "Fiction"))
        self.library.add_book(Book("1984", "George Orwell", "Dystopian"))
        self.library.add_book(Book("To Kill a Mockingbird", "Harper Lee", "Fiction"))
        self.refresh_books_list()

    def create_books_tab(self):
        books_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(books_frame, text="Books")
        
        # Add Book Form
        add_frame = ttk.LabelFrame(books_frame, text="Add New Book")
        add_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(add_frame, text="Title:").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = ttk.Entry(add_frame)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Author:").grid(row=1, column=0, padx=5, pady=5)
        self.author_entry = ttk.Entry(add_frame)
        self.author_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Genre:").grid(row=2, column=0, padx=5, pady=5)
        self.genre_entry = ttk.Entry(add_frame)
        self.genre_entry.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(add_frame, text="Add Book", command=self.add_book).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Books List
        list_frame = ttk.LabelFrame(books_frame, text="Books List")
        list_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.books_tree = ttk.Treeview(list_frame, columns=("Title", "Author", "Genre", "Status"), show="headings")
        self.books_tree.heading("Title", text="Title")
        self.books_tree.heading("Author", text="Author")
        self.books_tree.heading("Genre", text="Genre")
        self.books_tree.heading("Status", text="Status")
        self.books_tree.pack(pady=5, fill="both", expand=True)

    def create_students_tab(self):
        students_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(students_frame, text="Students")
        
        # Register Student Form
        reg_frame = ttk.LabelFrame(students_frame, text="Register Student")
        reg_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(reg_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        self.student_name_entry = ttk.Entry(reg_frame)
        self.student_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(reg_frame, text="Student Number:").grid(row=1, column=0, padx=5, pady=5)
        self.student_number_entry = ttk.Entry(reg_frame)
        self.student_number_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(reg_frame, text="Register", command=self.register_student).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Students List
        list_frame = ttk.LabelFrame(students_frame, text="Students List")
        list_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.students_tree = ttk.Treeview(list_frame, columns=("Name", "Number", "Books"), show="headings")
        self.students_tree.heading("Name", text="Name")
        self.students_tree.heading("Number", text="Student Number")
        self.students_tree.heading("Books", text="Borrowed Books")
        self.students_tree.pack(pady=5, fill="both", expand=True)

    def create_borrow_tab(self):
        borrow_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(borrow_frame, text="Borrow/Return")
        
        # Borrow/Return Form
        form_frame = ttk.LabelFrame(borrow_frame, text="Borrow/Return Books")
        form_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(form_frame, text="Student Name:").grid(row=0, column=0, padx=5, pady=5)
        self.borrow_name_entry = ttk.Entry(form_frame)
        self.borrow_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Student Number:").grid(row=1, column=0, padx=5, pady=5)
        self.borrow_number_entry = ttk.Entry(form_frame)
        self.borrow_number_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Book Title:").grid(row=2, column=0, padx=5, pady=5)
        self.borrow_title_entry = ttk.Entry(form_frame)
        self.borrow_title_entry.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(form_frame, text="Borrow Book", command=self.borrow_book).grid(row=3, column=0, pady=10)
        ttk.Button(form_frame, text="Return Book", command=self.return_book).grid(row=3, column=1, pady=10)

    def create_log_tab(self):
        log_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(log_frame, text="Activity Logs")
        
        # Create Text widget for logs
        self.log_text = Text(log_frame, height=20, width=60)
        self.log_text.pack(padx=10, pady=5, fill="both", expand=True)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        # Make text widget read-only
        self.log_text.configure(state='disabled')

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == "admin" and password == "password123":
            self.login_frame.destroy()
            self.library = Library()
            self.create_main_interface()
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    def create_main_interface(self):
        self.main_frame = ttk.Notebook(self.window)
        self.main_frame.pack(padx=10, pady=10, expand=True, fill="both")
        
        # Create tabs
        self.create_books_tab()
        self.create_students_tab()
        self.create_borrow_tab()
        self.create_log_tab()  # Add this line
        
        # Add sample books
        self.library.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", "Fiction"))
        self.library.add_book(Book("1984", "George Orwell", "Dystopian"))
        self.library.add_book(Book("To Kill a Mockingbird", "Harper Lee", "Fiction"))
        self.refresh_books_list()

    def create_books_tab(self):
        books_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(books_frame, text="Books")
        
        # Add Book Form
        add_frame = ttk.LabelFrame(books_frame, text="Add New Book")
        add_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(add_frame, text="Title:").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = ttk.Entry(add_frame)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Author:").grid(row=1, column=0, padx=5, pady=5)
        self.author_entry = ttk.Entry(add_frame)
        self.author_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Genre:").grid(row=2, column=0, padx=5, pady=5)
        self.genre_entry = ttk.Entry(add_frame)
        self.genre_entry.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(add_frame, text="Add Book", command=self.add_book).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Books List
        list_frame = ttk.LabelFrame(books_frame, text="Books List")
        list_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.books_tree = ttk.Treeview(list_frame, columns=("Title", "Author", "Genre", "Status"), show="headings")
        self.books_tree.heading("Title", text="Title")
        self.books_tree.heading("Author", text="Author")
        self.books_tree.heading("Genre", text="Genre")
        self.books_tree.heading("Status", text="Status")
        self.books_tree.pack(pady=5, fill="both", expand=True)

    def create_students_tab(self):
        students_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(students_frame, text="Students")
        
        # Register Student Form
        reg_frame = ttk.LabelFrame(students_frame, text="Register Student")
        reg_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(reg_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        self.student_name_entry = ttk.Entry(reg_frame)
        self.student_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(reg_frame, text="Student Number:").grid(row=1, column=0, padx=5, pady=5)
        self.student_number_entry = ttk.Entry(reg_frame)
        self.student_number_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(reg_frame, text="Register", command=self.register_student).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Students List
        list_frame = ttk.LabelFrame(students_frame, text="Students List")
        list_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.students_tree = ttk.Treeview(list_frame, columns=("Name", "Number", "Books"), show="headings")
        self.students_tree.heading("Name", text="Name")
        self.students_tree.heading("Number", text="Student Number")
        self.students_tree.heading("Books", text="Borrowed Books")
        self.students_tree.pack(pady=5, fill="both", expand=True)

    def create_borrow_tab(self):
        borrow_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(borrow_frame, text="Borrow/Return")
        
        # Borrow/Return Form
        form_frame = ttk.LabelFrame(borrow_frame, text="Borrow/Return Books")
        form_frame.pack(padx=10, pady=5, fill="x")
        
        ttk.Label(form_frame, text="Student Name:").grid(row=0, column=0, padx=5, pady=5)
        self.borrow_name_entry = ttk.Entry(form_frame)
        self.borrow_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Student Number:").grid(row=1, column=0, padx=5, pady=5)
        self.borrow_number_entry = ttk.Entry(form_frame)
        self.borrow_number_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Book Title:").grid(row=2, column=0, padx=5, pady=5)
        self.borrow_title_entry = ttk.Entry(form_frame)
        self.borrow_title_entry.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(form_frame, text="Borrow Book", command=self.borrow_book).grid(row=3, column=0, pady=10)
        ttk.Button(form_frame, text="Return Book", command=self.return_book).grid(row=3, column=1, pady=10)

    def create_log_tab(self):
        log_frame = ttk.Frame(self.main_frame)
        self.main_frame.add(log_frame, text="Activity Logs")
        
        # Create Text widget for logs
        self.log_text = Text(log_frame, height=20, width=60)
        self.log_text.pack(padx=10, pady=5, fill="both", expand=True)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        # Make text widget read-only
        self.log_text.configure(state='disabled')

    def add_log_entry(self, action):
        log_entry = self.log_manager.add_log(action)
        self.log_text.configure(state='normal')
        self.log_text.insert(END, log_entry + "\n")
        self.log_text.see(END)
        self.log_text.configure(state='disabled')

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        
        if title and author and genre:
            self.library.add_book(Book(title, author, genre))
            self.refresh_books_list()
            self.clear_book_entries()
            self.add_log_entry(f"Added new book: '{title}' by {author}")  # Add this line
            messagebox.showinfo("Success", "Book added successfully!")
        else:
            messagebox.showerror("Error", "Please fill all fields!")

    def register_student(self):
        name = self.student_name_entry.get()
        number = self.student_number_entry.get()
        
        if name and number:
            self.library.register_student(Student(name, number))
            self.refresh_students_list()
            self.clear_student_entries()
            self.add_log_entry(f"Registered new student: {name} ({number})")  # Add this line
            messagebox.showinfo("Success", "Student registered successfully!")
        else:
            messagebox.showerror("Error", "Please fill all fields!")

    def borrow_book(self):
        name = self.borrow_name_entry.get()
        number = self.borrow_number_entry.get()
        title = self.borrow_title_entry.get()
        
        if name and number and title:
            result = self.library.borrow_book(name, number, title)
            if result:
                self.refresh_books_list()
                self.refresh_students_list()
                self.clear_borrow_entries()
                self.add_log_entry(f"Student {name} borrowed book: '{title}'")  # Add this line
                messagebox.showinfo("Success", f"Book '{title}' borrowed successfully!")
            else:
                messagebox.showerror("Error", "Unable to borrow book!")
        else:
            messagebox.showerror("Error", "Please fill all fields!")

    def return_book(self):
        name = self.borrow_name_entry.get()
        number = self.borrow_number_entry.get()
        title = self.borrow_title_entry.get()
        
        if name and number and title:
            self.library.return_book(name, number, title)
            self.refresh_books_list()
            self.refresh_students_list()
            self.clear_borrow_entries()
            self.add_log_entry(f"Student {name} returned book: '{title}'")  # Add this line
            messagebox.showinfo("Success", f"Book '{title}' returned successfully!")
        else:
            messagebox.showerror("Error", "Please fill all fields!")

    def refresh_books_list(self):
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        for book in self.library.books:
            status = "Borrowed" if book.is_borrowed else "Available"
            self.books_tree.insert("", END, values=(book.title, book.author, book.genre, status))

    def refresh_students_list(self):
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        for student in self.library.students:
            self.students_tree.insert("", END, values=(student.name, student.student_number, len(student.borrowed_books)))

    def clear_book_entries(self):
        self.title_entry.delete(0, END)
        self.author_entry.delete(0, END)
        self.genre_entry.delete(0, END)

    def clear_student_entries(self):
        self.student_name_entry.delete(0, END)
        self.student_number_entry.delete(0, END)

    def clear_borrow_entries(self):
        self.borrow_name_entry.delete(0, END)
        self.borrow_number_entry.delete(0, END)
        self.borrow_title_entry.delete(0, END)

if __name__ == "__main__":
    root = Tk()
    app = LibraryGUI(root)
    root.mainloop()
