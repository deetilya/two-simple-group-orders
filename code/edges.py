"""Independent order formulas, primitive parts, factorials and a mixed grid."""

from bisect import bisect_left
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb, factorial, gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled (no -O or PYTHONOPTIMIZE).")


def v(n, p):
    assert n > 0
    t = 0
    while n % p == 0:
        t += 1
        n //= p
    return t


def primes(b):
    sieve = bytearray(b + 1)
    for i in range(2, b + 1):
        if not sieve[i]:
            yield i
            sieve[i * i :: i] = bytes([1]) * max(0, (b - i * i) // i + 1)


def ps(q):
    return (q - 1) * q * (q + 1) // (1 + q % 2)


def classical(tag, r, q):
    # Direct products of factors. In U the alternating signs are built in.
    if tag in ("L", "U"):
        s = -1 if tag == "U" else 1
        return prod(q ** (j - 1) * (q**j - s**j) for j in range(2, r + 1)) // gcd(
            r, q - s
        )
    if tag == "B":
        return prod(
            q ** (2 * j - 1) * (q ** (2 * j) - 1) for j in range(1, r + 1)
        ) // gcd(2, q - 1)
    t = q**r + (1 if tag == "D-" else -1)
    return prod(q ** (2 * j) * (q ** (2 * j) - 1) for j in range(1, r)) * t // gcd(4, t)


def remove_support(x, b):
    while (d := gcd(x, b)) > 1:
        x //= d
    return x


