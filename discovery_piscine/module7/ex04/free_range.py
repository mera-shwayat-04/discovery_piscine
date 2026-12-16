#!/usr/bin/env python3
import sys
parameters = (sys.argv)
if len(parameters) != 3:
    print("none")
else:
    n1 = int(parameters[1])
    n2 = int(parameters[2])
    r = (range(n1,n2 + 1))
    print(list(r))  
