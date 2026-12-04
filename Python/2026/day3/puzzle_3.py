#!/usr/bin/env python3

with open("input.txt") as file:
    lines = file.read().splitlines()


def count_squares(grid):
    size = len(grid)
    return sum(
        grid[row][col]
        == grid[row][col + square - 1]
        == grid[row + square - 1][col]
        == grid[row + square - 1][col + square - 1]
        == "#"
        for square in range(2, size + 1)
        for row in range(size - square + 1)
        for col in range(size - square + 1)
    )


print(count_squares(lines))
