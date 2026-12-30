# Native boundary compression and a quadratic nonlinear-response budget

Unit: **Ising 3.3.6**. Batch **19**. Author: `/root/b19_response`. Date: 2026-10-11 UTC. Status: complete author manuscript for a separate complete nonparticipant review. The original non-Gaussian conformal-limit problem remains open.

## 1. Result and exact scope

B18 NR already proves qualitative recovery of the actual nonlinear response and of the Binder deficit by finite plus-box comparisons. Its complete common affine family has also already been bounded. This manuscript does not optimize that affine family again. It supplies a quantitative boundary-error mechanism for a different finite comparison: compress the exterior into **one spin whose sign is not fixed**, retaining the complete exterior source mass on that spin.

For the original full Gaussian source, write its actual zero-field variance as \(C_R\), its response to the actual field \(h w_R\) as \(M_R(h)\), and its Binder deficit as \(\delta_R\). On a finite native subdomain \(D\), the compressed source has variance \(\widehat C_{R,D}\) and response \(\widehat M_{R,D}(h)\). Define \(A_{R,D}\) to be the weighted zero-field plus-boundary mean inside \(D\), using only physical edges crossing its boundary, and \(T_{R,D}\) to be the **entire** Gaussian source mass outside \(D\). The new boundary comparison gives

\[
 0\le\Delta C_{R,D}:=\widehat C_{R,D}-C_R
       \le (A_{R,D}+T_{R,D})^2,
 \qquad
 0\le\widehat M_{R,D}(h)-M_R(h)
       \le h\Delta C_{R,D}e^{\widehat C_{R,D}h^2/2}.
 \tag{NB1}
\]

The first inequality has an exact variance decomposition with two nonnegative subtractions, given in NB12. The second holds for every \(h\ge0\), not just in a Taylor window. For every \(u>0\), with the unchanged original normalization \(h=u/\sqrt{C_R}\) and \(\epsilon_{R,D}=\Delta C_{R,D}/C_R\), it becomes

\[
 0\le
 \frac{\widehat M_{R,D}(u/\sqrt{C_R})-M_R(u/\sqrt{C_R})}
      {u\sqrt{C_R}}
 \le \epsilon_{R,D}
                e^{(1+\epsilon_{R,D})u^2/2}.
 \tag{NB2}
\]

Consequently, the already valid reciprocal-response Binder certificate evaluated at this finite comparison satisfies

\[
 \mathcal F_{C_R}(\widehat M_{R,D};u/\sqrt{C_R})
 \ge
 \left[\frac{\delta_R}{1+u^2/2}
      -\frac{3\epsilon_{R,D}}{u^2}
                       e^{(1+\epsilon_{R,D})u^2/2}\right]_+,
 \qquad
 \mathcal F_{C_R}(\widehat M_{R,D};u/\sqrt{C_R})\le\delta_R.
 \tag{NB3}
\]

For example, \(\epsilon_{R,D}\le\delta_R/(9e)\) suffices to recover at least \(\delta_R/3\) at the single amplitude \(u=1\). This is a performance bound on a finite certificate. It is not a lower estimate for \(\delta_R\) independent of itself.

A second interface avoids using the unknown deficit in the **boundary selection criterion**. Set \(q_R=C_R/W_R^2\), and choose a finite cube \(\Lambda_{L_R}\) whose plus-boundary and full-tail budget in NB22 is at most \(q_R\). Then \(\epsilon_{R,L_R}\le q_R\). The credited MR theorem \(\delta_R/q_R\to\infty\) gives, for every fixed \(u>0\),

\[
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \frac{\mathcal F_{C_R}(\widehat M_{R,L_R};u/\sqrt{C_R})}
      {\delta_R}
 \ge \frac1{1+u^2/2}.
 \tag{NB4}
\]

The same common radius gives a uniform native-domain version for every finite free domain retaining a fixed fraction of \(C_R\), with the physical field still normalized by \(C_R\); see NB30–NB32. Existence of such finite radii uses only the already credited critical continuity theorem. **No rate for \(L_R\), no scale-independent Binder floor, and no conformal-limit assertion is proved.**

The finite free-sign boundary construction is a usual ferromagnetic wiring operation. General ordered-coupling even-moment comparison is credited to Defect's Wick-increment proof and this unit's SF package. The B19 contribution is their combination with the exact native boundary variance decomposition, the derivative estimate NB17, the full-source limit, and the stated finite-field recovery budget. No exhaustive claim of literature novelty is made.

## 2. The unchanged original objects and adopted finite inputs

The physical model is the prescribed nearest-neighbor, unit-coupling Ising model on \(\mathbb Z^3\) at \(\beta_c\), in its zero-field free state \(\mu\). In Gibbs exponents its edge coupling is the dimensionless number \(\beta_c\). For **every real** \(R\ge1\), put

\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad C_R=\mu(X_R^2)>0,
 \quad q_R=\frac{C_R}{W_R^2},
\]
\[
 \delta_R=\frac{3C_R^2-\mu(X_R^4)}{2C_R^2},\qquad
 M_R(h)=\frac{\mu(X_Re^{hX_R})}{\mu(e^{hX_R})}.
 \tag{NB5}
\]

At fixed \(R\), \(|X_R|\le W_R<\infty\), so this is a bounded-source tilt by the actual inhomogeneous field \(h w_R(x)\). No homogeneous field substitutes for that field anywhere in the new comparison. In particular, \(\widehat C\) below is an upper comparator's variance; it never replaces \(C_R\) in NB2–NB5 or in the physical field amplitude.

