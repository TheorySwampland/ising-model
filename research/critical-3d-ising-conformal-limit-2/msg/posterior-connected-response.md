# Single-field connected response

Date: 2026-10-06. Baseline: `0176eb4`. The root entry and input were read in full earlier in this task; old units remain read only. This follow-up investigates the mixed third response left open in [the cavity note](posterior-spatial-response.md). No commit is made.

## Finding

For an arbitrary zero-field pair ferromagnet, a signed external field supported at **one vertex** obeys the desired geometric three-point bound, even when the interaction graph has loops:

\[
\boxed{
|\kappa_{h\delta_v}(\sigma_x,\sigma_i,\sigma_j)|
\le2|\tanh h|\sqrt{G(x,i)G(x,j)G(i,j)}.}
\tag{1}
\]

Consequently, for the unchanged linear source \(U=\sum_x b_x\sigma_x\), with \(F_i=\sum_x|b_x|G(x,i)\),

\[
\boxed{
|\kappa_{h\delta_v}(U,\sigma_i,\sigma_j)|^2
\le4\tanh^2h\,F_iF_jG(i,j).}
\tag{2}
\]

For a true Gaussian observation of just that vertex, of precision \(s\), the expectation of the right side is at most \(4sF_iF_jG(i,j)\). This is a connected bound for the actual Bayesian channel in that single-observation experiment, not a numerical diagnostic or a tree-only statement.

It does not establish the corresponding bound for the complete plane record. The proof uses exact zero-field parity identities that fail once the other site fields are present. No iteration preserving the bound has been obtained. In particular, the fixed-physical-radius cavity martingale and the separate random-boundary spatial regularity remain uncontrolled.

## Exact one-field identity

Let \(\mu_0\) be a finite zero-field pair ferromagnet, retaining any hidden spins. Write

\[
t=\tanh h,\qquad G(a,b)=\mathbb E_0[\sigma_a\sigma_b],
\]

and let \(U_4(x,i,j,v)\) denote the zero-field fourth cumulant. Spin-flip symmetry and \(\sigma_v^2=1\) give

\[
\frac{d\mu_{h\delta_v}}{d\mu_0}=1+t\sigma_v,
\qquad
\mathbb E_h\sigma_a=tG(a,v),
\qquad
\mathbb E_h(\sigma_a\sigma_b)=G(a,b).
\]

Expanding the centered third moment therefore gives the exact formula

\[
\kappa_{h\delta_v}(\sigma_x,\sigma_i,\sigma_j)
=tU_4(x,i,j,v)+2t^3G(x,v)G(i,v)G(j,v).
\tag{3}
\]

For \(t\ge0\), the GHS inequality gives a nonpositive left side. Its first term is nonpositive by the zero-field Lebowitz inequality, and its second term is nonnegative. Hence

\[
|\kappa_{h\delta_v}(\sigma_x,\sigma_i,\sigma_j)|
\le t|U_4(x,i,j,v)|.
\tag{4}
\]

