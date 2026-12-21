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
