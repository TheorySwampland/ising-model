# The first-zero covariance cone for every source on the uniform free cube

**Unit: Ising 3.3.9. Research batch 16. Author: `/root/survey_legacy_forum`.**
Source intake: `29b5113e6cea30791a528bbb1d042bc81406edce`.
Designated nonauthor review PASS; author acceptance recorded below. The original three-dimensional critical non-Gaussian conformal-limit problem remains **OPEN**.

The finite result below removes the restriction on source support for the uniformly coupled free cube. It holds for every common finite coupling \(J>0\), with arbitrary nonnegative source weights. Its inputs are the general first-zero expansion [GZ1–GZ6](first-zero-general-expansion.md), the existing finite connected-graph first-zero comparison, and a new exact integer-polynomial certificate for the cube's one-mark sixth and eighth cumulants. The same certificate includes the previously proved fourth-cumulant family for completeness; that lower-order result retains its original attribution.

## 1. Main finite-graph theorem

Let \(V=\{0,1\}^3\), with an edge between vertices differing in one coordinate. The law is the zero-field pair-Ising model on this **free eight-vertex graph**, with common finite coupling \(J>0\) on its twelve edges. Let

\[
G_{xy}=E_J\sigma_x\sigma_y,\qquad Q=G^{-1},
\qquad F(\theta)=E_J\cos(\theta\cdot\sigma).
\tag{CU1}
\]

Take any nonzero \(w\in[0,\infty)^V\). Let \(\rho_1(w)\) be the first positive radial zero of \(r\mapsto F(rw)\), and set

\[
\theta=\rho_1(w)w,\qquad b=-\nabla F(\theta).
\tag{CU2}
\]

**Theorem.** At this first zero,

\[
\boxed{\quad Qb\ge\operatorname{diag}(\sin^2\theta)b\ge0.\quad}
\tag{CU3}
\]

All inequalities are coordinatewise. If at least three sites have positive source weight, the first inequality has strictly positive residual in every coordinate. If one or two sites have positive source weight, that residual is exactly zero.

The theorem includes setting the common finite-cube coupling to the actual three-dimensional \(\beta_c\), since it holds for every \(J>0\). It does not identify this free-cube law with the eight-spin marginal of the infinite critical state. No statement about a larger box, a growing sequence of boxes, or a general positive-coupling graph follows by monotonicity from this finite result.

## 2. Reduction to three complete tensor families

Write \(S=\operatorname{supp}w\). The already proved connected-graph first-zero facts give \(b_x>0\) for every vertex. If \(|S|\ge2\), they also give

\[
0<\theta_i<\pi/2\quad(i\in S).
\]

Indeed, retaining only the source at \(i\) gives first zero \(\pi/(2w_i)\); strictly adding any of the other positive source weights decreases that first zero. Set

\[
t_i=\tan\theta_i>0,\qquad
C=\prod_{i\in S}\cos\theta_i>0,\qquad
t_B=\prod_{i\in B}t_i.
\]

For \(T\subseteq S\), let \(P_T(t)\) be the source-deleted polynomial from GZ1, formed on this unchanged full spin law. Strict first-zero source comparison implies

\[
P_T(t)>0\quad(T\subsetneq S),\qquad P_\varnothing=1.
\tag{CU4}
\]

Source deletion here changes only the test vector. It neither deletes graph vertices nor conditions spins.

The ordinary joint cumulant \(U_k\) uses labeled occurrences. In particular, the free index in \(U_{2m}(x,B)\) may coincide with a source vertex in \(B\); its two occurrences remain separate cumulant labels. The exact GZ6 identity reads

\[
Qb-\operatorname{diag}(\sin^2\theta)b
=C\sum_{\substack{B\subseteq S\\|B|\ge3\text{ odd}}}
(-1)^{(|B|-1)/2}t_BP_{S\setminus B}(t)
QU_{|B|+1}(\cdot,B).
\tag{CU5}
\]

There are only eight vertices. Thus CU5 involves precisely the possible families

\[
-QU_4(\cdot,B),\quad |B|=3;
\qquad QU_6(\cdot,B),\quad |B|=5;
\qquad -QU_8(\cdot,B),\quad |B|=7.
\tag{CU6}
\]

Sections 3–4 certify **every coordinate of every vector in CU6 as strictly positive for every \(J>0\)**. All scalar coefficients in CU5 are positive by CU4. This proves CU3 when \(|S|\ge2\). A triple exists when \(|S|\ge3\), giving a strictly positive residual in every coordinate. For two sources the sum is empty. For a single source \(i\), the tangent chart is not used: \(\theta_i=\pi/2\), \(b=G_{\cdot i}\), and

