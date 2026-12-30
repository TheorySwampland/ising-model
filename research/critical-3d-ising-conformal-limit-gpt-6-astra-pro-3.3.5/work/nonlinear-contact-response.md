# Nonlinear response after an actual local contact projection

Date: 2026-10-07, batch 10. Author: root. Status: NC1–NC29 passed [independent review](review-nonlinear-contact-response.md); the sharper local-even rate below separately passed [its review](review-even-local-mixing.md). The state is always the prescribed zero-field, nearest-neighbor, critical infinite free Ising state on \(\mathbb Z^3\).

This note continues the actual periodic conditional projection constructed in unit 3.3.4, with explicit attribution below. That construction already supplies a deterministic Gaussian innovation and exact separated **linear** response preservation. The increment here is a complete conditional-cumulant rule, exact preservation of arbitrary orders of mutually separated insertions, a uniform approximation to the actual exterior law under finite real coupling tilts, and quantitative comparison through third response order at the unperturbed state. The random quadratic contact must be retained in the finite-tilt approximation.

No full Gaussian law for the original bond field, square uniform integrability of its residual, finite stress norm, nonzero separated response, or conformal spin-field limit is asserted.

## 1. Fixed inputs and one actual projection

Use
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\quad
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\quad
 P=I-\mathbf1\mathbf1^{\mathsf T}/3,\quad Q=PK,
\]
\[
 X_N(h)=N^{-3/2}\sum_xh(x/N)^{\mathsf T}Q(x),
 \qquad h\in\mathcal S(\mathbb R^3;\mathbb R^3),\quad N\ge1.
 \tag{NC1}
\]
Every scale below may be real. The actual ordinary bound from [symmetric-contact.md](symmetric-contact.md) gives
\[
 EX_N(h)=0,\qquad E|X_N(h)|^2\le C p_{4,0}(h)^2,
 \quad p_{r,m}(h)=\max_{|\alpha|\le m}\sup_u(1+|u|)^r|\partial^\alpha h(u)|.
 \tag{NC2}
\]

The source adopted here is [unit 3.3.4, contact-law-control.md](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-law-control.md), Git blob `ec5d3a76d16888a135f585f53540df350906e17b`, and its [separate review](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-contact-law-control.md), blob `7501820d5ef98b3403c8013460d95665e2ae3671`. The root read the main proof in full and reconstructed the specific CL5–CL23 ingredients used below; the source's innovation law, full moments and OS result retain their attribution. The earlier two-site geometry and abstract independent factor originate in this unit's [contact-noise.md](contact-noise.md). The general normalization extension is already present in unit 3.3.3's block-normalized-contact-noise; no priority is claimed for it here.

For completeness, the required local construction is retained. At anchors
\[
 b_{z,i}=12z+4i e_0,\qquad e_{z,i}=\{b_{z,i},b_{z,i}+e_i\},
 \quad i=0,1,2,
\]
take the finite family \(I_N=\{(z,i):|12z|_\infty\le N^2\}\), its union \(S_N\), and
\(\mathcal F_N=\sigma(\sigma_x:x\notin S_N)\).
Different block interiors have distance at least three. In particular neither a Hamiltonian edge nor an observable edge connects two blocks. The exact positive-edge coefficient of NC1 is
\[
 g_{N,j}(x)=\tfrac12N^{-3/2}[(Ph)_j(x/N)+(Ph)_j((x+e_j)/N)].
 \tag{NC3}
\]
Let \(P_{N,e}(h)\) collect each such edge touching block e once. DLR on the finite union gives
\[
 X_N(h)=C_N(h)+\sum_{e\in I_N}P_{N,e}(h),\qquad
 M_N(h)=E[X_N(h)\mid\mathcal F_N],
\]
\[
 \xi_{N,e}(h)=P_{N,e}(h)-E[P_{N,e}(h)\mid\mathcal F_N],\qquad
 X_N(h)=M_N(h)+\sum_e\xi_{N,e}(h).
 \tag{NC4}
\]
Here \(C_N\) is external and absolutely summable. Conditional on \(\mathcal F_N\), the finitely many centered vectors \((\xi_{N,e}(h_r))_r\) are independent. Each conditional mean and conditional cumulant is a function of the block's ten exterior nearest neighbors. Its conditional version is unchanged if one conditions outside this one block instead.

