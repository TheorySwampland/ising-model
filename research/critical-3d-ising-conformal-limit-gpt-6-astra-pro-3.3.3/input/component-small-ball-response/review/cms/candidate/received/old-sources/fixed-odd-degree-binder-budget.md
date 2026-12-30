# Every fixed odd-degree sector on SQ scales: pair avoidance, fractional diagrams and Binder control

2026-10-08 UTC. Ising 3.3.3, batch 44. Author: native/reflection investigator. The author manuscript was recovered byte-exactly and rehashed; its [complete nonauthor review](../../../../../../../work/review-fixed-odd-degree-binder-budget.md) passed. The [frozen original and reviews](../../../../../../fixed-odd/frozen-manuscripts.json) preserve the historical record. The proof uses published SB geometry and supplies its own higher-order arguments; no BQR verdict is a premise.

The essential replacement for the failed two-disjoint-matchings shortcut is a bounded family of matchings with **no edge common to all members**. Fractional powers of this family give strictly integrable diagrams for every fixed order on the existing SQ sequence. Cumulant signs and the entire lower-degree Schur correction are retained. No bound uniform in the degree is asserted.

## 1. Objects and result

Use the original critical free zero-field nearest-neighbor spin law on \(\mathbb Z^3\). For the same Gaussian profile and actual rational mask as SB, put
\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\\
F_x=E[X\sigma_x],\quad \lambda=F_0,\quad V=EX^2,\quad
D=-\kappa_4(X),\quad\delta_R=D/(2V^2)\in(0,1],\\
\pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda},
\qquad B=\{x:\xi_x=1\},\quad (\xi_x)_x\text{ independent}.
\end{gathered}
\tag{FO1}
\]
Masks are independent of spins; all absence flags are known. They are almost surely finite at fixed width because \(\sum\pi_x<\infty\). Every projection \(P_{d,B}\) below is onto all raw spin polynomials of degree at most d on the complete observed set, in the same actual spin law. Arbitrary mask-adaptive coefficients are permitted.

Let \(R_j=\lfloor n_j/16\rfloor\) be the already constructed SQ quasirecord sequence, without intersecting it with any other record class. For each fixed integer \(m\ge2\), define
\[
d_m=2m-1,\qquad
\mathcal D_m(R,\alpha)=
E_B[\|P_{d_m,B}X\|^2-\|P_{1,B}X\|^2].
\tag{FO2}
\]

**Theorem.** For every fixed \(m\ge2\) there is a finite constant \(C_m\) such that, on the same SQ scale tail and for every \(0<\alpha\le\alpha_0\),
\[
\boxed{\qquad
0\le\frac{\mathcal D_m(R,\alpha)}{\alpha^3V}
\le C_m\left[\delta_R^{\,1/(m+1)}+R^{-1}\right].
\qquad}
\tag{FO3}
\]
Here \(\alpha_0>0\) and the scale tail may be chosen as in the published SB theorem; all degree dependence is allowed in \(C_m\). One may alternatively enlarge the scale threshold for each fixed m without changing any conclusion. In particular arbitrary positive strength schedules, even below \(R/\lambda\), are included.

The exponent in FO3 is deliberately conservative. SB gives the stronger exponent \(2/3\) at degree three; The published [BQR](../../../../../../../work/square-root-scale-binder-quintic.md) gives a stronger nearly \(2/3\) estimate at degree five. Neither stronger special-order estimate is needed for the present induction.

The theorem is not a full-posterior result. Its constants, Schur factors and interpolation exponents are degree dependent, and the exponent tends to zero. No interchange of the degree and scale limits is made.

## 2. Finite pair avoidance at every even order

