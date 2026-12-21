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
