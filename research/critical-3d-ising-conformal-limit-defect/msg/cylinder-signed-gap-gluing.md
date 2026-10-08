# Signed cylinder gap and sparse kink gluing

Research date: 2026-10-08. This note combines the established signed spin-product comparison with the [free cylinder spin bound](free-cylinder-spin-bound.md). It proves a gap for the full finite-width signed transfer matrix, including every physical slice observable, and a quantitative gluing theorem for long blocks with polynomial adjacent Perron overlap. At fixed width, summable block errors also give a convergent interaction remainder for an infinite sparse sequence of kinks, defined through finite amplitudes.

## Full transfer gap

Let \(W\subset\mathbb Z^2\) be finite and nonempty, put \(m=|W|\), and use free transverse boundary. Give the nearest-neighbor transverse edges and the vertical edges of \(W\times\mathbb Z\) longitudinally constant real couplings of magnitude at most \(\beta_c\). Thus, for slice configurations \(s,t\in\{\pm1\}^W\),

\[
D(s)=\exp\!\left(\sum_{ab\subset W}\kappa_{ab}s_as_b\right),
\quad
B(s,t)=\exp\!\left(\sum_{a\in W}\kappa_a^{\rm vert}s_at_a\right),
\quad
T=D^{1/2}BD^{1/2}.
\tag{1}
\]

The matrix \(T\) is real symmetric with strictly positive entries. Its eigenvalues need not all be positive when vertical couplings are signed. Let \(\Lambda>0\) be its Perron eigenvalue and \(u>0\) its Euclidean unit Perron vector. Set

\[
K=K_{\rm IR}\ge1,
\qquad L=\lceil2Km\rceil,
\qquad \rho=2^{-1/L}.
\tag{2}
\]

Then every non-Perron eigenvalue obeys

\[
\boxed{\quad
\frac{|\lambda|}{\Lambda}\le\rho,
\qquad
\left\|(T/\Lambda)^N-uu^{\mathsf T}\right\|_{2\to2}
\le\rho^N,
\quad N\ge1.
\quad}
\tag{3}
\]

In particular the absolute spectral gap is at least \((\log2)/(2L)\), hence at least a constant times \((m+1)^{-1}\), uniformly over these signed couplings.

**Proof.** The canonical Newman comparison and its finite Walsh extension are already established in [critical-modulus.md, equations (3)–(6)](../work/critical-modulus.md). Retaining the positive cylinder as the comparison graph gives, for arbitrary real observables \(F,G\) on one complete slice,

\[
\left|\operatorname{Cov}_\kappa(F_0,G_n)\right|
\le W(F)W(G)g_W(n),
\qquad
W(F)=\sum_{A\subset W}|A|\,|\widehat F(A)|.
\tag{4}
\]

Here \(g_W\) is the maximum positive-cylinder spin two-point function over transverse endpoints. Indeed the absolute-coupling model is bounded by the all-positive cylinder, and the same finite sum of monomial comparisons used in the cited note gives (4). Its uniqueness hypothesis holds by domination by the homogeneous critical ferromagnet; alternatively every fixed finite-width model has the usual positive-transfer limit. Finite free approximants therefore converge to this same signed cylinder state. The Walsh weight is finite; for example \(W(F)\le m2^{m/2}\|F\|_\infty\).

The stationary physical slice law is \(\pi(s)=u(s)^2\), and its transition matrix is

\[
P(s,t)=\frac{T(s,t)u(t)}{\Lambda u(s)}.
\tag{5}
\]

For a real unit eigenvector \(v\perp u\) of \(T\), define the full-slice observable \(f(s)=v(s)/u(s)\). Every denominator is positive, so \(f\) is bounded at this fixed finite width, with \(\pi(f)=0\) and \(\pi(f^2)=1\). The transfer identity gives

\[
\operatorname{Cov}_\kappa(f_0,f_{2n})
=\left(\frac{\lambda}{\Lambda}\right)^{2n}.
\tag{6}
\]

For \(2n\ge L\), the cylinder theorem gives

\[
\left|\frac{\lambda}{\Lambda}\right|^{2n}
\le W(f)^2\frac KL\,2^{1-\lfloor2n/L\rfloor}.
\tag{7}
\]

Take \(2n\)-th roots and then \(n\to\infty\) at fixed \(W\) and fixed couplings. The finite observable-dependent prefactor disappears, proving the first inequality in (3). Real symmetry then proves the operator bound by the spectral theorem. Finally \(1-e^{-x}\ge x/2\) for \(0\le x\le1\), applied to \(x=(\log2)/L\), gives the stated absolute gap. \(\square\)

