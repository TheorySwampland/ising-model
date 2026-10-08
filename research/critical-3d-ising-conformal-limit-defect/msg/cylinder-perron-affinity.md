# Polynomial Perron affinity in a critical free cylinder

Research date: 2026-10-08. This note checks and proves a new combination of the critical infrared bound, a longitudinal separator inequality, and the exact finite-strip line-shift identity. It gives a polynomial lower bound for the overlap of the full physical slice laws in the compatible finite transverse strips. It is stronger in scope than an allocation-marginal affinity bound, but it is not yet a bound for growing restrictions of the infinite-width slice laws.

## Statement

Put \(\beta=\beta_c\) and \(K=K_{\rm IR}\ge1\). Let \(W\subset\mathbb Z^2\) be a finite transverse set compatible with the exact line-shift involution of [line-shift.md](../work/line-shift.md): it contains the flipped bond endpoints and is invariant under \((x,y)\mapsto(2-x,y)\). Use free transverse boundary and infinite longitudinal extent. Let

\[
A=|W|,\qquad L=\lceil2KA\rceil,
\qquad \mathfrak h_{L-1}=\sum_{n=1}^{L-1}\frac1n.
\tag{1}
\]

Denote the two physical transfer Perron vectors by \(\psi_0,\psi_1\), normalized in Euclidean norm, and their bond-centered versions by \(\chi_0,\chi_1\). These are the original straight twist and its one-lattice-step translation in the same compatible strip. Their overlaps satisfy

\[
\boxed{\quad
\langle\chi_0,\chi_1\rangle
\ge\exp\!\left[-4\beta^2K^2
\left(\mathfrak h_{L-1}+\frac{28}{9}\right)\right].
\quad}
\tag{2}
\]

For this actual binary unit shift there is also the exact identity

\[
\boxed{\quad
\langle\chi_0,\chi_1\rangle
=\cosh\beta\,\langle\psi_0,\psi_1\rangle.
\quad}
\tag{3}
\]

Consequently the full physical slice affinity obeys

\[
\boxed{\quad
\mathcal A_W:=\sum_s\sqrt{\pi_{0,W}(s)\pi_{1,W}(s)}
=\langle\psi_0,\psi_1\rangle
\ge\frac1{\cosh\beta}
\exp\!\left[-4\beta^2K^2
\left(\mathfrak h_{L-1}+\frac{28}{9}\right)\right].
\quad}
\tag{4}
\]

Here \(\pi_{i,W}(s)=\psi_i(s)^2\) are the stationary slice laws of the two infinite cylinders. In particular, (4) is at least \(c_{\beta,K}A^{-4\beta^2K^2}\). For the compatible sets

\[
W_R=\{-R,\ldots,R+2\}\times\{-R-1,\ldots,R+2\},
\]

whose cardinality is \((2R+3)(2R+4)\), it gives

\[
\mathcal A_{W_R}\ge c'_{\beta,K}(1+R)^{-8\beta^2K^2}.
\tag{5}
\]

All constants are independent of transverse width. The exponent is an upper-control exponent from the estimates, not an asserted critical fidelity exponent.

## A separator estimate on the positive cylinder

Let \(G_W\) be the two-point function of the all-positive critical Ising model on \(W\times\mathbb Z\), with free transverse boundary. Define

\[
g_W(n)=\max_{a,b\in W}
G_W((a,0),(b,n)),\qquad n\ge0.
\]

Ferromagnetic domain monotonicity and the established full-lattice infrared bound imply

\[
0\le g_W(n)\le\frac K n\quad(n\ge1),
\qquad g_W(0)=1.
\tag{6}
\]

Only the elementary vertex-separator form of Simon's inequality is needed:

\[
G(x,y)\le\sum_{b\in B}G(x,b)G(b,y)
\tag{7}
\]

