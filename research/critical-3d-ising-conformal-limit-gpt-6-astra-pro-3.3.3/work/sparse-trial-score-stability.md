# Uniform trial-score control for complete sparse cubic projection

2026-10-07, Ising 3.3.3, root investigator. TS1–TS24 have passed a [complete non-author review](review-sparse-trial-score-stability.md). This candidate concerns the passage from dense fixed smooth trials to the full mask-adaptive degree-three optimum. It proves the exceptional-mask and order-of-approximation estimates needed for that passage; the actual limiting normal equations remain a separate input.

## 1. Finite model and coefficient convention

Use the actual zero-field nearest-neighbor critical Ising law in a finite free box containing a fixed rescaled planar observation window. All moments in a formula are from that same law. At fixed real mesh a, the independent Bernoulli mask B is independent of the spins and has

\[
\pi_{a,z}=1-\exp[-\alpha c^2a^{2-p}\rho(az)],
\quad 0<a\le\tfrac12,\quad \alpha,c>0,\quad
\rho\in C_c^\infty(\mathbb R^2),\quad \rho\ge0.
\tag{TS1}
\]

The rectangle K contains the support of ρ with a fixed margin. The actual-model premise is

\[
0\le G_\infty((0,z),(0,w))
\le C_P(1+|z-w|_\infty)^{-p}.
\tag{TS2}
\]

The operator and trial-score statements in §§2–4 use 1<p<5/3. The complete inverse-based comparison in §5 uses the stricter 1<p<3/2. No two-point asymptotic, actual field law, or nonzero cumulant is assumed here.

Put b_a=a^(p/2)/c. Each cubic index is an unordered three-element subset S of B. With the same-box two-point function, define

\[
\zeta_{\{i,j,k\}}=\sigma_i\sigma_j\sigma_k
-G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i,
\qquad
\mathcal V_B=(\sigma_i:i\in B;\ \zeta_S:S\in{\textstyle\binom B3}).
\tag{TS3}
\]

Write Γ_B=E[\mathcal V_B\mathcal V_B^T]. Its coefficient norm is the ordinary Euclidean norm in these specified coordinates.

Let X=X_{a,N} be any target whose spin law is independent of the mask and satisfies EX²≤V_* uniformly in the indicated boxes and meshes. For a coefficient vector v_B=(ℓ_B,t_B), set

\[
P_{v_B}=v_B^T\mathcal V_B,\qquad
J_B(v_B)=2E[XP_{v_B}]-E[P_{v_B}^2].
\tag{TS4}
\]

All expectations in J_B are over the spins at the fixed mask. The mask average is denoted E_B. A fixed smooth trial means

\[
\ell_i=b_ag(ai),\qquad
t_S=b_a^3h(aS),
\tag{TS5}
\]

where g is smooth and bounded near K and h is smooth, bounded and symmetric near K³. These functions and α,c are fixed before letting a tend to zero. They do not depend on the observed spin values.

## 2. A uniform second moment for the complete Gram norm

Let n_B=|B|, g_B=||G_B||op, Z_B=b_a²n_B and λ_a=Σ_zπ_{a,z}. SR8 and its fully derived moment consequence give every fixed positive moment of g_B uniformly. The Bernoulli factorial-moment identity gives every fixed positive moment of Z_B uniformly, because

\[
E_B n_B\le Ca^{-p},\qquad
E_B(n_B)_k\le(E_B n_B)^k.
\tag{TS6}
\]

No independence between g_B and n_B is required for Hölder's inequality.

For the cubic covariance block H_B^ζ, the exact normal-ordering expansion, SR and CO give

\[
\begin{split}
\|H_B^\zeta\|
&\le4g_B^3+\|U_{6,B}^{\rm off}\|_{\rm HS}
             +24s_2g_B,\\
s_2&=\sup_z\sum_{w\ne z}G_\infty(z,w)^2<\infty.
\end{split}
\tag{TS7}
\]

The disjoint-triple term has E_B||U₆,B^off||²_HS≤C by the NK six-cycle volume estimate, with the correct six independent mask weights. The overlap term in TS7 is the CO operator bound; it is not estimated by its full Hilbert–Schmidt norm. Thus, for 1<p<5/3,

\[
\sup_{a,N}E_B\|H_B^\zeta\|^2<\infty.
\]

