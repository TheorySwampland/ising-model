# Independent review of the positive-root scalar Herglotz budget

Adopted in Ising 3.3.3, batch 44. Root read this complete 187-LF review and the full 237-LF author, and separately proved the reviewer sharpening RHR9 in the [coordinating audit](review-fixed-odd-and-positive-root-chain.md). The original review below is unchanged. [Exact source records](../input/fixed-odd/positive-root-source-identities.json) retain the actual primary reading scope.

Review by the old-unit audit branch, Ising 3.3.3, 2026-10-08. The reviewer did not author the candidate and did not participate in its analytic proof. Earlier discussion identified the failure to infer a labelled source-clearing inequality from generic scalar moment comparisons; that discussion is not a proof input. This review independently reconstructs every step of RH1–RH21? and directly verifies the needed primary-source statements. No author, peer, or repository file was modified.

**Verdict:** no mathematical revision is required for RH4/RH5 under the stated finite zero-field ferromagnetic pair-Ising hypotheses and nonnegative scalar sources. The free-volume and summable-source passages are legitimate in the order stated. The result does not prove the labelled inequality RH21?, signed-source bounds, Gaussian-Hermite tensor summability, a full posterior tail, a positive critical fourth amplitude, or the original scaling/conformal target. Section RHR10 records a further scalar consequence of the reviewed proof, separately attributed to this review.

## RHR1. Frozen object and direct reading scope

The complete 237-LF candidate read and checked is:

- Path: audit-native/root-wick-defect-probe/positive-root-herglotz-budget.md.
- Bytes: 13,671.
- SHA-256: ec7549d44e374272742bccef0158b6083579bd9887ffa4966590d3c3dddbf995.
- Git blob: b2109a85ad0e3a79db497b4c640bbb700be96e23.
- All seven sections were read. The stated length and both hashes were recomputed from current saved bytes; there are no literal control characters other than tabs/newlines.

Primary sources were opened directly during this review:

| Source | Precisely used/read |
|---|---|
| Fröhlich–Rodriguez, arXiv:1205.6643v1, https://arxiv.org/html/1205.6643v1 | Section 2 finite pair-interaction setup, complete Theorem 1 and (2.1)–(2.4), plus adjacent Hurwitz discussion. The tool source is turn330view0. Only multivariate finite-volume zero-freeness is imported. |
| Newman, CMP 41 (1975), 1–9, https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf | Section 2 Proposition 2 and its argument, Theorem 5 and its coefficient argument, and the Section 3 distinction between scalar theorems and polarized conjectures. PDF printed pages 2–3 contain the main imported statements; the direct text sources are turn330view1/turn332view0, with pages additionally requested as turn333view0/turn333view1. |
| Classical scalar Herglotz representation | Used exactly in the form printed as RH12. Its application, symmetry, measure support, atom normalization, and local convergence are reconstructed below, without assuming an unstated stronger representation. |

This review does not newly adopt the withdrawn ADC higher-moment route, any labelled cumulant conjecture, or a thermodynamic-limit theorem from either primary paper. No numerical calibration is used as evidence for an inequality.

## RHR2. Model, signs, and coefficient normalization

The finite law is invariant under global spin flip. Both \(X=\sum a_x\sigma_x\) and \(H=\sum w_x\sigma_x\) are odd and bounded, with nonnegative coefficients. Thus \(M(z)=E e^{zH}\) is an even entire function, \(N_X(z)=E[Xe^{zH}]\) is odd entire, and \(M(0)=1\).

For \(c=E[XH]\), \(V=E[H^2]\), and \(d=3cV-E[XH^3]\), division at zero gives
\[
 \frac{N_X(z)}{M(z)}
 =cz+\left(\frac{E[XH^3]}6-\frac{cV}2\right)z^3+O(z^5)
 =cz-\frac d6z^3+O(z^5). \tag{RHR1}
\]
Neither positivity of \(d\) nor the conclusion is assumed in this expansion; \(d\ge0\) follows from the representation. The two sources may overlap, including the same physical spin at all occurrences. If \(H=0\) or \(X=0\), the theorem is a direct zero identity and no pole argument is needed.

