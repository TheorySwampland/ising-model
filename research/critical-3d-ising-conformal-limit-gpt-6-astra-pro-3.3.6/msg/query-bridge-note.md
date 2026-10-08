# Query bridge handoff

Research date: 2026-10-09. Contributor: query_bridge. No remote commit was made.

## Main result

The complete proof is [query-bridge.md](../work/query-bridge.md), final first-batch SHA-256 a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca. Its [complete nonparticipant review](query-bridge-review.md) passed the finite theorem, constants, observation correction, and exact critical extension.

For a same nonnegative smearing, \(C=\mathbb EX^2\), \(P=(X+Y)/2\), and
\(f_\eta=2\mathbb E(P^2\mid\eta)/C\), the original plus-source allocation marginal has density \(f_\eta\) after integrating the four marks with their original product prior. The normalized fourth deficit remains
\(\delta=(3C^2-\mathbb EX^4)/(2C^2)\). Conditional Jensen gives

\[
\mathbb E f_\eta^2\le3-\delta,\qquad
D(f_\eta\mu\Vert\mu)\le\log(3-\delta)\le\log3,
\qquad
\mathbb E_A\sum_t(\alpha_t^A)^2\le\frac12\log(3-\delta).
\]

Thus the hidden-mark allocation experiment has a constant information budget, uniformly in source scale. The old logarithmic lower budget for revealed distant marks and connection certification cannot be transferred to it.

Finite full allocation observation gives the exact positive telescope
\(\delta=\mathbb E_A\sum_t\alpha_t^Ad_t\). The two-source shared predictor has its same-query overlap certificate, with nonconstant terminal soft densities retained. Its two coexistence self-bias budgets obey
\(\mathbb E_\cap\sum_t(\alpha_t^i)^2\le\log(231/4)+4[-\log(1-\delta)]\).
These ceilings do not give a positive overlap lower bound.

## Finite observation improvement

For \(b_v=\mathbb E(X\sigma_v)\), \(s_v=b_v^2/C\), the initial hidden-mark allocation query has exactly equal source biases \(s_v/2\) and gives
\(\delta\ge s_v^2\).
For two queried vertices set \(t=G(u,v)\), \(r=t^2\), and
\(\ell=t\,\operatorname{Cov}(X^2,\sigma_u\sigma_v)/C\). Then the exact two-bit certificate is

\[
\mathcal D_{\{u,v\}}=
\frac{s_u^2+s_v^2-2r s_us_v-\ell^2}{1-r^2}
\le\delta.
\]

The subtraction is the common even response. Lebowitz/GKS give \(0\le\ell\le2t\sqrt{s_us_v}\), hence, for \(r\le1/3\),

\[
\delta\ge\frac{1-3r}{1-r^2}(s_u^2+s_v^2).
\]

This is an actual finite two-query lower estimate in ordinary spin correlations. It does not license a many-vertex sum.

The exact finite symmetry decomposition is
\(\operatorname{Var}f=\delta+2\operatorname{Var}[(f+g)/2]\).
For the convention above, the mean conditional plus-color fourth deficit is
\(C^2(3\operatorname{Var}f+\delta)/4\).

## Infinite scope

The critical passage now proves exact source factorization without assuming that finite conditional independence commutes with conditioning an infinite allocation. For a finite outer free box and a fixed inner box, a monotone FK coupling bounds the discrepancy between the two source connection means by the actual root-to-inner-boundary probabilities. The finite-source product discrepancy is bounded by the sum of those two errors. These boundary events are local at fixed inner box. First pass the outer free-box limit, then let the inner box increase; the accepted colored-cluster nonpercolation sends the errors to zero. Conditional physical spin identities against allocation cylinders and the monotone class theorem identify \(h=fg\) on the complete infinite allocation.

Thus the full allocation scan gives the exact original critical deficit and the shared-predictor entropy has no leftover conditional term. The coordinator supplied this finite-box argument and the query-bridge contributor independently checked it before integration. The nonparticipant endpoint reviewer subsequently accepted the upgraded complete proof. Its requested domain clarification and obsolete equation reference were corrected before this freeze.

## Verification

Run:

    uv run --no-project python check/query-bridge-check.py

The check enumerates exact integer high-temperature spin weights at rational \(\tanh\beta\), then the exact two-replica allocation marginal. Six finite induced cubic cases passed: a singleton, six independent spins, an edge, a three-site path, a square, and an eight-site cube. Exact rational assertions check full allocation factorization, normalization, covariance telescoping, even-mode identities, conditional fourth-deficit factors, and all two-bit formulas. Floating entropy calculations agree with exact probability chains and the ceilings. These are development checks, not independent proof review and not critical-scale evidence.

Check script SHA-256: a1f892b6ed05f22fa0b591a757e7f93efedaf026f8fa4a2da4a3bfb6766d05b3.

Check output SHA-256: 329fc13b9cc2bc53fbb837aeed4384bc7573d70f3f545bee190d9c5a7089f8aa.

## Boundary and follow-up

The coordinator's separate [abstract block example](../work/soft-source-information-boundary.md) uses same-symmetry FKG soft sources to show why these information and moment bounds alone cannot prove \(\operatorname{Var}f\le K\delta\). It is not an actual pair-Ising-source counterexample.

The actual pair-Ising even-mode comparison remains open. A promising follow-up should exploit its induced-domain susceptibility structure, not just the bounded source likelihood or abstract positive association.

The requested frozen predecessor files and necessary proof dependencies were fetched at exactly 11f4cb071a9f4fc96087f31676fd34b64c152979 into scratch/source-query. The complete source ledger is in the proof. No predecessor or sibling unit file was modified.

