# Mutual plane likelihood moments for a symmetric sparse source

Research date: 2026-10-08. This note proves both directions of finite-order Rényi control for actual complete-plane laws under infinitely many reflected sparse physical rung changes, including unit-strength changes. The new step is a quadratic likelihood estimate for one reflected pair, followed by a telescoping estimate that retains the physical coupling profile at every stage. Repeating the construction from the final reflected background supplies the inverse density.

The conclusion strengthens the one-way sparse-source absolute continuity in [sparse-shape-localization.md](sparse-shape-localization.md) and does not require a quantitative boundary-magnetization decay rate. It then transports every fixed absolute moment of the normalized finite-source susceptibility to these actual full-strength sparse-profile laws. The later [polynomial sparse transport theorem](polynomial-sparse-plane-transport.md) obtains weaker likelihood integrability under weaker spacing: its stated near-linear reflected profiles give mutual absolute continuity and probability transport, while polynomial heights \(a_j=D\lceil j^s\rceil\) give both entropy bounds for \(s>3/2\) and each fixed susceptibility moment of order \(r\ge1\) for \(s>r+1\). That transport uses Hellinger tails without a likelihood power-moment bound. The stronger Rényi conclusions here retain their stated spacing hypotheses. The fixed-strength homogeneous row endpoint remains open.

## Physical profile and statement

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\), and let
\[
e_z=\{(0,0,z),(1,0,z)\},\qquad
X_z=\sigma_{(0,0,z)}\sigma_{(1,0,z)}.
\tag{1}
\]
Let \(\kappa^0\) be any deterministic zero-field nearest-neighbor coupling field satisfying \(|\kappa^0_e|\le\beta\) and invariant under reflection \(z\mapsto-z\). Choose distinct increasing positive integer heights \(a_j\), and increments \(\delta_j\), such that replacing the coupling on both \(e_{a_j}\) and \(e_{-a_j}\) by \(\kappa^0_{e_{a_j}}+\delta_j\) stays in \([-\beta,\beta]\). Thus \(|\delta_j|\le2\beta\). Let \(\kappa^\infty\) be the resulting infinite coupling profile.

The canonical signed-state theorem supplies both actual Gibbs laws. Observe every physical spin in the plane:
\[
\mathscr P=\sigma\{\sigma_{x,y,0}:(x,y)\in\mathbb Z^2\},\qquad
P=\mu_{\kappa^0}|_{\mathscr P},\qquad
Q=\mu_{\kappa^\infty}|_{\mathscr P}.
\tag{2}
\]
No orientation or parity quotient is taken. Define
\[
c=8\beta,\qquad b_c=e^c-1,\qquad
L=2\beta^2K^2,\qquad C_0=4e^{c+L}L,
\]
\[
S_p(\mathbf a)=
\sum_{j\ge1}
e^{c(1-1/p)(j-1)}a_j^{-2/p},
\qquad 2\le p<\infty.
\tag{3}
\]

**Theorem.** If \(S_p(\mathbf a)<\infty\) for some \(p\ge2\), then \(P\) and \(Q\) are mutually absolutely continuous, and
\[
\boxed{\quad
\left\|\frac{dQ}{dP}-1\right\|_{L^p(P)},\qquad
\left\|\frac{dP}{dQ}-1\right\|_{L^p(Q)}
\le C_0^{1/p}b_c^{\,1-2/p}S_p(\mathbf a).
\quad}
\tag{4}
\]
In particular, the second norm is an inverse-density moment in its correct defining measure \(Q\). No density between the complete Gibbs laws is asserted.

A convenient geometry is
\[
a_j=D\ell_j,\qquad
D\in\mathbb Z_{\ge1},\qquad
\ell_j=\lceil e^{j^2}\rceil,\qquad j\ge1.
\tag{5}
\]
Set
\[
\Xi_p=\sum_{j\ge1}
e^{c(1-1/p)(j-1)}\ell_j^{-2/p},
\qquad
B_p=C_0b_c^{\,p-2}\Xi_p^p.
\tag{6}
\]
The negative quadratic exponent makes \(\Xi_p<\infty\) for every finite \(p\ge2\). All constants depend only on the model and the indicated moment order, not on the admissible reflected background, amplitudes, number of changed pairs, or \(D\). Equation (4) yields
\[
\boxed{\quad
P\left|\frac{dQ}{dP}-1\right|^p,\qquad
Q\left|\frac{dP}{dQ}-1\right|^p
\le\frac{B_p}{D^2},
\qquad 2\le p<\infty.
\quad}
\tag{7}
\]
The same bounds hold for every finite truncation of the source profile.

## One reflected physical pair

