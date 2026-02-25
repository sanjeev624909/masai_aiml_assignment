num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
op = input("Enter operator from + - * or /: ")
if op == "+":
  print(f"You have selected + Addition sign, final output is {num1} + {num2} = {num1 + num2}")
  if (num1+num2) > 0:
    print("Positive")
  elif (num1+num2) < 0:
    print("Negative")
  else:
    print("Zero")
elif op == "-":
  print(f"You have selected - Subtraction sign, final output is {num1} - {num2} = {num1 - num2}")
  if (num1-num2) > 0:
    print("Positive")
  elif (num1-num2) < 0:
    print("Negative")
  else:
    print("Zero")
elif op == "*":
  print(f"You have selected * Multiplication sign, final output is {num1} * {num2} = {num1 * num2}")
  if (num1*num2) > 0:
    print("Positive")
  elif (num1*num2) < 0:
    print("Negative")
  else:
    print("Zero")
elif op == "/":
  if num2 == 0:
    print("Division by zero is not possible!!")
  else:
    print(f"You have selected / Division sign, final output is {num1} / {num2} = {num1 / num2}")
    if (num1/num2) > 0:
      print("Positive")
    elif (num1/num2) < 0:
      print("Negative")
    else:
      print("Zero")
else:
  print("Invalid operator!! Please select valid operator from options!!")