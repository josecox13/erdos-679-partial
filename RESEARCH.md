# Research log, 2026-12-21

Partial only. See README.md for quantifiers, proof and the distinction between fixed and arbitrary cutoffs. The second question (additive O(1)) was already refuted by DottedCalculator. No claim of priority for the sieve technique. No complete solution located.

* https://erdosproblemaday.com/ and https://github.com/teorth/erdosproblems — status check
* https://erdosproblems.ai/problems/679 — wording and discussion
* https://arxiv.org/abs/2604.15042 — Lau, logarithmic upper bound and conditional obstruction
* https://www.erdosproblemaday.com/report/679 — finite interval cover

The primorial method stalls for fixed c>1 as t/g(Q_t) tends to one. Any finite set of primes can be neutralized by taking n divisible by their product once K is large enough. A simple lower tail for the total hits fails at mean R/2 since the allowed total is twice the mean. Instead use the upper tail of individual occupancies. For mean aR, 0<a<1, the leading cost in the exponent is a + log(1/a) − 1 + a, minimized at a=1/2.

Next test whether a multiscale sieve can condition on earlier blocks without exhausting the CRT modulus budget. Current proof bounds the exceptional set but cannot force it empty. The loss is fundamental to this calculation since m is smaller than log X.

GPT-6 Codex coordinated and developed the argument, with GPT-6 agents for literature, sieve theory and adversarial review. The reviewer checked both arguments and suggested Poisson splitting. No independent human verification reported. JS trial division gave 94 and 225. verify.py uses rigorous rational intervals instead of floating point. No contact information in public files.

Python 3.14 rational checks and an independent integer interval implementation in JavaScript confirmed 94 and 225. The periodic extension and sparsity estimate are submitted for external assessment, including novelty.
2026-12-21. Submitted commit a500630e3ad3d1ff7c258492a6d8072ce0e4f2a7 as partial. Receipt 34e67q confirmed by the tracker. External verdict pending. Check https://erdosproblemaday.com/submission/34e67q after publication.

# Research log, 2026-12-23

Referee verdict on 34e67q (2026-12-22, one Claude Sonnet 5.5 seat, not community acceptance): PARTIAL. The finite exclusion and the sparsity theorem held up. Gap noted: no check that larger cutoffs K are covered. The 94-element list already appears in the site's /report/679. Problem page still lists 679 as open.

Response: "Large cutoffs" in README.md. One primorial period certifies all 16≤K≤P_t at once when t>c g(2P_t). cutoffs.py checks this with mpmath interval arithmetic: c=1.1 for K up to 10^86612, c=1.2 up to 10^478, c=1.05 beyond 10^1736020. The covered range has log log K_0(c)=1/(c−1)+O(1), so arbitrary K remains open, as expected from the stall noted above.

Context: Lau (arXiv 2604.15042 v3, Section 7) states a conditional negative answer for small ε under a short-interval conjecture on integers with ω(m)≥C_0 log₂m/log₃m. Our sparsity theorem is an unconditional almost-all analogue. Not yet checked against the full paper text.

Claude Opus 5.6 (Claude Code) did the referee follow-up, the cutoff certificate and cutoffs.py. No independent human verification.
2026-12-23. Submitted the large-cutoff follow-up (commit 863ff9c) as partial, signed as before with publication consent. Receipt 6ktbmu. Verdict pending at https://erdosproblemaday.com/submission/6ktbmu. Listing on mathmining.xyz is automatic from erdosproblemaday.com verdicts.

Barrier (same day): barrier.py computes T(c)={t: t≥c g(P_t)} completely (exact intervals to 4·10^6, Dusart bounds beyond) and Y(c). For K>Y(c), n≡0 mod any primorial defeats every covering-congruence argument, while the primorial argument with t*=max T(c) settles K≤Y−P_t*+1. For c=1.1 the threshold lies between 10^86638.34 and 10^86639.43. Next: the problem beyond Y(c) needs large prime factors of n−k, i.e. short-interval information of Lau's Conjecture 8 type.
2026-12-23. Submitted the barrier result (commit 9f5a4e4) as partial. Receipt 4d63ye, verdict pending at https://erdosproblemaday.com/submission/4d63ye.

Section 7 of Lau, read in full on 2026-12-23. Theorem 7.3 takes Conjecture 8 at x=n−H, sets k=n−m≤H+(log n)^d and needs 1+δ<C_0/d. The problem is Lau's Conjecture 4, which includes an Ω part. The paper gives no evidence for Conjecture 8 beyond the Cramér analogy. Our own calibration uses a Poisson model, P(ω(m)≥r)≈e^{−L₂}L₂^r/r! with r=C_0L₂/L₃, so a window of length (log x)^d has expected count E=(log x)^{d−1+o(1)}, where the o(1) is ≈C_0(L₄+1−log C_0)/L₃. About x/log x disjoint windows must all be hit, which needs E≫log x. Hence heuristically d=1 fails (numerically E/log x<0.1 for log x up to 10^48, C_0=3) while d=2 holds for every C_0. So the conjecture is presumably true with d=2 and any C_0, which would give a negative answer for every c, and false with d=1. Our almost-all theorem is the d=1 statement outside a sparse set, which is consistent with this.

Why the sieve transfer cannot reach "every n": it uses information modulo products of primes at most X, with errors of order 1/X per term. With m labels and R hits each the modulus budget needs mR log y≤0.05 log X, so m<log X. Showing zero exceptions needs windows of length about (log x)^2 with E≫log x, which is beyond that budget. This is the same obstruction as for Cramér-type statements about every interval. Witness scales: in the Poisson model a witness k for n has log k≈(log log n)^a with 1<a<c/(c−1), so witnesses are tiny compared with n and the problem is a statement about all short intervals.

Verdicts (2026-12-23, one Claude Sonnet 5.6 referee seat each, not community acceptance): 4d63ye VERIFIED as a partial result, with t* and both endpoints recomputed independently; it closes the gap noted on 34e67q for every cutoff up to the stated bound. 6ktbmu VERIFIED, superseded by 4d63ye. Part (b) limits only arguments based on divisibility by a fixed finite set of primes, not other methods. The review did not check the Dusart bounds used beyond 4·10^6. #679 stays open.

# Research log, 2026-12-24

Tail step of barrier.py re-derived, since the 4d63ye review did not check it. Dusart (Math. Comp. 68, 1999) gives π(x) ≤ (x/ln x)(1 + 1/ln x + 2.51/ln²x) for x ≥ 355991 and |θ(x) − x| < 0.2x/ln²x for x ≥ 3594641. With p = p_t and L = ln p, these give θ ≥ p(1 − 0.2/L²) and ln θ ≤ L + 0.2/L², hence t/g(P_t) = π(p)·ln θ/θ ≤ (1 + 1/L + 2.51/L²)(1 + 0.2/L³)/(1 − 0.2/L²). Every factor decreases in L, and the bound is about 1.078 at L = ln 3594641, below c = 1.1. The exact interval check runs to 4·10^6 > 3594641, so the two ranges overlap and T(c) is complete for c = 1.1 and 1.2. Claude Opus 5.5 (Claude Code); no independent human verification.
