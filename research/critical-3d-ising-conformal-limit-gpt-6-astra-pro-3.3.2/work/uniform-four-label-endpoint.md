# Uniform weighted approach to the four-label surplus endpoint

Research date: 2026-10-06. Ising unit 3.3.2, thirteenth batch. This is a native statement for the original free, zero-field, critical nearest-neighbor Ising state on \(\mathbb Z^3\), with the normalized Gaussian source at every real \(N\ge1\). No regular variation or positive limiting Binder defect is assumed.

The inputs are the complete positive Taylor surplus series in [full-source-gaussian-center.md](full-source-gaussian-center.md), its scalar product formula, and the Gaussian convolution proof in [full-list-gaussian-tail.md](full-list-gaussian-tail.md). The independent audit [review-complete-source-center-and-tail.md](review-complete-source-center-and-tail.md), (R13), first records the unweighted full-record comparison. The argument below gives a weighted version, uniform even for the complete source cloud and both retained integer currents.

## 1. The common measurable space and its four-label sector

Let \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(V_N=E(w_N\cdot\sigma)^2\), \(f_N=V_N^{-1/2}w_N\), \(Y_N=f_N\cdot\sigma\), and \(B_N=-\kappa_4(Y_N)>0\). The source record is
\[
\omega=(m,p_1,\ldots,p_m,n_0,n_1,I),
\tag{UE1}
\]
where \(m\ge4\) is even, every source occurrence is retained, \(n_0,n_1\) are the two complete integer currents, and \(I\in\{1,\ldots,m\}\) is selected with surplus weight \(c_I-2\). Only the parity boundary of the sourced current reduces the list by symmetric difference. The probability on this countable disjoint union of current configuration spaces is \(\mathcal R_{N,z}\), \(z>0\).

For any positive summable source \(f\), define
\[
v_f=E(f\cdot\sigma)^2,\quad B_f=-\kappa_4(f\cdot\sigma),\quad
W_f(z)=z^2v_fM_f(z)-zM_f'(z).
\tag{UE2}
\]
Its positive Taylor expansion starts with \(z^4B_f/6\), and it is the full unnormalized mass of the record in (UE1). Given \(m=4\), all dependence on \(z\) cancels. Thus this conditional law is exactly a probability \(\mathcal R_{N,0}\) supported on the four-label sector, including both currents and the selected index.

Write \(p_4(N,z)=\mathcal R_{N,z}(m=4)\). Then, as measures on that sector,
\[
\mathcal R_{N,z}|_{\{m=4\}}=p_4(N,z)\mathcal R_{N,0},
\qquad
p_4(N,z)=\frac{z^4B_N}{6W_{f_N}(z)}.
\tag{UE3}
\]
The exact source-order domination \(m\le_{\rm st}4+2\operatorname{Pois}(z^2/2)\) gives
\[
1-p_4(N,z)\le1-e^{-z^2/2}\le z^2/2.
\tag{UE4}
\]
In the convention \(\operatorname{TV}(P,Q)=\sup_A|P(A)-Q(A)|\), (UE3) and the disjoint sectors imply the exact identity
\[
\operatorname{TV}(\mathcal R_{N,z},\mathcal R_{N,0})=1-p_4(N,z).
\tag{UE5}
\]

## 2. A weighted measure bound with no inverse Binder loss

Put \(Q_N(\omega)=\sum_{j=1}^m|p_j|^2/N^2\), and let \(g_N=V_N^{-1/2}w_{\sqrt2N}\), keeping the original source amplitude. The convolution proof supplies one numerical \(D\ge1\), independent of \(N\), such that
\[
v_{g_N}\le D^2,\qquad B_{g_N}\le D^4B_N.
\tag{UE6}
\]
Multiplying a complete record by \(e^{Q_N/4}\) replaces each \(f_N(p_j)\) by \(g_N(p_j)\). The current and selected-index coefficient is unchanged. Consequently
\[
E_{\mathcal R_{N,0}}e^{Q_N/4}=\frac{B_{g_N}}{B_N},
\qquad
E_{\mathcal R_{N,z}}[e^{Q_N/4};m>4]
=\frac{W_{g_N}(z)-z^4B_{g_N}/6}{W_{f_N}(z)}.
\tag{UE7}
\]
These are identities of positive sums; fixed-list critical passage and source cutoff precede the full sum exactly as in the full-list tail proof. No assumption of uniform integrability is used to establish (UE7).

