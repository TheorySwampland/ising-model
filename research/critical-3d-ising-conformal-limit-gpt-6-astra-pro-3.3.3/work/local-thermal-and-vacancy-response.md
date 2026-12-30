# Local thermal response and ordinary-site vacancy response

Adopted in Ising 3.3.3, batch 77, with the [complete independent nonauthor review](review-local-thermal-and-vacancy-response.md). The frozen 347-LF manuscript is unchanged. The actual vacancy derivative and same-law physical thermal response are comparable in both directions; the macroscopic positive lower budget remains open. [Sources, roles and fixed-scale limits](../input/local-thermal-source-audit.md).

2026-10-08 UTC. **Ising 3.3.3. Cooperative authors: review_native_initial_cost and root.** This is a new author manuscript awaiting complete independent nonauthor review. The former independently supplied the positive current numerator upper comparison and developed the forced/unforced response interface; root independently supplied the support/parity-class lower comparison and contributed the checks of the constants, graph multiplicities and limit scope. Their subsequent mathematical checks are author-side work. No prior frozen object is changed.

The actual annealed vacancy derivative is comparable, in both directions with constants independent of scale, to a weighted sum of local physical thermal covariances in that same annealed spin law. The finite proof changes only the incident edges of one ordinary restored site. It uses the exact positive disconnected-current numerator from the defect unit's pair-current bridge proof. It neither assumes a monotonicity of thermal response during cooling nor supplies the still missing lower bound for the weighted thermal covariance itself.

## 1. Finite model, targets and statement

Let \(G=(V,E)\) be a finite simple graph, with zero field and finite physical couplings \(0\le J_{xy}\le J_*\). Let \(I\subset V\) be eligible for vacancy and suppose
\[
 \deg_G(i)\le D,\qquad
 \kappa_i:=\sum_{j:j\sim i}J_{ij}\le\kappa_*
 \quad(i\in I).
 \tag{LT1}
\]
Fix \(q_i\ge0\) and \(\alpha\ge0\), with \(r_i=\alpha q_i\in[0,1]\). At \(i\in I\) use the independent reference probabilities
\[
 P(S_i=\pm1)=\frac1{2(1+r_i)},\qquad
 P(S_i=0)=\frac{r_i}{1+r_i},
 \tag{LT2}
\]
and use a fair ordinary spin elsewhere. The normalized Gibbs tilt is \(\exp(\sum_{xy}J_{xy}S_xS_y)\). This is exactly the AV annealed vacancy model. Its zero set has probabilities proportional to
\(\Pi_\alpha(B)\bar Z_{V\setminus B}\), where \(\Pi_\alpha\) has independent vacancy probabilities \(r_i/(1+r_i)\) and
\(\bar Z_U=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{xy\in E(U)}J_{xy}\sigma_x\sigma_y)\).
Conditional on \(B\), the surviving spins have the true free Ising law on \(V\setminus B\); zeros are vacancies, not signed pins.

Take deterministic \(c,d\ge0\) that vanish on \(I\), and set
\[
 X=\sum_xc_xS_x,\quad Y=\sum_xd_xS_x,\quad
 A(\alpha)=E_\alpha[XY].
 \tag{LT3}
\]
The two means vanish by spin flip. The supports of \(c,d\) may overlap; repeated physical source labels are retained. The off-\(I\) restriction matters for the ordinary-site restoration identity below. In particular it holds for the two reflected bulk sources of the original plane screen.

For each \(i\in I\), define its physical interaction energy and the actual thermal covariance
\[
 {\cal H}_i(S)=\sum_{j:j\sim i}J_{ij}S_iS_j,\qquad
 T_i^{\rm th}(\alpha)=\operatorname{Cov}_\alpha(XY,{\cal H}_i),\qquad
 {\cal E}_q(\alpha)=\sum_{i\in I}q_iT_i^{\rm th}(\alpha).
 \tag{LT4}
\]
All activities are held fixed in this thermal direction. Thus \(T_i^{\rm th}\) is the derivative when all physical couplings incident to \(i\) are multiplied by one common parameter, evaluated at parameter one. It is not VT's notation for the internal twin-spin product, and \({\cal E}_q\) is not a redefinition of VT's dose derivative.

