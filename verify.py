"""Finite certificate for Erdős 679. Python 3, no dependencies."""
from fractions import Fraction as F

def log_bounds(x):
    # For 1<x<=2 use atanh with a geometric remainder.
    if x > 2:
        a,b = log_bounds(F(2))
        u,v = log_bounds(x/2)
        return a+u,b+v
    z = (x-1)/(x+1)
    assert 0 <= z <= F(1,3)
    s = 2*sum(z**i/i for i in range(1,21,2))
    return s,s+2*z**21/(21*(1-z*z))

def cap(k):
    a,b = log_bounds(F(k))
    lo = F(11,10)*a/log_bounds(b)[1]
    hi = F(11,10)*b/log_bounds(a)[0]
    t = int(lo)
    assert t < lo <= hi < t+1
    return t

def omega(n):
    return sum(n%p==0 and all(p%d for d in range(2,p))
               for p in range(2,n+1))

w = [omega(n) for n in range(210)]
b = {k:cap(k) for k in range(16,226)}
assert max(b.values()) == 3 and min(b.values()) == 2
good = [n for n in range(17,226) if all(w[n-k]<=b[k] for k in range(16,n))]
assert len(good)==94 and good[-1]==225
print(len(good),good[-1])
print(good)

