from calculator import Calculator

calc = Calculator()

operations = {
    "+": calc.add,
    "-": calc.subtract,
    "*": calc.multiply,
    "/": calc.divide
}

while True:

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    op = input("Choose operation (+,-,*,/): ")

    if op not in operations:
        print("Invalid operation")
        continue

    result = operations[op](num1, num2)

    expression = f"{num1} {op} {num2}"

    calc.save_history(expression, result)

    print("Result:", result)

    choice = input("Continue? (y/n): ")

    if choice.lower() != "y":
        break
    
