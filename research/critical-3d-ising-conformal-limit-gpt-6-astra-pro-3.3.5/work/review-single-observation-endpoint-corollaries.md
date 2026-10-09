# Independent review of the batch 32 spectral endpoint corollaries

2026-10-09 UTC. Unit Ising 3.3.5. Reviewer: `/root/root_pair_review35`. Author of the reviewed short proofs: `/root`.

**Verdict: PASS.** I independently checked the complete frozen 83-LF note, B32.1--B32.6 and all unnumbered normalization, tail, Tonelli, remainder, dominated-convergence, fixed-rate and limitation statements. No mandatory mathematical or scope correction was found. This is one new nonauthor review of these report corollaries; it adds no new complete dev37 review vote. Dev39 has not been reviewed in this task. The original problem remains **OPEN**.

## 1. Exact frozen object and actual input scope

The complete short main and its complete freeze were displayed without truncation and read. Their independently checked identities are:

| Object | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `batch32-report-new-corollaries.md` | 4902 | 83 | `5424e80d8f3b35acad05247304bd2ba21af691b7c470bbb84084f3f92465b5f5` | `c70097eced30d1602107e7ff90aeafe650d4453d` |
| `batch32-report-new-corollaries-freeze.json` | 2328 | 58 | `7d5e46c58414e57b3fbdd2ecd7e1063c06b25ed766937fa83f5be08ca7e8c2b4` | `8d6bd71a72e9828524871a9ab400b7e3e5c5e7d0` |

The direct mathematical input is the explicit SB9 measure, SB10--SB11 and the original-law definitions SB1--SB6 in `batch37-single-observation-spectral-budget.md`, 14335 bytes / 197 LF, SHA256 `4b5f8ad9a24f70a47e7863adefd884053bbdeaf1e77c266ae5c256034bc56e2d`, Git blob `64db419d6a53b14454d1c6a2347e0e5f8c21e4f6`. I freshly read its LF 17--146 without truncation for this short review. The entire dev37 main/source/freeze and my earlier dev37 review/source had already been completely read in this same thread; their five exact identities were rechecked against the new corollary freeze. This is reused input and prior review history, with no additional dev37 vote.

The [source record](batch32-new-corollaries-review-source.json) binds those five objects and distinguishes the new and prior reading ranges. No old-source ancestry, new peer theorem or external mathematical paper was read for this task. The previously read repository guide remains in force, and `AGENTS2.md` was not read.

## 2. Input, source normalization and B32.1--B32.2

B32.1 copies the proved probability density exactly:

\[
h(\xi)=\frac{(1+\xi^2)[(\xi^2-3)^2+16]}{160\cosh(\pi\xi/2)},
\qquad r(\xi)=\frac{1+\xi^2}{2}.
\]

It is nonnegative, has total mass one, and every polynomial moment is finite. The derivative statement B32.2 is exactly SB10. The symbol `h` here denotes the auxiliary spectral density, and the note explicitly preserves the actual signal-plus-noise law. The ratio remains that of the original singleton tensor and its initial value, with the same full source variance `V` and prescribed rate `q`. The hypotheses `V>0`, fixed `q>0` and `F!=0` make that ratio defined. The omitted zero channels are not assigned a normalized ratio.

## 3. Positive exponential moments and zero Taylor radius

The numerator of `h` is a degree-six polynomial with positive leading coefficient. Therefore it is bounded below by a positive multiple of `|xi|^6` outside some finite interval. The inequality `cosh(pi xi/2)<=exp(pi |xi|/2)` gives precisely the lower tail used in the proof.

For every fixed `s>0`, multiplying this tail by `exp(s r(xi))` gives a positive constant times

\[
|\xi|^6\exp\{s\xi^2/2-\pi|\xi|/2\}
\]

as a lower bound. The positive quadratic term dominates the negative linear term; beyond a threshold depending on `s`, the exponent is at least `s xi^2/4`. Its tail integral diverges. This proves B32.4 for each positive `s`, with no uniform-in-`s` tail threshold needed.

