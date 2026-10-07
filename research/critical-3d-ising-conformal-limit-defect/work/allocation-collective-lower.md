# Collective allocation lower bound at critical scale

Research date: 2026-10-08. The result below replaces a single allocation reveal by a controlled growing block. It applies to the actual critical free bulk state and retains four independently summed smooth source legs. It improves the polynomial bound supplied by one arbitrary pivot, but does not prove a nonzero limiting fourth cumulant.

The estimate controls the full allocation conditional-covariance certificate. It does not establish a corresponding lower bound for the smaller retained two-neighbor FK certificate \(\mathcal I\) in [smooth-bulk-allocation.md](smooth-bulk-allocation.md).

## Finite block theorem

Let \(\mu\) be any finite free zero-field Ising ferromagnet, and let \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\). Choose a finite pivot set \(B\) disjoint from the source support. Write

\[
G(u,v)=\mu(\sigma_u\sigma_v),\quad g_z=\mu(M\sigma_z),\quad
s_B=\max_{u\in B}\sum_{v\in B\setminus\{u\}}G(u,v),\quad
\eta_B=\sum_{\{u,v\}\subset B}G(u,v)^2.
\tag{1}
\]

**Theorem.** If \(s_B\le1/2\) and \(\eta_B\le1/64\), then

\[
\boxed{-\kappa_4(M)\ge\sum_{z\in B}g_z^4.}
\tag{2}
\]

Although the same profile occurs four times, \(\kappa_4(M)\) is the full fourfold source sum. No source leg is replaced by a microscopic spin or bond. The pivots are auxiliary observations outside the source support.

There is a more explicit inequality. Set

\[
e=(1-2\eta_B)^{-1/2}-1,\qquad
\Psi(x)=\frac{1+31x+55x^2+9x^3}{(1-x)^5}.
\]
Whenever \(0\le\eta_B<1/2\), \(e<1\), and \(2\eta_Bs_B^2<1\),

\[
-\kappa_4(M)\ge
2\left[
\frac{\sum_zg_z^4}{1+e}
-\frac{8\eta_B(\max_zg_z)^4\Psi(2\eta_Bs_B^2)}{1-e}
\right].
\tag{3}
\]

Thus the block amplification retains an explicit error from the even conditional information; it does not assume a positive residual after linear regression.

## Exact conditional covariance

Take two independent copies \(\sigma,\tau\) of the same finite model, set \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), and let \(\mathcal A=\{s\ne0\}\). Classical allocation FKG applies. Its conditional second moments

\[
F=\mathbb E[s(w)^2\mid\mathcal A],\qquad
H=-\mathbb E[d(w)^2\mid\mathcal A]
\]

are increasing. Independence of the copies gives
\(\operatorname{Cov}(F,H)=-\kappa_4(M)/8\).
Fixing the allocation on \(B\) preserves FKG, so total covariance gives

\[
-\kappa_4(M)/8
\ge\operatorname{Cov}(\mathbb E[F\mid\xi_B],
                     \mathbb E[H\mid\xi_B]),\qquad
\xi_z=\sigma_z\tau_z.
\tag{4}
\]

This conditioning is on the entire block, not a sum of unconditional single-site regressions.

For \(S\subset B\), write
\(q_S=\mu(\sigma_S)\),
\(h_S=\mu(M\sigma_S)\),
\(T_S=\operatorname{Cov}_\mu(M^2,\sigma_S)\), and
\(\xi_S=\prod_{z\in S}\xi_z\).
Relative to the uniform law \(\nu\) on \(\{\pm1\}^B\), the overlap density and two relevant numerators are

\[
P(\xi)=\sum_{|S|\ {\rm even}}q_S^2\xi_S,\quad
A(\xi)=\sum_{|S|\ {\rm odd}}h_S^2\xi_S,\quad
E(\xi)=\sum_{\substack{|S|\ {\rm even}\\S\ne\varnothing}}q_ST_S\xi_S.
\tag{5}
\]

These follow by taking Walsh coefficients under the independent replicas. With \(C=\mu(M^2)\), the conditional means satisfy

\[
\mathbb E[F\mid\xi_B]-C/2=\frac{A+E}{2P},\qquad
\mathbb E[H\mid\xi_B]+C/2=\frac{A-E}{2P}.
\]

