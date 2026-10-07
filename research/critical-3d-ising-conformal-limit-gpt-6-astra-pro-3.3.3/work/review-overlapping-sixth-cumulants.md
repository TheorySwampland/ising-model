# Independent review: overlapping sixth cumulants for sparse cubic trials

2026-10-07. Reviewer: current-mixing investigator, Ising 3.3.3.
This reviews the native-reflection investigator's frozen scratch
`audit-native/cubic-overlap-probe/overlapping-sixth-cumulants.md`.
The complete 421-line file was read and CO1–CO34 were independently
recomputed. No author, peer or research-unit file was changed.

## 1. Frozen target and acceptance

| Item | Identity |
|---|---|
| Author file | `/workspace/scratch/321656ef29d0/audit-native/cubic-overlap-probe/overlapping-sixth-cumulants.md` |
| Bytes / lines | 19,413 / 421 |
| SHA-256 | `0233f3b2eb44f0760610ebca2b9d39232266be4a75285d3c09654d1800b93736` |
| Git blob | `16dc631134eac31cc13eee0718def10d004d6ba5` |
| Reviewed range | CO1–CO34, all finite, sparse, volume-order and limitation claims |

**Accepted as stated; no mandatory revision was found.**

The new finite result is an entrywise nonnegative, positive-semidefinite
majorant for the part of the sixth-cumulant matrix with overlapping
distinct-site triples. Its norm is bounded by the actual sampled
linear covariance norm times a planar square-correlation sum. The
scaling consequence is an \(O(a^p)\) annealed squared residual for
all trial coefficient vectors with the explicitly uniform bound
\(|t_S|\le C_ta^{3p/2}\), including complete-mask dependence.
It is not a bound of this form for arbitrary optimized coefficients.

## 2. Exact repeated-label algebra, without a leaf approximation

All variables are the original centered unit Ising spins in one finite
zero-field law. For the dimensionless field log moment generating
function \(F\), the identity
\[
 F_{xx}=1-F_x^2
 \tag{OC1}
\]
is exact because the second derivative is the variance of \(\sigma_x\)
under the tilted law. At zero field, odd total derivatives vanish.
Two more labelled derivatives give
\[
 U_4(x,x,a,b)=-2G_{xa}G_{xb}.
 \tag{OC2}
\]
This remains valid when any of the displayed positions coincide.

Four more labelled derivatives of OC1 leave only splits of the four
extra derivatives into groups of sizes one and three. The singleton
and its complement give equal terms, so
\[
 U_6(x,x,a_1,a_2,a_3,a_4)
   =-2\sum_{j=1}^4G_{x a_j}
          U_4(x,a_1,\ldots,\widehat{a_j},\ldots,a_4).
 \tag{OC3}
\]
The sum is genuinely over four positions; replacing it by a sum over
distinct spatial values would lose the necessary multiplicities.
With the lists \((y,y,z,w)\) and \((y,y,z,z)\), OC2–OC3 give
\[
\begin{split}
 U_6(x,y,z,x,y,w)
  &=-4G_{xy}U_4(x,y,z,w)
     +4G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz}),\\
 U_6(x,y,z,x,y,z)&=16G_{xy}G_{xz}G_{yz}.
\end{split}
\tag{OC4}
\]
These reproduce CO10–CO13. The field differentiation introduces no
extra factor of \(\beta_c\), because the fields were defined inside
\(\exp(\sum h_z\sigma_z)\).

The only correlation inequality subsequently used is the finite
four-point switching bound
\[
 0\le-U_4(a,b,c,d)
 \le2\min\{G_{ab}G_{cd},G_{ac}G_{bd},G_{ad}G_{bc}\}.
 \tag{OC5}
\]
I directly reopened the primary finite switching setup and its
four-point probability representation in Aizenman–Duminil-Copin,
[arXiv:1912.07973v4, §3.1–3.2](https://arxiv.org/html/1912.07973v4#S3),
(3.6)–(3.7) and (3.11). The source's infinite-volume notation for
the last display is not used as a replacement for the finite
switching calculation. In this manuscript OC5 is applied only with
four distinct sites; repeated four-point cases have already been
computed exactly by OC2.

For one common point \(x\), the four terms in OC3 pair the remaining
label with a site in the opposite triple. Bounding twice each
available minimum by the sum of those two choices produces
\[
 0\le U_6(\{x,a,b\},\{x,c,d\})
 \le4\sum_{i\in\{a,b\},j\in\{c,d\}}
      G_{xi}G_{xj}G_{\{a,b\}\setminus i,\{c,d\}\setminus j}.
 \tag{OC6}
\]
The two directions in OC3 each contribute to the same four products,
accounting for the coefficient four. For two common points, OC4 and
OC5 instead give
\[
 0\le U_6(\{x,y,z\},\{x,y,w\})
      \le8G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz}).
 \tag{OC7}
