import random

gamba = list(range(1,21))

print(input("Press enter to roll d20 dice..."))

print("You Rolled A", gamba[random.randint(0,19)])
if gamba[random.randint(0,19)] == 20:
    print("You Rolled A Natural 20!")
    