Work first with a finite zero-field ferromagnetic pair-Ising law. Let \(S_A=E\prod_{i\in A}\sigma_{x_i}\) and \(W_A\) its Wick sum, on an even set of **formal labels**. Distinct labels may occupy the same physical site. The finite current pair recursion, extended by distinct auxiliary leaves at repeated physical sites, gives for labels 1,2 in A
\[
0\le R_A^{12}:=S_A-G_{12}S_{A\setminus\{1,2\}}
\le\sum_{j\in A\setminus\{1,2\}}G_{1j}S_{A\setminus\{1,j\}}.
\tag{FO4}
\]
The lower bound is the ferromagnetic moment inequality, and the upper is obtained by subtracting the \(j=2\) term from the ordinary current recursion. Iterating that recursion gives \(0\le S_A\le W_A\). These inequalities concern ordinary moments, not the withdrawn spectator cumulant formula. For two labels, \(R_{\{1,2\}}^{12}=0\).

Let \(\mathcal E_{2m}\) denote the partitions of \([2m]\) into even nonempty blocks and set the finite constant
\[
c_m=\sum_{\pi\in\mathcal E_{2m}}(|\pi|-1)!.
\tag{FO5}
\]
The zero-field cumulant formula is
\[
\kappa_{2m}
=\sum_{\pi\in\mathcal E_{2m}}
(-1)^{|\pi|-1}(|\pi|-1)!\prod_{A\in\pi}S_A.
\tag{FO6}
\]
Fix a forbidden pair \(e=\{1,2\}\). In terms whose block \(A\) contains both labels, substitute FO4's exact equality \(S_A=G_{12}S_{A\setminus\{1,2\}}+R_A^{12}\).

Every pure \(G_{12}\) contribution cancels. Indeed fix any even partition \(\rho\) of the remaining labels with r blocks. The original pair can form a new block, with coefficient \((-1)^rr!\), or be inserted into one of the r existing blocks, each with coefficient \((-1)^{r-1}(r-1)!\). Their total is zero. This covers every pure term exactly once; no term with labels 1 and 2 separated is included in this cancellation.

Every remaining \(R_A^{12}\) term is bounded using FO4 and ordinary Wick domination; its matching expansion avoids 12. In terms where 1 and 2 lie in different blocks, ordinary Wick domination likewise yields only perfect matchings avoiding 12. For a fixed partition, each compatible matching appears at most once: in the R-term the partner j of label 1 is uniquely specified. Thus
\[
\boxed{\qquad
|\kappa_{2m}(x_1,\ldots,x_{2m})|
\le c_m\sum_{\substack{M\text{ perfect matching}\\ e\notin M}}
                  \prod_{ij\in M}G(x_i,x_j)
\quad(m\ge2)
\qquad}
\tag{FO7}
\]
for every forbidden formal edge e. The constant need not be sharp; at order six the previously established NK bound has a much better coefficient. No sign of an even cumulant above order four has been assumed.

Repeated physical labels are handled before the algebra by the finite moment inequalities with leaves; FO6 is the usual labelled cumulant identity regardless of coincidence. Zero source normalizers need no division in FO4. The construction is valid in each containing finite free box and passes to fixed marks in the actual infinite free state.

## 3. A replacement for the disjoint-matching square shortcut

For arbitrary nonnegative weights \(\omega_M\) on the perfect matchings of \(2m\) labels, let \(N_m=(2m-1)!!\) and
\[
t=\min_e\max_{M:\,e\notin M}\omega_M.
\tag{FO8}
\]
Then \(\min_e\sum_{M:e\notin M}\omega_M\le N_m t\). If t=0 this gives zero and the bounds below are immediate. Otherwise the family of matchings with \(\omega_M\ge t\) has no common edge.

Choose one member \(M_0\). For each of its m edges e, choose a member \(M_e\) avoiding e. After discarding duplicates, this gives a family H of q distinct matchings satisfying
\[
2\le q\le m+1,\qquad \bigcap_{M\in H}M=\varnothing,
\qquad t^2\le\prod_{M\in H}\omega_M^{2/q}.
\tag{FO9}
\]
The intersection is empty because a common edge would lie in \(M_0\) and be excluded by its chosen \(M_e\). No assertion that two of the matchings are disjoint is made. The known Petersen matching example does not invalidate FO9.

