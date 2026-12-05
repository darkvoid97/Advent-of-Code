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
out = {0}
for _ in range(3):
    for i in out.copy():
        for button in buttons:
            out.add(press(button, i))
print(sum(out))

out = {0}
n_btn = 0
while True:
    if n_btn == len(out):
        break
    n_btn = len(out)
    for i in out.copy():
        for button in buttons:
            if (res := press(button, i)) <= 9999:
                out.add(res)
print(sum(out))
