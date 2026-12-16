#=============================================================
# Simple Calculator
# language: Python
#==========================================================
import math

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

    # float() also accepts "nan" and "inf", which are not real numbers
    if math.isnan(num1) or math.isinf(num1) or math.isnan(num2) or math.isinf(num2):
        print("Invalid input! Please enter numbers.")
        continue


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


    # a very big result can't be shown as a number (inf)
    if result == math.inf or result == -math.inf:
        result = "Error! The result is too large."

    print("Result:", result)


  except ValueError:
    print("Invalid input! Please enter numbers.")