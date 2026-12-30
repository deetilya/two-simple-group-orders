"""All repeated restricted-menu products up to 10^16, including every prime.

Only integer arithmetic. Stores no list of primes up to 10^16. The endpoints
of a collision involving only prime-by-composite products give a shared core.
"""

from collections import Counter, defaultdict
from math import factorial, gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled (no -O or PYTHONOPTIMIZE).")
N = 10**16
Q = 215445
assert Q**3 - Q > N
spf = list(range(Q + 2))
for p in range(2, Q + 2):
    if p * p >= len(spf):
        break
    if spf[p] == p:
        for z in range(p * p, Q + 2, p):
            if spf[z] == z:
                spf[z] = p


def divs(n):
    d = set()
    while n > 1:
        p = spf[n]
        d.add(p)
        n //= p
    return d


def P(q):
    return q * (q * q - 1) // gcd(2, q - 1)


# Only nonprime menu orders at most N/2 can occur.
table = {}
m = 5
while factorial(m) <= N:
    x = factorial(m) // 2
    table[x] = {p for p in range(2, m + 1) if spf[p] == p}
    m += 1
for p in range(2, Q + 1):
    if spf[p] != p:
        continue
    q = p
    while q <= Q:
        if 4 <= q and P(q) <= N // 2:
            table[P(q)] = divs(q - 1) | {p} | divs(q + 1)
        q *= p

# Two-prime products cannot collide with a product having a composite factor.
# First cover products with at least two composite factors. Any prime partner
# in an alternative factorization must be among their prime divisors.
xs = sorted(table)
seen = defaultdict(set)
for i, x in enumerate(xs):
    if x * x > N:
        break
    for j in range(i, len(xs)):
        y = xs[j]
        n = x * y
        if n > N:
            break
        seen[n].add((x, y))
        for p in table[x] | table[y]:
            if n // p in table:
                seen[n].add((p, n // p))
ab = len(seen)

# If p*x=q*y, p and q distinct primes and x,y composite, then x/q=y/p.
# Grouping by this quotient finds every remaining collision.
cores = {}
for x in xs:
    for q in table[x]:
        z = x // q
        if z in cores:
            for p in cores[z]:
                n = p * x
                if n <= N:
                    seen[n].update([(p, x), (q, p * z)])
            cores[z].append(q)
        else:
            cores[z] = [q]

# Every stored order has exactly the contributor pairs claimed. Recheck by
# scanning all composite menu divisors of each collided order, whose possible
# prime partners are already given by one known decomposition.
collided = {n: reps for n, reps in seen.items() if len(reps) > 1}
for n, reps in collided.items():
    x, y = next(iter(reps))
    primes = table.get(x, {x}) | table.get(y, {y})
    check = {(x, n // x) for x in xs if x * x <= n and n % x == 0 and n // x in table}
    check |= {(p, n // p) for p in primes if n // p in table}
    assert check == reps
assert len(xs) == 19394 and ab == 74345
assert Counter(map(len, collided.values())) == {2: 56, 3: 1}
assert collided[1197504000] == {(5, 239500800), (60, 19958400), (660, 1814400)}
print("N <=", N, "composite orders:", len(xs), "products of two composites:", ab)
print(
    "multiplicity histogram for all repeated menu products:",
    dict(sorted(Counter(map(len, collided.values())).items())),
)
best = max(map(len, collided.values()))
print(
    "first five maxima:",
    [(n, sorted(v)) for n, v in sorted(collided.items()) if len(v) == best][:5],
)
assert (13, P(7)) in seen[2184] and (2, P(13)) in seen[2184]
assert (5, P(17)) in seen[12240] and (3, P(16)) in seen[12240]
for q in (7, 8, 9, 11, 16, 25, 27, 32, 49, 64, 81):
    assert factorial(q - 2) // 2 * P(q) * gcd(2, q - 1) == factorial(q + 1) // 2

# Kohl's four products and an infinite same-field identity at sample q.
assert 2520 * 1451520 == 6048 * 604800 == 20160 * 181440 == 3657830400
for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25):
    b = q**9 * (q**2 - 1) * (q**4 - 1) * (q**6 - 1) // gcd(2, q - 1)
    g = q**6 * (q**2 - 1) * (q**6 - 1)
    d = q**12 * (q**2 - 1) * (q**4 - 1) ** 2 * (q**6 - 1) // gcd(4, q**4 - 1)
    assert b * b == g * d
print("prime swaps, factorial shift, Kohl, BC3^2 = G2 D4+ checked")

print("All repeated products and unordered pairs (prime first where applicable)")
for n, v in sorted(collided.items()):
    print(n, sorted(v))
