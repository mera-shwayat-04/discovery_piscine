#!/usr/bin/env python3
user_input = input()
res = ""
for char in user_input:
    if char.isupper():
        res += char.lower()
    else:
        res += char.upper()
print(res)