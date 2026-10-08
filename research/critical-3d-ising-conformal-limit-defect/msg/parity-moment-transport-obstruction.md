# An actual-vacuum obstruction to parity moment transport

Research date: 2026-10-08. This note uses the unchanged critical four-replica parity vacuum and the original four source profiles. It constructs positive comparison laws that satisfy all Walsh-moment inequalities, the source-pair excess floors, and the exact source-quartet moment identity, while every nearest-neighbor parity excess is zero. Their likelihood ratios tend uniformly to one and their relative entropies are at most \(CR^{-4}\).

The comparison laws are not the actual Gram source law. The result isolates a missing implication: these moment facts and entropy estimates, even together on the actual reference measure, cannot by themselves transport a distant source excess into the thermal collar. An argument using further identities of the actual source kernel remains possible. No graph, coupling, source profile, thermal window, or staircase is changed.

## Actual reference and finite energy

Let \(\mathbb V\) be the product of four copies of the prescribed critical zero-field Ising state on \(\mathbb Z^3\), and let \(\pi\) be the law of \(p_x=\prod_{r=1}^4\sigma_x^{(r)}\). For a finite set \(T\), write

\[
\chi_T(p)=\prod_{x\in T}p_x,\qquad
q_T=\langle\sigma_T\rangle_c,\qquad
\mathbb E_\pi\chi_T=q_T^4\ge0.
\tag{1}
\]

Define

\[
\ell_*:=\frac{1-\tanh^4(6\beta_c)}2>0.
\tag{2}
\]

Given all four replicas outside a site \(x\), their four spins at \(x\) are conditionally independent and each conditional mean has absolute value at most \(\tanh(6\beta_c)\). Consequently either value of \(p_x\) has conditional probability at least \(\ell_*\). Conditioning only on the outside parity field preserves this lower bound by the tower property.

For a finite set \(A\), let \(\kappa_A(\zeta\mid p_{A^c})\) be the actual conditional probability of \(p_A=\zeta\) given its parity complement. Applying the one-site bound successively gives

\[
\kappa_A(\zeta\mid p_{A^c})\ge\ell_*^{|A|}
\quad\text{almost surely for every }\zeta\in\{\pm1\}^A.
\tag{3}
\]

The same proof applies to every finite-window cooled state with couplings at most \(\beta_c\).

## A conditional Walsh perturbation

For a nonempty finite set \(A\), define the bounded signed density

\[
\Psi_A(p):=
\frac{\chi_A(p)}{2^{|A|}\kappa_A(p_A\mid p_{A^c})},
\qquad
\|\Psi_A\|_\infty\le(2\ell_*)^{-|A|}.
\tag{4}
\]

Disintegration cancels the conditional probability in (4). Uniform Walsh orthogonality on \(A\) then proves, for every finite \(T\),

\[
\boxed{
\mathbb E_\pi\Psi_A=0,\qquad
\mathbb E_\pi[\chi_T\Psi_A]
=\mathbf1_{\{A\subseteq T\}}q_{T\setminus A}^4.}
\tag{5}
\]

For example, the second identity follows by writing its conditional inner sum as
\(2^{-|A|}\sum_{\zeta\in\{\pm1\}^A}\chi_A(\zeta)\chi_{T\cap A}(\zeta)\).
It is one exactly when \(T\cap A=A\), and zero otherwise.

Thus any finite family of nonnegative amplitudes \(\varepsilon_A\) satisfying

\[
\sum_A\varepsilon_A(2\ell_*)^{-|A|}\le\tfrac12
\tag{6}
\]

defines a probability law

\[
\frac{d\nu}{d\pi}=1+\sum_A\varepsilon_A\Psi_A\in[\tfrac12,\tfrac32].
\tag{7}
\]

Its complete Walsh excess is explicit and nonnegative:

\[
\boxed{
\mathbb E_\nu\chi_T-\mathbb E_\pi\chi_T
=\sum_{A\subseteq T}\varepsilon_A q_{T\setminus A}^4\ge0.}
\tag{8}
\]

Unlike a perturbation of a finite-volume uniform density, (4) has a volume-independent bound. It uses finite energy only at the marked sites and leaves the actual outside parity marginal unchanged for each individual perturbation.

## Matching a source tuple

Take one tuple \(\boldsymbol x=(x_1,x_2,x_3,x_4)\) from the original four disjoint source supports and put \(S=\{x_1,x_2,x_3,x_4\}\). Write \(G_{ij}=G_c(x_i,x_j)\). The fixed compact supports have a positive mutual separation. The retained critical pointwise upper bound and Gaussian four-point bound give, uniformly in the original tuple,

