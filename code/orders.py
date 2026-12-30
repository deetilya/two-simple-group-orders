"""Classical orders, exceptional degrees, cyclotomic covers and factorials.

The tests on adjacent ranks include the formulas at small nonsimple parameters.
The index checks here are formal. The separate edges.py checks primitive parts.
"""

from collections import Counter, defaultdict
from itertools import combinations
from math import factorial, gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled (no -O or PYTHONOPTIMIZE).")


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n + 1))


def profile(degrees):
    """Positive i encodes q^i-1 and negative -i encodes q^i+1."""
    z = Counter()
    for i in degrees:
        if i > 0:
            z.update(divisors(i))
        else:
            z.update(set(divisors(-2 * i)) - set(divisors(-i)))
    return z


# Signed degrees. 3D4 has an extra (q^12-1)/(q^4-1).
EX = {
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


def exception_degrees():
    results = []
    for family, (u, powers) in EX.items():
        z = profile(powers)
        if family == "3D4":
            z -= profile([4])
        dim = u + sum(m * phi(i) for i, m in z.items())
        mx = max(m * phi(i) for i, m in z.items())
        assert 5 * mx <= 2 * dim
        results.append((family, dim, mx))
    assert [(d, h) for _, d, h in results] == [
        (14, 2),
        (52, 4),
        (78, 6),
        (78, 6),
        (133, 7),
        (248, 8),
        (28, 4),
        (5, 2),
        (7, 2),
        (26, 4),
    ]
    print("exceptional (type, degree, heaviest cyclotomic degree):", results)


def classical(fam, r, q):
    """Return numerator's defining exponent, signed degrees, central divisor."""
    if fam in ("L", "U"):
        e = 1 if fam == "L" else -1
        return (r * (r - 1) // 2, [i * e**i for i in range(2, r + 1)], gcd(r, q - e))
    if fam == "BC":
        return r * r, list(range(2, 2 * r + 1, 2)), gcd(2, q - 1)
    sign = 1 if fam == "D+" else -1
    return r * (r - 1), list(range(2, 2 * r, 2)) + [sign * r], gcd(4, q**r - sign)


def order(fam, r, q):
    u, powers, center = classical(fam, r, q)
    a = q**u * prod(q ** abs(i) - (1 if i > 0 else -1) for i in powers)
    assert a % center == 0
    return a // center


def classical_checks():
    checks = 0
    for fam, low in [("L", 2), ("U", 3), ("BC", 2), ("D+", 4), ("D-", 4)]:
        for r in range(low, 40):
            u, pows, _ = classical(fam, r, 3)
            z = profile(pows)
            dim = u + sum(map(abs, pows))
            assert 5 * max(phi(i) * m for i, m in z.items()) <= 2 * dim
            c = 1 if fam == "L" else 2
            assert max(z) <= c * r
            if r >= 10:
                a, b = sorted(z, reverse=True)[:2]
                assert b >= c * r - 6 and a - b <= 4
                assert b > c * (r - 7)
            for q in (2, 3, 4, 5, 7, 8, 9, 11, 16, 19, 25, 31):
                x, y = order(fam, r, q), order(fam, r + 1, q)
                assert y > x and (4 * y) % x == 0
                inc = classical(fam, r + 1, q)[0] - u
                if r >= 20:
                    assert q ** (100 * inc) >= (y // x + 1) ** 47
                checks += 1
    assert checks == 2220
    # Independent spinor-norm criterion for the center in odd characteristic.
    # The discriminant of a split form has square class (-1)^r.
    for q in [3, 5, 7, 9, 11, 13, 17, 19, 23, 25, 27]:
        for r in range(4, 25):
            split_square = q % 4 == 1 or r % 2 == 0
            assert classical("D+", r, q)[2] == (4 if split_square else 2)
            assert classical("D-", r, q)[2] == (2 if split_square else 4)
    assert classical("D-", 4, 3)[2] == 2 and gcd(4, 3**4 - 1) == 4
    print("orthogonal center checks: 462, including minus type at rank 4 over F_3")
    print("classical adjacent ranks and centers:", checks)


def divisibility_checks():
    trials = 0
    for p in (2, 3, 5, 7, 11, 31):
        cycl = {}
        for d in range(1, 51):
            cycl[d] = (p**d - 1) // prod(cycl[e] for e in divisors(d) if e < d)
        h = {
            (f, r): prod(p ** (f * i) - 1 for i in range(1, r + 1))
            for f in range(1, 11)
            for r in range(1, 6)
        }
        for (f, r), x in h.items():
            for (g, s), y in h.items():
                cover = (p + 1) ** r * f**r * factorial(r)
                for i in range(1, r + 1):
                    n = f * i
                    ds = [d for d in divisors(n) if d // gcd(g, d) <= s]
                    cover *= prod(cycl[d] for d in ds)
                    assert sum(map(phi, ds)) == sum(
                        n // gcd(n, g * t) <= s for t in range(1, n + 1)
                    )
                assert cover % gcd(x, y) == 0
                trials += 1
    assert trials == 15000
    print("one-sided gcd covers and exact totient weights:", trials)
    triples = 0
    for e in range(1, 81):
        for m, n in combinations(range(1, 91), 2):
            i, j = m // gcd(m, e), n // gcd(n, e)
            assert e * i * j * (n - m) >= m * n
            triples += 1
    assert triples == 320400
    print("two primitive exponents, minimum degree obstruction:", triples)


def factorial_checks():
    # Group by the exact product and check the implied interval identity.
    # Each collision supplies a pair of disjoint intervals.
    # A direct small grid also verifies the normalized difference binomial.
    seen = defaultdict(list)
    facts = [factorial(i) for i in range(161)]
    for b in range(5, 161):
        for a in range(5, b + 1):
            seen[facts[a] * facts[b]].append((a, b))
    pairs = 0
    for reps in seen.values():
        for (c, d), (a, b) in combinations(reps, 2):
            h, k = c - a, b - d
            assert 0 < k < h and b - a >= h + k
            P = facts[c] // facts[a]
            assert P == facts[b] // facts[d]
            for i in range(2, 2 * h + 1):
                while P % i == 0:
                    P //= i
            upper, width = b - a - 1, h + k - 1
            assert (facts[upper] // facts[width] // facts[upper - width]) % P == 0
            pairs += 1
    assert pairs == 9 and max(map(len, seen.values())) == 2
    print(
        "factorials 5 <= a <= b <= 160, coincidences, maximum:",
        pairs,
        max(map(len, seen.values())),
    )
    print(
        "coincidences with second interval length > 1:",
        [
            reps
            for reps in seen.values()
            if len(reps) > 1 and reps[-1][1] - reps[0][1] > 1
        ],
    )


if __name__ == "__main__":
    exception_degrees()
    classical_checks()
    divisibility_checks()
    factorial_checks()
