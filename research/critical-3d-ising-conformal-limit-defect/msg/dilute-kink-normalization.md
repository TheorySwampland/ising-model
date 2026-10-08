# Isolated-excursion normalization of periodic kink pressure

Research date: 2026-10-08. The excess pressure of a two-block periodic defect increases monotonically toward its isolated-excursion self-cost as the intervening straight gap grows. The comparison retains both plateau pressures and gives an explicit quadratic rate in the occupied fraction. It also bounds the periodic excess cost logarithmically in the shorter run length. For a general closed binary word, subtracting the actual isolated-run self-costs gives a controlled interaction remainder, including a canonical finite-insertion limit with a growing number of long excursions.

The counterterm used here belongs to an isolated excursion of specified length, hence to a specified pair of corners. Its limit as that length tends to infinity is allowed to be infinite. No finite individual-corner constant is presumed.

## Field and self-cost

Put \(\beta=\beta_c\) and \(K=K_{\rm IR}\ge1\). Let \(\kappa_0,\kappa_1\) be two transverse coupling fields on \(\mathbb Z^2\), of magnitude at most \(\beta\), agreeing outside a fixed finite edge set \(E_*\). All vertical couplings equal \(+\beta\). Define

\[
V_z=\sum_{e\in E_*}[\kappa_1(e)-\kappa_0(e)]\sigma_{e,z},
\qquad
b=\sum_{e\in E_*}|\kappa_1(e)-\kappa_0(e)|.
\tag{1}
\]

Let \(\mu_0,\mu_1\) be the canonical stationary plateau states. The two isolated-excursion insertions are

\[
H_n^{(0)}=\mu_0\exp\!\left(\sum_{z=1}^nV_z\right),
\qquad
H_n^{(1)}=\mu_1\exp\!\left(-\sum_{z=1}^nV_z\right).
\tag{2}
\]