Let \(\mathfrak H_m\) be the finite collection of all such matching families on the labelled set. Combining FO7–FO9 gives
\[
|\kappa_{2m}|^2
\le (c_mN_m)^2
       \sum_{H\in\mathfrak H_m}
                  \prod_{M\in H}\left(\prod_{ij\in M}G_{ij}\right)^{2/|H|}.
\tag{FO10}
\]
For each family, aggregate exponents on equal formal edges:
\[
s_{ij}=\frac2q\#\{M\in H:ij\in M\}.
\]
Then
\[
\sum_{j\ne i}s_{ij}=2,\qquad
0\le s_{ij}\le2-\frac2q\le2-\frac2{m+1}.
\tag{FO11}
\]
These fractional graphs, rather than a union of only two matchings, are the useful square majorants. The finite family count is absorbed into constants depending only on m.

There is also an absolute source version. For \(Z=\sum_xa_x\sigma_x\), \(a_x\ge0\), put
\[
A_m(x_1,\ldots,x_{2m-1})
=\sum_{x_0}a_{x_0}|\kappa_{2m}(x_0,x_1,\ldots,x_{2m-1})|.
\tag{FO12}
\]
For each fixed forbidden pair, multiply FO7 by \(a_{x_0}\) and sum before minimizing. Every matching then has one source edge replaced by \(F^Z_i=E[Z\sigma_i]\). The arbitrary-weight construction FO8–FO9 still applies. In the product of q matching weights the total power of the source potentials is exactly two. If \(F_i^Z\le\lambda\), it contributes at most \(\lambda^2\). Removing the source vertex leaves a fractional graph whose weighted degrees are at most two and whose individual edge exponents still obey FO11. This step does not interpret the positive source as a sampled current endpoint.

## 4. Rooted integrability of the fractional graphs at the SQ exponent

The published SQ/SB input, with the original Gaussian \(\mu_x=w_x/W\), is
\[
\begin{gathered}
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
F_x\le\lambda,\quad V\asymp W\lambda,\\
G(x-y)\le C(\lambda/W)k_R(x,y),\quad
k_R(x,y)=\max\{1,(R/(1+|x-y|_\infty))^{3/2}\},\\
\mu(B_\infty(x,s))\le C(s/R)^3\ (s\ge1),\qquad
\sup_i\sum_jw_jG(i-j)^2\le CR.
\end{gathered}
\tag{FO13}
\]
All radii here are the original SQ radii. There is no continuum-field or pure-power hypothesis.

We give the geometric lemma in a form that also covers a fixed root. Let H be a finite weighted graph on n formal vertices, with nonnegative edge exponents a_ij, and suppose
\[
3(|A|-1)-\frac32\sum_{\{i,j\}\subset A}a_{ij}>0
\quad\text{for every }A\subset[n],\ |A|\ge2.
\tag{FO14}
\]
Then
\[
\sup_{x_1}\int\prod_{i<j}k_R(x_i,x_j)^{a_{ij}}
                      \prod_{i=2}^n d\mu_{x_i}\le C_H,
\tag{FO15}
\]
uniformly in R. The unrooted version follows by integrating \(x_1\). Formal vertices may coincide physically.

Here is a direct discrete proof. For each labelled configuration choose a minimum spanning tree for the complete graph with lengths \(\ell_{ij}=1+|x_i-x_j|_\infty\), and order its n−1 edges by increasing length, resolving ties deterministically. The exchange property gives \(\ell_{ij}\) at least the largest tree edge on the i-to-j path. Assign each graph edge ij to the highest-ranked tree edge on that path, and let e_j be the sum of its assigned exponents. Thus the integrand is at most \(\prod_{j=1}^{n-1} k(t_j)^{e_j}\), with \(t_1\le\cdots\le t_{n-1}\).

