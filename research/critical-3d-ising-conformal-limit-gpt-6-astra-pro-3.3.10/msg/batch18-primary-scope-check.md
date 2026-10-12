# Batch 18 — targeted primary-source scope check

**Unit:** Ising 3.3.10.  **Read date:** 2026-10-12.

**Status:** bounded external literature intake, not a new theorem or an
independent certification of the papers' complete proofs. The purpose was to
test specific candidate inputs to the native odd-component capacity route.
The sources checked below do not supply that missing implication. This is
not a claim that the entire literature has been exhausted. Operative
mathematical adoption continues to rest on the repository's recorded
derivations; this intake does not replace them.

## 1. Exact sources and portions read

| Fixed primary source | Portion actually inspected | Applicable conclusion and limit |
| --- | --- | --- |
| R. Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), *The incipient infinite cluster of the FK-Ising model* | Introduction, Theorems 1.1–1.5; Section 2.1 definitions; Theorem 2.5, (2.8)–(2.10), and following paragraphs; Proposition 2.6; Theorem 3.1 statement (3.1)–(3.2). No full proof audit. | Theorem 3.1 gives fixed-local-event convergence as sourced endpoints diverge, in d >= 3. The paragraph after (2.10) explicitly states the loss of quantitative mixing in d = 3. Theorems 1.3–1.5 on susceptibility and nonintersection require d > 4. |
| U. T. Hansen and F. R. Klausen, [arXiv:2603.28520v2](https://arxiv.org/html/2603.28520v2), *The Supercritical Loop O(1) and Random Current Models: Uniqueness and Mixing* | Abstract and introduction, especially Theorems 1.1–1.2 and explanatory scope paragraphs. No full main-proof audit. | Theorem 1.1 requires d >= 2 and x > x_c. Theorem 1.2 requires d >= 2 and beta > beta_c. Their uniqueness and exponential ratio weak mixing statements are strictly supercritical; they cannot be specialized to beta = beta_c. |
| U. T. Hansen and F. R. Klausen, [arXiv:2607.07616v1](https://arxiv.org/html/2607.07616v1), *The End of the Double Random Current* | Abstract, Theorem 1.1, Corollary 1.2, surrounding introduction, Remark 2.9 and opening of Section 3. No full main-proof audit. | On transitive, one-ended, amenable graphs, Theorem 1.1 says that whenever the sourceless double current percolates, its infinite cluster is unique and one-ended. This is a conditional topological statement about an infinite double-current cluster. It supplies neither finite-scale mass nor capacity of a native sourced odd component. |
| H. Duminil-Copin and R. Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), *New lower bounds for the (near) critical Ising and phi^4 models' two-point functions* | Model definition; Theorems 1.3–1.8 and Remark 1.9; the displayed derivations of Theorems 1.5 and 1.8. No full proof audit of the main new correlation inequality. | Theorem 1.3 is a genuine original-model inequality in d >= 3. Theorem 1.5 proves eta <= 1/2 **if eta exists** in d = 3. Theorem 1.8 proves bubble divergence in d = 3,4; Remark 1.9 gives B_(16n)^2 >= c log n in d = 3. These do not establish a two-sided pure power law, strict eta < 1/2, or a Binder lower floor. |
| M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) | Appendix A.2, Proposition A.3 (A.10)–(A.13), local proof and Remarks A.4–A.5; adjacent Lemma A.1/Corollary A.2; paragraph after Theorem 6.4. No full-paper certification. | The visit formulas below concern sourced-plus-sourceless positive-support connectivity; this is the already operative input in the repository's native capacity route. |
| D. van Engelenburg, C. Garban, R. Panis and F. Severo, [arXiv:2510.23423v2](https://arxiv.org/abs/2510.23423v2), *One-arm exponents of the high-dimensional Ising model* | Abstract and revision comment only; the HTML was located but the main theorems and proofs were not audited. | The screened claims concern wired FK in d >= 4, full-space FK in high dimensions, and sourceless double currents in d >= 4. This screening identifies no d = 3 native sourced odd-component estimate. No stronger adoption is made. |

The 2026 Hansen–Klausen papers were included to check recent developments,
not because their titles alone establish relevance. Panis's author-hosted
[research list](https://www.unige.ch/~panisr/research.html) was used only for
discovery; the scope decisions above use the fixed primary papers.

## 2. The precise native implication still unpaid

Write S for the native odd-edge component of one sourced current under the
actual source-pair mixture. It is distinct from both its Bernoulli-augmented
FK cluster and the positive-support component C obtained after adding an
independent sourceless current.

For C, Proposition A.3 gives, with sources a,b,

\[
 G(a,b)\,\mathbb P^{ab,\varnothing}(z\in C_a)
 =G(a,z)G(z,b),
\]

and a two-visit upper bound by two ordered products of three two-point
functions. The inclusion S subset C gives native upper estimates, without
the occupation lower bound needed by the route.

Under the **additional** two-sided hypothesis
\(G(z,z')\asymp(1+|z-z'|)^{-p}\), with \(1<p<3/2\), the targeted
sufficient input would be a
native-measurable probability measure \(\nu_S\), supported on
\(S\cap D_N\) in a source-scale region, on an event \(E_N\) with
\(\mathbb P(E_N)\ge c>0\), such that

\[
 \mathbb E_{\mathrm{native}}\!\left[
  \mathbf1_{E_N}\sum_{z,z'}\nu_S(z)G(z,z')\nu_S(z')
 \right]\le C N^{-p}.
\]

Together with the already recorded capacity comparison, this would give
the required capacity scale \(N^p\). None of the inspected statements
provides this energy estimate or the adequate native source-region event.
In particular, fixed-local-event IIC convergence cannot be used as a
uniform estimate for an event whose observation window grows with N.
The supercritical mixing and conditional one-endedness theorems do not
remove that missing quantitative step.

## 3. Research consequence

This lookup leaves the previously identified native spreading/capacity gap
unchanged. It supports retaining the sourced-plus-vacuum visit formulas at
their exact law and scope. It supplies no new proof of a positive critical
three-dimensional Binder floor, non-Gaussian scaling limit, or conformal
covariance. No result concerning numerical exponents, continuum phi^4,
or a different dimensional or temperature regime has been substituted for
the original nearest-neighbour critical Ising target.
