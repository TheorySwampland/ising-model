# A finite magnetic certificate with a quadratic variance threshold

Unit: **Ising 3.3.6**. Batch **20**, 2026-10-12 UTC. Initial remote source: `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`. Author: Lacia, with separate development checks of the optimization and field grid. The complete original scaling-limit problem remains open.

## 1. Result

Let two bounded nonnegative Ising sources be related by the ordered zero-field coupling construction of B19 NB. Write their variances as \(C>0\) and \(\widehat C=(1+\epsilon)C\), their magnetic responses as \(M(h)\le\widehat M(h)\) for \(h\ge0\), and the original Binder deficit as

\[
 \delta=\frac{3C^2-E X^4}{2C^2}>0.
 \tag{FC1}
\]

The response is always the logarithmic derivative of the normalized partition function of the stated source: \(M(h)=\partial_h\log E e^{hX}\). Define the already established reciprocal-response certificate

\[
 \mathcal F_C(U;h)=3\left[\frac1{hU(h)}-\frac1{Ch^2}\right]_+,
 \qquad h>0.
 \tag{FC2}
\]

For \(u=h\sqrt C>0\), the new comparison is

\[
 \boxed{
 \left[\frac{\delta}
 {(1+\epsilon)^2(1+u^2\sqrt{\delta/6})}
 -\frac{3\epsilon}{(1+\epsilon)u^2}\right]_+
 \le\mathcal F_C(\widehat M;u/\sqrt C)\le\delta .
 }
 \tag{FC3}
\]

It has no exponential factor in the field amplitude. Its proof uses the ordered **unnormalized fourth remainder**, not a bound on the difference of the two magnetic responses. Optimizing the displayed lower bound gives

\[
 \boxed{
 \frac{\sup_{h>0}\mathcal F_C(\widehat M;h)}{\delta}
 \ge
 \left[
 \frac1{1+\epsilon}
 -\left(\frac{\sqrt{3/2}\,\epsilon}
 {(1+\epsilon)\sqrt\delta}\right)^{1/2}
 \right]_+^2 .
 }
 \tag{FC4}
\]

In particular, \(\epsilon=o(\sqrt\delta)\) suffices for asymptotically complete relative recovery. B19's fixed-field exponential error required \(\epsilon=o(\delta)\) to reach its stated relative-recovery conclusion. Neither statement supplies a positive lower bound for the physical \(\delta\).

For the actual full Gaussian source \(X_R\), the already proved \(\delta_R/q_R\to\infty\), \(q_R=C_R/W_R^2\to0\), permits the relaxed boundary budget \(\epsilon\le\sqrt{q_R}\). A predetermined finite geometric grid of \(O(1+\log(1/q_R))\) field amplitudes recovers relative fraction tending to one. The grid depends on \(q_R\), not on the unknown \(\delta_R\). The result is uniform over every ordinary finite free domain retaining a fixed fraction of \(C_R\), with the physical field still normalized by the original \(C_R\).

The comparison in FC3 applies to the B19 finite exterior compression and to arbitrary finite ordered pair ferromagnets with the same nonnegative source. A separate [finite example](batch20-certificate-sharpness.md) shows that the square-root threshold has the correct order for this general ordered class. That example has neither the original full Gaussian source nor the critical cubic law.

## 2. Exact input and source boundary

Only three finite inputs are needed.

* **Weighted Lee–Yang factorization.** For a nonconstant bounded symmetric Ising source with nonnegative weights, its entire normalized transform has only imaginary zeros. The finite proof for arbitrary real positive weights is MR Lemma 2.1 in [B15](batch15-spatial-magnetic-response.md); zero weights follow by positive-weight approximation. Boundedness excludes a Gaussian exponential factor. The summable-source passage is explained below. The Lee–Yang theorem and Hadamard factorization are inherited inputs.
* **GKS ordering.** Increasing nonnegative pair couplings on one finite graph, with the source weights fixed, increases its positive-field source mean and its zero-field variance.
* **Fourth-remainder ordering.** If \(J\le\widehat J\), then \(-U_{4,J}(x_1,x_2,x_3,x_4)\le-U_{4,\widehat J}(x_1,x_2,x_3,x_4)\), including repeated labels. The direct normalized four-state clock proof is [Defect, signed-energy-product, (2)–(16)](../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md); the same assertion is the \(m=2\) case of [its Wick-increment theorem](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md). Smearing with the unchanged nonnegative weights gives

