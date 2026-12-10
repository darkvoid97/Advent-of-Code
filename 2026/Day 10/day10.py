from collections import deque
import heapq
import math

def get_grid(grid_str: str):
    lines = [list(line) for line in grid_str.strip().splitlines()]
    H, W = len(lines), len(lines[0])
    cell_id: dict[tuple[int, int], int] = {}
    id_to_rc: list[tuple[int, int]] = []
    robots: list[int] = []
    shelters: list[int] = []
    for r in range(H):
        for c in range(W):
            ch = lines[r][c]
            if ch in (".", "@", "S"):
                cid = len(id_to_rc)
                cell_id[(r, c)] = cid
                id_to_rc.append((r, c))
                if ch == "@":
                    robots.append(cid)
                elif ch == "S":
                    shelters.append(cid)
    num_cells = len(id_to_rc)
    DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    step_table = [[-1] * 4 for _ in range(num_cells)]
    adj: list[list[int]] = [[] for _ in range(num_cells)]
    for cid, (r, c) in enumerate(id_to_rc):
        for d_idx, (dr, dc) in enumerate(DIRS):
            nxt = cell_id.get((r + dr, c + dc))
            if nxt is not None:
                step_table[cid][d_idx] = nxt
                adj[cid].append(nxt)

    return num_cells, id_to_rc, adj, step_table, robots, shelters

