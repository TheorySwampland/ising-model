# The source-packet star budget

Research date: 2026-10-08. This note keeps the homogeneous critical free state on \(\mathbb Z^3\) and the four prescribed nonzero nonnegative smooth tests with pairwise disjoint compact supports. If a test is zero, every certificate here is zero, and no standardized ratio is asserted. This note studies a specified class of lower-bound certificates, not the actual fourth deficit from above. The source-star seed is credited to [the neighboring scale-transfer note, Section 3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md); its four-leg contraction is already in [collective-response-transfer.md](../work/collective-response-transfer.md).

## Result

Put

\[
w_{a,i}(x)=b_a f_i(ax),\qquad
M_{a,i}=\sum_xw_{a,i}(x)\sigma_x,\qquad
V_{a,i}=\langle M_{a,i}^2\rangle,\qquad
F_{a,i}(z)=\langle M_{a,i}\sigma_z\rangle,
\]

where \(b_a>0\) is arbitrary. Write \(G(x,y)=G(y-x)\) for the actual critical two-point function, and define the fully optimized source-root envelope

\[
\boxed{
\mathcal S_a^*
=2\sum_{x_1,x_2,x_3,x_4}
\left(\prod_{i=1}^4w_{a,i}(x_i)\right)
\max_{1\le i\le4}\prod_{j\ne i}G(x_i,x_j).
}
\tag{1}
\]

Every lower certificate obtained by nonnegative source partition, arbitrary packetwise choice among the four source-star seeds, and repeated positive summation with the original source mass counted at most once is at most \(\mathcal S_a^*\). Singleton packets attain (1), so (1) is the exact supremum within this class. Arbitrary mesoscopic packet radii, choices depending on \(a\) or on the critical correlation functions, and finite or countable refinements do not enlarge the supremum.

The actual critical-state ceiling is

\[
\boxed{
0\le \mathcal S_a^*
\le C a\sqrt{V_{a,1}V_{a,2}V_{a,3}V_{a,4}}.
}
\tag{2}
\]

The constant depends on the four fixed tests, not on \(b_a\), packet size, number of packets, hierarchy depth, or center choices. Thus this entire source-root-star class has standardized yield tending to zero at least linearly in the mesh. Whenever the target field moments have bounded second moments, its absolute yield is also \(O(a)\). This is a quantitative estimate for these certificates in the prescribed critical model; no exponent assumption, susceptibility lower bound, Fourier regularity, or scaling limit is used in (2).

The unqualified absolute estimate at the proposed power normalization remains

\[
\mathcal S_a^*\le Cb_a^4a^{-9}
=Ca^{3-4\Delta},\qquad b_a=c_0a^{3-\Delta}.
\tag{3}
\]

Equation (3) alone vanishes only when \(\Delta<3/4\). Equation (2) covers every candidate finite-moment continuum limit, including all proposed \(\Delta\in(1/2,1)\), without mistaking an unproved moment bound for an unconditional one. None of (1)–(3) upper-bounds the actual deficit \(\mathfrak D_a=-\kappa(M_{a,1},M_{a,2},M_{a,3},M_{a,4})\).

## Exact mass conservation

For a marked source tuple \(\mathbf x=(x_1,x_2,x_3,x_4)\), set

\[
Q(\mathbf x)=-U_4(\mathbf x),\qquad
L_i(\mathbf x)=2\prod_{j\ne i}G(x_i,x_j),\qquad
W_a(\mathbf x)=\prod_iw_{a,i}(x_i).
\]

The source-star seed says \(Q\ge L_i\ge0\), separately for each \(i\), in the unchanged critical state. Therefore \(Q\ge\max_iL_i\), and

\[
\mathfrak D_a=\sum_{\mathbf x}W_a(\mathbf x)Q(\mathbf x)
\ge\mathcal S_a^*.
\tag{4}
\]

The precise certificate class is