First change only the couplings at \(e_a,e_{-a}\), with an admissible common increment \(\delta\), in any reflected critically dominated background. Work in a symmetric finite free box containing the pair. Let \(\mu\) be its baseline law and let \(P_{\rm fin}\) observe its entire central plane. Define
\[
F_+=e^{\delta X_a},\qquad
F_-=e^{\delta X_{-a}},\qquad
m_+=\mu F_+,\qquad
u=\frac{\mu(F_+\mid\mathscr P_{\rm fin})}{m_+}.
\tag{8}
\]
Reflection gives \(\mu F_-=\mu F_+\). Nearest-neighbor separation and reflection make the two source factors conditionally independent with identical conditional means given the full plane. Hence
\[
P_{\rm fin}u=1,\qquad
Z:=P_{\rm fin}u^2
=\frac{\mu(F_+F_-)}{(\mu F_+)^2}\ge1,\qquad
r:=\frac{dP_{\rm fin}^{\,\rm new}}{dP_{\rm fin}}
=\frac{u^2}{Z}.
\tag{9}
\]

Interpolate the two source factors with independent parameters \(s,t\in[0,1]\). Every physical coupling in this rectangle stays critically dominated, even if \(\delta<0\); only the baseline and opposite endpoint need be reflected. The mixed logarithmic derivative is
\(\delta^2\operatorname{Cov}_{s,t}(X_a,X_{-a})\).
The [signed energy product theorem](signed-energy-product.md) and the critical infrared bound give
\[
\left|\operatorname{Cov}_{s,t}(X_a,X_{-a})\right|
\le\frac{2K^2}{(2a)^2}.
\]
Integrating this actual covariance over the parameter square and using (9) proves
\[
0\le\log Z\le\frac{\delta^2K^2}{2a^2}
\le\frac{L}{a^2}.
\tag{10}
\]
The lower bound comes from conditional reflection and Cauchy--Schwarz, not from a sign assertion for every intervening energy covariance.

The one-half bounded source gives
\(e^{-2|\delta|}\le u\le e^{2|\delta|}\).
For a random variable in this interval, the function \(x\mapsto x^2\) is \(2e^{2|\delta|}\)-Lipschitz. The independent-copy variance identity therefore gives
\[
\begin{aligned}
\chi^2(P_{\rm fin}^{\,\rm new}\Vert P_{\rm fin})
&=\frac{\operatorname{Var}(u^2)}{Z^2}\\
&\le4e^{4|\delta|}\operatorname{Var}(u)
\le4e^c(e^{L/a^2}-1)
\le\frac{C_0}{a^2}.
\end{aligned}
\tag{11}
\]
In the last step \(a\ge1\) and \(e^x-1\le xe^x\) were used. Separately, the complete paired source \(\delta(X_a+X_{-a})\) has oscillation at most \(4|\delta|\le c\). Its normalized full density, and its conditional expectation on the plane, obey
\[
e^{-c}\le r\le e^c.
\tag{12}
\]

Only the estimates (11)--(12), not the factorization (9), are needed in the canonical state. For a fixed finite set of observed plane spins, restriction contracts the second moment of the density. Local canonical convergence passes its finitely many probabilities; finite energy keeps the baseline atom probabilities positive. Exhausting the plane passes the second moments by the conditional-expectation martingale theorem. The finite source is bounded, so the canonical endpoint density and its inverse are bounded and well defined. Thus (11)--(12) hold for the actual complete-plane laws in every admissible reflected background. No infinite-plane conditional independence is assumed.

## Forward likelihood increments

Let \(\kappa^{(n)}\) change the first \(n\) reflected pairs, leaving all other couplings equal to \(\kappa^0\), and write
\[
P_n=\mu_{\kappa^{(n)}}|_{\mathscr P},\qquad
R_n=\frac{dP_n}{dP},\qquad R_0=1,\qquad
r_n=\frac{dP_n}{dP_{n-1}}.
\tag{13}
\]
All these finite-source plane laws are equivalent. Their actual density chain rule gives \(R_n=R_{n-1}r_n\). Every intermediate background remains reflected and critically dominated, so the one-pair estimates imply
\[
e^{-c(n-1)}\le R_{n-1}\le e^{c(n-1)},\qquad
|r_n-1|\le b_c,\qquad
P_{n-1}(r_n-1)^2\le\frac{C_0}{a_n^2}.
\tag{14}
\]
The cumulative range bound can also be read directly from the oscillation of the finite full source.

