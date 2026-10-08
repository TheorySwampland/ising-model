# The actual parity remainder on a four-cycle

Research date: 2026-10-08. On a homogeneous four-cycle with one distinct positive source at each vertex, the higher-replica remainder has strictly positive mean under the actual positive parity lift, at every finite positive coupling. The proof evaluates the vacuum conditional score under the source parity law. It also gives an exact negative Walsh coefficient of the actual source kernel at sufficiently strong coupling, despite positivity of the remainder mean.

This is a finite-cycle calibration of the original Gram construction. Its four source sums are independent, with singleton supports and arbitrary positive weights. It does not replace the prescribed smooth profiles, the full cubic background, or the source-excluding thermal window. No sign theorem for the original cubic source law, or quantitative control of its leading thermal cancellation, follows from this example.

## A positive Walsh numerator

Let \(\mu\) be any probability law on spins on a finite vertex set, and take four independent copies. No graph, zero-field, or ferromagnetic assumption is needed in this paragraph. For a bond \(e=uv\), write

\[
Y_e^{(j)}=\sigma_u^{(j)}\sigma_v^{(j)},\qquad
m=\mathbb E_\mu Y_e,\qquad
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad
H_e=\prod_{j=1}^4Y_e^{(j)}-m^4
-m^3\sum_{j=1}^4(Y_e^{(j)}-m).
\tag{1}
\]

For a vertex subset \(T\), set \(\chi_T(p)=\prod_{x\in T}p_x\) and \(g_T=\mathbb E_\mu\prod_{x\in T}\sigma_x\). Independence of the four copies gives

\[
\boxed{
\begin{aligned}
\mathbb E_{\mu^{\otimes4}}[H_e\chi_T(p)]
&=(g_{T\triangle\{u,v\}}-mg_T)^2
\left[(g_{T\triangle\{u,v\}}+mg_T)^2+2m^2g_T^2\right]\\
&\ge0.
\end{aligned}}
\tag{2}
\]

Indeed, with \(a=g_{T\triangle\{u,v\}}\) and \(b=g_T\), the left side is \(a^4-4m^3ab^3+3m^4b^4\), which factors as displayed. For \(T=\varnothing\), it vanishes.

Let \(\pi\) be the parity marginal of \(\mu^{\otimes4}\). For any actual parity source kernel \(P\) on this finite parity space, normalized by \(c=\mathbb E_\pi P>0\), its vacuum-conditional lift satisfies

\[
\mathbb E_{\widehat\mu}H_e
=\frac1c\sum_T\widehat P(T)
\mathbb E_{\mu^{\otimes4}}[H_e\chi_T(p)],\qquad
\widehat P(T)=2^{-|V|}\sum_pP(p)\chi_T(p).
\tag{3}
\]

Thus nonnegative Walsh coefficients of \(P\) would suffice for a nonnegative remainder mean. Positivity of the function \(P\), or positivity of Fourier coefficients of its undivided source numerator, does not supply that additional property. The cycle below makes this distinction explicit.

## Four distinct sources and the actual lift

Take the cycle with vertices \(0,1,2,3\) and edges \(01,12,23,30\), all with coupling \(J>0\), zero field, and free boundary. Let

\[
t=\tanh J,\qquad
m=\frac{t(1+t^2)}{1+t^4},\qquad
h=\frac{2t^2}{1+t^4},\qquad
m^2=\frac{h(1+h)}2,\qquad 0<h<1.
\tag{4}
\]

The single-copy adjacent correlation is \(m\), both diagonal correlations and the four-spin correlation are \(h\). These formulas follow by expanding the four factors \(1+t\sigma_i\sigma_j\): the even-subgraph denominator is \(1+t^4\), an adjacent pair has numerator \(t+t^3\), and a diagonal pair or all four vertices has numerator \(2t^2\).

Use \(M_i=w_i\sigma_i\) with arbitrary \(w_i>0\), and put \(\mathcal A=\prod_iw_i\). These are four independently summed nonnegative sources, each supported at its own marked vertex. Their deficit and normalized clock source mean are

\[
D=-\operatorname{cum}(M_0,M_1,M_2,M_3)
=\mathcal A(2m^2+h^2-h)=2\mathcal A h^2,
\qquad c=\frac{D}{2\mathcal A}=h^2.
\tag{5}
\]

