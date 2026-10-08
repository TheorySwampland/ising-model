# Batch 003 handoff: cluster zero bias and Gaussian cancellation

Unit Ising 3.3.7. Research date: 2026-10-08 UTC. Baseline commit: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. Author: zero_spectrum. No remote mutation or commit was performed by this contributor.

## Retained result

The [full proof](../work/cluster-stein.md) constructs the ordinary Edwards–Sokal cluster zero-bias experiment for the original nonnegative spin source. Its ordered source law has weights \(a_i a_jG(i,j)\), its FK background is tilted by \(S_2\), and its selected cluster has conditional weight \(W_C^2/S_2\). Uniform interpolation of that cluster sign has the same scalar zero-bias law as the unit's retained single-spin heat-bath construction.

The endpoint laws differ. Writing \(B=\sum_i a_i^3(Ga)_i\),
\[
E_{\nu_{\rm FK}}Y^2-E_{\nu_{\rm HB}}Y^2
=\frac23(ES_4-B)\ge0.
\]
This is proved directly, including the distinction between the two configuration densities. It is not a full stochastic-order assertion.

The attempted universal improvement \(D\ge ES_4\) is rejected by a rigorous finite-model sequence, and the rejection covers **every** constant lower bound \(D\ge cES_4\), \(c>0\). For complete graphs with pair coupling
\[
J_n=(1-n^{-\alpha})/n,\qquad 1/3<\alpha<1/2,
\]
the original normalized magnetization is Gaussian in the limit, whereas
\[
ES_4\to3,\qquad \operatorname{Var}S_2\to2,\qquad
D=2ES_4-3\operatorname{Var}S_2\to0.
\]
Thus the universal coefficient \(2/3\) in the known variance inequality is sharp.

The selected cluster is the giant with probability tending to one under the marked source law. Its normalized radius tends to \(\chi_3\). The other colored contribution vanishes, and
\[
U\chi_3=N(0,1),\qquad U\sim{\rm Unif}[-1,1]
\]
independently, by an explicit density integration. The FK endpoint limit is \(x^2\varphi(x)\,dx\); the heat-bath endpoint limit is \(\varphi(x)\,dx\), using the proved batch-002 \(W_2\) equivalence and \(\max_i a_i\to0\). Their endpoint \(W_2\) distance has liminf at least \(\sqrt3-1\), although their interpolated zero-bias laws agree exactly at every finite size.

## Proof inputs and division of work

The root proposed checking the near-critical Curie–Weiss window after the initial small-graph tests did not settle the stronger variance candidate. The root then independently proved its Gaussian all-moment limit and leading normalized deficit in [mean-field-cancellation.md](../work/mean-field-cancellation.md). The contributor checked the precise majority-graph ER parameters, original giant theorem, uniform conditional application, Palm limit and radius mechanism.

The only random-graph import is Ding–Kim–Lubetzky–Peres, [arXiv:0906.1839v2](https://arxiv.org/pdf/0906.1839), Theorem 1 and its Section 6 reduction. Its assumptions \(\epsilon^3N\to\infty\) and \(\epsilon=o(N^{-1/4})\) both hold uniformly when the magnetization lies between two fixed positive multiples of its standard deviation. The majority component is \(2\epsilon N(1+o_{\mathbb P}(1))\sim |M_n|\). The size statement is derived by two Chebyshev calculations in the theorem's contiguous model and transferred only as a high-probability statement.

No ER moment theorem or residual-component estimate is assumed. The elementary inequality
\[
S_2^k\le E(Y^{2k}\mid\omega)
\]
and the original Gaussian moments pay for uniform integrability. Matching the mean squared mass then forces all other normalized squared and fourth cluster masses to vanish. Root and contributor independently identified this moment shortcut.

The contributor independently reviewed the root's binomial proof. The [review](mean-field-cancellation-review.md) passed the global central-region error estimate, outer tails, mesh error \(n^{(1-5\alpha)/2}\), moment coefficients and variance normalization. Reviewed root-file SHA256:
f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4.

## Peer comparison and failure record

- Ising 3.3.6 already proves the conditional fourth-moment correction and common variance cost for its colored two-replica FK construction. Those identities are credited. Its stronger variance and entropy ceilings use projection of the average of two independent squared fields, and **cannot** be imported into ordinary one-replica FK. Our \(\operatorname{Var}S_2\to2\) makes that distinction concrete. Equal source-mark marginals do not identify the records.
- Ising 3.3.9 already retains raw conditional fourth-moment variance subtraction and shows that nontrivial boundary reweighting can coexist with Gaussianity. Its actual conditional-response proof was checked for this comparison.
- Ising 3.3.5 already uses a near-critical complete-graph Gaussian limit to study native/current component masses. Its exact model and Section 4 Gaussian proof were checked. Those masses and their exponential source law are different from ordinary FK mass. Its whole-time process regime \(n\delta^3\to\infty\) is disjoint from the present \(\alpha>1/3\) cancellation window. The shared Gaussian method is credited.
- The early candidate \(D\ge ES_4\) was not promoted on the basis of successful small-graph checks. The complete-graph proof now decisively rejects it, as well as any graph-uniform positive comparison coefficient.

No peer file was modified. Exact pinned paths and blob hashes are retained in the full manuscript. No literature-wide priority claim is made.

## Exact checks and current freeze

The [checker](../check/cluster_stein.py), run once after creation through the unit's preferred Python invocation, passed on an edge, a three-site path, a square and a cube, all induced cubic graphs. It separately enumerates 284 spin atoms and 4118 FK atoms. It checks all pair correlations, source normalization, conditional fourth moments, zero-bias even moments \(0,2,4,6\), the elementary \(ES_4\ge B\) inequality, and the explicit two-site endpoint laws. The [result](../check/cluster_stein.json) uses exact integer and rational arithmetic. It supplies no numerical scaling argument.

Current submitted hashes:

- work/cluster-stein.md: 740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a.
- check/cluster_stein.py: fd3e9c30dbda0361588ee15ef8dee29bb6ef184abb43f6c5f290404856f21607.
- check/cluster_stein.json: 80a4870f69144b2860ad26eeded1865be3b051036c6c16c427a50dd8be2a5958.
- msg/mean-field-cancellation-review.md: 34c424ac1fda5d877b8437ddf48d0ba37d4c6417a92adf29ee6c92609c1a9f85.

The root completed the full [independent review](cluster-stein-review.md) of the main cluster proof with result **PASS**, at the unchanged manuscript hash 740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a. The author updated only this handoff's review status afterward.

## Boundary of the conclusion

The finite interfaces and fixed-source construction refer to the actual original Ising measure. The cancellation counterexample concerns a different graph sequence. It rules out the proposed universal shortcut, while leaving a genuinely spatial compensation inequality for the original cubic model open. No non-Gaussian conformal limit, pure-power normalization, whole-grid uniqueness, or Möbius covariance is claimed.
