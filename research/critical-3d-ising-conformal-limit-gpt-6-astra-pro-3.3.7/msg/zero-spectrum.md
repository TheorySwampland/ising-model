# Zero-spectrum handoff

Agent: `zero_spectrum`. Date: 2026-10-08. Scope obeyed: only Ising 3.3.7 files written, peer units read-only at snapshot `c9944366f9ac6b5638989af62821d8ec0cfbe0e9`; no remote mutation or commit.

## Result

The complete proof is in [the research note](../work/zero-spectrum.md). For an actual symmetric variance-one Lee–Yang law admitting the canonical product there, with \(D=3-\mathbb EX^4\),
\[
\frac{\Gamma(1/4)24^{1/4}}{2\sqrt{2\pi}}D^{-1/4}
\le\mathbb Ee^{X^2/2}
\le\frac32\,3^{1/4}D^{-1/4}.
\]
At \(D=0\) the law is standard Gaussian and the middle term is infinite. The key new elementary envelope, writing \(Q=D/3\), is
\[
e^{-Qt^4/8}\le e^{-t^2/2}M_X(t)
\le(1+\sqrt Q\,t^2/2)e^{-\sqrt Q\,t^2/2}.
\]
It follows by monotonicity of \((u-\log(1+u))/u^2\). The lower constant is attained asymptotically by independent-spin sums; the upper constant is attained in the actual Lee–Yang probability class by an explicit Gaussian density times a nonnegative quadratic. An Ising realization of the upper extremizer is not claimed.

## Assessment

This gives a usable original-measure rank-one partition ratio certificate, but proves that its uniform boundedness is quantitatively equivalent to the existing fourth-cumulant bottleneck. Camia–Jiang–Newman 2111.05146 already study exactly this critical quadratic perturbation and have the same lower constant and a larger upper constant; the refinement is the sharp upper product envelope/constant and the crossover, not a new critical Ising mechanism.

The added finite-source crossover, for \(0\le s\le1\), is
\[
\mathbb Ee^{sX^2/2}\asymp(1-s+s\sqrt D)^{-1/2}
\]
with explicit universal constants and stronger two-sided integral envelopes in equations (14)–(16). It is valid through \(D=2\); the \(D=0\) Gaussian case is stated separately. Different actual Lee–Yang families attain the two rescaled envelopes, so a unique universal crossover function is not claimed.

The first independent candidate (compact zero spectral measure, Stieltjes transform, Gaussian mass escape) was found to be already developed in Ising 3.3.2. The boundary oscillation toy candidate was stopped after comparing the stronger baseline finite-cell proof. Both failures are retained in the note so another batch need not rediscover them.

## Review

Independent review by `information_flow` approved the monotone quotient inequality, Gaussian integral constants, upper-extremizing density and its scope, lower-constant sharpness domination, crossover, and original/modified-model distinction. The review is retained in [the information-flow message](information-flow.md). Two wording issues were corrected before approval: the required symmetry was made explicit, and the lower inequality in (6) was correctly named as the one yielding the upper envelope. A final domain clarification restricts a general positive probe to sufficiently small mesh, where its sampled source is nonzero; this avoids division by zero for a compact bump missed by a coarse lattice. No critical-model estimate was promoted to a theorem.

## Next condition

Reopen the route only with a concrete way to bound
\(\mathbb E_{\mu_{\beta_c}^{\mathrm f}}\exp[S_a(f)^2/(2\mathbb ES_a(f)^2)]\)
uniformly for one fixed positive probe, or with a new original-geometry estimate that implies it. No such bound has been proved here. Lee–Yang alone does not provide the trace stability required by the team's boundary route.
