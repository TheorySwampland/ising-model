# Weighted occupation transfer for the four original profiles

Research date: 2026-10-08. The finite weighted-exploration lemma in the read-only peer [self-source-weighted-odd-exploration.md, (WX16)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/self-source-weighted-odd-exploration.md) applies conditionally on an arbitrary fixed source tuple and total parity, for an arbitrary finite target set. That part of the theorem transfers to the four unchanged mixed profiles used here. It replaces the previous multiplicative logarithmic occupation loss by an additive logarithmic joining cost. In the logarithmic enlargement of the existing source-excluding thermal shell, the resulting total-odd occupation is at least \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\).

The complete peer proof and its [complete non-author review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-self-source-weighted-odd-exploration.md) were read for this transfer. The adopted peer input is pinned to repository revision `994eb50`: the finite conditional exploration estimate, together with its deterministic weights. The peer's same-profile susceptibility conclusion (WX3), its same-profile occupation input (WX21), and its native-current or source-retuning discussion supply no premise here. The present note proves the mixed-profile joining, localization, critical-record passage, and thermal consequence; it does not rerun the accepted exploration proof.

## Fixed law and statement

Retain the original nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), \(f_i\ge0\), with pairwise disjoint compact supports, and
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad b_R>0,\qquad
M_{i,R}=\sum_xw_{i,R}(x)\sigma_x.
\tag{MO1}
\]
All spin expectations without a finite-box subscript belong to the prescribed critical nearest-neighbor free state. Put
\[
C_{ij,R}=\langle M_{i,R}M_{j,R}\rangle,\qquad
\mathcal M_{4,R}=\langle M_{1,R}M_{2,R}M_{3,R}M_{4,R}\rangle,\qquad
D_R=-\kappa(M_{1,R},M_{2,R},M_{3,R},M_{4,R})>0.
\tag{MO2}
\]
Use the accepted actual critical law \(\nu_R\) of the joined component \(K\), its original physical marks, and its internal total-current record \(k=n_1+n_2\), as constructed in [four-charge-flow.md](../work/four-charge-flow.md). Write
\[
\mathcal B_K=\{v\in K:\text{some incident edge in }K\text{ has odd }k_e\},
\qquad
q_R=\frac{D_R}{2\mathcal M_{4,R}},\qquad
\theta=\frac1{4000},\qquad \rho=\frac{19}{20}.
\tag{MO3}
\]
The odd set is the parity support of the total current inside the complete joined component. It includes attached vacuum odd components. It is not an individual current's native component or the set of vertices with odd total degree.

For a deterministic finite nonempty \(\Omega\subset\mathbb Z^3\) and an integer \(\ell\ge0\), define
\[
\Omega^{+\ell}=\{v:\operatorname{dist}_\infty(v,\Omega)\le\ell\},\qquad
N_\Omega=|K\cap\Omega|,\qquad
J_{\Omega,\ell}=|\mathcal B_K\cap\Omega^{+\ell}|.
\tag{MO4}
\]
For every \(t\ge0\), the exact actual-law comparison is
\[
\boxed{
\nu_R\!\left(
N_\Omega>121J_{\Omega,\ell}
+120|\Omega|\rho^\ell+24
+4000\bigl[\log(q_R^{-1})+t\bigr]
\right)\le e^{-t}.
}
\tag{MO5}
\]
The corresponding mean comparison is
\[
\boxed{
\mathbb E_{\nu_R}N_\Omega
\le121\mathbb E_{\nu_R}J_{\Omega,\ell}
+120|\Omega|\rho^\ell+24+4000\log(q_R^{-1}).
}
\tag{MO6}
\]
These statements hold for each fixed source scale before any scale asymptotic is invoked. In particular, no shape regularity, source overlap, or positivity of any profile on \(\Omega\) is required.

## Adopted finite exploration input

