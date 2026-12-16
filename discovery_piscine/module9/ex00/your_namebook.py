#!/usr/bin/env python3

def array_of_names(names) :
    res = []
    for key, value in names.items():
        res.append(f"{key.capitalize()} {value.capitalize()}")
    return res

if __name__ == "__main__":
    persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
    }
    print(array_of_names(persons))
