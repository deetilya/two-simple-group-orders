"""Rational checks for the restricted menu and absolute bound.

Run using Python 3 without -O. No floating point, scientific packages, or Lean.
"""

from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled (no -O or PYTHONOPTIMIZE).")


def log_bounds(x):
    """For x >= 1 use log x = 2 atanh((x-1)/(x+1)) after dyadic rescaling."""
    assert x >= 1
    if x > 2:
        k = int(x).bit_length() - 1
        lo, hi = log_bounds(F(x, 2**k))
        return lo + k * LOG2L, hi + k * LOG2H
    u = F(x - 1, x + 1)
    lo = sum(2 * u ** (2 * j + 1) / (2 * j + 1) for j in range(18))
    return lo, lo + 2 * u**37 / (37 * (1 - u * u))


LOG2L, LOG2H = log_bounds(2)
assert F(693, 1000) < LOG2L < LOG2H < F(694, 1000)
assert F(438, 100) < log_bounds(80)[0]
assert (F(694, 1000) + F(438, 100) / 24) / (F(438, 100) - 1) < F(26, 100)
assert F(1, 3) - F(26, 100) > F(1, 14)
assert 8 * (F(15, 16) ** 3) > 1
assert 180 + 10 + 2 + 75 + 1 + 1 == 269
print("PSL2 and mixed constants OK, total upper bound = 269")

# Small b and width constants. x^a*log(x)^b is only evaluated where decreasing.
assert 90 * LOG2H < 63 and 90 * LOG2L > 62
assert 3 * 63 * 100 < 2**30 and 2 * 18 * 63**2 < 2**30
assert F(2, 1) / F(99, 100) ** 2 * 2 + 1 / F(99, 100) < 6
assert 2 * F(13, 10) * 3 == F(78, 10)
assert log_bounds(72)[1] + F(98, 10) < 21 * LOG2L
assert 2**21 * 2**200 * 9 * 140**4 < 2**255
assert (factorial(88) & -factorial(88)).bit_length() - 1 == 85
assert 2 * 88 <= 180 and 2 * (90 - 1) + 1 <= 180
print("digit sums, splitting at a power of two, and width estimate OK")

# Large b bounds, with 138 < 200 log 2 < 140.
assert 200 * LOG2L > 138 and 200 * LOG2H < 140
assert 2**21 * 9 * 140**4 < 2**70
assert 2 * 2**90 * 6 < 2**200
assert 3 * (3 * 138 + 1) < 10 * 138
assert 2000 < 138**2
assert 8 * log_bounds(138)[1] < (138 - LOG2H) / 2
assert 6 * 2**32 < 2**85
assert 2 * (1 + log_bounds(6)[1] / (32 * LOG2L)) / LOG2L + 1 / (32 * LOG2L) < 5
assert 2**32 > 80 * (32 * LOG2H) ** 2
assert (8 + F(48, 138)) * 2 < 20
assert 4 < 2**20 * 138
assert 2**42 * 3 * 140**2 * 16**3 < 2**200
assert 1920 * 140**2 < 2**60
assert (3 * 8**2 + F(1, 16)) * 2**5 < 2**13
# Cube the determinant bound including a spare factor of 200.
assert 200**3 * 2**144 * 3**13 * 140**17 < (6 * 50**6) ** 3 * 2**200
print("large arcs and inverse determinant OK, endpoint bound < 1/200")

# Additional endpoint checks for the absolute bound.
assert 2 * 13 * 32 <= 1024
assert (1 - F(1, 1024)) / (2 * (1 + F(1, 32))) > F(47, 100)
assert 20 * 100 < 42 * 1024
assert 900 * 256 + 256 + 10 < 10**6
assert 100 * (F(5, 47) - F(1, 20)) > F(100, 47) + 1
assert F(1, 4) / 256 / 90000 == F(1, 92160000)
assert F(16, 15) ** 8 < 2
assert F(1, 16) / 256 == F(1, 4096)
assert 900 * 4 == 3600 and 4 * 3600 == 14400
assert 2 * 14400 == 28800 and 2 * 28800 == 57600
assert F(256, 1) / (F(47, 100) * F(1, 2)) == F(51200, 47)
print("Growth, prime-part estimates, field-count constants and threshold OK")
