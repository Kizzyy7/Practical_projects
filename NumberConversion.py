
#hex converter
"""
dectohex = int(input("enter a number to convert to hex: "))

con4095 = dectohex / 16

print ("4095 in Hexadecimal is", hex(dectohex))
"""

#mod converter


num1 = int(input("enter what you want to divide:"))
num2 = int(input("enter what you want to divide by:"))

mod = num1 % num2

print(f"the mod is {mod}")

if mod == 15:
    print("It is F in hexadecimal")