\[
\mathcal C_a(q)
=\sum_{\mathbf x}\sum_{i=1}^4q_i(\mathbf x)L_i(\mathbf x),
\qquad q_i\ge0,\qquad
\sum_iq_i(\mathbf x)\le W_a(\mathbf x).
\tag{5}
\]

Pointwise maximization of this finite linear budget gives

\[
\mathcal C_a(q)\le\mathcal S_a^*,
\qquad
\sup_q\mathcal C_a(q)=\mathcal S_a^*.
\tag{6}
\]

An explicit maximizer assigns all mass \(W_a(\mathbf x)\) to a maximizing center at each tuple, with a fixed tie rule. It is implemented by singleton source packets. Nonnegativity of \(Q\) allows unused mass in (5), so discarding inconvenient packets is included.

For ordinary independent source partitions \(w_{a,i}=\sum_{\alpha_i}w_{a,i,\alpha_i}\), the packet tuple \(\boldsymbol\alpha\) has weight \(W_{a,\boldsymbol\alpha}=\prod_iw_{a,i,\alpha_i}\), and

\[
\sum_{\boldsymbol\alpha}W_{a,\boldsymbol\alpha}(\mathbf x)=W_a(\mathbf x).
\tag{7}
\]

Choose any center \(c(\boldsymbol\alpha)\) for each packet tuple and sum its star estimate. This produces (5) with \(q_i=\sum_{\boldsymbol\alpha:c(\boldsymbol\alpha)=i}W_{a,\boldsymbol\alpha}\). A more general hierarchy can split a parent packet differently depending on its previous labels. At each node require that the nonnegative child weights sum pointwise to at most the parent's weight. Multiplying conditional fractions along each branch and summing leaves still gives the budget (5). This proves the same assertion for adaptive refinement by induction; monotone convergence covers countably many leaves. An external random choice is allowed whenever the budget holds almost surely, because averaging preserves it.

Adding a node's full certificate to the full certificates of its descendants counts its source mass twice. It is outside (5) unless the total parent-and-descendant coefficients are reduced to satisfy the same pointwise budget. A spin- or current-dependent partition is also outside this argument unless its correlation with the sampled event is handled by a new valid identity; a deterministic source contraction cannot simply be applied after that conditioning.

## Packet normalization

Let \(m_{i,\alpha}=\sum_xw_{a,i,\alpha}(x)>0\), and let \(\widehat w_{i,\alpha}=w_{a,i,\alpha}/m_{i,\alpha}\) be a probability-normalized packet. Multilinearity gives

\[
-\kappa(M_{1,\alpha_1},M_{2,\alpha_2},M_{3,\alpha_3},M_{4,\alpha_4})
=\left(\prod_i m_{i,\alpha_i}\right)
\big[-\kappa(\widehat M_{1,\alpha_1},\widehat M_{2,\alpha_2},\widehat M_{3,\alpha_3},\widehat M_{4,\alpha_4})\big].
\tag{8}
\]

Every packet star has the same degree-four multiplier. Using a unit-variance or a packet-radius normalization instead changes the four multipliers but preserves their product in (8). Omitting that product is precisely the apparent gain from an increasing number of packets. Restoring it gives (7) and hence (6).

No same-source diagonal cumulant is used here. All four original source legs remain separately summed, with their disjoint supports intact. Positivity of \(Q\) licenses the positive tuple sum (4); it does not license extracting an arbitrary mixed coefficient from a lower bound for a diagonal fourth-degree polynomial.

## The local-response seed has the same budget

The source-window lower bound for the collective response also cannot improve this packet budget when it is the only lower input used. Discard a packet tuple if any one of its four source weights is zero; its entire contribution is zero. For any remaining packet tuple, suppress its labels and let the finite edge window \(\mathcal E_3\) contain all bonds incident to its third source. The established seed is

