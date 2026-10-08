# A local parity score with bounded information loss

Research date: 2026-10-08. Four independent Ising replicas admit an exact local three-replica representation after their site parity is fixed. The parity marginal itself need not be a nearest-neighbor Markov field: a free four-cycle already supplies a strict counterexample. Nevertheless, for positive couplings bounded below, its actual thermal score is approximated in the matching parity law by an explicit local bond observable, with squared error bounded by a spatial \(\ell^2\) budget. The information lost by observing parity has the same bound.

The new estimate uses the exact replica-order decomposition and the accepted critical signed energy comparison. It is a matching-law score statement. Spatial summability of the remainder is not used to assert exponential concentration or source-law entropy transport.

## Conditional representation and finite energy

On a finite free graph let \(Z_J=\sum_\sigma\exp(\sum_eJ_e\sigma_e)\), where \(\sigma_e=\sigma_x\sigma_y\) for \(e=xy\). Take four independent replicas and set
\[
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad p_e=p_xp_y.
\]
For fixed \(p\), retain the first three spin configurations \(s^1,s^2,s^3\) and write \(\xi_e^j=s_x^js_y^j\). The fourth is uniquely determined by \(\sigma_x^{(4)}=p_xs_x^1s_x^2s_x^3\). Thus the exact finite marginal is
\[
\boxed{
\pi_J(p)=Z_J^{-4}
\sum_{s^1,s^2,s^3}
\exp\!\left[
\sum_eJ_e(\xi_e^1+\xi_e^2+\xi_e^3+p_e\xi_e^1\xi_e^2\xi_e^3)
\right].
}
\tag{1}
\]
There is no missing spin-count factor: the change of coordinates is bijective, and at \(J=0\) the right side is \(2^{-|V|}\). The exponent is local on the graph in these three hidden replica variables. Summing them is not a locality theorem for the marginal log density.

For \(|J_e|\le\beta_c\) on a cubic subgraph or in a canonical cubic state, condition first on all four physical configurations outside one vertex \(x\). The four remaining spins are conditionally independent with means \(\tanh h_x^j\), where \(|h_x^j|\le6\beta_c\). Their product has conditional mean \(\prod_j\tanh h_x^j\). Conditioning further down to the other parity spins therefore gives
\[
\boxed{
\frac{1-\tanh^4(6\beta_c)}2
\le\pi_J(p_x=\pm1\mid p_{\{x\}^c})
\le\frac{1+\tanh^4(6\beta_c)}2.
}
\tag{2}
\]
This is a bound on either conditional probability, almost surely, including conditioning on the entire exterior parity field. Finite partial conditioning satisfies it as well. It follows from the product DLR kernel, not from a Gibbs or Markov assertion about \(\pi_J\).

## Exact score and Hessian

Let \(\mathbb V_J=\mu_J^{\otimes4}\), let \(\mathscr P=\sigma(p_x:x\in\mathbb Z^3)\), and take finitely supported real edge fields \(d,f\). Write
\[
Y_e^{(j)}=\sigma_e^{(j)},\qquad m_e=\mu_JY_e,\qquad
T_d=\sum_ed_e\sum_{j=1}^4(Y_e^{(j)}-m_e),
\qquad C_{ef}=\operatorname{Cov}_{\mu_J}(Y_e,Y_f).
\]
The finite physical coupling change \(J\mapsto J+td\) has projected density
\[
\frac{d\pi_{J+td}}{d\pi_J}
=\frac{\mathbb E_{\mathbb V_J}[e^{tT_d}\mid\mathscr P]}
{\mathbb E_{\mathbb V_J}e^{tT_d}}.
\]
The finite-density formula defines every expression here; for an admissible critically dominated change it is the canonical changed parity marginal. The source is bounded, so differentiation at the origin gives the actual parity score
\[
\boxed{
S_d^\pi=\mathbb E_{\mathbb V_J}[T_d\mid\mathscr P],\qquad
I_\pi(d)=\mathbb E_\pi(S_d^\pi)^2,\qquad
V_d:=\operatorname{Var}_{\mathbb V_J}T_d
=4\sum_{e,f}d_ed_fC_{ef}.
}
\tag{3}
\]
The mixed log-density derivative likewise equals
\[
\boxed{
\left.\partial_t\partial_u
\log\frac{d\pi_{J+td+uf}}{d\pi_J}\right|_{t=u=0}
=\operatorname{Cov}_{\mathbb V_J}(T_d,T_f\mid\mathscr P)
-4\sum_{e,g}d_ef_gC_{eg}.
}
\tag{4}
\]
The conditional covariance in (4) is a random quantity. Its average, not its pointwise value, will receive the bound below.