Thus (3) controls the entire slice space. In particular,

\[
\left|\operatorname{Cov}_\kappa(F_0,G_N)\right|
\le\rho^N
\sqrt{\operatorname{Var}_\pi F\,
\operatorname{Var}_\pi G}
\tag{8}
\]

for all physical slice observables, regardless of their spatial support within \(W\). The large Walsh prefactor was used only to detect spectral decay and does not occur in (3) or (8).

## Projected block gluing

The following finite-dimensional lemma is useful because polynomial adjacent overlap is enough; no entrywise approximation to a Perron projector is required.

Let \(u_0,\ldots,u_{k+1}\) be real unit vectors with

\[
b_i=\langle u_i,u_{i+1}\rangle\ge a>0,
\qquad 0\le i\le k.
\tag{9}
\]

For \(1\le i\le k\), suppose

\[
A_i=u_iu_i^{\mathsf T}+R_i,
\qquad R_iu_i=0,
\qquad R_i^{\mathsf T}u_i=0,
\qquad \|R_i\|\le\varepsilon_i\le\frac{a^2}{8}.
\tag{10}
\]

Set

\[
Z=\langle u_{k+1},A_k\cdots A_1u_0\rangle,
\qquad Z_{\rm P}=\prod_{i=0}^k b_i.
\tag{11}
\]

Then \(Z>0\), and

\[
\boxed{\quad
\left|\log\frac{Z}{Z_{\rm P}}\right|
\le\frac{3}{a^2}\sum_{i=1}^k\varepsilon_i.
\quad}
\tag{12}
\]

**Proof.** Start with \(x_0=u_0\), and write recursively

\[
x_i=A_ix_{i-1}=c_i(u_i+r_i),
\qquad \langle u_i,r_i\rangle=0,
\qquad c_i>0,
\tag{13}
\]

with \(c_0=1\), \(r_0=0\). If \(\|r_{i-1}\|\le a/4\), then

\[
\begin{aligned}
c_i
&=c_{i-1}\bigl(b_{i-1}+\langle u_i,r_{i-1}\rangle\bigr),\\
\|r_i\|
&\le
\frac{\varepsilon_i\sqrt{1+\|r_{i-1}\|^2}}
{a-\|r_{i-1}\|}
\le\frac{\sqrt{17}}3\frac{\varepsilon_i}{a}
\le\frac{2\varepsilon_i}{a}
\le\frac a4.
\end{aligned}
\tag{14}
\]

This proves the induction and positivity of every \(c_i\). Each correction to the next overlap, including the final pairing with \(u_{k+1}\), has relative magnitude at most \(2\varepsilon_i/a^2\le1/4\). The initial overlap has zero correction. Therefore \(|\log(1+t)|\le(4/3)|t|\) for \(|t|\le1/4\) yields

\[
\left|\log\frac{Z}{Z_{\rm P}}\right|
\le\frac{8}{3a^2}\sum_{i=1}^k\varepsilon_i
\le\frac3{a^2}\sum_{i=1}^k\varepsilon_i.
\]

The final overlap is positive by the same bound, proving \(Z>0\). \(\square\)

For the normalized transfer blocks in (3), take

\[
A_i=(T_i/\Lambda_i)^{N_i},
\qquad \varepsilon_i=2^{-N_i/L}.
\tag{15}
\]

The sufficient dwell condition is

\[
N_i\ge L\log_2(8/a^2).
\tag{16}
\]

It gives an error at most \(3/8\) per block. To make the total error in (12) at most \(\delta>0\), it suffices instead that

\[
N_i\ge L\log_2\!\left(
\max\left\{\frac8{a^2},\frac{3k}{\delta a^2}\right\}
\right).
\tag{17}
\]

Integer dwell lengths are obtained by taking ceilings. If \(a\ge c(m+1)^{-q}\) with fixed \(c,q>0\), (16) is \(O(m\log(m+1))\), and (17) is \(O(m[\log(m+1)+\log(k+1)+\log^+(1/\delta)])\).

## Exact physical kink product

For an actual sharp change of transverse coupling pattern between longitudinal slices, use the common positive vertical transfer

\[
B(s,t)=\exp\!\left(\beta_c\sum_{a\in W}s_at_a\right),
\qquad S_j=B^{1/2}D_jB^{1/2}.
\tag{18}
\]