\]
The fully repeated triple is already nonnegative by OC4. Thus the
overlap matrix is entrywise nonnegative; no claim about its spectral
positivity follows from this fact alone.

## 3. A single actual covariance majorant

The coefficient space is \(\ell^2(\binom B3)\), with each unordered
triple counted once. Let \(R_x\) restrict a triple vector to triples
containing \(x\), now indexed by their other unordered pair. This
gives \(\sum_x\|R_xt\|^2=3\|t\|^2\).
For
\[
 (L_xu)_b=\sum_{a\ne x,b}G_{xa}u_{\{a,b\}},
\]
row-wise Cauchy–Schwarz counts each pair twice and proves
\(\|L_x\|^2\le2s_2(B)\). Hence
\[
 M=4\sum_xR_x^*L_x^*G_{B\setminus x}L_xR_x
 \tag{OC8}
\]
is positive semidefinite, since its middle matrix is an actual
same-law spin covariance. Its entries are nonnegative. Moreover
\[
 \|M\|\le24s_2(B)\|G_B\|.
 \tag{OC9}
\]
The factors are four from OC8, two from the unordered-pair row bound,
and three from the number of common-point fibers per triple.

I checked every entry type, including the extra entries introduced
by this one majorant:

- If the triples share exactly one point, the entry of OC8 is exactly
  the right side of OC6.
- If they share \(x,y\), direct expansion of the two fibers gives
  \(8G_{xy}^2G_{zw}+8G_{xy}(G_{xz}G_{yw}+G_{xw}G_{yz})
  +4(G_{xz}G_{xw}+G_{yz}G_{yw})\). The middle terms dominate OC7;
  the remainder is nonnegative.
- For \(S=T=\{x,y,z\}\), the entry is
  \(8(G_{xy}^2+G_{xz}^2+G_{yz}^2)+24G_{xy}G_{xz}G_{yz}\),
  which dominates the exact \(16G_{xy}G_{xz}G_{yz}\).
- For disjoint triples every fiber gives zero, as does the overlap
  matrix by its definition.

Thus \(0\le_{\rm entry}U_{\rm ov}\le_{\rm entry}M\).
For arbitrary real or complex coefficients,
\[
 |t^*U_{\rm ov}t|\le|t|^TM|t|\le\|M\|\|t\|^2,
 \tag{OC10}
\]
and, more usefully,
\[
 \|U_{\rm ov}t\|^2
  \le\|M|t|\|^2
  \le\|M\|\,D(t),\qquad D(t)=|t|^TM|t|\ge0.
 \tag{OC11}
\]
The last inequality uses the positive-semidefiniteness of \(M\).
The manuscript does not infer it from an entrywise order. This
distinction is essential and is handled correctly.

I also checked the optional separate bounds CO25. For two shared
points, extending OC7 to the diagonal in the remaining one-point
fiber and applying Cauchy–Schwarz gives at most \(16s_2(B)\)
per pair-fiber. Every triple belongs to three such fibers, yielding
\(48s_2(B)\). The one-overlap bound follows by entrywise comparison
with the same \(M\), and the three-overlap diagonal is at most 16.

## 4. Correct Bernoulli weights before any collision is relaxed

Assume precisely the author's planar (P), \(1<p<2\), and
\(\pi_z\le C_\pi a^{2-p}\) on a fixed bounded window. The deterministic
estimates are
\[
 n_a\le Ca^{-2},\quad R_1(a)\le Ca^{p-2},\quad S_2<\infty.
 \tag{OC12}
\]
They hold uniformly in the finite free outer box by comparison with
the actual infinite-state two-point function.

Although OC8 is written with sums over a whole realized mask, its
entry \(M(S,T)\) depends only on \(S\cup T\): the restriction maps
force the two pair coordinates into those triples. Consequently
its inclusion probability is exactly \(\prod_{z\in S\cup T}\pi_z\).
The coefficient bound \(|t_{B,S}|\le C_ta^{3p/2}\) can be applied
pointwise first, even if the coefficients depend on the entire mask.
Only then are distinctness restrictions dropped from the deterministic
correlation sums. This verifies the critical mask-weight step CO27.

I recomputed the whole majorant table, not only the original
one-overlap sixth cumulant:

| Number of distinct sites | Representative product | Deterministic sum | Weighted power |
|---|---|---|---|
| 5 | \(G_{xa}G_{xc}G_{bd}\) | \(n_a^2R_1^3\) | \(a^p\) |
| 4 | \(G_{xy}^2G_{zw}\) | \(n_a^2S_2R_1\) | \(a^2\) |
| 4 | \(G_{xy}G_{xz}G_{yw}\) | \(n_aR_1^3\) | \(a^{2p}\) |
| 4 | \(G_{xz}G_{xw}\), one free site | \(n_a^2R_1^2\) | \(a^p\) |
| 3 | \(G_{xy}^2\), one free site | \(n_a^2S_2\) | \(a^2\) |
| 3 | \(G_{xy}G_{xz}G_{yz}\) | \(n_aS_2R_1\) | \(a^{2+p}\) |

