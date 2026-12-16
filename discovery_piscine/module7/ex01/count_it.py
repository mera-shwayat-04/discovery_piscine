#!/usr/bin/env python3
import sys 
parameters = (sys.argv)
if len(parameters) < 2:
    print("none")
else:
    print(f"parameters: {len(parameters) - 1}")
    for p in parameters[1:]:
        print(f"{p}: {len(p)}")

