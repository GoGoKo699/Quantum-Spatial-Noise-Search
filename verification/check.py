"""Exact sign checks and finite Gaussian probability checks."""
from itertools import product
from math import comb, exp
from fractions import Fraction


def w(s, x):
    return (-1) ** ((s & x).bit_count())


def sign(s, mask, m):
    result = 1
    for x in range(m):
        if (mask >> x) & 1:
            result *= w(s, x)
    return result


def translate(mask, h, m):
    return sum(1 << (x ^ h) for x in range(m) if (mask >> x) & 1)


for m in (1, 2, 4, 8):
    for s, t in product(range(m), repeat=2):
        overlap = sum(w(s, x) * w(t, x) for x in range(m))
        assert overlap == (m if s == t else 0)
    for mask, h, s in product(range(1 << m), range(m), range(m)):
        moved = translate(mask, h, m)
        factor = w(s, h) if mask.bit_count() % 2 else 1
        assert sign(s, moved, m) == factor * sign(s, mask, m)
    # Parseval for all simultaneous local Z values with L = 2.
    for z in product((-2, 0, 2), repeat=m):
        budget = sum(sum(w(s, x) * z[x] for x in range(m))**2 for s in range(m))
        assert budget == m * sum(t*t for t in z) <= (2*m)**2
    for v in (0.0001, 0.3, 20.0):
        # Integrate each cosine power through its finite characteristic expansion.
        even_bias = sum(comb(m, j) * exp(-2*v*(2*j-m)**2)
                        for j in range(m+1)) / 2**m
        odd = (1 - even_bias) / 2
        assert (1 - exp(-m*v))/24 <= odd <= 0.5

p = Fraction(1, 4)
mass = [comb(4, d) * p**d * (1-p)**(4-d) for d in range(5)]
assert mass[1] == Fraction(27, 64)
assert mass[1] + mass[3] == Fraction(15, 32)
print("Walsh rows, translations, response budget and parity verified")
print("Four sites at flip probability 1/4: one 27/64, odd 15/32")