Let \(\Theta,\Phi\) be the two clock copies corresponding to the four Ising copies, and let \(F(\Theta)=\cos(\Theta_0+\Theta_1+\Theta_2+\Theta_3)\). Use exactly the accepted [positive common-parity construction](../work/charged-cut-parity-response.md#common-parity-kernel):

\[
P(p)=\mathbb E_{\mathbb V}\left[
\frac{F(\Theta)+F(\Phi)}2\,\middle|\,p\right],\qquad
\nu(p)=\frac{P(p)}{c}\pi(p),\qquad
\frac{d\widehat\nu}{d\mathbb V}=\frac{P(p)}c,
\quad \mathbb V=\mu_J^{\otimes4}.
\tag{6}
\]

Here \(0\le P\le1\) by the finite Gram construction, and \(\pi\) is the vacuum parity law. The lift \(\widehat\nu\) preserves the vacuum conditional law given parity. The signed unprojected function \(F\) is used only to compute the parity numerator, not as the density of this lift. The weights in (5) cancel through precisely the original normalization.

## Exact parity law

For a parity configuration, abbreviate

\[
A_p=p_0p_1+p_1p_2+p_2p_3+p_3p_0,\qquad
B_p=p_0p_2+p_1p_3,\qquad C_p=p_0p_1p_2p_3.
\]

The vacuum Fourier coefficients are \(\mathbb E_\pi\chi_T=g_T^4\), so

\[
16\pi(p)=1+m^4A_p+h^4B_p+h^4C_p.
\tag{7}
\]

The source numerator is

\[
16\pi(p)P(p)=h^2+m^4A_p+h^3B_p+h^4C_p.
\tag{8}
\]

For completeness, this can be computed without conditional kernels. In one clock copy represented by two Ising spins, set \(h_T=\prod_{x\in T}\sigma_x\tau_x\). The normalized four-source expansion is

\[
F(\sigma,\tau)=-\frac14(\sigma_{0123}+\tau_{0123})
+\frac14\sum_{|I|=2}\sigma_I\tau_{I^c}.
\]

Consequently

\[
\mathbb E_{\rm clk}(Fh_T)
=\frac12\left[
\sum_{\{ij\}\mid\{kl\}}g_{T\triangle\{i,j\}}g_{T\triangle\{k,l\}}
-g_{T\triangle\{0,1,2,3\}}g_T\right].
\tag{9}
\]

The sum has three unordered pairings. Independence of the clock copies gives \(\mathbb E_{\mathbb V}[P\chi_T]=\mathbb E_{\rm clk}(Fh_T)g_T^2\). For \(T\) empty, an adjacent pair, a diagonal pair, or all four vertices, (9) gives respectively \(h^2,m^2,h,h^2\); multiplication by \(g_T^2\) gives the four coefficients in (8). Odd subsets have zero coefficient by spin-flip symmetry.

Set

\[
A(h)=1+h^2+2h^3+4h^4.
\]

Equations (7)–(8) give the following complete parity-class table. The vacuum class probability is the multiplicity times its displayed denominator divided by \(16\).

| Parity class | Multiplicity | Vacuum denominator \(16\pi(p)\) | Source class probability \(\nu\) |
|---|---:|---|---|
| Constant | \(2\) | \(A(h)\) | \((1+h)^2/4\) |
| Three versus one | \(8\) | \(1-h^4\) | \((1-h^2)/2\) |
| Adjacent two versus two | \(4\) | \(1-h^4\) | \((1-h)^2/4\) |
| Alternating | \(2\) | \((1-h)^2(1+2h+2h^2)\) | \(0\) |

Every vacuum denominator is strictly positive for \(0<h<1\). The source masses sum to one. In particular, no division by a zero source amplitude is used below.

## Conditional score and remainder sign

For a fixed edge define the actual lifted score mean and remainder mean by

\[
v_e=\mathbb E_{\widehat\nu}\sum_{j=1}^4(Y_e^{(j)}-m),\qquad
q_e=\mathbb E_{\widehat\nu}H_e.
\]

Homogeneous differentiation of the vacuum parity probability gives

\[
\partial_J\log\pi_J(p)
=\mathbb E_{\mathbb V}\left[
\sum_{e}\sum_{j=1}^4(Y_e^{(j)}-m)\,\middle|\,p\right].
\]

Both the vacuum and source law are invariant under cycle rotations. Averaging the last display under \(\nu\), using the vacuum conditional lift in (6), therefore gives

\[
v_e=\frac{h'}4\sum_{\mathcal C}\nu(\mathcal C)
\partial_h\log[16\pi(p_{\mathcal C})],\qquad
h'=\frac{dh}{dJ}=4m(1-h).
\tag{10}
\]

The source probabilities in this expression are evaluated at the fixed coupling; they are not differentiated. Substituting the table, only its first three rows contribute, and yields

\[
\frac{v_e}{m}
=(1-h)\left[
\frac{(1+h)^2}{4}\frac{A'(h)}{A(h)}
-\frac{3-2h-h^2}{4}\frac{4h^3}{1-h^4}
\right]
=\frac{h(1-h)N(h)}{2(1+h)(1+h^2)A(h)},
\tag{11}
\]

where \(N(h)=1+6h+15h^2+38h^3+41h^4+28h^5-h^6\). This is strictly positive: \(28h^5-h^6>0\), and every other coefficient is positive.

The adjacent source parity moment follows directly from (8): \(\mathbb E_\nu p_up_v=m^4/h^2=(1+h)^2/4\). Hence its excess is

\[
\Delta_e=\mathbb E_\nu p_up_v-m^4
=\frac{(1-h)(1+h)^3}{4},\qquad
q_e=\Delta_e-m^3v_e.
\tag{12}
\]

Substitution of (11) and \(m^2=h(1+h)/2\) gives the exact formula

\[
\boxed{
q_e=\frac{(1-h)^2(1+h)}{8(1+h^2)A(h)}
\left(2+6h+12h^2+23h^3+39h^4+52h^5+40h^6+19h^7-h^8\right)>0.
}
\tag{13}
\]

The positivity holds on the whole interval \(0<h<1\): the denominator and prefactor are positive, and \(19h^7-h^8>0\), with all remaining terms positive. This proves the sign under the actual positive lift, rather than under an unprojected insertion.

For comparison with the leading terms, put \(\ell_e=\partial_{J_e}\log D\) and let \(\mathcal B_e\) denote the sum of three products of pair-energy covariances of the weighted sources. Symmetry in (5) gives \(\ell_e=h'/(2h)\). For unit weights at \(e=01\), the three products are

\[
(1-m^2)(h-m^2),\qquad m^2(1-h)^2,\qquad (h-m^2)^2.
\]

Their sum is \(2m^2(1-h)^2\); arbitrary weights multiply it by \(\mathcal A\). Therefore

\[
\frac{\ell_e}{m}=\frac{2(1-h)}h,\qquad
\frac{\mathcal B_e}{mD}=\frac{m(1-h)^2}{h^2}.
\tag{14}
\]

The actual mean kernel term \(k_e=\ell_e-v_e\) is also positive on this cycle:

\[
\frac{k_e}{m}
=\frac{(1-h)^2\left(4+8h+15h^2+25h^3+38h^4+28h^5+11h^6-h^7\right)}
{2h(1+h)(1+h^2)A(h)}>0.
\tag{15}
\]

Again the lone negative monomial is absorbed by the preceding positive term. These explicit formulas are a cycle calibration, not a general comparison between the leading source score and pair-covariance term.

## A negative coefficient of the actual kernel

The values of \(P\) on the four classes, in the order of the table, are

\[
\frac{2h^2(1+h)^2}{A(h)},\qquad
\frac{h^2}{1+h^2},\qquad
\frac{h^2(1-h)}{(1+h)(1+h^2)},\qquad 0.
\tag{16}
\]

The four-site character is positive on every class except three versus one. Taking its uniform Walsh coefficient, with the multiplicities in the table, gives

\[
\boxed{
\widehat P(0123)=
\frac{h^4(3-h-7h^2-11h^3)}{4(1+h)(1+h^2)A(h)}.
}
\tag{17}
\]

The cubic \(3-h-7h^2-11h^3\) decreases strictly from \(3\) to \(-16\) on \([0,1]\). Thus (17) changes sign exactly once, at its unique root \(h_*\in(0,1)\). It is negative for \(h>h_*\), while (13) remains positive. For an explicit rational example, \(t=2/3\) gives \(h=72/97\) and

\[
\widehat P(0123)=-\frac{37388876977152}{782311340820841}<0.
\tag{18}
\]

This example is at strong coupling; it is not a negative-coefficient example in the original critical cooling range. Conversely, \(t\le1/3\) gives \(h\le9/41<1/4\), where the cubic is positive. Equations (2)–(3) identify a possible sufficient Fourier route, while (17) excludes universal nonnegativity of the actual kernel's Walsh coefficients over all ferromagnetic couplings. It does not exclude another representation or a theorem in the prescribed cubic regime.

## Scope and provenance

The new conclusions are the exact positive Walsh numerator (2), the complete actual-source cycle law and conditional-score calculation, the strict cycle signs (13) and (15), and the negative kernel coefficient (17). The cycle proof holds for every \(J>0\); it is not a numerical extrapolation from a weak-coupling sample. The singleton source supports and finite graph are explicit. In particular, neither \(q_e\ge0\) on this cycle nor the positive numerator (2) settles the leading cancellation in the original full-lattice response.

The `finite_audit` coordinating branch supplied the general Walsh numerator identity (2). The `hidden_odds` branch developed the homogeneous-cycle class reduction and rational factorizations. The `planar_skeptic` author independently reconstructed the vacuum and source Fourier coefficients, all class masses, the conditional-score calculation, and the covariance normalization before writing this source. New exact rational calculations provided discovery and cross-checks; the proof above is the finite algebra itself. These are development contributions, not independent manuscript reviews. The completed [nonparticipating actual-file review](parity-cycle-remainder-sign-review.md) passes all eighteen equations and their stated scope. The [canonical cycle section](../work/parity-source-remainder-sign.md#four-cycle-sign-and-walsh-coefficient) preserves the complete proof with labels (C1)–(C18). No shared navigation file, old verifier, or commit was changed by this source and its canonical integration.