## Replica-order remainder

Put \(\zeta_e^{(j)}=Y_e^{(j)}-m_e\), and define
\[
H_e=\prod_{j=1}^4Y_e^{(j)}-m_e^4
-m_e^3\sum_{j=1}^4\zeta_e^{(j)}
=\sum_{\substack{A\subset\{1,2,3,4\}\\|A|\ge2}}
m_e^{4-|A|}\prod_{j\in A}\zeta_e^{(j)}.
\tag{5}
\]
Each summand has zero mean. Two summands with different replica sets are orthogonal, even at different edges: some replica then occurs once and its factor is centered. Matching replica sets of size \(j\) give \(C_{ef}^j\). Consequently
\[
\boxed{
\begin{aligned}
\operatorname{Cov}(H_e,H_f)
&=6m_e^2m_f^2C_{ef}^2+4m_em_fC_{ef}^3+C_{ef}^4\\
&=C_{ef}^2[(C_{ef}+2m_em_f)^2+2m_e^2m_f^2],
\end{aligned}
\qquad
0\le\operatorname{Cov}(H_e,H_f)\le11C_{ef}^2.
}
\tag{6}
\]
The last bound uses \(|m_e|,|C_{ef}|\le1\). In particular the remainder has nonnegative two-point covariances even for signed backgrounds. It is also orthogonal to every centered observable of one replica alone, since every term in (5) contains at least one other centered replica factor.

Let \(\operatorname{dist}_\infty(e,f)\) mean minimum endpoint distance and \(K=K_{\rm IR}\ge1\). In every canonical zero-field background \(|J_e|\le\beta_c\), the accepted [signed energy product bound](signed-energy-product.md) and critical infrared bound imply
\[
|C_{ef}|\le\frac{8K^2}{(1+\operatorname{dist}_\infty(e,f))^2}.
\]
For zero separation use \(|C_{ef}|\le1\); otherwise the coefficient-one product theorem gives \(2K^2/\operatorname{dist}_\infty(e,f)^2\). It follows from (6) that
\[
0\le\operatorname{Cov}(H_e,H_f)
\le\frac{704K^4}{(1+\operatorname{dist}_\infty(e,f))^4}.
\]
The last kernel is summable over cubic edges. One explicit uniform constant is
\[
C_{\rm lat}=12+312\left(\frac{\pi^2}{6}-1\right),\qquad
C_H=704K^4C_{\rm lat}.
\]
Indeed at distance zero there are at most twelve incident edges; at integer distance \(r\ge1\), the two endpoint cubes have at most \(48r^2+4\) shell sites, hence at most \(288r^2+24\) incident edges. Divide by \((1+r)^4\) and bound both summands by their coefficient times \((1+r)^{-2}\). Schur's estimate, or \(2|a_ea_f|\le a_e^2+a_f^2\), gives
\[
\boxed{
\operatorname{Var}_{\mathbb V_J}\!\left(\sum_ea_eH_e\right)
\le C_H\sum_ea_e^2
}
\tag{7}
\]
for every finite real edge field \(a\). The same bound makes the centered sum well defined in \(L^2\) for every \(a\in\ell^2\), by finite-support completion. No exponential moment conclusion is included.

## Local parity score and information loss

Now assume the actual physical background is ferromagnetic, with \(J_e\ge J_->0\) on the source support and \(J_e\le\beta_c\) everywhere. GKS comparison with one isolated bond gives \(m_e\ge\tanh J_-\) on that support. This covers the original critical state and every original finite-window cooling background with \(J_-=\beta_c/2\).

Define the explicit centered, parity-measurable local bond statistic
\[
Z_d=\sum_e\frac{d_e}{m_e^3}(p_e-m_e^4),
\qquad
H_{d/m^3}=\sum_e\frac{d_e}{m_e^3}H_e,\qquad
V_H=\operatorname{Var}H_{d/m^3}.
\]
Equation (5) gives \(Z_d=T_d+H_{d/m^3}\). Conditional expectation and conditional variance then prove
\[
\boxed{
\|S_d^\pi-Z_d\|_{L^2(\pi)}^2\le V_H,\qquad
0\le V_d-I_\pi(d)
=\mathbb E\operatorname{Var}(T_d\mid\mathscr P)
\le V_H
\le C_H\sum_e\frac{d_e^2}{m_e^6}.
}
\tag{8}
\]
The first difference is \(-\mathbb E[H_{d/m^3}\mid\mathscr P]\). Since \(Z_d\) is parity-measurable,
\[
T_d-\mathbb E[T_d\mid\mathscr P]
=-H_{d/m^3}+\mathbb E[H_{d/m^3}\mid\mathscr P].
\]
This proves the information-loss bound and the exact budget
\[
\|S_d^\pi-Z_d\|_2^2+[V_d-I_\pi(d)]=V_H.
\]
Thus the mean conditional covariance in (4) has a spatially bounded quadratic form:
\[
\mathbb E_\pi\operatorname{Var}(T_d\mid\mathscr P)
\le C_H\tanh(J_-)^{-6}\|d\|_2^2.
\]
There is no corresponding pointwise conditional bound asserted.