\[
 K:=\frac{3C^2-E X^4}{2}
 \le\widehat K:=\frac{3\widehat C^2-E\widehat X^4}{2},
 \qquad
 \widehat\delta\ge\frac{\delta}{(1+\epsilon)^2}.
 \tag{FC5}
\]

This is not monotonicity of the standardized deficit. No general higher-Ursell monotonicity statement, positive-field bond monotonicity of truncated correlations, or individual motion of Lee–Yang zeros is used. In particular, the qualified general CJN statement discussed in the existing source audit is not substituted for the explicit fourth-order clock proof.

B19 NB realizes exterior compression on a common finite graph by adjoining an independent spin, then increasing its bonds to the exterior and taking their limit. The source is unchanged before that limit. All variables at that stage are bounded, so FC5 and GKS pass to the compressed source. This is why a comparison of the two displayed sources, whose final formulas differ, has the required common-source provenance.

## 3. A deficit-sensitive Lee–Yang bound

Let \(Z(h)=E e^{hX}\), and list its positive imaginary zeros \(iy_j\), including multiplicity. At fixed source the list can be infinite. Paired Hadamard factorization gives

\[
 Z(h)=\prod_j(1+h^2/y_j^2),\qquad
 p_j=\frac{2}{Cy_j^2}>0,\qquad
 \sum_jp_j=1,\qquad
 \sum_jp_j^2=\frac{2\delta}{3}.
 \tag{FC6}
\]

The identities follow by comparing the quadratic and quartic coefficients of \(\log Z\). The positive sums converge, so product differentiation is justified locally uniformly. In particular

\[
 p_*:=\sup_jp_j\le\left(\sum_jp_j^2\right)^{1/2}
 =\sqrt{2\delta/3}.
 \tag{FC7}
\]

Write \(t=u^2/2\), and use \(p_j\) themselves as probability weights. Then

\[
 f(u):=\frac{M(u/\sqrt C)}{u\sqrt C}
 =\sum_j\frac{p_j}{1+tp_j},
 \qquad
 1-f(u)=t\sum_j\frac{p_j^2}{1+tp_j}.
 \tag{FC8}
\]

Since \(0<f\le1\), the reciprocal certificate of the exact source is nonnegative. Convexity of \(x\mapsto(1+tx)^{-1}\) gives

\[
 f(u)\ge\frac1{1+t\sum_jp_j^2}
 =\frac1{1+\delta u^2/3}.
\]

Consequently \(\mathcal F_C(M;u/\sqrt C)\le\delta\). In the other direction, FC8 and FC7 give

\[
 \begin{aligned}
 \mathcal F_C(M;u/\sqrt C)
 &=\frac32\,
 \frac{\sum_jp_j^2/(1+tp_j)}{f(u)}\\
 &\ge\frac{\delta}{1+tp_*}
 \ge\frac{\delta}{1+u^2\sqrt{\delta/6}}.
 \end{aligned}
 \tag{FC9}
\]

Thus the nonlinearity is visible throughout the growing window \(u^2\sqrt\delta=O(1)\). FC9 holds at every positive field, with its displayed denominator; it is not a truncated Taylor expansion. Also \(0<\delta\le1\): the upper bound follows from \(E X^4\ge C^2\), and positivity follows from FC6 for a bounded nonconstant source.

For the full fixed \(\ell^1\) Gaussian source in the prescribed infinite free state, \(|X_R|\le W_R\). Finite-source and finite-free-box transforms therefore converge locally uniformly, using the deterministic source tail. Hurwitz preserves zero-freeness in the two open half-planes. The limiting transform is still even of order at most one, with \(|Z(h)|\le e^{W_R|h|}\), so the same paired product and all formulas above hold. No \(R\to\infty\) limit is taken during this argument.

## 4. The variance shift and optimization