The coefficient of \(z^{2m-1}\) in \(czM-N_X\) is
\[
 \frac{c\,E H^{2m-2}}{(2m-2)!}
 -\frac{E[XH^{2m-1}]}{(2m-1)!}
 =\frac{J_m}{(2m-1)!}. \tag{RHR2}
\]
This is a rooted defect with actual spectator moment in its definition, as distinct from an unrooted full Wick defect.

## RHR3. Right-half-plane positivity is justified before division

Temporarily take every \(w_x>0\), including sites that carry no root weight. For \(\operatorname{Re}z>0\), all fields \(zw_x\) have positive real part, so \(M(z)\ne0\). Adding \(u\sigma_x\) retains this property for \(\operatorname{Re}u>0\).

In the exact two-term decomposition
\[
 M_x(z,u)=A_x(z)e^u+B_x(z)e^{-u},
\]
\(A_x\) is nonzero throughout the right half-plane. Indeed \(e^{-r}M_x(z,r)\) is nonvanishing there for every real \(r>0\) and converges locally uniformly as \(r\to\infty\) to \(A_x(z)\). Hurwitz applies on the connected half-plane. Its possible identically-zero alternative is excluded by \(A_x(r)>0\) for positive real \(r\), which follows from the finite positive Boltzmann weights.

Writing \(q=B_x/A_x\), a value \(|q|>1\) would give \(u\) with \(e^{2u}=-q\) and \(\operatorname{Re}u=\frac12\log|q|>0\), contradicting zero-freeness. Consequently \(|q|\le1\). Also \(q\ne-1\), since \(M=A_x(1+q)\ne0\). Hence
\[
 \operatorname{Re}\frac{1-q}{1+q}
 =\frac{1-|q|^2}{|1+q|^2}\ge0. \tag{RHR3}
\]
This proves the individual spin statement. A nonnegative linear combination yields \(\operatorname{Re}m_X(z)\ge0\). A signed combination would not preserve this inference.

Reality and spin flip imply \(m_X(\bar z)=\overline{m_X(z)}\) and \(m_X(-z)=-m_X(z)\). These are meromorphic identities. At a regular point \(z=it\), they imply \(m_X(it)\) is purely imaginary. All zeros of \(M\) lie on the imaginary axis: the positive half-plane follows from Lee–Yang and the negative half-plane follows by evenness.

## RHR4. Rotation and support of the Herglotz measure

Set \(F(\zeta)=i\,m_X(-i\zeta)\). If \(\operatorname{Im}\zeta>0\), then \(\operatorname{Re}(-i\zeta)>0\), and
\[
 \operatorname{Im}F(\zeta)=\operatorname{Re}m_X(-i\zeta)\ge0.
\]
The rotation sign in RH12 is therefore correct. Moreover \(F(i)=i m_X(1)\) is purely imaginary. In the standard normalized representation
\[
 F(\zeta)=a+b\zeta+\int\left(\frac1{s-\zeta}-\frac{s}{1+s^2}\right)d\mu(s),
 \quad b\ge0,\quad \int(1+s^2)^{-1}d\mu(s)<\infty,
\]
the integral at \(\zeta=i\) is purely imaginary, so \(a=0\). The symmetry \(F(-\bar\zeta)=-\overline{F(\zeta)}\), together with uniqueness of this representation, gives even \(\mu\).

There is no unaccounted continuous or singular-continuous measure. To check this locally, take a compact real interval disjoint from all poles. The meromorphic continuation is holomorphic across a neighborhood of that interval and is real on the interval. Its imaginary part on height \(\eta\) is uniformly \(O(\eta)\) on a slightly smaller interval. Stieltjes inversion therefore assigns zero \(\mu\)-mass to its interior. A countable collection of such intervals covers the complement of the discrete pole set, including any removable zeros of \(M\). Thus \(\mu\) is supported on the actual poles, a locally finite discrete set.

Zero is in a pole-free neighborhood, since \(M(0)=1\), so there is no zero atom and no \(1/z\) term. No finite accumulation of poles is possible for a meromorphic function on the whole plane.