Negative \(h\) follows by global spin flip. The GHS use here is restricted to a nonnegative single-site field before that symmetry operation; it is not an assertion of a GHS sign under arbitrary signed fields. The positive-field covariance monotonicity consequence is stated explicitly in [Ding–Song–Sun, Remark 1.4](https://arxiv.org/html/2107.09243v3#S1).

## The geometric bound

Use the native current minimum-pair bound already used in [the matched covariance note](matched-reference.md#fourth-and-sixth-degree-on-a-plane):

\[
|U_4(x,i,j,v)|
\le2\min\{G(x,i)G(j,v),G(x,j)G(i,v),G(x,v)G(i,j)\}.
\tag{5}
\]

Let

\[
P=G(x,i)G(x,j)G(i,j),\qquad
Q=G(x,v)G(i,v)G(j,v).
\]

GKS applied to the two products \(\sigma_x\sigma_v\) and \(\sigma_i\sigma_v\) gives
\(G(x,v)G(i,v)\le G(x,i)\). The other two permutations consequently imply \(Q^2\le P\).

The product of the three quantities inside the minimum in (5) is \(PQ\le P^{3/2}\). Therefore their minimum is at most \(P^{1/2}\). Equations (4) and (5) prove (1), including the case of zero correlations by continuity. Repeated labels are allowed in the same algebra.

Contracting the source yields

\[
|\kappa_h(U,\sigma_i,\sigma_j)|
\le2|t|\sqrt{G(i,j)}
\sum_x|b_x|\sqrt{G(x,i)G(x,j)}.
\]

Cauchy–Schwarz with weights \(|b_x|\) proves (2). No Gaussian scaling assumption enters this finite lemma. Fixed-support finite free-box passage extends it to the critical free-state marginal with a single added site field.

## True single-channel average and plane scale

If only \(v\) is observed through \(Y_v=\sqrt{s}\sigma_v+Z_v\), its posterior field is \(H_v=\sqrt{s}Y_v\). Since the unobserved prior spin is symmetric,

\[
\tanh H_v=\mathbb E[\sigma_v\mid Y_v].
\]

Scalar Brownian filtering gives

\[
\mathbb E\tanh^2H_v
=\int_0^s\mathbb E(1-m_v(t)^2)^2\,dt\le s.
\]

Thus (2) implies the genuine averaged bound

\[
\mathbb E\left|\kappa_{H_v\delta_v}(U,\sigma_i,\sigma_j)\right|^2
\le4sF_iF_jG(i,j).
\tag{6}
\]

For a separated bulk source and plane covariance envelope with \(p=2\Delta\), \(F_i,F_j\le Ca^{p/2}\), so its right side is at most \(Csa^pG(i,j)\). This has the connected spatial factor missing from the minimum-covariance bound in the preceding cavity note.

The actual cavity filtration begins with the entire exterior plane record already supplied, and then reveals many interior coordinates. At almost every stage its posterior contains many site fields. Equations (3) and (6) do not apply to that posterior: its unmarked pair moments need not remain their zero-field values, its odd moments need not vanish, and the one-field likelihood is divided by \(1+t m_v\). Conditioning on the exterior data and applying (6) with the original \(G\) would therefore be invalid. Summing (6) over distinct single-observation experiments does not estimate the common posterior martingale.

## Check of the averaged monotonicity shortcut

For the actual coordinate Gaussian filtration, the exact identity is

\[
\frac{\partial}{\partial s_j}\mathbb E C_{Ui}^2
=\mathbb E T_{Uij}^2-2\mathbb E[C_{Ui}C_{Uj}C_{ij}].
\tag{7}
\]

A blanket nonpositive sign on the left is false even for a zero-field ferromagnet and true Gaussian observations. Consider a star centered at \(j\), with leaves \(x,i,k\), and edge correlations \(a,b,\rho\), respectively. Take \(U=\sigma_x\). After observing \(k\) perfectly, the hub has \(m=\rho\sigma_k\), \(v=1-\rho^2\), and conditional branch independence gives

\[
C_{Ui}=abv,\quad C_{Uj}=av,\quad C_{ij}=bv,
\quad T_{Uij}=-2abmv.
\]

Consequently, at zero added precision at \(j\),

\[
\frac{\partial}{\partial s_j}\mathbb E C_{Ui}^2
=2a^2b^2(1-\rho^2)^2(3\rho^2-1)>0
\quad\hbox{if }\rho^2>1/3.
\tag{8}
\]

Bounded convergence preserves strict positivity when the perfect observation of \(k\) is replaced by a sufficiently large finite Gaussian precision. Thus Bayesian averaging alone cannot supply the proposed sign. This counterexample does not settle a specialization to the small-operator, weak-plane experiment. Its role is only to prevent an unjustified unrestricted Nishimori monotonicity input in that specialization.

## Status

The single-field triangle bound is proved on arbitrary interaction graphs and has the exact source and plane normalization above. An extension to simultaneous signed fields or to the actual weak-record average has not been proved. The Gaussian branch has not been used to close that extension. The cavity's random-boundary spatial comparison remains a further independent issue, as already quantified in the preceding note. No SC or original critical-limit conclusion is claimed.

The finite identities and inequalities passed [fresh independent review](posterior-connected-review.md), including repeated labels, signed-source contraction, critical free-state passage, and the genuinely finite Gaussian-precision counterexample. No commit is made.
