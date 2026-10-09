> Publication encoding note — natural batch 26, Ising 3.3.5.
> The complete independent mathematical review below binds the original frozen author body,
> 17881 bytes / 385 LF, SHA256 e58f20be1a176a70764c7882edfb0e44ff8acde464afb56ed2cd7e1d8ce348ba.
> The canonical main repairs exactly three accidental carriage-return bytes in TeX roman-type
> distinct-index subscripts: each CR is replaced by the two ASCII bytes backslash and r.
> Its publication body is 17884 bytes / 385 LF,
> SHA256 1277de9a74c7444b84a0c58bd7379d5fc0356ff500d7117690f3306751869ae8, Git blob cfc40366fe32b3bf5f0853226c562f2be33778d9.
> No other author-body byte, hypothesis, formula, label or conclusion changes.
> The original main and review remain preserved byte for byte in the batch26 source record.
> This prefatory publication note is by root; the review below is unchanged.
> Exact encoding and identity checks are recorded by the separate report/source review,
> without being counted as an additional mathematical-review vote.

# Complete independent review of the weighted posterior star budget

2026-10-09 UTC. Ising 3.3.5. Reviewer: scale_review24 (/root/scale_review24). This is a complete independent, nonauthor, nonblind mathematical review of SW1–SW29. The manuscript authors are posterior_budget25 and root; root's development, scope and bookkeeping checks are author contributions.

## 1. Verdict, exact object and publication mapping

**PASS for SW1–SW29 in the exact frozen manuscript, with its stated finite-star, nonnegative-source and finite-nonnegative-rate hypotheses. No mandatory mathematical amendment was found.**

The reviewed object is [batch27-posterior-weighted-star-budget.md](posterior-weighted-star-budget.md).

| Identity | Value |
|---|---|
| UTF-8 bytes / literal LF | 17881 / 385 |
| SHA256 | e58f20be1a176a70764c7882edfb0e44ff8acde464afb56ed2cd7e1d8ce348ba |
| Git blob SHA-1 | 34f7f542523b6b3ad4d68d445f9a047fc8c7b964 |
| Freeze receipt | batch27-posterior-weighted-star-freeze.md |
| Receipt bytes / LF | 3623 / 36 |
| Receipt SHA256 | ac22ae4d7ef17abd06ee0e854927fbbaea5c6d62fbd1875e43571d3d8103ecf9 |
| Receipt Git blob | 781a59bd1ce3dc94095ea6cfead6ba92b2ac5fcd |

I personally read the complete manuscript, LF 1–385, and complete freeze receipt, LF 1–36, in complete untruncated outputs. I independently reconstructed the shared scalar formulas as well as the new weighted collision and source payments. The earlier ST review is not substituted for a derivation of SW.

The author body's historical draft label is batch 27. Root plans to publish the frozen ST and SW manuscripts and their independent reviews together as the natural batch 26 star research package in the same unit. This is a publication mapping, not a change to the author body, mathematical hypotheses, or verdict. The relative manuscript link already targets the intended canonical work/posterior-weighted-star-budget.md; this review is intended for work/review-posterior-weighted-star-budget.md.

SW4 proves a complete weighted tensor budget for every finite ferromagnetic star with arbitrary finite nonnegative observation rates at all physical vertices, including a positively observed center. SW6 proves its actual-output consequence at every finite strength. The original three-dimensional Gaussian-source PF18, PM22, CV28's original-lattice upper direction, and the original non-Gaussian conformal full scaling-limit target remain OPEN.

## 2. SW1–SW9: the center is the same physical spin

The physical variables are exactly \(S=\sigma_0,L_1,\ldots,L_n\), with one observation coordinate per vertex. The center is both the latent variable used to sum the star and the physical spin that may be observed. No new spin or second copy of its observation is introduced.