Enumerate the finitely many labelled trees, rankings and dyadic bins. Tree edges with length at least R impose no constraint and contribute no kernel factor. A child edge of scale \(t_j<R\) has conditional \(\mu\)-mass at most \(C(t_j/R)^3\), by FO13. Integrating the tree successively from its leaves gives the product of these volume factors, also with one spatial root held fixed. Dyadic endpoint constants only change \(C_H\).

For the forest consisting of the first j tree edges, let \(\mathcal C_j\) be its vertex components. Precisely the graph edges internal to those components have been assigned to one of the first j ranks. Consequently the prefix exponent is
\[
A_j:=\sum_{\ell\le j}(3-\tfrac32e_\ell)
=\sum_{C\in\mathcal C_j}
       \left[3(|C|-1)-\tfrac32\sum_{\{u,v\}\subset C}a_{uv}\right]>0.
\tag{FO16}
\]
Singleton terms are zero; every j≥1 has a nontrivial component. In dyadic variables \(u_j=\log_2(R/t_j)\ge0\), rounded with bounded error, \(u_1\ge\cdots\ge u_{n-1}\). Writing \(v_j=u_j-u_{j+1}\ge0\), with \(u_n=0\), makes the geometric weight
\(2^{-\sum_jA_jv_j}\). Its sum is bounded by
\(\prod_j(1-2^{-A_j})^{-1}<\infty\).
Extending terminal-bin and long-edge sums to all nonnegative v only enlarges the bound. This proves FO15 without using a continuum power-counting theorem.

For the exponents s in FO11, any subset with a vertices has internal weight at most a. A two-vertex subset has weight at most \(2-2/(m+1)\). Therefore FO14 holds at the SQ power 3/2. It also holds after multiplying every exponent by \(1+1/(2m)\). For pairs the resulting weight is at most
\[
(2-2/(m+1))(1+1/(2m))=2-\frac1{m+1}<2.
\]
For a≥3 it is at most \(a(1+1/(2m))\), and
\(3(a-1)-\frac32a(1+1/(2m))>0\) for all m≥2. Thus both the square and the \(2+1/m\) powers are uniformly integrable. Removing the source vertex only reduces internal exponents, so the same conclusion holds for FO12's source-fold graphs.

In particular, for every fixed r≥2 the rooted actual cumulant budget is
\[
\sup_i\sum_{x_1,\ldots,x_{2r-1}}\prod_jw_{x_j}
          |\kappa_{2r}(i,x_1,\ldots,x_{2r-1})|^2
\le C_r\frac{\lambda^{2r}}W,
\tag{FO17}
\]
and the unrooted budget is
\[
\sum_{x_0,\ldots,x_{2r-1}}\prod_jw_{x_j}
          |\kappa_{2r}(x_0,\ldots,x_{2r-1})|^2
\le C_r\lambda^{2r}.
\tag{FO18}
\]
The covariance case r=1 is deliberately excluded from FO17: its correct retained rooted bound is \(CR\) in FO13.

## 5. Absolute common-source cumulant mass at all orders

For a bounded positive linear source Y on a finite zero-field ferromagnet, the repaired scalar Lee–Yang product yields
\[
0\le(2m-1)!!\,v^m-EY^{2m}
\le b_m v^{m-2}d,\qquad
b_m=\binom{2m}{4}(2m-5)!!,
\quad v=EY^2,\ d=-\kappa_4(Y).
\tag{FO19}
\]
This is the already proved Gaussian-spectator scalar bound. Its coefficient follows directly from the collision union bound for m draws from the positive zero-product weights, with \(\sum b_j=v/2\) and \(\sum b_j^2=d/12\). It is not a signed-source theorem or the withdrawn actual-spectator mixed bound.