If the formal Taylor power series in B32.3 had a positive radius, it would converge absolutely at some positive `s` within that radius. All terms of the absolute moment series are nonnegative. Tonelli therefore gives equality, allowing the value infinity, between that series and the positive exponential moment. B32.4 contradicts finiteness. Since a power-series radius is nonnegative, the radius is exactly zero.

An analytic extension around zero agreeing with `f` on a one-sided neighborhood would have the same derivatives, hence a convergent series with these same coefficients. It is consequently excluded. For each fixed positive `q`, the time derivatives are multiplied by `q^k`; the same Tonelli argument uses the positive parameter `s q`. Thus the asserted zero radius for `f(tq)` follows. All finite right derivatives still exist by B32.2.

## 4. Complete fixed-order remainder check

For every integer `n>=0` and real `x>=0`, the integral Taylor formula reads

\[
e^{-x}-\sum_{k=0}^{n}\frac{(-x)^k}{k!}
=\frac{(-1)^{n+1}x^{n+1}}{n!}
\int_0^1(1-v)^n e^{-vx}\,dv.
\]

The integral is nonnegative and at most `1/(n+1)`. Substitution of `x=u r(xi)` gives the exact sign in B32.5 and the upper bound `(u r)^(n+1)/(n+1)!`. The moment `m_(n+1)` is finite, so integrating this bound is legitimate. This proves the displayed inequality for every fixed `n` and every finite `u>=0`, including equality of both remainder bounds with zero when `u=0`.

The proof supplies a valid fixed-order remainder despite the zero convergence radius. No uniform control as the order increases is established or needed, and the note correctly forbids inferring convergence by sending `n` to infinity in this bound.

## 5. Exact large-strength leading term

The density `h` is continuous and has polynomial times exponential decay, so it is bounded on the whole real line. Its value at zero is exactly `25/160=5/32`. Factoring out `exp(-u/2)` and setting `y=sqrt(u) xi` yields

\[
\sqrt u\,e^{u/2}f(u)
=\int_{\mathbb R}e^{-y^2/2}h(y/\sqrt u)\,dy.
\]

At every fixed `y`, the integrand tends to `(5/32) exp(-y^2/2)`. The common integrable majorant is `||h||_infinity exp(-y^2/2)`. Dominated convergence therefore gives the strictly positive limit `(5/32)sqrt(2 pi)`, proving the exact asymptotic B32.6, including its constant and its power of `u`.

For the fixed original experiment and fixed `q>0`, substitution `u=tq` is valid and gives the same statement with `(tq)^(-1/2) exp(-tq/2)`. No source, rate or variance is recalibrated. The statement has no asserted joint `R,t,q` uniform remainder. The nonzero leading constant confirms exponential rate `1/2` in the strength variable `u`; it does not alter the previously proved SB11 bounds or complete monotonicity.

## 6. Acceptance boundary and execution

This vote accepts the two endpoint conclusions and the fully stated fixed-order remainder B32.5. The probability spectrum, existence of all derivatives, complete monotonicity and earlier singleton `Q4<=J` remain credited to dev37 and its earlier sources, and are not recounted as new results. The note does not pay the original interacting growing-observation relative budget, establish a positive non-Gaussian amplitude, or solve the conformal full scaling-limit problem.

This is a planned batch 32 report item and is outside batch 31. No publication or canonical write was performed. Only `batch32-new-corollaries-review.md` and `batch32-new-corollaries-review-source.json` were created. No frozen file, earlier review, canonical file, other unit or remote was changed. Every mathematical check was by hand. Python was used only as `uv run python` for text, JSON and exact byte/hash/LF metadata; no mathematical routine, enumeration, numerical or symbolic checker, simulation or old test was executed. Both completed reviewer artifacts are fully read back before their final identities are delivered.
