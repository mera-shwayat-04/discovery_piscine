#!/usr/bin/env python3
enter_number = int(input("Enter a number less than 25\n"))
if enter_number > 25:
    print("Error")
else:
    while enter_number <= 25:
        print("Inside the loop, my variable is",enter_number)
        enter_number += 1 