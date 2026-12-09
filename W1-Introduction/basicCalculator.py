operation = input("Choose an operation (+, -, *, /): ")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if operation == "+":
    print("Result:", a + b)
elif operation == "-":
    print("Result:", a - b)
elif operation == "*":
    print("Result:", a * b)
elif operation == "/":
    if b == 0:
        print("Error: Cannot divide by zero")
    else:
        print("Result:", a / b)
else:
    print("Error: Invalid operator")
