file = open("input.txt", "r").read()
barcodes = file.splitlines()
n = 0

for line in barcodes:
    for k in range(1, len(line) + 1):
        valid = True
        for rem in range(k):
            expected = None
            for i in range(rem, len(line), k):
                color = line[i]
                if color == "?":
                    continue
                if expected is None:
                    expected = color
                elif color != expected:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            n += k
            break
print(n)

one_barcode = "".join(file.split())

for k in range(1, len(one_barcode)+1):
    if all(len(set(one_barcode[r::k]) - {"?"}) <= 1 for r in range(k)):
        print(k)
        break