Let \(d_*\ge1\) bound the number of nonzero changed edges in the finite expanded graph with \(i\) forced ordinary. One may take \(d_*=\max\{1,2D\}\). In the cubic planar setting one may take \(d_*=10\), as verified in Section 4. Put
\[
 c_0=\frac1{4\cosh^2(J_*/4)},\qquad
 c_-=\frac12c_0^{\,2(d_*-1)},\qquad
 c_+=
 \begin{cases}
 (e^{2\kappa_*}-1)/(2\kappa_*),&\kappa_*>0,\\
 1,&\kappa_*=0,
 \end{cases}
 \qquad
 \eta_*=\frac{\operatorname{sech}(\kappa_*)c_-}{2+\kappa_*c_-}.
 \tag{LT5}
\]
The finite conclusion is
\[
 \boxed{\quad
 0\le\eta_*{\cal E}_q(\alpha)
 \le -A'(\alpha)
 \le c_+{\cal E}_q(\alpha).
 \quad}
 \tag{LT6}
\]
The derivative at zero is the right derivative. At the upper endpoint of an admissible dose interval the displayed derivative has its continuous one-sided value. These constants do not depend on the number of eligible sites, their activities, the source masses, or any large internal twin coupling. If all incident physical couplings vanish, both sides vanish.

## 2. The two actual forced laws and the dose derivative

Fix \(i\), holding the other activities fixed. In \(\mu_i^+\), site \(i\) is an ordinary fair-reference spin. In \(\mu_i^-\), it is deleted, with zero extension for observables. Every other eligible site retains its original reference (LT2). Let \(\Xi_i^\pm\) be the corresponding normalized-reference partitions and define
\[
 h_i(S)=\sum_{j:j\sim i}J_{ij}S_j,\quad
 \rho_i=\frac{\Xi_i^-}{\Xi_i^+}
       =\left(E_{\mu_i^-}\cosh h_i\right)^{-1},\quad
 u_i=\frac1{1+r_i\rho_i}.
 \tag{LT7}
\]
The ordinary spin sum has factor \(1/2\), so there is no additional factor two in this quotient. Since \(|h_i|\le\kappa_i\),
\(\operatorname{sech}\kappa_i\le\rho_i\le1\) and \(1/2\le u_i\le1\).

Set \(A_i^\pm=E_{\mu_i^\pm}[XY]\) and \(\Delta_i=A_i^+-A_i^-\). Summing by occupancy gives exactly
\[
 \Xi_{\mathbf r}=\frac{\Xi_i^++r_i\Xi_i^-}{1+r_i},\qquad
 A=A_i^-+u_i\Delta_i,\qquad
 -\partial_{r_i}A=\rho_i u_i^2\Delta_i.
 \tag{LT8}
\]
The forced laws and \(\rho_i\) are independent of \(r_i\), but do depend on the other activities. The two branches reanneal those other flags with their respective partitions. They are not an average over one artificially fixed independent outside mask. At \(r_i=0\), the minus model is separately defined; it is not conditioning on a null event.

The ordinary chain rule on the ray \(r_i=\alpha q_i\) proves the existing VT identity
\[
 -A'(\alpha)=\sum_iq_i\rho_i u_i^2\Delta_i.
 \tag{LT9}
\]
Every other-activity change is included by its own partial derivative. No extra derivative of \(\rho_i\) is to be added to the \(i\)-th term. The algebra remains valid at \(\alpha=0\); a zero \(q_i\) simply contributes zero.

## 3. A finite disconnected-current numerator and its local comparison

Here we make the finite current step explicit, including its normalization. For a finite ordinary zero-field Ising graph with coupling vector \(K\), write
\[
 w_K(n)=\prod_f K_f^{n_f}/n_f!,\qquad
 z_B(K)=\sum_{\partial n=B}w_K(n),\qquad
 G_K(a,b)=z_A(K)/z_\varnothing(K),\quad
 A=\{a\}\mathbin\triangle\{b\}.
 \tag{LT10}
\]
Expansion of each exponential and summation over fair spins proves these identities. Source sets always use mod-two physical labels.

