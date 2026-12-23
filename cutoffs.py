"""Cutoff certificates for Erdős 679. Needs mpmath (interval arithmetic) and sympy.

Claim checked: for each listed (c, t), with P_t the product of the first t
primes, t > c*g(2*P_t). Then for every integer K with 16 <= K <= P_t the
set of admissible n is finite, every admissible n being below K + P_t.
"""
import sys
from mpmath import iv
from sympy import prime, primerange

iv.prec = 120

def certify(c, t):
    ps = list(primerange(2, prime(t) + 1))
    assert len(ps) == t
    theta = iv.mpf(0)
    for p in ps:
        theta += iv.log(p)
    L = theta + iv.log(2)                 # log(2 P_t)
    g = L / iv.log(L)
    bound = iv.mpf(c) * g
    return bound.b < t, theta             # strict upper end below t

CASES = [("1.2", 189), ("1.1", 17977)]
if "--long" in sys.argv:
    CASES.append(("1.05", 283146))

for c, t in CASES:
    ok, theta = certify(c, t)
    assert ok, (c, t)
    log10 = theta / iv.log(10)
    print(f"c={c}: t={t}, p_t={prime(t)}, P_t = 10^{float(log10.a):.6g}: certified for 16<=K<=P_t")
