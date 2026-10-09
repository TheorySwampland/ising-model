# Sparse point reconstruction and its sharp variance threshold

Unit **Ising 3.3.8**, batch 07. Date: 2026-10-09 UTC.
Author: **interface07**. A complete nonauthor review is required.

**Result.** A deterministic statistic supported on one actual Ising spin
per cubic block reconstructs every fixed Schwartz source, with error
controlled by the observation density times the original susceptibility.
The proof uses a bounded three-dimensional cube resistance and the
original-state Gaussian domination bound. Original finite energy supplies
a matching lower bound for this same statistic. Thus the threshold is
necessary and sufficient for this concrete linear reconstruction, not a
claim about every possible statistic of a sparse spin record.

The fixed pure-power, full-sequence, non-Gaussian conformal limit remains
open. No spin interaction is deleted or changed, no independent coarse
spin law is substituted, and no claim of a critical exponent is based on
a finite computation.

## 1. A Gaussian bound for a finitely supported edge flow

Use exactly the nearest-neighbor critical free state and the convention
of [HG07](harmonic-grid-response-batch-07.md):
\(\mathscr L=6I-\mathrm{Adj}\),
\(S(a)=\sum_xa_x\sigma_x\), and each unoriented edge is counted once.
Orient each edge once, write \(F_e\) for a real flow, and define its
divergence so that

\[
 S(\operatorname{div}F)
 =\sum_{e=(x,y)}F_e(\sigma_x-\sigma_y),\qquad
 \|F\|_E^2=\sum_eF_e^2.
 \tag{SP1}
\]

Then, for every finite edge flow and real \(t\),

\[
 \boxed{
 E e^{tS(\operatorname{div}F)}
 \le\exp\{t^2\|F\|_E^2/(2\beta_c)\}.
 }
 \tag{SP2}
\]

Here is the complete reduction to HG's Gaussian domination input. Embed
the finite support of \(F\) in a sufficiently large even torus. Its
divergence has total sum zero. Solve the torus equation
\(\mathscr L v=\operatorname{div}F\) with zero mean. Finite-dimensional
summation by parts gives
\(\langle F-\nabla v,\nabla w\rangle_E=0\) for every torus function
\(w\). Thus \(\nabla v\) is the orthogonal projection of \(F\) on the
gradient space and \(\|\nabla v\|_E^2\le\|F\|_E^2\). HG3, on this torus,
gives SP2 with \(\|\nabla v\|_E^2\) in the exponent. Passing to the
unique critical state for the fixed local observable gives SP2 as written.
No bound for magnetic tilts or mixed boundary states is used. In
particular, an arbitrary flow does not have to be falsely identified as
a gradient on its original finite support.

## 2. An explicit uniform cube resistance

Let \(Q_r=\{0,\ldots,r-1\}^3\), \(r\ge2\), with only its internal
nearest-neighbor edges, and let \(L_r^{\mathrm N}\) be its graph
Laplacian. This graph is introduced solely to construct a deterministic
edge flow; it is not assigned an Ising law. Its diagonal entries are the
degrees inside \(Q_r\), unlike HG's Dirichlet diagonal six.

The orthonormal one-dimensional cosine vectors on \(\{0,\ldots,r-1\}\)
are

\[
 \varphi_k(x)=\frac{c_k}{\sqrt r}
       \cos\frac{\pi k(x+1/2)}r,
 \qquad c_0=1,\quad c_k=\sqrt2\ (k>0).
 \tag{SP3}
\]

Their eigenvalues are \(4\sin^2(\pi k/(2r))\). Tensor products give the
three-dimensional basis \(\varphi_{\mathbf k}\), and

\[
 \lambda_{\mathbf k}
 =4\sum_{i=1}^3\sin^2\frac{\pi k_i}{2r}
 \ge\frac4{r^2}|\mathbf k|^2,
 \qquad
 \|\varphi_{\mathbf k}\|_\infty^2\le\frac8{r^3}.
 \tag{SP4}
\]

For any \(x,o\in Q_r\), solve
\(L_r^{\mathrm N}v=\delta_x-\delta_o\) orthogonally to constants.
The flow \(F^{x,o}=\nabla v\), restricted to internal cube edges, has
divergence \(\delta_x-\delta_o\), and its energy is

\[
 \begin{split}
 \|F^{x,o}\|_E^2
 &=\langle\delta_x-\delta_o,
        (L_r^{\mathrm N})^\dagger(\delta_x-\delta_o)\rangle\\
 &=\sum_{\mathbf k\ne0}
       \frac{|\varphi_{\mathbf k}(x)-\varphi_{\mathbf k}(o)|^2}
       {\lambda_{\mathbf k}}
 \le\frac8r\sum_{\substack{\mathbf k\in\{0,\ldots,r-1\}^3\\
                            \mathbf k\ne0}}\frac1{|\mathbf k|^2}
 <56.
 \end{split}
 \tag{SP5}
\]

For the last inequality, the shell \(\max_i k_i=n\ge1\) has
\((n+1)^3-n^3\le7n^2\) points, and \(|\mathbf k|^2\ge n^2\) there.
Its contribution is at most seven, and there are \(r-1\) shells.
Every constant, normalization and zero mode is therefore explicit.
This is the usual resistance formula, derived here by finite spectral
inversion; no external quantitative resistance theorem is an input.

