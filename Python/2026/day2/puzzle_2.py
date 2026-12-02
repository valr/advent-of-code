#!/usr/bin/env python3

pattern = "roygbv"
pattern_length = len(pattern)

with open("input.txt") as file:
    program = file.readline().rstrip("\n")


def get_increment(position: int, char: str) -> int:
    for increment in range(1, pattern_length + 1):
        if pattern[(position + increment) % pattern_length] == char:
            return increment
    return 0


position = 0
for char in program:
    position += get_increment(position, char)

print(f"travelled distance 1: {position}")

position = 0
while program:
    char = max(
        (char for char in pattern if char in program),
        key=lambda char, position=position: get_increment(position, char),
    )
    position += get_increment(position, char)
    program = program.replace(char, "", 1)

print(f"travelled distance 2: {position}")