We use the following already established finite inputs with their precise scopes.

1. **GKS.** For any finite pair Ising ferromagnet with nonnegative couplings and fields, spin monomial means are nonnegative and their covariances are nonnegative. Thus magnetizations at nonnegative source field and even zero-field moments increase when couplings increase. Colliding labels reduce by spin parity. These are the finite comparisons used explicitly in the fully read MR proof; no monotonicity of positive-field *truncated* two-point functions in the couplings is inferred.
2. **GHS.** For any finite pair ferromagnet and arbitrary site-dependent nonnegative fields, every third spin cumulant is nonpositive, including repeated labels. The general statement was directly checked in Camia–Garban–Newman, arXiv:1205.6610v5, Theorem 3.6. No two-dimensional scaling statement from that paper is used. Summing that inequality with nonnegative coefficients will justify the needed boundary-field derivative of the variance.
3. **The ordered zero-field Wick increment.** If \(J\le K\) are arbitrary nonnegative pair couplings on the same finite vertex set, and \(X=\sum_xw_x\sigma_x\) with \(w_x\ge0\), then, writing \(C_J=E_JX^2\) and \(C_K=E_KX^2\),

\[
 0\le E_KX^{2m}-E_JX^{2m}
     \le (2m-1)!!\bigl(C_K^m-C_J^m\bigr),\qquad m\ge1.
 \tag{NB6}
\]

The lower bound is GKS. The upper bound is exactly the nonnegative-source smearing of the finite, repeated-label Wick-remainder comparison in the frozen Defect proof, adopted in SF Section 6. Its main and entire final review were read from the exact B14 archive. The finite normalized arbitrary-charge clock argument CKI1–CKI8 supporting that comparison was also read in full. Neither the current manuscript nor its future review is presented as an extra independent review vote for that predecessor. SF's existing source-field coupling and Laplace bounds are credited, not rediscovered here.

4. **Finite positive-source Lee–Yang response.** The fully read MR9–MR11 gives the all-amplitude zero-participation identities used in Section 7. The reciprocal Jensen certificate is the credited NR27 interface; its short derivation is reproduced at NB24 to expose exactly what is used.
5. **Two already paid all-real-scale conclusions.** MR18–MR20 proves \(q_R\to0\), \(\delta_R/q_R\to\infty\), and uniform divergence of \(\delta_{S,R}/q_R\) over every finite ordinary free \(S\) with \(C_{S,R}\ge\eta C_R\), for fixed \(0<\eta<1\). NR retains the critical plus magnetization \(b_L\downarrow0\). The latter uses the credited Aizenman–Duminil-Copin–Sidoravicius critical-continuity theorem in its nearest-neighbor \(\mathbb Z^3\) scope. No rate in either conclusion is added here.

The finite construction and NB1–NB3 do not depend on item 5. That input is used only for the radius-selection and relative-recovery consequences.

## 3. Finite native compression with all source mass retained

Start with a finite graph \(S\), original pair couplings \(J_{xy}\ge0\), zero-field free law \(\mu_S\), and nonnegative weights with \(W_S=\sum_{x\in S}w_x>0\). The graph need not be connected. Set

\[
 X_S=\sum_{x\in S}w_x\sigma_x,\quad C_S=E_SX_S^2,
 \quad M_S(h)=\partial_h\log E_Se^{hX_S}.
 \tag{NB7}
\]

Fix \(D\subset S\); the empty set is allowed with zero sums. Retain all and only the original edges with both endpoints in \(D\). Define

\[
 T=\sum_{y\in S\setminus D}w_y,\qquad
 j_x=\sum_{y\in S\setminus D}J_{xy}\quad(x\in D).
 \tag{NB8}
\]

Add a single spin \(\eta\in\{-1,1\}\), without a prescribed sign. On \(D\cup\{\eta\}\), let \(\widehat\mu_D\) have the **zero-field** Hamiltonian exponent

\[
 \sum_{\{x,y\}\subset D}J_{xy}\sigma_x\sigma_y
                  +\eta\sum_{x\in D}j_x\sigma_x,
 \qquad
 \widehat X_D=\sum_{x\in D}w_x\sigma_x+T\eta.
 \tag{NB9}
\]

The tilted law uses \(h\widehat X_D\): the field inside \(D\) is exactly \(h w_x\), and the compressed exterior has field \(hT\). Denote its normalized Laplace transform, response and zero-field variance by \(\widehat Z_D(h)\), \(\widehat M_D(h)\), \(\widehat C_D\). This is an auxiliary finite upper-comparison experiment, with explicit added boundary coupling; it is not asserted to equal the marginal of \(\mu_S\).

### Proposition 1. Ordered-coupling realization

For every \(h\ge0\) and every integer \(m\ge1\),

\[
 M_S(h)\le\widehat M_D(h),\qquad C_S\le\widehat C_D,
\]
\[
 0\le E_{\widehat\mu_D}\widehat X_D^{2m}-E_SX_S^{2m}
 \le(2m-1)!!\bigl(\widehat C_D^m-C_S^m\bigr).
 \tag{NB10}
\]

**Proof.** First append an independent fair spin \(\eta\) to the original graph \(S\), with source weight zero. Add a star bond of coupling \(K\ge0\) between \(\eta\) and every \(y\in S\setminus D\). The source on this common enlarged graph remains \(X_S\), and all fields \(h w_y\), including the zero field on \(\eta\), are nonnegative. GKS therefore increases its source response as \(K\) increases. At zero field, apply NB6 on this same finite graph with unchanged source weights.