Fix an edge \(e=uv\). On the graph with \(e\) deleted, define the nonnegative, undivided numerator
\[
 M_e^{ab}(K)=
 \sum_{\substack{\partial n_1=A\triangle\{u,v\}\\
                 \partial n_2=\varnothing}}
 w_{K\setminus e}(n_1)w_{K\setminus e}(n_2)
 {\bf1}_{\{u\not\leftrightarrow v\ {\rm in}\ n_1+n_2\}}.
 \tag{LT11}
\]
It is independent of \(K_e\). Then the exact identity is
\[
 \boxed{\qquad
 \partial_{K_e}G_K(a,b)=\frac{M_e^{ab}(K)}{z_\varnothing(K)^2}.
 \qquad}
 \tag{LT12}
\]
This is the undivided form of the defect unit's CB4–CB7/CB11, not a bound obtained by discarding a vacuum subtraction.

For completeness, write \(t=\tanh K_e\) and use the deleted-edge moments
\(g=G_0(A)\), \(h=G_0(A\triangle\{u,v\})\), \(\gamma=G_0(u,v)\).
Even/odd edge summation gives
\[
 G_K(a,b)=\frac{g+th}{1+t\gamma},\qquad
 z_\varnothing(K)=\cosh K_e\,z_\varnothing^0(1+t\gamma).
\]
Switching in the deleted graph gives
\(M_e^{ab}=(z_\varnothing^0)^2(h-g\gamma)\).
One direct verification of switching fixes the total current and labels all its copies. Its weight is \(w(n)\) times the number of allocations of those copies to the two colors. On the event \(u\leftrightarrow v\), choose a path from the total support and one fixed labeled copy on each path edge, and reverse its colors. This involution changes the first boundary from \(A\triangle\{u,v\}\) to \(A\), and the second from \(\varnothing\) to \(\{u,v\}\), preserving every total-copy weight. Conversely, a second current with boundary \(\{u,v\}\) necessarily connects \(u\) to \(v\), so the connected switched mass is exactly \(z_A^0z_{\{u,v\}}^0\). Subtraction from the total mass \(z_{A\triangle\{u,v\}}^0z_\varnothing^0\) proves the claim. Differentiation of the cavity quotient, using \(1-t^2=\cosh^{-2}K_e\), proves (LT12).

No source normalizer is divided out in (LT12), so it covers a deleted background with \(g=0\), any probe/source coincidence, and zero couplings by the same analytic identity. If \(a=b\), then \(g=1\), \(h=\gamma\), \(M_e^{aa}=0\), and the derivative is zero.

Suppose now that \(0\le L\le K\) on the same graph and only finitely many edges change, with \(S=\sum_f(K_f-L_f)\). The positive current weights give \(M_e^{ab}(L)\le M_e^{ab}(K)\). The normalized spin partitions on this same vertex set satisfy
\(z_\varnothing(K)/z_\varnothing(L)\le e^S\), since their Hamiltonian difference is pointwise at most \(S\). Consequently
\[
 0\le\partial_{L_e}G_L(a,b)
 \le e^{2S}\partial_{K_e}G_K(a,b).
 \tag{LT13}
\]
Each derivative refers to that coordinate at the displayed background. This is a finite change estimate with its partition factor; it is not coefficient-one response monotonicity.