The whole Γ_B is an actual covariance and hence positive semidefinite. For any vectors u,t, covariance Cauchy–Schwarz bounds its mixed quadratic form by 2(u^TG_Bu)^(1/2)(t^TH_B^ζt)^(1/2). Therefore

\[
\|\Gamma_B\|\le\|G_B\|+\|H_B^\zeta\|,
\qquad
\boxed{\ \sup_{a,N}E_B\|\Gamma_B\|^2\le C.\ }
\tag{TS8}
\]

This does not require higher moments of the disjoint sixth-cumulant Hilbert–Schmidt norm. Empty feature spaces have norm zero.

## 3. Finite spin estimates for a bounded natural trial

The following part allows more than TS5. Suppose at every realized mask

\[
|\ell_i|\le M b_a,\qquad
|t_S|\le M b_a^3
\tag{TS9}
\]

for one fixed M, even if these coefficients depend on the complete mask.

Separate P into its original linear part, raw cubic part and the linear normal-ordering correction. The original linear variance is at most

\[
M^2b_a^2\sum_{i,j\in B}G_{ij}
\le M^2Z_Bg_B.
\]

All even spin correlations in the finite ferromagnet are nonnegative, including formal repetitions. Taking absolute coefficient values in the raw cubic square is therefore legitimate. Enlarging its sum to all six formal labels and iterating the finite pairing recursion gives

\[
E\left|\sum_{|S|=3}t_S\sigma_S\right|^2
\le M^2b_a^6E\left(\sum_{i\in B}\sigma_i\right)^6
\le15M^2b_a^6
\left(\sum_{i,j\in B}G_{ij}\right)^3
\le15M^2(Z_Bg_B)^3.
\tag{TS10}
\]

No independence of the spins or Gaussian moment identity is used. The middle inequality is the finite Ising upper pairing bound.

For the normal-ordering linear correction, the coefficient at σ_i is minus the sum of t_{ijk}G_{jk} over unordered pairs j,k outside i. Its absolute value is at most

\[
M b_a^3\sum_{\{j,k\}\subset B}G_{jk}
\le \frac{M b_a^3}{2}n_Bg_B.
\]

Its variance is accordingly bounded by C M²b_a⁶n_B³g_B³. The square of the sum of the three components is at most three times the sum of their squares. Consequently

\[
\boxed{\quad
E[P_{v_B}^2]\le C M^2
\left[Z_Bg_B+(Z_Bg_B)^3\right].
\quad}
\tag{TS11}
\]

Since |J_B|≤2(EX² E[P²])^(1/2)+E[P²]≤V_*+2E[P²], TS6, SR and Hölder imply

\[
\sup_{a,N}E_B|J_B(v_B)|^q<\infty
\quad\text{for each fixed }q>0.
\tag{TS12}
\]

The constant in this statement can depend on M and q. Thus TS12 alone is not a uniform bound for a dense sequence whose sup norms grow. The next step addresses exactly that problem.

## 4. Dense smooth trials: uniformity after the mesh limit

Let H=L²(ρ dz) and H₃=Sym³H. For fixed g,h in TS5, the random squared coefficient norm is

\[
A_{a,B}(g,h)=
b_a^2\sum_z\xi_z g(az)^2+
b_a^6\sum_{S\in\binom{\Lambda_a}3}\xi_S h(aS)^2.
\tag{TS13}
\]

It is independent of the outer spin box. Direct Riemann sums give

\[
E_B A_{a,B}(g,h)\longrightarrow
m(g,h):=\alpha\|g\|_H^2+\frac{\alpha^3}{6}\|h\|_{H_3}^2.
\tag{TS14}
\]

For the first term, π_zb_a²=αa²ρ_a(az), with ρ_a→ρ uniformly. For the cubic term, π_Sb_a⁶=α³a⁶ρ_a^{⊗3}; the unordered sum is one sixth of the ordered distinct-label sum. Bounded smooth input functions make the excluded repeated-cell contribution vanish. This explains both the profile and the factor 1/6 in TS14.

The variance of the linear term is at most C_g b_a⁴λ_a=O_g(a^p). For the cubic term use the exact nonnegative covariance

\[
\operatorname{Cov}(\xi_S,\xi_T)
=\pi_{S\cup T}(1-\pi_{S\cap T}).
\]

