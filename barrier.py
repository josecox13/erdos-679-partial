"""Barrier certificate for Erdős 679. Needs mpmath and numpy.

T(c) = {t >= 3 : t >= c*g(P_t)}, t* = max T(c), Y(c) = g^{-1}(t*/c).
Checked here with interval arithmetic for primes p_t <= 4e6; for larger p_t,
explicit prime bounds (Dusart 1999) give t < c*g(P_t), so T(c) is complete.

Consequences (see README, "Sharpness for congruence arguments"):
  * every k >= 16 with omega(k) >= c*g(k) satisfies k <= Y(c);
  * every 16 <= K with K + P_{t*} - 1 <= Y(c) has finitely many admissible n.
"""
import numpy as np
from mpmath import iv, mpf

iv.prec = 120
N = 4_000_000

sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
primes = np.nonzero(sieve)[0].tolist()

def tail_ok(c, x0=3594641):
    # p >= x0: pi(p) <= p/L (1 + 1/L + 2.51/L^2) for p >= 355991 and
    # |theta(p) - p| <= 0.2 p/L^2 for p >= 3594641 (Dusart).  Then
    # t/g(P_t) = pi log(theta)/theta <= (1+1/L+2.51/L^2)(1+0.2/L^3)/(1-0.2/L^2)
    # (using log theta <= L + 0.2/L^2), decreasing in L.
    # Both bounds: P. Dusart, Math. Comp. 68 (1999); see also
    # arXiv:2002.11068 (table) and arXiv:math/0509095.
    L = iv.log(x0)
    r = (1 + 1/L + 2.51/L**2) * (1 + iv.mpf(0.2)/L**3) / (1 - iv.mpf(0.2)/L**2)
    return r.b < c

def solve_Y(y):
    """Interval for log Y where Y/... : L/log L = y (L = log Y, root with L > e)."""
    lo, hi = mpf(3), mpf(10) ** 8
    for _ in range(400):
        mid = (lo + hi) / 2
        v = iv.mpf(mid) / iv.log(mid)
        if v.b < y.a: lo = mid
        elif v.a > y.b: hi = mid
        else: break
    return lo, hi

for cs in ["1.2", "1.1"]:
    c = iv.mpf(cs)
    assert tail_ok(c.a), cs
    theta = iv.mpf(0); T = []
    for t, p in enumerate(primes, 1):
        theta += iv.log(p)
        if t < 3: continue
        g = theta / iv.log(theta)
        r = c * g
        if r.b <= t: T.append(t)
        elif r.a <= t: raise SystemExit(f"undecided t={t} for c={cs}")
    ts = max(T)
    th = iv.mpf(0)
    for p in primes[:ts]: th += iv.log(p)
    lo, hi = solve_Y(iv.mpf(ts) / c)
    ln10 = iv.log(10)
    nstr = lambda x: iv.nstr(x, 12)
    print(f"c={cs}: t*={ts} (p_t*={primes[ts-1]}), |T|={len(T)}")
    print(f"   log10 P_t* in {nstr(th/ln10)}")
    print(f"   log10 Y in [{nstr(iv.mpf(lo)/ln10)}, {nstr(iv.mpf(hi)/ln10)}]")
