#=============================================================
# Simple Calculator
# language: Python
#==========================================================
import math
import sys

# Ctrl-D (end of input) makes input() raise EOFError,
# so we catch it and close the program nicely instead of crashing
def get_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        print("\nGoodbye!")
        sys.exit()

while True: 
  print("======== Simple Calculator ========")

  try:

    first = get_input("Enter first number (or q to quit): ")
    # strip() removes spaces, so " q " also quits
    if first.strip().lower() == "q":
        print("Goodbye!")
        break
    num1 = float(first)
 
    operator = get_input("Enter operator (+, -, *, /): ")

    num2 = float(get_input("Enter second number: "))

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