Consequently (4) gives the exact lower representation

\[
\boxed{-\kappa_4(M)\ge
2\,\mathbb E_\nu\frac{A^2-E^2}{P}.}
\tag{6}
\]

The subtracted \(E^2\) term is essential.

## Bounds for the block

Let \(W(S)\) be the Wick pairing sum formed from \(G\) on the distinct labels in an even set \(S\). The positive-current source-pair recursion gives \(q_S\le W(S)\). Applied first to the two source spins in \(M^2\), it also gives

\[
0\le T_S\le
\sum_{\substack{u,v\in S\\u\ne v}}g_ug_v\,W(S\setminus\{u,v\}).
\tag{7}
\]

To check the subtraction: for distinct source sites \(x,y\) outside \(S\), the first recursion retains the exact term \(G(x,y)\mu(\sigma_S)\), which cancels in the covariance. Pair the remaining \(y\) with a second member of \(S\), then bound the residual moment by its Wick sum. Terms \(x=y\) contribute zero. Nonnegative source weights permit summation. Thus (7) does not subtract two separate loose Wick upper bounds.

The Gaussian inequality and recursion are classical; [Lis, arXiv:2009.12131v2, §6, Proposition 20](https://arxiv.org/pdf/2009.12131) provides a primary finite-graph proof by switching. The allocation mechanism is [Lebowitz, “GHS and other Inequalities,” §2](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). The specific block estimate is proved here, without a novelty claim.

For \(|S|=2k\), Cauchy–Schwarz over pairings, followed by summing matchings, gives

\[
\sum_{|S|=2k}q_S^2
\le(2k-1)!!\sum_{\substack{\text{matchings}\\|\pi|=k}}
\prod_{\{u,v\}\in\pi}G(u,v)^2
\le {2k\choose k}(\eta_B/2)^k.
\tag{8}
\]

Therefore \(|P-1|\le e\). Also the row bound gives \(W(S)\le s_B^{|S|/2}\), by exposing the partner of one fixed label and inducting. From (7),

\[
T_S\le 2k(2k-1)(\max_zg_z)^2s_B^{k-1}.
\tag{9}
\]

Parseval and (8)–(9) imply

\[
\mathbb E_\nu A^2\ge\sum_zg_z^4,\qquad
\mathbb E_\nu E^2
\le8\eta_B(\max_zg_z)^4\Psi(2\eta_Bs_B^2).
\tag{10}
\]

For the last calculation, use \({2k\choose k}\le4^k\) and
\(\sum_{k\ge1}k^2(2k-1)^2x^{k-1}=\Psi(x)\).
Since \(A^2,E^2\ge0\) pointwise, (6) and \(1-e\le P\le1+e\) prove (3).

Under (2)'s hypotheses, \(e\le1/32\), \(2\eta_Bs_B^2\le1/128\), and \(\Psi(1/128)<2\). The right side of (3) is at least

\[
2\left(\frac{32}{33}-\frac8{31}\right)\sum_zg_z^4
=\frac{1456}{1023}\sum_zg_z^4
\ge\sum_zg_z^4.
\]

This proves (2), including every correction from the block conditioning.

## A critical block of order \(N\)

Use the proved pointwise infrared/MMS bound
\(G_c(x)\le K_{\rm IR}/(1\vee\|x\|_\infty)\).
In a cube of side \(N\), take a regular \(L\times L\times L\) grid with spacing
\(\ell=\lfloor N/L\rfloor\), and put \(m=L^3\).
For \(N/L\ge2\), shell counting gives

\[
s_B\le52K_{\rm IR}\frac mN,\qquad
\eta_B\le52K_{\rm IR}^2\left(\frac mN\right)^2.
\tag{11}
\]

Indeed the sup-norm shell of radius \(r\) has at most \(26r^2\) sites; summing \(1/(\ell r)\) gives the first bound, and summing \(1/(\ell r)^2\), then counting unordered pivot pairs, gives the second.

Choose \(L=\lfloor(cN)^{1/3}\rfloor\), with \(c\le1/(104K_{\rm IR})\). For large \(N\), \(m\asymp N\), \(s_B\le1/2\), and \(\eta_B\le1/208<1/64\). Place the cube away from the source support. Finite-volume ferromagnetic correlations are bounded by \(G_c\), so the hypotheses hold uniformly before the free-volume limit. That limit proves the actual critical estimate

\[
\boxed{-\kappa_4(M)\ge\sum_{z\in B_N}\mu_{\beta_c}^{\mathrm f}(M\sigma_z)^4,
\qquad |B_N|\asymp N.}
\tag{12}
\]

This is a genuine growing-block lower certificate, not a fixed number of rare prescribed paths.

For an explicit scale bound, the primary [Duminil-Copin–Panis paper, equation (1.7)](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf) records
\(G_c(x)\ge c_{\rm SL}/(1\vee\|x\|_\infty)^2\) in dimension three. This is the unconditional Simon lower bound. That paper's improved \(\eta\le1/2\) statement assumes existence of an exponent and is not substituted for a pointwise \(r^{-3/2}\) estimate.

Fix a nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), and a fixed physical pivot cube disjoint from its support. Let