The weight in each row is \(a^{3p}a^{m(2-p)}\), where \(m\) is
the first column. It counts a repeated observed site only once.
The first row is a three-edge forest with two free anchors; the
tree row has one free anchor. The squared edges use \(S_2\).
For the triangle, use
\(G_{xy}G_{xz}\le(G_{xy}^2+G_{xz}^2)/2\), then a row sum for
the remaining edge. All powers are at least \(p\) in the stated
range. Thus
\[
 E_BD(t_B)\le Ca^p.
 \tag{OC13}
\]
The author's optional separate quadratic-form rates CO29 also follow
by omitting the extra majorant products of two and three overlaps.
They are not used as a substitute for the stronger positive-form
estimate OC13 in the norm argument.

## 5. Uniform moments and the squared residual with its exact rate

The frozen SR source is
`audit-mixing/sparse-cubic-probe/sparse-row-norm.md`, 7,422 bytes /
201 lines, SHA-256
`9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67`,
blob `62edd493f4c00dc80d825b5365f7bf39086c29e1`.
The reviewer authored that separate source; the present report is
a non-author review of CO, and does not relabel authorship or a
reviewer's own source as independently reviewed by this report.
The SR proof supplies the precise tail actually used in CO:
\[
 P(g_B>M_0+R)\le\min\{1,Ca^{\vartheta R-2}\},
       \qquad 0<\vartheta<2-p.
 \tag{OC14}
\]
It follows directly from the logarithmic Bernoulli tilt and the
planar square sum; it does not invert an averaged covariance matrix.

For \(a\le1/2\) and large \(R\), OC14 has an exponential tail in
\(R\), uniform in mesh and outer box. Thus every fixed positive
moment of \(g_B\) is uniformly bounded. Also
\(E|B|\le Ca^{-p}\), and the Bernoulli factorial-moment bound
\(E(|B|)_k\le(E|B|)^k\) gives every fixed moment of \(a^p|B|\).
Noninteger moments follow by bounding them with an adjacent larger
integer moment. No independence between these random quantities is
required.

The trial bound gives \(\|t\|^2\le C(a^p|B|)^3\).
For \(Y=\|M\|D(t)\), OC9 and \(s_2(B)\le S_2\) yield
\[
 Y\le Cg_B^2(a^p|B|)^3,
 \qquad \sup_{a,N}EY^2<\infty.
 \tag{OC15}
\]
The stated eighth moment of \(g_B\) and twelfth moment of
\(a^p|B|\) suffice by Cauchy–Schwarz. Choose a fixed \(R_*\)
so \(\vartheta R_*-2\ge2p\). On \(g_B\le M_0+R_*\), the
majorant norm is uniformly bounded, and OC13 applies. On the
complement, OC14–OC15 give
\[
 E[Y\mathbf1_{\{g_B>M_0+R_*\}}]
 \le(EY^2)^{1/2}P(g_B>M_0+R_*)^{1/2}\le Ca^p.
 \tag{OC16}
\]
Together with OC11, this proves the exact advertised rate
\(E\|U_{\rm ov}t_B\|^2\le Ca^p\). The proof does not merely give
an unspecified little-oh, and does not assume the two factors in
OC15 to be independent.

## 6. Infinite volume, real mesh and the unproved next interface

At fixed mesh, the possible observation set and mask space are finite.
All matrix entries are polynomials in finitely many spin moments.
Uniform finite-box bounds therefore pass to the prescribed free
state. For the coefficient statement, fix any allowed finite table
of mask-dependent coefficients in that infinite-state application;
the same numerical table can be used in each finite box before
taking the limit. There is no need to assert convergence of an
arbitrary independently varying sequence of finite-box optimizers.

The window counts and powers hold for every real \(a\) in the
stated range. The scalar (P) is retained as an assumption throughout.
No Riesz limit, same-subsequence field identification or Gaussian
premise is silently needed for CO4–CO8.

This review accepts the overlap majorant and the bounded-trial
residual theorem only. It does not give a Hilbert–Schmidt estimate
for the whole overlapping matrix, nor extend the pointwise trial
coefficient bound to arbitrary mask optimizers. The disjoint sixth
cumulant, deterministic continuum kernel limit, other normal-equation
terms, full linear Schur correction and posterior sufficiency remain
separate steps. The author states this scope correctly.


## 7. Adoption record

The root read all 421 author lines, all 296 lines of this review, and the complete SR author/review texts. The [adopted CO text](overlapping-sixth-cumulants.md) preserves CO1–CO34 and all proofs, changing only the opening status and the source/ownership paragraph. The preceding text is the frozen non-author review. SR has also received a separate complete review by audit_old_unit; the present review does not certify its own author's SR proof as independently reviewed.