The bounds needed for every fixed \(m\ge2\) are deterministic:
\[
 |\xi_{N,e}(h)|\le d_{N,e}(h)
 :=C p_{4,0}(h)N^{-3/2}(1+|b_e|/N)^{-4},
\]
\[
 \sum_e\prod_{r=1}^m d_{N,e}(h_r)
 \le C_m N^{3-3m/2}\prod_{r=1}^m p_{4,0}(h_r),
 \qquad \|M_N(h)\|_2\le C p_{4,0}(h).
 \tag{NC5}
\]
The \(O(N^6)\) number of selected blocks is never substituted for the Schwartz weighted sum, which has order \(N^3\). For fixed compact test supports, all active blocks are selected once N is large enough.

Write
\[
 V_N(h,g)=\sum_e E[\xi_{N,e}(h)\xi_{N,e}(g)\mid\mathcal F_N].
\]
CL16–CL23 prove, for the same deterministic \(\tau>0\),
\[
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle_{L^2}\|_2
 \le C_{h,g}N^{-1/2},\qquad
 \|V_N(h,g)\|_\infty\le C_{h,g}.
 \tag{NC6}
\]
In particular \(\tau\ge12^{-3}e^{-24\beta_c}\). No covariance identity for a law limit of M is needed here.

The mixing step in NC6 has a short independent verification. For bounded real cylinders f,g put \(c_x(f)=\operatorname{osc}_x(f)/2\). Both \(\sum c_x(f)\sigma_x\pm f\) are increasing. Adding the two opposite-sign and two same-sign FKG inequalities gives
\[
 |\operatorname{Cov}(f,g)|\le\sum_{x,y}c_x(f)c_y(g)G(x-y).
 \tag{NC7}
\]
Thus translates of any fixed local conditional-covariance entry have covariance at most \(C(1+|x-y|)^{-1}\). Their \(N^{-3}\) weighted averages have variance \(O(N^{-1})\), since the weighted double sum is \(O(N^5)\). Taylor expansion of NC3 contributes a deterministic \(O(N^{-1})\) error; the three equally dense directional families and cubic symmetry make the mean covariance scalar on \(P\mathbb R^3\). This reproduces NC6 without importing a sublattice ergodic theorem or an association claim about bond variables. The primary association result is [Fortuin–Kasteleyn–Ginibre (1971), Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf).

**Batch-10 rate improvement.** The local conditional-covariance entries are even under global spin flip. The separately proved [fixed-even-cylinder estimate, EL1–EL9](even-local-mixing.md) therefore strengthens NC6 to
\[
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle_{L^2}\|_2
 \le C_{h,g}N^{-1}.
\]
The original NC6 proof and its weaker rate are retained to make this added dependency explicit. The constant contact intensity and all source conventions stay as in the adopted projection. The new bound is for fixed local coefficient functions, not for the full residual M.

## 2. All local conditional cumulants and a convergent contact expansion

For \(m\ge2\) define the random multilinear contact
\[
 C_N^{(m)}(h_1,\ldots,h_m)
 =\sum_e\kappa(\xi_{N,e}(h_1),\ldots,\xi_{N,e}(h_m)\mid\mathcal F_N).
 \tag{NC8}
\]
In particular \(C_N^{(2)}=V_N\). The finite moment-partition formula for a cumulant and NC5 imply
\[
 \boxed{\quad
 \|C_N^{(m)}(h_1,\ldots,h_m)\|_\infty
 \le C_m N^{3-3m/2}\prod_r p_{4,0}(h_r).
 \quad}
 \tag{NC9}
\]
For example the third and fourth contacts are \(O(N^{-3/2})\) and \(O(N^{-3})\). This controls the **conditional contacts**, not the corresponding unconditional cumulants of X or M.

Fix a finite family \(h_1,\ldots,h_d\), put \(h_t=\sum_rt_rh_r\), and define
\[
 K_N(t)=\sum_e\log E[\exp(\xi_{N,e}(h_t))\mid\mathcal F_N].
 \tag{NC10}
\]
For real t this is the ordinary real logarithm. On each fixed complex polydisc, for sufficiently large N it is also the unique analytic logarithm normalized to zero at t=0. Indeed \(\max_e|\xi_{N,e}(h_t)|\le C_tN^{-3/2}\), so every conditional exponential expectation lies within one half of 1. No zero-free assertion for the **unconditional** partition function is used.