For the same positive coefficient array on every label define
\[
T_m=\sum_{x_1,\ldots,x_{2m}}\prod_ja_{x_j}
          |\kappa_{2m}(x_1,\ldots,x_{2m})|.
\]
Then \(T_1=v\) and \(T_2=d\). We claim, for each fixed m≥2,
\[
T_m\le t_m v^{m-2}d
\tag{FO20}
\]
with finite constants t_m. Indeed subtract the pure Wick pairings and the single full cumulant block from the moment-cumulant formula. Taking absolute values and summing the positive weights gives
\[
T_m\le (2m-1)!!v^m-EY^{2m}
+\sum_{\substack{\pi\text{ even partition}\\
        \pi\ne\text{single block},\ \pi\ne\text{all pairs}}}
                         \prod_{A\in\pi}T_{|A|/2}.
\tag{FO21}
\]
The first term is nonnegative by ordinary Wick domination and bounded by FO19. Every product in the remaining finite sum has k≥1 non-pair blocks, all of orders below 2m. Induction bounds it by a constant times \(v^{m-2k}d^k\). Since \(d\le2v^2\), this is at most a constant times \(v^{m-2}d\). This proves FO20. If v=0 all spins in the source sum give the zero random variable and the same assertion follows from nonnegative covariance or directly from its zero coefficients in a full-support finite law.

The proof permits arbitrary formal coincidences and cumulant signs. First pass fixed finite sources through free-volume exhaustion; then positive coefficient truncations and deterministic tails extend it to the original full Gaussian source. No factorization theorem for a limiting field is needed.

For \(a_x=w_x\) in FO12 set
\[
a_m(x_1,\ldots,x_{2m-1})
=\frac{W^{m-1}}{\lambda^m}A_m(x_1,\ldots,x_{2m-1}).
\]
FO20 gives \(\int a_m\,d\mu^{2m-1}\le C_m\delta_R\). FO10–FO15 give a uniform \(L^{2+1/m}\) norm. Interpolation, with \(r=2+1/m\) and \((r-2)/(r-1)=1/(m+1)\), yields
\[
\int a_m^2\,d\mu^{2m-1}\le C_m\delta_R^{\,1/(m+1)},\qquad
\sum_{x_1,\ldots,x_{2m-1}}\prod_jw_{x_j}A_m^2
\le C_mW\lambda^{2m}\delta_R^{\,1/(m+1)}.
\tag{FO22}
\]
The source absolute value remains inside its sum. This is what will control the outside-regression mean.

## 6. Every repeated source inside an odd feature

The exact spin identity \(\partial_i^2\log Z=1-(\partial_i\log Z)^2\), differentiated in the other \(2m-2\) formal labels, gives at zero field
\[
\kappa_{2m}(i,i,\mathbf x)
=-\sum_{\substack{A\subset[2m-2]\\|A|\ {\rm odd}}}
     \kappa_{|A|+1}(i,\mathbf x_A)\,
     \kappa_{2m-1-|A|}(i,\mathbf x_{A^c}).
\tag{FO23}
\]
The sum runs over labelled subsets, not over distinct physical locations; complementary subsets both occur. Terms with even |A| vanish by spin flip. At m=3 this is the earlier \(-2\sum G\,\kappa_4\) identity.

For m≥3 let \(H_r(i)\) be the rooted weighted square sum in FO17 for r≥2, and let \(H_1(i)=\sum_jw_jG(i-j)^2\). After a finite-term square inequality and removal of distinctness restrictions only in positive sums, FO23 bounds the inside-feature quantity by
\[
\begin{split}
I_m&:=
\sum_{\substack{S\text{ ordered, distinct}\\|S|=2m-1}}
    \prod_{i\in S}w_i
       \left(\sum_{\ell\in S}|\kappa_{2m}(\ell,S)|\right)^2\\
&\le C_m\sum_iw_i\sum_{r=1}^{m-1}H_r(i)H_{m-r}(i).
\end{split}
\tag{FO24}
\]
For r=1 or m−1, FO13 and FO17 give the total at most \(C_mR\lambda^{2m-2}\). If both r and m−r are at least two, FO17 gives at most \(C_m\lambda^{2m}/W\). Since \(\lambda^2/W\le CR\), the latter has the same upper bound. Consequently
\[
I_m\le C_mR\lambda^{2m-2}\quad(m\ge3).
\tag{FO25}
\]
For m=2 both factors would be covariances, and the bound is instead \(CWR^2\); that base case is already included in SB. This distinction is essential. Every actual inside-source contribution keeps only its \(2m-1\) feature inclusion probabilities and one magnetic weight at the repeated vertex.