def hungarian(cost_mat):
    n = len(cost_mat)
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [10**9] * (n + 1)
        used = [False] * (n + 1)
        row = cost_mat[i - 1]
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = 10**9
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = row[j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    return -v[0]


def part1_comp(adj, robots, shelters):
    n = len(robots)
    if n == 0:
        return 0
    shelter_list = sorted(shelters)
    shelter_set = set(shelter_list)
    num_cells = len(adj)
    dist_from_shelter = [[10**9] * num_cells for _ in range(n)]
    for s_idx, s_cell in enumerate(shelter_list):
        dists = dist_from_shelter[s_idx]
        dists[s_cell] = 0
        q = deque([s_cell])
        while q:
            u = q.popleft()
            du = dists[u] + 1
            for nxt in adj[u]:
                if dists[nxt] > du:
                    dists[nxt] = du
                    q.append(nxt)
    bits = max(1, (num_cells - 1).bit_length())
    mask = (1 << bits) - 1

    def pack(positions: list[int]) -> int:
        s = 0
        for pos in sorted(positions):
            s = (s << bits) | pos
        return s

    def unpack(packed: int) -> list[int]:
        res = [0] * n
        for i in range(n - 1, -1, -1):
            res[i] = packed & mask
            packed >>= bits
        return res

    h_cache: dict[int, int] = {}

    def heuristic(positions: list[int], packed: int) -> int:
        cached = h_cache.get(packed)
        if cached is not None:
            return cached
        mat = [[dist_from_shelter[j][positions[i]] for j in range(n)] for i in range(n)]
        val = hungarian(mat)
        h_cache[packed] = val
        return val

    start_pos = sorted(robots)
    if all(p in shelter_set for p in start_pos):
        return 0
    start_packed = pack(start_pos)
    pq = [(heuristic(start_pos, start_packed), 0, start_packed)]
    best_g = {start_packed: 0}
    while pq:
        _, g, state = heapq.heappop(pq)
        if g > best_g.get(state, math.inf):
            continue
        positions = unpack(state)
        occupied = set(positions)
        ng = g + 1
        for i in range(n):
            cur = positions[i]
            for nxt in adj[cur]:
                if nxt not in occupied:
                    nxt_pos = positions.copy()
                    nxt_pos[i] = nxt
                    nxt_packed = pack(nxt_pos)
                    if ng < best_g.get(nxt_packed, math.inf):
                        best_g[nxt_packed] = ng
                        if all(p in shelter_set for p in nxt_pos):
                            return ng
                        heapq.heappush(pq, (ng + heuristic(nxt_pos, nxt_packed), ng, nxt_packed))

def solve_part1(parsed):
    num_cells, _, adj, _, robots, shelters = parsed
    robot_set = set(robots)
    shelter_set = set(shelters)
    visited = [False] * num_cells
    total_steps = 0
    for cid in range(num_cells):
        if visited[cid]:
            continue
        comp_cells = []
        q = deque([cid])
        visited[cid] = True
        while q:
            u = q.popleft()
            comp_cells.append(u)
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    q.append(v)
        comp_robots = [u for u in comp_cells if u in robot_set]
        comp_shelters = [u for u in comp_cells if u in shelter_set]
        total_steps += part1_comp(adj, comp_robots, comp_shelters)

    return total_steps

def solve_part2(parsed):
    num_cells, id_to_rc, _, step_table, robots, shelters = parsed
    n_robots = len(robots)
    shelter_set = set(shelters)
    dist_to_shelter = [10**9] * num_cells
    q = deque(shelters)
    for s in shelters:
        dist_to_shelter[s] = 0
    while q:
        u = q.popleft()
        du = dist_to_shelter[u] + 1
        for nxt in step_table[u]:
            if nxt != -1 and dist_to_shelter[nxt] > du:
                dist_to_shelter[nxt] = du
                q.append(nxt)
    bits = max(1, (num_cells - 1).bit_length())
    mask = (1 << bits) - 1

    def pack(pos: list[int]) -> int:
        val = 0
        for p in sorted(pos):
            val = (val << bits) | p
        return val

    def unpack(packed: int) -> list[int]:
        res = [0] * n_robots
        for i in range(n_robots - 1, -1, -1):
            res[i] = packed & mask
            packed >>= bits
        return res

    dir_priority = [
        [-id_to_rc[cid][0] for cid in range(num_cells)],  # U
        [id_to_rc[cid][0] for cid in range(num_cells)],   # D
        [-id_to_rc[cid][1] for cid in range(num_cells)],  # L
        [id_to_rc[cid][1] for cid in range(num_cells)],   # R
    ]
    start_pos = sorted(robots)
    if all(p in shelter_set for p in start_pos):
        return 0
    start_packed = pack(start_pos)
    start_h = max(dist_to_shelter[p] for p in start_pos)
    pq = [(start_h, 0, start_packed)]
    best_g = {start_packed: 0}
    while pq:
        _, g, state = heapq.heappop(pq)
        if g > best_g.get(state, math.inf):
            continue
        positions = unpack(state)
        ng = g + 1
        for d_idx in range(4):
            prio = dir_priority[d_idx]
            ordered = sorted(positions, key=prio.__getitem__, reverse=True)
            occ = set(ordered)
            nxt_pos = []
            moved = False
            for cur in ordered:
                nxt = step_table[cur][d_idx]
                if nxt != -1 and nxt not in occ:
                    occ.remove(cur)
                    occ.add(nxt)
                    nxt_pos.append(nxt)
                    moved = True
                else:
                    nxt_pos.append(cur)
            if not moved:
                continue
            nxt_packed = pack(nxt_pos)
            if ng < best_g.get(nxt_packed, math.inf):
                best_g[nxt_packed] = ng
                if all(p in shelter_set for p in nxt_pos):
                    return ng
                h = max(dist_to_shelter[p] for p in nxt_pos)
                heapq.heappush(pq, (ng + h, ng, nxt_packed))

regions = [get_grid(region) for region in [block.strip("\r\n") for block in open("input.txt", "r").read().strip().split("\n\n") if block.strip()]]
part1 = 1
part2 = 1
for idx, parsed in enumerate(regions, start=1):
    s1 = solve_part1(parsed)
    s2 = solve_part2(parsed)
    part1 *= s1
    part2 *= s2
    #print(f"Region {idx}: Part 1 = {s1}, Part 2 = {s2}")
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")