Pairing equal atoms at \(t\) and \(-t\) yields
\[
 \mu(\{t\})\left(\frac1{t-\zeta}+\frac1{-t-\zeta}\right)
 =\frac{2\mu(\{t\})\zeta}{t^2-\zeta^2}.
\]
Undoing the rotation gives
\[
 m_X(z)=bz+\sum_{t>0}\rho_t\frac{z}{z^2+t^2},
 \qquad \rho_t=2\mu(\{t\})\ge0. \tag{RHR4}
\]
The subtraction terms cancel in each symmetric pair. The integral's weighted integrability justifies symmetric summation locally normally; no unexplained rearrangement of an infinite conditionally convergent constant is used.

In particular, a pole is simple. If a zero of \(M\) has multiplicity \(r\), \(N_X\) cancels at least \(r-1\) copies there. At a completely cancelled zero there is no atom.

## RHR5. Linear term, inverse powers, and exact subtraction

For positive real \(r\), \(m_X(r)\) is the expectation of \(X\) under a positive real-field probability measure, so \(|m_X(r)|\le\sum a_x\). Every summand in RHR4 is nonnegative on this ray. Thus \(m_X(r)\ge br\), and necessarily \(b=0\). Keeping \(b\ge0\) until the cancellation would also be harmless: it cancels exactly in \(cz-m_X\).

Let \(t_*>0\) be any lower bound on the positive pole locations. Integrability of \(\rho_t/(1+t^2)\), together with this gap, implies
\[
 \sum_t\rho_t/t^2<\infty,\qquad \sum_t\rho_t/t^4<\infty.
\]
For \(|z|<t_*/2\), geometric expansion is dominated uniformly. Comparing RHR1 with RHR4 gives
\[
 c=b+\sum_t\rho_t/t^2,\qquad d/6=\sum_t\rho_t/t^4.
\]
Subtracting term by term then gives exactly
\[
 cz-m_X(z)
 =z^3\sum_t\frac{\rho_t/t^4}{1+z^2/t^2}. \tag{RHR5}
\]
There is no missing power of \(t\) or factor of two. The expansion also yields alternating partial-diagonal cumulants \(\kappa_{2r}(X,H,\ldots,H)\); this is still one fixed direction \(H\).

## RHR6. Product factorization and multiple zeros

For finite \(H\), \(|M(z)|\le e^{\|H\|_\infty |z|}\); \(M\) has order at most one, is even, and has only imaginary zeros. The paired Hadamard product therefore has no quadratic exponential factor:
\[
 M(z)=\prod_\ell(1+z^2/y_\ell^2),\qquad \sum_\ell y_\ell^{-2}=V/2. \tag{RHR6}
\]
Alternatively Newman's representation has \(e^{b_0z^2}\), \(b_0\ge0\); each product factor is at least one on the real axis, and the displayed exponential-type bound forces \(b_0=0\). Thus the author's two explanations are consistent.

Zeros in this product are listed with multiplicity. An atom location \(t\) is a zero of \(M\). Dividing by one factor \(1+z^2/t^2\) removes one copy, regardless of the multiplicity of the zero. The quotient \(M_t\) is a genuine entire product with nonnegative even Taylor coefficients. There is no repeated-pole counting factor to attach to \(\rho_t\): \(\rho_t\) is the single residue parameter already determined by \(m_X\).

For finite partial products, their degree-\(2k\) coefficient is the elementary symmetric function of the nonnegative numbers \(y_\ell^{-2}\) that remain. It is at most \((\sum_\ell y_\ell^{-2})^k/k!\). Increasing products and local uniform convergence pass both positivity and the bound to \(M_t\). This independently proves RH17 and includes infinitely many zeros.

## RHR7. Multiplication, normal convergence, and the sharp constant

Multiplying RHR5 by \(M\) before estimating coefficients is essential. It gives
\[
 czM-N_X=z^3\sum_t(\rho_t/t^4)M_t. \tag{RHR7}
\]
In a disk \(|z|<t_*/2\), \(M\) is bounded and all denominators \(1+z^2/t^2\) are uniformly separated from zero. Together with \(\sum\rho_t/t^4=d/6\), this gives normal convergence. Cauchy coefficient extraction is justified; alternatively the nonnegative coefficients allow monotone finite-sum passage.

