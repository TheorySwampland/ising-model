# Dilute kink normalization

Research date: 2026-10-08. A two-block periodic defect approaches its canonical isolated-excursion self-cost monotonically as the straight gap grows, with a quadratic dilution error. The same transfer comparison gives a logarithmic upper bound on the periodic excess cost. For a closed word containing many excursions, subtracting their actual isolated self-costs leaves a controlled interaction remainder and, in an explicit growing geometry, a finite renormalized insertion ratio tending to one.

The counterterm belongs to an excursion of specified length, including its pair of corners. Its large-length limit is not assumed finite.

## Canonical self-cost

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\). Two transverse coupling fields \(\kappa_0,\kappa_1\), of magnitude at most \(\beta\), agree outside a finite edge set \(E_*\). All vertical couplings equal \(+\beta\). Set

\[
V_z=\sum_{e\in E_*}[\kappa_1(e)-\kappa_0(e)]\sigma_{e,z},
\qquad b=\sum_{e\in E_*}|\kappa_1(e)-\kappa_0(e)|.
\]

For their stationary canonical states \(\mu_0,\mu_1\), define

\[
\begin{gathered}
H_n^{(0)}=\mu_0\exp\!\left(\sum_{z=1}^nV_z\right),
\qquad
H_n^{(1)}=\mu_1\exp\!\left(-\sum_{z=1}^nV_z\right),\\
c_n^{(0)}=-\log H_n^{(0)}+np,
\qquad
c_n^{(1)}=-\log H_n^{(1)}-np.
\end{gathered}
\tag{1}
\]

