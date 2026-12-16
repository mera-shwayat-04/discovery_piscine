#!/usr/bin/env python3
enter_number = int(input("Enter a number\n"))
i = 0
while i <= 9:
    res = i * enter_number
    print(f"{i} x {enter_number} = {res}")
    i += 1