As \(K\to\infty\), the normalized finite spin sum concentrates on \(\sigma_y=\eta\) for every exterior vertex. In that constraint set, the original exterior-exterior interactions are constants. They cancel in normalized expectations. Each original crossing interaction becomes \(J_{xy}\sigma_x\eta\), so their sum is exactly the second term in NB9. All exterior source weights combine to \(T\eta\). The limit is therefore precisely NB9, for both zero-field moments and the field-\(h\) response. Every variable is bounded at this fixed finite graph, so passing to the limit in the finite inequalities is legitimate. The variance and moment polynomials also converge. This proves NB10.

If \(D=S\), the extra spin has no coupling and zero source weight, and the comparison is exact. If \(D=\varnothing\), it is the one-spin source \(W_S\eta\). Missing native interior vertices or edges were never completed. \(\square\)

### The two boundary sectors and their correct normalization

Let \(E_D^+\) denote the ordinary Ising law on \(D\) with the original internal edges and boundary fields \(j_x\), equivalently the spins in \(S\setminus D\) fixed plus through the original crossing edges. At zero field, \(\eta\) is fair, and its conditional plus sector is \(E_D^+\). Its minus sector is the global spin flip of that law. Hence

\[
 \widehat Z_D(h)=E_D^+\cosh\!\bigl(h(X_D+T)\bigr),
 \qquad
 \widehat M_D(h)=
 \frac{E_D^+[(X_D+T)\sinh(h(X_D+T))]}
      {E_D^+\cosh(h(X_D+T))},
 \quad X_D=\sum_{x\in D}w_x\sigma_x.
 \tag{NB11}
\]

In particular, \(\widehat M_D(0)=0\). At positive field the two sectors acquire their respective partition-function weights. An equal average of their **normalized positive-field magnetizations** would have the wrong weights and is not NB11.

## 4. The exact quadratic boundary variance budget

Put

\[
 A_D=E_D^+X_D,\quad B_D=A_D+T,\quad
 V_D^+=\operatorname{Var}_D^+(X_D),\quad
 C_D^{\rm f}=E_D^{\rm f}X_D^2.
\]

Here \(E_D^{\rm f}\) uses the same native internal graph with zero boundary field. By the two-sector identity and zero-field spin symmetry,

\[
 \widehat C_D=V_D^++B_D^2,
\]
\[
 \boxed{\quad
 \Delta C_D:=\widehat C_D-C_S
  =B_D^2-(C_S-C_D^{\rm f})-(C_D^{\rm f}-V_D^+),
 \qquad 0\le\Delta C_D\le B_D^2.
 \quad}
 \tag{NB12}
\]

**Proof.** Conditional on \(\eta=+1\), the source equals \(X_D+T\), whose mean is \(B_D\) and whose variance is \(V_D^+\). Conditional on \(\eta=-1\), it is distributed as its negative. This proves the first identity.

To justify both subtractions, first \(C_D^{\rm f}\le C_S\). On pairs inside \(D\), increasing the missing couplings to their original values increases zero-field correlations by GKS. All additional terms in the nonnegative-source second moment of \(X_S\) are nonnegative. Next interpolate the boundary fields on \(D\) from zero to \(j\), with parameter \(t\in[0,1]\). Finite differentiation gives

\[
 \frac{d}{dt}\operatorname{Var}_{D,tj}(X_D)
  =\sum_{x,y,z\in D}w_xw_yj_z
             \operatorname{cum}_{D,tj}(\sigma_x,\sigma_y,\sigma_z)
  \le0
 \tag{NB13}
\]

by GHS. The repeated-label cases are included in the input. At \(t=0\) the variance is \(C_D^{\rm f}\), proving \(V_D^+\le C_D^{\rm f}\). NB10 supplies \(\Delta C_D\ge0\). Rearranging proves NB12. \(\square\)

The exact error is \(\Delta C_D\), not \(B_D^2\); either subtraction can be useful if independently estimated. In particular, NB12 also forces \(B_D^2\ge C_S-C_D^{\rm f}\). No sign statement about the dependence of a positive-field covariance on \(K\) was needed.

For comparison, the direct fixed-plus upper value is \(T+E_{D,j+hw}X_D\). The original response dominates \(E_{D,hw}X_D\) by GKS. The difference between the plus and free means on \(D\) has a nonpositive derivative in \(h\), by applying GHS along the additional boundary field \(j\). That difference at \(h=0\) is \(A_D\). Thus the direct argument gives only an error at most \(B_D\), while NB12–NB17 will use \(B_D^2/C_S\) at bounded normalized field. This is a comparison of error estimates, not a claim that NB9 minimizes all boundary comparisons.

## 5. From all even increments to a quantitative magnetic response

The following elementary extension of the credited even-moment budget is useful beyond this construction. Let \(Z(h)\) and \(\widehat Z(h)\) be the zero-field transforms of the ordered finite pair in NB10, with variances \(C>0\) and \(\widehat C\ge C\), and write \(\Delta=\widehat C-C\). Symmetry removes odd Taylor coefficients. NB10 gives coefficient by coefficient

\[
 0\le\widehat Z(h)-Z(h)
       \le e^{\widehat C h^2/2}-e^{C h^2/2},\qquad h\ge0,
\]
\[
 0\le\widehat Z'(h)-Z'(h)
       \le h\{\widehat C e^{\widehat C h^2/2}
                          -C e^{C h^2/2}\}
       \le h\Delta(1+\widehat C h^2/2)e^{\widehat C h^2/2}.
 \tag{NB14}
\]

