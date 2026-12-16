#!/usr/bin/env python3
n1 = 0
while n1 <= 10:
    print(f"Table of {n1}:",end="")
    n2 = 0
    while n2 <= 10:
        print(f" {n1 * n2}", end="")
        n2 += 1
    print()
    n1 += 1