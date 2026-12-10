from collections import deque
from functools import cache
from math import prod
from queue import PriorityQueue

DIRS = [(-1, 0), (0, -1), (1, 0), (0, 1)]

@cache
def adjacent(x, y):
  return [(x + dx, y + dy) for dx, dy in DIRS]

regions = [{(x, y): c for y, line in enumerate(region.splitlines()) for x, c in enumerate(line)} for region in open('input.txt', 'r').read().split("\n\n")]
robots = [[(x, y) for (x, y), c in region.items() if c == '@'] for region in regions]
shelters = [(ri, x, y) for ri, region in enumerate(regions) for (x, y), c in region.items() if c == 'S']
distances = {}
for shelter in shelters:
  queue = deque([(shelter, 0)])
  distances[shelter] = 0
  while queue:
    (region, rx, ry), distance = queue.popleft()
    for (x, y) in adjacent(rx, ry):
      if regions[region][x, y] == '#' or (region, x, y) in distances:
        continue
      distances[region, x, y] = distance + 1
      queue.append(((region, x, y), distance + 1))
scores = prod(sum(distances[i, *robot] for robot in region) for i, region in enumerate(robots))
print(f"Part 1: {scores}")
scores = 1
for ri, region in enumerate(regions):
  start = robots[ri]
  moves = 0
  q: PriorityQueue[tuple[int, int, tuple[tuple[int, int],...]]] = PriorityQueue()
  q.put((max(distances[ri, *robot] for robot in start), moves, tuple(start)))
  seen = {((x, y) for x, y in start)}
  while not q.empty():
    _, moves, positions = q.get()
    moves += 1
    for adjacents in zip(*(adjacent(*robot) for robot in positions)):
      moved = tuple(adjacents[i] if region[adjacents[i]] != '#' else robot for i, robot in enumerate(positions))
      if moved in seen:
        continue
      if any(region[x, y] != 'S' for x, y in moved):
        seen.add(moved)
        q.put((max(distances[ri, x, y] for x, y in moved) + moves, moves, moved))
      else:
        q = PriorityQueue()
        break
  scores *= moves
print(f"Part 2: {scores}")
