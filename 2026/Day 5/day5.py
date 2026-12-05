def press(button, screen):
    if button[0] == '*':
        return screen * int(button[1:])
    if button[0] == '/':
        return screen // int(button[1:])
    value = str(screen)
    if "->" in button:
        return int(value.replace(*button.split("->")))
    if button == "oct":
        return int(f"{screen:o}")
    if button == "bksp":
        return int(value[:-1] or 0)
    return int(value+button)

buttons = [b.strip("[]") for b in open("input.txt", "r").read().split()]
exp = {0}
front = {0}
for _ in range(3):
    next = set()
    for state in front:
        for button in buttons:
            if (res := press(button, state)) not in exp:
                next.add(res)
    exp |= next
    front = next
print(sum(exp))

exp = {0}
front = {0}
while front:
    next = set()
    for state in front:
        for button in buttons:
            if (res := press(button, state)) <= 9999 and res not in exp:
                exp.add(res)
                next.add(res)
    front = next
print(sum(exp))