## 7. Complete original-mask regression and the Appell Schur induction

Use the same original good event \(\mathsf G\), threshold q0<1, factorial bad estimate and gap \(g_0=1-q_0\) as QF/SB. Its probability satisfies
\[
P(\mathsf G^c)\le C\alpha^3R^{-1}
\tag{FO26}
\]
on the fixed SQ tail for all \(0<\alpha\le\alpha_0\). On a good mask,
\[
Y_1=X-\sum_{\ell\in B}b_\ell\sigma_\ell,\quad
b=G_B^{-1}F_B,\quad |b_\ell|\le\lambda/(1-q_0).
\tag{FO27}
\]
No coefficient sign or optimizer moment bound is used.

For a distinct d=2m−1 feature S, the absolute source fold bounds the direct cumulant, and the regression sum is split into indices outside S and indices already in S. For each fixed S the outside bits are independent of its bits. Apply the exact Bernoulli second-moment identity to
\(f_\ell=|\kappa_{2m}(\ell,S)|\). Its mean is at most \((\alpha/\lambda)A_m(S)\); its variance term has one factor \(\pi_\ell(1-\pi_\ell)\), not \(\pi_\ell^2\). Removing the good-event indicator only after the pointwise coefficient envelope and the fixed-term square bound yields, using FO18, FO22 and FO25,
\[
\begin{split}
E_B\left[\mathbf1_{\mathsf G}
             \sum_{|S|=d}|\kappa_{2m}(Y_1,S)|^2\right]
\le C_m\big[
 &(\alpha^{d}+\alpha^{d+2})V\delta_R^{1/(m+1)}\\
 &+\alpha^{d+1}\lambda^2+\alpha^{d}R\lambda\big],
\qquad m\ge3.
\end{split}
\tag{FO28}
\]
For clarity, before simplification the three budgets are
\((\alpha/\lambda)^d W\lambda^{2m}\delta^{1/(m+1)}\),
\(\lambda^2(\alpha/\lambda)^{d+1}\lambda^{2m}\), and
\(\lambda^2(\alpha/\lambda)^d R\lambda^{2m-2}\).
The outside-mean square is α² times the first. This exhibits every normalization and genuine repeated-index probability.

Let \(u=(P_{d-2,B}-P_{1,B})X\). The same-law Appell coefficient \(A_S^{(d)}\) has leading monomial σ_S and only smaller odd degrees. Its cumulant identity and synthesis-adjoint bound give
\[
\begin{gathered}
r_{d,S}:=E[(X-P_{d-2,B}X)\sigma_S]
      =\kappa_{2m}(Y_1,S)-E[uA_S^{(d)}],\\
\sum_{|S|=d}|E[uA_S^{(d)}]|^2
\le d!\,g_0^{-d}\|u\|^2 .
\end{gathered}
\tag{FO29}
\]
Every lower odd degree is included in u; this is not just the cubic correction repeated at higher order. Even lower degrees do not affect the odd target. The original-full-good marginal has the required gap by DSS normalized pin influences and Hamming coupling, irrespective of its number of sites.

The actual finite nearest-neighbor DS Schur bound after all smaller raw degrees is \(S_{d,B}\ge c_*^dI\), \(c_*=2^{-7}e^{-12\beta_c}\). Therefore
\[
\|P_{d,B}X\|^2-\|P_{d-2,B}X\|^2
\le2c_*^{-d}\left[
   \sum_{|S|=d}|\kappa_{2m}(Y_1,S)|^2+
   d!g_0^{-d}\|u\|^2\right]
\quad\text{on }\mathsf G.
\tag{FO30}
\]
This is a complete coefficient-space Schur estimate, with no raw-degree invariance assertion for the heat-bath generator.