For a general positive source \(g\), the scalar product formula gives
\[
0\le W_g(z)-z^4B_g/6
\le\frac{z^4B_g}{6}\,[e^{v_gz^2/2}-1].
\tag{UE8}
\]
Indeed the positive surplus Taylor series supplies the lower bound and its quartic coefficient, while \(W_g=M_gD_g\le e^{v_gz^2/2}z^4B_g/6\) supplies the upper bound. For the original variance-one source,
\[
W_{f_N}(z)\ge\frac{z^4B_N}{6(1+z^2/2)}.
\tag{UE9}
\]
The signed difference in (UE3) is nonpositive on \(m=4\) and nonnegative on the other sectors. Therefore its weighted total variation measure satisfies the exact decomposition
\[
\begin{split}
\int e^{Q_N/4}\,|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
={}&(1-p_4(N,z))\frac{B_{g_N}}{B_N}\\
&+\frac{W_{g_N}(z)-z^4B_{g_N}/6}{W_{f_N}(z)}.
\end{split}
\tag{UE10}
\]
Notice that this is the variation measure norm, which is twice the unweighted TV convention when the weight is one.

Combining (UE4), (UE6), (UE8) and (UE9) proves, for every fixed \(Z<\infty\),
\[
\boxed{\quad
\int e^{Q_N/4}\,|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
\le C_Z z^2,\qquad N\ge1,\quad0<z\le Z.
\quad}
\tag{UE11}
\]
For example the second term in (UE10) is at most
\(D^4(1+Z^2/2)(D^2/2)e^{D^2Z^2/2}z^2\), and the first is at most \(D^4z^2/2\). The cancellation of \(B_N\) is exact. No rate at which \(B_N\) might decrease is needed.

There is also an order-weighted version. For each fixed \(\theta\ge0\),
\[
\int e^{\theta m+Q_N/4}\,
|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
\le C_{Z,\theta}z^2.
\tag{UE12}
\]
On \(m=4\), the first term of (UE10) gains \(e^{4\theta}\). On \(m>4\), replace its numerator by
\(W_{g_N}(e^\theta z)-e^{4\theta}z^4B_{g_N}/6\).
Equation (UE8) bounds it by
\(e^{4\theta}z^4B_{g_N}[e^{v_{g_N}e^{2\theta}z^2/2}-1]/6\).
Division by (UE9) again gives \(O_{Z,\theta}(z^2)\). Thus no dependence between source order and spatial geometry needs to be discarded.

## 3. Consequences and the precise remaining limitation

For any measurable record observable \(F_N\), possibly depending on both complete currents, with \(|F_N|\le e^{\theta m+Q_N/4}\), (UE12) gives
\[
|E_{\mathcal R_{N,z}}F_N-E_{\mathcal R_{N,0}}F_N|
\le C_{Z,\theta}z^2.
\tag{UE13}
\]
Every fixed polynomial in \(m\) and \(Q_N\) is covered after multiplication by a fixed constant and a choice of \(\theta>0\). In particular, for the selected radial score and the source-order reciprocal,
\[
|\mathfrak q_N(z)-\mathfrak q_N(0)|\le C_Zz^2,
\qquad
|\mathfrak a_N(z)-1/4|\le C_Zz^2.
\tag{UE14}
\]
The selected score satisfies \(|p_I|^2/N^2\le Q_N\). The proof of (UE14) therefore needs no pointwise bound on the phase-dependent discrete center correction.

For a fixed record test of the displayed growth, a limit in \(N\) of the four-label endpoint expectations would control the double limit with \(z\downarrow0\), uniformly in \(N\). The theorem supplies no limit in \(N\) for \(\mathcal R_{N,0}\), and a small uniform \(O(z^2)\) error at fixed positive \(z\) is not an error integrable over an infinite logarithmic scale interval.

The original flow still requires convergence of the signed integral
\[
\int^\infty D_N(z)[\mathfrak q_N(z)-k_N]\,\frac{dN}{N},
\tag{UE15}
\]
for the retained determining family of positive tilts, as well as the separate centered variance-amplitude primitive. Uniform control of source count, cloud tails and approach to the four-label sector removes resummation losses; it does not prove the required large-scale cancellation, a nonzero limiting four-point defect, full-sequence field convergence or conformal covariance.