Indeed \((2m-1)!!/(2m)!=1/(2^m m!)\), so the majorant is the difference of two Gaussian exponential series. The series and their derivatives converge absolutely everywhere for these bounded finite sources. The final bound follows by integrating

\[
 \frac{d}{dc}\{c e^{ch^2/2}\}
                 =(1+ch^2/2)e^{ch^2/2}
\]

over \(C\le c\le\widehat C\). This does not differentiate an unspecified inequality between two scalar functions; it differentiates the established **nonnegative coefficient bounds**.

Both transforms are at least one, \(Z'\ge0\) at \(h\ge0\), and \(\widehat Z\ge Z\). Algebra then gives

\[
 \widehat M-M
 =\frac{\widehat Z'-Z'}{\widehat Z}
              +Z'\left(\frac1{\widehat Z}-\frac1Z\right)
 \le \frac{\widehat Z'-Z'}{\widehat Z}.
 \tag{NB15}
\]

The lower bound \(\widehat M-M\ge0\) is NB10's GKS comparison. Since the second coefficient of \(\widehat Z\) is \(\widehat C/2\),

\[
 \widehat Z(h)\ge1+\widehat C h^2/2.
 \tag{NB16}
\]

Combining NB14–NB16 cancels the linear prefactor in NB14 and proves

\[
 \boxed{\qquad
 0\le\widehat M(h)-M(h)
          \le h(\widehat C-C)e^{\widehat C h^2/2},
                 \qquad h\ge0.
 \qquad}
 \tag{NB17}
\]

The estimate is exact as an inequality at every amplitude, with the stated exponential cost. It gives uniform control on compact intervals of \(h\sqrt C\) when \(\Delta/C\) is controlled. It does not give a useful polynomial bound at arbitrary growing normalized amplitudes, nor the stronger unproved estimate \(\widehat M-M\le h\Delta\).

No numerical check or finite graph scan is used in NB10–NB17. Their only higher-correlation input is NB6, with its existing proof and full-source provenance retained explicitly.

## 6. Full Gaussian source and a concrete box budget

Fix real \(R\ge1\) and a finite lattice set \(D\). Use the original induced graph on \(D\),

\[
 j_x=\beta_c\#\{y\notin D:|x-y|_1=1\},\qquad
 T_{R,D}=\sum_{y\notin D}w_R(y),
 \tag{NB18}
\]

and construct NB9 with these finite boundary couplings and the full \(T_{R,D}\). The infinite sum in this last number is an exactly defined deterministic Gaussian mass; none of its tail is discarded. The spin sum defining the comparison itself is finite.

### Proposition 2. The original-state limit

NB10, NB12 and NB17 hold with \(X_S,C_S,M_S\) replaced by \(X_R,C_R,M_R\), and with the comparison from NB18. Therefore NB1–NB2 hold at every real \(R\ge1\) and every finite \(D\).

**Proof.** Take finite increasing free boxes \(H\supset D\) containing all neighbors of \(D\), and in each box use source \(w_R\mathbf1_H\). Apply the finite construction with exterior \(H\setminus D\). Once \(H\) contains those neighbors, its \(j_x\) already equals NB18; only the scalar \(T_H=\sum_{H\setminus D}w_R\) still changes. It tends to \(T_{R,D}\).

The free laws on \(H\) converge locally to the prescribed zero-field free state by its definition. At fixed \(R,h\), truncating the source to a further fixed finite set incurs a deterministic error bounded by the summable Gaussian tail, uniformly over the outer boxes and spin configurations. This applies to \(X\), its fixed powers, \(e^{hX}\), and \(Xe^{hX}\), since \(|X|\le W_R\). Their expectations converge, and the denominator is at least one. Thus the actual responses and zero-field moments converge to NB5. On the comparison side a fixed finite spin sum depends continuously on \(T_H\), so its transforms, responses, and moments converge as well. Pass through the finite inequalities, for every fixed \(m\) and \(h\). This proves the assertion.

The order is: finite star limit \(K\to\infty\), then free outer-box limit at fixed \(D,R,h\). No infinite graph with infinite bonds, bulk pressure, or exchange of a critical volume limit with a field derivative is used. This passage itself does not require uniqueness of the zero-field state beyond the prescribed free-state construction. \(\square\)

Now let \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\) for integer \(L\ge1\), and write

\[
 b_k=\langle\sigma_0\rangle_{\Lambda_k}^{+},\qquad
 T_R(m)=\sum_{x\notin\Lambda_m}w_R(x),
 \qquad 0\le m<L,
\]

with \(m\) an integer. For \(x\in\Lambda_m\), the translated cube \(x+\Lambda_{L-m}\) lies in \(\Lambda_L\). Conditioning the plus law on the outside of that smaller cube and replacing all conditioning spins by plus gives, by FKG,

\[
 \langle\sigma_x\rangle_{\Lambda_L}^{+}\le b_{L-m}.
\]

The remaining means are at most one. Adding the complete exterior tail gives a bound using one copy of the full source mass:

\[
 B_{R,L}:=A_{R,\Lambda_L}+T_{R,\Lambda_L}
       \le W_R b_{L-m}+T_R(m).
 \tag{NB19}
\]

For the Gaussian tail, direct splitting of its exponent gives