For each real \(p\ge2\), change measure to the actual preceding plane law:
\[
\begin{aligned}
\|R_n-R_{n-1}\|_{L^p(P)}^p
&=P_{n-1}\!\left[R_{n-1}^{p-1}|r_n-1|^p\right]\\
&\le e^{c(p-1)(n-1)}b_c^{\,p-2}
P_{n-1}(r_n-1)^2\\
&\le
\frac{C_0b_c^{\,p-2}e^{c(p-1)(n-1)}}{a_n^2}.
\end{aligned}
\tag{15}
\]
In particular, no local increment is silently averaged under the final changed law. Minkowski gives the quantitative Cauchy estimate
\[
\|R_m-R_n\|_{L^p(P)}
\le C_0^{1/p}b_c^{\,1-2/p}
\sum_{j=n+1}^{m}
e^{c(1-1/p)(j-1)}a_j^{-2/p}.
\tag{16}
\]

If \(S_p<\infty\), the densities converge in \(L^p(P)\), hence in \(L^1(P)\), to a nonnegative \(R\) with \(PR=1\). The actual deterministic fields \(\kappa^{(n)}\) stabilize locally to \(\kappa^\infty\). The established [canonical local stability](thermodynamic-limit.md) identifies every finite-spin marginal limit with \(\mu_{\kappa^\infty}\). The \(L^1(P)\) limit therefore satisfies
\[
Q=R\,P,\qquad
\|R-1\|_{L^p(P)}
\le C_0^{1/p}b_c^{\,1-2/p}S_p.
\tag{17}
\]

## Reverse likelihood and the full state

For the reverse direction, start from the actual final Gibbs state \(\mu_{\kappa^\infty}\). Restore the first \(n\) reflected pairs to their original couplings and retain the final profile on all remaining pairs. These backgrounds are again reflected and critically dominated. Each step is a bounded physical pair change, with the same height and the increment \(-\delta_j\). Equations (11)--(16) therefore apply with \(Q\) as the fixed reference law.

The reverse coupling fields stabilize locally to \(\kappa^0\). Their likelihoods converge in \(L^p(Q)\) to a mean-one density identifying \(P\). This proves
\[
P\ll Q,\qquad Q\ll P,\qquad
\left\|\frac{dP}{dQ}-1\right\|_{L^p(Q)}
\le C_0^{1/p}b_c^{\,1-2/p}S_p.
\tag{18}
\]
The reverse finite truncations are not asserted to be the inverses of the forward finite truncations: their reference background is different. Their limiting density is the inverse of \(R\) after both actual limiting measures have been identified.

This argument uses the physical spatial estimate in each of the infinitely many reflected intermediate backgrounds. It is not a deduction from matching scalar moments alone. In the straight defect example, change every selected pair of rungs from \(-\beta\) to \(+\beta\). Then \(\sum_z|\kappa^\infty_{e_z}-\kappa^0_{e_z}|^2=\infty\), so the accepted [line-coupling criterion](line-coupling-equivalence.md) makes the two complete-configuration Gibbs laws mutually singular. Equations (17)--(18) concern only their complete-plane restrictions and do not contradict that singularity.

## Both entropy directions

For the geometry (5), equations (16)--(18) give (7), first at every finite truncation and then at the actual infinite profile. In particular
\[
\boxed{\quad
D_2(Q\Vert P),\qquad D_2(P\Vert Q)
\le\log\left(1+\frac{B_2}{D^2}\right).
\quad}
\tag{19}
\]
The same upper bound holds for both relative entropies, by the usual order monotonicity or Jensen under the new law.

For completeness, higher orders follow with explicit constants from the centered moments, rather than an assertion that mutual absolute continuity alone supplies them. For \(\alpha>2\) and \(x\ge-1\), Taylor's integral formula and
\((1+y)^r\le2^{(r-1)_+}(1+y^r)\), \(y\ge0\), give
\[
(1+x)^\alpha-1-\alpha x
\le C_\alpha(x^2+|x|^\alpha),\qquad
C_\alpha=\frac{\alpha(\alpha-1)}2
\,2^{(\alpha-3)_+}.
\tag{20}
\]
For negative \(x\), the same bound follows because the second derivative on \([0,1]\) is at most \(\alpha(\alpha-1)\). Apply (20) to \(R-1\), use \(P(R-1)=0\), and repeat under \(Q\) for the inverse density. Hence
\[
\boxed{\quad
D_\alpha(Q\Vert P),\qquad D_\alpha(P\Vert Q)
\le
\frac1{\alpha-1}\log\left[
1+\frac{C_\alpha(B_2+B_\alpha)}{D^2}
\right],
\qquad \alpha>2.
\quad}
\tag{21}
\]
For \(1<\alpha\le2\), equation (19) already bounds both directions. Thus every fixed finite positive likelihood and inverse-likelihood moment exists, and every fixed finite Rényi order above one has cost \(O_{\beta,K,\alpha}(D^{-2})\). The lower positive orders follow by Hölder. These statements include literal unit-strength changes at infinitely many pairs.