Apply FC9 to the comparator with variance \(\widehat C\). Its own reciprocal expression is nonnegative. The exact change of variance in the certificate is

\[
 \mathcal F_C(\widehat M;h)
 =\left[
 \mathcal F_{\widehat C}(\widehat M;h)
 -\frac{3\epsilon}{(1+\epsilon)u^2}
 \right]_+,
 \qquad u^2=Ch^2.
 \tag{FC10}
\]

The outer positive part is essential. The function \(x/(1+a\sqrt x)\) increases on \(x\ge0\), for every \(a\ge0\). Combining FC9 for the comparator with FC5 gives

\[
 \mathcal F_{\widehat C}(\widehat M;h)
 \ge\frac{\widehat\delta}
 {1+(1+\epsilon)u^2\sqrt{\widehat\delta/6}}
 \ge\frac{\delta}
 {(1+\epsilon)^2(1+u^2\sqrt{\delta/6})}.
\]

This proves the lower half of FC3. GKS gives \(\widehat M\ge M\), hence \(\mathcal F_C(\widehat M)\le\mathcal F_C(M)\le\delta\), proving the upper half.

For completeness, put

\[
 z=u^2\sqrt{\delta/6},\qquad
 A=(1+\epsilon)^{-2},\qquad
 B=\frac{\sqrt{3/2}\,\epsilon}{(1+\epsilon)\sqrt\delta}.
\]

The lower bound divided by \(\delta\) is \([A/(1+z)-B/z]_+\). If \(0<B<A\), its maximum occurs at \(z=\sqrt B/(\sqrt A-\sqrt B)\), and equals \((\sqrt A-\sqrt B)^2\). If \(B\ge A\), the positive-part supremum is zero. If \(B=0\), the supremum is \(A\), approached as \(z\downarrow0\). These cases prove FC4 without assuming that the actual response certificate attains its supremum.

The sufficient positivity condition furnished by this bound is

\[
 \delta>\frac32\epsilon^2(1+\epsilon)^2.
 \tag{FC11}
\]

FC11 concerns a guarantee in terms of the original unknown deficit; it is not a procedure that deduces that deficit from variance alone. Actual evaluations of FC2 are valid lower bounds independently of whether FC11 is verified.

## 5. A predetermined finite field grid

Let \(0<q\le\delta\le1\), and suppose \(0\le\epsilon\le\sqrt q\). Define

\[
 v_j=2^j q^{1/4},\quad u_j=\sqrt{v_j},\quad
 0\le j\le J(q):=\left\lceil\frac34\log_2(1/q)\right\rceil,
 \quad h_j=u_j/\sqrt C.
 \tag{FC12}
\]

The number of samples is \(J(q)+1\). Neither their locations nor their number uses \(\delta\). Put \(\rho=(q/\delta)^{1/4}\). The deterministic value \(v_*=q^{1/4}\delta^{-3/4}\) lies between \(q^{1/4}\) and \(q^{-1/2}\). A grid point satisfies \(v_*\le v_j\le2v_*\). Substitution in FC3 proves

\[
 \boxed{
 \frac{\max_{0\le j\le J(q)}\mathcal F_C(\widehat M;h_j)}{\delta}
 \ge\left[
 \frac{1}{(1+\epsilon)^2(1+\sqrt{2/3}\,\rho)}
 -\frac{3\rho}{1+\epsilon}
 \right]_+ .
 }
 \tag{FC13}
\]

Indeed \(v_j\sqrt{\delta/6}\le\sqrt{2/3}\rho\), and \(3\epsilon/[(1+\epsilon)\delta v_j]\le3\rho/(1+\epsilon)\). The endpoint \(q=1\) gives one grid point and a valid, possibly zero, lower bound. As \(q\to0\) and \(\delta/q\to\infty\), FC13 and the upper bound \(\mathcal F\le\delta\) give relative recovery tending to one.

The test remains finite at each \(q\). It avoids maximizing over an unbounded continuum of field amplitudes. Evaluating its spin sums can nevertheless be expensive, and knowledge of \(C\) and the deterministic source tail is retained as in B19. No practical polynomial-time algorithm is asserted.

## 6. The actual Gaussian source and a weaker boundary budget

