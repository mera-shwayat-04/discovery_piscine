#!/usr/bin/env python3
import math
try:
    user_input = float(input("Give me a number: "))
    roundd = math.ceil(user_input)
    print(roundd)
except ValueError:
    print("Invalid input")