Only |S∩T|=1,2,3 contribute. Bounding the fixed h factors and summing the probabilities over their at most five, four or three distinct vertices gives

\[
\operatorname{Var}_B
\left(b_a^6\sum_S\xi_Sh(aS)^2\right)
\le C_h b_a^{12}(\lambda_a^5+\lambda_a^4+\lambda_a^3)
\le C_h a^p.
\]

Cauchy–Schwarz controls the covariance between the two parts. Hence

\[
\operatorname{Var}_B A_{a,B}(g,h)\le C_{g,h}a^p,\qquad
A_{a,B}(g,h)\longrightarrow m(g,h)\quad\text{in }L^2(P_B).
\tag{TS15}
\]

These statements are for each fixed smooth trial, without requiring their sup norms to stay bounded as an approximation index varies.

Now take any countable sequence of fixed smooth trials (g_j,h_j) with

\[
\sup_j m(g_j,h_j)\le L_0<\infty.
\tag{TS16}
\]

Choose one fixed L>L₀. For each fixed j, TS14–15 give P_B(A_{a,B}(g_j,h_j)>L)→0. On this event's complement, E[P²]≤L||Γ_B||, so

\[
|J_B(v_{j,B})|^2
\le8V_*L\|\Gamma_B\|+2L^2\|\Gamma_B\|^2.
\tag{TS17}
\]

On the event A>L, use Cauchy–Schwarz with TS12 at q=4. Its constant may depend on j, but j is fixed while a tends to zero. Thus

\[
\limsup_{a\downarrow0}\sup_N
E_B[|J_B(v_{j,B})|^2\mathbf1_{\{A>L\}}]=0
\quad\text{for each fixed }j.
\]

The first event is uniformly controlled by TS8. Therefore

\[
\boxed{\quad
\sup_j\ \limsup_{a\downarrow0}\sup_N
E_B|J_B(v_{j,B})|^2
\le C_{V_*,L_0}<\infty.
\quad}
\tag{TS18}
\]

The position of sup_j outside the mesh limsup is intentional. The theorem does not give sup_j sup_a control for arbitrary smooth approximating sequences. TS18 is exactly the uniformity needed by the following order of limits.

## 5. Complete inverse comparison with the correct order of cutoffs

Assume now 1<p<3/2. Let K_B be the linear/normal-cubic cross Gram and let s₂ be as above. The complete finite TC and NK inequalities give

\[
G_B\succeq\eta I,\quad
S_B\succeq c_3I,\quad
P_B(\|K_B\|>M)
\le\frac{C}{(M-\sqrt6s_2)^2},\quad M>\sqrt6s_2,
\tag{TS19}
\]

and, on the complementary event,

\[
r^T\Gamma_B^{-1}r
\le C_{\eta,c_3}(1+M^2)\|r\|^2.
\tag{TS20}
\]

Write F_B=E[X\mathcal V_B] and define

\[
Q_B=F_B^T\Gamma_B^{-1}F_B,\qquad
r_{j,B}=F_B-\Gamma_Bv_{j,B}.
\]

For the zero-dimensional mask use Q_B=0. Finite full support and the previous lower bounds justify every other inverse. Completion of the square gives the exact identity

\[
Q_B-J_B(v_{j,B})=r_{j,B}^T\Gamma_B^{-1}r_{j,B}\ge0.
\tag{TS21}
\]

Since Q_B is the squared norm of the projection of X onto the complete feature space, 0≤Q_B≤EX²≤V_* for each mask. Let E_M={||K_B||>M}. Applying TS20 on E_M^c and Q_B−J_B≤V_*+|J_B| on E_M gives

\[
\begin{split}
E_B[Q_B-J_B(v_{j,B})]
\le{}&C(1+M^2)E_B\|r_{j,B}\|^2\\
&+V_*P_B(E_M)
+(E_B|J_B(v_{j,B})|^2)^{1/2}P_B(E_M)^{1/2}.
\end{split}
\tag{TS22}
\]

No independence between the score and the bad-mask event is asserted.

The constants in TS18–19 are uniform in the outer free box. Thus any prescribed outer-box-first limits, or their upper/lower limits if not yet separately established, may be taken in TS22. After the mesh limsup, its final two terms are bounded uniformly in j by

