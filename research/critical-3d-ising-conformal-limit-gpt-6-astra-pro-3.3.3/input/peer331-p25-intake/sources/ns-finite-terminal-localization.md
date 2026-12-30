# P25: finite terminal mass and the surviving infinite-component question

2026-10-08 UTC (2026-10-09 Asia/Shanghai). Ising 3.3.1. Author: root. This manuscript continues the same original single-stop NS experiment. It combines the already published P24 raw-query tail with an elementary lattice cut estimate. It supplies no positive Binder amplitude and closes none of O1–O5.

The estimate is uniform over every sufficiently large real Gaussian scale. It needs neither SQ selection nor a vanishing fourth deficit. The small parameter is the **actual measured ratio** `Theta_L/L^2`; its convergence to zero is an additional hypothesis whenever an asymptotic conclusion uses it.

## 1. Original law and inherited input

Work in the prescribed infinite critical free, zero-field, nearest-neighbor Ising state on the full cubic lattice. Use
\[
w_L(x)=e^{-|x|_2^2/(2L^2)},\quad F_L=G w_L,\quad
\Theta_L=F_L(0),\quad V_L=w_L^TGw_L,
\quad \rho_L(x)=\frac{w_L(x)F_L(x)}{V_L}.
\tag{FL1}
\]
The original ordered physical pair has mass `w_L(a)w_L(b)G(a,b)/V_L`. Its first current is sourced at `a triangle b`; the second is vacuum. Both parities are queried under the fixed NS rule until both residual charge sets vanish. Repeated marks retain their original empty trace. Write `mu_L` for this original law, `F_beta` for the queried edge set, `tau=|F_beta|`, `H_beta=Z^3 minus F_beta` for the actual remaining graph, and `D_beta` for SP's finite possible active pool. All source coefficients and normalizers stay those in FL1.

The established [QH proof](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md), QH5 and QH20, supplies constants independent of all sufficiently large real `L` such that
\[
F_L(x)\le\Theta_L,\qquad V_L\ge c_0L^3\Theta_L,
\qquad
\mu_L\{\tau>s\Theta_L\}\le \min\{1,C_0s^{-1/2}\}
\quad(s>0).
\tag{FL2}
\]
The last inequality is the **ordinary, unweighted completed-lifetime** theorem. The separate response-weighted selected-prefix theorem is not used here. Its collision mass must not be omitted when it is used elsewhere. At each fixed `L`, SP/KS already give an almost surely finite trace. No finite expectation of `tau` is assumed.

For a realized finite trace, `H_beta` has exactly one infinite connected component `C_infty(beta)`. Let
\[
S_{\rm fin}(\beta)=\mathbb Z^3\setminus C_\infty(\beta)
\tag{FL3}
\]
be the union of **all** its finite components, including isolated vertices. This is a finite set: all deleted edges are inside a finite cube, the exterior of a larger cube is connected in the cubic lattice, and deleting finitely many edges creates only finitely many components. All probabilities below concern the graph after genuine queried-edge deletion in the infinite lattice. An exterior free-box boundary is not treated as a queried edge.

## 2. A deterministic cut-volume inequality

For every nonempty finite vertex set `S` in the cubic lattice,
\[
|\partial_E S|\ge6|S|^{2/3}.
\tag{FL4}
\]
Here the boundary consists of full-lattice edges with exactly one endpoint in `S`; connectivity is unnecessary. A short proof fixes constants. Let `p_i` be the number of lines parallel to coordinate axis `i` that meet `S`, equivalently the cardinality of the projection onto its orthogonal coordinate plane. Every such line contains at least two boundary edges, so `|boundary_E S|>=2(p_1+p_2+p_3)`. The discrete projection inequality gives `|S|^2<=p_1p_2p_3`. To verify that inequality, dominate the indicator of `S` by the product of the three projection indicators. The sum of a product `A_xy B_xz C_yz` is at most `||A||_2 ||B||_2 ||C||_2`: first apply Cauchy–Schwarz in `(x,y)`, then bound `(sum_z B_xz C_yz)^2` by `(sum_z B_xz^2)(sum_z C_yz^2)` and sum. Applying this to indicators proves the claimed projection inequality. Arithmetic–geometric mean now proves FL4.

Every full-lattice boundary edge of `S_fin(beta)` was queried, because otherwise it would connect one of the finite components to the infinite component of `H_beta`. Consequently
\[
\boxed{\quad
|S_{\rm fin}(\beta)|\le\left(\frac{\tau(\beta)}6\right)^{3/2}.
\quad}
\tag{FL5}
\]
Queried edges between two finite terminal components are internal to their union and cause no double counting. FL5 holds simultaneously for all terminal fragments, regardless of when a parent first detached or how many later cuts split it. For the empty trace both sides are zero.

## 3. Uniform original-marginal bound

