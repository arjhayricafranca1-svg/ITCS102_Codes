# ---------------- PRINT STATEMENTS ----------------
def print_menu():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Basic print")
        print("2. Multiple Print Statements")
        print("3. Print using f-string")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: print() shows text on the screen.")
            print("Hello, World!")
            print("Python is fun.")
            print("This is my ITCS Final Project.")
        elif choice == "2":
            print("\nExplanation: Each print() statement runs in order and automatically starts a new line")
            print("Name: Juan Dela Cruz")
            print("Role: Student")
            print("Status: Learning Python")
        elif choice == "3":
            print("\nExplanation: f-strings put variables inside text.")
            name = "Ar Jhay"
            age = 19
            print(f"My name is {name} and I am {age} years old.")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- VARIABLES ----------------
def variables_menu():
    while True:
        print("\n--- VARIABLES ---")
        print("1. Data types")
        print("2. Ask the user for input")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: A variable stores a value. Python has different types.")
            name = "Maria"
            age = 19
            height = 1.65
            is_student = True
            print("name =", name, "->", type(name))
            print("age =", age, "->", type(age))
            print("height =", height, "->", type(height))
            print("is_student =", is_student, "->", type(is_student))
        elif choice == "2":
            print("\nExplanation: input() gets a value from the user.")
            name = input("What is your name? ")
            print("Nice to meet you,", name + "!")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- OPERATORS ----------------
def operators_menu():
    while True:
        print("\n--- OPERATORS ---")
        print("1. Arithmetic operators")
        print("2. Comparison operators")
        print("3. Logical operators")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: Arithmetic operators do math.")
            a = 10
            b = 3
            print("a =", a, ", b =", b)
            print("a + b =", a + b)
            print("a - b =", a - b)
            print("a * b =", a * b)
            print("a / b =", a / b)
            print("a // b =", a // b, "(floor division)")
            print("a % b =", a % b, "(remainder)")
            print("a ** b =", a ** b, "(power)")
        elif choice == "2":
            print("\nExplanation: Comparison operators give True or False.")
            a = 5
            b = 8
            print("a =", a, ", b =", b)
            print("a == b:", a == b)
            print("a != b:", a != b)
            print("a < b:", a < b)
            print("a > b:", a > b)
        elif choice == "3":
            print("\nExplanation: and, or, not combine True/False values.")
            x = True
            y = False
            print("x =", x, ", y =", y)
            print("x and y:", x and y)
            print("x or y:", x or y)
            print("not x:", not x)
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- CONDITIONALS ----------------
def conditionals_menu():
    while True:
        print("\n--- CONDITIONALS ---")
        print("1. Even or odd")
        print("2. Grade checker")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: if/else lets the program make decisions.")
            try:
                num = int(input("Enter a number: "))
                if num % 2 == 0:
                    print(num, "is even.")
                else:
                    print(num, "is odd.")
            except ValueError:
                print("Error: please enter a whole number.")
        elif choice == "2":
            print("\nExplanation: if/elif/else checks many conditions.")
            try:
                score = int(input("Enter your score (0-100): "))
                if score >= 90:
                    print("Grade: A")
                elif score >= 80:
                    print("Grade: B")
                elif score >= 70:
                    print("Grade: C")
                elif score >= 60:
                    print("Grade: D")
                else:
                    print("Grade: F")
            except ValueError:
                print("Error: please enter a whole number.")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- LOOPS ----------------
def loops_menu():
    while True:
        print("\n--- LOOPS ---")
        print("1. For loop")
        print("2. While loop")
        print("3. Multiplication table")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: A for loop repeats a set number of times.")
            for i in range(1, 6):
                print("Count:", i)
        elif choice == "2":
            print("\nExplanation: A while loop repeats while a condition is True.")
            count = 5
            while count > 0:
                print("Countdown:", count)
                count -= 1
            print("Blast off!")
        elif choice == "3":
            print("\nExplanation: A loop can print a multiplication table.")
            try:
                num = int(input("Enter a number: "))
                for i in range(1, 11):
                    print(num, "x", i, "=", num * i)
            except ValueError:
                print("Error: please enter a whole number.")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- LISTS ----------------
def lists_menu():
    while True:
        print("\n--- LISTS ---")
        print("1. Create and print a list")
        print("2. Add and remove items")
        print("3. Sort and find max/min")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: A list stores many items in one variable.")
            fruits = ["apple", "banana", "mango"]
            print("List:", fruits)
            print("First item:", fruits[0])
            print("Last item:", fruits[-1])
            print("Length:", len(fruits))
        elif choice == "2":
            print("\nExplanation: append() adds an item, remove() deletes one.")
            fruits = ["apple", "banana", "mango"]
            print("Start:", fruits)
            fruits.append("grapes")
            print("After append:", fruits)
            fruits.remove("banana")
            print("After remove:", fruits)
        elif choice == "3":
            print("\nExplanation: sort(), max(), min() and sum() work on lists.")
            numbers = [5, 2, 9, 1, 7]
            print("Original:", numbers)
            numbers.sort()
            print("Sorted:", numbers)
            print("Max:", max(numbers))
            print("Min:", min(numbers))
            print("Sum:", sum(numbers))
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- FUNCTIONS ----------------
def greet(name):
    return "Hello, " + name + "!"

def add(a, b):
    return a + b

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

def functions_menu():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Function with a parameter")
        print("2. Function that returns a value")
        print("3. Factorial function")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nExplanation: A function is a reusable block of code.")
            name = input("Enter your name: ")
            print(greet(name))
        elif choice == "2":
            print("\nExplanation: return sends a value back to the caller.")
            try:
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))
                print("Sum =", add(a, b))
            except ValueError:
                print("Error: please enter whole numbers.")
        elif choice == "3":
            print("\nExplanation: This function multiplies 1 x 2 x 3 ... x n.")
            try:
                n = int(input("Enter a number: "))
                if n < 0:
                    print("Error: enter 0 or higher.")
                else:
                    print(str(n) + "! =", factorial(n))
            except ValueError:
                print("Error: please enter a whole number.")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter a number from 1 to 0.")

# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n==============================")
        print("   PYTHON FUNDAMENTALS MENU")
        print("==============================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            print_menu()
        elif choice == "2":
            variables_menu()
        elif choice == "3":
            operators_menu()
        elif choice == "4":
            conditionals_menu()
        elif choice == "5":
            loops_menu()
        elif choice == "6":
            lists_menu()
        elif choice == "7":
            functions_menu()
        elif choice == "8":
            print("\nThank you for listening. Goodbye! <3 ")
            break
        else:
            print("Invalid input! Please enter a number from 1 to 8.")

main()