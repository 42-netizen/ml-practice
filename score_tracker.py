scores = []

while True:
  entry = input("Enter a score, or type done: ").lower().strip()
  if entry == "done":
    break
  try:
    scores.append(float(entry))
  except ValueError:
    print("Numbers only please!")

if len(scores) == 0:
  print("No scores entered.")
else:
  average = sum(scores) / len(scores)
  print(f"Average: {average:g}")
  print(f"Minimum: {min(scores):g}")
  print(f"Maximum: {max(scores):g}")
  if average >= 90:
    grade = "A"
  elif average >= 80:
    grade = "B"
  elif average >= 70:
    grade = "C"
  elif average >= 60:
    grade = "D"
  else:
    grade = "F"
  print(f"Grade: {grade}")