\[
 T_R(m)\le e^{-m^2/(4R^2)}W_{\sqrt2 R}
                  \le 2^{3/2}W_Re^{-m^2/(4R^2)}.
 \tag{NB20}
\]

For clarity, the second inequality is the standard exact Gaussian alias comparison also recorded in GWT: one-dimensional Poisson summation writes the three-dimensional mass as

\[
 W_R=(\sqrt{2\pi}R)^3
       \sum_{k\in\mathbb Z^3}e^{-2\pi^2R^2|k|_2^2}.
\]

Replacing \(R\) by \(\sqrt2 R\) multiplies the prefactor by \(2^{3/2}\) and decreases every term in the remaining sum. Thus NB20 holds for all real \(R>0\). This elementary identity is credited rather than claimed as a new Gaussian-width theorem. One may instead retain the exact tail \(T_R(m)\) throughout.

Combining NB12 and NB19–NB20 gives

\[
 \boxed{\quad
 0\le\epsilon_{R,L}:=\frac{\widehat C_{R,L}-C_R}{C_R}
 \le\frac{[b_{L-m}+T_R(m)/W_R]^2}{q_R}
 \le\frac{[b_{L-m}+2^{3/2}e^{-m^2/(4R^2)}]^2}{q_R}.
 \quad}
 \tag{NB21}
\]

For example, put \(m=\lfloor L/2\rfloor\). For every fixed \(R\), \(b_{L-m}\to0\) by the credited critical-continuity input, and the tail term also vanishes. This proves the following finite selection is possible:

\[
 L_R=\min\left\{L\in\mathbb N,\ L\ge1:
 b_{L-\lfloor L/2\rfloor}
       +2^{3/2}e^{-\lfloor L/2\rfloor^2/(4R^2)}\le q_R\right\}.
 \tag{NB22}
\]

The set contains finite integers, so its minimum exists; monotonicity of the displayed criterion is not needed for existence. For every real \(R\ge1\), NB21 gives \(\epsilon_{R,L_R}\le q_R\). NB22 is an exact deterministic boundary-budget rule, not an asserted effective bound on the resulting radius. In particular \(L_R=O(R)\), polynomial growth of \(L_R\), or a polynomial upper bound for \(b_L\) is not established here.

## 7. Binder certificates at a fixed normalized amplitude

We expose the Lee–Yang algebra to keep the inherited and new statements distinct. For a finite zero-field ferromagnet with positive source weights, the finite MR product is

\[
 Z(h)=\prod_j(1+a_jh^2),\qquad
 a_j>0,\quad\sum_ja_j=C/2,\quad
 \sum_ja_j^2=\delta C^2/6,
\]
\[
 Ch-M(h)=2h^3\sum_j\frac{a_j^2}{1+a_jh^2}.
 \tag{NB23}
\]

The summable zeros may be infinite even for a finite graph. The finite-source proof and its arbitrary positive real-weight scope are in MR; integer Gaussian weights are not required. Vanishing source weights follow by approximation on the fixed finite graph. Since \(a_j\le C/2\), NB23 gives

\[
 \frac{\delta C^2h^3}{3(1+Ch^2/2)}
       \le Ch-M(h)\le\frac{\delta C^2h^3}{3}.
\]

With probabilities \(p_j=2a_j/C\), convexity of \(a\mapsto(1+a h^2)^{-1}\) also gives

\[
 \frac{M(h)}{Ch}=\sum_j\frac{p_j}{1+a_jh^2}
       \ge\frac1{1+\delta Ch^2/3}.
\]

Consequently every positive response upper value \(U(h)\ge M(h)\) satisfies the credited certificate

\[
 \mathcal F_C(U;h):=
       3\left[\frac1{hU(h)}-\frac1{Ch^2}\right]_+
       \le\delta.
 \tag{NB24}
\]

These are exactly MR's all-amplitude bounds and NR27's reciprocal interface, with their constants shown. For \(X_R\), they pass from finite source/free boxes at each fixed \(R,h\) by the bounded-source argument in Proposition 2. No factorization for an unspecified limiting law or absence of a limiting Gaussian factor is assumed.

Let now \(U=\widehat M_{R,D}\), \(h=u/\sqrt{C_R}\), \(\epsilon=\epsilon_{R,D}\), and

\[
 \ell=\frac{\delta_R u^2}{3(1+u^2/2)},\qquad
 f=\frac{\widehat M_{R,D}(h)}{C_Rh}.
\]

NB23 and NB2 give \(0<f\le1-\ell+\epsilon e^{(1+\epsilon)u^2/2}\). Also

\[
 \mathcal F_{C_R}(\widehat M_{R,D};h)
       =\frac3{u^2}[1/f-1]_+
       \ge\frac3{u^2}[1-f]_+.
\]

The last inequality holds for all \(f>0\): when \(f\ge1\) both positive parts vanish, and when \(f<1\), \(1/f-1\ge1-f\). These observations prove NB3. This is a bound on the actual finite comparison transform NB11, without any guessed tanh envelope or affine linearization.

### Corollary 3. A finite quantitative recovery condition

At \(u=1\), if

\[
 \epsilon_{R,D}\le\frac{\delta_R}{9e},
 \quad\text{in particular if}\quad
 \frac{(A_{R,D}+T_{R,D})^2}{C_R}
                          \le\frac{\delta_R}{9e},
 \tag{NB25}
\]

then \(\mathcal F_{C_R}(\widehat M_{R,D};1/\sqrt{C_R})\ge\delta_R/3\).