The entire bad-mask gain above linear is at most V, so splitting it off once, using FO26 and enlarging the good lower-degree gain to its unconditional expectation gives
\[
\mathcal D_m\le
C_m\mathcal D_{m-1}
+C_m\big[(\alpha^d+\alpha^{d+2})V\delta_R^{1/(m+1)}
       +\alpha^{d+1}\lambda^2+\alpha^dR\lambda\big]
+C\alpha^3VR^{-1}.
\tag{FO31}
\]
On \(\alpha\le1\), the two geometric ratios after division by \(\alpha^3V\) are bounded by \(\lambda/W\le CR^{-1}\) and \(R/W\le CR^{-2}\), since d≥5. The source ratio is at most \(C_m\delta_R^{1/(m+1)}\).

At m=2 the complete SB bound is \(C\alpha^3V(\delta_R^{2/3}+R^{-1})\), which implies FO3. If FO3 holds at m−1, then \(0<\delta_R\le1\) implies \(\delta_R^{1/m}\le\delta_R^{1/(m+1)}\). FO31 proves the induction. No sum over infinitely many degrees is taken.

## 8. Limits, attribution and the remaining original gap

All finite algebra is performed first at fixed source and observation supports in a containing free box. The original infinite-state covariance continues to define the mask and good event; finite free covariance domination makes it a sufficient rule for the finite DSS/gap estimates. At fixed supports exhaust the free boxes; finite moment convergence and full support give convergence of the finite Gram projections. Then remove the positive summable magnetic cutoff at fixed width by its deterministic coefficient tail. Only in the actual infinite state are the SQ and Gaussian spatial inequalities used.

Finally increase observation windows under one full independent mask. Its realized set is almost surely finite and eventually equals its restriction. Projection gains lie between zero and V, so dominated convergence closes the full mask without a moment bound on individual optimal coefficients. Only after these fixed-width/strength passages does R run over the already fixed SQ sequence. Every m is fixed during all these operations.

The direct source chain is the same one already fully inspected for SB and BQ: SQ5–SQ14 and the actual Gaussian covariance proof; the finite labelled current recursion and ordinary Wick domination from NK/contact-removal; the corrected positive-source Lee–Yang product/occupancy theorem; DS; AP; and the original-mask factorial bad bound. Exact pinned source identities, recovery facts and reading scopes are in the [batch manifest](../../../../../../fixed-odd-source-manifest.json). BQR acceptance is not a premise: FO4–FO25 prove their required all-order replacements here, and FO26 uses the already published SB bad-mask theorem.

The all-order pair cancellation FO4–FO7, bounded no-common-edge family FO8–FO11, rooted fractional-diagram proof FO14–FO18, common-source absolute cumulant induction FO20–FO22, and their complete degree induction are the present derivation. The scalar Lee–Yang repair, SQ sequence, ordinary current recursion, Appell recursion, DS and factorial bound retain their earlier authorship. The special six-point source-cut mechanism was contemporaneously reconstructed in QF and in plain-pro FS, with FS already publicly available at 79d34fb; the new argument deliberately does not extend its two-disjoint-matchings combinatorial lemma.

For each fixed odd degree, a vanishing Binder defect on these same SQ radii forces the corresponding normalized complete polynomial gain to vanish. This still permits higher degrees to carry information at a scale-dependent order. The factorial and finite-family constants have no asserted uniform bound that yields a posterior tail, and the exponent \(1/(m+1)\) tends to zero. Thus this proof does not establish CP17, boundary sufficiency, non-Gaussianity, a positive defect, a fixed-power full-grid field law, or conformal covariance. Nor may an unrelated Gaussianizing subsequence be assumed to meet SQ.


## 9. Exact source checkpoint and finite verification

