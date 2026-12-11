operations = [line.split() for line in open("input.txt") if line.strip()]
acc = 2026
for line in operations:
    if len(line) > 5 and ((line[7] == ">" and acc <= int(line[8])) or (line[7] == "<" and acc >= int(line[8]))):
        continue
    acc = acc + int(line[4]) if line[3] == "+" else int(line[2]) - acc
print(acc)

ranges = [(2026, 2026)]
for line in operations[::-1]:
    op = line[3]
    cond_op, cond = (line[7], int(line[8])) if len(line) > 5 else (None, 0)
    nxt = []
    for low, high in ranges:
        new_low, new_high = (low - int(line[4]), high - int(line[4])) if op == "+" else (int(line[2]) - high, int(line[2]) - low)
        if cond_op == "<":
            new_high = min(new_high, cond - 1)
            if high >= max(low, cond):
                nxt.append((max(low, cond), high))
        elif cond_op == ">":
            new_low = max(new_low, cond + 1)
            if low <= min(high, cond):
                nxt.append((low, min(high, cond)))
        if new_low <= new_high:
            nxt.append((new_low, new_high))
    nxt.sort()
    ranges = []
    for nxt_low, nxt_high in nxt:
        if ranges and nxt_low <= ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], max(ranges[-1][1], nxt_high))
        else:
            ranges.append((nxt_low, nxt_high))
print(sum(high - low + 1 for low, high in ranges))