For an actual leaf,
\[
\sum_{L_i=\pm1}e^{(J_iS+h_i)L_i}
=2\cosh J_i\cosh h_i(1+Sr_i\tanh h_i).
\]
Multiplication over the leaves and summation over \(S=\pm1\) gives the first displayed expression for \(Z(h)\) in SW7. Factoring
\[
1+Sb=\sqrt{1-b^2}\,e^{S\operatorname{arctanh}b},
\qquad b=r_i\tanh h_i,
\]
then gives its logarithmic expression, including the one-half coefficient in \(g_i\) and
\[
C_J=(n+1)\log2+\sum_{i=1}^n\log\cosh J_i.
\]
The finite-coupling assumption gives \(|b|<1\). Every logarithm and inverse hyperbolic tangent used for an actual leaf is therefore well defined for every real field.

The assignments
\[
g_0=0,\quad v_0=h_0,\quad p_0=1,\quad
p_0'=p_0''=0,\quad r_0=1
\]
simply record the existing linear \(h_0\) term in the effective center field. There is no \(J_0\), added edge, infinite-coupling limit, or extra partition-function factor. The constant \(C_J\) still counts \(n\) actual leaves and the one physical center.

Applying the physical source derivative \(D_X=\sum_{i=0}^n a_i\partial_{h_i}\) gives SW9:
\[
E_hX=\sum_i a_ig_i'(h_i)+C(h)z,\qquad
C(h)=\sum_i a_ip_i,\quad
z=\tanh H,\quad c=\sum_i a_ir_i.
\]
In particular the central source coefficient occurs once as \(a_0p_0=a_0\). It is not added again as a separate latent source.

## 3. SW10–SW14: uniform derivatives, both covariance bounds and diagonals

For \(J_i>0\), the actual-leaf derivative satisfies
\[
p_i(h_i)=\frac{\sinh(2J_i)}{\cosh(2h_i)+\cosh(2J_i)}.
\]
Its maximum at zero is \(r_i\). The first derivative of \(\log p_i\) is
\[
-\frac{2\sinh(2h_i)}{\cosh(2h_i)+\cosh(2J_i)},
\]
with absolute value at most two. Its second derivative is the displayed negative expression in SW10, with absolute value at most four. Therefore
\[
0\le p_i\le r_i,\qquad |p_i'|\le2p_i\le2r_i,\qquad
|p_i''|\le8p_i\le8r_i.
\]
This bound is uniform as finite \(J_i\) grow, rather than losing a factor involving \((1-r_i^2)^{-1}\). Zero couplings are handled directly by \(p_i\equiv0\). At index zero the same inequalities hold directly for the constant \(p_0=1\). Source positivity gives \(0\le C(h)\le c\).

Differentiating \(\log\cosh H\) verifies SW11:
\[
B_2=1-z^2,\qquad B_3=-2z(1-z^2),\qquad
B_4=-2(1-z^2)(1-3z^2).
\]
Their stated bounds hold throughout \(-1\le z\le1\). In particular \(|B_4|\le2\); its sign is not fixed in a mixed field.

For distinct physical vertices, zero-field conditional leaf independence gives \(G_{ij}=r_ir_j\), including \(G_{0j}=r_j\), while \(G_{ii}=1\). Consequently
\[
F_i=a_i+r_i\sum_{j\ne i}a_jr_j
=cr_i+a_i(1-r_i^2).
\]
This verifies SW12 at every index. At the center it gives \(F_0=c\). It gives two different useful inequalities:
\[
F_i\ge cr_i,\qquad F_i\ge a_i.
\]
The second follows from the first expression for \(F_i\), not by discarding the diagonal source term in the second expression.

