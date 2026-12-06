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