Keep exactly

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad W_R=\sum_xw_R(x),\quad C_R=E_cX_R^2,
 \quad q_R=C_R/W_R^2,
\]

for every real \(R\ge1\), in the prescribed critical free state. For \(D=\Lambda_L\), use B19's one free exterior spin with its complete source tail. Let \(\widehat M_{R,L}\) be that finite response, and retain the exact variance excess \(\epsilon_{R,L}=(\widehat C_{R,L}-C_R)/C_R\). The proved NB21 estimate is

\[
 \epsilon_{R,L}\le
 \frac{[b_{L-m}+2^{3/2}e^{-m^2/(4R^2)}]^2}{q_R},
 \qquad m=\lfloor L/2\rfloor.
 \tag{FC14}
\]

Here \(b_k\) is the physical critical plus-boundary mean at the center of \(\Lambda_k\). Set

\[
 \widetilde L_R=
 \min\left\{L\in\mathbb N,\ L\ge1:
 b_{L-\lfloor L/2\rfloor}
 +2^{3/2}e^{-\lfloor L/2\rfloor^2/(4R^2)}
 \le q_R^{3/4}\right\}.
 \tag{FC15}
\]

The minimum is finite because critical continuity gives \(b_k\downarrow0\), and the full Gaussian tail vanishes at fixed \(R\). Thus \(\epsilon_{R,\widetilde L_R}\le\sqrt{q_R}\). B19 required the smaller boundary bracket \(q_R\); FC15 permits \(q_R^{3/4}\). It specifies no growth rate for the resulting radius.

The order of limits in this application is explicit. Fix \(R,L,h\), take
finite free boxes containing \(D\), keep the source restricted to each box,
and first carry out the finite common-graph bond wiring from Section 2.
The source tails on the compressed sign converge to the full tail;
its finitely many physical boundary bonds stabilize. Bounded-source moment
and locally uniform transform convergence then pass FC3 to the original
infinite free source and its finite comparator. Only after this fixed-parameter
passage choose \(L=\widetilde L_R\) and the finitely many fields of FC12.
There is no simultaneous large-field/thermodynamic exchange.

MR18–MR20 proves \(q_R\to0\) and \(\delta_R/q_R\to\infty\) on all real scales. Applying FC13 with \(q=q_R\) yields

\[
 \boxed{
 \frac{
 \max_{0\le j\le J(q_R)}
 \mathcal F_{C_R}(\widehat M_{R,\widetilde L_R};
                  2^{j/2}q_R^{1/8}/\sqrt{C_R})}
 {\delta_R}
 \longrightarrow1
 \quad(R\to\infty,\ R\text{ real}).
 }
 \tag{FC16}
\]

All amplitudes use the original source and \(C_R\). The finite exterior sign is free at zero field and acquires its correct tilted partition weight; it is not an equal average of normalized plus and minus positive-field responses.

Every original lattice field in this grid vanishes in microscopic units. Indeed,
\(u_j\le\sqrt2q_R^{-1/4}\), hence
\[
 \max_j h_j\le\sqrt2\,W_R^{1/2}C_R^{-3/4}=O(R^{-3/4})\longrightarrow0,
\]
using \(W_R\asymp R^3\) and the elementary diagonal bound
\(C_R\ge\sum_xw_R(x)^2\asymp R^3\). Thus
\(\sup_{j,x}h_jw_R(x)\to0\), even though some normalized amplitudes grow.
The artificial compressed sign carries the complete tail field \(h_jT\);
no smallness of that aggregate field is assumed.

## 7. Uniform ordinary native domain

Fix \(0<\eta<1\). Let \(S\) be any finite ordinary free induced domain with \(r=C_{S,R}/C_R\ge\eta\). Use B19's native compression of \(S\setminus(S\cap\Lambda_{\widetilde L_R})\), keeping every missing edge and vertex of \(S\). The physical field is \(h=u/\sqrt{C_R}\). NB29 and FC15 give

\[
 e_S:=\frac{\widehat C_{S,R}-C_{S,R}}{C_R}\le\sqrt{q_R},
 \qquad \epsilon_S=\frac{e_S}{r}\le\frac{\sqrt{q_R}}\eta.
 \tag{FC17}
\]

