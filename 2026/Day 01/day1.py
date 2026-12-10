from collections import Counter
from math import prod

ids_count = Counter(list(map(int, open("input.txt", "r").read().splitlines())))
print(prod(int(n) for n, _ in ids_count.most_common(3)), prod(int(n) for n, _ in ids_count.most_common()[-3:]))