Here \(p\) is the actual canonical pressure per row for replacing plateau zero by plateau one, as identified by the [junction pressure theorem](junction-relocation.md#canonical-bridge-limit). The reverse pressure is \(-p\). Finite free cross-sections \(W\) containing the endpoints of \(E_*\) use their own \(p_W=\log(\Lambda_{1,W}/\Lambda_{0,W})\) and physical cylinder insertions. At each fixed length, those self-costs converge to (1) independently of the free transverse exhaustion.

For integers \(n,m\ge1\), repeat \(n\) plateau-one rows followed by \(m\) plateau-zero rows. Let \(P(n,m)\) be its actual pressure increment per complete period relative to stationary plateau zero, and put

\[
C(n,m)=np-P(n,m).
\tag{2}
\]

The pressure is the limit of the logarithm of \(N\) repeated finite insertions divided by \(N\), supplied by the periodic packet theorem. Every excursion restores the complete field \(\kappa_0\), including the branch-path signs in a geometric line application.

## Monotone two-block pressure

Canonically and at each finite free width,

\[
\boxed{\quad
0\le C(n,m)\le\min\{c_n^{(0)},c_m^{(1)}\},
\qquad C(n,m)\text{ is nondecreasing in }n\text{ and }m.
\quad}
\tag{3}
\]

Moreover,

\[
\boxed{\quad
C(n,m)\le2b^2K^2
\left(H_{\min(n,m)}^{\rm harm}+1\right),
\qquad H_j^{\rm harm}=\sum_{s=1}^j\frac1s.
\quad}
\tag{4}
\]

For a literal one-bond full flip, the [dense periodic lower bound](dense-kink-pressure.md#dense-periodic-pressure) also gives \(C(n,m)\ge c_*>0\), uniformly in both lengths and free width.

The comparison across different periods follows directly from their exact transfer products. At finite width, \(D_i(s)=\exp(\sum_{e\subset W}\kappa_i(e)\sigma_e(s))\) is the transverse weight and \(\mathsf B(s,t)=\exp(\beta\sum_{x\in W}s_xt_x)\) the common vertical kernel. Let \(A=S_0/\Lambda_0\), \(B=S_1/\Lambda_1\), where \(\Lambda_i\) is the Perron eigenvalue of the sharp transfer \(S_i=\mathsf B^{1/2}D_i\mathsf B^{1/2}\), and let \(u_0,u_1\) be their unit Perron vectors. The normalized matrices are positive definite self-adjoint contractions. The physical plateau factors give

\[
\begin{gathered}
C_W(n,m)=-\log\rho(B^nA^m),\\
e^{-c_{n,W}^{(0)}}=\langle u_0,B^nu_0\rangle,
\qquad e^{-c_{m,W}^{(1)}}=\langle u_1,A^mu_1\rangle,\\
\rho(B^nA^m)
=\|B^{n/2}A^mB^{n/2}\|
=\|A^{m/2}B^nA^{m/2}\|.
\end{gathered}
\tag{5}
\]

Increasing either exponent decreases the corresponding positive power. Its congruence in (5) therefore decreases the spectral radius and increases the cost. Also \(A^m\ge u_0u_0^{\mathsf T}\), so the first congruence has norm at least \(\langle u_0,B^nu_0\rangle\). This proves one upper bound in (3); exchange \(A,B\) for the other. Contractivity gives nonnegativity. The argument uses a single positive congruence and does not replace projectors inside a general word.

At fixed lengths, local convergence and the uniform packet pressure error pass these statements to the canonical state. The [row packet endpoint estimate](periodic-shape-cost.md#pressure-and-its-finite-size-error) gives

\[
0\le c_j^{(i)}\le2b^2K^2(H_j^{\rm harm}+1),\qquad i=0,1,
\]

because its comparison kernel at row separation \(s\) is at most \(2b^2K^2/s^2\). Combining this with (3) proves (4).

## Dilute extraction

Write \(\theta=n/(n+m)\). The gap-to-isolation error has a fixed sign and a uniform explicit bound:

\[
\boxed{\quad
0\le c_n^{(0)}-C(n,m)
\le2b^2K^2\log\frac{\pi\theta}{\sin(\pi\theta)}
\le2b^2K^2\zeta(2)\frac{n^2}{m(2n+m)}.
\quad}
\tag{6}
\]

The reverse bound replaces \(n,m\) by \(m,n\) and \(c^{(0)}\) by \(c^{(1)}\). In particular,

\[
\lim_{m\to\infty}C(n,m)=c_n^{(0)},
\qquad
\lim_{n\to\infty}C(n,m)=c_m^{(1)},
\tag{7}
\]

with monotone approach in either gap. If \(n_R/m_R\to0\), even with \(n_R\to\infty\), then the renormalized per-period value

\[
\exp[P(n_R,m_R)-\log H_{n_R}^{(0)}]
=\exp[c_{n_R}^{(0)}-C(n_R,m_R)]\longrightarrow1.
\tag{8}
\]

To prove (6), use the \(n\)-row excursion as one packet repeated by \(T=n+m\). The packet theorem at packet length one gives

\[
|P(n,m)-\log H_n^{(0)}|
\le2b^2K^2\sum_{j\ge1}\sum_{u,v=1}^n
(jT+v-u)^{-2}.
\]

Its sign is fixed by (3). For \(D>n\), convexity on the unit cells centered at the lattice pairs gives

\[
\sum_{u,v=1}^n(D+v-u)^{-2}
\le\int_0^n\!\int_0^n(D+y-x)^{-2}\,dx\,dy
=\log\frac{D^2}{D^2-n^2}.
\]

The cells first tile \([1/2,n+1/2]^2\); translating both coordinates gives the displayed integral. The Euler sine product then gives

\[
\sum_{j\ge1}-\log(1-\theta^2/j^2)
=\log\frac{\pi\theta}{\sin(\pi\theta)}
\le\frac{\theta^2\zeta(2)}{1-\theta^2}.
\]

This proves (6). The same cyclic word viewed from plateau one has relative pressure \(P(n,m)-(n+m)p\); its reverse excess remains \(-mp-[P-(n+m)p]=C(n,m)\), verifying the reverse normalization.

At fixed \(n\), the gap and transverse exhaustions may be taken together without a relation between them. Indeed for any \(W_R\nearrow\mathbb Z^2\) and \(m_R\to\infty\),

\[
\begin{aligned}
|C_{W_R}(n,m_R)-c_n^{(0)}|
&\le2b^2K^2\zeta(2)\frac{n^2}{m_R(2n+m_R)}
+|c_{n,W_R}^{(0)}-c_n^{(0)}|\\
&\longrightarrow0.
\end{aligned}
\tag{9}
\]

The second term uses fixed-insertion convergence and the plateau pressure limit. When \(n\) also grows, replacing its finite-width self-cost by the canonical one additionally requires control of \(|c_{n_R,W_R}^{(0)}-c_{n_R}^{(0)}|\). The isolation estimate itself remains uniform at each width.

The self-cost sequences are nondecreasing, by the positive powers in (5). Thus (3) and (7) identify a common extended large-separation value:

\[
\sup_n c_n^{(0)}
=\sup_{n,m}C(n,m)
=\sup_m c_m^{(1)}
=c_\infty\in[0,+\infty].
\tag{10}
\]

Every cofinal growth of \(n,m\) tends to this value. The theorem does not decide whether it is finite. The counterterm extraction at each fixed length does not require that decision.

For the actual straight unit shift, the [extreme mask boundary theorem](extreme-mask-boundary.md) gives another normalization retaining this same isolated self-cost: the exact bulk-subtracted hole-fugacity sum divided by \(H_n\) tends to one whenever \(z\log n\to0\), including a regime with a diverging number of holes and kinks. It controls the approach to the full-interval endpoint without deciding whether \(c_\infty\) is finite.

## Many-excursion normalization

Take a closed binary period with \(r\) nonempty shifted intervals \(I_i\), of lengths \(n_i\), and nonempty unchanged gaps. Cut the period in such a gap, so the \(I_i\) are ordinary intervals inside one cell of length \(T\). Put \(M=\sum_i n_i\), let \(P_{\mathcal W}\) be the actual per-period pressure relative to plateau zero, and define

\[
C_{\mathcal W}=Mp-P_{\mathcal W},
\qquad
S_{\mathcal W}=\sum_i c_{n_i}^{(0)}.
\]

An explicit periodized interaction budget is

\[
\mathcal B_{\mathcal W}
=\frac12\sum_{i,j=1}^r\sum_{\ell\in\mathbb Z}^{\prime}
2b^2K^2\sum_{u\in I_i,v\in I_j}|v-u+\ell T|^{-2}.
\tag{11}
\]

The prime excludes exactly \(i=j,\ell=0\), the single-packet self-cost already retained in \(S_{\mathcal W}\). Every remaining denominator is nonzero. Then

\[
\boxed{\quad
|C_{\mathcal W}-S_{\mathcal W}|\le\mathcal B_{\mathcal W}.
\quad}
\tag{12}
\]

This also controls an actual finite renormalized ratio. If \(J_N\) is the shifted set in \(N\) consecutive periods, let

\[
Z_{N,\mathcal W}^{\rm ren}
=\frac{\mu_0\exp(\sum_{z\in J_N}V_z)}
{\prod_i(H_{n_i}^{(0)})^N}.
\]

It satisfies

\[
\boxed{\quad
|\log Z_{N,\mathcal W}^{\rm ren}|
\le N\mathcal B_{\mathcal W},
\qquad
\lim_{N\to\infty}N^{-1}\log Z_{N,\mathcal W}^{\rm ren}
=S_{\mathcal W}-C_{\mathcal W}.
\quad}
\tag{13}
\]

Apply the signed mixed comparison successively to the \(Nr\) disjoint packets, first in finite free volumes and then in the stationary canonical state at that fixed finite collection. Every intermediate coupling lies between the same two admissible plateau fields. Translation covariance makes each individual log insertion equal to \(\log H_{n_i}^{(0)}\). The ordered copy count at relative period index \(\ell\) is \((N-|\ell|)_+\). Exclude the identical packet and divide the ordered pair sum by two; the total error is at most \(N\mathcal B_{\mathcal W}\). This proves the finite bound in (13), and its packet pressure limit proves (12). All bulk terms cancel exactly in \(P_{\mathcal W}-\sum_i\log H_{n_i}^{(0)}=S_{\mathcal W}-C_{\mathcal W}\). A sign for the general many-packet remainder is not needed.

If \(n_*\) is the largest shifted length and \(g_*\ge1\) the smallest number of unchanged rows in a cyclic gap, the \(q\)-th other packet in either direction has row distance at least \(qg_*\). Counting its at most \(n_*\) rows, both directions, and the half-count in (11) gives

\[
\boxed{\quad
\mathcal B_{\mathcal W}
\le\frac{2\zeta(2)b^2K^2n_*M}{g_*^2}
\le2\zeta(2)b^2K^2r\left(\frac{n_*}{g_*}\right)^2.
\quad}
\tag{14}
\]

## Growing canonical geometry

Whenever \(\mathcal B_{\mathcal W_R}\to0\), equation (12) gives
\(C_{\mathcal W_R}-\sum_i c_{n_{i,R}}^{(0)}\to0\).
Whenever \(N_R\mathcal B_{\mathcal W_R}\to0\), equation (13) further gives
\(Z_{N_R,\mathcal W_R}^{\rm ren}\to1\).
These are respectively a pressure normalization and a finite-insertion normalization, defined directly in the canonical full-space model.

For a concrete growing word, take \(r=R\), arbitrary lengths \(R\le n_i\le2R\), and arbitrary unchanged gaps \(R^2\le m_i\le2R^2\). Then

\[
\mathcal B_{\mathcal W_R}
\le\frac{8\zeta(2)b^2K^2}{R}.
\tag{15}
\]

The per-period excess cost differs from the sum of its \(R\) actual isolated self-costs by \(O(R^{-1})\). Choosing \(N_R=\lfloor\sqrt R\rfloor\) gives a finite renormalized ratio tending to one with logarithmic error \(O(R^{-1/2})\), while both the run lengths and the number \(RN_R\) of excursions grow. No transverse-width schedule is used. At finite widths the same estimates use the self-costs of that width.

For the actual full-strength one-step line shift, \(b=2\beta\) and \(p=0\), so the counterterms are precisely \(-\log H_n\). General signed backgrounds and free cylinders retain the separate plateau pressures throughout. The complete sign field closes after every excursion.

The comparison between different periods comes from the two-block positive operators in (5); it does not use a fixed-period duty-cycle increment to change the period. The limits neither presume a finite individual-corner counterterm nor identify an infinite-width Perron overlap. They establish a canonical regulated pair self-cost, a logarithmic periodic upper bound, and controlled interaction removal after those specified self-costs are subtracted.

## Source and review

The [complete source](../msg/dilute-kink-normalization.md) records the two-block order proof, the sine-product estimate, the joint fixed-length exhaustion, and all finite many-packet counts. The [independent nonauthor review](../msg/dilute-kink-normalization-review.md) passed source equations (1)–(26), the joint-exhaustion addition (17a), and all fifteen equations of this actual canonical file. It reconstructs the plateau signs, positive-operator comparison, constants, packet counts, and fixed-length versus growing-length scope. No mathematical correction was required.
