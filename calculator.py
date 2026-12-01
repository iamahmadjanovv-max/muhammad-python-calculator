
import math

history = []

def calculator():
    while True:
        print("\n" + "=" * 35)
        print("   MUHAMMAD PYTHON CALCULATOR PRO")
        print("=" * 35)

        print("""
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Percentage (%)
6. Power (**)
7. Square Root (√)
8. Factorial (!)
9. Sin
10. Cos
11. Tan
12. History
0. Exit
""")

        choice = input("Choose operation: ")

        if choice == "0":
            print("Thank you for using Muhammad Calculator!")
            break

        if choice == "12":
            print("\n--- CALCULATION HISTORY ---")
            for item in history:
                print(item)
            if not history:
                print("No history yet.")
            continue

        try:
            if choice in ["1", "2", "3", "4", "5", "6"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    result = a + b

                elif choice == "2":
                    result = a - b

                elif choice == "3":
                    result = a * b

                elif choice == "4":
                    if b == 0:
                        print("Error: Division by zero!")
                        continue
                    result = a / b

                elif choice == "5":
                    result = a * b / 100

                elif choice == "6":
                    result = a ** b

            elif choice == "7":
                a = float(input("Enter number: "))
                if a < 0:
                    print("Error: Negative number!")
                    continue
                result = math.sqrt(a)

            elif choice == "8":
                a = int(input("Enter integer: "))
                if a < 0:
                    print("Error: Negative factorial!")
                    continue
                result = math.factorial(a)

            elif choice in ["9", "10", "11"]:
                a = float(input("Enter angle in degrees: "))
                angle = math.radians(a)

                if choice == "9":
                    result = math.sin(angle)
                elif choice == "10":
                    result = math.cos(angle)
                else:
                    if abs(math.cos(angle)) < 1e-10:
                        print("Error: Tangent is undefined!")
                        continue
                    result = math.tan(angle)

            else:
                print("Invalid operation!")
                continue

            print("\nResult:", result)
            history.append(f"{choice}: {result}")

        except ValueError:
            print("Error: Please enter a valid number!")

        except OverflowError:
            print("Error: Number is too large!")

calculator()