**Proof.** The Binder range is \(0\le\delta_R\le1\), by the ordinary Wick bound and \(E X_R^4\ge C_R^2\). Thus \(\epsilon\le1\). NB3 gives a lower bound \(2\delta_R/3-3e\epsilon\ge\delta_R/3\). If \(\delta_R=0\), the assertion is the valid zero statement. \(\square\)

For fixed \(u>0\), the sufficient boundary amplitude is of order \(\sqrt{\delta_R C_R}\). The direct fixed-plus error estimate in Section 4 would require an amplitude of order \(\delta_R\sqrt{C_R}\) to guarantee comparable accuracy by that estimate. This states the gain supplied by the quadratic bound; it asserts no sharp optimal certificate constant.

### Corollary 4. A deficit-independent boundary-budget rule

Let \(L_R\) be NB22, or any finite integer-valued choice satisfying its inequality at every real \(R\). For each fixed \(u>0\), NB4 holds. More generally it holds whenever \(\epsilon_{R,L_R}=O(q_R)\), with a uniform implied constant.

**Proof.** Divide NB3 by \(\delta_R\). By the credited MR20 theorem, \(\delta_R/q_R\to\infty\); thus \(\delta_R>0\) for all sufficiently large real \(R\). Since \(q_R\to0\), the error

\[
 \frac{3\epsilon_{R,L_R}}{u^2\delta_R}
             e^{(1+\epsilon_{R,L_R})u^2/2}\longrightarrow0.
 \tag{NB26}
\]

This proves NB4. In particular, at \(u=1\), every fixed proportion below \(2/3\) is eventually recovered. Given any fixed \(\theta<1\), one may first choose one sufficiently small but positive **constant** \(u\) with \(1/(1+u^2/2)>\theta\); that constant amplitude then recovers proportion \(\theta\) for all sufficiently large real \(R\). No assertion uniform down to \(u=0\) is made. \(\square\)

This is more quantitative than the statement that finite boxes eventually approximate at each fixed \(R,h\): it specifies an explicit variance and boundary budget and an error at the actual amplitude \(h_R=u/\sqrt{C_R}\), with an all-real-scale relative conclusion. Its cost is visible in NB22. It does not convert MR's divergence over a vanishing scale into a positive Binder floor.

At any fixed \(D\) with \(\widehat C_{R,D}>C_R\), the certificate still vanishes at sufficiently small positive \(h\): indeed \(\widehat M_{R,D}(h)=\widehat C_{R,D}h+O(h^3)\). Removing the fixed-plus intercept has removed an order-zero obstruction, but there remains a linear-response covariance excess. NB25–NB26 pay that excess at a **fixed normalized** positive amplitude; they do not interchange the small-field and boundary limits.

## 8. Native finite domains with the original normalization

Let \(S\subset\mathbb Z^3\) be any finite nonempty induced set. Its spin law is the ordinary zero-field free law at the original \(\beta_c\). Retain

\[
 X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x,\quad
 C_{S,R}=E_SX_{S,R}^2,\quad r=\frac{C_{S,R}}{C_R}\in(0,1],
 \quad\delta_{S,R}=\frac{3C_{S,R}^2-E_SX_{S,R}^4}{2C_{S,R}^2}.
 \tag{NB27}
\]

For an integer \(L\ge1\), put \(D=S\cap\Lambda_L\). Apply the finite construction of Section 3 with source \(w_R\mathbf1_S\). Its boundary fields count only edges of \(S\) crossing from \(D\) to \(S\setminus D\); its tail is \(T_{S,R,D}=\sum_{S\setminus D}w_R\). There are no added vertices filling holes inside \(D\), and no coupling to vertices outside \(S\). Denote the comparison by \(\widehat M_{S,R,L}\), its variance by \(\widehat C_{S,R,L}\), and its **original-normalized** excess by

\[
 e_{S,R,L}=\frac{\widehat C_{S,R,L}-C_{S,R}}{C_R}\ge0.
 \tag{NB28}
\]

The following estimate is uniform in the finite set, its holes, and its disconnected components:

\[
 e_{S,R,L}\le
 \frac{[b_{L-m}+T_R(m)/W_R]^2}{q_R}
 \le\frac{[b_{L-m}+2^{3/2}e^{-m^2/(4R^2)}]^2}{q_R},
 \qquad 0\le m<L.
 \tag{NB29}
\]

**Proof.** Embed the native plus model on \(D\) in \(\Lambda_L\), initially adding missing spins with zero edges and fields. Its existing boundary field is at most the full cube's plus-boundary field, since each counted native crossing edge already crosses \(\Lambda_L\). Add the missing nonnegative internal edges and the remaining boundary fields. GKS bounds each native plus mean by the cube plus mean. The translated-cube argument of Section 6 then bounds each such mean for \(x\in S\cap\Lambda_m\) by \(b_{L-m}\). All other source weights, including those in \(S\setminus D\), sum to at most \(T_R(m)\). Thus \(A_{S,R,D}+T_{S,R,D}\le W_Rb_{L-m}+T_R(m)\). Apply the finite NB12 and divide by \(C_R=q_RW_R^2\).

This temporary graph enlargement is used only to bound the deterministic zero-field boundary mean. The comparison response \(\widehat M_{S,R,L}\) itself remains the **native** graph NB9 and retains all of \(S\)'s missing couplings. It does not use a completed response as an endpoint. \(\square\)

At the required physical amplitude \(h=u/\sqrt{C_R}\), the exact finite result gives