| Adopted input | Immutable source and actual read scope |
|---|---|
| SQ radii and Gaussian kernel geometry | SQ at 995e3259167d8cbda3e8b6b28ae0d73178d0737a, blob 77a199ed444beac95363118679e9e1748b455c94, full 245 lines; its review blob 5d845ba5555fd2cf83a6674e034d99c01c8c61fc, full 274 lines. GHSC2 at that pin, blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e, lines 1–105. These previously completed reads retain their earlier primary-source boundaries. |
| Published SB base and bad-mask rule | 8811b98e0a1c7f423462d6dcc67bdeb66314c847, main/review blobs b8d267416c47a9aa9f248b79839e96772333d1fd and 388c755ab5a8a3232d035e2b454e1831e78ec679. Both exact adopted versions were fetched; complete diffs against the fully read frozen texts showed only status/provenance changes. SB supplies FO13, FO26 and the cubic base; its factorial bad-row source remains credited to plain-pro FB at 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735. |
| Ordinary finite current recursion and repeated labels | Own NK at c64b99d9bf778c90171b1febc2ddc0c763fab6b7, blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd, directly reconstructed §§1–3 through NK12; peer 3.3.4 contact-removal at f245ef496b4de1c8fba44871c6b1f1f2afa9163c, blob e3a32559d05ae9c9627b264246d94293fdd4fef3, complete §1/lines 1–62. FO7 is proved here from their ordinary moment recursion rather than imported as a higher-cumulant theorem. |
| Correct positive-source scalar input | Peer 3.3.4 repair and review at ebb004c0d9f62e2e27cd89c79249941493201241, blobs c8033128742b87b2667aa6690c7bfe916492bdbe and a7e079101125c811a99444452979824f955c9ec1; both full 174/224-line texts directly read. The complete coefficient-occupancy proof, not just its sixth-order specialization, was read and checked. Primary Fröhlich–Rodriguez arXiv:1205.6643v1 Theorem 1/(2.1)–(2.4) and Newman–Wu published DOI 10.1007/s00220-019-03453-0 §1/Proposition 13 scope were directly opened; no inaccessible arXiv-v3 read is claimed. |
| Full lower-degree Schur and same-law Appell | DS at 124453281b0ab0f722675717893e5a2ae3d5ed6f, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9, full 226 lines. AP frozen SHA cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe, full 234 lines; its independent review has SHA a66aed6f0076c5063901f01f740bcf65012342e92b36de05cc42254dcef29bc2. I authored DS/AP, so these are credited reuse, not fresh non-author certifications. |
| Original-good same-law projection interface | QF frozen SHA fc9d1c7d1ae02fdb08d9c485a1c20571e5de4674a9a8f1717e6daae9069bc095, all 406 lines independently reviewed with AP participation disclosed. Concurrent plain-pro FS at 79d34fb48d5cc310980f6a5494705d1ed741af4a, main/review blobs b62514f71c2db74982970636fdd9c6e978971597 and 2257b308c2ff9cabb9fe48d973a8b1cc04da0a56, all 347/197 lines read. Their full-mask/source-cut scope and FS's earlier public availability are retained. |

The historical author reported the following finite calibrations; the old adjacent checker is not claimed recovered. The [new reconstructed exact checker](../../../../../../../checks/fixed-odd-combinatorics.py) and [saved report](../../../../../../../checks/fixed-odd-combinatorics.json) enumerate even partitions at 4, 6, 8 and 10 formal labels and verify that every pure-pair coefficient group vanishes. It yields the explicit safe constants \(c_2=4,c_3=46,c_4=1114,c_5=46246\). It also enumerates the six perfect matchings of the Petersen graph: they are pairwise intersecting with no common edge, but the six-member fractional family has each edge exponent 2/3 and each weighted vertex degree two. After the FO14 power increase \(1+1/(2m)=11/10\), all 1013 nontrivial vertex subsets have strictly positive cluster margin, the minimum being 19/10. This calibrates the new combinatorial replacement on the old obstruction; it is not an Ising model counterexample or a numerical proof of the general theorem. FO4–FO31 supply the proofs independently.