Consequently
\[
 0\le[z^{2k+3}](czM-N_X)
 \le \frac d6\,\frac{(V/2)^k}{k!}.
\]
Take \(k=m-2\) and use RHR2. The conversion is
\[
 \frac{(2m-1)!}{6\,2^{m-2}(m-2)!}
 =\binom{2m-1}{3}(2m-5)!!.
\]
The \(m=2\) endpoint is exactly \(J_2=d\), with \((-1)!!=1\). This proves RH4 and RH5, including their lower bounds and the coefficient one in the rooted quartic comparison.

## RHR8. Source and volume limits

On a fixed finite graph, adding \(\varepsilon\) to every \(w_x\) places the source in the strict Lee–Yang cone. Every fixed-order moment appearing in the final inequality is a finite polynomial in the weights, so \(\varepsilon\downarrow0\) passes directly. No uniform control of pole locations or spectral measures is needed for this passage. In particular disconnected roots and vanishing source coefficients are legitimate.

For fixed finite-support nonnegative \(X,H\), increasing free boxes converge on all required spin moments. The final finite inequality therefore passes to the free infinite-volume state. Nonnegative absolutely summable weights are then approximated in deterministic sup norm:
\[
 \left|\sum_{x\notin K}a_x\sigma_x\right|\le\sum_{x\notin K}a_x,
\]
and similarly for \(H\). Uniform boundedness and these tail bounds imply convergence of every fixed mixed moment. This is sufficient even though the finite spectral representation itself need not pass unchanged.

A scaling limit requires the joint moments of the scaling-normalized sources and their uniform integrability. No such conclusion follows just from finite-volume validity. The degree \(m\) remains fixed during all these passages. The proof does not apply unchanged to arbitrary signed sources, nonzero background fields, or pins that break spin flip.

## RHR9. Labelled boundary and implication for the original task

If all \(2m-1\) nonroot labels are integrated against the same nonnegative \(w\), and the root is integrated against \(a\ge0\), the sum of rooted quartic terms with Gaussian spectators is
\[
 \binom{2m-1}{3}\,d\,(2m-5)!!V^{m-2}.
\]
Thus the scalar inequality has the advertised coefficient one after this diagonal integration. Repeated physical labels cause no issue, because the source expansion still counts formal occurrences.

The converse coefficientwise inference is invalid. For example \((x-y)^2\ge0\) for \(x,y\ge0\), while its mixed coefficient is negative. Writing it as \(x^2+y^2-2xy\) also shows that nonnegativity of both compared polynomials' coefficients does not repair the inference. Differentiation at positive backgrounds or complex/signed polarization cannot manufacture a labelled order inequality from RH4.

Accordingly RH21? remains an unproved stronger assertion. The labelled all-order input in the separate conditional Gaussian-Hermite argument is not supplied by this theorem. No original Binder lower bound, fixed-power/full-mesh limit, special conformal covariance, or raw-degree posterior tail is inferred.

## RHR10. Additional reviewer consequence, confined to the same scalar sources

There is a slightly stronger scalar bound already implicit in RHR7. Since \(M=(1+z^2/t^2)M_t\) and \(M_t\) has nonnegative coefficients, coefficientwise \(0\le M_t\le M\). Hence, for every \(k\ge0\),
\[
 0\le[z^{2k+3}](czM-N_X)
 \le\frac d6\,[z^{2k}]M
 =\frac d6\,\frac{E H^{2k}}{(2k)!}. \tag{RHR8}
\]
For \(k=m-2\), this gives
\[
 0\le J_m(X;H)
 \le\binom{2m-1}{3}\,d\,E[H^{2m-4}]. \tag{RHR9}
\]
The reviewed RH4 follows on applying the scalar Gaussian moment bound to the final spectator moment. This observation uses no source polarization and is not an endorsement of a withdrawn labelled actual-spectator formula. All nonroot occurrences still use exactly the same nonnegative \(H\). It is a deduction recorded in this review, not a claim that the frozen author explicitly states RHR9, and it requires no change to the author's valid theorem.

The proof and scope audit is complete. The author bytes remain unchanged; no implementation or numerical test was needed.