\[
 0\le\frac{\widehat M_{S,R,L}(h)-M_{S,R}(h)}{u\sqrt{C_R}}
       \le e_{S,R,L}e^{(r+e_{S,R,L})u^2/2}.
 \tag{NB30}
\]

The certificate uses \(C_{S,R}\) solely because the deficit being certified is that of the ordinary law on \(S\); the physical amplitude still uses \(C_R\). Applying the general NB3 calculation with \(C=C_{S,R}\), \(Ch^2=ru^2\), and relative excess \(e_{S,R,L}/r\) yields

\[
 0\le\mathcal F_{C_{S,R}}(\widehat M_{S,R,L};u/\sqrt{C_R})
        \le\delta_{S,R},
\]
\[
 \mathcal F_{C_{S,R}}(\widehat M_{S,R,L};u/\sqrt{C_R})
 \ge\left[\frac{\delta_{S,R}}{1+ru^2/2}
       -\frac{3e_{S,R,L}}{r^2u^2}
                          e^{(r+e_{S,R,L})u^2/2}\right]_+.
 \tag{NB31}
\]

For \(L_R\) from NB22, NB29 gives \(e_{S,R,L_R}\le q_R\) **simultaneously for every finite \(S\)**. Fix \(0<\eta<1\). Using the credited uniform MR19 theorem and \(r\ge\eta\) in NB31 therefore proves

\[
 \boxed{\quad
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \inf_{S:\,C_{S,R}\ge\eta C_R}
 \frac{\mathcal F_{C_{S,R}}(\widehat M_{S,R,L_R};u/\sqrt{C_R})}
      {\delta_{S,R}}
       \ge\frac1{1+u^2/2},\qquad u>0\text{ fixed}.
 \quad}
 \tag{NB32}
\]

Indeed the relative error is at most

\[
 \frac{3q_R}{\eta^2u^2\delta_{S,R}}
                          e^{(1+q_R)u^2/2},
\]

which tends uniformly to zero on that class. It is nonempty at fixed \(R\), as proved in MR by free-box exhaustion. Its deficits are eventually strictly positive by MR19, so the displayed ratios are well defined for sufficiently large \(R\).

The theorem can be evaluated on each realized \(S_n\) of the existing reflected-current construction. It is then a pathwise statement on \(r_{S_n,R}\ge\eta\), with the same physical inhomogeneous source on that ordinary finite graph. No current is tilted, no domain is resampled, and no Binder diagnostic of a domain-mixture law is substituted for \(\delta_{S_n,R}\). A new current probability estimate is not claimed here. The old retention probability and old MR divergence retain their existing source obligations.

## 9. An exact calibration of the squared boundary cost

The order \(B_D^2\) cannot be improved to \(o(B_D^2)\) for the whole finite native-comparison class using only the boundary amplitude. This can be checked analytically with fixed positive couplings.

Take \(S\) to be two disjoint chains, each with \(k\ge1\) edges, every edge having one fixed coupling \(\beta>0\). Put source weight one at each root and zero elsewhere. Let \(D\) remove the far endpoint of each chain. Write \(t=\tanh\beta\in(0,1)\) and \(q=t^{2k}\). In the original free law the two roots are independent fair spins, so

\[
 C_S=2,\qquad M_S(h)=2\tanh h.
\]

Conditioning each far endpoint to plus gives root mean \(t^k\). Thus \(T=0\), \(A_D=B_D=2t^k\), and \(V_D^+=2(1-q)\). After compression, conditioning on the common \(\eta\) makes the roots independent with means \(\eta t^k\). Their unconditional correlation is \(q\). Consequently

\[
 \widehat C_D=2+2q,\qquad
 \Delta C_D=2q=\tfrac12B_D^2,
\]
\[
 \widehat Z_D(h)=\cosh^2h+q\sinh^2h,
 \qquad
 \widehat M_D(h)-M_S(h)
    =\frac{2q\tanh h\,\operatorname{sech}^2h}
                {1+q\tanh^2h}.
 \tag{NB33}
\]

For every fixed \(h>0\), divide the last expression by \(B_D^2=4q\) and let \(k\to\infty\). The limit is \(\tfrac12\tanh h\,\operatorname{sech}^2h>0\). Thus a universally smaller order would fail even with a fixed edge coupling. The chains can be embedded as disconnected induced subgraphs of \(\mathbb Z^3\), and \(\beta\) may be \(\beta_c\).

This example has two hard source weights, not the prescribed full Gaussian source, and is not an asymptotic example for the original critical field. It calibrates the finite comparison theorem's boundary error only. No numerical enumeration was needed.

## 10. What remains unpaid and what was discarded

The missing original-model estimate is now visible as a comparison between \(B_{R,D}^2/C_R\), or more sharply \(\Delta C_{R,D}/C_R\), and the actual finite-amplitude nonlinear signal. NB3 supplies the exact quantitative transfer once that variance budget is known. NB22 achieves a small budget at some finite radius through critical continuity, but supplies no useful growth rate. The resulting relative recovery NB4 does not bound \(\delta_R\) below by a positive constant.

Several distinctions are essential for continuation.

