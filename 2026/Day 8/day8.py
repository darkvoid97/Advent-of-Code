def backtrace(idx, seed):
    seed_len = len(seed)
    while idx >= seed_len:
        offset = 2 * (idx - seed_len)
        step = int(offset ** (1/2))
        while step * (step + 1) <= offset:
            step += 1
        idx = (2 * step - 2) - (idx - (seed_len + step * (step - 1) // 2))
    return seed[idx]

seed, *nums = (line.split()[-1] for line in open('input.txt'))
start, length = map(int, nums)
for start_val in (start, start+100000000000000):
    print("".join(backtrace(i, seed) for i in range(start_val-1, start_val-1+length)))
