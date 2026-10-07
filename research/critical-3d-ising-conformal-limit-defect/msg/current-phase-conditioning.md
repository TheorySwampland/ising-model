# Current connectivity changes the conditional disorder phase

Research date: 2026-10-08. This note proves a normalized phase bound for increasing events of Bernoulli-augmented current graphs, then gives an exact uniform-coupling cubic example showing why the actual current-connectivity event cannot simply be substituted into that proof. The example does not refute the proposed normalized fourth-Ursell comparison or the signed energy product bound. No numerical experiment is used.

**Subsequent resolution.** The [general clock comparison](../work/signed-energy-product.md) proves the normalized fourth-Ursell/current-phase bound and the signed energy bound with coefficient one. The augmented-current theorem and obstruction here remain valid; they explain why that particular conditional-FKG transfer was unnecessary and unavailable.

## Current and FK coupling

Let \(G=(V,E)\) be finite, with free boundary, zero field, and finite positive couplings \(J_e\). For an even source set \(A\) for which the source partition sum is nonzero, sample a positive current \(n\) with \(\partial n=A\) and weight

\[
w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!}.
\]

Independently sample Bernoulli variables \(b_e\) with

\[
\mathbb P(b_e=1)=1-e^{-J_e},
\]

and set \(\omega=\operatorname{supp}(n)\cup b\). The augmented graph has the ordinary free FK-Ising law at couplings \(J\), conditioned on

\[
\mathcal E_A=\{\text{each }\omega\text{-component meets }A\text{ evenly}\}.
\tag{1}
\]

Here \(\mathcal E_A\) is an increasing event. The conditional parity \(\xi_e=n_e\bmod2\), given \(\omega\), is uniform on

\[
\{\xi\subseteq\omega:\partial\xi=A\}.
\tag{2}
\]

Both facts follow directly edge by edge. If \(\omega_e=0\), the only possibility has \(n_e=b_e=0\), with weight \(e^{-J_e}\). If \(\omega_e=1\), the total weight of even current values is

\[
(\cosh J_e-1)+(1-e^{-J_e})=\sinh J_e,
\]

and the total weight of odd current values is also \(\sinh J_e\). Thus all allowed parity subsets in (2) have equal weight. Their number is \(2^{|\omega|-|V|+k(\omega)}\) when (1) holds and zero otherwise. Summing parity gives a weight proportional to

\[
2^{k(\omega)}\prod_{e\in\omega}(e^{2J_e}-1)\,
\mathbf1_{\mathcal E_A},
\]

which is the stated FK law. Zero couplings may be omitted or obtained by continuity.

For a sign field \(\eta\), write

\[
\chi_\eta(n)=\prod_e\eta_e^{n_e}.
\]

Let \(\mathcal B_\eta\) be the decreasing event that every cycle in \(\omega\) has positive \(\eta\)-holonomy. Averaging the character over the affine space (2) gives

\[
\mathbb E[\chi_\eta(n)\mid\omega]
=\mathbf1_{\mathcal B_\eta(\omega)}\Psi_A^\eta(\omega),
\tag{3}
\]

where \(\Psi_A^\eta\in\{\pm1\}\) is the compatible source character on a balanced graph. A nontrivial cycle character averages to zero; on a balanced graph it is constant on the affine source space. For \(A=\varnothing\), the character on the right is one, and

\[
\phi_J(\mathcal B_\eta)=\frac{Z_{\eta J}}{Z_J}=:R_\eta>0.
\tag{4}
\]

## Bound for augmented increasing events

Take two independent currents with source sets \(A_1,A_2\), augment them independently as above, and let \(H\) be an increasing event of \((\omega_1,\omega_2)\) with positive probability under the source-conditioned law. Then

\[
\boxed{\quad
\left|\mathbb E[\chi_\eta(n_1+n_2)\mid H]\right|
\le R_\eta^2.
\quad}
\tag{5}
\]

Indeed, before source conditioning the augmented graphs have the product FK law \(\phi_J\otimes\phi_J\). The combined event

\[
\mathcal E_{A_1}(\omega_1)\cap
\mathcal E_{A_2}(\omega_2)\cap H
\]

is increasing. By (3), the absolute conditional phase expectation is bounded by the probability that both augmented graphs are balanced. That is a decreasing event. FKG for the product FK law therefore bounds its conditional probability by its unconditioned probability, which is \(R_\eta^2\) by independence and (4).

In particular, (5) applies when \(A_1\) consists of four terminals, \(A_2=\varnothing\), and \(H\) says that the **augmented union** connects all four terminals. It does not automatically apply when that connectivity is required of \(\operatorname{supp}(n_1+n_2)\) itself.

## Exact uniform-coupling obstruction

Take the boundary six-cycle of a \(2\times1\) coordinate rectangle. Its four corners are the source set \(T\). Its two short sides have one edge each; its two long sides have two edges each. Use a common coupling \(J>0\) on all six edges and put a negative sign on exactly one short-side edge.