Keep the raw fourth deficit in original units,

\[
 D_S:=r^2\delta_{S,R},\qquad
 E_S(u):=r^2\mathcal F_{C_{S,R}}(
 \widehat M_{S,R,\widetilde L_R};u/\sqrt{C_R}).
 \tag{FC18}
\]

FC3 applied to this ordinary domain, with its own squared normalized amplitude
\(r u^2\), and MR's raw fourth-remainder comparison give

\[
 \left[
 \frac{D_S}{(1+e_S/r)^2(1+u^2\sqrt{D_S/6})}
 -\frac{3r e_S}{(r+e_S)u^2}
 \right]_+
 \le E_S(u)\le D_S\le\delta_R.
 \tag{FC19}
\]

The very same grid FC12, with \(q=q_R\), works for all these domains;
no extension depending on \(\eta\) is needed. For \(q_R\le D_S\le1\), select
a grid point within a factor two above
\(q_R^{1/4}D_S^{-3/4}\). Writing \(\rho_S=(q_R/D_S)^{1/4}\), FC19 yields

\[
 \frac{\max_{0\le j\le J(q_R)}E_S(u_j)}{D_S}
 \ge\left[
 \frac{1}{(1+\sqrt{q_R}/\eta)^2(1+\sqrt{2/3}\rho_S)}
 -3\rho_S\right]_+,
 \qquad
 \inf_{S:r\ge\eta}
 \frac{\max_{0\le j\le J(q_R)}E_S(u_j)}{D_S}
 \longrightarrow1.
 \tag{FC20}
\]

The last assertion uses the uniform all-real-scale MR19 theorem:
\(\inf_{S:r\ge\eta}\delta_{S,R}/q_R\to\infty\), hence also
\(\inf_{S:r\ge\eta}D_S/q_R\to\infty\). The class is nonempty at fixed
\(R\) by ordinary free-box exhaustion. Different domains may select different
indices from the same finite grid. This statement can be evaluated pathwise on
the previously constructed reflected-current domain on its variance-retention
event. It neither tilts that current nor identifies a domain-mixture Binder
deficit with the displayed ordinary-domain deficit. No new probability estimate
on the domain law is inferred.

## 8. Consequence and remaining problem

This proof improves the **detectability** of the actual fourth-order nonlinearity: an upper comparison with relative covariance error \(\epsilon\) resolves an original deficit much larger than \(\epsilon^2\). The finite field grid and the relaxed boundary condition are consequences for the actual critical source. They do not establish that the resolved deficit has a positive limit inferior.

The two remaining physical questions are distinct. First, a useful geometric mechanism must bound the comparison variance excess at radii controlled relative to \(R\), or directly establish a finite-field response separation with a nonvanishing certificate. Second, an actual positive Binder floor would still leave the original fixed-power normalization, full field-law uniqueness, and complete conformal covariance requirements.

The calculation does not adopt \(\widehat M-M\le h(\widehat C-C)\), which remains unproved in the present investigation. It also does not assume general mixed higher-cumulant monotonicity. The positive-part shift FC10 and the raw normalization in FC5 are the two essential safeguards in the argument.

## Source and verification

All repository inputs above were read at the initial fixed remote commit. The exact intake and source scopes are in [the batch intake](../input/batch20-intake.md). Root read the full Defect clock proof and Wick recursion, the full B15 magnetic proof, and the directly used B19 construction, finite passage and native-domain proof. Peer status summaries were used for route selection only. The classical Lee–Yang product is also described by Newman–Wu, *Lee–Yang Property and Gaussian Multiplicative Chaos*, [arXiv:1708.08820v3](https://arxiv.org/abs/1708.08820v3), Proposition 13; boundedness here removes its possible Gaussian factor.

The [separate review](../msg/batch20-review-finite-certificate.md) records review of this exact manuscript and the finite sharpness example. The [calibration](../check/batch20-certificate-check.py) checks finite Ising source formulas and constants; the continuum conclusions rest on the proofs above and the stated existing critical inputs, not numerical scaling fits.
