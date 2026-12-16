#!/usr/bin/env python3
list_of_number = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set()
for n in list_of_number:
    if n > 5:
        new_set.add(n + 2)
print(list_of_number)
print(new_set)