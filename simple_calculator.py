print("Simple Calculator")  # Displays the program title.
a = float(input("Enter first number: "))
# input() asks for user input and float() converts it to a number with decimals.
b = float(input("Enter second number: "))

operation = input("choose operation (+,-,*,/):")  # User selects the operation.
if operation == "+":
    print("Result: ", a + b)
elif operation == "-":
    print("Result: ", a - b)
elif operation == "*":
    print("Result: ", a * b)
elif operation == "/":
    if b != 0:
        # This checks if b is not zero. Division by zero causes an error in Python.
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operation")  # Displays an error message if user enters 0.
