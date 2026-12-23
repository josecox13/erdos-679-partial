# A sparsity bound for Erdős problem 679

José Bernabeu Navarrete · Partial result · AI roles in RESEARCH.md

Put g(k)=log k/log log k with natural logarithms. For fixed c>1 and
integer K≥16 call n>K admissible if ω(n−k)<c g(k) for every integer
K≤k<n, where ω counts distinct prime factors. Does each c admit some K
with infinitely many admissible n? Raising the cutoff to 16 is harmless.

## Fixed cutoff

For K=16 and c=1.1 the last admissible n is 225. For n≥226 choose
k=16+((n−16) mod 210). Then n−k is a positive multiple of 210,
so ω(n−k)≥4>1.1g(225)≥1.1g(k) by monotonicity above exp(e).
At n=225, shifts 16 through 19 give 209,208,207,206 with two distinct
prime divisors each, and 1.1g(16)>2. For k≥20 we have 1.1g(k)>3
and n−k<210. Run python verify.py for rational interval checks and
the count of 94 admissible n up to 225 from the earlier finite scan.
The periodic argument removes the upper endpoint of that scan.

## Large cutoffs

Let P_t be the product of the first t primes. If t>c g(2P_t), then for
every integer K with 16≤K≤P_t every admissible n is below K+P_t.
Indeed for n≥K+P_t put k=K+((n−K) mod P_t). Then K≤k<K+P_t≤n,
P_t divides n−k>0, so ω(n−k)≥t>c g(2P_t)>c g(k), since g increases
above exp(e). Run python cutoffs.py (mpmath intervals) for

    c=1.2,  t=189,    P_t > 10^478
    c=1.1,  t=17977,  P_t > 10^86612
    c=1.05, t=283146, P_t > 10^1736020   (python cutoffs.py --long)

So for c=1.1 an infinite admissible family needs K>10^86612.
In general t/g(2P_t)=1+1/log p_t+O(1/log² p_t) by the prime number
theorem, so the condition holds up to log p_t=1/(c−1)+O(1). The range
of certified cutoffs is K≤K_0(c) with log log K_0(c)=1/(c−1)+O(1) as
c→1+. Beyond that, primorials alone cannot reach the threshold.

## Sharpness for congruence arguments

