#!/usr/bin/env python3
import sys
parameters = sys.argv

def downcase_it(string: str):
    return(string.lower())

if len(parameters) < 2:
    print("none")
else:
    for p in parameters[1:]:
        print(downcase_it(p))