\[
\frac{C V_*}{(M-\sqrt6s_2)^2}
+\frac{C_{V_*,L_0}}{M-\sqrt6s_2}.
\tag{TS23}
\]

Consequently, if a separately proved same-law residual theorem supplies

\[
\lim_{j\to\infty}\limsup_{a\downarrow0}\limsup_{N\to\infty}
E_B\|r_{j,B}\|^2=0,
\tag{TS24}
\]

then one may first keep M fixed and let j tend to infinity, and only then let M tend to infinity. If the fixed-trial scores also converge to J_j and J_j→Q_∞, TS21–23 squeeze the complete averaged optimum to Q_∞ in that outer-box-first order.

This is a conditional passage principle. TS24 and the fixed-trial score limits are not proved by this note. The point is that the passage no longer needs unproved optimizer coefficient budgets or a sup-norm-bounded dense core.

## 6. Dependencies, volume order and proof boundary

The exact source statements used above are:

- SR1–SR8 and the moment/bad-event deductions in its full review, published at b26971f2a0304ebd52324a9b2f9514b03d0babca as work/sparse-row-norm.md and work/review-sparse-row-norm.md. The adopted main blob is c9e9e7eb50a441dd914eb8ece2d5d3829bce50ae. The original frozen author is SHA256 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67. Root read both complete texts.
- CO4–CO8 and the repeated-label operator proof, same publication, work/overlapping-sixth-cumulants.md, blob 464fd562686ad8135344323ce828061b85775bac; frozen author SHA256 0233f3b2eb44f0760610ebca2b9d39232266be4a75285d3c09654d1800b93736. Root read the complete author and independent review.
- NK12–22 for the disjoint sixth-cumulant squared norm, and NK28–33 for the cross-Gram tail and complete inverse bound, published at c64b99d9bf778c90171b1febc2ddc0c763fab6b7, work/normal-ordered-kernel-notes.md, blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd. The root read the whole source and its complete review.
- TC's finite highest-degree Schur bound and the LP/SM finite linear lower bound, as used and explicitly reconstructed by the NK review. TC is published at a6e044821338edaaf3219505998759d73d82ac6e, work/top-degree-coercivity.md, blob be7bca1c15dbf8e7068a0b2c58477f6137893e6f. Root previously read the entire TC and its full review.
- The finite all-even pairing upper bound in TS10 follows by iterating the finite labelled recursion NK2. That recursion was derived from finite switching and retains repeated labels. It does not use a Gaussian limit or a higher-dimensional scaling theorem.

The [SR/CO publication](https://github.com/TheorySwampland/ising-model/commit/b26971f2a0304ebd52324a9b2f9514b03d0babca), [NK publication](https://github.com/TheorySwampland/ising-model/commit/c64b99d9bf778c90171b1febc2ddc0c763fab6b7) and [TC publication](https://github.com/TheorySwampland/ising-model/commit/a6e044821338edaaf3219505998759d73d82ac6e) identify these exact dependencies.

At fixed a the potential site and mask spaces are finite. For fixed deterministic source coefficients and target spin observables with the usual finite-volume moment convergence, their Gram entries, scores and strictly finite inverse expressions pass to the prescribed infinite free state before a varies. The uniform bounds proved here also make sense when only their displayed upper limits are used. No infinite-dimensional inverse or extra field-law subsequence has been introduced.

This note controls exceptional masks and the dense-trial approximation order for finite degree three. It proves neither the actual residual hypothesis TS24 nor the required same-law kernel limits. It does not establish the full nonlinear posterior, SG4b, a positive non-Gaussian amplitude, a fixed-power full field limit, or conformal covariance.


## Publication note

The preceding mathematical text is the reviewed frozen author object with only its opening status changed. Historical scratch paths and hashes identify the inputs used during derivation. The same-batch [continuous Gram](continuous-noisy-cubic-gram.md), [both cross actions](linear-cubic-cross-quadrature.md), [Wick/fourth actions](wick-fourth-action.md) and [trial-score passage](sparse-trial-score-stability.md) retain separate hypotheses and complete reviews. The full microscopic variational synthesis remains a separate result. No original fixed-power existence, strict non-Gaussian amplitude or conformal covariance is asserted here.