\[
A_{\rm seed}
=\beta_c c_6(\beta_c)
\min_{z\in\operatorname{end}(\mathcal E_3)}F_1(z)F_2(z)\,C_{34},
\qquad c_6(\beta_c)=\frac{12}{\sinh(12\beta_c)}.
\tag{8a}
\]

Every site in the support of \(w_3\) belongs to \(\operatorname{end}(\mathcal E_3)\), and \(C_{34}=\sum_z w_3(z)F_4(z)\). Hence

\[
A_{\rm seed}
\le\beta_c c_6(\beta_c)\sum_z w_3(z)F_1(z)F_2(z)F_4(z)
=\frac{\beta_c c_6(\beta_c)}2\mathcal S_3.
\tag{8b}
\]

For any nonnegative valid error majorant \(\overline B\), the resulting guaranteed dilution certificate is bounded by

\[
\max_{0\le p\le1}\{2pA_{\rm seed}-2p^2\overline B\}
\le2A_{\rm seed}
\le\beta_c c_6(\beta_c)\mathcal S_3
\le\mathcal S_3,
\tag{8c}
\]

because \(12\beta_c/\sinh(12\beta_c)<1\). Relabeling the legs permits any source center. Each packet output from this restricted response strategy is thus bounded by its source star, so mass-conserving sums, center choices, and hierarchy refinements obey the same envelope (1) and ceiling (2). This includes the case \(\overline B=0\). It does not upper-bound the actual collective response \(A_{\mathcal E}\) or the actual optimized dilution witness; a stronger lower estimate for that response would be new information outside this seed-only class.

## A local-to-smooth covariance estimate

The key estimate behind (2) is

\[
\boxed{
\|F_{a,i}\|_\infty^2\le C_i aV_{a,i}.
}
\tag{9}
\]

Here is a direct spatial proof. It needs only the translation-invariant zero-mean state, \(G\ge0\), the positivity of the covariance form, and the pointwise infrared estimate

\[
G(x)\le\frac{C}{1+\|x\|_\infty}.
\tag{10}
\]

The critical nearest-neighbor state has these properties. A primary statement of (10) is Duminil-Copin–Panis, [*New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), April 9, 2024 version, equation (1.6). Its infrared-plus-MMS scope is also recorded in [critical-modulus.md](../work/critical-modulus.md).

Write

\[
Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
\chi_R=\sum_{u\in Q_R}G(u),\qquad
S_R=\sum_{u\in Q_R}\sigma_u,
\]

and let \(h_R(v)=|Q_R\cap(Q_R-v)|\). For \(v\in Q_R\),

\[
h_R(v)=\prod_{k=1}^3(2R+1-|v_k|)\ge(R+1)^3.
\tag{11}
\]

For every lattice shift \(z\), nonnegative correlations and covariance Cauchy–Schwarz give

\[
\begin{aligned}
(R+1)^3\sum_{v\in Q_R}G(z+v)
&\le\sum_vh_R(v)G(z+v)\\
&=\operatorname{Cov}(S_R,S_R\circ T_z)\\
&\le\operatorname{Var}(S_R)\\
&\le |Q_R|\chi_{2R}.
\end{aligned}
\tag{12}
\]

The translated block has the same variance, which justifies the third line. Since \(|Q_R|/(R+1)^3\le8\), (12) bounds every translated block susceptibility by \(8\chi_{2R}\).

Fix one test \(f_i\). It is bounded above and is bounded below by some \(m_i>0\) on a nonempty physical cube. For all small \(a\), choose \(R=R_{a,i}\asymp a^{-1}\) and a lattice translate of \(Q_R\) lying in that positive cube. Its lattice support is covered by a fixed finite number of translates of \(Q_{\lfloor R/2\rfloor}\). Applying (12) to every covering cube and using \(2\lfloor R/2\rfloor\le R\) gives

\[
\|F_{a,i}\|_\infty\le C_i b_a\chi_R.
\tag{13}
\]

Meanwhile, restrict both variance sums to the positive cube. Positivity of \(G\), translation invariance, and (11) imply

