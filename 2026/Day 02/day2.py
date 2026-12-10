def total_distance(program, pattern):
    total = 0
    idx = 0
    for ch in program:
        target = pattern.index(ch)
        total += (target - idx) % len(pattern) or len(pattern)
        idx = target
    return total

program = open("input.txt", "r").readline().strip()
pattern = "roygbv"

print(total_distance(program, pattern))

reordered = pattern[0]+pattern[:0:-1]
print(total_distance("".join(sorted(program, key=reordered.index)), pattern))
