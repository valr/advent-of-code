#!/usr/bin/env python3

from collections import Counter
from math import prod

with open("input.txt") as file:
    ids = Counter(map(int, file))

ordered_ids = ids.most_common()

print(f"most common ids multiplied: {prod(id for id, _ in ordered_ids[:3])}")
print(f"least common ids multiplied: {prod(id for id, _ in ordered_ids[-3:])}")
