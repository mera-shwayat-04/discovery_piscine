#!/usr/bin/env python3
import sys
parameters = (sys.argv)
if len(parameters) != 2:
    print("none")
else:
    res = ""
    for p in parameters[1]:
        if p == "z":
            res += "z"
    if res == "":
        print("none")
    else:
        print(res)      