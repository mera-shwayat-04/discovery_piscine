#!/usr/bin/env python3
import sys
import re
parameters = sys.argv
if len(parameters) != 3:
    print("none")
else:
    keyword = parameters[1]
    string = parameters[2]
    count = len(re.findall(keyword, string))
    if count == 0:
        print("none")
    else:
        print(count)