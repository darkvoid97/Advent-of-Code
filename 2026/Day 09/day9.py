DIRS = {
    "U": (-1, 0, "D"),
    "D": (1, 0, "U"),
    "L": (0, -1, "R"),
    "R": (0, 1, "L"),
}
SHAPE_DIRS = {
    "|": {"U", "D"},
    "-": {"L", "R"},
    "F": {"D", "R"},
    "7": {"D", "L"},
    "L": {"U", "R"},
    "J": {"U", "L"},
}
SHAPES = {frozenset(dirs): shape for shape, dirs in SHAPE_DIRS.items()}
TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def classify(grid, r, c, needed_opp_dir):
    rows, cols = len(grid), len(grid[0])
    if not (0 <= r < rows and 0 <= c < cols):
        return "dead"
    tile = grid[r][c]
    if tile == ".":
        return "free"
    if tile == "#":
        return "dead"
    if needed_opp_dir in SHAPE_DIRS[tile]:
        return "live"
    return "dead"

def live_path(grid, start_r, start_c, entry_opp_dir):
    rows, cols = len(grid), len(grid[0])
    r, c = start_r, start_c
    came_from = entry_opp_dir
    seen = set()
    while True:
        if not (0 <= r < rows and 0 <= c < cols):
            return None
        tile = grid[r][c]
        if tile == ".":
            return (r, c)
        if tile == "#" or came_from not in SHAPE_DIRS[tile]:
            return None
        if (r, c, came_from) in seen:
            return None
        seen.add((r, c, came_from))
        exit_dirs = list(SHAPE_DIRS[tile] - {came_from})
        if len(exit_dirs) != 1:
            return None
        dr, dc, next_came_from = DIRS[exit_dirs[0]]
        r += dr
        c += dc
        came_from = next_came_from

def solve(lines, part2 = False):
    grid = [list(line.strip()) for line in lines if line.strip()]
    rows, cols = len(grid), len(grid[0])
    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
                statuses = {}
                coords = {}
                for d, (dr, dc, opp) in DIRS.items():
                    nr, nc = r + dr, c + dc
                    coords[d] = (nr, nc)
                    statuses[d] = classify(grid, nr, nc, opp)
                live_dirs = [d for d, s in statuses.items() if s == "live"]
                dead_dirs = [d for d, s in statuses.items() if s == "dead"]
                free_dirs = [d for d, s in statuses.items() if s == "free"]
                if len(live_dirs) == 2:
                    grid[r][c] = SHAPES[frozenset(live_dirs)]
                    changed = True
                elif len(dead_dirs) == 2:
                    other_two = [d for d in DIRS if d not in dead_dirs]
                    grid[r][c] = SHAPES[frozenset(other_two)]
                    changed = True
                elif (part2 and len(live_dirs) == 1 and len(dead_dirs) == 1 and len(free_dirs) == 2):
                    ld = live_dirs[0]
                    lnr, lnc = coords[ld]
                    opp_into_live = DIRS[ld][2]
                    reached = live_path(grid, lnr, lnc, opp_into_live)
                    free_coords = {coords[fd]: fd for fd in free_dirs}
                    if reached in free_coords:
                        other_fd = next(fd for fd in free_dirs if coords[fd] != reached)
                        grid[r][c] = SHAPES[frozenset([ld, other_fd])]
                        changed = True
    total = 0
    for r, row in enumerate(["".join(row) for row in grid]):
        for c, ch in enumerate(row):
            if ch in TIMES:
                total += TIMES[ch] * (1 + r + 1000 * c)
    return total

grid = open("input.txt", "r").readlines()
for part in (False, True):
    print(solve(grid, part))
