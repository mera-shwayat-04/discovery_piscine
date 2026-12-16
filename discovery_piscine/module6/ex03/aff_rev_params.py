#!/usr/bin/env python3
import sys
paramrters = (sys.argv)
if len(paramrters) <= 2:
    print("none")
else:
    paramrters = paramrters[1:]
    rev_param = paramrters[::-1]
    for p in rev_param:
        print(p)