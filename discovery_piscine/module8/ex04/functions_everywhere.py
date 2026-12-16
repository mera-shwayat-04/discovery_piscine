#!/usr/bin/env python3
import sys

def shrink(string: str):
    print(string[0:8])

def enlarge(string: str):
    while len(string) < 8:
        string += "Z"
    print(string)

parameters = sys.argv
if len(parameters) < 2:
    print("none")
else:
    for p in parameters[1:]:
        if len(p) > 8:
            shrink(p)
        elif len(p) < 8:
            enlarge(p)
        else:
            print(p)