\[
Qb=e_i=\operatorname{diag}(\sin^2\theta)b.
\]

This completes the source-support reduction without numerical zero location or a restriction on source-weight ratios.

## 3. Integer polynomials for moments, the inverse covariance, and cumulants

### 3.1 Raw moment polynomials

Label vertices by binary integers \(0,\ldots,7\) and put \(q=e^{-2J}\in(0,1)\). For a finite labeled list \(L\), define

\[
A_L(q)=\frac12\sum_{\sigma\in\{\pm1\}^8}
\left(\prod_{i\in L}\sigma_i\right)q^{\operatorname{cut}(\sigma)},
\qquad Z(q)=A_\varnothing(q).
\tag{CU7}
\]

Here \(\operatorname{cut}(\sigma)\) counts disagreeing cube edges. Every even-list polynomial has integer coefficients; global spin flip reduces its sum to the 128 configurations with spin 0 fixed to \(+1\). Odd-list moments vanish. The exact normalized moment is \(E_J\sigma_L=A_L/Z\). Repeated site labels cancel in the spin product used for a moment, while remaining distinct positions in cumulant formulas.

### 3.2 Exact Walsh inverse

Put \(g_x=A_{(0,x)}\) and \(\chi_p(x)=(-1)^{p\cdot x}\), where the dot product is over binary coordinates. Cube symmetry gives

\[
G_{xy}=g_{x\oplus y}/Z,\qquad
\lambda_p=\sum_x\chi_p(x)g_x=\lambda_{|p|},
\]

with four representatives of Hamming weights \(0,1,2,3\). Define

\[
E(q)=\prod_{k=0}^3\lambda_k(q),\qquad
N_x(q)=\frac18\sum_{p\in\{0,1\}^3}
\chi_p(x)\prod_{k\ne|p|}\lambda_k(q).
\tag{CU8}
\]

The coefficients of \(N_x\) are integral; the program checks the divisibility by eight before using them. It also verifies all eight polynomial identities

\[
\sum_y g_yN_{x\oplus y}=E\,1_{\{x=0\}}.
\tag{CU9}
\]

Consequently

\[
Q_{xy}=\frac{ZN_{x\oplus y}}E.
\tag{CU10}
\]

Every finite \(J\) gives a spin law with full support. Its covariance is strictly positive definite, so every \(\lambda_p/Z\) is positive. Thus \(Z>0\) and \(E>0\) throughout \(0<q<1\). No numerical eigenvalue estimate is used.

### 3.3 Distinguished-position cumulant recursion

For a list \(L\) of \(2m\) labeled positions, define the integer polynomial

\[
K_m(L)=Z^mU_{2m}(L).
\]

Position 0 is the distinguished free occurrence. Grouping the moment-cumulant partitions by the block containing that position gives the exact recursion

\[
\boxed{\quad
K_m(L)=Z^{m-1}A_L
-\sum_{r=1}^{m-1}
\sum_{\substack{B\subseteq\{0,\ldots,2m-1\}\\0\in B,\ |B|=2r}}
Z^{m-r-1}K_r(L_B)A_{L_{B^c}},
\qquad K_1(L)=A_L.
\quad}
\tag{CU11}
\]

The complement in CU11 is represented by its full moment because all its partitions have been summed. There is no missing partition factor. Even when two positions carry the same site, the subsets in CU11 remain subsets of labeled positions, with their original multiplicities. Every power of \(Z\) in the displayed proper-block sum is nonnegative, so CU11 indeed stays in the integer polynomial ring.

For each distinct source set \(B\) of size \(2m-1\), let

\[
H_{m;x,B}(q)=(-1)^{m-1}
\sum_yN_{x\oplus y}(q)K_m((y,B))(q).
\tag{CU12}
\]

Equations CU10–CU12 give the exact common-denominator representation

\[
\boxed{\quad
(-1)^{m-1}[QU_{2m}(\cdot,B)]_x
=\frac{H_{m;x,B}(q)}{E(q)Z(q)^{m-1}}.
\quad}
\tag{CU13}
\]

The denominator is strictly positive on the entire required interval. The remaining task is therefore a finite collection of strict polynomial signs.

## 4. Complete coefficient certificate on the open interval

For an integer polynomial \(H(q)=\sum_{k=0}^dh_kq^k\) of its actual degree \(d\), substitute \(q=s/(1+s)\). Its transformed coefficients are

