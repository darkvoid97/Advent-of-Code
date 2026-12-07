# I checked one of the solutions in the reddit thread, and I was humbled by this one that's from @4HbQ.
# It basically does what mine does, but in a style that I like more. Keeping this here to analyze it.
C, P, Z = lambda s: complex(*eval(s)), {}, 'ZZZZZ'
for line in [*open('input.txt'), 'SHOVEL', 'X']:
    match line.split():
        case a,_,_,c:     E = {a: 1,       Z: C(c)}  # at
        case a,_,c,_,b:   E = {a: 1, b:-1, Z: C(c)}  # from
        case a,_,_,b,_,c: E = {a: 2, b:-1, c:-1}     # between
        case a,:          E = {a:-1}
    while (p := min(E, default=Z)) < Z:
        F = P.setdefault(p, E)
        E = {q: v for q in E | F if q != p and (v := E.get(q, 0) - F.get(q, 0) * E[p] / F[p])}
    if line in ('SHOVEL', 'X'): print(f"{int(E[Z].real)},{int(E[Z].imag)}")