Each \(D_j\) is an admissible signed transverse slice weight. The physical matrix \(T_j=D_j^{1/2}BD_j^{1/2}\) and the bond-centered matrix \(S_j\) have the same spectrum: they are respectively \(X_j^{\mathsf T}X_j\) and \(X_jX_j^{\mathsf T}\), with \(X_j=B^{1/2}D_j^{1/2}\). Both are symmetric. Thus (3) also holds for \(S_j\), with its normalized Perron vector \(\chi_j\).

The exact sharp slice pattern is represented by products of the \(S_j\). A direct product of the physical \(T_j\) instead places geometric means of adjacent transverse weights at joining slices, so it should not be substituted for the sharp product in this application.

Consider blocks with patterns \(j_1,\ldots,j_k\), lengths \(N_1,\ldots,N_k\), and Perron exterior patterns \(j_0,j_{k+1}\). The pressure-normalized finite block amplitude is exactly

\[
Z_W=
\left\langle\chi_{j_{k+1}},
\left(S_{j_k}/\Lambda_{j_k}\right)^{N_k}
\cdots
\left(S_{j_1}/\Lambda_{j_1}\right)^{N_1}
\chi_{j_0}\right\rangle.
\tag{19}
\]

For equal exterior patterns \(j_0=j_{k+1}=0\), the actual partition ratio relative to the stationary pattern-zero cylinder is

\[
\mathcal Z_W=
\prod_{i=1}^k
\left(\frac{\Lambda_{j_i}}{\Lambda_0}\right)^{N_i}
Z_W.
\tag{20}
\]

This follows from the usual finite segment transfer identity before taking the exterior lengths to infinity. In particular, the bulk normalization in (19) is explicit even when the finite-strip pressures differ.

A fully established example is any word of the original straight twist and its unit translation in the compatible strip of [cylinder-perron-affinity.md](cylinder-perron-affinity.md). Their common Perron eigenvalue is \(\Lambda\), and their adjacent bond-centered overlap is at least

\[
a_W=\exp[-4\beta_c^2M_W],
\qquad
M_W=K^2\left(H_{L-1}+\frac{28}{9}\right).
\tag{21}
\]

Here \(H_{L-1}=\sum_{n=1}^{L-1}n^{-1}\) is the harmonic number.

Identical adjacent patterns have overlap one. More generally, the [local affinity theorem](cylinder-local-affinity.md) supplies (21) for arbitrary adjacent single-bond line moves in a common free transverse set, without equal-pressure or reflection assumptions. Taking \(a=a_W\) in (12) gives

\[
\boxed{\quad
\left|
-\log Z_W-
\sum_{i=0}^k
\bigl[-\log\langle\chi_{j_i},\chi_{j_{i+1}}\rangle\bigr]
\right|
\le 3a_W^{-2}\sum_{i=1}^k2^{-N_i/L}.
\quad}
\tag{22}
\]

Each actual unit kink has interface cost at most \(4\beta_c^2M_W=O(\log(m+1))\). Dwell lengths of order \(m\log(m+1)\) control the error per block uniformly over the number and order of kinks. Formula (17) makes the total interaction error arbitrarily small. This is an estimate on exact finite-width physical products after their explicit bulk pressure term is removed.

## Sparse sequence interaction remainder

Fix the transverse width and an infinite sequence of admissible patterns \(j_0,j_1,\ldots\), with adjacent Perron overlaps

\[
\gamma_i=\langle\chi_{j_{i-1}},\chi_{j_i}\rangle\ge a>0.
\tag{23}
\]

Let \(A_i=(S_{j_i}/\Lambda_{j_i})^{N_i}\), \(\varepsilon_i=2^{-N_i/L}\le a^2/8\), and use the matching right Perron endpoint:

\[
Z_k=\langle\chi_{j_k},A_k\cdots A_1\chi_{j_0}\rangle,
\qquad
\mathcal R_k=-\log Z_k+\sum_{i=1}^k\log\gamma_i.
\tag{24}
\]

The final block is absorbed by the matching right Perron endpoint; its dwell length affects the next extension of the sequence. The vectors \(x_i\), residuals \(r_i\), and coefficients \(c_i\) from (13) are consistent for all \(k\), and \(Z_k=c_k\). Therefore \(\mathcal R_k\) is a partial sum of local logarithmic corrections. Equation (14) gives, for \(\ell>k\),

