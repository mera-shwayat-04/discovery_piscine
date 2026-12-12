#!/usr/bin/env python3
try:
    enter_number = float(input())
    if enter_number == 0:
        print("This number is equal to zero.")
    else:
        print("This number is different from zero.")
except ValueError:
    print("Invalid number.")