At arbitrary fields, actual leaves are conditionally independent given \(S\), with \(E_h[L_i\mid S]=g_i'+p_iS\). For a pair involving the center, use the identity \(S=S\) and \(p_0=1\). Thus
\[
\operatorname{Cov}_h(\sigma_i,\sigma_j)
=p_ip_j\operatorname{Var}_hS\quad(i\ne j).
\]
Expanding the source covariance gives exactly
\[
\operatorname{Cov}_h(X,\sigma_i)
=a_i\operatorname{Var}_h\sigma_i+
p_i\operatorname{Var}_hS\sum_{j\ne i}a_jp_j.
\]
The nonnegative source coefficients, variances at most one, and \(p_j\le r_j\) prove \(0\le\operatorname{Cov}_h(X,\sigma_i)\le F_i\). SW13 is therefore a direct finite-star calculation; no new general Ising covariance theorem is required.

For any one binary physical coordinate, conditioning \(X\) on it gives \(E_h[X\mid\sigma_i]=A+B\sigma_i\), with coefficients independent of \(h_i\). Since \(m_i'=1-m_i^2\),
\[
m_i'''=(6m_i^2-2)(1-m_i^2).
\]
Three field derivatives prove
\[
U_{iii}=(6m_i^2-2)\operatorname{Cov}_h(X,\sigma_i).
\]
The coefficient has absolute value at most four, including at the physical center. Multiplying its squared bound by \(q_i^3\) and summing proves SW14 with \(16D\), where \(D=\sum_iq_i^3F_i^2\). No source or observation diagonal has been omitted.

## 4. SW15–SW16: all initial collision types, including the center

At zero field, the derivative values \(p_i=r_i\), \(p_i'=0\), \(p_i''=-2r_i(1-r_i^2)\), \(B_2=1\), \(B_3=0\), and \(B_4=-2\) hold for every physical index. At index zero the second-derivative identity is \(0=0\), not a limiting leaf formula.

For three distinct physical indices, differentiating the exact partition function gives
\[
\partial_i\partial_j\partial_k\log Z=p_ip_jp_kB_3.
\]
For \(i\ne j\), the repeated derivative gives
\[
\partial_i^2\partial_j\log Z=p_i'p_jB_2+p_i^2p_jB_3.
\]
Applying \(D_X\) and substituting the zero-field values yields
\[
U_{iii}(0)=-2F_i,\qquad
U_{iij}(0)=-2F_ir_ir_j,\qquad
U_{ijk}(0)=-2cr_ir_jr_k.
\]
In the two-equal class the covariance label is the repeated index \(i\). The extra repeated-source term combines with \(cr_i\) to produce the full \(F_i=cr_i+a_i(1-r_i^2)\).

For explicit center checks, with the remaining displayed leaf indices positive,
\[
U_{000}(0)=-2c,\quad
U_{00j}(0)=-2cr_j,\quad
U_{ii0}(0)=-2F_ir_i,\quad
U_{0ij}(0)=-2cr_ir_j\quad(i\ne j).
\]
These agree with the general formulas using \(r_0=1,F_0=c\). They also follow directly from the zero-field fourth-moment formula. For example, for a repeated center and a unique leaf, the source-at-center contribution is \(-2r_j\), the source-at-that-leaf contribution is \(-2r_j^2\), and another leaf source contributes \(-2r_\ell r_j\). Their source contraction is \(-2cr_j\). Thus repeated observations of one physical coordinate have not been mistaken for distinct copies.

The exact rate weights are determined by the three observation slots, not by the source leg:

| Observed pattern | Squared weight | Ordered count and initial contribution |
|---|---|---|
| \(i,i,i\) | \(q_i^3\) | One per \(i\), giving \(4D\) |
| \(i,i,j\), \(i\ne j\) | \(q_i^2q_j\) | Three placements of the unique index, giving \(12\sum_{i\ne j}q_i^2q_jF_i^2r_i^2r_j^2\) |
| \(i,j,k\) distinct | \(q_iq_jq_k\) | The ordered sum contains all six permutations, giving \(4c^2S_3\) |

With \(x_i=q_ir_i^2\), this proves SW16 exactly. In particular the two-equal rates cannot be interchanged or replaced by a symmetric rate independent of which coordinate repeats.

## 5. SW17–SW19: weighted collision control

The definitions are
\[
K_1=\sum_iq_ir_i^2,\quad
K_2=\sum_iq_i^2r_i^2,\quad
K_3=\sum_iq_i^3r_i^2,\qquad
A_m=\sum_i a_i^2r_i^2q_i^m.
\]
The separate definition \(A_0=\sum_i a_i^2r_i^2\) avoids any use of \(0^0\). All sums include the center, and \(x_i=q_ir_i^2\le q_i\) remains valid there as equality.

The source and diagonal bounds give
\[
A_0\le c^2,\qquad
D\ge c^2K_3,\qquad
D\ge\sum_i a_i^2q_i^3\ge A_3.
\]
These two lower bounds on \(D\) are both valid and both needed. They are used separately with their displayed coefficients; the proof does not assert the stronger and generally unavailable inequality \(D\ge c^2K_3+A_3\).

For the first weighted collision bound, the case \(K_1=0\) makes \(K_2,K_3,S_3\) zero. Otherwise weighted Cauchy–Schwarz gives
\[
K_2^2\le K_1K_3.
\]
If \(K_2\ge K_1^2/4\), then \(4K_3\ge4K_2^2/K_1\ge K_1K_2\). If \(K_2<K_1^2/4\), the exact occurrence expansion and \(x_i^2\le q_ix_i\) give
\[
\begin{aligned}
S_3
&=K_1^3-3K_1\sum_i x_i^2+2\sum_i x_i^3\\
&\ge K_1^3-3K_1K_2
>K_1^3/4
>K_1K_2.
\end{aligned}
\]
This proves \(K_1K_2\le4K_3+S_3\), including the threshold case through the first branch. Only \(K_1>0\) is divided by.

The same exact expansion gives
\[
K_1^3
\le S_3+3K_1\sum_i x_i^2
\le S_3+3K_1K_2
\le12K_3+4S_3.
\]
Both inequalities of SW19 are therefore valid without a bound on the number of vertices, on individual rates, or on a trace. Their degree in the rates is three throughout.

## 6. SW20–SW22: all three unequal-rate source payments

Hölder applied with weights \(a_i^2r_i^2\) gives
\[
A_1\le A_3^{1/3}A_0^{2/3}\le A_3^{1/3}c^{4/3},
\qquad
A_2\le A_3^{2/3}A_0^{1/3}\le A_3^{2/3}c^{2/3}.
\]
These are inequalities for nonnegative finite sums and remain valid when any factor vanishes. Let \(B=c^2S_3\). The first source term is paid by
\[
\begin{aligned}
A_1K_1^2
&\le A_3^{1/3}(c^2K_1^3)^{2/3}\\
&\le\tfrac13A_3+\tfrac23c^2K_1^3\\
&\le\tfrac13D+\tfrac23(12D+4B)
=\tfrac{25}{3}D+\tfrac83B.
\end{aligned}
\]
The second is
\[
\begin{aligned}
A_2K_1
&\le A_3^{2/3}(c^2K_1^3)^{1/3}\\
&\le\tfrac23A_3+\tfrac13c^2K_1^3\\
&\le\tfrac23D+\tfrac13(12D+4B)
=\tfrac{14}{3}D+\tfrac43B.
\end{aligned}
\]
The weighted arithmetic-geometric-mean coefficients are different in these two inequalities, exactly as required by the Hölder exponents.

For the third source term, \(A_1^2\le A_0A_2\le c^2A_2\) and \(K_2^2\le K_1K_3\) yield
\[
\begin{aligned}
A_1K_2
&\le\sqrt{(A_2K_1)(c^2K_3)}\\
&\le\tfrac12(A_2K_1+c^2K_3)\\
&\le\tfrac12\left(\tfrac{14}{3}D+\tfrac43B+D\right)
=\tfrac{17}{6}D+\tfrac23B.
\end{aligned}
\]
Finally \(c^2K_1K_2\le4D+B\). This verifies SW20–SW22, including every coefficient. There is no remaining uncontrolled source moment or rate-dependent multiplier. The proof pays \(A_1K_2\) separately; it does not identify it with \(A_2K_1\).

## 7. SW23–SW26: all mixed source derivatives and rate weights

For three distinct physical indices, applying the source derivative to \(p_ip_jp_kB_3\) gives
\[
U_{ijk}=Cp_ip_jp_kB_4+
B_3(a_ip_i'p_jp_k+a_jp_j'p_ip_k+a_kp_k'p_ip_j).
\]
The \(C\) term contains all source legs through \(D_XH=C\). The remaining three terms arise when the source differentiates a coinciding observed coefficient. If an observed index is zero, the corresponding coefficient is one and its derivative is zero, exactly as this formula says. Mixed derivatives kill the single-coordinate terms \(\sum g_i\), including the identically zero \(g_0\).

The uniform bounds give
\[
|U_{ijk}|\le[2c+4(a_i+a_j+a_k)]r_ir_jr_k.
\]
Squaring first gives \(8c^2+32(a_i+a_j+a_k)^2\), and then \(8c^2+96(a_i^2+a_j^2+a_k^2)\), after the product of correlations is extracted. Multiplication by \(q_iq_jq_k\) converts that product into \(x_ix_jx_k\). Each of the three symmetric source-position sums is at most \(A_1K_1^2\). Their total coefficient is therefore \(3\cdot96=288\), proving SW24.

For \(i\ne j\), applying the source derivative to the repeated preliminary derivative gives exactly
\[
\begin{aligned}
U_{iij}={}&C(p_i'p_jB_3+p_i^2p_jB_4)\\
&+a_i(p_i''p_jB_2+2p_ip_i'p_jB_3)\\
&+a_j(p_i'p_j'B_2+p_i^2p_j'B_3).
\end{aligned}
\]
The \(a_i\) and \(a_j\) groups are distinct. The coefficient two comes from differentiating \(p_i^2\); another occurrence of a coinciding source is already represented in \(C\). Together these are all source-leg contributions, not an arbitrary choice of only one representative.

The two center placements explicitly reduce to
\[
U_{00j}=Cp_jB_4+a_jp_j'B_3\quad(j\ge1),
\]
\[
U_{ii0}=C(p_i'B_3+p_i^2B_4)
+a_i(p_i''B_2+2p_ip_i'B_3)\quad(i\ge1).
\]
At a repeated center, the unique-leaf source term remains. At a unique center, the repeated-leaf source terms remain. The terms that vanish do so because \(p_0'=p_0''=0\), not because an observation or source leg has been suppressed. Likewise \(U_{000}=CB_4\), and a distinct triple \(0,i,j\) retains the two leaf coefficient derivatives.

The two terms in the \(C\) group have bounds \(4c\,r_ir_j\) and \(2c\,r_ir_j\); those in the \(a_i\) group have bounds \(8a_i\,r_ir_j\) each, and those in the \(a_j\) group have bounds \(4a_j\,r_ir_j\) each. The inequalities \(r_i^2\le r_i\) used here include \(r_0=1\). This proves
\[
|U_{iij}|\le(6c+16a_i+8a_j)r_ir_j.
\]
Squaring three terms and including the three placements of the unique index produces the factor nine. The observation weight is \(q_i^2q_j\), so
\[
q_i^2q_jr_i^2r_j^2=q_ix_ix_j.
\]
The three resulting sums are bounded separately as follows:

| Coefficient group | Weighted sum before its bound | Upper bound |
|---|---|---|
| \(36c^2\) | \(\sum_{i\ne j}q_ix_ix_j\) | \(K_2K_1\) |
| \(256a_i^2\) | \(\sum_{i\ne j}a_i^2q_ix_ix_j\) | \(A_2K_1\) |
| \(64a_j^2\) | \(\sum_{i\ne j}a_j^2q_ix_ix_j\) | \(A_1K_2\) |

Thus SW26 has the coefficients \(324,2304,576\), with precisely the displayed different source weights. Interchanging \(i,j\) does not make the last two sums equal at unequal rates, and the manuscript does not merge them.

## 8. SW27–SW28: the constant 4024

The diagonal, two-equal and all-distinct classes exhaust the entire physical observed tensor. Adding their upper bounds gives
\[
\mathcal T_q(h)\le
16D+8B+288A_1K_1^2+324c^2K_1K_2+
2304A_2K_1+576A_1K_2.
\]
Substituting the separately verified payments yields:

| Term | Coefficient of \(D\) | Coefficient of \(B\) |
|---|---:|---:|
| Direct terms | 16 | 8 |
| \(288A_1K_1^2\) | 2400 | 768 |
| \(324c^2K_1K_2\) | 1296 | 324 |
| \(2304A_2K_1\) | 10752 | 3072 |
| \(576A_1K_2\) | 1632 | 384 |
| Total | 16096 | 4556 |

The first total is \(16+2400+1296+10752+1632=16096\); the second is \(8+768+324+3072+384=4556\). Since \(16096=4\cdot4024\) and \(4556\le16096\),
\[
\mathcal T_q(h)\le16096D+4556B
\le4024(4D+4B)\le4024\mathcal T_q(0).
\]
The last step uses the exact nonnegative initial two-equal contribution of SW16. It is valid to leave this additional budget unspent. The constant is not sharp, but it is independent of graph size, couplings, nonnegative source, finite rates and real fields, as claimed.

## 9. SW4–SW6: actual observations, omitted coordinates and all strengths

The physical Gaussian observation has conditional likelihood
\[
\exp\left\{\sum_i\sqrt{uq_i}\,Y_i\sigma_i
-\frac u2\sum_iq_i\sigma_i^2\right\}.
\]
Every physical spin squares to one, including the center, so the quadratic term is the spin-independent constant \(-u\sum_iq_i/2\). Keeping the actual normalizer gives precisely the original star with fields \(h_i=\sqrt{uq_i}\,Y_i\). There is no change to a Gaussian surrogate spin law or to an independently sampled field distribution.

For \(s_i=\sqrt{q_i}\sigma_i\), multilinearity gives
\[
|\kappa_4(X,s_i,s_j,s_k)|^2
=q_iq_jq_k|\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)|^2
\]
with the same rule for repeated indices. Thus SW3 is exactly the complete observed fourth-square norm in the PF convention. The pointwise inequality holds at every output record; its constant is independent of that record. Taking its expectation and dividing by the unchanged prior \(6V\), when \(V>0\), proves SW6 at every finite \(u\ge0\).

This argument needs neither \(\rho\le1\), source adaptation, nor a small-strength curvature condition. It proves the posterior budget directly; it does not assume a criterion intended to bound it. The finite graph, finite rates and fixed source make \(\mathcal T_q(0)\) finite, so the pointwise bound also pays integrability of its output average.

Restricting the observations by setting some rates to zero leaves those physical spins and all source coefficients in the prior. Their zero-rate outputs are independent noise and can be omitted from the conditioning. This is an observation restriction on the same spin law, not deletion of those vertices or replacement by another star.

## 10. Zero cases and SW29's adapted family

The proof does not divide by a rate, correlation, source coefficient, \(c\), \(D\), or initial tensor. In SW19 only \(K_1>0\) is divided by, after the zero case has been separated. Hölder, Cauchy–Schwarz, fractional nonnegative powers and arithmetic-geometric mean apply directly when some factors vanish.

Consequently zero couplings, zero source coefficients, zero rates and zero initial tensor are included. If \(K_1=0\), then every \(x_i=0\), so \(K_2,K_3,S_3\) and the positive-order \(A_m\) that arise in the weighted products vanish. The diagonal \(D\) can still be positive for an observed uncoupled source leaf; it remains separately controlled by SW14. Thus the zero-\(K_1\) case does not require or assert \(D=0\).

If all rates vanish, the weighted tensor is zero. If \(\mathcal T_q(0)=0\), the proof directly forces \(\mathcal T_q(h)=0\). At strength zero the observations are independent noise and \(\mathcal Q_4(0)=J_3\). If \(n=0\), the physical model consists of the one center spin: all mixed sums are empty and \(U_{000}=a_0B_4\), consistent with the theorem. If all source coefficients vanish, the unnormalized theorem reads zero on both sides; normalized statements correctly require \(V>0\).

For SW29, a nonzero nonnegative source has some \(a_i>0\), and \(F_i\ge a_i\) implies
\[
0<\lambda=\max_iF_i<\infty.
\]
The rates \(q_i=a_i/\lambda\) satisfy \(q_iF_i\le a_i\). On the support where \(a_i>0\), let \(z_i=\sqrt{a_i}>0\). Direct multiplication gives
\[
(Az)_i=\frac{\sqrt{a_i}}{\lambda}\sum_j a_jG_{ij}
=\sqrt{a_i}\frac{F_i}{\lambda}\le z_i.
\]
The matrix \(A\) is symmetric, positive semidefinite and entrywise nonnegative. The positive-vector Schur bound therefore gives \(\|A\|_{\rm op}\le1\). For example its upper quadratic bound follows by applying \(2|v_iv_j|\le v_i^2z_j/z_i+v_j^2z_i/z_j\) in the matrix sum. Zero-source coordinates have zero rates and zero rows, so restricting to this support and restoring them introduces no division by zero.

The central rate can be positive, and leaf rates can be unequal. The finite-source variance is positive for any nonzero nonnegative source, since finite couplings give positive prior probability to every spin configuration. This verifies the stated adapted subfamily, without turning the special rate prescription into a hypothesis of SW4 or SW6. Its geometry and source remain those of a finite star, not the original lattice Gaussian experiment.

## 11. Sources and actual reading boundaries

The mathematical proof is self-contained in the current body. The exact partition function, center representation, covariance bounds, collision formulas, weighted source estimates and budget closure were independently reconstructed above. The classical scalar inequalities are applied explicitly with their required nonnegative weights; no unread primary or peer theorem is a new premise.

Fresh context reads in this task were limited to:

| Context body | Fresh range | Bytes / LF | SHA256 |
|---|---|---:|---|
| Own posterior-fourth-budget.md | LF 125–152, the finite derivative and \(1/(6V)\) budget convention | 16351 / 251 | faeb3f00d8b2aead4a1ed4ec728edf70f35e81b3c51af4d7d565d121230f954c |
| Frozen batch25-posterior-martingale-budget.md | LF 390–410, PM22's original moving-source scope | 44596 / 857 | bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e |

PF and PM had each previously been read in full in their respective batch25 background/review tasks. Those historical complete reads are not presented as fresh full reads here. Their current byte identities were checked, and neither body was modified.

The preceding ST manuscript, 14752 B / 313 LF, SHA256 ac7e4f50f2347c709cebd9a20a2d7913091c63809097d3896c40f81d5a1cf4c6, had been independently read and reviewed in full immediately before this task. Its frozen body and review identities were checked unchanged. ST supplies the smaller constant 1030 on its common-leaf-rate, no-positive-center-rate subfamily. SW's scalar formulas and new weighted steps are established here independently, and its larger constant accompanies the expanded observation scope.

I did not freshly read ST's body again, primary papers, peer bodies or reviews, CV, FD, UC, PT, PE, their ancestors, a batch24 scale manuscript, or any developing author draft. No ST PASS label, author algebra check, or unread ancestor is counted as a substitute for this SW review. No additional completed local SW cross-check or full-review vote is asserted.

The source ledger records exact paths, Git blob identities, historical versus current reading ranges, and the planned draft27-to-natural-batch26 publication mapping. No fresh remote commit authentication or repository-wide/literature-wide priority audit was performed. All research units have equal standing as mathematical sources.

## 12. Final disposition and execution record

**Required amendments: none.** SW1–SW29 are accepted in the exact frozen body. This includes the same physical observed center, all ordered collisions, arbitrary finite unequal rates, both diagonal payments, all three weighted source terms and the constant 4024. It establishes the actual finite-star posterior budget itself at positive strength.

A general finite-graph theorem, a signed-source version, a new infinite-volume theorem, the original Gaussian-source PF18, original PM22, CV28's original-lattice upper direction, and the original complete non-Gaussian conformal scaling-limit conjunction have not been established by this manuscript and remain outside this PASS.

The root AGENTS.md was fully read earlier and its unchanged identity was checked again; AGENTS2.md was not read. Mathematical programs, numerical or symbolic experiments, enumeration, simulation, quadrature and legacy checker runs: zero. Python was invoked only through uv for source parsing and byte/LF/hash metadata. These identity checks are not evidence for the mathematics.

Only the permitted batch27 review and source-ledger scratch files were written. The author manuscript, frozen batch25/26 bodies and reviews, repository, peer files and remote state were left unchanged. The ledger binds this finalized review's hash without containing its own hash; the review does not contain a hash of the ledger.
