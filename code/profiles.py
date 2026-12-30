"""Look for equal polynomial products at generic odd characteristic >= 5.

Variable X represents the prime. An order before central division is written
as X^u times a product of (X^d-1)^c with signed c. For different d these
factors are multiplicatively independent by considering a primitive root
at the largest d. All exact profiles are stored as tuples. No random fingerprints are used.
"""

from collections import Counter, defaultdict
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled (no -O or PYTHONOPTIMIZE).")
# Restate the order data so this script can run on its own.
# Signed degrees. 3D4 has an extra (q^12-1)/(q^4-1).
exceptions = {
    "G2": (6, [2, 6]),
    "F4": (24, [2, 6, 8, 12]),
    "E6": (36, [2, 5, 6, 8, 9, 12]),
    "2E6": (36, [2, -5, 6, 8, -9, 12]),
    "E7": (63, [2, 6, 8, 10, 12, 14, 18]),
    "E8": (120, [2, 8, 12, 14, 18, 20, 24, 30]),
    "3D4": (12, [2, 6, 12]),
    "2B2": (2, [1, -2]),
    "2G2": (3, [1, -3]),
    "2F4": (12, [1, -3, 4, -6]),
}


def classical(fam, r, q):
    """Return numerator's defining exponent, signed degrees, central divisor."""
    if fam in ("L", "U"):
        e = 1 if fam == "L" else -1
        return (r * (r - 1) // 2, [i * e**i for i in range(2, r + 1)], gcd(r, q - e))
    if fam == "BC":
        return r * r, list(range(2, 2 * r + 1, 2)), gcd(2, q - 1)
    sign = 1 if fam == "D+" else -1
    return r * (r - 1), list(range(2, 2 * r, 2)) + [sign * r], gcd(4, q**r - sign)


def signature(f, u, degrees, triality=False):
    powers = Counter()
    for j in degrees:
        if j > 0:
            powers[f * j] += 1
        else:
            powers[-f * j] -= 1
            powers[-2 * f * j] += 1
    if triality:
        powers[4 * f] -= 1
    return u * f, tuple(sorted((j, k) for j, k in powers.items() if k))


def data(p):
    row = []
    for f in range(1, 7):
        q = p**f
        for fam, lo in [("L", 2), ("U", 3), ("BC", 2), ("D+", 4), ("D-", 4)]:
            for r in range(lo, 15):
                u, degrees, d = classical(fam, r, q)
                w = 2 if fam == "BC" and r >= 3 else 1
                row.append(
                    (fam + str(r) + "^" + str(f), signature(f, u, degrees), d, w)
                )
        for fam, (u, degrees) in exceptions.items():
            if fam in {"2B2", "2G2", "2F4"}:
                continue
            d = {"E6": gcd(3, q - 1), "2E6": gcd(3, q + 1), "E7": gcd(2, q - 1)}.get(
                fam, 1
            )
            row.append(
                (fam + "^" + str(f), signature(f, u, degrees, fam == "3D4"), d, 1)
            )
    return row


def combined(v, w):
    m = dict(v[1])
    for j, c in w[1]:
        m[j] = m.get(j, 0) + c
    return v[0] + w[0], tuple(sorted((j, c) for j, c in m.items() if c))


# Group by total defining exponent first, to keep memory low. The central
# denominator may depend on p. The profile before division is independent.
rows = data(5)
blocks = defaultdict(list)
for i, (_, u, _, _) in enumerate(rows):
    for j in range(i + 1):
        blocks[u[0] + rows[j][1][0]].append((i, j))
matches = []
for pairs in blocks.values():
    groups = defaultdict(list)
    for i, j in pairs:
        groups[combined(rows[i][1], rows[j][1])].append((i, j))
    matches.extend(v for v in groups.values() if len(v) > 1)
assert (
    len(rows) == 402 and sum(map(len, blocks.values())) == 81003 and len(matches) == 546
)
print("field powers 1..6, classical parameters through 14, 7 exceptional families")
print(
    "base order formulas",
    len(rows),
    "pairs",
    sum(map(len, blocks.values())),
    "repeated raw profiles",
    len(matches),
)
print(
    "maximum labels per raw profile, ignoring denominator constraints:",
    max(
        sum(
            rows[i][3] * rows[j][3] if i != j else rows[i][3] * (rows[i][3] + 1) // 2
            for i, j in v
        )
        for v in matches
    ),
)
raw_big = [
    v
    for v in matches
    if sum(
        rows[i][3] * rows[j][3] if i != j else rows[i][3] * (rows[i][3] + 1) // 2
        for i, j in v
    )
    >= 5
]
templates = {
    frozenset(
        (
            frozenset((f"BC{2 * r - 1}^{f}", f"BC{r}^{f}")),
            frozenset((f"D+{2 * r}^{f}", f"BC{r - 1}^{f}")),
        )
    )
    for r in range(3, 8)
    for f in range(1, 7)
}
actual = {
    frozenset(frozenset((rows[i][0], rows[j][0])) for i, j in block)
    for block in raw_big
}
assert all(len(block) == 2 for block in raw_big)
assert len(raw_big) == 30 and templates == actual
print("all 30 raw scores >=5 have the two-pair form BC(2r-1)*BC(r) vs D+(2r)*BC(r-1)")
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
    rows = data(p)
    hits = []
    for block in matches:
        groups = defaultdict(list)
        for i, j in block:
            a, _, di, wi = rows[i]
            b, _, dj, wj = rows[j]
            groups[di * dj].append((a, b, wi * wj if i != j else wi * (wi + 1) // 2))
        hits.extend(v for v in groups.values() if len(v) > 1)

    def score(v):
        return sum(z for _, _, z in v)

    assert max(map(score, hits)) == 4
    print(
        "p",
        p,
        "repeated centered",
        len(hits),
        "max classes in repeated profiles",
        max(map(score, hits)),
        "example",
        max(hits, key=score),
    )