\[
\left|\mathcal R_\ell-\mathcal R_k\right|
\le\frac3{a^2}\sum_{i=k}^{\ell-1}\varepsilon_i.
\tag{25}
\]

Consequently, if \(\sum_i\varepsilon_i<\infty\), the interaction remainder converges to a finite real number \(\mathcal R_\infty\), with

\[
\boxed{\quad
|\mathcal R_\infty-\mathcal R_k|
\le\frac3{a^2}\sum_{i\ge k}\varepsilon_i.
\quad}
\tag{26}
\]

For example, for any \(\eta>0\), the explicit schedule

\[
N_i\ge L\left[
\log_2(8/a^2)+(1+\eta)\log_2(i+1)
\right]
\tag{27}
\]

ensures

\[
|\mathcal R_\infty-\mathcal R_k|
\le\frac{3}{8\eta}\,k^{-\eta},
\qquad k\ge1.
\tag{28}
\]

This defines a finite interaction remainder by subtracting the explicit bulk pressures and exact individual kink costs from finite physical amplitudes. It does not posit an unnormalized infinite partition ratio. The argument first fixes \(W\); no infinite-width limit of \(\mathcal R_\infty\) is asserted.

## Periodic kink pressure

There is also an actual infinite periodic cylinder consequence at fixed width. Take a closed word of \(r\) slice fields, put

\[
A_i=(S_i/\Lambda_i)^{N_i},
\qquad \mathcal M=A_r\cdots A_1,
\qquad \chi_{r+1}=\chi_1,
\tag{29}
\]

and suppose the cyclic adjacent overlaps satisfy \(\langle\chi_i,\chi_{i+1}\rangle\ge a\), while \(\varepsilon_i=2^{-N_i/L}\le a^2/8\). Applying (12) to \(q\) repetitions, with both exterior vectors equal to \(\chi_r\), gives

\[
\left|
\log\langle\chi_r,\mathcal M^q\chi_r\rangle
-q\sum_{i=1}^r\log\langle\chi_i,\chi_{i+1}\rangle
\right|
\le\frac{3q}{a^2}\sum_{i=1}^r\varepsilon_i.
\]

Every \(A_i\) has strictly positive entries, so \(\mathcal M\) does as well. Its Perron eigenvalue \(r(\mathcal M)>0\) satisfies \(q^{-1}\log\langle\chi_r,\mathcal M^q\chi_r\rangle\to\log r(\mathcal M)\). Dividing by \(q\) therefore proves

\[
\boxed{\quad
\left|
\log r(\mathcal M)
-\sum_{i=1}^r\log\langle\chi_i,\chi_{i+1}\rangle
\right|
\le\frac3{a^2}\sum_{i=1}^r\varepsilon_i.
\quad}
\tag{30}
\]

The actual longitudinal pressure per repeated word is

\[
p_{\rm word}
=\sum_{i=1}^rN_i\log\Lambda_i+\log r(\mathcal M).
\tag{31}
\]

Every \(A_i\) is an operator-norm contraction, so \(r(\mathcal M)\le1\). Thus the pressure cost \(\sum_iN_i\log\Lambda_i-p_{\rm word}=-\log r(\mathcal M)\) is nonnegative, even without the dwell assumption. Under that assumption it differs from the sum of the cyclic individual kink costs by the right side of (30). For cyclic single-bond moves,

\[
0\le\sum_{i=1}^rN_i\log\Lambda_i-p_{\rm word}
\le4\beta_c^2rM_W+3a_W^{-2}\sum_{i=1}^r\varepsilon_i.
\tag{32}
\]

A retraced transverse walk supplies a closed sign-field word. This consequence concerns the Perron pressure of the nonsymmetric product \(\mathcal M\); it does not assert an operator-norm gap for that product.

## Scope

The full gap theorem allows arbitrary signs in the longitudinally constant couplings of the symmetric physical transfer. The sharp kink product application uses a common ferromagnetic vertical matrix \(B\) and varying signed transverse slice weights. An arbitrary nonsymmetric transfer for a longitudinally periodic model requires a separate norm analysis; the self-adjoint conclusion (3) should not be applied to it directly.

The gluing estimate uses Perron endpoints with controlled adjacent overlaps. Uniform mixing from arbitrary fixed spin boundary data, or an entrywise relative approximation to the Perron projector, is a different statement and can carry exponentially small slice-weight prefactors. No such claim is needed for (12) or (22). The dwell condition also prevents (22) from being used for an arbitrary dense kink sequence or transferred automatically to the infinite-width critical state.
