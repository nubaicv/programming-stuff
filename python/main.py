import sys
import myModule as mm

name = str(input("Type your name: "))
print("--", mm.greeting(name.capitalize()), "--", "\n**We need two numbers**")

while True:
    try:
        first_number = float(input("Give me the first one: "))
        break
    except ValueError:
        print("\033[31mBe sure it is a number\033[0m")

while True:
    try:
        second_number = float(input("The other one, please: "))
        break
    except ValueError:
        print("\033[31mBe sure it is a number\033[0m")

print("\033[32mThe sum of the numbers is", mm.sum(first_number, second_number), "\033[0m")

sys.exit()