grid = open("input.txt", "r").read().splitlines()
squares = 0

for line in range(len(grid)):
    for cell in range(len(grid[line])):
        if grid[line][cell] == '#':
            for vertex in range(cell+1, len(grid[line])):
                if grid[line][vertex] == "#" and (bottom_line := line+vertex-cell) < len(grid):
                    if grid[bottom_line][cell] == "#" and grid[bottom_line][vertex] == "#":
                        squares += 1
print(squares)

rot_squares = 0
edges = 0
trees = [(row, col) for row, r in enumerate(grid) for col, ch in enumerate(r) if ch == '#']

# This takes a while, could probably be optimized
for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(i + 1, len(trees)):
        r2, c2 = trees[j]
        dist_r = r2 - r1
        dist_c = c2 - c1
        if (r1 - dist_c, c1 + dist_r) in trees and (r2 - dist_c, c2 + dist_r) in trees:
            edges += 1
        if (r1 + dist_c, c1 - dist_r) in trees and (r2 + dist_c, c2 - dist_r) in trees:
            edges += 1
rot_squares = edges // 4
print(rot_squares)