\[
M_a=c_0a^{3-\Delta}\sum_xf(ax)\sigma_x,\qquad
a=N^{-1},\quad \Delta\in(1/2,1),\quad c_0>0.
\]

All source-to-pivot distances are at most a constant times \(N\). The lower two-point bound and the Riemann sum for \(f\) give, uniformly over the pivot grid,

\[
\mu(M_a\sigma_z)\ge c_f a^{2-\Delta}.
\]

Thus (12) proves

\[
\boxed{-\kappa_4(M_a)\ge c_f' a^{7-4\Delta}.}
\tag{13}
\]

This improves the arbitrary-one-pivot estimate by one power of \(a\). It still tends to zero and is not claimed optimal among all bulk fourth-cumulant inequalities. In particular it does not establish non-Gaussianity of a scaling limit.

## Relation to the spatial-fold certificate

For a single pivot \(z\), the same calculation gives, for four arbitrary nonnegative source smears,

\[
-\kappa(M_1,M_2,M_3,M_4)\ge
2\prod_{r=1}^4\mu(M_r\sigma_z).
\tag{14}
\]

One direct proof uses the first allocation bit: its variance is \(1/4\), while the two covariance numerators are \(g_1(z)g_2(z)/4\) and \(g_3(z)g_4(z)/4\). Conditional FKG and total covariance prove (14). The uncomplicated factorization does not survive an arbitrary reveal past, so (14) cannot simply be summed over pivots.

The independent-copy construction is also the remote-plane limit of the actual ordinary spatial fold. At fixed mesh, fixed sources and a fixed finite pivot block, first remove the free-volume boundary and then send the bond reflection plane to infinity. The established bulk clustering factorizes the near and reflected finite spin polynomials into two identical independent copies. Conditional formulas on the finite pivot block are ratios of finitely many such moments; their limiting density is bounded below by \(1-e>0\). Thus the full block conditional-covariance certificate, multiplied by eight, converges to the right side of (6). No moving-test continuum assumption is needed.

The resulting polynomial estimate concerns that full block certificate. The earlier \(\mathcal I\) discarded higher star terms and additional conditional influence. No lower comparison from the full block certificate to that retained subcertificate has been established. Likewise (13) concerns a repeated smooth profile, not a quantitative bound for four prescribed disjoint profiles; its four summation coordinates are still independent and no microscopic leg has been fused.

## Scope and review

The neighboring [scale-transfer note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md) was read at repository version d8f860921111187436726385623ea13ba43aae9b. It records source transport and path/star lower bounds. No theorem from it is needed for (2): the block projection, retained correction, and combinatorial estimates above were independently derived and audited. The classical duplicated-spin method and current recursion are explicitly attributed; historical novelty is not asserted.

Independent review passed the exact block formula, covariance recursion with its cancellation, matching bound, rational generating function, constants, and grid packing. A separate review passed the one-pivot and remote-fold passage. Read-only neighboring information notes were consulted but no unproved posterior-covariance or projection inequality was adopted.

The collective gain reaches order \(N\) pivots because the available infrared estimate controls their full correlation budget. A stronger density or a different reveal scheme would require new control of the retained even conditional term. The critical-scale lower bound in (13) remains vanishing. The full bulk limit, its exponent and normalization, and its non-Gaussianity remain unresolved.