The [canonical junction pressure theorem](../work/junction-relocation.md#canonical-bridge-limit) gives a pressure difference \(p\) per row for replacing plateau zero by plateau one. The reverse difference is \(-p\). Define the isolated self-costs

\[
c_n^{(0)}=-\log H_n^{(0)}+np,
\qquad
c_n^{(1)}=-\log H_n^{(1)}-np.
\tag{3}
\]

They are canonical finite-insertion quantities with the canonical plateau pressure retained. Free transverse exhaustions yield the same values. A finite-width version uses a free transverse set \(W\) containing the endpoints of \(E_*\), its actual cylinder insertions, and \(p_W=\log(\Lambda_{1,W}/\Lambda_{0,W})\).

For integers \(n,m\ge1\), repeat a block of \(n\) plateau-one rows followed by \(m\) plateau-zero rows, with period \(T=n+m\). Let \(P(n,m)\) be its canonical pressure increment per complete period relative to stationary plateau zero. Equivalently, if \(I_N\) is its shifted row set over \(N\) periods,

\[
P(n,m)=\lim_{N\to\infty}\frac1N
\log\mu_0\exp\!\left(\sum_{z\in I_N}V_z\right).
\]

This limit exists by the periodic packet theorem. Its excess cost after the two bulk pressures are removed is

\[
C(n,m)=np-P(n,m).
\tag{4}
\]

All words below return to the complete field \(\kappa_0\) after every excursion. For actual line defects, the complete branch-path signs are retained; equality of marked line positions alone is not used as a closure condition.

## Monotone periodic comparison

The following statements hold canonically and at every finite free transverse width, using its own plateau pressure:

\[
\boxed{\quad
0\le C(n,m)\le\min\{c_n^{(0)},c_m^{(1)}\},
\qquad C(n,m)\text{ is nondecreasing in each argument}.
\quad}
\tag{5}
\]

The [periodic packet endpoint bound](../work/periodic-shape-cost.md#pressure-and-its-finite-size-error) also gives

\[
0\le c_n^{(i)}
\le2b^2K^2\left(H_n^{\rm harm}+1\right),
\qquad
H_n^{\rm harm}=\sum_{j=1}^n\frac1j,
\quad i=0,1.
\tag{6}
\]

Consequently the actual periodic excess pressure satisfies the logarithmic upper bound

\[
\boxed{\quad
C(n,m)\le2b^2K^2
\left(H_{\min(n,m)}^{\rm harm}+1\right).
\quad}
\tag{7}
\]

For the actual one-bond full flip, the [dense periodic pressure theorem](../work/dense-kink-pressure.md#dense-periodic-pressure) supplies in addition a width-independent \(c_*>0\) with \(C(n,m)\ge c_*\). Thus the new upper bound concerns the same nonzero periodic cost as that lower theorem.

**Proof of (5).** At finite width, put

\[
A=S_0/\Lambda_0,
\qquad B=S_1/\Lambda_1,
\qquad Au_0=u_0,
\qquad Bu_1=u_1,
\qquad \|u_i\|_2=1.
\]

The matrices are the exact sharp transfers with a common positive vertical kernel. They are positive definite self-adjoint contractions. Extracting the physical plateau factors gives

\[
C_W(n,m)=-\log\rho(B^nA^m),
\quad
e^{-c_{n,W}^{(0)}}=\langle u_0,B^nu_0\rangle,
\quad
e^{-c_{m,W}^{(1)}}=\langle u_1,A^mu_1\rangle.
\tag{8}
\]

The two-block product has positive eigenvalues and

\[
\rho(B^nA^m)
=\|B^{n/2}A^mB^{n/2}\|
=\|A^{m/2}B^nA^{m/2}\|.
\tag{9}
\]

Because \(A^{m+1}\le A^m\) and \(B^{n+1}\le B^n\), the appropriate positive congruence in (9) proves monotonicity of the cost in each argument. These exact period products supply the comparison between different periods.

Let \(\Pi_0=u_0u_0^{\mathsf T}\). Since \(A^m\ge\Pi_0\),

\[
B^{n/2}A^mB^{n/2}\ge B^{n/2}\Pi_0B^{n/2},
\qquad
\rho(B^nA^m)\ge\langle u_0,B^nu_0\rangle.
\]

This proves \(C_W(n,m)\le c_{n,W}^{(0)}\). Exchange \(A,B\) for the other inequality. Contractivity gives \(C_W\ge0\). Only a single positive congruence is used here; no projector is substituted inside a general noncommuting word.

At fixed \(n,m\), canonical local convergence and the uniform packet pressure error give the limits of all quantities in (8). They pass (5) to full space. The endpoint kernel for a row source of norm \(b\) is at most \(2b^2K^2/j^2\); its weighted sum is at most the right side of (6). This proves (6)–(7), for both source directions and uniformly in free width. \(\square\)

## Exact dilute normalization and rate

Set \(\theta=n/(n+m)\in(0,1)\). The periodic interaction after subtracting the isolated self-cost has a fixed sign and an explicit bound:

\[
\boxed{\quad
0\le c_n^{(0)}-C(n,m)
\le2b^2K^2
\log\frac{\pi\theta}{\sin(\pi\theta)}.
\quad}
\tag{10}
\]

The corresponding reverse formula is

\[
0\le c_m^{(1)}-C(n,m)
\le2b^2K^2
\log\frac{\pi(1-\theta)}{\sin(\pi\theta)}.
\tag{11}
\]

In particular,

\[
0\le c_n^{(0)}-C(n,m)
\le2b^2K^2\zeta(2)
\frac{n^2}{m(2n+m)}
\le2b^2K^2\zeta(2)\left(\frac nm\right)^2.
\tag{12}
\]

**Proof.** Regard the \(n\)-row excursion as one packet repeated by translation \(T=n+m\). The periodic packet theorem at packet length one bounds the difference between its per-period pressure and its isolated logarithm by the sum of its interactions with positive translates. In the notation above,

\[
|P(n,m)-\log H_n^{(0)}|
\le2b^2K^2
\sum_{j=1}^{\infty}\sum_{u,v=1}^n
\frac1{(jT+v-u)^2}.
\tag{13}
\]

This is the full signed mixed comparison, so it is valid in the original plateau-zero background and uniformly in free transverse width. Equation (5) separately determines its sign.

For \(D>n\), integrating the convex function \((D+y-x)^{-2}\) over the unit square centered at each \((u,v)\) gives

\[
\sum_{u,v=1}^n(D+v-u)^{-2}
\le\int_0^n\!\int_0^n(D+y-x)^{-2}\,dx\,dy
=\log\frac{D^2}{D^2-n^2}.
\tag{14}
\]

The unit cells tile \([1/2,n+1/2]^2\); a common translation of both coordinates gives the displayed integral over \([0,n]^2\). The denominator is positive throughout this region. Apply (14) with \(D=jT\) and use the Euler sine product:

\[
\sum_{j=1}^{\infty}-\log(1-\theta^2/j^2)
=\log\frac{\pi\theta}{\sin(\pi\theta)}.
\tag{15}
\]

Since \(P(n,m)-\log H_n^{(0)}=c_n^{(0)}-C(n,m)\), this proves (10). Viewing the same cyclic product from plateau one proves (11), with the reverse pressure \(-p\) retained. Finally,

\[
\sum_{j\ge1}-\log(1-\theta^2/j^2)
\le\frac{\theta^2\zeta(2)}{1-\theta^2}
=\zeta(2)\frac{n^2}{m(2n+m)},
\]

which proves (12). \(\square\)

Thus the canonical isolated cost is recovered from actual periodic pressures by a monotone exhaustion:

\[
\boxed{\quad
\lim_{m\to\infty}C(n,m)=c_n^{(0)},
\qquad
\lim_{n\to\infty}C(n,m)=c_m^{(1)}.
\quad}
\tag{16}
\]

This identification holds in full space, and its error bound is uniform even when the retained excursion length grows. In particular, if \(n_R/m_R\to0\), then

\[
\exp\!\left[P(n_R,m_R)-\log H_{n_R}^{(0)}\right]
=\exp\!\left[c_{n_R}^{(0)}-C(n_R,m_R)\right]
\longrightarrow1.
\tag{17}
\]

This is a renormalized per-period fugacity defined by canonical pressures and a finite isolated insertion. The same-width statement holds uniformly in every free cylinder with its corresponding self-cost; no choice of a width-dependent settling time is involved.

At each fixed \(n\), the extraction is also independent of the joint gap and transverse exhaustion. For any \(W_R\nearrow\mathbb Z^2\) and any \(m_R\to\infty\),

\[
\begin{aligned}
|C_{W_R}(n,m_R)-c_n^{(0)}|
&\le2b^2K^2\zeta(2)
\frac{n^2}{m_R(2n+m_R)}
+|c_{n,W_R}^{(0)}-c_n^{(0)}|\\
&\longrightarrow0.
\end{aligned}
\tag{17a}
\]

The second term tends to zero by the fixed finite insertion and plateau-pressure limits. No relation between the two exhaustions is needed. If \(n\) also grows, replacing its finite-width self-cost by the canonical one additionally requires control of \(|c_{n_R,W_R}^{(0)}-c_{n_R}^{(0)}|\); the dilute bound alone does not supply that growing-observation width comparison. The corresponding fixed-\(m\) reverse statement follows by exchanging the two fields.

The sequences \(c_n^{(0)},c_n^{(1)}\) are nondecreasing, since the normalized positive transfer powers in (8) decrease with their exponent. Equations (5) and (16) also show

\[
\sup_n c_n^{(0)}
=\sup_{n,m}C(n,m)
=\sup_m c_m^{(1)}
=:c_\infty\in[0,+\infty].
\tag{18}
\]

Therefore \(C(n,m)\to c_\infty\) along every cofinal growth of both lengths. This is an extended-valued statement. The estimates do not decide whether the common large-separation cost is finite. They do supply the finite-length counterterm and its dilute extraction without that decision.

## A closed word with many excursions

Take a binary period of length \(T\) with \(r\) nonempty shifted intervals \(I_1,\ldots,I_r\), separated cyclically by nonempty plateau-zero gaps. Choose the period cut in such a gap, so each \(I_i\) is an ordinary interval within one cell. Let \(n_i=|I_i|\), \(M=\sum_i n_i\), and write \(P_{\mathcal W}\) for the actual canonical pressure increment per period relative to stationary plateau zero. Define

\[
C_{\mathcal W}=Mp-P_{\mathcal W},
\qquad
S_{\mathcal W}=\sum_{i=1}^r c_{n_i}^{(0)}.
\tag{19}
\]

The subtraction in \(S_{\mathcal W}\) retains the actual isolated cost of each excursion, including its two corners and their finite separation. Define the periodized interaction budget

\[
\begin{aligned}
\mathcal B_{\mathcal W}
&=\frac12\sum_{i,j=1}^r
\sum_{\ell\in\mathbb Z}^{\prime}\mathcal K_{ij}(\ell),\\
\mathcal K_{ij}(\ell)
&=2b^2K^2\sum_{u\in I_i}\sum_{v\in I_j}
|v-u+\ell T|^{-2}.
\end{aligned}
\tag{20}
\]

The prime excludes precisely \(i=j,\ell=0\), the self-interaction already retained in \(c_{n_i}^{(0)}\). Every remaining denominator is nonzero, because the repeated intervals are disjoint. Then

\[
\boxed{\quad
|C_{\mathcal W}-S_{\mathcal W}|
\le\mathcal B_{\mathcal W}.
\quad}
\tag{21}
\]

More concretely, let \(J_N\) be the shifted set in \(N\) consecutive periods and set

\[
Z_{N,\mathcal W}^{\rm ren}
=
\frac{\mu_0\exp(\sum_{z\in J_N}V_z)}
{\prod_{i=1}^r(H_{n_i}^{(0)})^N}.
\]

This is a ratio of positive, bounded finite insertions. It satisfies the finite bound

\[
\boxed{\quad
|\log Z_{N,\mathcal W}^{\rm ren}|
\le N\mathcal B_{\mathcal W},
\qquad
\lim_{N\to\infty}\frac1N\log Z_{N,\mathcal W}^{\rm ren}
=S_{\mathcal W}-C_{\mathcal W}.
\quad}
\tag{22}
\]

**Proof.** Apply the finite signed mixed comparison successively to the \(Nr\) disjoint excursion packets. In finite free volumes its error is bounded by the sum over unordered pairs of distinct packets. Pass to the stationary canonical state at this fixed finite collection. Each individual packet then has logarithm \(\log H_{n_i}^{(0)}\), by longitudinal translation covariance.

For packet types \(i,j\) and relative copy shift \(\ell\), the ordered copy count is \((N-|\ell|)_+\). Excluding the identical packet and dividing the ordered sum by two gives a total error at most \(N\mathcal B_{\mathcal W}\). This proves the first part of (22). Taking the existing packet pressure limit proves the second part and (21). The same proof applies in every free cylinder with its own canonical cylinder insertions and plateau pressure. No sign for the many-packet remainder is required. \(\square\)

Let \(n_*\) be the largest shifted length and \(g_*\ge1\) the smallest number of unchanged rows between consecutive shifted runs, including the cyclic gap. The \(q\)-th other packet in either direction is at row distance at least \(qg_*\). Consequently

\[
\boxed{\quad
\mathcal B_{\mathcal W}
\le\frac{2\zeta(2)b^2K^2 n_* M}{g_*^2}
\le2\zeta(2)b^2K^2r\left(\frac{n_*}{g_*}\right)^2.
\quad}
\tag{23}
\]

To check the count, the interaction of a fixed packet \(I_i\) with its \(q\)-th neighbor is at most \(2b^2K^2 n_i n_*/(qg_*)^2\). Sum both directions, then sum \(i\) and divide by two as in (20).

## Growing canonical normalization

For any sequence of actual closed binary words satisfying \(\mathcal B_{\mathcal W_R}\to0\), equation (21) gives

\[
C_{\mathcal W_R}-\sum_i c_{n_{i,R}}^{(0)}\longrightarrow0.
\tag{24}
\]

This normalizes an actual periodic pressure by its canonical isolated-excursion self-costs. Equation (22) also proves an actual finite-insertion limit whenever \(N_R\mathcal B_{\mathcal W_R}\to0\):

\[
Z_{N_R,\mathcal W_R}^{\rm ren}\longrightarrow1.
\tag{25}
\]

For example, let a period contain \(r=R\) excursions with arbitrary integer lengths \(R\le n_i\le2R\), and arbitrary unchanged gaps \(R^2\le m_i\le2R^2\). Its complete sign field closes. Equation (23) gives

\[
\mathcal B_{\mathcal W_R}
\le\frac{8\zeta(2)b^2K^2}{R}.
\tag{26}
\]

Thus the periodic excess cost differs from the sum of its \(R\) isolated-run counterterms by \(O(R^{-1})\). Taking \(N_R=\lfloor\sqrt R\rfloor\) further makes the finite ratio in (25) tend to one with logarithmic error \(O(R^{-1/2})\). Both the run lengths and the number \(RN_R\) of excursions grow. These conclusions hold directly in the canonical full-space state and use no transverse-width schedule.

For the actual one-step line shift, these are full-strength excursions, \(b=2\beta\), and \(p=0\), so the isolated counterterms are exactly \(-\log H_n\). The zero bulk pressure is used only in this specialization. In general backgrounds and finite free cylinders, (3), (4), and (19) retain the actual plateau pressure, which cancels exactly from the renormalized ratios.

## Scope

The new monotone comparison relates actual period products with different run lengths. The fixed-period balanced duty-cycle estimate is not used to change the period. The single-cell dilution rate and the many-cell normalization concern pressure values or explicitly defined finite insertion ratios, rather than an absolute partition function for an infinite defect array.

The isolated-excursion counterterm is canonical at each finite length. Its common large-length limit in (18) may be infinite, so the theorem neither establishes a finite individual-corner normalization nor a positive infinite-width Perron overlap. It supplies a regulated pair normalization, a logarithmic periodic upper bound, and controlled growing-geometry limits after those specified self-costs are removed.

## Review

The complete actual source, equations (1)–(26) and the joint-exhaustion addition (17a), passed the [independent nonauthor review](dilute-kink-normalization-review.md). The review also passed all fifteen equations of the [canonical consolidation](../work/dilute-kink-normalization.md), including the fixed-length joint limit, the growing-length qualification, and the finite many-excursion ratio. No mathematical correction was required.