Orthogonality of the replica orders gives \(\operatorname{Cov}(T_d,H_{d/m^3})=0\). Therefore \(\operatorname{Var}Z_d=V_d+V_H\) and, because \(Z_d\) is observed, \(\operatorname{Cov}(S_d^\pi,Z_d)=V_d\). Projection onto this one local statistic sharpens (8):
\[
\boxed{
I_\pi(d)\ge\frac{V_d^2}{V_d+V_H},\qquad
V_d-I_\pi(d)\le\frac{V_dV_H}{V_d+V_H}\le V_H.
}
\tag{9}
\]
When both variances vanish, the quotient is interpreted as zero. This gives an explicit local statistic attaining the displayed fraction of the full four-replica information, not just an existence claim about conditional expectation.

For bounded coefficients on an \(O(R^3)\)-edge window, the squared score error and Fisher loss are \(O(R^3)\), while the score error itself is \(O(R^{3/2})\). A relative information-loss conclusion requires \(V_d\gg\|d/m^3\|_2^2\); no such critical growth lower bound is assumed. The coefficients \(m_e\) in \(Z_d\) are the actual background means and may depend on the global background.

## A finite-cycle locality obstruction

The finite representation (1) does not make the parity marginal nearest-neighbor Markov. Consider the free four-cycle \(1-2-3-4-1\) with all couplings \(J>0\), including \(J=\beta_c\). Put \(t=\tanh J\), \(D=1+t^4\), and
\[
A=\left[\frac{t(1+t^2)}D\right]^4,\qquad
B=\left[\frac{2t^2}D\right]^4.
\]
The Ising high-temperature expansion gives adjacent spin correlation \(t(1+t^2)/D\), opposite spin correlation \(2t^2/D\), and four-spin moment \(2t^2/D\). Four-replica independence raises each moment to the fourth power. Fourier inversion therefore gives exactly
\[
16\pi_J(p)=1+
A(p_1p_2+p_2p_3+p_3p_4+p_4p_1)
+B(p_1p_3+p_2p_4+p_1p_2p_3p_4).
\tag{10}
\]
Condition on \(p_2=p_4=+1\). The four remaining unnormalized weights at \((p_1,p_3)=(++),(--),(+-),(-+)\) are
\[
1+3B+4A,\quad1+3B-4A,\quad1-B,\quad1-B.
\]
Their independence determinant is
\[
\boxed{
8(B+B^2-2A^2)
=\frac{16t^8(1-t^2)^4
(7+20t^2+42t^4+20t^6+7t^8)}
{(1+t^4)^8}>0.
}
\tag{11}
\]
All weights are positive because the original finite law is positive. Nonadjacent sites \(1,3\) are therefore conditionally dependent even after their separating physical neighbors are fixed. This rules out a nearest-neighbor Gibbs description of the parity marginal on that same graph. It does not rule out a longer-range Gibbs description, quasilocality of the full-lattice parity marginal, or an approximation such as (8).

## Scope and provenance

The finite conditional representation and exact score identities describe the actual parity observation. The new summable remainder and local-statistic projection bound isolate the long-range thermal information from an \(L^2\)-controlled higher-replica contribution. They give no concentration or entropy-transport estimate for that remainder under the positive source parity law, whose density can differ strongly from the vacuum matching law. A conditional determinant bound that replaces random coefficients by their absolute values would discard the cancellation used in (6).

The physical source profiles, window, and cooling staircase are unchanged. No improved bound on \(\delta_R\), sign for the mean conditional-kernel term, or continuum fourth amplitude follows here. The local-score and orthogonal-projection consequences were reconstructed during development by the coordinating author, who contributed the refinement (9). The [complete source](../msg/parity-local-score.md) retains all eleven equations and the development provenance. All eleven source equations and the scope passed the research lead's [independent actual-file review](../msg/parity-local-score-review.md), including that refinement and the corrected plus sign in (10). The complete proof correspondence and single opening pointer passed the [canonical promotion audit](../msg/parity-local-score-review.md#canonical-promotion-audit). No old proof, verifier, numerical scan, shared-navigation file, or commit was changed.
