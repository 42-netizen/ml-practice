planets = {
  "mercury": 36,
  "venus": 67,
  "earth": 93,
  "mars": 142
}

planets["jupiter"] = 484
planets["mars"] = 141

name = input("What planet are you looking for? ").lower().strip()

if name in planets:
  print(f"{name.title()} is about {planets[name]} million miles from the Sun")
else:
  print("I do not have that planet")

del planets["venus"]

for planet in planets:
  print(f"{planet.title()} is about {planets[planet]} million miles from the Sun")
