from collections import defaultdict, deque
from fractions import Fraction
import re

def parse_input(lines):
    known = {}
    from_rules = []
    between_rules = []
    adj = defaultdict(set)
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"(\S+) is at (-?\d+),(-?\d+)", line):
            node = m.group(1)
            known[node] = (int(m.group(2)), int(m.group(3)))
        elif m := re.fullmatch(r"(\S+) is ([+-]?\d+),([+-]?\d+) from (\S+)", line):
            t, dx, dy, s = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            from_rules.append((t, s, dx, dy))
            adj[t].add(s)
            adj[s].add(t)
        elif m := re.fullmatch(r"(\S+) is between (\S+) and (\S+)", line):
            t, a, b = m.group(1), m.group(2), m.group(3)
            between_rules.append((t, a, b))
            for u in (t, a, b):
                for v in (t, a, b):
                    if u != v:
                        adj[u].add(v)
    return known, from_rules, between_rules, adj

def propagate_known(known, from_rules, between_rules):
    changed = True
    while changed:
        changed = False
        for t, s, dx, dy in from_rules:
            if t not in known and s in known:
                known[t] = (known[s][0] + dx, known[s][1] + dy)
                changed = True
            elif s not in known and t in known:
                known[s] = (known[t][0] - dx, known[t][1] - dy)
                changed = True
        for t, a, b in between_rules:
            if t not in known and a in known and b in known:
                known[t] = ((known[a][0] + known[b][0]) // 2, (known[a][1] + known[b][1]) // 2)
                changed = True
            elif a not in known and t in known and b in known:
                known[a] = (2 * known[t][0] - known[b][0], 2 * known[t][1] - known[b][1])
                changed = True
            elif b not in known and t in known and a in known:
                known[b] = (2 * known[t][0] - known[a][0], 2 * known[t][1] - known[a][1])
                changed = True

def anchored_nodes(known, adj):
    visited = set()
    queue = deque(known.keys())
    visited.update(known.keys())
    while queue:
        cur = queue.popleft()
        for nxt in adj.get(cur, ()):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return visited

def solve_axis_sparse(nodes, known_vals, axis_idx, from_rules, between_rules):
    eqs = []
    for node, val in known_vals.items():
        if node in nodes:
            eqs.append(({node: Fraction(1)}, Fraction(val[axis_idx])))
    for t, s, dx, dy in from_rules:
        if t in nodes and s in nodes:
            delta = dx if axis_idx == 0 else dy
            eqs.append(({t: Fraction(1), s: Fraction(-1)}, Fraction(delta)))
    for t, a, b in between_rules:
        if t in nodes and a in nodes and b in nodes:
            coeffs = defaultdict(Fraction)
            coeffs[t] += Fraction(2)
            coeffs[a] -= Fraction(1)
            coeffs[b] -= Fraction(1)
            cleaned = {k: v for k, v in coeffs.items() if v != 0}
            if cleaned:
                eqs.append((cleaned, Fraction(0)))
    occ = defaultdict(int)
    for terms, _ in eqs:
        for var in terms:
            occ[var] += 1
    order = sorted(nodes, key=lambda n: occ[n])
    solved_exprs = {}
    active_eqs = eqs
    for var in order:
        pivot_eq = None
        rest_eqs = []
        for terms, rhs in active_eqs:
            if var in terms and terms[var] != 0 and pivot_eq is None:
                pivot_eq = (terms, rhs)
            else:
                rest_eqs.append((terms, rhs))
        if pivot_eq is None:
            active_eqs = rest_eqs
            continue
        p_terms, p_rhs = pivot_eq
        p_coeff = p_terms[var]
        expr = {u: -c / p_coeff for u, c in p_terms.items() if u != var}
        expr["__rhs__"] = p_rhs / p_coeff
        solved_exprs[var] = expr
        next_eqs = []
        for terms, rhs in rest_eqs:
            if var not in terms or terms[var] == 0:
                next_eqs.append((terms, rhs))
                continue
            mult = terms[var]
            new_terms = dict(terms)
            del new_terms[var]
            new_rhs = rhs - mult * expr["__rhs__"]
            for u, coeff in expr.items():
                if u == "__rhs__":
                    continue
                new_terms[u] = new_terms.get(u, Fraction(0)) + mult * coeff
                if new_terms[u] == 0:
                    del new_terms[u]
            if new_terms or new_rhs != 0:
                next_eqs.append((new_terms, new_rhs))
        active_eqs = next_eqs
    values = {}
    for var in reversed(list(solved_exprs.keys())):
        expr = solved_exprs[var]
        total = expr["__rhs__"]
        ambiguous = False
        for u, coeff in expr.items():
            if u == "__rhs__":
                continue
            if u in values:
                total += coeff * values[u]
            else:
                ambiguous = True
                break
        if not ambiguous and total.denominator == 1:
            values[var] = Fraction(total.numerator)
    return {k: int(v) for k, v in values.items()}

def solve_all(lines):
    known, from_rules, between_rules, adj = parse_input(lines)
    propagate_known(known, from_rules, between_rules)
    relevant = anchored_nodes(known, adj)
    unknown_relevant = [n for n in relevant if n not in known]
    if unknown_relevant:
        xs = solve_axis_sparse(relevant, known, 0, from_rules, between_rules)
        ys = solve_axis_sparse(relevant, known, 1, from_rules, between_rules)
        for node in unknown_relevant:
            if node in xs and node in ys:
                known[node] = (xs[node], ys[node])
    return known

coords = solve_all(open("input.txt", "r").read().splitlines())
for item in ("SHOVEL", "X"):
    print(f"{item}: {coords[item][0]},{coords[item][1]}")
