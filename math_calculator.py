import math

while True:
  choice = input("What type of math problem do you want to do? addition, subtraction, multiplication, division, square root, power, or quit? ").lower().strip()
  if choice == "quit":
    break
  try:
    num1 = float(input("What is your first number? "))
    if choice != "square root":
      num2 = float(input("What is your second number? "))
  except ValueError:
    print("Numbers only please!")
    continue
  if choice == "addition":
    print(f"Answer = {num1 + num2:g}")
  elif choice == "subtraction":
    print(f"Answer = {num1 - num2:g}")
  elif choice == "multiplication":
    print(f"Answer = {num1 * num2:g}")
  elif choice == "division":
    if num2 == 0:
      print("You cannot divide by zero.")
    else:
      print(f"Answer = {num1 / num2:g}")
  elif choice == "square root":
    print(f"Answer = {math.sqrt(num1):g}")
  elif choice == "power":
    print(f"Answer = {math.pow(num1, num2):g}")
  else:
    print("Please type addition, subtraction, multiplication, division, square root, power, or quit.")
