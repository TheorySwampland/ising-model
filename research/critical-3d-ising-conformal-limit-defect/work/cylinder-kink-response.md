# Controlled kink response in a critical free cylinder

Research date: 2026-10-08. A finite free cylinder has a polynomial spectral gap even for signed couplings. Together with a local Perron-affinity bound that does not require equal pressures, this gives controlled gluing of actual defect segments. After subtracting their bulk pressures and individual interface costs, sufficiently separated kinks have a convergent interaction remainder. Ordinary periodic kink words also have an explicitly controlled excess pressure.

All results below concern finite free transverse width. They do not give an infinite-width overlap, a generic fixed-angle ribbon bound, or a continuum displacement normalization.

The later [canonical junction and relocation theorem](junction-relocation.md) identifies normalized physical bridge insertions in infinite width and controls ratios obtained by preserving the local kink transitions. It gives width-uniform displacement-over-gap errors, actual growing-kink full-space limits, and summable interaction for compact-excursion relocation. These relative ratios do not require a positive limit for the individual affinities estimated here.

## Cylinder and local affinity

Fix a finite nonempty \(W\subset\mathbb Z^2\), write \(A=|W|\), and use free transverse boundary. Let \(K=K_{\rm IR}\ge1\), and put

\[
L=\lceil2KA\rceil,\qquad
\rho=2^{-1/L},\qquad
M_W=K^2\left(H_{L-1}+\frac{28}{9}\right),
\qquad H_n=\sum_{j=1}^n\frac1j.
\tag{1}
\]

The [free-cylinder theorem](../msg/free-cylinder-spin-bound.md) proves, for the positive critical comparison model,

\[
g_W(n)\le K/n,\qquad
g_W(n)\le(K/L)2^{1-\lfloor n/L\rfloor}\quad(n\ge L),
\qquad
\sum_{n\ge1}n\,g_W(n)^2\le M_W.
\tag{2}
\]

The separator has \(A\) vertices. Vertex Simon comparison contracts by \(KA/L\le1/2\); stopping the iteration with a residual distance in \([L,2L)\) retains the \(K/L\) prefactor. This is why the weighted sum is logarithmic in \(A\).

For the actual sharp kink geometry, keep the same positive vertical matrix

\[
B(s,t)=\exp\left(\beta_c\sum_{a\in W}s_at_a\right).
\]

For any admissible signed transverse field \(|\kappa_i(e)|\le\beta_c\), define

\[
D_i(s)=\exp\left(\sum_{e\subset W}\kappa_i(e)\sigma_e(s)\right),
\quad T_i=D_i^{1/2}BD_i^{1/2},
\quad S_i=B^{1/2}D_iB^{1/2}.
\tag{3}
\]

Both are symmetric positive definite. Their common Perron eigenvalue is \(\Lambda_i\); their positive unit Perron vectors are \(\psi_i,\chi_i\), respectively. The physical slice law is \(\psi_i^2\).

For two fields, write

\[
V=\sum_e[\kappa_1(e)-\kappa_0(e)]\sigma_e,\qquad
b=\sum_e|\kappa_1(e)-\kappa_0(e)|,\qquad
p=\log(\Lambda_1/\Lambda_0).
\]