when \(B\) separates \(x\) from \(y\) in a finite zero-field ferromagnetic graph. A checked primary statement is Marcin Lis, [*On boundary correlations in planar Ashkin–Teller models*, Proposition 18, pp. 23–24](https://arxiv.org/pdf/2009.12131), specialized to zero four-spin coupling. That section explicitly concerns general graphs. Thus no planar hypothesis or Lieb refinement is needed here.

A short positive-current justification fixes the normalization in (7). For two currents with sources \(\{x,y\},\varnothing\), their union contains an \(x\)-to-\(y\) path, hence reaches some \(b\in B\). Bound its weight by the sum of the indicators \(\mathbf1_{\{x\leftrightarrow b\}}\). Switching current colors along an \(x\)-to-\(b\) path changes the source pair to \((\{b,y\},\{x,b\})\). Under the latter source pair, connectivity from \(x\) to \(b\) is automatic. Dividing the resulting inequality by the squared sourceless current partition function gives (7). This is the standard positive-current switching argument; no signed-current positivity is used.

Apply (7) in finite free cylinders with the separator \(B=W\times\{L\}\), a source in slice zero, and a target in slice \(n>L\). Every nearest-neighbor path between these vertices intersects that slice. Pass to the infinite cylinder at fixed \(n,L\); the finite separator sum and its bounded correlations converge. Longitudinal stationarity and (6) give

\[
g_W(n)\le\frac{AK}{L}\,g_W(n-L)
\le\frac12g_W(n-L),\qquad n>L.
\tag{8}
\]

This avoids any issue about which edges of a finite cut are counted: it uses one separating vertex slice. Iterating until the remaining distance lies in \([L,2L)\), then applying the infrared bound once more, retains a necessary small prefactor:

\[
\boxed{\quad
g_W(n)\le\frac K L\,2^{1-\lfloor n/L\rfloor},
\qquad n\ge L.
\quad}
\tag{9}
\]

At \(n=L\), this is simply (6). The proof first stays in finite free cylinders and then takes their usual transfer-matrix limit. No prescribed-boundary version of (7) is required.

## Weighted summability with a logarithmic width cost

Split the sum below at \(L\). For \(n<L\), (6) gives \(n g_W(n)^2\le K^2/n\). On a tail block \(kL\le n<(k+1)L\), (9) and the crude bound \(\sum n\le(k+1)L^2\) give

\[
\sum_{n=kL}^{(k+1)L-1}n g_W(n)^2
\le K^2(k+1)4^{-(k-1)}.
\]

Since \(\sum_{k\ge1}(k+1)4^{-(k-1)}=28/9\),

\[
\boxed{\quad
\sum_{n=1}^{\infty}n g_W(n)^2
\le K^2\left(\mathfrak h_{L-1}+\frac{28}{9}\right).
\quad}
\tag{10}
\]

The scale \(L\) is of order the number of transverse sites. The logarithm comes from summing the critical \(n^{-1}\) weighted bound up to that scale; the cylinder supplies a summable tail beyond it. This does not claim a sharp cylinder correlation length.

## Actual endpoint interaction

Use the exact finite-strip segment ratio \(H_{N,W}\) and its positive probability moment measure from the line-shift theorem. Set

\[
\mathcal E_{k,W}
=\log\frac{H_{k+2,W}H_{k,W}}{H_{k+1,W}^2},
\qquad k\ge0.
\tag{11}
\]

Its moment representation gives \(\mathcal E_{k,W}\ge0\). Geometrically, (11) is the mixed logarithmic response to extending both endpoints of a shifted segment of length \(k\). The two flipped transverse bonds are at longitudinal distance \(k+1\).

Interpolate these two actual bond flips from zero to full strength. Each coefficient has magnitude \(2\beta\), the two edges are distinct, and all intervening signed couplings remain bounded by \(\beta_c\). Apply the normalized signed energy product bound with the **all-positive cylinder** as comparison graph. Both crossed propagator products are bounded by \(g_W(k+1)^2\). Thus

\[
\boxed{\quad
0\le\mathcal E_{k,W}
\le8\beta^2g_W(k+1)^2.
\quad}
\tag{12}
\]

For precision, this comparison can be proved in finite free cylinders, with the two endpoint changes fixed. Their positive comparison propagators increase to \(G_W\), and their signed local expectations converge to the corresponding unique finite-width strip laws. Bounded integration in the two interpolation parameters passes the inequality to the infinite cylinder. Using the full critical \(G_c\) instead at this step would discard the useful cylinder tail.

## From endpoint interaction to Perron overlap

Retain the transfer notation of the existing finite-strip theorem:

\[
T_i=D_i^{1/2}BD_i^{1/2},\qquad
S_i=B^{1/2}D_iB^{1/2},\qquad i=0,1,
\]

with a common Perron eigenvalue \(\Lambda\), and normalized positive vectors \(\psi_i,\chi_i\), respectively. The compatible involution \(U\) gives

\[
D_1=UD_0U=D_0Q,\quad UBU=B,
\quad\psi_1=U\psi_0,\quad\chi_1=U\chi_0.
\tag{13}
\]

The previously established exact segment identity reads

\[
H_{N,W}=\langle\chi_0,(S_1/\Lambda)^N\chi_0\rangle,
\qquad H_{0,W}=1.
\]

Because the top eigenvalue is simple and its eigenvector is \(\chi_1\),

\[
H_{\infty,W}:=\lim_{N\to\infty}H_{N,W}
=\langle\chi_0,\chi_1\rangle^2>0.
\tag{14}
\]

Write \(r_k=H_{k+1,W}/H_{k,W}\). Positivity of the moment measure gives increasing \(r_k\), and (14) implies \(r_k\to1\). Therefore

\[
-\log r_n=\sum_{k=n}^{\infty}\mathcal E_{k,W},
\]

and nonnegative summation yields the exact weighted identity

\[
\boxed{\quad
-\log H_{\infty,W}
=\sum_{k=0}^{\infty}(k+1)\mathcal E_{k,W}.
\quad}
\tag{15}
\]

Equations (10), (12), and (15) prove (2). The earlier exponential-in-\(|W|\) bound is not needed to estimate the right side; only the exact finite-strip identities and positivity enter.

## The physical slice bridge

The bond-centered and physical Perron vectors satisfy

\[
\chi_i=\Lambda^{-1/2}B^{1/2}D_i^{1/2}\psi_i.
\]

Using \(D_1=D_0Q\), the Perron equation for the symmetric \(T_0\), and commutation of its diagonal factors, one gets

\[
\begin{aligned}
\langle\chi_0,\chi_1\rangle
&=\Lambda^{-1}
\langle\psi_0,D_0^{1/2}BD_1^{1/2}\psi_1\rangle\\
&=\Lambda^{-1}\langle\psi_0,T_0Q^{1/2}\psi_1\rangle
=\langle\psi_0,Q^{1/2}\psi_1\rangle.
\end{aligned}
\tag{16}
\]

All vector coordinates are positive. Since \(Q^{1/2}\in[e^{-\beta},e^{\beta}]\), (16) already implies the safe comparison
\(\langle\psi_0,\psi_1\rangle\ge e^{-\beta}\langle\chi_0,\chi_1\rangle\).

The actual unit shift permits the stronger exact relation (3). Indeed \(UQU=Q^{-1}\), because \(D_1=UD_0U\) and \(U^2=I\). The weight \(\psi_0(s)\psi_0(Us)\) is invariant under \(s\mapsto Us\). Consequently the right side of (16) is unchanged when \(Q^{1/2}\) is replaced by \(Q^{-1/2}\). Finally \(Q=e^{2\beta\sigma_e}\), so

\[
\frac{Q^{1/2}+Q^{-1/2}}2=\cosh\beta
\]

pointwise. Averaging proves (3). Since the stationary physical slice laws are precisely \(\psi_i^2\), their Hellinger affinity is \(\langle\psi_0,\psi_1\rangle\), proving (4).

For the polynomial form, use \(\mathfrak h_{L-1}\le1+\log L\) and \(L\le3KA\). This gives the stated power in \(A\), and \(|W_R|=O((1+R)^2)\) gives (5).

## Softened physical fidelity susceptibility

The same cylinder cutoff gives an additional bound along the actual admissible scalar seam path. On the shifted transverse bond in every longitudinal slice, put coupling \(\beta(2t-1)\), \(0\le t\le1\). Let \(\psi_{t,W}\) be the normalized positive physical transfer Perron vector, and let \(C_{t,W}(n)\) be the centered correlation of that bond energy between slices separated by \(n\).

The already established physical-transfer identity, equation (29) of [softened-pressure-regularity.md](../work/softened-pressure-regularity.md), is

\[
\|\partial_t\psi_{t,W}\|^2
=\beta^2\int\left(\frac{1+\lambda}{1-\lambda}\right)^2
\,d\rho_{t,W}(\lambda)
=\beta^2\left[C_{t,W}(0)
+4\sum_{n\ge1}n C_{t,W}(n)\right].
\tag{17}
\]

The second equality uses \(((1+\lambda)/(1-\lambda))^2=1+4\sum_{n\ge1}n\lambda^n\). The finite-strip measure has no centered atom at one, and its positive spectral representation justifies the sum.

Throughout this path, the same signed comparison gives

\[
0\le C_{t,W}(n)\le2g_W(n)^2\quad(n\ge1),
\qquad C_{t,W}(0)\le1.
\]

Consequently

\[
\boxed{\quad
\sup_{0\le t\le1}\|\partial_t\psi_{t,W}\|^2
\le\beta^2\left[1+8K^2
\left(\mathfrak h_{L-1}+\frac{28}{9}\right)\right].
\quad}
\tag{18}
\]

This is logarithmic growth in transverse area for the physical fidelity susceptibility of the **scalar seam energy** path, including its one-sided endpoint derivatives. It is not a width-independent bound and is not a derivative in the inadmissible pure-vector coupling direction. The endpoint affinity bound (4) was proved separately through the exact endpoint interaction sum; no finite-shift lower bound is inferred from a path-length estimate alone.

## Scope

The result applies to the full physical slice distributions of the compatible finite-free-transverse cylinders. These distributions are not the restrictions of the full infinite-width critical states to \(W_R\). Fixed-observable local convergence does not by itself transfer a width-dependent polynomial affinity bound to such growing restrictions.

The estimate allows the Perron overlap to vanish as \(R\to\infty\). It proves neither a positive infinite-width fidelity nor an atom at one in the infinite-width segment spectral measure. The additional scalar estimate (18) still gives no width-independent second inverse-gap moment for the physical vector and no displacement-field normalization.

Equation (4) bounds the order-\(1/2\) Rényi divergence by \(O(\log|W|)\). It does not upper-bound relative entropy, and does not assert that the two slice laws become close in total variation. The new conclusion is a polynomial finite-strip lower bound for a full spin affinity, obtained without passing through allocation coarse graining.

The later [cylinder kink theorem](../work/cylinder-kink-response.md) extends local affinity to arbitrary signed transverse backgrounds and unequal plateau pressures in one free cylinder. A full signed transfer gap then gives controlled sharp segment products, periodic excess pressure, and a sparse-kink interaction remainder. Its shorter dwell scale uses Perron boundary vectors and the polynomial adjacent overlaps; its conclusions still retain finite free transverse width.

## Review interface

The complete note and the companion cylinder estimate passed the [independent actual-file review](cylinder-perron-affinity-review.md), including the separator iteration and retained \(K/L\) prefactor, the \(28/9\) tail sum, the endpoint coefficient, the weighted logarithmic identity, the exact physical-slice bridge, and the scalar susceptibility bound. The compatible finite-strip transfer construction is used as an already reviewed dependency. The review preserves the finite-free-strip scope and found no correction.