Let T(c) be the set of t≥3 with t≥c g(P_t), let t*=max T(c) and
let Y(c) solve c g(Y)=t*. Run python barrier.py (mpmath intervals,
primes up to 4·10^6, Dusart's 1999 explicit bounds on π and θ beyond).

    c=1.2:  t*=192,    log10 P_t* = 488.0663,  log10 Y = 488.1186
    c=1.1:  t*=17982,  log10 P_t* = 86639.3836, log10 Y = 86639.4213

(a) If 16≤K and K+P_t*−1≤Y, every admissible n is below K+P_t*.
This is the argument above with t=t*. It covers K up to 10^487.17
for c=1.2 and up to 10^86638.34 for c=1.1, improving the previous
section.

(b) If K>Y then ω(k)<c g(k) for every k≥K. Indeed, if ω(k)=t≥c g(k),
then k≥P_t gives t≥c g(P_t), so t∈T(c) and c g(k)≤t*, hence k≤Y.
For t≤2 the inequality t≥c g(16)>2 already fails. Consequently, for
every finite set S of primes and every n≡0 mod ∏S,

    #{p∈S : p | n−k} = #{p∈S : p | k} ≤ ω(k) < c g(k)   (all k≥K).

So no covering-congruence argument can prove finiteness for K>Y. Any
such proof must use prime factors of n−k outside every fixed finite
set, in particular primes above y whenever P(y) divides n.

So the limit of congruence methods lies in the window (Y−P_t*, Y],
whose endpoints differ by a factor below 13 for both values of c.
The same reasoning gives log log Y(c)=1/(c−1)+O(1) in general.

## All fixed cutoffs

Let X tend to infinity through integers, L=log log X and R=cL/log L.
For each fixed δ>0 the number of admissible n in (X,2X] is at most

    X exp(−(log X) exp(−(log 2 + δ) R)).

Put log y=L exp(R/2), H=floor(log X/(1000 R log y)),
I=[H/2,H] ∩ ℤ and m=|I|. Then log H=L−R/2−log(1000RL)+o(1).
Eventually I lies above K and c g(k)≤R there. A prime H<p≤y hits
label k in I when p divides n−k. Each such prime hits at most one
label. Admissibility requires at most R hits per label, an event E.

### Independent model

Independently for each prime in range, give each label probability
1/p and no hit probability 1−m/p. Mertens' prime reciprocal theorem gives

    λ = Σ 1/p = log log y − log log H + o(1) = R/2 + o(1).

The total S of hits has mean μ=mλ. The Bernoulli Chernoff inequality
gives P(S<m(λ−1))≤exp(−m/(2λ)). Given S=s the labels are s independent
uniform draws, since this holds even given the hitting primes.
Let f(s) be the probability these draws respect all caps. It decreases
weakly by coupling. For T Poisson with mean m(λ−2), Chebyshev gives
P(T≤s)≥1/2 for s≥m(λ−1) eventually, since λ/m tends to zero. Hence

    f(s) ≤ 2 E[f(T)] = 2 (1−q)^m,
    q = P(Poisson(λ−2)>R).

Indeed splitting T uniformly gives independent Poisson counts by
factorization of the joint generating function. Taking just the mass
at j=floor(R)+1 and applying Stirling gives

    log q ≥ −(λ−2)+j log(λ−2)−log(j!)
          = −(log 2−1/2+o(1))R.

Thus the model probability is at most exp(−m/(2λ))+2 exp(−mq).

### Transfer to uniform integer n in (X,2X]

Sum over all allowed exact patterns of j≤mR labelled hitting primes.
Require these hits and exclude hits at all remaining primes by upper
Bonferroni truncation to even order d=2 ceil(10mR). Expand each extra
hit as a sum over labels. For each term the Chinese remainder theorem
gives one residue class modulo the product of its distinct primes.
Its probability differs from the model by at most 1/X. There are at most

    Σ_{j≤mR} Σ_{i=0}^d (ym)^(j+i) ≤ (2yH)^(22mR)

terms eventually. Since m≤H and log H=o(log y), their total normalized
error is ≤X^(−0.95).

In the model the difference between the upper truncation and the exact
probability is bounded by the term of order d by lower truncation at d−1.
For each pattern the extra primes contribute at most μ^d/d! times the
prescribed hit probability by independence and the elementary symmetric
sum bound. Summing prescribed hit probabilities without exclusions costs
at most Σ μ^j/j!≤exp(μ) by the same bound. Thus this error is at most
exp(μ)(eμ/d)^d≤exp(−mR) eventually.

Finally m=(log X) exp(−(1/2+o(1))R). Substitution into the four bounds
and absorption of constants into δ proves the claim. The upper bound
still tends to infinity, leaving the existence question open.

### Remark: Lau's hypothesis holds almost everywhere

Lau (arXiv 2604.15042, §7) derives a negative answer for small ε from a
short-interval hypothesis: every interval (x−(log x)^d, x] with x large
meets A={m : ω(m)≥C_0 log₂m/log₃m}, for some C_0>d≥1. The proof above
gives this for almost every x. If n in (X,2X] is not counted there, some
label k in [H/2,H] receives more than R hits, so m=n−k lies in
(n−log n, n) and ω(m)>R=(c+o(1)) log₂m/log₃m. Hence for every fixed
C_0 and d=1, the n in (X,2X] for which (n−log n, n) misses A number
at most X exp(−(log X)^{1−o(1)}). The window can even be shortened to
length (log X)^{1−o(1)}. Upgrading "almost every" to "every" is
exactly the missing step, and the barrier above shows that congruence
arguments cannot supply it.

### Remark: the Ω condition gives no local help

Erdős's formulation (Lau's Conjecture 4) asks for n with both
ω(n−k)≤(1+ε)g(k) and Ω(n−k)≤(1+ε)log k/log 2 for all k_0≤k<n.
A refutation may use either inequality. All results above use only ω.
For Ω the congruence barrier holds for every cutoff. If n is divisible
by p^J for each p in a finite set S and k<2^J, then the S-part of n−k
has v_p(n−k)=v_p(k) for p in S, so Ω_S(n−k)=Ω_S(k)≤log k/log 2.
