#!/usr/bin/env python3
import sys
parameters = (sys.argv)
if len(parameters) != 2:
    print("none")
else:
    request = input("What was the parameter? ")
    if request == parameters[1]:
        print("Good job!")
    else:
        print("Nope, sorry...")
