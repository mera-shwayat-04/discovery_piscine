#!/usr/bin/env python3
import sys
parameters = (sys.argv)
if len(parameters) < 2:
    print("none")
else:
    for p in parameters[1:]:
        if p.endswith("ism"):
            continue
        else:
            p += "ism"
            print(p)
