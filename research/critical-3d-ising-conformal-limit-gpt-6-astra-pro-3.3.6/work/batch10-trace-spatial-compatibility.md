# Observation trace and a macroscopic Gaussian-source signal

Unit: Ising 3.3.6. Batch 10. Developer: coordinator. The query contributor's separate complete nonparticipant review passed TC1–TC7 without mathematical revisions. This is a short compatibility test for the newly proved trace-dependent thermal bound; no previous manuscript is changed.

## 1. Actual critical source and the two retained inputs

Use the prescribed zero-field critical nearest-neighbour Ising free state on the full cubic lattice. For every fixed real \(R\ge1\), keep the full source

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
X_R=\sum_xw_R(x)\sigma_x,\quad
C_R=EX_R^2,\quad
\lambda_R=\sum_xw_R(x)G(x),
\]

\[
F_i=E(X_R\sigma_i),\qquad s_i=F_i^2/C_R.
\tag{TC1}
\]

All these sums exist at each fixed R since \(w_R\) is summable. The variance is strictly positive.

The reviewed [original-source comparison](weak-observation-gaussian-source.md), WS3–WS6, gives

\[
F_i\le\lambda_R\quad\hbox{for every }i\in\mathbb Z^3,
\qquad
C_R\ge\lambda_R W_{R/\sqrt2}\ge c_0\lambda_R R^3.
\tag{TC2}
\]

The classical homogeneous infinite-volume infrared upper envelope is
\(G(x)\le C_0/(1+|x|)\), with Euclidean norm after a dimensional change of constants. Its precise critical free-state scope was already retained and reviewed in [endpoint-bridge.md](endpoint-bridge.md), Section 1. The fixed primary [Duminil-Copin–Panis v2](https://arxiv.org/pdf/2404.05700v2), (1.6), was opened again to check this scope. This is the same credited infrared/MMS upper bound, not a new input about arbitrary finite boxes and not an assumed critical power asymptotic.

Summing that upper envelope over unit radial shells with the Gaussian weight gives

\[
\lambda_R\le C_1R^2,\qquad
0\le s_i\le C_2\frac{\lambda_R}{R^3}
\le\frac{C_3}{R}\quad\hbox{for every }i.
\tag{TC3}
\]

For the first inequality, the radius-n shell has at most \(C(n+1)^2\) lattice sites. Its weighted contribution is bounded by \(C(n+1)e^{-n^2/(2R^2)}\); summing gives \(O(R^2)\), including the origin and bounded R. The second inequality is exactly (TC2) applied to \(F_i^2/C_R\).

## 2. A cardinality-sensitive bound for every diagonal choice

Let I be any nonempty finite observation set, \(u_i\ge0\), and define

\[
M_{ij}=u_i u_jG(i-j)^2,\qquad
A=\sum_{i\in I}u_i^2s_i^2,\qquad
r_2=\operatorname{Tr}(M^2).
\]

In the intended channel \(M\preceq I\); the elementary inequality below does not need this extra hypothesis. Since \(G(0)=1\) and M is real symmetric,

\[
r_2=\sum_{i,j\in I}u_i^2u_j^2G(i-j)^4
\ge\sum_{i\in I}u_i^4.
\]

Using (TC3) and Cauchy–Schwarz in the finite index set gives

\[
\boxed{
A\le\frac{C_3^2}{R^2}\sum_{i\in I}u_i^2
\le\frac{C_3^2}{R^2}\sqrt{|I|\,r_2}.
}
\tag{TC4}
\]

Equivalently, if I is nonempty,

\[
\boxed{r_2\ge c\,\frac{R^4}{|I|}A^2.}
\tag{TC5}
\]

The zero-signal case is included. The constants do not depend on the choice or location of I, the strengths, or R. The source remains the original full Gaussian source; no compact-source replacement is made.

For the standard ball \(I_R=\{i:|i|\le R\}\), \(|I_R|\le C_4R^3\). Therefore every diagonal strength choice, in particular every admissible one, satisfies

\[
\boxed{A\le C\sqrt{r_2/R},\qquad r_2\ge cR A^2.}
\tag{TC6}
\]

No critical exponent or reverse Cauchy estimate is used.

## 3. Consequence for the proposed bounded-trace closure

The new [thermal proof](batch10-positive-thermal-response.md), PT1, gives

\[
\|R_+\|_{\rm HS}
\le\left[24+\sqrt{48r_2+96}\right]\sqrt A
\]

for the actual original source under \(M\preceq I\). It supplies an \(O(A)\) squared norm on a family with uniformly bounded \(r_2\). Equation (TC6) shows that this sufficient condition has an unavoidable signal cost on the original Gaussian-source ball:

\[
\sup_R r_2(R)<\infty
\quad\Longrightarrow\quad
A(R)\le C R^{-1/2}\longrightarrow0.
\tag{TC7}
\]

Conversely, a family with \(A(R)\ge a>0\) necessarily has \(r_2(R)\ge c a^2R\). Thus no choice of diagonal strengths on this ball can both retain a nonvanishing A and put the thermal estimate into its bounded-trace regime.

For other finite observer sets, (TC5) supplies only a necessary cardinality condition: bounded trace and a fixed positive A require \(|I|\) of order at least \(R^4\). This does not construct such a scheme, prove that it is possible, or control its source response at distant sites.

These statements do not lower-bound the actual \(R_+\). In particular, a large trace in an upper bound is not evidence that the physical response is large. They also do not refute a dimension-independent estimate obtained by a different argument, an integrated positive-time cancellation, or a different observation scheme. The restriction concerns the specific strategy of combining PT1's bounded-trace special case with nonvanishing A on the stated growing source/window.

## 4. Scope, provenance and review

The proof works directly with actual infinite-volume critical correlations at each fixed R. There is no passage of a quenched posterior or an infinite bulk thermal derivative. The full source is restored by the already reviewed fixed summable-source comparison. All matrix manipulations are finite-dimensional.

The source comparison and infrared envelope retain their previous provenance. The new deduction is the cardinality/trace incompatibility (TC4)–(TC7), prompted by comparing the independently developed thermal and spatial branches. The coordinator developed it and is not its nonparticipant reviewer. The query contributor's [complete independent review](../msg/batch10-trace-spatial-review.md) passed the complete mathematical freeze 5b3ef0bac00bedecbe3e1a9aad22a2078d2735302c7fc62fee645735459ddbb3 without revisions. Only review metadata changed afterward. Review of the longer spatial manuscript is not counted as review of this subsequent deduction.

The original non-Gaussian conformal scaling-limit problem remains open. This compatibility test rules out one insufficient closure, and leaves the actual positive thermal-response square, normalized positive-time even response, and genuine spatial anti-concentration estimate as separate research tasks.
