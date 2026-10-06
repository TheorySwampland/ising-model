# Independent review of the auxiliary DLR white-noise theorem

Reviewer: pure-power research agent, 2026-10-06. Reviewed the complete written draft of `work/dlr-score-white-noise.md` in the new 3.3.2 unit. This is an independent mathematical audit of the root agent's graph proof, in addition to the source agent's separate discrete Stein proof. The original spin normalization and conformal-limit objectives remain open.

## Verdict

The score white-noise theorem, its joint independence from every spin tangent, the quantitative mixed-moment estimate, and the first-order weak contact insertion all pass. No additional ergodicity, Gibbs mixing, spin scaling limit, or pure-power assumption is needed. The positivity of the score covariance mass is supplied separately by the finite conditional-chaos proof; it is not deduced from covariance nonnegativity alone.

## 1. Conditional cancellation has the required simultaneous quantifiers

In a labeled configuration \((x_1,\ldots,x_m)\), joining labels whenever their positions are equal or nearest neighbors is the correct graph. A repeated score at the same site lies in a nonsingleton component. If a label is isolated, no remaining score depends on its central spin. Different isolated centers are distinct and nonadjacent.

Condition on the complement of all isolated centers at once. Finite-set DLR then gives independent Bernoulli spins at those centers; each conditional mean \(m_x\) and each remaining score is measurable with respect to the complement. Hence

\[
\mathbb E[(\sigma_x-m_x)e^{iu\sigma_x}\mid\text{complement}]
=i(1-m_x^2)\sin u
\]

may be multiplied over the entire isolated set. This justifies a factor \(b_N|g(x/N)|\) per singleton against the inserted characteristic function. A sequential conditioning argument would require more care, but the simultaneous argument in the draft avoids that problem.

## 2. Component counting gives the displayed rate

For \(i\) singleton and \(q\) nonsingleton components, set \(r=m-i-2q\). At fixed \(m\), each connected component has one free anchor and only finitely many relative placements. Schwartz decay from one factor per component gives an \(O(N^3)\) anchor sum, uniformly for real \(N\ge1\). The remaining finitely shifted factors are bounded by fixed Schwartz seminorms. Therefore the absolute contribution is

\[
N^{-3m/2}N^{3(q+i)}b_N^i
=\epsilon_N^iN^{-3r/2}.
\]

Since \(r\ge0\), configurations containing a singleton or a component of at least three labels contribute \(O(\epsilon_N+N^{-3/2})\). This also controls all configurations when \(m\) is odd. The proof uses absolute summability, so there is no growing support truncation error or interchange left uncontrolled.

For \(m=2k\), the remaining graph has a unique perfect matching of two-label components. For a fixed matching, replacing the exclusion of adjacency between its different pairs by no exclusion gives the product of the random pair contractions \(B_N\) exactly. Every newly admitted configuration has at most \(k-1\) components and costs \(O(N^{-3})\). Ordered positions within each pair are counted correctly by the sum over \(v\in\{0,\pm e_1,\pm e_2,\pm e_3\}\); no factor two is missing.

## 3. The pair contraction self-averages without ergodicity

Each \(D_xD_{x+v}\) is a fixed bounded even observable. The established even-window theorem gives the covariance envelope \(C(1+|z|)^{-2}\), including overlapping windows after a constant enlargement. For fixed Schwartz weight \(F\),

\[
\operatorname{Var}\!\left(N^{-3}\sum_xF(x/N)(P_x-\mathbb EP_0)\right)
\le C_FN^{-2}.
\]

The near-displacement sum has \(O(N^3)\) inner convolution and \(O(N)\) kernel sum; the far-displacement contribution is bounded by \(N^{-2}\) times the product of the two \(O(N^3)\) lattice \(\ell^1\) norms. Thus both are \(O(N^4)\) before the \(N^{-6}\) normalization.

Replacing the fixed shifted test by its unshifted version costs \(O(N^{-1})\) deterministically. The Riemann sum has the same order. This gives

\[
\|B_N(f,h)-s_D\!\int fh\|_2=O(N^{-1}).
\]

The contractions are deterministically bounded. A telescoping product expansion therefore permits replacement of each contraction inside a fixed product and against a unit-modulus spin source at total \(L^1\) cost \(O(N^{-1})\). No independence of pair variables has been assumed.

Combining this estimate with the component count gives exactly the rate \(O(N^{-1}+\epsilon_N)\) in the draft's mixed moment formula.

## 4. Exponential bounds, entire sources, and distribution-space claims

The bipartite exponential estimate is valid for every real signed finite coefficient family. Conditional independence gives the centered range-two bound for each parity; Cauchy–Schwarz combines the two conditional bounds at \(2t\). This produces

\[
\mathbb E e^{t\sum a_xD_x}\le e^{t^2\sum a_x^2}.
\]

For Schwartz coefficients, truncation is legitimate, and the normalized lattice \(\ell^2\) sum has a common Schwartz seminorm bound. This proves uniform local boundedness of the entire source functions and uniform integrability of all finite mixed moments. Moment convergence plus a Cauchy estimate for the Taylor tails yields locally uniform entire convergence; it does not require an unjustified coefficientwise inequality from a moment-generating-function upper bound.

The same argument with a bounded spin phase gives convergence of the difference of joint and product characteristic functions. Along any already tight spin subsequence, the only possible joint finite-dimensional law is the independent product. The strong-\(\mathcal S'\) conclusion uses the previously audited strong-dual Schwartz-space Lévy and tightness framework of the unit, with the required common seminorm supplied here. No extra integer-scale extraction occurs.

For arbitrary complex finite spin source parameters, uniform exponential integrability and subsequential spin tightness justify the final normal-family/contradiction argument. The full family need not have a unique spin tangent for factorization relative to its own spin marginal.

## 5. First-order weak contact insertion remains nonzero

For the discrete derivative \(\partial_xF=[F(\sigma_x=+1)-F(\sigma_x=-1)]/2\),

\[
\mathbb E[D_xF]=\mathbb E[v_x\partial_xF]
\]

follows directly from the two Bernoulli values. For \(h\in C_b^2(\mathbb R^r)\), the finite difference of \(h(\boldsymbol X_N)\) equals

\[
b_N\sum_jg_j(x/N)\partial_jh(\boldsymbol X_N)
+O\!\left(b_N^2\sum_{j,k}|g_jg_k|(x/N)\|\nabla^2h\|_\infty\right)
\]

at either actual value of \(\sigma_x\). Summation with the contact normalization leaves a remainder \(O(b_N)\). The coefficient \(v_x-\kappa\) is a fixed even observable; its normalized weighted average has \(L^2\) norm \(O(N^{-1})\), so multiplying by a bounded derivative of \(h\) is valid without factorization. The Riemann-sum error is also \(O(N^{-1})\).

Consequently the vector weak insertion formula and its characteristic-function specialization have the stated signs, coefficient \(\kappa\), and errors. The variance of the contact-normalized insertion diverges like \(s_D\int f^2/(\kappa^2\epsilon_N^2)\), for every nonzero \(f\).

Leading white-noise independence and the surviving order-\(\epsilon_N\) contact relation concern different normalizations. The draft preserves this distinction and does not infer Gaussianity of a spin tangent, regular variation of \(b_N\), or a fixed lattice amplitude.
