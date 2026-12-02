from firefighter import Firefighter

f1 = Firefighter("Alex", "Brown", 1001, 34)
f2 = Firefighter("Sam", "Green", 1002, 28)
f3 = Firefighter("Jo", "White", 1003, 41)

for firefighter in (f1, f2, f3):
    print(f"{firefighter.name} {firefighter.surname}, staff no. {firefighter.staff_number}, age {firefighter.age}")

print(f"Total firefighters: {Firefighter.count}")