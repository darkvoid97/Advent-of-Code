def press(button):
    if button[0] == "*":
        return lambda val: val * int(button[1:])
    if button[0] == "/":
        return lambda val: val // int(button[1:])
    if "->" in button:
        return lambda val: int(str(val).replace(*button.split("->")))
    if button == "oct":
        return lambda val: int(f"{val:o}")
    if button == "bksp":
        return lambda val: int(str(val)[:-1] or 0)
    return lambda val: int(f"{val}{button}")

buttons = [press(b.strip("[]")) for b in open("input.txt", "r").read().split()]
out = {0}
for _ in range(3):
    out = {b(val) for b in buttons for val in out}
print(sum(out))

exp = {0}
front = {0}
while front:
    front = {res for b in buttons for val in front if (res := b(val)) <= 9999 and res not in exp}
    exp |= front
print(sum(exp))
