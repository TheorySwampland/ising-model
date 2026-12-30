# Read-only refresh: native path capacity at e31752d27c01

Reviewed 2026-10-06 by the independent conformal/source agent. Remote commit: e31752d27c01e6aeeb1c8fe7573df25caf94681d, following the shared c8ac106ba236503f83ff2ba1a2a5f5a5c7fdcc23 baseline. No peer file was changed. The review below checks the mathematical argument and its primary hypotheses; the peer finite checker was not rerun.

**Verdict: the stated all-scale lower relation passes this independent proof review.** It is a quantitative lower relation for the actual critical lattice defect, not a nonzero limiting defect, a Gaussian exclusion, or a conformal-invariance result. The adopted native/independent-augmented comparison is correctly distinguished from a two-augmented experiment.

## 1. Exact pinned sources

All three new peer files were fetched in full from the specified commit:

| File | Git blob |
|---|---|
| [pro/work/native-path-capacity-defect.md](https://github.com/TheorySwampland/ising-model/blob/e31752d27c01e6aeeb1c8fe7573df25caf94681d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-path-capacity-defect.md) | 8c0fd008f44f659f1cf3df358c831c3999c56af7 |
| [pro/work/review-native-path-capacity-defect.md](https://github.com/TheorySwampland/ising-model/blob/e31752d27c01e6aeeb1c8fe7573df25caf94681d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-native-path-capacity-defect.md) | 18955a1c590d89e17c0234eb9f9d009a29dda819 |
| [pro/input/sources/native-path-capacity-defect.json](https://github.com/TheorySwampland/ising-model/blob/e31752d27c01e6aeeb1c8fe7573df25caf94681d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/native-path-capacity-defect.json) | 41b77f4ba37209194964f241786e7095ac9b59f8 |

The finite adopted comparison was independently fetched in full at the earlier pin:

| File | Commit | Git blob |
|---|---|---|
| [unit-2/msg/native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) | 21bffd256553e5c1d07b0ba5a71c80418b238a84 | 2054dd3117b45bc616415c53e01df5fb7f92c416 |

Only its finite comparison through equations (7)--(10) is needed. Its later mass, boundary-exponent, and infinite random-domain arguments are not premises of the new path theorem.

The primary source [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) was reopened at Proposition A.3 and its finite switching/deletion proof, equations (A.10)--(A.16), and at Theorem 5.6 and its proof, equations (5.24)--(5.35). MMS Proposition 5.1, equation (5.3), and critical upper/lower equations (5.37), (5.39), are the same previously audited actual-lattice inputs. No four-dimensional limit theorem is imported. The stated two-visit proof does not extend to three or more visits; the new argument uses only one and two.

## 2. What the theorem says

In the prescribed infinite-volume free critical nearest-neighbor state on \(\mathbb Z^3\), let
\[
g(n)=G(ne_1),\qquad L_N=1+2\sum_{j=1}^Ng(j),\qquad
M_N=\sum_xf(x/N)\sigma_x,\qquad V_N=\mathbb E M_N^2,
\]
\[
\delta_N=\frac{3V_N^2-\mathbb E M_N^4}{2V_N^2}.
\]
For every fixed nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), the peer proves
\[
\delta_N\ge c_f\,\frac{Ng(N)}{L_N}
\tag{R1}
\]
at every sufficiently large integer \(N\). The source profile is unchanged, all repeated marks remain, and the denominator uses the original infinite-state variance.

The actual bounds \(g(N)\ge cN^{-2}\), \(L_N\le C\log(2+N)\) imply the weaker but explicit unconditional consequence
\[
\delta_N\ge \frac{c_f'}{N\log(2+N)}.
\tag{R2}
\]
This is merely a consequence of the displayed relation, not a claim that it is the strongest existing lower bound. Both (R1) and (R2) can tend to zero.

## 3. Source-sector and avoidance audit

For a finite free ferromagnetic graph, the original ordered source-pair laws have weights \(w_aw_bG(a,b)/V_w\) and \(v_cv_dG(c,d)/V_v\). A pair with zero \(G(a,b)\) contributes zero. Repeated labels have empty source parity but retain a marked vertex. The physical defect equals the probability that the two marked components meet in the union of the original two currents.

After conditioning on the complete marked odd component \(S\) of the first current, set \(D=H\setminus S\), \(t=V_D/V_v\), and let \(A_D\) be the correctly normalized source-plus-vacuum experiment on \(D\). A second full-\(H\) augmented experiment is independent of this native record.

For a complete augmented component \(T\subset D\), the partition-ratio definitions in the notes give \(a(T)>0\) and
\[
b(T)=\prod_{e:T\leftrightarrow S}\operatorname{sech}K_e\in(0,1].
\]
The count-resolved component factorization gives
\[
1-h=t\,\mathbb E_{A_D}a^2,\qquad
1-\rho=t\,\mathbb E_{A_D}(ab).
\tag{R3}
\]
The first formula contains two full component partition factors because both augmented currents are on the larger domain. The second comes from a source switch on the physical nonmeeting submeasure. The source normalizer is exactly \(t\); even first-current crossings surviving the conditioning contribute \(b\). Dropping those crossings before deriving (R3) would alter the law.

For \(t>0\), Cauchy--Schwarz and \(b\le1\) imply
\[
1-h\ge t(\mathbb E a)^2
\ge \frac{(1-\rho)^2}{t}\ge(1-\rho)^2.
\]
Thus \(h\le2\rho-\rho^2\), and averaging gives
\(\theta_{\rm na}\le2\delta_{w,v}-\delta_{w,v}^2\le2\delta_{w,v}\).
When \(V_D=0\), the diagonal terms in \(V_D\) force all positive \(v\)-sites into \(S\); \(h=\rho=1\) handles that branch. The upper comparison does not need the stronger even-partition inequality \(a\le b\). It also does not compare two augmented components.

## 4. Capacity and path audit

The source-averaged ADC identities on the same finite graph are
\[
\mathbb P(x\in K)=F_v(x)^2/V_v,\qquad
\mathbb P(x,y\in K)\le2G_H(x,y)F_v(x)F_v(y)/V_v.
\tag{R4}
\]
They follow by summing each ordered pair with its original \(G/V_v\) weight, which cancels the fixed-pair denominator. The diagonal remains; its factor two is only a relaxation. The finite proof of ADC A.3 uses switching, finite component factorization, and ferromagnetic deletion comparison, so it applies to the finite graph used here before any translation-invariant limit.

For a nonnegative trial \(c\) supported on \(S\), set \(Y=\sum_xc_x1_{\{x\in K\}}/F_v(x)\), after removing zero-\(F_v\) coordinates. Removing them leaves the numerator unchanged and cannot increase the energy. The second-moment bound gives
\[
\mathbb P(K\cap S\ne\varnothing)
\ge\frac{1}{2V_v}
\frac{(\sum_xc_xF_v(x))^2}{\sum_{x,y}c_xc_yG_H(x,y)}.
\]
If the numerator is zero, this inequality is trivial and no division by \(\mathbb E Y^2=0\) is needed. Taking the supremum and combining with the upper comparison yields exactly the factor \(1/(4V_v)\) in the peer capacity certificate.

The geometric selection is valid for every actual native record with separated marks. Its odd-edge component contains a nearest-neighbor connecting path by source parity. Stop a selected path at its first visit to the max-norm radius-\(r\) boundary, choose a signed coordinate attaining \(r\), and keep its first vertex at each coordinate level \(j=0,\ldots,r\). Every selected vertex remains inside the radius-\(r\) cube. Their coordinate differences give
\[
|x_j-x_k|_\infty\ge |j-k|.
\]
Consequently their correlation energy is at most
\((r+1)[1+2\sum_{j=1}^r g(j)]\). No path-index distance is substituted for Euclidean distance. The selection depends only on the first record, so the independent augmented query and its conditional second-moment estimate remain valid.

## 5. All-scale and infinite-state audit

The positive plateau exists because the fixed source is smooth, nonnegative, and nonzero. The two radius-\(r\) source cubes centered four \(r\) apart have max-norm gap at least \(2r\) and pairwise \(\ell^1\) distance at most \(10r\). With \(r=\lfloor\alpha N\rfloor\), \(\alpha\le1/20\), the nearest-integer rounding error fits within the prescribed plateau for sufficiently large \(N\).

On the first-exit region, the potential lower bound is \(m\chi_r\). The unnormalized mass of the separated ordered pair event is at least
\[
m^2(2r+1)^6g(10r).
\]
It is not divided by its own event probability. That fact matters: conditioning the source law on long pairs would otherwise create a false order-one lower bound.

Apply the finite certificate first to genuine outer free boxes. Their covariances are upper bounded by the infinite free covariance, so the infinite axial \(g\) is a permissible energy envelope. Their actual finite source laws, potentials, and variances remain in all lower-bound factors. At fixed \(N\), ordinary convergence of finitely many spin correlations passes the certificate, including the finite minimum of the potential, to the prescribed state. This passage does not need an infinite-path limit or random-hole uniqueness.

The sliding infrared theorem gives, at this fixed critical model,
\[
V_N\le C_fN^3\chi_N,\qquad
\chi_r\ge K^{-1}(r/N)^2\chi_N.
\]
The theorem's \(\beta_c^{-1}\) factor is absorbed in the model-dependent constant. Its primary proof first works below criticality and then uses continuity for the critical passage. This is an all-scale comparison, not a selected-regular-scale input. Substitution in the explicit capacity bound cancels \(\chi_N^2\), leaves \(r^7/N^6\asymp N\), and uses \(g(10r)\ge g(N)\), \(L_r\le L_N\). This verifies (R1).

I also checked the claimed conditional power consequence and separated-label loss. For \(1<p<3/2\), axial summability makes \(L_N\) bounded and yields \(N^{1-p}\). Cross pairing in the four-point upper bound gives the stated close-label loss \(O(((s+1)/N)^3)\), so \(s\asymp N^{(4-p)/3}\) can retain that vanishing lower bound. This separation shrinks in physical units. The unrelated comparison of the boundary exponents is not needed to certify (R1).

## 6. Why current regularity does not close the gap

The source-normalized certificate identifies an exact sufficient target:
\[
\mathbb E_{Q_w}\mathcal C_H(w;S)\ge cV_w.
\tag{R5}
\]
Since \(0\le\mathcal C_H(w;S)\le V_w\), this is equivalent, up to constants, to an order-one probability of capacity comparable to \(V_w\). It is a condition on the original native law, not on the capacity of an independently augmented replacement.

Under a two-sided power law with \(p>1\), inside a fixed source-scale box the source potential has size \(N^{3-p}\) and \(V_w\) has size \(N^{6-p}\). An unweighted correlation capacity of order \(N^p\) there is a sufficient witness for (R5). The forced transversal gives only order \(N\). Its exact missing factor is \(N^{p-1}\).

The actual relative-gradient estimate from [adaptive-spectral-regularity.md](../work/adaptive-spectral-regularity.md) does not change that capacity budget. Even the stronger scalar regularity \(g(n+1)/g(n)=1+O(n^{-1})\) is compatible with \(g(n)=(1+n)^{-p}\), for which \(Ng(N)/L_N\asymp N^{1-p}\to0\). Such scalar sequences also have a positive Laplace representation,
\[
(1+n)^{-p}=\frac1{\Gamma(p)}
\int_0^\infty t^{p-1}e^{-t}e^{-nt}\,dt.
\]
This is a check of the limited force of the scalar regularity inputs, not a counterexample Ising state. Better endpoint gradients alone cannot turn the displayed path certificate into a positive constant.

Nor does transporting current colors change this deterministic issue. The correctly normalized switch is already what connects native capacity to the physical defect. It preserves total support and carries source labels; it does not prove that the original native component has many spatially separated strands. The local source-transport estimates in this unit give local distributional control; applying them over a source-scale path or a growing family of holes requires new uniform spatial information.

## 7. A precise geometric obstruction to substituting path length

The missing ingredient is stronger than an estimate for the number of distinct vertices alone. Here is a deterministic capacity bound that makes that distinction explicit.

Assume only the lower power kernel estimate
\[
G(x,y)\ge c(1+|x-y|)^{-p}.
\]
For \(T\) partitioned into \(q\) nonempty subsets of diameter at most \(Cr\), \(r\ge1\), define
\[
\operatorname{Cap}_G(T)=
\sup_{\substack{c_x\ge0\\c\ne0}}\frac{(\sum_{x\in T}c_x)^2}
{\sum_{x,y\in T}c_xc_yG(x,y)}.
\]
Let \(m_j\) be the total trial mass in the \(j\)-th subset. Dropping all nonnegative cross terms and using Cauchy--Schwarz gives
\[
\sum_{x,y}c_xc_yG(x,y)
\ge c'r^{-p}\sum_{j=1}^q m_j^2
\ge \frac{c'r^{-p}}q\left(\sum_xc_x\right)^2.
\]
Therefore
\[
\boxed{\operatorname{Cap}_G(T)\le C'qr^p.}
\tag{R6}
\]
In particular a length-\(N\), width-\(r\) lattice tube, with \(1\le r\le N\), admits such a partition with \(q\le C N/r\), giving
\[
\operatorname{Cap}_G(T)\le C N r^{p-1}
\quad\text{for every }T\text{ in that tube}.
\tag{R7}
\]
The tube contains order \(Nr^2\) vertices and admits a simple nearest-neighbor path through them by alternating rectangular layers. Thus even a very long simple path can have the capacity upper bound (R7). For instance, taking \(r\asymp N^{(p-1)/2}\) gives order \(N^p\) distinct vertices but at most
\[
C N^{1+(p-1)^2/2}=o(N^p)\qquad(1<p<3/2).
\]
It can still join endpoints at distance comparable to \(N\). This example is deterministic admissible geometry, not a claim that the actual critical native component typically has that shape.

More generally, order \(N^p\) capacity inside a source-scale box requires at least order \((N/r)^p\) occupied diameter-\(r\) sets at every intermediate scale, by (R6). Such covering information is necessary, not sufficient: the distribution of trial mass and cross energies also matter. A useful new native-law estimate would therefore need a spatial spread or energy bound, with a positive original-law probability, strong enough to reach (R5). No such estimate follows from the current one-edge transport or axial-gradient results.

The all-scale relation is accepted as a valid new peer result. It is retained here as a concrete quantitative constraint and a sharply stated remaining capacity target, without labeling its vanishing lower bound a non-Gaussian anchor.