The [local affinity theorem](../msg/cylinder-local-affinity.md#general-local-comparison) gives

\[
\boxed{\quad
a_\chi:=\langle\chi_0,\chi_1\rangle\ge e^{-b^2M_W},
\qquad
a_\psi:=\langle\psi_0,\psi_1\rangle
\ge\frac{\cosh(p/2)}{\cosh(b/2)}e^{-b^2M_W}.
\quad}
\tag{4}
\]

For fixed source size and strength these are polynomial bounds in \(A\), uniform over the signed background and the location of the change. Neither reflection symmetry nor \(\Lambda_0=\Lambda_1\) is needed.

Here are the two exact identities behind this extension. The ratio for \(N\) consecutive changed slices is

\[
H_N=\langle\chi_0,(S_1/\Lambda_0)^N\chi_0\rangle.
\]

After division by \(e^{Np}\), it is a probability moment sequence with limit \(a_\chi^2\). Its second logarithmic difference is unchanged by that division. The actual two-endpoint source comparison bounds that difference by \(2b^2g_W(n)^2\) at separation \(n\). Nonnegative summation therefore gives
\(-2\log a_\chi\le2b^2M_W\).

The physical normalization is retained by the exact relation

\[
\boxed{\quad
a_\chi\cosh(p/2)
=\langle\psi_0,\cosh(V/2)\psi_1\rangle.
\quad}
\tag{5}
\]

Indeed the left and right Perron equations give
\(a_\chi=e^{-p/2}\langle\psi_0,e^{V/2}\psi_1\rangle
=e^{p/2}\langle\psi_0,e^{-V/2}\psi_1\rangle\).
Adding them proves (5), without commuting a diagonal perturbation past a transfer matrix. If one bond changes by \(\delta\), then \(\cosh(V/2)=\cosh(\delta/2)\) pointwise, so (5) is an exact relation between the two overlaps. For a full bond flip, \(b=2\beta_c\), and \(a_\chi\ge e^{-4\beta_c^2M_W}\).

## Full signed transfer gap

The gap statement is broader than the sharp-product setup (3): it also permits longitudinally constant signed vertical couplings of magnitude at most \(\beta_c\). The resulting physical \(T\) is real symmetric with strictly positive entries, although some eigenvalues may be negative. If \(\Lambda\) is its Perron eigenvalue and \(\psi\) its unit Perron vector, then

\[
\boxed{\quad
|\lambda|/\Lambda\le\rho
\quad\text{for every non-Perron eigenvalue},\qquad
\|(T/\Lambda)^N-\psi\psi^{\mathsf T}\|_{2\to2}\le\rho^N.
\quad}
\tag{6}
\]

Thus the absolute spectral gap is at least \((\log2)/(2L)\). The full slice covariance satisfies

\[
|\operatorname{Cov}(F_0,G_N)|
\le\rho^N\sqrt{\operatorname{Var}F\,\operatorname{Var}G}
\tag{7}
\]

for arbitrary physical slice observables, with no support-size factor.

To verify (6), use the established [Newman and Walsh comparison](critical-modulus.md#transfer-to-a-local-observable), retaining the positive cylinder in (2) as reference. For an eigenvector \(v\perp\psi\), the finite-slice observable \(f=v/\psi\) has mean zero, variance one, and finite Walsh weight \(\mathcal W(f)\). Its covariance at separation \(2n\) is exactly \((\lambda/\Lambda)^{2n}\), while the comparison bounds it by \(\mathcal W(f)^2g_W(2n)\). Taking \(2n\)-th roots at fixed width removes the finite observable-dependent constant and proves \(|\lambda|/\Lambda\le2^{-1/L}\). The spectral theorem gives (6)–(7).

For the common positive \(B\) in (3), \(T_i\) and \(S_i\) are isospectral, so the same norm bound holds for \(S_i\) and \(\chi_i\). The full proof, including signed verticals and the finite-volume interface, is in [the gap note](../msg/cylinder-signed-gap-gluing.md#full-transfer-gap).

## Actual sharp product

Consider consecutive plateaus with slice patterns \(j_1,\ldots,j_k\), lengths \(N_1,\ldots,N_k\), and Perron exterior patterns \(j_0,j_{k+1}\). The amplitude after subtracting each plateau's pressure is

\[
Z_W=
\left\langle\chi_{j_{k+1}},
\left(S_{j_k}/\Lambda_{j_k}\right)^{N_k}
\cdots
\left(S_{j_1}/\Lambda_{j_1}\right)^{N_1}
\chi_{j_0}\right\rangle.
\tag{8}
\]

For equal exterior patterns \(j_0=j_{k+1}=0\), the actual partition ratio relative to the stationary pattern-zero cylinder is exactly

\[
\mathcal Z_W=
\prod_{i=1}^k(\Lambda_{j_i}/\Lambda_0)^{N_i}\,Z_W.
\tag{9}
\]

The \(S_i\) convention is essential: a naive product of \(T_i\) instead places geometric-mean transverse weights at joining slices. Equations (8)–(9) describe the sharp physical coupling changes with the original common vertical interactions.

For a rectangular \(W\), an axis-parallel twist line is represented in a slice by a dual path to the free boundary. Moving its transverse position by one dual edge flips the one crossed primal bond. Thus a sequence of actual line moves supplies the patterns in (8). The complete sign paths are retained. Returning to the same transverse position need not return to the same slice sign field; a closed dual chain can remain. All stated closing conditions concern the actual fields, not just their marked positions.

## Controlled gluing

Suppose every adjacent overlap in (8), including the two exterior transitions, is at least \(a>0\), and put

\[
\varepsilon_i=\rho^{N_i}\le a^2/8.
\]

Then

\[
\boxed{\quad
\left|-\log Z_W-
\sum_{i=0}^k[-\log\langle\chi_{j_i},\chi_{j_{i+1}}\rangle]\right|
\le\frac3{a^2}\sum_{i=1}^k\varepsilon_i.
\quad}
\tag{10}
\]

Also \(0<Z_W\le1\), by positivity and contractivity, even without a dwell condition.

This estimate does not substitute Perron projectors inside a noncommuting product without controlling the error. A short recursion proves it. For unit vectors \(u_i\) with adjacent overlaps at least \(a\), write each block as \(u_iu_i^{\mathsf T}+R_i\), with \(\|R_i\|\le\varepsilon_i\) and \(R_i\) orthogonal to \(u_i\) on both sides. The propagated vector has form \(c_i(u_i+r_i)\), where \(c_i>0\), \(r_i\perp u_i\), and induction gives \(\|r_i\|\le2\varepsilon_i/a\le a/4\). The relative error in the next overlap is at most \(2\varepsilon_i/a^2\le1/4\). Summing its logarithm, including the final exterior pairing, proves (10) with constant three. The complete recursion is in [the gluing proof](../msg/cylinder-signed-gap-gluing.md#projected-block-gluing).

If adjacent fields differ by total coupling change at most \(b_*\), (4) permits \(a=e^{-b_*^2M_W}\). In particular, for actual one-bond full-strength moves, take \(b_*=2\beta_c\). Each interface then costs at most \(4\beta_c^2M_W=O(\log(A+1))\).

A sufficient length for a uniformly bounded error per block is

\[
N_i\ge L\log_2(8/a^2)=O(A\log(A+1))
\tag{11}
\]

when \(b_*\) is fixed. To make the total error at most \(\epsilon>0\), it suffices to take
\(N_i\ge L\log_2\max\{8/a^2,3k/(\epsilon a^2)\}\).
Thus the pressure-subtracted cost of \(k\) separated unit kinks is \(O(k\log(A+1))\), with its interaction error controlled explicitly.

There is also an [entrywise alternative](../msg/cylinder-local-affinity.md#uniform-settling-and-arbitrary-positive-boundary) for arbitrary nonzero nonnegative boundary vectors. It proves a relative Perron-projector comparison and then multiplies entrywise inequalities. Its sufficient length is \(O(A^2+A\log(k/\epsilon))\). The shorter scale in (11) uses Perron boundary data and controlled adjacent overlaps.

## Periodic kink pressure

Let an ordinary periodic word of actual slice fields have \(r\) blocks. Set \(j_{r+1}=j_1\), and suppose all cyclic overlaps \(b_i=\langle\chi_{j_i},\chi_{j_{i+1}}\rangle\) are at least \(a\). Define

\[
\mathsf M=
(S_{j_r}/\Lambda_{j_r})^{N_r}\cdots
(S_{j_1}/\Lambda_{j_1})^{N_1}.
\]

Then

\[
\boxed{\quad
\left|\log r(\mathsf M)-\sum_{i=1}^r\log b_i\right|
\le\frac3{a^2}\sum_{i=1}^r\rho^{N_i}.
\quad}
\tag{12}
\]

Here \(r(\mathsf M)\) is the spectral radius, and the dwell condition is the same as in (10). Apply (10) to \(q\) repetitions with matching Perron endpoints, divide by \(q\), and use the positive matrix Perron limit. No self-adjoint spectral-gap claim is made for the nonsymmetric period product.

The actual longitudinal pressure per superperiod is
\(\sum_iN_i\log\Lambda_{j_i}+\log r(\mathsf M)\).
Its excess cost after subtracting the individual plateau pressures is nonnegative, because \(r(\mathsf M)\le1\), and differs by the displayed error from the sum of the cyclic interface costs. This is a finite-free-width periodic pressure statement, not a screw-periodic model with an unaccounted spatial translation.

## Sparse interaction remainder

Fix \(W\) and an infinite sequence of actual patterns \(j_0,j_1,\ldots\), with adjacent overlaps
\(\gamma_i=\langle\chi_{j_{i-1}},\chi_{j_i}\rangle\ge a>0\).
Use a matching right Perron endpoint and define

\[
Z_k=\left\langle\chi_{j_k},
(S_{j_k}/\Lambda_{j_k})^{N_k}\cdots
(S_{j_1}/\Lambda_{j_1})^{N_1}\chi_{j_0}\right\rangle,
\qquad
\mathcal R_k=-\log Z_k+\sum_{i=1}^k\log\gamma_i.
\]

The same recursion makes \(\mathcal R_k\) a partial sum of local logarithmic interaction corrections. If \(\sum_i\rho^{N_i}<\infty\) and each term is at most \(a^2/8\), then

\[
\boxed{\quad
\mathcal R_k\longrightarrow\mathcal R_\infty\in\mathbb R,
\qquad
|\mathcal R_\infty-\mathcal R_k|
\le\frac3{a^2}\sum_{i\ge k}\rho^{N_i}.
\quad}
\tag{13}
\]

For example,
\(N_i\ge L[\log_2(8/a^2)+(1+\eta)\log_2(i+1)]\), \(\eta>0\), gives the explicit tail \(3k^{-\eta}/(8\eta)\). The [full source proof](../msg/cylinder-signed-gap-gluing.md#sparse-sequence-interaction-remainder) retains the endpoint indexing: the final block is absorbed by its matching Perron vector, and its length affects the next extension.

This is a convergent interaction remainder defined through finite physical amplitudes after subtraction of their explicit bulk pressures and exact individual interface costs. It is not an unnormalized infinite partition ratio.

## Scope and review

The full physical gap allows longitudinally constant signed vertical couplings. The local affinity and actual sharp kink products use the common positive vertical matrix in (3), with signed transverse patterns. The finite free transverse boundary, the actual closing sign fields, and the plateau pressures remain part of every conclusion.

The dwell condition prevents using the gluing formula for an arbitrary dense kink sequence. The sparse limit first fixes \(W\). No infinite-width limit of its remainder, polynomial affinity for growing restrictions of the infinite-width slice law, generic one-logarithm ribbon tension, or displacement-field normalization is established.

The two complete source proofs have [independent local-affinity review](../msg/cylinder-local-affinity-review.md) and [independent gap-and-gluing review](../msg/cylinder-signed-gap-gluing-review.md), including the periodic pressure corollary. The research lead independently reconstructed both sources. The [author-independent actual-file review](../msg/cylinder-kink-response-review.md) passed the complete canonical synthesis and both source proofs, including every normalization, constant, boundary condition, and order of limits. No substantive correction was required.