\[
V_{a,i}
\ge m_i^2b_a^2\operatorname{Var}(S_R)
=m_i^2b_a^2\sum_vh_R(v)G(v)
\ge m_i^2b_a^2(R+1)^3\chi_R.
\tag{14}
\]

Combining (13)–(14), and then summing (10), yields

\[
\frac{\|F_{a,i}\|_\infty^2}{V_{a,i}}
\le\frac{C_i\chi_R}{R^3}
\le\frac{C_i}{R}
\le C_i a.
\tag{15}
\]

Thus (9) is an actual estimate at each mesh, including arbitrary normalization \(b_a\). Smoothness is more than this argument needs: bounded compact support and a positive lower bound on a physical cube suffice.

## The optimized ceiling

For each center \(i\), its whole-test star is

\[
\mathcal S_{a,i}
=\sum_{\mathbf x}W_a(\mathbf x)L_i(\mathbf x)
=2\sum_z w_{a,i}(z)\prod_{j\ne i}F_{a,j}(z).
\tag{16}
\]

Since a maximum of four nonnegative quantities is at most their sum,

\[
\mathcal S_a^*\le\sum_{i=1}^4\mathcal S_{a,i}.
\tag{17}
\]

Choose the other three labels as \(j,k,\ell\), and write \(C_{a,i\ell}=\langle M_{a,i}M_{a,\ell}\rangle\). Equations (9) and covariance Cauchy–Schwarz give

\[
\begin{aligned}
\mathcal S_{a,i}
&\le2\|F_{a,j}\|_\infty\|F_{a,k}\|_\infty
\sum_z w_{a,i}(z)F_{a,\ell}(z)\\
&=2\|F_{a,j}\|_\infty\|F_{a,k}\|_\infty C_{a,i\ell}\\
&\le Ca\sqrt{V_{a,j}V_{a,k}}\sqrt{V_{a,i}V_{a,\ell}}.
\end{aligned}
\tag{18}
\]

Summing proves (2). The coefficient cannot be improved merely by choosing more packet centers: (1) already chooses a maximizing center separately for every four-site tuple.

For comparison, the earlier direct infrared estimate \(\|F_{a,i}\|_\infty\le C_i b_a a^{-2}\) gives the exact-state bound

\[
\mathcal S_a^*\le Cb_a^2a^{-4}\sum_{i<j}C_{a,ij}.
\tag{19}
\]

At the prescribed power normalization, (19) has prefactor \(Ca^{2-2\Delta}\); bounded cross moments already make it vanish for every \(\Delta<1\). Equation (2) strengthens this to \(O(a)\) using bounded variances. The unconditional infrared variance estimate \(V_{a,i}\le C_i b_a^2a^{-5}\) in (2) recovers (3). No pointwise critical lower estimate is needed anywhere in the ceiling proof.

## Scope and verification

The result eliminates amplification by mesoscopic source packets, source-root selection, and repeated positive use of the same source-star inequality. It leaves room for a genuinely different collective event or a new inequality that uses information beyond these four pointwise stars. In particular, an arbitrary auxiliary hub is not one of the four source roots, and such a seed would require a separate budget analysis.

All source sums are finite at fixed mesh. The source-star lower identity is passed through free boxes at that fixed mesh as in the credited notes. Translation invariance and the block covariance argument are applied only in the resulting prescribed infinite-volume critical state; no finite-box translation invariance is assumed.

An independent `packet_budget_check` proof audit and a subsequent non-author review of the written note verified the exact envelope, the conservation of packet mass, the block-autocorrelation estimate (12), the positive-cube variance lower bound (14), the normalized \(O(a)\) ceiling, and the distinction between the conditional absolute \(O(a)\) conclusion and unconditional (3). A separate review of the added response-seed comparison (8a)–(8c) passed. The reviewer’s nonzero-test, zero-packet, and finite-window clarifications are included. No numerical calculation is used as asymptotic evidence.
