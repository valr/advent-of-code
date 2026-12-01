#!/usr/bin/env python3

import math

container_ids = {}
with open("input.txt") as file:
    for line in file:
        id = int(line)
        container_ids[id] = container_ids.get(id, 0) + 1

ids = list(dict(sorted(container_ids.items(), key=lambda item: item[1])))

print(f"most common ids multiplied: {math.prod(ids[-3:])}")
print(f"least common ids multiplied: {math.prod(ids[0:3])}")
