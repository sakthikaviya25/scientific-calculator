import math

print("=== Scientific Calculator ===")
print("Available operations:")
print("+  Addition")
print("-  Subtraction")
print("*  Multiplication")
print("/  Division")
print("sqrt  Square root")
print("pow   Power")
print("sin   Sine (in degrees)")
print("cos   Cosine (in degrees)")
print("tan   Tangent (in degrees)")
print("log   Logarithm (base 10)")

while True:
    op = input("\nEnter operation (or 'exit' to quit): ").lower()

    if op == 'exit':
        print("Goodbye!")
        break

    if op in ['+', '-', '*', '/']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if op == '+':
            print("Result:", num1 + num2)
        elif op == '-':
            print("Result:", num1 - num2)
        elif op == '*':
            print("Result:", num1 * num2)
        elif op == '/':
            if num2 == 0:
                print("Error! Division by zero.")
            else:
                print("Result:", num1 / num2)

    elif op == 'sqrt':
        num = float(input("Enter number: "))
        print("Result:", math.sqrt(num))

    elif op == 'pow':
        base = float(input("Enter base: "))
        exp = float(input("Enter exponent: "))
        print("Result:", math.pow(base, exp))

    elif op in ['sin', 'cos', 'tan']:
        angle = float(input("Enter angle in degrees: "))
        rad = math.radians(angle)
        if op == 'sin':
            print("Result:", math.sin(rad))
        elif op == 'cos':
            print("Result:", math.cos(rad))
        elif op == 'tan':
            print("Result:", math.tan(rad))

    elif op == 'log':
        num = float(input("Enter number: "))
        print("Result:", math.log10(num))

    else:
        print("Invalid operation! Please try again.")