## 3. The actual point statistic and its upper bound

Choose an integer phase \(\tau\), partition the lattice into
\(Q_{r,z}=\tau+rz+Q_r\), and let \(o_z=\tau+rz\) be the distinguished
corner of its block. The observed point record is
\(\{\sigma_{o_z}:z\in\mathbb Z^3\}\). Define the source map

\[
 (B_{r,\tau}a)_{o_z}=\sum_{x\in Q_{r,z}}a_x,
 \qquad (B_{r,\tau}a)_x=0\quad(x\notin\tau+r\mathbb Z^3).
 \tag{SP6}
\]

It preserves total source mass, is positive and \(\ell^1\)-contractive,
and keeps the **original** correlated spins at the observed points.
For a finite source, superpose inside each block the flows from SP5:

\[
 F_z=\sum_{x\in Q_{r,z}\setminus\{o_z\}}a_xF^{x,o_z}.
\]

Its divergence in that block is exactly \(a-B_{r,\tau}a\). Since the
internal edge sets of different blocks are disjoint, their energies add.
The triangle inequality and Cauchy--Schwarz give

\[
 \|F\|_E^2=\sum_z\|F_z\|_E^2
 \le56\sum_z\left(\sum_{x\in Q_{r,z}\setminus\{o_z\}}|a_x|\right)^2
 \le56r^3\sum_{x\notin\tau+r\mathbb Z^3}a_x^2.
 \tag{SP7}
\]

SP2 proves

\[
 \boxed{
 E\exp\{t[S(a)-S(B_{r,\tau}a)]\}
 \le\exp\left\{\frac{28t^2r^3}{\beta_c}
                       \sum_{x\notin\tau+r\mathbb Z^3}a_x^2\right\}.
 }
 \tag{SP8}
\]

The constant is not optimized. In particular the variance is at most
\(56r^3\|a\|_2^2/\beta_c\), and every fixed \(L^q\) norm of the error
is at most \(C_{q,\beta_c}r^{3/2}\|a\|_2\). All coefficients may have
either sign. The \(\ell^1\)-contraction in SP6 makes finite truncations
converge uniformly in every spin configuration, so the bound extends to
every real \(a\in\ell^1\).

With the same phase, if \(r\mid s\), every \(r\)-block lies in an
\(s\)-block, and the \(s\)-corner is an \(r\)-corner. Hence

\[
 B_sB_r=B_rB_s=B_s.
 \tag{SP9}
\]

This is exact source composition. No assertion that the associated
Ising errors have orthogonal increments follows from SP9.

## 4. A matching lower bound from the original conditional law

For \(r\ge2\), no nearest-neighbor edge joins two distinct points of
\(\tau+r\mathbb Z^3\). Conditional on all other original spins, the
spins at those points have independent one-site laws, with

\[
 \operatorname{Var}(\sigma_{o_z}\mid\sigma_{(\tau+r\mathbb Z^3)^c})
 =\operatorname{sech}^2\left(\beta_c\sum_{y\sim o_z}\sigma_y\right)
 \ge v_{\beta_c}:=\operatorname{sech}^2(6\beta_c)>0.
 \tag{SP10}
\]

For the countable point set, this product assertion follows by first
using DLR for each finite subset; the one-site fields depend only on the
fixed complement, so the tower property gives the same product for every
finite marginal. It is not an independence assertion for the
unconditioned record.

In the error source \(a-B_{r,\tau}a\), the coefficient of
\(\sigma_{o_z}\) is
\(-\sum_{x\in Q_{r,z}\setminus\{o_z\}}a_x\). Conditional total variance
and SP10 therefore give the native lower bound

\[
 \boxed{
 \operatorname{Var}\{S(a)-S(B_{r,\tau}a)\}
 \ge v_{\beta_c}\sum_z
          \left(\sum_{x\in Q_{r,z}\setminus\{o_z\}}a_x\right)^2.
 }
 \tag{SP11}
\]

This is valid for signed sources too; cancellations inside a block are
kept in the square. An \(\ell^1\) passage is legitimate since the error
converges uniformly and the block sums converge in \(\ell^2\). The proof
does not need FK representation, a free-block comparison, or a sparse
reconstruction theorem.

## 5. All-real-scale threshold for a fixed Schwartz probe

Fix the same original reference \(\Gamma_L\) as in HG23, and a fixed
nonzero real Schwartz function \(f\). Put

\[
 X_L(f)=\Gamma_L^{-1}S(f(\cdot/L)),\qquad
 Z^{\mathrm{point}}_{L,r,\tau}(f)
 =\Gamma_L^{-1}S(B_{r,\tau}f(\cdot/L)).
 \tag{SP12}
\]

For all real \(L\ge2\) and integer \(r\ge2\), SP8 and the sampled
square sum imply

\[
 \|X_L(f)-Z^{\mathrm{point}}_{L,r,\tau}(f)\|_q
 \le C_{q,f,\psi}\sqrt{\frac{r^3}{\chi_{\lfloor L\rfloor}}}.
 \tag{SP13}
\]

