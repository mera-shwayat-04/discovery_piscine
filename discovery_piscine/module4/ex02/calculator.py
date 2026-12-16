#!/usr/bin/env python3
def is_int (number):
    if number == int(number):
        return int(number)
    else:
        return number
try:  
    n1 = float(input("Give me the first number: "))
    n2 = float(input("Give me the second number: "))
    print("Thank you!")
    print(f"{is_int(n1)} + {is_int(n2)} = {is_int(n1 + n2)}")
    print(f"{is_int(n1)} - {is_int(n2)} = {is_int(n1 - n2)}")
    print(f"{is_int(n1)} / {is_int(n2)} = {is_int(n1 / n2)}")
    print(f"{is_int(n1)} * {is_int(n2)} = {is_int(n1 * n2)}")
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("cannot divide by zero")