@cache
def primitive_part(p, m):
    # Remove all prime factors whose order divides some maximal proper divisor.
    z = p**m - 1
    for ell in primes(m):
        if m % ell == 0:
            z = remove_support(z, p ** (m // ell) - 1)
    return remove_support(z, 2)


def high_rank():
    assert [
        (p, m)
        for p in (2, 3, 5, 7, 17, 31)
        for m in range(1, 13)
        if primitive_part(p, m) == 1
    ] == [(2, 1), (2, 6), (3, 1), (3, 2), (5, 1), (7, 2), (17, 1), (31, 2)]
    checked = 0
    for p, f in [
        (2, 1),
        (2, 3),
        (2, 6),
        (2, 11),
        (3, 1),
        (3, 4),
        (5, 2),
        (7, 1),
        (17, 1),
        (31, 2),
    ]:
        q = p**f
        for r in (10, 11, 12, 15, 18, 23, 24, 31):
            j = r - (1 - r % 2)
            for tag, (u, w) in {
                "L": (r, r - 1),
                "U": (2 * j, 2 * j - 4),
                "B": (2 * r, 2 * r - 2),
                "D+": (2 * r - 2, 2 * r - 4),
                "D-": (2 * r - 2, 2 * r - 4),
            }.items():
                x = classical(tag, r, q)
                for a in (u * f, w * f):
                    pp = primitive_part(p, a)
                    assert pp > 1 and x % pp == 0
                    if r - 7 >= (4 if tag.startswith("D") else 3):
                        y = classical(tag, r - 7, q)
                        assert 4 * x % y == 0 and gcd(pp, y) == 1
                    checked += 1
    assert checked == 800
    print(
        "primitive parts in simple quotients",
        checked,
        "all found, tested 8 exceptional (p,m) cases",
    )


def psl_tests():
    triples = 0
    for p in (2, 3, 5, 7, 31):
        tab = {f: ps(p**f) for f in range(1, 75) if p**f >= 4}
        for a in range(min(tab), 38):
            # The minimal multiple containing all three orders already violates largeness.
            x = tab[a]
            for b, c in combinations(range(a + 1, 2 * a), 2):
                assert lcm(x, tab[b], tab[c]) > x * x
                triples += 1
    for j in range(12):
        e = 2**j
        f = 2 * e + 1
        x, y = ps(2**f), ps(3**e)
        if e > 1:
            assert x >= y and v(x * y, 2) == f + 2 + j
    for j in range(1, 8):
        f = 3**j
        x, y = ps(3**f), ps(2**f)
        assert x >= y and v(x * y, 3) == f + 1 + j
    # Make both foreign valuations nontrivial at once.
    for j in range(1, 8):
        f, e = 3**j, 2**j
        n = ps(2**f) * ps(3**e)
        assert (v(n, 2), v(n, 3)) == (f + 2 + j, e + 1 + j)
    # Every prime through 400 divides N. The large order has tiny defining prime.
    small = list(primes(400))
    core = prod(small)
    q = 2 ** core.bit_length()
    n = ps(q) * core
    possible = [p for p in small if (p ** v(n, p)) ** 6 > n]
    assert ps(q) ** 2 > n and possible == [2]
    assert triples == 38850
    print(
        "PSL2 exact triple LCM tests",
        triples,
        "foreign v2 up to",
        13,
        "foreign v3 up to",
        8,
        "primes forced into N",
        len(small),
        "eligible among them",
        possible,
    )


def add_fields(qmax):
    for p in primes(qmax):
        q = p
        while q <= qmax:
            yield q
            q *= p


def grid():
    # Classify by integer orders only. Powers-of-16 buckets cap peak memory.
    fields = tuple(add_fields(8192))
    sizes = defaultdict(list)
    for q in fields:
        if q >= 4:
            sizes[ps(q)].append(q)
    assert [sorted(vs) for vs in sizes.values() if len(vs) > 1] == [[4, 5]]
    linear = set(sizes)
    alt = {factorial(k) // 2 for k in range(5, 41)}
    cyclic = set(primes(251))
    orders = set(sizes) | cyclic | alt
    double = {20160}
    for q in fields:
        if q <= 32:
            for t, low in [("L", 3), ("U", 3), ("B", 2), ("D+", 4), ("D-", 4)]:
                for r in range(low, 9):
                    if (t, r, q) not in [("U", 3, 2), ("B", 2, 2)]:
                        value = classical(t, r, q)
                        orders.add(value)
                        if t == "L":
                            linear.add(value)
                        if t == "B" and q % 2 and r >= 3:
                            double.add(value)
            if q >= 3:
                orders.add(q**6 * (q**6 - 1) * (q * q - 1))
            orders.add(q**12 * (q**8 + q**4 + 1) * (q**6 - 1) * (q * q - 1))
        if q in (8, 32, 128, 512):
            orders.add(q * q * (q * q + 1) * (q - 1))
            orders.add(q**12 * (q**6 + 1) * (q**4 - 1) * (q**3 + 1) * (q - 1))
        if q in (27, 243, 2187):
            orders.add(q**3 * (q**3 + 1) * (q - 1))
    orders.update([7920, 95040, 604800, 17971200, 175560, 443520])
    assert ps(4) == ps(5) == 60 and ps(7) == classical("L", 3, 2) == 168
    assert ps(9) == 360 and classical("L", 4, 2) == classical("L", 3, 4) == 20160
    assert classical("B", 2, 3) == classical("U", 4, 2) == 25920
    assert classical("U", 3, 3) == 6048 and classical("B", 3, 2) == 1451520
    xs = sorted(orders)
    collisions = {}
    pairs = 0
    p2max = linmax = mixmax = primemax = 1
    high = 1
    while high <= xs[-1] ** 2:
        low, high = high, high * 16
        seen = {}
        for i, a in enumerate(xs):
            if a * a >= high:
                break
            lo = bisect_left(xs, (low + a - 1) // a, i)
            hi = bisect_left(xs, (high + a - 1) // a, lo)
            pairs += hi - lo
            for b in xs[lo:hi]:
                n = a * b
                if n in seen:
                    collisions.setdefault(n, [(seen[n], n // seen[n])]).append((a, b))
                else:
                    seen[n] = a
    assert pairs == len(xs) * (len(xs) + 1) // 2
    for n, reps in collisions.items():
        p2max = max(p2max, sum(a in sizes and b in sizes for a, b in reps))
        linmax = max(linmax, sum(a in linear and b in linear for a, b in reps))
        mixmax = max(
            mixmax,
            sum(
                (a in alt and b in sizes) or (b in alt and a in sizes) for a, b in reps
            ),
        )
        primemax = max(primemax, sum(a in cyclic or b in cyclic for a, b in reps))
        assert all(a * b == n and a <= b for a, b in reps)
    assert p2max <= 10
    linpairs = {
        n: [(a, b) for a, b in reps if a in linear and b in linear]
        for n, reps in collisions.items()
    }
    # Verify every labeled factor independently of the collision search.
    n = 307982787840000000
    x, y = classical("L", 4, 3), classical("L", 3, 25)
    z, w = classical("L", 3, 9), classical("L", 4, 5)
    assert x * y == z * w == n and z == 7 * x and y == 7 * w
    assert set(linpairs[n]) == {(x, y), (z, w)}
    assert (
        5 * classical("B", 2, 8)
        == 20160 * ps(64)
        == 8**2 * (8**2 + 1) * 7 * factorial(9) // 2
        == 5283532800
    )
    assert (
        factorial(7) // 2 * classical("B", 3, 2)
        == classical("U", 3, 3) * 604800
        == 20160 * factorial(9) // 2
        == 3657830400
    )
    assert len(xs) == 1731 and len(sizes) == 1075 and len(linear) == 1181
    assert Counter(map(len, collisions.values())) == {2: 457, 3: 5}
    assert (p2max, linmax, mixmax, primemax) == (1, 2, 2, 2)
    print(
        "first mixed-dimension PSL collision in the grid",
        next(
            ((z, linpairs[z]) for z in sorted(linpairs) if len(linpairs[z]) > 1), None
        ),
    )
    for n in [
        2184,
        2520,
        12240,
        285120,
        3991680,
        10483200,
        1197504000,
        3657830400,
        5283532800,
        28742418432000,
    ]:
        assert n in collisions
    assert len(collisions[3657830400]) >= 3 and len(collisions[5283532800]) >= 3
    print(
        "orders",
        len(xs),
        "PSL2 orders",
        len(sizes),
        "unordered pairs",
        pairs,
        "PSL2 x PSL2 max",
        p2max,
        "repeated order-pair histogram",
        sorted(Counter(map(len, collisions.values())).items()),
    )
    print(
        "PSLd orders",
        len(linear),
        "PSLd x PSLd max",
        linmax,
        "alt x PSL2 max",
        mixmax,
        "at least one prime max",
        primemax,
    )

    def score(n):
        return sum(
            (3 if a == b and a in double else (1 + (a in double)) * (1 + (b in double)))
            for a, b in collisions[n]
        )

    assert all(score(n) == 4 for n in (5283532800, 3657830400, 28742418432000))
    print(
        "selected cross-family witnesses",
        [(n, collisions[n]) for n in (2184, 5283532800, 3657830400, 28742418432000)],
    )


@cache
def ds(n):
    return [j for j in range(1, n + 1) if n % j == 0]


@cache
def phi(n):
    return n - sum(phi(k) for k in ds(n)[:-1])


@cache
def cycl(p, n):
    return (p**n - 1) // prod(cycl(p, k) for k in ds(n)[:-1])


def support_tests():
    checks = strict = 0
    for p in (2, 3, 7, 31, 257):
        for f, g in [
            (72, 35),
            (45, 60),
            (64, 3),
            (90, 14),
            (13, 78),
            (31, 32),
            (27, 81),
            (40, 40),
            (1, 6),
            (6, 1),
        ]:
            for r, s in [(1, 1), (3, 2), (6, 5), (7, 9), (12, 3)]:
                left = prod(p ** (f * i) - 1 for i in range(1, r + 1))
                right = prod(p ** (g * j) - 1 for j in range(1, s + 1))
                # Stronger than testing the gcd. Keep the entire left valuation of each common prime.
                shared = left // remove_support(left, right)
                strict += shared > gcd(left, right)
                bound = (p + 1) ** r * prod(f * i for i in range(1, r + 1))
                for i in range(1, r + 1):
                    n = f * i
                    eligible = [
                        d
                        for d in ds(n)
                        if any((g * j) % d == 0 for j in range(1, s + 1))
                    ]
                    bound *= prod(cycl(p, d) for d in eligible)
                    assert sum(phi(d) for d in eligible) == sum(
                        n // gcd(n, g * t) <= s for t in range(n)
                    )
                assert bound % shared == 0
                checks += 1
    assert (checks, strict) == (250, 185)
    print(
        "full common-prime support tests", checks, "strictly stronger than gcd", strict
    )


def factorial_tests():
    def check(a, h, b, k):
        P = prod(range(a + 1, a + h + 1))
        assert a + h <= b - k and P == prod(range(b - k + 1, b + 1))
        large = remove_support(P, factorial(2 * h))
        assert comb(b - a - 1, h + k - 1) % large == 0
        return large

    assert check(120, 2, 121 * 122, 1) % 121 == 0
    for a in (8, 29, 47, 168, 840, 1024, 10**25):
        for h in (2, 3, 5, 8):
            check(a, h, prod(range(a + 1, a + h + 1)), 1)
    # Use modular keys as a necessary condition only. Confirm each hit by exact equality.
    facts = [factorial(i) for i in range(501)]
    mod = 2**61 - 1
    residues = [x % mod for x in facts]
    index = defaultdict(list)
    hits = Counter()
    for b in range(5, 501):
        for a in range(5, b + 1):
            key = residues[a] * residues[b] % mod
            for c, d in index[key]:
                if facts[c] * facts[d] == facts[a] * facts[b]:
                    check(a, c - a, b, b - d)
                    hits[b - d] += 1
            index[key].append((a, b))
    assert hits == {1: 17, 3: 1, 4: 1}
    print(
        "factorial grid b <= 500, equalities by right length",
        sorted(hits.items()),
        "plus 29 constructed tests",
    )


if __name__ == "__main__":
    psl_tests()
    high_rank()
    support_tests()
    factorial_tests()
    grid()