Let \(n_1\) have sources \(T\), and let \(n_2\) be sourceless. Condition their augmented graphs on

\[
\omega_1=\text{the full six-cycle},
\qquad \omega_2=\varnothing.
\tag{6}
\]

This event has positive probability. It forces \(n_2=0\). The conditional parity of \(n_1\) is uniform on exactly two subsets:

* \(\xi_{\rm short}\), consisting of the two short sides, has phase \(-1\).
* \(\xi_{\rm long}\), consisting of both long sides, has phase \(+1\).

Thus the phase expectation given (6), before imposing current connectivity, is zero. This is also exactly (3), since the full augmented cycle is frustrated.

Given an augmented-open edge whose current parity is even, its probability of carrying a positive current is

\[
r:=\frac{\cosh J-1}{\sinh J}
=\tanh(J/2)\in(0,1).
\tag{7}
\]

Odd-parity edges are present automatically. Conditional on the augmented graph and the full parity subset, the remaining edge occupations are independent. Let \(\mathcal C_T\) denote connectivity of the four terminals in the actual current union.

For \(\xi_{\rm short}\), the two short sides initially form two components. The four corners become connected precisely when at least one entire long side is present. Each long side requires two independent positive even currents, so

\[
a_{\rm short}:=
\mathbb P(\mathcal C_T\mid\omega_1,\omega_2,\xi_{\rm short})
=2r^2-r^4.
\tag{8}
\]

For \(\xi_{\rm long}\), the two long sides initially form two components. Opening either one-edge short side connects the corners, giving

\[
a_{\rm long}:=
\mathbb P(\mathcal C_T\mid\omega_1,\omega_2,\xi_{\rm long})
=2r-r^2.
\tag{9}
\]

Consequently,

\[
\boxed{\quad
\mathbb E[\chi_\eta(n_1+n_2)
\mid\omega_1,\omega_2,\mathcal C_T]
=\frac{2r-3r^2+r^4}{2r+r^2-r^4}>0.
\quad}
\tag{10}
\]

The numerator is \(r(1-r)^2(r+2)>0\). Thus actual current connectivity changes the phase expectation from zero to a nonzero value on an augmented graph where balancedness is false. It destroys the uniform affine-parity averaging used in (3).

This construction uses uniform magnitude at every coupling \(J>0\), including \(J=\beta_c\). It also occurs as a positive-probability conditioning inside any sufficiently large complete cubic free box: take \(\omega_1\) to consist exactly of the rectangle boundary and close every other augmented edge, including the middle rung of the rectangle; take \(\omega_2\) empty. All exterior current values are then zero, so the calculation is unchanged. No numerical value of \(\beta_c\) is required.

Equation (10) is an obstruction to replacing the conditional phase kernel by the balancedness indicator after imposing \(\mathcal C_T\). It is not a counterexample to the global normalized inequality: conditioning on the exact graphs in (6) is not an increasing FK event, and the proposed comparison must average over all augmented graphs with their correct weights.

## The remaining conditional kernel

The conditional construction also identifies what a valid FK proof would have to control. Given \(\omega_i\), first sample \(\xi_i\) uniformly from its affine source space. Every odd edge is occupied in \(n_i\); every even edge in \(\omega_i\setminus\xi_i\) is occupied independently with probability \(r_e=\tanh(J_e/2)\). Call that additional occupation set \(\zeta_i\).

The conditional kernel for the actual source-connection numerator is therefore

\[
\begin{aligned}
K_\eta(\omega_1,\omega_2)
=\frac1{|\mathcal A_1||\mathcal A_2|}
\sum_{\substack{\xi_1\in\mathcal A_1\\\xi_2\in\mathcal A_2}}
\chi_\eta(\xi_1+\xi_2)
\mathbb P_{\zeta_1,\zeta_2}
\big(\mathcal C_T(\xi_1\cup\zeta_1\cup\xi_2\cup\zeta_2)\big),
\end{aligned}
\tag{11}
\]

where \(\mathcal A_i=\{\xi\subseteq\omega_i:\partial\xi=A_i\}\), with \(A_1=T\), \(A_2=\varnothing\). Addition in the phase is modulo two. This is a Fourier coefficient of the conditional connectivity probability on the two cycle spaces. The six-cycle computation shows it can be nonzero when an augmented graph is frustrated.

The [normalized criterion](energy-four-replica-interface.md), equation (18), concerns the correctly weighted average of (11), divided by the average connectivity probability. It is now proved by the [clock representation](../work/signed-energy-product.md), without simplifying this conditional kernel. Ordinary FKG only supplies (5) when the conditioning depends directly on augmented graphs; equation (10) still prevents the proposed pointwise simplification after conditioning on current connectivity. Dual disorder GKS and ordinary current switching do not by themselves eliminate that obstruction.