For any fixed integer \(p\ge2\), uniformly on \(|t|\le T\) and uniformly over exterior configurations,
\[
 K_N(t)=\sum_{m=2}^{p}\frac1{m!}C_N^{(m)}(h_t,\ldots,h_t)
       +R_{N,p}(t),
\]
\[
 \boxed{\quad
 \sup_{|t|\le T}\|R_{N,p}(t)\|_\infty
 \le C_{p,T,h}N^{3-3(p+1)/2}.
 \quad}
 \tag{NC11}
\]
To check a uniform remainder, take a centered real \(|\xi|\le d\). On \(|z|d\le r_0=\log(3/2)\), its moment-generating function differs from 1 by at most one half and, by centering, by at most \(\tfrac12|z|^2d^2e^{r_0}\). Its analytic logarithm is bounded by \(C|z|^2d^2\). Cauchy's estimate on that disc, followed by a geometric tail bound on its half-disc, bounds the order-p remainder by \(C_p|z|^{p+1}d^{p+1}\). Apply this to each block linear combination and sum NC5. This also proves that all constants are independent of the outside configuration.

The exact conditional generating identity is
\[
 \boxed{E[e^{\sum_rt_rX_N(h_r)}\mid\mathcal F_N]
       =\exp\{\sum_rt_rM_N(h_r)+K_N(t)\}.}
 \tag{NC12}
\]
It uses a finite conditional product. It is valid for every real t at fixed N; NC11 is the additional uniform approximation.

## 3. The actual finite-tilt exterior law

Let \(\mu_{N,t}^{X}\) be the physical spin law with density proportional to
\(\exp(\sum_rt_rX_N(h_r))\) relative to the critical reference state. For compact sources these are finite changes of the nearest-neighbor couplings; for Schwartz sources their coefficients are absolutely summable at fixed N. Their magnitude is \(O_T(N^{-3/2})\), so the physical couplings remain positive for all sufficiently large N. No perturbed-state critical estimate is assumed.

Let \(\mu_N^{\mathrm{out}}\) denote the reference exterior marginal. Equation NC12 gives exactly
\[
 \frac{d(\mu_{N,t}^{X})^{\mathrm{out}}}{d\mu_N^{\mathrm{out}}}
 =\frac{\exp A_N(t)}{E\exp A_N(t)},\qquad
 A_N(t)=\sum_rt_rM_N(h_r)+K_N(t).
 \tag{NC13}
\]
Define an actual exterior probability measure \(\nu_{N,t}^{[p]}\) by the same formula with
\[
 A_N^{[p]}(t)=\sum_rt_rM_N(h_r)
       +\sum_{m=2}^{p}\frac1{m!}C_N^{(m)}(h_t,\ldots,h_t).
 \tag{NC14}
\]
All variables are bounded at each fixed N and the densities are well defined, even though the effective interactions need not be nearest-neighbor pair interactions.

For real \(|t|\le T\), NC11 gives
\[
 e^{-2\epsilon_{N,p}}\le
 \frac{d(\mu_{N,t}^{X})^{\mathrm{out}}}{d\nu_{N,t}^{[p]}}
 \le e^{2\epsilon_{N,p}},\qquad
 \epsilon_{N,p}=C_{p,T,h}N^{3-3(p+1)/2}.
\]
Consequently, in the convention \(\|\alpha-\beta\|_{\rm TV}=\sup_A|\alpha(A)-\beta(A)|\),
\[
 \boxed{
 \sup_{|t|\le T}\|(\mu_{N,t}^{X})^{\mathrm{out}}-\nu_{N,t}^{[p]}\|_{\rm TV}
 \le e^{2\epsilon_{N,p}}-1.
 }
 \tag{NC15}
\]
In particular the **random quadratic** effective action
\[
 A_N^{[2]}(t)=\sum_rt_rM_N(h_r)+\tfrac12V_N(h_t,h_t)
 \tag{NC16}
\]
approximates the actual exterior law with error \(O_{T,h}(N^{-3/2})\). Cubic truncation improves this to \(O(N^{-3})\). This comparison needs no uniform exponential moment of M: the two logarithmic densities differ by a deterministic small number, so their normalizers are compared by the same bound.

For every exterior observable \(|F_N|\le1\), its perturbed expectation differs by at most twice the bound in NC15. This includes characteristic functions of any finite list of exterior spin smears. The theorem compares the **exterior marginal** and retains \(V_N\) as a random local function. It does not compare the full microscopic measures with the linear tilt \(e^{\sum tM}\), and no differentiation of a real TV estimate is used to assert bounds on arbitrarily high responses.

For compact sources, discard all inactive blocks and condition outside the remaining finite union. The local DLR versions in NC4 show that M, all contacts, and the action formulas are unchanged. Thus the exterior can include every observable whose support has a fixed positive physical distance from the source region. It need not exclude unrelated periodic blocks elsewhere in the lattice.