\[
(1+s)^dH\!\left(\frac{s}{1+s}\right)
=\sum_{i=0}^dc_is^i,
\qquad
c_i=\sum_{k=0}^ih_k\binom{d-k}{i-k}.
\tag{CU14}
\]

If every \(c_i\ge0\) and at least one is positive, the transformed polynomial is positive for every \(s>0\), and hence \(H(q)>0\) for every \(0<q<1\). The exact program checks these sufficient conditions using integers only.

The resulting complete scope is:

| Tensor | Distinct source sets | Free coordinates | Total coordinates | Distinct numerator polynomials | Degree |
|---|---:|---:|---:|---:|---:|
| \(-QU_4(\cdot,B)\), \(\lvert B\rvert=3\) | 56 | 8 | 448 | 15 | 51 |
| \(QU_6(\cdot,B)\), \(\lvert B\rvert=5\) | 56 | 8 | 448 | 16 | 63 |
| \(-QU_8(\cdot,B)\), \(\lvert B\rvert=7\) | 8 | 8 | 64 | 4 | 75 |

All 35 distinct polynomials pass CU14 strictly. All 960 coordinates are enumerated; identical polynomials are deduplicated only for storage. The certificate records every source set, every free coordinate and its polynomial class, together with the original and transformed integer coefficient lists. Large integer coefficients are stored as decimal strings to preserve their exact values in readers that use floating JSON numbers.

The accompanying files are [the exact checker](cube-all-source-cone-check.py) and [the complete certificate](cube-all-source-cone-certificate.json). The checker uses only the Python standard library. It is designed to stop at the first coefficient-certificate failure; none occurred. The single all-interval mathematical run completed successfully, checking CU9 and every row in the table. No temperature grid, random source, numerical zero, or stronger search hierarchy is part of this proof.

```bash
uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/cube-all-source-cone-check.py
```

The explicit polynomial formulas and complete coefficient lists are finite, reproducible proof certificates. The program verifies the specified integer identities and signs; it does not serve as a formal proof-assistant certification of the surrounding first-zero theorem.

## 5. Attribution, checked inputs, and remaining original-model gap

The complete [general expansion](first-zero-general-expansion.md) was read before this manuscript was written. Its GZ1–GZ6 were independently reconstructed by the distinguished-free-position partition argument, including repeated free labels and strict source deletion on the unchanged law. The general expansion retains `/root/survey_structure`'s authorship; root and the present author independently reconstructed its derivation.

The connected finite-graph first-zero facts and original cube fourth-tensor certificate were read at the pinned source snapshot:

- [Base first-zero covariance cone](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/first-zero-covariance-cone.md).
- [Base local Lee–Yang response](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md).
- [Base cube zero response](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cube-zero-response.md) and its [integer checker](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cube-zero-response-check.py).

The Walsh inverse and CU14 certificate method are adapted from that read-only base checker, whose full source was read. The fourth-order part of the new run integrates the existing certificate into the complete family and is not counted as a new theorem. The additions are the complete all-coupling sixth- and eighth-order certificates, and their use with GZ6 to settle every source on this free cube. Earlier exact calculations at the single rational value \(\tanh J=2/9\) are historical checks; the present theorem relies on the all-interval integer certificate and does not extrapolate those rational values.

Every source vector on this fixed graph is now covered, including at common coupling \(\beta_c\). The original infinite-state or growing-box first-zero cone is still not proved. Neither the covariance inverse nor the cumulant tensors used here are preserved by replacing the free graph with a marginal of a larger Ising system. CU3 therefore supplies no uniform critical magnetic differential inequality, no positive limiting normalized fourth defect, no unique scaling limit, and no conformal covariance. These original-model inputs remain separate research obligations.

## Author acceptance record

The author has read the complete final designated nonauthor [review](first-zero-general-review.md), by `/root/survey_scale`, and accepts its **PASS** for CU1–CU14, the complete five-section core manuscript, the general expansion, and the stated exact cube certificates. The final review's SHA-256 is `78910778ed6fbc304e1be81437cdd7e88318bb1e7801edbce699ce5d607fcab0`. No requested correction remains open.

The complete core manuscript was reviewed at SHA-256 `046b64c26e73b57ed574773a0dae94aafb137f41ee2e1ea09f12cb0fcb6fac37`. Its bytes are retained unchanged; this acceptance record is appended after that reviewed core. The review's editorial corrections concerning table delimiters, storage deduplication, the execution command, and attribution were incorporated before that core hash was frozen. No mathematical expression, executable calculation, or certificate data changed during acceptance, and no further mathematical program was run.