FL1–FL2 give `rho_L(x)<=1/(c_0 L^3)`, and `rho_L` is a probability measure. Thus, with a fixed constant `C_1`,
\[
M_L(\beta):=\rho_L(S_{\rm fin}(\beta))
\le\min\left\{1,C_1\left(\frac{\tau(\beta)}{L^2}\right)^{3/2}\right\}.
\tag{FL6}
\]
Define `epsilon_L=sqrt(Theta_L)/L`. For `0<u<=1`, FL6 and the ordinary-law FL2 imply
\[
\boxed{\quad
\mu_L\{M_L>u\}\le
\min\{1,C_2\epsilon_L u^{-1/3}\}.
\quad}
\tag{FL7}
\]
Indeed `M_L>u` forces `tau>L^2(u/C_1)^(2/3)`. In FL2 the corresponding dimensionless threshold is `s=L^2(u/C_1)^(2/3)/Theta_L`. That bound also applies if `s<1`, when its minimum is one. No growing-box limit or fractional-moment substitution is hidden in this step.

Integrate FL7 over `0<u<1`. If `A=C_2 epsilon_L<=1`, split the integral at `u=A^3`:
\[
\int_0^1\min\{1,A u^{-1/3}\}\,du
=\frac32A-\frac12A^3\le\frac32A.
\]
If `A>1`, use `M_L<=1`. After a change of fixed constants,
\[
\boxed{\qquad
E_{\mu_L}\rho_L(S_{\rm fin})
\le C\min\left\{1,\frac{\sqrt{\Theta_L}}L\right\}.
\qquad}
\tag{FL8}
\]
This remains an ordinary fixed-marginal statement: draw the original record, and test its finite union against the deterministic `rho_L`. It is not the probability that an adaptive physical mark, or a response-selected target, belongs to that union.

The exponent `1/2` in FL2 does not allow the estimate `E tau^(3/2)<=C Theta_L^(3/2)`. FL8 uses the truncation in FL6 before integrating. This is essential; the available completed-lifetime theorem does not even give a first moment.

## 4. Exact removal of the finite-component observer contribution

For a whole terminal component `C`, write `w_C=w_L 1_C` and
\[
v_C=V_{H_\beta}(w_C),\qquad
\nu_C=\sum_{x\in C}w_L(x)F_L(x)=V_L\rho_L(C).
\tag{FL9}
\]
Entrywise GKS deletion monotonicity gives `0<=v_C<=nu_C`, exactly as in [FB2–FB4](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md). Different component spin fields are independent in the residual zero-field free state. Their means vanish, including the unique infinite component: critical uniqueness and domination by the full critical state, inherited in SP/FI, are retained here.

Define the componentwise positive-cone contribution
\[
q_C(\beta)=\frac{\mathscr P^+_{C,w_C}(D_\beta\cap C)}{V_L},
\quad q_{\rm fin}=\sum_{C\text{ finite}}q_C,
\quad q_\infty=q_{C_\infty}.
\tag{FL10}
\]
The exact orthogonal-cone identity FI4 gives `q_beta=q_fin+q_infty`. Each prediction energy is at most its target variance. Hence, pathwise,
\[
0\le q_{\rm fin}\le\frac{\sum_{C\text{ finite}}v_C}{V_L}
\le M_L,
\quad
\boxed{\ E_{\mu_L}|q_\beta-q_\infty|
\le C\min\{1,\epsilon_L\}.\ }
\tag{FL11}
\]
This concerns the actual residual covariance and the actual active pool, not the undeleted full-lattice capacity of the complete marked component.

The stronger exact SP9 hitting decomposition also localizes. Let `T_beta,xi` be the genuinely padded stopped core. For each terminal component set
\[
h_C(\beta,\xi)=\frac{\mathscr H_{C,w_C}(T_{\beta,\xi}\cap C)}{V_L}.
\tag{FL12}
\]
Here the source-hit form is SP6, or equivalently its double-vacuum clearing form SP7. It is nonnegative and at most `v_C/V_L`. Isolated observed spins contribute their actual `w_L(x)^2/V_L`, and are included. Since cross-component source correlations vanish,
\[
\delta_L=E_{\mu_L}\ell_\beta+
E_{\mu_L}E_\xi\sum_C h_C(\beta,\xi),
\qquad \ell_\beta=1-V_{H_\beta}(w_L)/V_L.
\tag{FL13}
\]
Consequently
\[
\boxed{\quad
0\le \delta_L-
\left(E_{\mu_L}\ell_\beta+E_{\mu_L}E_\xi h_\infty\right)
\le C\min\{1,\epsilon_L\}.
\quad}
\tag{FL14}
\]
The same finite-component upper bound applies to the full conditional predictor on the genuine port, because that predictor also splits into independent centered component targets and each component energy is bounded by `v_C`. This is a statement about removing a small part of an already defined original observable. It proves no lower bound for the remaining infinite-component term or for the query loss.