For the reverse estimate, let \(F\) be a set of \(d\ge1\) nonzero edges with \(K_f\le J_*\), and replace \(K_f\) by \(sK_f\) on \(F\), leaving all other couplings fixed. Denote this vector by \(K(s)\). Take \(e\in F\) and \(1/2\le s\le1\). In (LT11), \(e\) is absent. For each other changed edge and each color, sum the integer multiplicity in the three classes
\[
 \begin{array}{c|ccc}
 \text{class}&0&\text{positive odd}&\text{positive even}\\ \hline
 \text{total weight at }k&1&\sinh k&\cosh k-1 .
 \end{array}
 \tag{LT14}
\]
The source parity and the union-support disconnection event depend only on these classes. This regrouping retains every multiplicity; positive even counts are not treated as absence. For \(0<k\le J_*\),
\[
 \frac{\cosh(k/2)-1}{\cosh k-1}
   =\frac1{4\cosh^2(k/4)}\ge c_0,\qquad
 \frac{\sinh(k/2)}{\sinh k}
   =\frac1{2\cosh(k/2)}
   \ge\frac1{4\cosh^2(k/4)}\ge c_0 .
\]
The ratios at \(s\ge1/2\) can only be larger. The zero-class ratio is one. There are at most \(2(d-1)\) affected edge/color classes, because \(e\) itself has been removed. Hence, by termwise comparison after regrouping,
\[
 M_e^{ab}(K(s))\ge c_0^{\,2(d-1)}M_e^{ab}(K).
\]
The vacuum partition is a nonnegative series and satisfies \(z_\varnothing(K(s))\le z_\varnothing(K)\). Using (LT12) proves
\[
 \partial_{K(s)_e}G_{K(s)}(a,b)
 \ge c_0^{\,2(d-1)}\partial_{K_e}G_K(a,b)
 \qquad(1/2\le s\le1).
 \tag{LT15}
\]
All unchanged couplings may be arbitrarily large but finite. Zero changed couplings can be omitted from \(F\). Equations (LT13) and (LT15) survive any finite nonnegative summation over \(a,b\), with the same constants and every repeated label.

## 4. Restoring one ordinary site