## 4. Exact separated products and all cumulant identities

For any nonempty \(B\subset\{1,\ldots,m\}\), set
\[
 D_{N,B}=
 \begin{cases}
 M_N(h_r),&B=\{r\},\\
 C_N^{(|B|)}((h_r)_{r\in B}),&|B|\ge2.
 \end{cases}
\]
Conditional differentiation of NC12 gives the exact finite identity
\[
 E[\prod_{r=1}^mX_N(h_r)\mid\mathcal F_N]
 =\sum_{\pi\in\mathcal P([m])}\prod_{B\in\pi}D_{N,B}.
 \tag{NC17}
\]
For every bounded \(\mathcal F_N\)-measurable F, a second differentiation of the logarithm with an auxiliary source for F gives the law of total cumulance in the needed form:
\[
 \boxed{
 \kappa(F,X_N(h_1),\ldots,X_N(h_m))
 =\sum_{\pi\in\mathcal P([m])}
       \kappa(F,(D_{N,B})_{B\in\pi}).
 }
 \tag{NC18}
\]
One direct derivation takes the coefficient of \(s t_1\cdots t_m\) in
\(\log E\exp\{sF+\sum_rt_rM_N(h_r)+K_N(t)\}\). Each partition of the r-labels occurs once. This proof avoids any use of moment convergence or of an unconditional cumulant sign.

Each block summand in NC8 is zero unless that same block touches nonzero physical edge coefficients from **every** source in the cumulant. Thus the higher contact is local in all its source arguments, with a fixed lattice collar. If the compact supports of the profiles \(h_r\) are pairwise separated by a positive physical gap, no block is active for two different sources once N is large. All \(D_{N,B}\) with \(|B|\ge2\) vanish. It follows that, for every integrable exterior F for which the displayed expectation is finite,
\[
 \boxed{
 E[F\prod_{r=1}^mX_N(h_r)]
 =E[F\prod_{r=1}^mM_N(h_r)].
 }
 \tag{NC19}
\]
For bounded F, and separately for any finite external list with the requisite finite moments, the corresponding joint connected insertions agree as well. In particular every derivative that inserts each one of these mutually separated sources once is preserved **exactly at the unperturbed state**. Repeating a source permits contacts and is governed by NC18. The equality is not an equality of finite tilts in each source.

A conditional normal product can also be fixed without ambiguity:
\[
 \mathcal W_N(h_1,\ldots,h_m)
 =\left.\partial_{t_1}\cdots\partial_{t_m}
       \exp\{\sum_rt_rX_N(h_r)-K_N(t)\}\right|_{t=0}.
\]
Then
\[
 E[\mathcal W_N(h_1,\ldots,h_m)\mid\mathcal F_N]
 =\prod_rM_N(h_r).
 \tag{NC20}
\]
For two insertions this is \(X_1X_2-V_{12}\). For three it is
\(X_1X_2X_3-V_{12}X_3-V_{13}X_2-V_{23}X_1-C_{123}\).
The coefficients are actual exterior-spin functions. Replacing them by numbers before using NC20 is generally incorrect.

## 5. Quantitative response through third order

For bounded exterior \(F_N\), let
\[
 R_{X,N}^{(m)}(F_N;h_1,\ldots,h_m)
 :=\left.\partial_{t_1}\cdots\partial_{t_m}
       \frac{E[F_Ne^{\sum t_rX_N(h_r)}]}{Ee^{\sum t_rX_N(h_r)}}\right|_0,
 \tag{NC21}
\]
and define \(R_M^{(m)}\) using the linear M tilt. These derivatives exist at every finite N and equal the respective joint cumulants with F. The normalizers and the centering of F are handled by the quotient; F itself is not re-centered separately at every t.

