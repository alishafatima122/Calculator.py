#=============================================================
# Simple Calculator
# language: Python
#==========================================================
while True: 
  print("======== Simple Calculator ========")

  try:

    first = input("Enter first number (or q to quit): ")
    if first.lower() == "q":
        print("Goodbye!")
        break
    num1 = float(first)
 
    operator = input("Enter operator (+, -, *, /): ")

    num2 = float(input("Enter second number: "))


    if operator == '+':
        result = num1 + num2

    elif operator == '-':
        result = num1 - num2

    elif operator == '*':
        result = num1 * num2

    elif operator == '/':

        if num2 != 0:
            result = num1 / num2

        else:
            result = "Error! Division by zero."

    else:
        result = "Invalid operator!"


    print("Result:", result)


  except ValueError:
    print("Invalid input! Please enter numbers.")