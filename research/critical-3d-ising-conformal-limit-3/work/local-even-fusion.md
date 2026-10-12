# Local even decay and nonuniform mesoscopic fusion

Date: 2026-10-12. Batch baseline: `354c8512`. The complete [entry](../ENTRY.md) was reread. This note uses the actual critical bond-energy decay from [native critical rate](native-critical-rate.md#pointwise-native-energy-covariance), together with the fixed-local-set comparison proved in [crossover negative response](crossover-negative-response.md#two-region-local-even-covariance-comparison). That comparison and its two-replica local completion proof belong to the companion note and are not repeated here.

Every fixed local even observable has covariance \(o(|x|^{-2})\). Its centered sum, with the three-dimensional Wick-square normalization \(N^{-2}\), therefore vanishes in \(L^2\). On the positive Coulomb branch, this forces a concrete failure of uniform mesoscopic fusion: two actual block-width sequences, both tending to infinity and both \(o(N)\), give different limits for the same centered block-square construction. One limit is zero; the other is the nonzero Wick square of the limiting Gaussian field.

This is a conditional consequence of \(A_c>0\), not a contradiction to that branch. No thermal overlap lower bound or original fourth-deficit floor is obtained.

## Decay for every fixed local even observable

Work throughout in the prescribed critical free Ising state \(\mu\). A local observable \(\Psi\) depends on finitely many spins and is even when \(\Psi(-\sigma)=\Psi(\sigma)\). Write \(\tau_x\Psi\) for its translate. For every two fixed local even observables \(\Psi,\Omega\),

\[
\boxed{
\left|\operatorname{Cov}_{\mu}(\Psi,\tau_x\Omega)\right|
=o(|x|^{-2}),\qquad |x|\to\infty,
}
\tag{1}
\]

uniformly in direction. There is also a bound \(C_{\Psi,\Omega}(1+|x|)^{-2}\) for all \(x\).

Indeed, expand each observable in its finite Walsh basis. Evenness leaves only even spin monomials, and constant terms have zero covariance. For two fixed nonempty even sets \(A,B\), the companion local-set comparison, equations (5) and (9), gives, once their fixed local neighborhoods are disjoint,

\[
0\le\operatorname{Cov}_{\mu}(\sigma_A,\sigma_{x+B})
\le C_{A,B}\operatorname{Cov}_{\mu}(\sigma_e,\sigma_{x+f}),
\tag{2}
\]

where \(e,f\) are fixed native bonds in fixed neighborhoods of the two sets. The comparison keeps the exact normalized two-replica Ising law. Its constant depends on the two fixed neighborhoods, not on their separation. The new bond theorem applies to the right side, including its bounded endpoint shifts. Taking absolute values of the finitely many Walsh coefficients proves (1). The finitely many remaining cases are absorbed in the global upper bound.

Let \(h\in C_c^\infty(\mathbb R^3)\), and define the actual centered local field

\[
\mathcal A_N^\Psi(h)
=N^{-2}\sum_{x\in\mathbb Z^3}h(x/N)
\bigl(\tau_x\Psi-\mu\Psi\bigr).
\tag{3}
\]

Then

\[
\boxed{\mathcal A_N^\Psi(h)\longrightarrow0\quad\text{in }L^2(\mu).}
\tag{4}
\]

To see this, put \(C_\Psi(z)=\operatorname{Cov}_{\mu}(\Psi,\tau_z\Psi)\). The number of source sites is \(O_h(N^3)\), so

\[
\operatorname{Var}_{\mu}\mathcal A_N^\Psi(h)
\le C_hN^{-1}\sum_{|z|\le C_hN}|C_\Psi(z)|.
\tag{5}
\]

Equation (1) and three-dimensional shell counting give

\[
\sum_{|z|\le R}|C_\Psi(z)|=o(R).
\tag{6}
\]

For completeness, after a fixed radius \(R_0\), the summand is at most \(\varepsilon(1+|z|)^{-2}\). The finite inner sum divided by \(R\) vanishes, and the outer shell sum divided by \(R\) is at most \(C\varepsilon\). Let \(R\to\infty\), then \(\varepsilon\downarrow0\). Equations (5)–(6) prove (4) along all real scales \(N\to\infty\).

The conclusion holds jointly for finitely many such fields. It also survives projection onto any actual observation record \(\mathscr F_N\):

\[
\left\|E_\mu[\mathcal A_N^\Psi(h)\mid\mathscr F_N]\right\|_2
\le\|\mathcal A_N^\Psi(h)\|_2\longrightarrow0.
\tag{7}
\]

In particular, (1)–(4) apply to every fixed local even polynomial, irrespective of the signs of its coefficients, and to the heat-bath conditional variance
\(\operatorname{sech}^2(\beta_c\sum_{y\sim x}\sigma_y)\) after centering. Ordinary self-averaging of a spatially averaged update rate already follows from the older \(O(|x|^{-2})\) estimate. It is not claimed as a new dynamical invariance principle here.

## One actual block-square construction

Fix a nonnegative \(\rho\in C_c^\infty(\mathbb R^3)\) with \(\int\rho=1\), and a nonzero nonnegative \(h\in C_c^\infty(\mathbb R^3)\). For each positive real width \(R\), define

\[
m_R(x)=R^{-3}\sum_{y\in\mathbb Z^3}
\rho\!\left(\frac{y-x}{R}\right)\sigma_y,
\qquad
W_{N,R}(h)=N^{-2}\sum_xh(x/N)
\bigl(m_R(x)^2-E_\mu m_R(x)^2\bigr).
\tag{8}
\]

These are observables of the original critical spins. Their deterministic coefficients and actual centering are kept unchanged in every limit below. There is no auxiliary prior, altered coupling, or fitted renormalization constant.

For each fixed \(R\), \(m_R(0)^2\) is a fixed local even observable. Therefore

\[
\boxed{\lim_{N\to\infty}E_\mu|W_{N,R}(h)|^2=0
\qquad\text{for every fixed }R.}
\tag{9}
\]

The comparison constant in (2), applied to this observable, may depend on \(R\). No uniformity in a growing block width follows from (9).

## A fixed macroscopic smoothing width

Now assume \(A_c>0\). The adopted [classical field theorem](classical-field-limit.md) gives the full real-scale convergence

\[
\Phi_N(f)=N^{-5/2}\sum_yf(y/N)\sigma_y
\ \Longrightarrow\ \mathsf G(f),
\qquad
E[\mathsf G(f)\mathsf G(g)]
=A_c\iint\frac{f(u)g(v)}{|u-v|}\,du\,dv,
\tag{10}
\]

with all mixed Schwartz moments. Fix \(\epsilon>0\), and put

\[
\rho_{\epsilon,z}(u)=\epsilon^{-3}\rho((u-z)/\epsilon),
\qquad
A_{N,\epsilon}(z)=\Phi_N(\rho_{\epsilon,z}),
\qquad
A_\epsilon(z)=\mathsf G(\rho_{\epsilon,z}).
\tag{11}
\]

The exact coefficient identity is

\[
A_{N,\epsilon}(x/N)=N^{1/2}m_{\epsilon N}(x).
\]

Consequently,

\[
W_{N,\epsilon N}(h)
=N^{-3}\sum_xh(x/N)
\left[A_{N,\epsilon}(x/N)^2
-E_\mu A_{N,\epsilon}(x/N)^2\right].
\tag{12}
\]

The field theorem and a paid Riemann-sum passage imply

\[
\boxed{
W_{N,\epsilon N}(h)\Longrightarrow
W_\epsilon(h):=
\int h(z)\left[A_\epsilon(z)^2-E A_\epsilon(z)^2\right]dz.
}
\tag{13}
\]

This convergence is joint with every fixed finite collection of \(\Phi_N(f_i)\), and holds for all their fixed mixed moments, including the second moment of (12).

Here are the required uniformity details. For a compact set \(K\) containing a neighborhood of \(\operatorname{supp}h\), the families
\(\{\partial_z^\alpha\rho_{\epsilon,z}:z\in K\}\) are bounded in Schwartz space at this fixed \(\epsilon\). The positive-envelope spin moment bounds control every pointwise moment of every derivative of \(A_{N,\epsilon}\), uniformly in \(N,z\). Sobolev embedding on a slightly larger compact set therefore gives, for each fixed finite \(p\ge1\),

\[
\sup_{N\ge1} E_\mu\|A_{N,\epsilon}\|_{C^1(K)}^p<\infty.
\tag{14}
\]

For example, apply the deterministic embedding to sufficiently many spatial derivatives, integrate their moment bounds, and use Hölder. Higher \(C^k\) bounds follow in the same way.

Convolution with the fixed kernel is a continuous map from the strong Schwartz-distribution topology to \(C^k(K)\). Hence (10) gives convergence of \(A_{N,\epsilon}\) on \(K\). The error between (12) and its corresponding spatial integral has \(L^p\) norm at most

\[
\frac{C_{h,\epsilon,p}}N
\left(1+\bigl[E_\mu\|A_{N,\epsilon}\|_{C^1(K)}^{2p}\bigr]^{1/p}\right)
=O_{h,\epsilon,p}(N^{-1}).
\tag{15}
\]

This is the ordinary cellwise Riemann estimate applied also to the deterministic mean. The same higher moment bounds give uniform integrability for every fixed polynomial in (12) and the finitely many tested fields. They pay the centering, second moment, and stated mixed-moment passages. The estimates are at fixed \(\epsilon\); no bound uniform as \(\epsilon\downarrow0\) is asserted for the lattice fields.

## The nonzero Gaussian Wick square

All the variables \(W_\epsilon(h)\) can be defined from the same Gaussian field \(\mathsf G\). Put

\[
C_{\epsilon,\delta}(z-w)
=E[A_\epsilon(z)A_\delta(w)].
\]

For \(z\ne w\), this converges to \(A_c/|z-w|\) as \(\epsilon,\delta\downarrow0\). Boundedness and compact support of the mollifier give

\[
|C_{\epsilon,\delta}(z-w)|
\le \frac{C_\rho A_c}{|z-w|},\qquad z\ne w,
\tag{16}
\]

uniformly for positive \(\epsilon,\delta\le1\). One way to verify (16) is to convolve the Coulomb kernel with the two mollifiers: their difference density has support of radius \(O(\max\{\epsilon,\delta\})\) and supremum \(O(\max\{\epsilon,\delta\}^{-3})\). Split the Coulomb integral according to whether the separation exceeds twice that support radius.

Gaussian Wick contraction now gives

\[
E[W_\epsilon(h)W_\delta(h)]
=2\iint h(z)h(w)C_{\epsilon,\delta}(z-w)^2\,dz\,dw.
\tag{17}
\]

The dominating kernel \(|z-w|^{-2}\) is locally integrable in dimension three. Dominated convergence proves that \(W_\epsilon(h)\) is Cauchy in \(L^2\). Define its limit by

\[
W(h)=\langle:\!\mathsf G^2\!:,h\rangle.
\]

Its variance is

\[
\boxed{
E W(h)^2
=2A_c^2\iint\frac{h(z)h(w)}{|z-w|^2}\,dz\,dw
>0.
}
\tag{18}
\]

The strict inequality uses the chosen \(h\ge0\), \(h\not\equiv0\), and \(A_c>0\). This construction needs only the Gaussian field from (10). It does not identify a microscopic bond or any fixed local even observable with its Wick square.

## Two genuine mesoscopic width sequences

Equations (9) and (13)–(18) yield two deterministic width sequences for the original observables (8):

\[
R_N^-\longrightarrow\infty,\quad R_N^-/N\longrightarrow0,
\qquad
R_N^+\longrightarrow\infty,\quad R_N^+/N\longrightarrow0,
\tag{19}
\]

such that

\[
\boxed{
W_{N,R_N^-}(h)\longrightarrow0\text{ in }L^2(\mu),
\qquad
W_{N,R_N^+}(h)\Longrightarrow W(h),
\quad E_\mu W_{N,R_N^+}(h)^2\longrightarrow E W(h)^2>0.
}
\tag{20}
\]

The two diagonals are separate and use different established limits.

For the first, use the fixed widths \(r_j=j\). By (9), choose increasing thresholds \(M_j\ge j^2\) so large that

\[
N\ge M_j\quad\Longrightarrow\quad
E_\mu|W_{N,j}(h)|^2\le1/j.
\]

Set \(R_N^-=j\) on \([M_j,M_{j+1})\). Then \(R_N^-\to\infty\), \(R_N^-/N\le1/j\), and the first conclusion in (20) follows. This uses no estimate uniform in \(j\).

For the second, choose \(\epsilon_j\downarrow0\). By (13) and its second-moment convergence, choose increasing thresholds \(L_j\) with \(\epsilon_jL_j\ge j\) such that, for every \(N\ge L_j\), the law of \(W_{N,\epsilon_jN}(h)\) is within \(1/j\) of that of \(W_{\epsilon_j}(h)\) in bounded-Lipschitz distance, and their second moments differ by at most \(1/j\). Put \(R_N^+=\epsilon_jN\) on \([L_j,L_{j+1})\). Then \(R_N^+\ge j\), \(R_N^+/N=\epsilon_j\to0\), and the \(L^2\) convergence of \(W_{\epsilon_j}(h)\) to \(W(h)\) proves the second conclusion in (20). Fixed finite spin-field records may be included in the same diagonal using the joint version of (13).

Thus both widths are genuinely mesoscopic, and both retain the exact original law and the identical normalization in (8). The positive branch forces their fusion limits to differ. No conclusion is asserted for an arbitrary prescribed mesoscopic width sequence.

## Remaining bridge

The new energy estimate eliminates the \(N^{-2}\)-normalized field of every fixed local even observable, and the original Gaussian field limit still supplies a nonzero Wick square after a suitable mesoscopic smoothing. Their compatibility is realized by the two actual diagonals in (20).

To select \(A_c\) using this interface would require an additional uniform fusion statement, with its width range and error paid, that rules out this nonuniformity. Fixed smooth Gaussian moments, microscopic Gibbs locality, deterministic heat-bath brackets, and the present local-energy bounds do not supply that statement. Neither the sign of \(A_c\) nor a positive original normalized fourth deficit has been established here.
