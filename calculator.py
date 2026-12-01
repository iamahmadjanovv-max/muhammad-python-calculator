def calculator():
    print("Muhammad Python Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose operation (1-4): ")

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Error: Division by zero!")
            else:
                print("Result:", a / b)
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers!")

if __name__ == "__main__":
    calculator()