\[
G_{ij}\le CR^{-1},\qquad
0\le q_S\le G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}\le CR^{-2}.
\tag{9}
\]

The actual source law for \(q=\sum_i\mathbf1_{x_i}\) has the following two properties. First, \(f_qh_S=f_q\), hence

\[
\mathbb E_{\mu_q}\chi_S=q_S^2.
\tag{10}
\]

Second, for \(A=\{x_i,x_j\}\) and complementary pair \(\{x_k,x_l\}\), direct expansion into the two independent Ising replicas gives

\[
\langle f_qh_A\rangle_{\rm clk}-c_q
=q_S-G_{ij}G_{kl}\ge0.
\]

Together with the exact source parity moment formula, this yields the pair floor

\[
\mathbb E_{\mu_q}\chi_A-G_{ij}^4
\ge\varepsilon_{ij}:=G_{ij}^2(1-G_{ij}^2).
\tag{11}
\]

Use all six nonnegative pair amplitudes \(\varepsilon_{ij}\), and set

\[
\varepsilon_4
:=q_S^2(1-q_S^2)
-\sum_{1\le i<j\le4}\varepsilon_{ij}G_{kl}^4,
\quad\{k,l\}=\{1,2,3,4\}\setminus\{i,j\}.
\tag{12}
\]

This quartet amplitude is nonnegative for every sufficiently large \(R\), uniformly over the tuple. Indeed, GKS gives \(q_S\ge G_{ij}G_{kl}\), so

\[
\begin{aligned}
\sum_{i<j}\varepsilon_{ij}G_{kl}^4
&\le\sum_{i<j}G_{ij}^2G_{kl}^4
\le q_S^2\sum_{i<j}G_{kl}^2,\\
\varepsilon_4
&\ge q_S^2\left[1-q_S^2-\sum_{i<j}G_{ij}^2\right]\ge0.
\end{aligned}
\tag{13}
\]

The last step uses (9). Moreover \(\varepsilon_{ij}\le CR^{-2}\) and \(0\le\varepsilon_4\le CR^{-4}\).

Define the comparison law for this unchanged source tuple by

\[
\frac{d\widetilde\mu_q}{d\pi}
=1+\sum_{i<j}\varepsilon_{ij}\Psi_{\{x_i,x_j\}}
+\varepsilon_4\Psi_S.
\tag{14}
\]

Equations (3), (9), and (13) give the uniform estimate

\[
\left\|\frac{d\widetilde\mu_q}{d\pi}-1\right\|_\infty
\le CR^{-2}.
\tag{15}
\]

It is therefore a strictly positive probability law for all sufficiently large \(R\). Formula (8) proves every Walsh-moment inequality. It also gives the exact matched statements

\[
\boxed{
\begin{aligned}
\mathbb E_{\widetilde\mu_q}\chi_{\{x_i,x_j\}}-G_{ij}^4
&=\varepsilon_{ij},\\
\mathbb E_{\widetilde\mu_q}\chi_S
&=q_S^2,\\
\mathbb E_{\widetilde\mu_q}p_up_v-G_c(u,v)^4
&=0\qquad\text{for every nearest-neighbor edge }uv.
\end{aligned}}
\tag{16}
\]

For the last line, no nearest-neighbor pair contains any of the six source pairs once \(R\) is large, and a pair cannot contain \(S\). Thus every term in (8) vanishes. This applies to every lattice edge, including the entire original thermal collar.

## Original mixture and entropy

Retain the actual source posterior

\[
w_q:=\frac{\omega_R(\boldsymbol x)c_q}{\bar c_R},
\qquad\sum_qw_q=1.
\tag{17}
\]

These are the exact weights in the disintegration \(\mu_R=\sum_qw_q\mu_q\); the original four independent endpoint sums and their profiles have not been altered. Define

\[
\widetilde\nu_R(dq\,dp)=w_q\widetilde\mu_q(dp),\qquad
\rho_R(dq\,dp)=w_q\pi(dp),\qquad
\widetilde\mu_R=\sum_qw_q\widetilde\mu_q.
\tag{18}
\]

The marginal comparison law still has every Walsh excess nonnegative and every nearest-neighbor excess zero. For a source-separated pair \(a,b\), put \(\alpha_{ab}=\sum_{q:\{a,b\}\subseteq S_q}w_q\). Then

\[
\boxed{
\mathbb E_{\widetilde\mu_R}p_ap_b-G_c(a,b)^4
=\alpha_{ab}G_c(a,b)^2[1-G_c(a,b)^2].}
\tag{19}
\]

Thus it exactly attains the lower bound obtained by averaging (11). The original latent quartet anchor is also exact:

