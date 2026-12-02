import math

def add(a, b):
  return a + b

def subtract(a, b):
  return a - b

def multiply(a, b):
  return a * b

def divide(a, b):
  return a / b

def square_root(a):
  return math.sqrt(a)

def power(a, b):
  return math.pow(a, b)

history = []

while True:
  choice = input("What type of math problem do you want to do? addition, subtraction, multiplication, division, square root, power, history, clear history, or quit? ").lower().strip()
  if choice == "quit":
    break
  if choice == "history":
    if len(history) == 0:
      print("You have no history")
    else:
      for item in history:
        print(item)
    continue
  if choice == "clear history":
    history.clear()
    print("History has been cleared!")
    continue
  try:
    num1 = float(input("What is your first number? "))
    if choice != "square root":
      num2 = float(input("What is your second number? "))
  except ValueError:
    print("Numbers only please!")
    continue
  if choice == "addition":
    result = add(num1, num2)
    print(f"Answer = {result:g}")
    history.append(f"{num1:g} + {num2:g} = {result:g}")
  elif choice == "subtraction":
    result = subtract(num1, num2)
    print(f"Answer = {result:g}")
    history.append(f"{num1:g} - {num2:g} = {result:g}")
  elif choice == "multiplication":
    result = multiply(num1, num2)
    print(f"Answer = {result:g}")
    history.append(f"{num1:g} * {num2:g} = {result:g}")
  elif choice == "division":
    if num2 == 0:
      print("You cannot divide by zero.")
    else:
      result = divide(num1, num2)
      print(f"Answer = {result:g}")
      history.append(f"{num1:g} / {num2:g} = {result:g}")
  elif choice == "square root":
    result = square_root(num1)
    print(f"Answer = {result:g}")
    history.append(f"sqrt({num1:g}) = {result:g}")
  elif choice == "power":
    result = power(num1, num2)
    print(f"Answer = {result:g}")
    history.append(f"{num1:g} ^ {num2:g} = {result:g}")
  else:
    print("Please type addition, subtraction, multiplication, division, square root, power, history, clear history, or quit.")