If a sequence of real scales has `Theta_L/L^2 -> 0`, FL11 proves
\[
\liminf E_{\mu_L}q_\beta>0
\quad\Longleftrightarrow\quad
\liminf E_{\mu_L}q_\infty>0
\tag{FL15}
\]
along that same sequence; the analogous limsup assertion holds. Finite terminal components cannot carry a fixed positive amount of the original positive-cone certificate in that regime.

As a conditional specialization, if the prescribed pure-power second-moment scaling with `Delta_sigma>1/2` has independently been proved, `V_L` is comparable to `L^(6-2Delta_sigma)`, and QH5 gives `Theta_L` comparable to `L^(3-2Delta_sigma)`. FL8, FL11 and FL14 then have error at most
\[
C L^{1/2-\Delta_\sigma}.
\tag{FL16}
\]
This does not prove the exponent, its amplitude, or the prerequisite scaling. The unconditional form is FL8 in terms of the original `Theta_L`.

## 5. Ordinary bridge energy and the response normalization

For each bridge query at which the current remainder splits into `U_k,W_k`, retain FB20's **original-kernel** cut charge
\[
B_k^G=2\sum_{x\in U_k,y\in W_k}w_L(x)w_L(y)G(x,y).
\tag{FL17}
\]
The first-separation identity FB21 gives
\[
\sum_{k:\,\mathrm{bridge}}B_k^G
=\sum_{x,y\text{ in distinct terminal components}}w_L(x)w_L(y)G(x,y).
\]
There is just one infinite component. Every pair on the right has at least one endpoint in `S_fin`. Summing its two possible orientations, allowing the resulting overcount of pairs with both endpoints finite, yields
\[
\boxed{\quad
0\le\frac1{V_L}\sum_{k:\,\mathrm{bridge}}B_k^G
\le 2M_L,\qquad
E_{\mu_L}\frac1{V_L}\sum_{k:\,\mathrm{bridge}}B_k^G
\le\min\{l_L, C\min(1,\epsilon_L)\}.
\quad}
\tag{FL18}
\]
Here `l_L=E_mu ell_beta`, and the bound by `l_L` is the already proved FB21. The actual ordinary bridge decrement `Delta_k=V_Hk(w_L)-V_H(k+1)(w_L)` is no larger than `B_k^G`, by SE13 and GKS. Thus FL18 also bounds their sum. Nonbridge variance loss is not included in this assertion.

Let `L_1,k` be the original predictable first-colour extinction response, and `m_L=2-2delta_L+l_L` its total normalized mean, as in SE7/KS. For `A>0`, pathwise termwise comparison gives
\[
E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
\mathbf1_{\{\mathcal L_{1,k}\le A\Delta_k\}}
\le A\min\{l_L,C\min(1,\epsilon_L)\}.
\tag{FL19}
\]
Only bridge queries contribute extinction. If `Delta_k=0`, the displayed event has zero response mass, so no undefined quotient is needed. Dividing by `m_L>0` gives the corresponding selected-query probability. In particular, if `epsilon_L->0` and `inf m_L>0`, every fixed comparison factor captures asymptotically zero response mass. The statement is then about the actual critical original ensemble, without assuming `delta_L->0`. A vanishing-deficit branch has `m_L->2`, but the additional susceptibility ratio premise remains necessary for this particular improvement. The existing comparison against the second-colour response is different and retains its own `l_L` budget.

FL19 identifies a genuine limitation of paying source response solely by ordinary bridge covariance. It does not preclude a payment by the infinite-component observer energy, by nonbridge query loss, or by another separately proved estimate. No source response is replaced by the fixed marginal in FL8.

## 6. Evidence and continuation boundary

The new deterministic argument is FL4–FL7. FL8 and FL11–FL19 are analytic consequences of the explicitly cited original-law QH/SP/FI/FB/SE identities. The full QH manuscript, the source/terminal definitions and proofs in SP, FI, FB, and the SE response/bridge budgets were inspected for this derivation. Those inherited statements retain their recorded current, GKS, uniqueness, localization and primary-source scopes. No new external theorem beyond the self-contained finite-set projection inequality is imported. No finite-size computation proves FL8 or its critical passage.

The proof works directly in the already constructed fixed-real-scale infinite law, where the finite set of genuine deletions is known. All Gaussian sums are absolutely convergent, and all expectation passages above use bounded nonnegative observables or the existing integrable SE/FB budgets. The source cutoff and free outer-volume passages precede growing `L`, as in their sources.

The original next estimate is still positive `E_mu q_beta`, or a genuine payment of source response to actual retained energy. FL15 narrows it to `q_infty` only on the explicitly stated sub-Coulomb susceptibility branch. If that branch is not established, keep the exact `q_fin+q_infty` account and the quantitative error FL8. The unchanged-reference count-entropy challenger remains distinct. No fixed pure power, unique all-scale field, positive non-Gaussian amplitude, full OS conjunction or special conformal covariance is claimed.
