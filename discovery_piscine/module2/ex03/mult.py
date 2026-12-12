#!/usr/bin/env python3
try:
    number1 = int(input("Enter the first number:\n"))
    number2 = int(input("Enter the second number:\n"))
    multi = number1 * number2
    print(number1,"x", number2,"=",multi)
    if multi < 0:
        print("The result is negative.")
    elif multi > 0:
        print("The result is positive.")
    else:
        print("The result is positive and negative.")
except ValueError:
    print("Invalid input")