The phase is arbitrary and its choice may depend on \(L\). To obtain a
matching lower bound, assume only \(r=r(L)=o(L)\). Write
\(A_z=\sum_{x\in Q_{r,z}\setminus\{o_z\}}f(x/L)\).
The mean value theorem and a decaying envelope for \(\nabla f\) give,
uniformly once \(r/L\le1\),

\[
 \left(\sum_z|A_z-(r^3-1)f(o_z/L)|^2\right)^{1/2}
 \le C_f\frac{r^4}{L}\left(\frac Lr\right)^{3/2}.
 \tag{SP14}
\]

Indeed the pointwise error is at most
\(C_fr^4L^{-1}(1+|o_z/L|)^{-s}\), for a fixed sufficiently large
\(s\); the sampled envelope square sum is at most \(C_s(L/r)^3\).
The shifted Riemann sum for \(f^2\), uniformly in the shift modulo the
block period, has error \(O_f(r/L)\). Since
\(r^3-1\ge(7/8)r^3\), expanding the squared norm in SP14 proves

\[
 \sum_z A_z^2
 =\frac{(r^3-1)^2}{r^3}L^3
       \left\{\int_{\mathbb R^3}f(y)^2\,dy+O_f(r/L)\right\}.
 \tag{SP15}
\]

This remains valid for fixed \(r\), variable \(r\), and signed \(f\).
Its leading integral is strictly positive. SP8, SP11 and SP15 give

\[
 \boxed{
 \operatorname{Var}\{X_L(f)-Z^{\mathrm{point}}_{L,r,\tau}(f)\}
 \asymp_{f,\beta_c,\psi}
       \frac{r^3L^3}{\Gamma_L^2}
 \asymp_{f,\beta_c,\psi}
       \frac{r^3}{\chi_{\lfloor L\rfloor}},
 \qquad r\ge2,\quad r=o(L).
 }
 \tag{SP16}
\]

The first comparison's constants do not in fact need \(\psi\), if its
normalizer is left explicitly in the denominator. Thus this concrete
same-sample reconstruction has vanishing mean-square error **if and only
if** \(r^3/\chi_{\lfloor L\rfloor}\to0\), within the stated sublinear
spacing regime. The observation density is exactly \(\rho_r=r^{-3}\);
the condition can equally be written \(\rho_r\chi_{\lfloor L\rfloor}
\to\infty\).

The already established original-model bound \(\chi_n\ge cn^{4/3}\)
supplies the explicit sufficient range \(r=o(L^{4/9})\). No equality
or critical exponent for \(\chi_L\) is assumed. The upper bound also
transfers all fixed mixed moments in the vanishing-error regime, by
SP13, the existing uniform source moments, and product telescoping as
in HG27. It does not show convergence of the retained point statistic.

## 6. Scope, source and handoff

The gain over the plane-grid estimate is in the number of retained sites:
SP6 uses one point per volume \(r^3\). Its error has a different power
of \(r\). The matching lower bound concerns the source map SP6, including
its block mass weights. It is not an information-theoretic impossibility
theorem for every nonlinear statistic of the same infinite point record.
The latter would require an additional argument and is not claimed.

The finite Neumann graph is used for deterministic edge flows only. Every
spin in SP1--SP16 has the original infinite-volume law at \(\beta_c\).
The extra independence in SP10 is conditional on the original complement;
the unconditioned point record continues to carry its critical dependence.
The exact composition SP9 therefore cannot be interpreted as a product
coarse-spin measure or an independent-increment decomposition.

The root rules and this unit's three task documents were read completely
earlier in this branch. No other unit was modified. The author is also a
coauthor of HG07, whose Gaussian domination convention and critical-state
passage are predecessors here. At the initial writing, its corrected freeze was
29,068 bytes / 748 LF, SHA256
`fb509b89096b806b29435bb545a328ff3fc5567afd62b7df37f01e8a23ba9e86`.
The final companion is 29,574 bytes / 757 LF, SHA256
`59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61`.
Its intervening revision makes HG33's logarithmic cocycle and both
endpoint hypotheses explicit; no premise used by SP changes. The complete
[nonauthor HG review](../msg/review-harmonic-grid-response-batch-07.md)
passes this final version after reading both corrected passages. That
review was read completely here. A review of this short manuscript must
not be counted as another independent proof of HG
when its reviewer contributed to that predecessor. The new matters for
such a review are the finite torus edge-flow reduction, Neumann spectrum,
uniform resistance constant, actual point-source map, conditional lower
bound, and uniform Schwartz asymptotic.

No additional external theorem is used for the finite resistance
calculation. The primary Gaussian domination and critical-state sources
are those explicitly checked in HG Section 1 and its source record. No
new search or simulation was made for this short continuation.
**New mathematical programs executed: zero. Old checker reruns: zero.**

The preserved result is a rigorous density-sensitive reconstruction of
the original source and a sharp variance threshold for that particular
reconstruction. It leaves the retained correlated law, fixed amplitude,
full-sequence uniqueness and non-Gaussian conformal target unpaid.