Use AV's exact finite representation of \(\mu_i^+\): site \(i\) is ordinary; any other eligible \(j\) with \(r_j>0\) has twins with
\(S_j=(\tau_j+\tau'_j)/2\) and internal coupling \(-\tfrac12\log r_j\ge0\).
A physical ordinary/paired edge splits into two \(J/2\) edges; a paired/paired edge into four \(J/4\) edges. At a zero activity use an ordinary spin. The extra internal reference partition factors cancel in normalized moments. At a split source the coefficients would be divided by two; under (LT3) every nonzero source is already ordinary.

Scale the physical incident couplings at \(i\) by \(s\in[0,1]\), and let \(A_i^+(s)\) be its forced-plus covariance. This changes the corresponding expanded edges with their same common multiplier. Their total coupling is \(\kappa_i\), every such coupling is at most \(J_*\), and their number is at most \(2D\). Put
\[
 R_i^+(s)=\frac{d}{ds}A_i^+(s),\qquad R_i^+=R_i^+(1).
\]
At \(s=0\), the independent fair spin \(i\) integrates to one and the sources omit \(i\). The remaining normalized model is precisely \(\mu_i^-\). Therefore
\[
 A_i^+(0)=A_i^-,\qquad
 \Delta_i=\int_0^1R_i^+(s)\,ds,\qquad R_i^+(s)\ge0.
 \tag{LT16}
\]
The last sign follows from (LT12) and the nonnegative couplings/source coefficients. It does not require a sign for a third derivative. If both sources had a coefficient at \(i\), the exact first equality would instead have the extra constant \(c_id_i\); this is why that case is not included in (LT6).

Let \(F_i^+\) be the nonzero expanded incident edges. The chain rule weights their coordinate derivatives by their endpoint couplings \(K_e\). Applying (LT13) with \(S=(1-s)\kappa_i\) gives
\(R_i^+(s)\le e^{2(1-s)\kappa_i}R_i^+\) for all \(s\in[0,1]\).
Applying (LT15) for \(s\ge1/2\) gives
\(R_i^+(s)\ge c_0^{2(|F_i^+|-1)}R_i^+\).
Integration, with \(|F_i^+|\le d_*\), proves
\[
 \boxed{\qquad c_-R_i^+\le\Delta_i\le c_+R_i^+.\qquad}
 \tag{LT17}
\]
When \(F_i^+\) is empty, \(R_i^+=\Delta_i=0\) and this statement holds separately. No current with an infinite edge coupling is used.

For the nearest-neighbor cubic plane, the restored \(i\) is ordinary, the two off-plane neighbors are ordinary, and each of its four plane neighbors has at most two twins. Thus \(|F_i^+|\le2+4\cdot2=10\), and \(\sum_{e\in F_i^+}K_e\le6\beta_c\). This is the forced-plus graph. In the unforced graph a paired \(i\) can have four expanded edges to each paired plane neighbor and two to each ordinary bulk neighbor, for a total of twenty physical edges. The number ten must not be reused for that graph. Simultaneous scaling of all those unforced physical edges still changes total coupling \(6\beta_c\).

## 5. From the forced response to the unforced physical response

Keep the activities fixed and perform the same physical incident scaling in the full annealed model. In its occupied/vacant disintegration, the minus partition and \(A_i^-\) do not change: its site \(i\) is absent. The plus partition and \(A_i^+(s)\) do change. At \(s=1\), set
\[
 C_i=E_{\mu_i^+}{\cal H}_i.
\]
The finite expanded model gives \(C_i\ge0\), since it is a positive sum of two-spin correlations. Also \(C_i\le\kappa_i\) by the pointwise bound. Differentiating the exact partition ratio gives
\(\rho_i'=-\rho_i C_i\) and \(u_i'=u_i(1-u_i)C_i\) in this physical direction. Differentiating \(A_i^-+u_i\Delta_i\) now proves the exact identity
\[
 \boxed{\quad
 T_i^{\rm th}
 =u_iR_i^+ +u_i(1-u_i)C_i\Delta_i\ge0.
 \quad}
 \tag{LT18}
\]
Both terms are under the displayed actual forced/unforced laws, without replacing their mask weights.

From (LT17)–(LT18),
\[
 \frac{u_i}{c_+}\Delta_i
 \le T_i^{\rm th}
 \le u_i\bigl(c_-^{-1}+(1-u_i)\kappa_i\bigr)\Delta_i
 \le u_i\bigl(c_-^{-1}+\kappa_*/2\bigr)\Delta_i.
 \tag{LT19}
\]
No division by a possibly vanishing response is needed. Since
\(\rho_i u_i\le1\) and \(\rho_i u_i\ge\operatorname{sech}(\kappa_*)/2\),
these inequalities imply, term by term,
\[
 \eta_*T_i^{\rm th}
 \le \rho_i u_i^2\Delta_i
 \le c_+T_i^{\rm th}.
 \tag{LT20}
\]
Multiplication by \(q_i\) and (LT9) prove (LT6). This is a comparison of actual derivatives, including the derivative of the occupied weight in (LT18).

## 6. Finite bridge interpretation with its correct source law

There is also an exact finite-current interpretation of \({\cal E}_q\). It is useful for comparing interfaces with the defect unit, but is not needed to define the infinite-spin quantity in Section 7.

At fixed activities, form the full finite expanded graph. Let \(n_x=1\) or \(2\) be the number of spins representing physical site \(x\). Each physical \(xy\) contributes \(n_xn_y\) edges of coupling \(K_e=J_{xy}/(n_xn_y)\); its internal twin edges are held fixed. Extend \(q_x=0\) outside \(I\). The physical chain rule gives
\[
 {\cal E}_q
 =\sum_{\{x,y\}\in E}(q_x+q_y)J_{xy}\partial_{J_{xy}}A
 =\sum_{e\ {\rm physical\ expanded}}
 (q_{\pi_1(e)}+q_{\pi_2(e)})K_e\,\partial_{K_e}A ,
 \tag{LT21}
\]
where \(\pi_1(e),\pi_2(e)\) are the two parent physical sites. An edge joining two eligible sites receives both weights, exactly as in \(\sum_iq_i{\cal H}_i\). No internal edge is differentiated.

If \(A>0\), define \({\cal Q}^{\rm ann}_{c,d}\) by sampling ordered expanded endpoints with probabilities
\[
 {\cal Q}^{\rm ann}_{c,d}(a,b)
 =\frac{\widetilde c_a\widetilde d_bG_K(a,b)}{A},
 \tag{LT22}
\]
and, conditional on them, two independent currents with source sets \(\{a\}\triangle\{b\}\) and \(\varnothing\) at this very coupling vector \(K\). The tildes denote the correct divided coefficients at any split source; for (LT3) they are just the original ordinary coefficients. The endpoint normalizer is \(A=\sum_{a,b}\widetilde c_a\widetilde d_bG_K(a,b)\).

Let \({\cal B}_e(a,b)\) mean that deleting the whole physical expanded edge \(e\) from the two-current union support disconnects \(a\) from \(b\). It is empty for \(a=b\). The exact CB bridge identity says
\(\partial_{K_e}\log G_K(a,b)=(1-t_e^2)t_e^{-1}P_K^{ab,\varnothing}({\cal B}_e(a,b))\), \(t_e=\tanh K_e>0\).
Indeed its unnormalized bridge numerator is
\(\sinh K_e\cosh K_e\,M_e^{ab}\): the first-color multiplicity is positive odd and the vacuum multiplicity is any even count, including positive even counts. Combining this with (LT12) verifies the coefficient. Thus (LT21) becomes
\[
 \boxed{\quad
 \frac{{\cal E}_q}{A}
 =E_{{\cal Q}^{\rm ann}_{c,d}}
 \sum_{\substack{e\ {\rm physical\ expanded}\\K_e>0}}
 (q_{\pi_1(e)}+q_{\pi_2(e)})K_e
 \frac{1-t_e^2}{t_e}\,{\bf1}_{{\cal B}_e(a,b)} .
 \quad}
 \tag{LT23}
\]
For each positive physical expanded coupling, the coefficient \(K_e(1-t_e^2)/t_e=2K_e/\sinh(2K_e)\) lies in \([\omega_*,1]\), where \(\omega_*=2J_*/\sinh(2J_*)>0\) when \(J_*>0\). This follows directly because the positive power series for \(\sinh(2k)/(2k)\) is increasing. Therefore \({\cal E}_q/A\) is also comparable to the expectation of the same \(q\)-weighted bridge count without that coefficient, under exactly (LT22), with constants \(\omega_*,1\). If \(J_*=0\) there are no positive physical edges and the response is zero. This is still only a finite-law comparison.

A pair with \(G_K(a,b)=0\) contributes zero to a derivative along any already positive edge, since its positive-edge components stay disconnected under such a coordinate variation. Such pairs are therefore correctly absent from (LT22). At \(A=0\), retain the undivided spin formulas; no normalized endpoint law is asserted. Zero edge weights and repeated labels need no singular convention.

This is a finite expanded-graph law. Its endpoints are \(G_K\)-weighted, unlike the defect charged-leg average with fixed \(\rho_{1,R}(a)\rho_{j,R}(b)\) and separately normalized pair currents. It is also different from the original critical collision-conditioned law. Neither of those laws may be substituted in (LT23). At \(\alpha=0\), use the ordinary unexpanded graph; do not substitute infinite internal couplings into current counts.

## 7. Complete countable plane at fixed real scale: spin passage

Work in the prescribed critical free state on \(\mathbb Z^3\), with \(I=P=\{x_1=0\}\), physical coupling \(\beta_c\), and \(c,d\ge0\) summable and zero on \(P\). Fix one real scale \(R\), deterministic \(q_i\ge0\) on \(P\) with \(Q=\sum_iq_i<\infty\), and a bounded dose interval \(0\le\alpha\le a_*\) satisfying \(a_*q^*\le1\). The original infinite-state \(q,c,d\) are held fixed in every approximation.

First restrict the eligible sites and sources to finite sets, then exhaust by finite free boxes. AV's finite-hole construction gives the free spin kernel on each actual complement and the limit \(R(B)\) of its normalized partition quotient, with \(0<R(B)\le1\) and \(R(\varnothing)=1\). For finitely many flags these are finitely many moment limits with strictly positive normalized mask denominators. Hence the forced plus/minus identities, the finite response comparison and the local thermal covariance pass at each fixed \(i\). The plus model suppresses \(q_i\); the minus model has the fixed base graph with \(i\) removed.

Source truncation is uniform in every mask: writing \(W_c=\sum c_x\), \(W_d=\sum d_x\), one has \(|XY|\le W_cW_d\), and removal of source tails changes this product by at most \(W_d\sum_{\rm tail}c+W_c\sum_{\rm tail}d\). The local energy is bounded by \(\kappa_*\). Thus the same truncation passes all local covariances and forced quantities without a new source normalization.

For the complete mask, the independent law has finitely many vacancies almost surely and
\[
 \Pi_\alpha(\varnothing)\ge e^{-a_*Q},\qquad
 P_\alpha(B\not\subset I_n)\le a_*\sum_{i\notin I_n}q_i .
 \tag{LT24}
\]
Define the actual annealed law by \(\widehat\Pi_\alpha(B)\propto\Pi_\alpha(B)R(B)\), with its actual free spin kernel on each finite complement. Couple \(B_n=B\cap I_n\). On the event of no omitted vacancy the two weights and conditional kernels agree exactly; all weights are at most one and their normalizers are at least \(e^{-a_*Q}\). This bounds the normalized mask/spin-mixture total variation error by a fixed-\(R,a_*,Q\) constant times \(\sum_{i\notin I_n}q_i\), uniformly in dose. The same argument applies to each fixed forced law. It is a comparison of mixtures after their free outer limits, not total variation between entire finite-box and infinite-volume spin fields.

Consequently every fixed-index \(\rho_i,u_i,\Delta_i,C_i,R_i^+\) and \(T_i^{\rm th}\) converges uniformly on the dose interval. For example,
\[
 |T_i^{\rm th}|\le2\kappa_*W_cW_d,\qquad
 0\le\Delta_i\le2W_cW_d,
\]
so their \(q_i\)-weighted sums have deterministic summable tails. Uniform convergence on finitely many retained indices followed by these tail bounds passes the response sums.

The infinite physical derivative also has a direct definition. Scaling the incident physical couplings at \(i\) multiplies the actual spin law by the bounded local factor \(e^{(s-1){\cal H}_i}\), followed by its exact normalization. This holds first in every finite model and then by the same bounded-tilt passage. Its derivative at one is exactly \(\operatorname{Cov}(XY,{\cal H}_i)\). In the forced-plus law the same construction gives \(R_i^+\) and \(C_i\). Thus the limiting quantities are actual local thermal derivatives; no infinite partition is differentiated.

The full-plane dose derivative follows either from VT's proved C1 passage or directly by passing
\(A_n(\alpha)-A_n(0)=-\int_0^\alpha\sum_{i\in I_n}q_i\rho_i u_i^2\Delta_i\,ds\).
The preceding uniform bounds pass both the functions and the series, and the series is continuous. It follows that \(A\) is C1 with its right derivative at zero and (LT9) holds on the whole interval. Passing (LT17)–(LT20) and summing proves (LT6) for this complete countable-plane spin law. The single-site restoration identity itself also follows from the bounded local tilt and decoupling at \(s=0\).

This passage does not construct an infinite current law on the countably doubled graph with unbounded internal couplings. Formula (LT23) remains a finite-model identity. The full-plane result is the actual spin comparison (LT6), obtained in the stated order. At zero activities the ordinary-spin construction and the continuous finite-reference formulas apply. No null-event pin or infinite finite-graph current coupling is used.

## 8. Original normalization, prior interfaces and remaining lower bound

For the original reflected screen take \(c_R\) on \(x_1>0\), \(d_R=\theta c_R\), with \(0\le c_R\le Cw_R/\sqrt{V_R}\), and retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 q_{R,i}=\frac{w_R(i)}{\lambda_R^{\rm pl,G}},\qquad
 V_R=E\Big(\sum_xw_R(x)\sigma_x\Big)^2 .
 \tag{LT25}
\]
The declared SQ input in AV/VT gives summability at fixed real \(R\), \(q_R^*\le CR^{-1/2}\) on that same SQ list, and the uniform original-envelope response upper bound. Hence for every fixed \(a_*<\infty\), the whole interval \([0,a_*]\) is admissible on its eventual SQ tail. With \(J_*=\beta_c,\kappa_*=6\beta_c,d_*=10\), the constants in (LT6) are independent of \(R\) and \(a_*\). No Binder-vanishing assumption is needed for this comparison.

Combining (LT6) with the established VT15 upper response budget gives a uniform upper bound on \({\cal E}_{q_R}\) for these same fixed Gaussian envelopes. Integration also gives
\(\eta_*\int_0^{a_*}{\cal E}_{q_R}(\alpha)\,d\alpha\le A_R(0)-A_R(a_*)\).
Neither conclusion gives a positive lower budget for \({\cal E}_{q_R}\).

In particular, the still unproved mean-screen condition can now be sought as a lower estimate for the actual weighted physical thermal covariance in (LT4), or equivalently the forced endpoint response in (LT17) with its occupied weights. No lower bound of either by a fixed fraction of endpoint-prediction products or by \(A_R(\alpha)^2\) is proved. Smallness of an original smooth fourth deficit does not itself supply this microscopic statement. The independent-mask mean calibration from CA cannot simply be differentiated to turn (LT6) into an independent-mask derivative identity.

The defect unit's CB proof supplies the finite positive numerator and bridge normalizations used here. Its finite cut example rules out a general coefficient-one decreasing-response transport; (LT13)–(LT17) instead keep their explicit finite-change constants. Its clock-response comparison already establishes finite local weakening and sequential deletion budgets for a connected four-leg deficit. Those statements and the elementary positive-coefficient method retain their antecedent credit. The present addition is the two-point local-fan comparison and its exact connection through (LT18) to the actual annealed activity derivative. It gives neither a response bound uniform over a growing cooled collar nor a new lower charged-leg budget under a different endpoint law.

The original order is fixed-\(R\) construction, then the same SQ \(R\)-limit at fixed bounded dose, then dose to infinity. A mean-screen zero tail in that order, native/hard recovery, a positive original Binder amplitude, and the original non-Gaussian conformal scaling-limit theorem remain open.

## Sources and reading scope

The exact source ledger records immutable paths, bytes, LF counts, SHA-256 and Git blob identities, and separates retrieval from actual reading. For this continuation the integrated defect pair-current bridge work (534 LF), its complete current review (101 LF), integration review (52 LF), and cube review (59 LF) were fully read. The two raw development manuscripts were separately retrieved and hash-checked; their mathematics was read in the integrated work, not represented as another full raw read. The clock-response canonical work (439 LF) and its complete synthesis review (104 LF) were fully read for bounded overlap checking. The charged-leg context was read only at LF1–48 and LF150–281.

AV canonical (286 LF), VT canonical (287 LF), and VT's complete independent review (164 LF) were fully read at the common immutable pin. AV's author is one of the present authors; root's old nonauthor role for VT is not a new nonauthor role for this manuscript. No earlier review is substituted for the required independent review of the new proof. The finite current expansion and switching step are reconstructed above; this continuation makes no fresh whole-paper original-literature reading claim. The preexisting critical free-state and finite-hole construction and the stated SQ bounds retain the exact AV/VT source scope, without a new recursive audit of all ancestors.

The common source pin is [a90af0420fb0806ecde26ca486c8c398ee2bb63a](https://github.com/TheorySwampland/ising-model/commit/a90af0420fb0806ecde26ca486c8c398ee2bb63a). Principal sources are [CB](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-defect/work/pair-current-bridge-response.md), [clock comparison](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md), [AV](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-vacancy-comparison-and-variance-collapse.md), and [VT](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/twin-activity-response-and-contact-cancellation.md).

All mathematical calculations are analytic. No simulation, finite-graph scan, repository ref change, peer edit or Forum post was made for this manuscript. Exact new texts are saved as immutable blobs; their author freeze and a later complete nonauthor review remain distinct.