* The source on the original side remains the full \(X_R\), and every final field amplitude is \(h w_R\). A cutoff appears only in the proved intermediate finite-volume passage. The exterior source mass is explicit in \(T\eta\); deleting it would change the upper comparison.
* The comparison sign \(\eta\) is free at zero field. Fixing it plus reintroduces a nonzero zero-field intercept. Averaging normalized positive-field plus and minus responses equally does not reproduce the correct comparison law.
* GHS controls the derivative of a truncated covariance in a **nonnegative field direction**. It was not used to claim truncated covariance monotonicity in bond couplings. The latter would not follow from the GKS step used in Proposition 1.
* The stronger guess \(\widehat M-M\le h(\widehat C-C)\) was not proved and is not used. The coefficient comparison proves the explicit exponential bound NB17. The initial derivative estimate retained an additional \(1+\widehat C h^2/2\) factor; retaining the actual denominator NB16 removes it rigorously.
* An independently considered route through FK source-mass coupling was recognized as already covered by B14 SF. Its general variance transport is credited; no new theorem is claimed for rediscovering it. The Wick increment and Lee–Yang remainder are likewise inherited inputs, not B19 novelties.
* The full common affine-family ceiling from B18 NR, and the homogeneous-field threshold and odd-incidence aggregation formulas of the bounded 3.3.2 intake, are already paid. No reoptimization, new homogeneous-field upper bound, or new aggregation lower bound is asserted.
* No three-dimensional polynomial upper bound on \(b_L\) is assumed. The coordinator's separate bounded primary check identified the dimension restriction in arXiv:2510.23423v2: its available polynomial/logarithmic upper statements are not three-dimensional inputs. This manuscript does not claim that the author independently read that full primary paper, or that one paper exhausts later literature.

The finite source/response route therefore gains a quadratic boundary budget and a relative certificate recovery theorem, but it still does not pay the original positive Binder gap, the native current boundary/bubble payment, or any construction of the target continuum field. The prescribed pure power, all-real-mesh law and all Schwartz mixed moments, non-Gaussianity, the complete scalar OS and clustering conditions, smooth separated kernels, and finite-admissible full Möbius covariance remain open.

## 11. Sources, read scopes, and authorship

The governing root guide, unit ENTRY, complete problem and frozen-input README were read. The newer remote guide at the initial frozen main was separately read in full and archived; the local older guide was not overwritten. AGENTS2 was not read. Only this branch's new B19 files were written.

The exact source identities, retrieved bodies and read scopes are in [the source record](../input/batch19-native-response-source-record.json), [the new peer intake](../input/batch19-native-response-peer-intake.json), [the selected primary record](../input/batch19-native-response-primary-record.json), and [the development note](../msg/batch19-native-response-development.md).

1. [B18 NR main](batch18-nonlinear-domain-response.md) and [complete final review](../msg/batch18-review-nonlinear-domain.md) were fully read. They supply the actual nonlinear starting point and the already paid affine/no-completion distinctions. B18's actual unit commit is `be2669237d69c9b6220a591b98db448486e17d41`.
2. [B14 SF main](batch14-spatial-field-transport.md) and [complete final review](../msg/batch14-spatial-field-transport-review.md) were fully read. The exact frozen Defect [Wick-increment main](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) and paired complete review were fully read from entries 4 and 5 of the existing B14 archive, including the final canonical correspondence. [CKI's finite normalized clock audit](../msg/batch12-clock-source-audit.md) was also fully read. These support NB6 in its finite arbitrary-coupling, repeated-label scope.
3. [B15 MR main](batch15-spatial-magnetic-response.md) and [complete final review](../msg/batch15-spatial-magnetic-response-review.md) were fully read. NB23–NB24 use its finite real-weight response algebra; NB26 and NB32 use precisely MR19–MR20 and their all-real-scale quantifiers. Its critical continuity and physical input remain credited external theorems within the scopes documented there.
4. Camia, Garban and Newman, [arXiv:1205.6610v5](https://arxiv.org/pdf/1205.6610), Theorem 3.6, gives the freshly checked general finite GHS statement. The PDF header was verified as version 5, 6 March 2015, after the versioned PDF URL initially failed. The entire original GHS paper proof was not newly audited. Only the finite inequality is adopted, and all uses are displayed in NB13 and the Section 4 comparison.
5. At frozen main `10ca00b79a25321da9d5e850f9a72963e11e7dde`, the complete 3.3.2 GWT, SAG and OIA mains were read for a bounded comparison with already paid Gaussian-width thresholds, annular gain, and aggregation integral. Their complete review bodies were fetched but only their headers read; no new result depends on those reviews. GWT's elementary Gaussian alias identity is restated and proved at NB20. No other theorem from these three mains is a premise.
6. At the same frozen main, 3.3.10's complete `output/batch-11.md` report was read for routing. Its five mathematical mains were not thereby treated as read proofs. The actual BW main is `work/bond-ward-response.md`; it and its complete review were subsequently read. BW26 is a two-cross-pairing covariance estimate on a finite ferromagnet. The BW1–BW30 body does not contain the boundary compression above. The report's upward FK and moment-budget work remains relevant prior-method background. This is a bounded source comparison, not a repository-wide priority claim.

The boundary construction, variance decomposition, derivative bound and certificate consequences were developed by this author before any independent review. The coordinator supplied source-routing and governance updates, and separately investigated the scope of a possible \(b_L\) rate; the coordinator supplied no proof step for this construction. The other B19 mathematical manuscripts were not read during formation. The complete manuscript and these records are to be frozen before the designated nonparticipant reviews them.

No old checker was rerun, no numerical theorem test or graph scan was used, and no precursor or other unit was edited. Python was used through `uv` only for file parsing, exact source identities and new artifact bookkeeping. The full original target remains open.