\[
\mathbb E_{\widetilde\nu_R}\chi_{S_q}
-\mathbb E_{\rho_R}\chi_{S_q}
=\sum_qw_q q_{S_q}^2(1-q_{S_q}^2).
\tag{20}
\]

At criticality the retained lower bound \(G_c(x,y)\ge cR^{-2}\) for the original tuples and GKS imply that the right side of (20) is at least \(cR^{-8}\). Likewise the six-pair excess, averaged over the latent tuple, is at least \(cR^{-4}\).

If \(r_q=d\widetilde\mu_q/d\pi\), normalization and \(\log r\le r-1\) give

\[
D(\widetilde\mu_q\Vert\pi)
\le\mathbb E_\pi(r_q-1)^2\le CR^{-4}.
\]

Convexity, or the joint disintegration in (18), therefore gives

\[
\boxed{
D(\widetilde\mu_R\Vert\pi)
\le D(\widetilde\nu_R\Vert\rho_R)\le CR^{-4},\qquad
1-CR^{-2}\le\frac{d\widetilde\mu_R}{d\pi}\le1+CR^{-2}.}
\tag{21}
\]

There is also exact preservation of the entire parity marginal outside the source supports. Let \(\mathcal S_R=\bigcup_{i=1}^4\{x\in\mathbb Z^3:f_i(x/R)>0\}\), the finite union of the four original lattice supports, and let \(\mathcal F_{\mathcal S_R^c}\) be the sigma-field generated by all parities outside that union. Every nonempty set \(A\) used in (14) for a tuple of positive source weight lies in \(\mathcal S_R\). Conditional disintegration in (4) gives

\[
\mathbb E_\pi[\Psi_A\mid p_{A^c}]
=2^{-|A|}\sum_{p_A\in\{-1,1\}^A}\chi_A(p_A)=0.
\]

Since \(\mathcal F_{\mathcal S_R^c}\subseteq\sigma(p_{A^c})\), the tower property gives \(\mathbb E_\pi[\Psi_A\mid\mathcal F_{\mathcal S_R^c}]=0\). Applying this to (14) and then averaging with the deterministic posterior weights (17) proves

\[
\boxed{
\mathbb E_{\widetilde\mu_R}H=\mathbb E_\pi H
\quad\text{for every bounded }\mathcal F_{\mathcal S_R^c}\text{-measurable }H,
\qquad
\widetilde\mu_R\big|_{\mathcal F_{\mathcal S_R^c}}
=\pi\big|_{\mathcal F_{\mathcal S_R^c}}.}
\tag{22}
\]

Thus every parity statistic supported in the original source-excluding collar has exactly its vacuum law under this comparison measure. Any vacuum parity-site limit tested only outside the source supports is preserved as well. Such a site limit, even together with the matched source anchors, cannot by itself supply the missing collar transport. Equation (22) concerns the comparison parity marginal; it does not identify its spin marginal with the vacuum or assert this equality for the actual Gram source law. The same cancellation proves (22) at each prescribed cooled baseline.

The four-replica lift with density \(d\widetilde\mu_R/d\pi\) retains the actual vacuum conditional spin law given parity and has the same relative entropy. The construction, identities, and upper bounds above also hold for the prescribed finite-window cooled states: their correlations are bounded above by the critical correlations. The polynomial lower anchors in (20) are asserted at the critical endpoint only.

## Scope

The comparison construction simultaneously preserves the actual critical reference, the actual latent source weights, all nonnegative Walsh excesses, every source-pair lower bound, the exact latent source-quartet moment, bounded likelihood ratios, a stronger entropy estimate than the available source budget, and the vacuum conditional lift. Nevertheless its excess on every physical nearest-neighbor bond is zero.

It follows that those listed data alone cannot imply a positive collar excess, polynomial or otherwise. The comparison law does not satisfy the full Gram-source formula for every moment and is not a counterexample to a theorem about the actual \(\mu_R\). In particular, the actual response comparison in [parity-response-control.md](../work/parity-response-control.md#parity-moment-and-bond-comparison) remains valid for its original source law. A successful transport proof must use additional structure of that source formula, rather than the moment and entropy consequences reproduced here.

The complete written proof passed [independent review](parity-source-transport-review.md#comparison-law), checking the conditional finite-energy estimate, Walsh cancellation, source-pair identity, quartet amplitude, latent mixture, entropy, conditional lift, and cooled scope. The outside-source marginal consequence (22) passed its [scoped addendum review](parity-source-transport-review.md#outside-source-marginal-addendum). The [canonical transport limitation](../work/parity-spatial-response.md#transport-limitation) links this full proof and retains the distinction between the comparison measure and the actual Gram source law.

The proof is analytic. No numerical scan or source retuning was used.