First work in a finite free lattice box \(H\) at \(\beta_c\), containing the four source supports. Use the auxiliary law already accepted in [residue-parity-response.md, (RP8)–(RP10)](residue-parity-response.md#auxiliary-current-law-and-vacuum-fk-support) and [even-current-component.md](../work/even-current-component.md#conditional-support-law): choose the source tuple \(\mathbf x=(x_1,x_2,x_3,x_4)\) with mass
\[
\frac{\left(\prod_iw_{i,R}(x_i)\right)\langle\sigma_S\rangle_H}
{\mathcal M_{4,R,H}},\qquad S=\{x_1,x_2,x_3,x_4\},
\tag{MO7}
\]
then sample independent currents with sources \((S,\varnothing)\). The supports are disjoint, so every positively weighted tuple has four distinct marks. Conditional on this tuple and the full-box total parity, write \(B=\{e:k_e\text{ is odd}\}\). The extra occupied even edges \(\eta\subseteq E(H)\setminus B\) have exactly the weight
\[
\mathbb P_{\mathrm{aux},H}(\eta\mid\mathbf x,B)
\ \propto\ 2^{c(B\cup\eta)}
\bigl[\cosh(2\beta_c)-1\bigr]^{|\eta|}.
\tag{MO8}
\]
There is no residual source constraint. Every unforced edge has conditional opening probability at most \(3/16\), including under the permitted partial edge-revelation histories. These are precisely the hypotheses of the peer's finite conditional exploration lemma. Profile weights disappear after fixing \(\mathbf x\), so equality of the four profiles plays no role in that lemma.

Here are its deterministic weights, defined on the full lattice even when \(H\) is finite. Set \(p'=19/100\) and \(w=\mathbf1_\Omega\). For neighbors \(v,a\), let
\[
g(v,a)=\sum_{n\ge0}(p')^n
\sum_{\substack{v_0=v,\ v_1,\ldots,v_n\text{ nearest-neighbor}\\
v_1\ne a,\ v_{j+1}\ne v_{j-1}}}w(v_n),
\qquad
g_0(v)=w(v)+p'\sum_{u\sim v}g(u,v),
\qquad
b_\Omega(v)=w(v)+\sum_{u\sim v}g(u,v).
\tag{MO9}
\]
The first-step restriction is vacuous at length zero. These are nonbacktracking walks, which may revisit previously visited vertices. The accepted bounds are \(g\le20\), \(g_0<24\), \(b_\Omega\le121\), and \(\sum_vb_\Omega(v)=121|\Omega|\).

Let \(K_{x_1}\) be the complete positive-support component of the first physical mark under the auxiliary law, without joining conditioning. The adopted (WX16) is
\[
\boxed{
\mathbb E_{\mathrm{aux},H}
\left[
\exp\!\left\{\theta\left(
|K_{x_1}\cap\Omega|
-\sum_{v\in\mathcal B_{K_{x_1}}}b_\Omega(v)
\right)\right\}
\,\middle|\,\mathbf x,B\right]
\le e^{\theta g_0(x_1)}\le e^{24\theta}.
}
\tag{MO10}
\]
This estimate holds for every positive-probability finite conditioning \((\mathbf x,B)\). It explores only the original finite-box graph; the full-lattice weights are deterministic upper potentials. No auxiliary law conditioned on an infinite exterior parity field is being introduced.

## Exact joining and critical passage

Let \(E_4\) mean that all four original marks lie in one positive total-current component. The accepted switching identity gives
\[
q_{R,H}:=\mathbb P_{\mathrm{aux},H}(E_4)
=\frac{D_{R,H}}{2\mathcal M_{4,R,H}},\qquad
\mathcal L_{\mathrm{aux},H}(\mathbf x,k\mid E_4)
=\mathcal L_{\mathrm{pair},H}(\mathbf x,k\mid E_4).
\tag{MO11}
\]
The original pair mixture has tuple mass proportional to
\(\prod_iw_{i,R}(x_i)G_H(x_1,x_2)G_H(x_3,x_4)\), normalized by \(C_{12,R,H}C_{34,R,H}\). Its joining probability remains \(D_{R,H}/(2C_{12,R,H}C_{34,R,H})\). Equation (MO11) changes the unconditioned auxiliary experiment but preserves exactly the target conditioned endpoint-and-total-current law. In particular, it makes no assertion about equality of the individual current colors.

Average (MO10) over the true mixed auxiliary tuple and parity. Restrict the resulting nonnegative exponential to \(E_4\), divide by its exact probability in (MO11), and use \(K_{x_1}=K\) on \(E_4\). This proves in finite volume
\[
\mathbb E_{\nu_{R,H}}e^{\theta Y_\Omega}
\le e^{24\theta}q_{R,H}^{-1},\qquad
Y_\Omega=N_\Omega-\sum_{v\in\mathcal B_K}b_\Omega(v).
\tag{MO12}
\]
Thus the unconditioned edge estimate has not been applied directly after joining.

Fix \(R\) and \(\Omega\), and only then exhaust the outer box. The accepted internal-record construction in [four-charge-flow.md](../work/four-charge-flow.md#flow-and-component) gives total-variation convergence of the finite joined records to the actual critical record. Its complete finite \(K\) and internal parity determine the weighted sum in (MO12), despite the noncompact support of \(b_\Omega\). Moreover, every record obeys
\[
-121|\Omega|\le Y_\Omega\le|\Omega|.
\tag{MO13}
\]
Both \(Y_\Omega\) and its exponential are therefore bounded by deterministic constants at this fixed scale. Total variation passes their expectations. Finite spin moments pass \(D_{R,H}\) and \(\mathcal M_{4,R,H}\), with limiting \(D_R>0\). Consequently
\[
\mathbb E_{\nu_R}e^{\theta Y_\Omega}
\le e^{24\theta}q_R^{-1},\qquad
\mathbb E_{\nu_R}Y_\Omega
\le24+4000\log(q_R^{-1}).
\tag{MO14}
\]
The second inequality is Jensen's inequality applied after the limit. This passage uses no infinite-current exterior construction, no bound on \(|K|\), and no uniformity as \(R\) grows. The latter growth occurs only after the actual critical estimate has been obtained.

## Summable spatial tail

For completeness, the full-lattice weights give a tail bound for any target geometry, sharper than summing a pointwise bound over shells. In the term \(g(u,v)\), a walk of length \(n\) from \(u\) to \(y\in\Omega\), preceded by the step \(v\to u\), is a nonbacktracking walk of total length \(n+1\). If \(v\notin\Omega^{+\ell}\), its length is at least \(\ell+1\); thus \(n\ge\ell\). For each \(y\), reversing such a walk gives at most \(6\cdot5^n\) possibilities. Nonnegative summation yields
\[
\epsilon_{\Omega,\ell}:=
\sum_{v\notin\Omega^{+\ell}}b_\Omega(v)
\le6|\Omega|\sum_{n\ge\ell}(5p')^n
=120|\Omega|\rho^\ell.
\tag{MO15}
\]
The indicator term in \(b_\Omega\) is zero outside \(\Omega^{+\ell}\). No regularity of the boundary of \(\Omega\) has been used. Likewise, allowing every initial vertex instead gives the exact mass \(|\Omega|+6|\Omega|\sum_{n\ge0}\rho^n=121|\Omega|\) used above.

For every complete record,
\[
\sum_{v\in\mathcal B_K}b_\Omega(v)
\le121J_{\Omega,\ell}+\epsilon_{\Omega,\ell}.
\tag{MO16}
\]
Combining (MO14)–(MO16) and applying exponential Markov gives (MO5). Using the first-moment part of (MO14) gives (MO6). Markov is applied anew in the actual law, so no event with a moving finite-volume normalizer needs to be passed to the limit.

## Logarithmic localization

Only now use the accepted mixed-profile joining-cost estimate from [residue-parity-response.md, (RP15)](residue-parity-response.md#exact-normalization-and-critical-passage):
\[
1\le q_R^{-1}=\frac{2\mathcal M_{4,R}}{D_R}
\le\frac{C}{Rm_R^2}\le CR^3,
\qquad
m_R=\min_{|v|_\infty\le 2C_0R}G_{\mathrm{crit}}(v)\ge cR^{-2}.
\tag{MO17}
\]
Here \(C_0\) contains all four physical supports. This retained estimate pairs the ordinary four-spin upper bound with a source-star lower bound retaining one covariance, separately for each pairing. Its other covariance is bounded by the infrared estimate using the positive separation of the original supports. The common factor \(b_R^4\) cancels exactly. The critical \(m_R\) lower bound is used after the outer-box limit, not as a lower bound in arbitrary finite boxes.

Let \(\Omega_R\) be any deterministic finite nonempty family with \(|\Omega_R|\le C_\Omega R^3\), and choose a fixed number \(a>3/|\log\rho|\). Set
\[
\ell_R=\lceil a\log R\rceil.
\]
Then \(120|\Omega_R|\rho^{\ell_R}\le120C_\Omega R^{3-a|\log\rho|}=o(1)\). For every fixed \(s>0\), (MO5) with \(t=s\log R\), and (MO17), give a constant \(C_s\) such that, for all sufficiently large real \(R\),
\[
\boxed{
\nu_R\!\left(
|K\cap\Omega_R|>
121|\mathcal B_K\cap\Omega_R^{+\ell_R}|+C_s\log R
\right)\le R^{-s}.
}
\tag{MO18}
\]
Similarly (MO6) has an additive \(C\log R\) remainder. The constants may depend on the fixed profiles, model, target cardinality constant, \(a\), and, for (MO18), \(s\). The statement applies to a chosen deterministic family; no simultaneous assertion for all random windows is inferred.

## Thermal consequence

Take the unchanged source-excluding thermal shell \(V_R=V(W_R)\), which satisfies \(|V_R|\le CR^3\). Use precisely its existing softening staircase \(s_R\downarrow0\) and tangent parameter
\[
\tau_R=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s_R)}\downarrow0.
\tag{MO19}
\]
The accepted [charge-stopping core contact estimate, (13)](../work/charge-stopping-core.md#cooling-and-compact-core-contact) holds in the same original charged-flow lift and gives
\[
A\subseteq K,\qquad
\mathbb P_{\mathrm{crit}}\!\left(
|A\cap V_R|\le\frac{\log R}{3\tau_R}
\right)\le CR^{-2}.
\tag{MO20}
\]
In particular, its marginal implication is
\(\nu_R(N_{V_R}\le\log R/(3\tau_R))\le CR^{-2}\). This uses only the already constructed coupling \(A\subseteq K\); it does not require applying the exploration lemma to the adaptive core.

Use (MO18) with \(s=2\). Because \(\tau_R\to0\), its fixed additive coefficient satisfies \(C_2\log R\le\log R/(6\tau_R)\) for all sufficiently large \(R\). On the intersection of the two good events,
\[
121|\mathcal B_K\cap V_R^{+\ell_R}|
\ge N_{V_R}-C_2\log R
>\frac{\log R}{6\tau_R}.
\]
Thus
\[
\boxed{
\nu_R\!\left(
|\mathcal B_K\cap V_R^{+\ell_R}|
>\frac{\log R}{726\tau_R}
\right)\ge1-CR^{-2}.
}
\tag{MO21}
\]
In particular the expectation is at least \(c\log R/\tau_R\), and the occupation divided by \(\log R\) diverges in probability. Since \(\ell_R/R\to0\) and the original shell has positive physical separation from all source supports, its enlargement remains in a fixed compact source-excluding physical region for large \(R\).

This gains a factor \(\log R\) over the earlier even-component transfer. If the older parameter \(\kappa_R=-\log(1-s_R/\beta_c)\) is used instead, \(\tau_R/\kappa_R\to2\beta_c/\sinh(2\beta_c)\in(0,\infty)\), by differentiating their defining scalar functions at zero; hence the orders are equivalent for that same staircase. Neither the staircase nor the four sources has been retuned.

## Scope

The improvement is a relation between occupation of the complete current component and its total-odd vertices, followed by an existing thermal lower quantile in the unchanged mixed-profile law. The auxiliary joining factor remains exact and enters only through its logarithm. No same-profile susceptibility estimate has been transferred. The argument does not identify the odd occupation with a native first-current observable, control the number or geometry of long odd-component chains, compare \(\log R/\tau_R\) with \(R\), prove source-scale tightness, or produce a nonzero continuum fourth deficit.

The [independent actual-file review](mixed-profile-odd-occupation-review.md) passed all (MO1)–(MO21), including the finite peer interface, distinct auxiliary and pair normalizers, reversed-walk tail, bounded critical-record passage, logarithmic cost, and thermal threshold. The research lead and the bulk-response branch also separately read the complete source and review and reconstructed this transfer without correction. No correction remains outstanding. The accepted finite exploration theorem, the previously established critical internal-record law, the mixed-profile joining estimate, and the thermal contact theorem are retained inputs with their existing review scope. No numerical experiment, navigation edit, peer-file edit, or commit is used.
