"""
CLASSES AND MODULES: 20 TASKS

Write a separate program for each task. Start by writing the class in the
same file as the code that uses it. When a task asks for a module, put the
class in the named .py file and import it into the named main script. Keep
both files in the same folder so Python can find the module.

Use descriptive attribute and method names. Test each method by creating
objects and calling the methods from your main script. Do not copy a class
into the main script when the task asks you to import it.

EXAMPLE: CLASS IN A MODULE
    Save this class in Greeter.py:

        class Greeter:
            #Class attributes go here (if any)

            #Class constructor goes here (Always present)
            def __init__(self, name):
                self.name = name
            
            #Class methods go here (Always takes 'self' as the first parameter)
            def greet(self):
                print(f"Hello, {self.name}!")

    Save this code in Task-01.py, in the same folder:

        from Greeter import Greeter

        greeter = Greeter("Ana")
        greeter.greet()

    Run Task-01.py to see:
    Hello, Ana!

============================================================
SIMPLE TASKS
============================================================

01. GREETING
    Create a Greeter class with a name attribute and a greet() method that
    prints a greeting using that name. Put this test code after your class:

        greeter_ana = Greeter("Ana")
        greeter_bo = Greeter("Bo")
        greeter_ana.greet()
        greeter_bo.greet()

    Example output:
    Hello, Ana!
    Hello, Bo!

02. RECTANGLE
    Create a Rectangle class with width and height attributes. Add methods
    area() and perimeter() that return the rectangle's area and perimeter.
    Put this test code after your class:

        rectangle = Rectangle(4, 3)
        print(f"Area: {rectangle.area()}")
        print(f"Perimeter: {rectangle.perimeter()}")

    Example output:
    Area: 12
    Perimeter: 14

03. STUDENT SCORE
    Create a Student class with a name and a scores list that starts empty.
    Add an add_score() method and an average_score() method. If there are no
    scores, average_score() should return 0. Put this test code after your
    class:

        student = Student("Ana")
        student.add_score(7)
        student.add_score(8)
        student.add_score(9)
        print(f"{student.name}'s average: {student.average_score():.1f}")

        student_without_scores = Student("Bo")
        print(
            f"{student_without_scores.name}'s average: "
            f"{student_without_scores.average_score():.1f}"
        )

    Example output:
    Ana's average: 8.0
    Bo's average: 0.0

04. BOOK LIST
    Create a Book class with title, author and publication_year attributes.
    Add a print_details() method that prints those details in the format
    shown. Put this test code after your class:

        books = [
            Book("Dune", "Frank Herbert", 1965),
            Book("Matilda", "Roald Dahl", 1988),
            Book("The Hobbit", "J. R. R. Tolkien", 1937),
        ]

        for book in books:
            book.print_details()

    Example output:
    Title: Dune, Author: Frank Herbert, Year: 1965
    Title: Matilda, Author: Roald Dahl, Year: 1988
    Title: The Hobbit, Author: J. R. R. Tolkien, Year: 1937

05. OBJECT COUNTER
    Create a Pet class with a name and animal_type. Add a class attribute
    count that starts at 0 and increases whenever a Pet is created. Put
    this test code after your class:

        pets = [
            Pet("Nori", "cat"),
            Pet("Rex", "dog"),
            Pet("Pip", "parrot"),
        ]

        for pet in pets:
            print(pet.name)
        print(f"Pets created: {Pet.count}")

    Example output:
    Nori
    Rex
    Pip
    Pets created: 3

06. PET CARE
    Create a Pet class with name and hunger attributes. Set hunger to 5 in
    the constructor. Add a feed() method that reduces hunger by 1, but never
    below 0, and a status() method that prints the pet's name and hunger.
    Create a pet, feed it twice, and print its status.

    Example output:
    Nori's hunger: 3

07. PRODUCT VALUE
    Create a Product class with name, price and quantity attributes. Add a
    total_value() method that returns price multiplied by quantity. Create
    two products and print each product's total value.

    Example output:
    pen: 15
    paper: 24

08. TEMPERATURE
    Create a Temperature class that stores a temperature in Celsius. Add
    methods that return its Fahrenheit and Kelvin values. Create an object
    for 0 Celsius and print both conversions to one decimal place.

    Example output:
    Fahrenheit: 32.0
    Kelvin: 273.2

09. GREETER MODULE
    Create a Greeter class in Greeter.py with a name attribute and a greet()
    method. In main.py, import Greeter, create two objects and call greet()
    for each one.

    Example output:
    Hello, Kim!
    Hello, Lee!

10. STUDENT MODULE
    Put a Student class in Student.py. Give it first_name, last_name and
    birthday attributes, plus a print_info() method. In main.py, import
    Student, create two students, and print both students' information.

    Example output:
    Ana Berg, birthday 12/05/2005

============================================================
MEDIUM TASKS
============================================================

11. FIREFIGHTER ROSTER
    Create firefighter.py with a Firefighter class. Each firefighter has a
    name, surname, staff_number and age. Add a class attribute count and
    increase it in the constructor. In firehouse.py, import the class,
    create at least three firefighters, print each person's details, and
    print the total number created.

    Example output:
    Alex Brown, staff no. 1001, age 34
    Total firefighters: 3

12. BORROWING BOOKS
    Create book.py with a Book class containing title, author and borrowed
    attributes. borrowed should start as False. Add borrow(), return_book()
    and print_details() methods. Do not allow a book to be borrowed twice or
    returned when it is already available.

    In library.py, import Book, create at least three books and store them
    in a list. Let the user list books, borrow one by title, return one by
    title, or exit. Match titles without regard to case. Print a helpful
    message when the requested title is not in the list.

13. INVENTORY
    Create inventory_item.py with an InventoryItem class containing name,
    quantity and unit_price. Add methods to add stock, remove stock and
    return the item's total value. Do not allow removing more than the
    available quantity or adding a negative amount.

    In inventory.py, import the class, create at least two items, test the
    methods and print each item's quantity and total value.

14. TO-DO LIST
    Create todo.py with a Todo class containing a description and a
    completed attribute that starts as False. Add a complete() method and a
    print_details() method.

    In todo_app.py, import Todo, create several tasks and store them in a
    list. Provide a menu to list tasks, mark a task complete by its number,
    and exit. Keep showing the menu until the user exits. Reject numbers
    that do not refer to a task.

15. BANK ACCOUNT TRANSFER
    Create bank_account.py with a BankAccount class containing an owner and
    balance. Add deposit(), withdraw() and transfer_to() methods. Amounts
    must be positive. A withdrawal or transfer must not make the balance
    negative. A successful transfer should reduce one account's balance
    and increase the other account's balance by the same amount.

    In bank.py, import the class, create two accounts, test valid and
    invalid transactions, and print both final balances.

============================================================
HARD TASKS
============================================================

16. COURSE ENROLMENT
    Create student.py with a Student class containing a name and student_id.
    Create course.py with a Course class containing a course name and a
    list of enrolled students. Add methods to enrol a student, remove a
    student by ID, and print the course roster. Do not enrol the same
    student twice; report when an ID to remove is not enrolled.

    In school.py, import both classes, create at least three students and
    two courses, enrol students in courses, remove one student, and print
    both rosters. Pass Student objects into the Course methods; avoid
    importing Course from student.py or Student from course.py.

17. PLAYLIST
    Create track.py with a Track class containing title, artist and
    duration_seconds. Create playlist.py with a Playlist class that stores
    Track objects. Add methods to add a track, remove a track by title,
    print all tracks, and calculate the playlist's total duration in
    minutes and seconds. Handle an empty playlist and a title that is not
    found.

    In music_player.py, import both classes, create a playlist with at
    least three tracks, remove one, and print the updated tracks and
    duration.

18. SHOPPING CART
    Create product.py with a Product class containing a name and unit_price.
    Create shopping_cart.py with a ShoppingCart class that stores products
    and quantities. Add methods to add a quantity, remove a quantity,
    calculate the total, and print a receipt. Do not allow a negative
    quantity or removing more units than the cart contains. If the same
    product is added more than once, combine its quantities.

    In shop.py, import both classes, add at least three products to a cart,
    change one quantity, and print the receipt and total.

19. SCORE FILE REPORT
    Create score_report.py with a ScoreReport class that stores a list of
    integer scores. Add methods to load scores from a text file (one score
    per line), return the total, calculate the average, find the highest
    score, and save scores above a given limit to a new file.

    In score_app.py, import ScoreReport and load the provided
    Sample Data/scores.txt file. Print the total, average and highest score,
    then save scores greater than 8 to task19_high_scores.txt. Do not
    overwrite an existing output file. Handle an empty score list and
    report file errors clearly.

    Expected report values for the provided sample:
    Total: 30
    Average: 10.0
    Highest: 15

20. LIBRARY SYSTEM
    Create book.py with a Book class and member.py with a Member class.
    A Book stores its title, author and borrowing status. A Member stores
    a name and the books they have borrowed. Create library.py with a
    Library class that stores its books and members.

    Add methods to the Library class to list available books, find a book
    by title without regard to case, borrow an available book for a member,
    and return a book. A member may borrow at most three books. Prevent
    borrowing an unavailable or unknown book, and prevent returning a book
    the member did not borrow.

    In library_app.py, import the classes, create at least four books and
    two members, and provide a menu to list available books, borrow, return
    or exit. Keep the menu running until the user exits. Separate the
    classes into their named modules and test the success and failure cases.
"""