Write \(M_i=M_N(h_i)\), \(V_{ij}=V_N(h_i,h_j)\), and similarly \(C_{ijk}\). NC18 yields
\[
 R_X^{(1)}-R_M^{(1)}=0,
\qquad
 R_X^{(2)}-R_M^{(2)}=\operatorname{Cov}(F_N,V_{12}),
 \tag{NC22}
\]
\[
 R_X^{(3)}-R_M^{(3)}
 =\sum_{\{i,j\},\{k\}=[3]}\kappa(F_N,V_{ij},M_k)
       +\operatorname{Cov}(F_N,C_{123}).
 \tag{NC23}
\]
Since \(EM_i=0\),
\[
 \kappa(F_N,V_{ij},M_k)
 =E[(F_N-EF_N)(V_{ij}-EV_{ij})M_k].
\]
NC2, NC5, NC6 and Cauchy–Schwarz therefore give the actual uniform bounds
\[
 \boxed{
 |R_X^{(2)}-R_M^{(2)}|
 +|R_X^{(3)}-R_M^{(3)}|
 \le C_h\|F_N\|_\infty N^{-1/2}.
 }
 \tag{NC24}
\]
Separate fixed families may be used in the two terms. The third contact term is smaller, \(O(N^{-3/2})\). No third or fourth moment bound for M or X is assumed: only the second moment is used after the exact cancellation of the deterministic contact.

Using EL9 instead of the base NC6 gives the sharper actual bound \(C_h\|F_N\|_\infty N^{-1}\) in NC24. This is EL10, independently checked with the displayed response identities.

For second response alone, \(\|F_N\|_2\) can replace its sup norm in the bound. For third response an unbounded F needs the indicated product integrability; a bounded spin characteristic observable is sufficient for the stated theorem. The conclusion is a comparison of responses and does not state that either individual higher response has a limit.

## 6. Fourth response exposes the remaining UI condition

The next exact formula is
\[
\begin{aligned}
 R_X^{(4)}-R_M^{(4)}={}&
 \sum_{\{i,j\}\subset[4]}\kappa(F_N,V_{ij},M_k,M_\ell)\\
 &+\sum_{\{\{i,j\},\{k,\ell\}\}}\kappa(F_N,V_{ij},V_{k\ell})\\
 &+\sum_{|B|=3}\kappa(F_N,C_B,M_{[4]\setminus B})
 +\operatorname{Cov}(F_N,C_{1234}),
\end{aligned}
 \tag{NC25}
\]
where the second sum has three unordered pair partitions. The first line is the only new problematic term. If \(A_{ij}=V_{ij}-EV_{ij}\), centering constants in a cumulant gives
\[
\begin{aligned}
 \kappa(F_N,A_{ij},M_k,M_\ell)
 ={}&E[(F_N-EF_N)A_{ij}M_kM_\ell]\\
 &-\operatorname{Cov}(F_N,A_{ij})E[M_kM_\ell]\\
 &-\operatorname{Cov}(F_N,M_k)E[A_{ij}M_\ell]
  -\operatorname{Cov}(F_N,M_\ell)E[A_{ij}M_k].
\end{aligned}
 \tag{NC26}
\]
The last three terms are \(O(N^{-1/2})\). Boundedness of A and convergence of A to zero in L2 do not by themselves control its product with \(M_kM_\ell\).

If the four families \(\{M_N(h_i)^2\}_N\) are uniformly integrable, their mixed products are uniformly integrable by Cauchy–Schwarz and a threshold split. Truncate \(|M_kM_\ell|\) at a fixed level in the first line of NC26, use \(A\to0\) in L1 there, and then remove the truncation using the uniform bound on A. The other terms in NC25 are respectively \(O(N^{-1})\), \(O(N^{-3/2})\), and \(O(N^{-3})\). Hence
\[
 \boxed{
 \{M_N(h_i)^2\}_N\text{ UI for }i=1,\ldots,4
 \quad\Longrightarrow\quad
 \sup_{\|F_N\|_\infty\le1}|R_X^{(4)}-R_M^{(4)}|\longrightarrow0.
 }
 \tag{NC27}
\]
The supremum is over the appropriate exterior observables. If instead the four M-tests have uniformly bounded fourth moments, the full bound improves to \(O(N^{-1/2})\). By the already proved innovation moment bounds, the square-UI premise is equivalent to square UI of the corresponding X-tests; that premise remains open for the actual fields. NC27 is a sufficient condition, not a necessity theorem.

With EL9, the uniform-fourth-moment version of NC27 improves to \(O(N^{-1})\); the pair+pair terms become \(O(N^{-2})\). The square-UI-only conclusion is still qualitative. No rate of residual tails has been proved.

For higher fixed response order, NC18 gives the exact contact polynomial. Controlling the random quadratic contact against products of \(m-2\) residual insertions requires the corresponding residual product-tail control; this cannot be supplied merely by NC9 for the higher conditional cumulants.

## 7. Why self-averaging does not permit a constant contact in finite real tilts