A less sparse geometry suffices for a specified moment order. If
\[
a_j=Dq^j,\qquad q\in\mathbb Z_{\ge2},
\]
then
\[
S_p(\mathbf a)=
\frac{D^{-2/p}q^{-2/p}}
{1-e^{c(1-1/p)}q^{-2/p}},
\qquad
\log q>4\beta(p-1).
\tag{22}
\]
In particular, \(q>e^{4\beta}\) proves both \(L^2\) density directions and both relative-entropy bounds \(O_{\beta,K,q}(D^{-2})\). For larger prescribed orders, use (22) at those orders. No claim is made that this sufficient geometric threshold is necessary.

## Actual fixed-strength susceptibility transport

Fix a reflected critically dominated baseline \(\kappa^0\) and a sparse alternative satisfying (5), with any admissible increments \(\delta_j\), including unit-strength flips. Both coupling fields may now be kept fixed as \(N\to\infty\). For an integer \(N\ge1\), in the defining baseline, let
\[
B_N=2\beta\sum_{z=-N}^{N}X_z,\qquad
U_N^0=\operatorname{Var}_{\mu_{\kappa^0}}(B_N\mid\mathscr P),
\qquad
V_N^0=\operatorname{Var}_{\mu_{\kappa^0}}B_N.
\tag{23}
\]
The source \(B_N\) is finite at every \(N\). No conditional variance of an infinite homogeneous source is defined.

The [higher-moment plane theorem](plane-susceptibility-higher-moment.md) applies to every original reflected critically dominated background. Together with the physical lower variance \(V_N^0\ge2\beta^2\operatorname{sech}^2(6\beta)(2N+1)\), it gives
\[
\left\|\frac{U_N^0}{V_N^0}-1\right\|_{L^p(P)}
\le A_{\beta,K}p^2N^{-1/p}[1+\log(2N)]^{3/p},
\qquad p\ge2.
\tag{24}
\]
The constant in (24) does not depend on the reflected profile. Hölder with the actual density \(dQ/dP\), (19), and \(p=2r\) therefore proves
\[
\boxed{\quad
Q\left|\frac{U_N^0}{V_N^0}-1\right|^r
\le C_{\beta,K,r}
\left(1+\frac{B_2}{D^2}\right)^{1/2}
N^{-1/2}[1+\log(2N)]^{3/2},
\qquad r\ge1.
\quad}
\tag{25}
\]
This is the \(r\)-th absolute moment. Its \(L^r(Q)\) norm is the \(r\)-th root of the right side, so the norm rate has power \(N^{-1/(2r)}\). In particular
\[
\frac{U_N^0}{V_N^0}\longrightarrow1
\quad\hbox{in every fixed }L^r(Q),\qquad 1\le r<\infty.
\tag{26}
\]
The susceptibility remains computed in \(\mu_{\kappa^0}\), while the expectation is under the actual opposite sparse-profile law \(Q\).

The reverse statement is equally physical. Define \(U_N^\infty,V_N^\infty\) using the fixed final background \(\mu_{\kappa^\infty}\). Its reflected critically dominated character permits the same matching higher-moment theorem. The inverse density from (18)--(19) then gives (25)--(26) with the roles of the two profiles exchanged. The constants are uniform in the admissible increments, with no requirement that their amplitude difference shrink as \(N\) grows. The geometric condition \(q>e^{4\beta}\) in (22) already suffices for both transport directions for every fixed \(r\), because the transport itself uses only the second density moment; the higher susceptibility moments come from the matching-law theorem.

## Scope and review status

This is a quantitative actual-plane result for sparse reflected physical source profiles. Its reverse density is obtained by a new application of the same spatial pair estimate in the final background, not by formally inverting a limiting forward density. The proof preserves complete physical observations and uses finite-box half-space independence only before the canonical limit.

The summability condition (3) is sufficient and deliberately stronger than the quadratic-form condition in the earlier one-way sparse-source theorem. The inverse moments and both relative-entropy directions are the new conclusions. No assertion is made that divergence of (3) implies singularity of the plane laws. The full homogeneous row change, a dense infinite mask, and a general nonsymmetric two-sided profile are not covered. In particular, the fixed-strength homogeneous endpoint and its logarithmic entropy target remain open.

The new derivation consists of the one-pair quadratic likelihood bound, its actual-profile likelihood telescope, the reverse construction, and their fixed-strength transport consequence. The signed energy comparison, canonical local stability, complete-configuration line-coupling criterion, and matching higher-moment theorem are used at their accepted interfaces. The [independent actual-file review](../msg/symmetric-sparse-plane-renyi-review.md) and [second technical review](../msg/symmetric-sparse-plane-renyi-second-review.md) both pass all 26 equations. The primary reviewer did not participate in proof development; the second review discloses its earlier mechanism checks. This canonical note preserves the [reviewed message source](../msg/symmetric-sparse-plane-renyi.md), including its complete proof and all 26 equation numbers.
