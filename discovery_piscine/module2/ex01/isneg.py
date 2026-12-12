#!/usr/bin/env python3
try:
    enter_number = float(input())
    if enter_number < 0:
        print("This number is negative.")
    elif enter_number == 0:
        print("This number is both positive and negative.")
    else:
        print("This number is positive.")
except ValueError:
    print("Invalid number.")