Equation NC6 holds under the reference law. In NC13 the exterior is reweighted by \(e^{\sum tM}\), for which no uniform exponential-integrability theorem has been established. Consequently the replacement
\(V_N(h_t,h_t)\rightsquigarrow\tau\|Ph_t\|_2^2\) in NC16 is not justified by NC6. A deterministic quadratic term would cancel from the normalized exterior density, falsely reducing NC16 to a pure M tilt.

The following abstract scalar calibration proves this logical boundary even if all polynomial moments converge. It is not an Ising counterexample. For integer \(N\to\infty\), let \(I_N\) be Bernoulli with probability \(1/N\), put
\[
 M_N=(\log N)(I_N-1/N),\quad
 V_N=v+bI_N,\qquad v,b>0,
\]
and, conditional on \(I_N\), take \(N^3\) independent symmetric signs and let their normalized sum \(E_N\) have conditional variance \(V_N\). Set \(X_N=M_N+E_N\). Then
\[
 \|V_N-v\|_2=bN^{-1/2},\qquad M_N\to0\text{ in every fixed }L^p,
\]
and \(X_N\) converges to \(N(0,v)\) in law and every fixed moment. The conditional increments have size \(O(N^{-3/2})\), just as in NC5. Nevertheless, at real tilt t=1,
\[
 \Pr_{e^{M_N}}(I_N=1)\longrightarrow\tfrac12,
\qquad
 \Pr_{e^{X_N}}(I_N=1)
 \longrightarrow\frac{e^{b/2}}{1+e^{b/2}}>\tfrac12.
 \tag{NC28}
\]
Indeed the pure M likelihood ratio between the rare and common events is N, whereas the conditional sign moment-generating functions tend uniformly, on these two events, to \(e^{V_N/2}\). Thus even reference-law square UI and convergence of every polynomial moment do not license the finite-real-tilt replacement. The retained random quadratic action NC16 does give the correct comparison.

The improved EL9 rate does not remove this obstruction: set the rare probability to \(N^{-2}\) and use \(M_N=2\log N(I_N-N^{-2})\). Then \(\|V_N-v\|_2=bN^{-1}\), all the stated reference-law moment conclusions remain true, and the same two limiting tilt probabilities in NC28 result. This is again only an abstract calibration of the inference being rejected.

## 8. Relation to the original metric/Ward problem

The conditional projection has an exact multilinear locality rule: separated insertions survive unchanged, while overlapping variations generate the local conditional contacts NC8. At the finite physical coupling level, eliminating the selected spins generates the explicit effective Hessian \(V_N\), followed by higher contacts. The second physical response is precisely
\[
 \kappa(F,X_1,X_2)=\kappa(F,M_1,M_2)+\operatorname{Cov}(F,V_{12}).
 \tag{NC29}
\]
This has the same necessary bookkeeping role as the physical Hessian retained in [auxiliary-response.md](auxiliary-response.md), but NC29 is on the original spin space and uses a finite DLR elimination. Its coefficient and source convention have not been replaced by a continuum formal action.

The exact conditional identities also apply to unnormalized bond sources, with all source powers retained. Their quantitative contact-scale errors do not retain the same powers after multiplication by \(N^{3/2}\) for each inserted source. In particular NC24 is not a bounded-stress estimate in disguise.

The results make nonlinear contact subtraction concrete and preserve exact separated data. They do not improve the original positive-gap squared OS budget \(O(N)\), and the normalization in NC1 is the contact scale, not a constructed stress scaling. A nonzero response at the stress scale and the stronger separated norm are still missing together. The original fixed-power, full-law, non-Gaussian and all finite-admissible Möbius requirements in [the problem](../input/problem.md) remain unchanged and unresolved.

## 9. Exact finite algebra check

[nonlinear_contact.py](../check/nonlinear_contact.py) enumerates all 64 configurations of a six-spin, seven-edge ferromagnetic graph at \(\tanh\beta=1/3\), using rational weights. Two two-spin blocks have no edge between them, so their conditional laws given the two exterior spins factor exactly. The check independently evaluates the raw joint cumulants and the displayed contact expressions through fourth response order, including the coefficients 6, 3 and 4 in NC25; it also checks NC19 and the normal products in NC20 for every exterior configuration.

The exact nonzero second-response difference is \(-64000/104907\), equal to \(\operatorname{Cov}(F,V)\). Thus discarding the local quadratic contact really changes the response even in a finite ferromagnetic example. This is an algebraic check, not evidence for a critical exponent or a scaling limit. The complete rational output is [nonlinear_contact.json](../check/nonlinear_contact.json). The analytic proofs above supply the actual infinite-state and real-scale statements.
