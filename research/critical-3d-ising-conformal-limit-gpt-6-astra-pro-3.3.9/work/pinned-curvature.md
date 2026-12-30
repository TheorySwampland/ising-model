# The complete one-port pinned-curvature correction has a vanishing original-scale budget

**Unit:** Ising 3.3.9. **Batch:** 10. **Author:** multi_terminal. **Date:** 2026-10-09 UTC. Read-only peer checkpoint: 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. The [complete problem](../input/problem.md) remains open. This manuscript is to receive the designated separate nonauthor review.

The entire pinned-curvature correction in CCR4, including the previously unpaid bridge term CCR9, has an original-normalized upper bound \(O_f(\chi_{\lceil N\rceil}/N^3)\), hence \(O_f(N^{-1})\). The result is uniform over every fixed one-vertex branch decomposition of an actual finite subgraph, all its internal cycles, any number of branches and roots, arbitrary core size, and arbitrary monotone changes of the core. All physical source coefficients are retained or restricted, and every edge coefficient stays in \([0,\beta_c]\).

The new budget uses actual positive-pin conditional variances. Their sum is exactly the variance left after conditioning on the core spins. The pointwise GKS bound
\[
 0\le-\kappa_3(M\mid\sigma_u=+1)
 \le2\langle\sigma_uM\rangle
       \operatorname{Var}(M\mid\sigma_u=+1)
\]
then controls the full nonlinear magnetic correction, not only its cubic source-star lower term. A finite upper bound with constant two is sharp on a three-spin chain. This is a rigorous failure boundary for the remaining one-port proposal in CCR9. It gives no upper bound on the original fourth deficit or Binder ratio.

The other new conclusion concerns reuse: a collection of these corrections still vanishes whenever its explicitly defined quadratic source-overlap budget is \(o(N^3/\chi_{\lceil N\rceil})\). No permission to sum overlapping lower certificates is inferred from that numerical upper bound.

## 1. Finite positive-pin curvature: its upper bound and exact strictness criterion

Let \(C\) be a finite free zero-field pair Ising graph with finite nonnegative couplings. Zero couplings, disconnected graphs and repeated source labels are allowed. Let \(u\) be a marked vertex and \(M=\sum_xw_x\sigma_x\), where \(w_x\ge0\); the source is allowed to vanish. Set
\[
 F=\langle\sigma_uM\rangle_C,\qquad
 V=\langle M^2\rangle_C,\qquad
 b=-\kappa_{3,C\mid\sigma_u=+1}(M),\qquad
 c=\operatorname{Var}_{C\mid\sigma_u=+1}(M).
 \tag{PC1}
\]
Here the pin is the actual conditional spin law. Its density relative to the free law is \(1+\sigma_u\), because the free pin probability is exactly \(1/2\). Spin flip gives
\[
 E^+M=F,\qquad E^+M^2=V,\qquad
 E^+M^3=\langle\sigma_uM^3\rangle_C,
\]
\[
 c=V-F^2,\qquad
 b=3VF-\langle\sigma_uM^3\rangle_C-2F^3.
 \tag{PC2}
\]

The finite pair GHS input is the already adopted interface in [multi-terminal.md](multi-terminal.md), Section 1, and [collective-clock-response.md](collective-clock-response.md), Section 1. Its classical attribution remains Lebowitz, *GHS and other inequalities*, CMP 35 (1974), (1.8). Fixing \(\sigma_u=+1\) removes that site and induces only nonnegative neighbor fields \(J_{ux}\), so GHS contracts in every nonnegative unpinned source weight. A source at the pinned site is a constant and contributes no third cumulant. Thus \(b\ge0\). This manuscript does not claim a fresh audit of the primary GHS proof.

Ordinary zero-field GKS gives the upper bound, with no additional field inequality:
\[
 \begin{aligned}
 \langle\sigma_uM^3\rangle_C-FV
 &=\sum_{a,b',c'}w_aw_{b'}w_{c'}\,
   \operatorname{Cov}_C(\sigma_u\sigma_a,\sigma_{b'}\sigma_{c'})
 \ge0.
 \end{aligned}
\]
Every product is reduced by \(\sigma_x^2=1\) when labels repeat. GKS applies to the resulting spin products, including the constant product; in that case its covariance is zero. Therefore no distinct-label restriction has been inserted. Together with PC2,
\[
 \boxed{0\le b\le2F(V-F^2)=2Fc\le2FV.}
 \tag{PC3}
\]
This is also valid at \(F=0\), without division by \(F\). The looser bound \(b\le2FV\), or normalized \(Y\le2\), was already present in the peer positive-pin interface read in Section 7. Its use here is not claimed as a new general correlation inequality.

There is a useful independent finite lower term. Write \(m_x=E^+\sigma_x=G_C(u,x)\) for \(x\ne u\). GHS makes every contracted third-cumulant summand nonpositive, while
\(-\kappa_3^+(\sigma_x,\sigma_x,\sigma_x)=2m_x(1-m_x^2)\). Hence
\[
 \boxed{b\ge2\sum_{x\ne u}w_x^3\,G_C(u,x)
                                  [1-G_C(u,x)^2].}
 \tag{PC4}
\]
Repeated terms involving the constant pin vanish. In particular \(b>0\) if at least one unpinned positive source weight belongs to the positive-coupling component of \(u\). Its correlation with \(u\) is positive by a positive path and is strictly below one because all couplings are finite. Conversely, if that component carries no unpinned positive source, \(M\) under the pin is a constant plus a zero-field spin-flip-symmetric source on the other components, so its third cumulant is zero. This proves the exact finite strictness criterion.

For an original lattice subgraph and a retained positive path \(P:u\to x\), GKS and the finite degree-six conditional-energy bound give
\[
 G_C(u,x)\ge\prod_{e\in P}\tanh J_e,\qquad
 G_C(u,x)\le q:=\tanh(6\beta_c)<1\quad(x\ne u).
\]
Thus one explicit finite lower term is
\(2w_x^3(1-q^2)\prod_{e\in P}\tanh J_e\).
No uniform source-scale lower bound follows from this local strictness. The entire weighted correction built from such strict finite quantities is bounded in Sections 3--5.

## 2. The exact one-port reduction retains the true nonlinear magnetic fields

Use precisely the geometry of CCR1--CCR4. Let \(\Gamma_\pm\) be a common finite core vertex set with ordered pair coefficients \(0\le J_\Gamma^-\le J_\Gamma^+<\infty\). A fixed family of finite branches \(B_j\) meets the core only at its root \(r_j\); distinct branch interiors are disjoint, and there are no other cross edges. Each branch has finite nonnegative pair coefficients. Several roots may coincide. The core and each branch may have arbitrary internal cycles. All branch coefficients and physical source coefficients remain fixed during the core change.

Let \(H_\pm\) be the full graphs. Assign a physical root source weight to the core exactly once and write
\[
 M=\sum_{i\in\Gamma}w_i\sigma_i+\sum_jM_j,\qquad
 M_j=\sum_{x\in B_j\setminus\{r_j\}}w_x\sigma_x.
\]
The source is nonnegative. A branch is permitted to have zero source or a disconnected component. Define, in its own free zero-field law,
\[
 f_j=\langle\sigma_{r_j}M_j\rangle_{B_j},\quad
 V_j=\langle M_j^2\rangle_{B_j},\quad
 c_j=V_j-f_j^2,\quad b_j=-\kappa_{3,B_j\mid r_j+}(M_j),
\]
\[
 a_i=w_i+\sum_{j:r_j=i}f_j,\qquad
 b_i^{\rm core}=\sum_{j:r_j=i}b_j,\qquad
 \mathcal C=\sum_jc_j.
 \tag{PC5}
\]
All these quantities are fixed when core coefficients change.

At zero source field, a branch partition conditional on its root has the same value for either root sign. The core marginal is its actual free law. Conversely the free marginal on every \(B_j\) is also unchanged: the rest of the graph, attached to it only through \(r_j\), has equal conditional partition sums for the two signs. This uses zero field and actual one-port attachment, not a frozen marginal under a magnetic tilt.

To keep the real tilt explicit, put
\(\psi_j(h)=\log E_{B_j\mid r_j+}e^{hM_j}\),
\(A_j(h)=[\psi_j(h)+\psi_j(-h)]/2\), and
\(B_j(h)=[\psi_j(h)-\psi_j(-h)]/2\), where the function \(B_j(h)\) is distinguished from the branch graph. Conditional independence gives the exact CCR1 identity
\[
 E_{H_\pm}e^{hM}
 =e^{\sum_jA_j(h)}
 E_{\Gamma_\pm}\exp\!\left\{
 \sum_{i\in\Gamma}\sigma_i
 \left[hw_i+\sum_{j:r_j=i}B_j(h)\right]\right\}.
 \tag{PC6}
\]
It is valid for every real \(h\), and analytically near zero. All normalizing branch factors and the nonlinear fields are kept.

For completeness, expand
\(B_j(h)=hf_j-h^3b_j/6+O(h^5)\) and
\(A_j(h)=h^2c_j/2+h^4\kappa_{4,j}^+(M_j)/24+O(h^6)\).
With \(D=-\kappa_4\) and
\[
 \mathsf F_\pm(i)
 :=E_{H_\pm}(\sigma_iM)
 =F_{\Gamma_\pm,a}(i),
\]
the quadratic and fourth terms in PC6 give
\[
 V_{H_\pm}=V_{\Gamma_\pm}(a)+\mathcal C,\qquad
 D_{H_\pm}=D_{\Gamma_\pm}(a)
       +4\sum_jb_j\mathsf F_\pm(r_j)
       -\sum_j\kappa_{4,j}^+(M_j).
 \tag{PC7}
\]
The coefficient four comes from the cross term between \(ha\) and
\(-h^3b^{\rm core}/6\) in the core covariance quadratic form. No sign of the final pinned fourth-cumulant sum is used.

The displayed equality for \(\mathsf F_\pm\) can also be checked without a series. Under either actual full law,
\[
 E(M\mid\sigma_\Gamma)=\sum_i a_i\sigma_i,\qquad
 \operatorname{Var}(M\mid\sigma_\Gamma)=\mathcal C.
\]
The second equality follows because branch conditional variances do not depend on the sign of their respective root. The first gives the core/full root-response identity; the law of total variance gives the first formula in PC7.

Let \(d_i=\mathsf F_+(i)-\mathsf F_-(i)\ge0\), the sign following from core GKS with fixed \(a\ge0\). The exact complete nonlinear branch correction is
\[
 \boxed{\mathfrak B_H
 :=(D_{H_+}-D_{H_-})
       -[D_{\Gamma_+}(a)-D_{\Gamma_-}(a)]
 =4\sum_j b_jd_{r_j}\ge0.}
 \tag{PC8}
\]
The fixed pinned fourth cumulants disappear in the difference. Dropping them from an absolute \(D_H\) formula would still be invalid.

## 3. A sharp finite conditional-variance budget

The following bound is the new finite input.

**Theorem.** In the full scope of Section 2, with an empty branch sum and its displayed maximum both interpreted as zero,
\[
 \boxed{
 0\le\mathfrak B_H
 \le8\sum_j f_jc_jd_{r_j}
 \le2\sum_j\mathsf F_+(r_j)^2c_j
 \le2\left(\max_j\mathsf F_+(r_j)^2\right)\mathcal C.}
 \tag{PC9}
\]
It allows any number of branches or shared roots and all internal cycles.

**Proof.** PC3 applied to the actual free \(B_j\) and its actual root pin gives \(b_j\le2f_jc_j\), proving the first upper bound. In the full lower law, the contribution of \(M_j\) to \(E(\sigma_{r_j}M)\) is exactly \(f_j\), by the unchanged free branch marginal. Every other source contribution is nonnegative by GKS. Hence
\[
 \mathsf F_-(r_j)\ge f_j,\qquad
 0\le d_{r_j}\le\mathsf F_+(r_j)-f_j.
\]
For every nonnegative \(f_j\le\mathsf F_+(r_j)\),
\[
 f_jd_{r_j}
 \le f_j[\mathsf F_+(r_j)-f_j]
 \le\frac{\mathsf F_+(r_j)^2}{4}.
\]
Substitution proves the remaining inequalities. There is no division by a root response or conditional variance. \(\square\)

In particular the useful variance allocation is a literal variance:
\[
 \boxed{\mathcal C
 =V_{H_\pm}(w)-V_{\Gamma_\pm}(a)\ge0,\qquad
 \mathcal C\le\sum_jV_j\le V_{H_\pm}(w).}
 \tag{PC10}
\]
For the last inequality, each \(V_j\) is also \(E_{H_\pm}M_j^2\) by the true branch marginal. The \(M_j\) use mutually disjoint physical source terms; expanding the full nonnegative source variance adds a nonnegative core variance and nonnegative two-point cross terms. Thus summing branch variances does not multiply the available physical variance. The argument uses no Binder input.

The constant two in the second upper bound of PC9 cannot be decreased. Let the core contain \(r,z\), with the \(rz\) transmission changed from zero to \(s\in(0,1)\). Attach a single leaf \(x\) to \(r\) with fixed transmission \(t\in(0,1)\). Put source \(\alpha>0\) at \(x\), source \(\beta>0\) at \(z\), and zero at \(r\). Then
\[
 f=\alpha t,\quad c=\alpha^2(1-t^2),\quad
 b=2\alpha^3t(1-t^2)=2fc,\quad
 d_r=s\beta,\quad\mathsf F_+(r)=\alpha t+s\beta .
\]
Taking \(s\beta=\alpha t\) gives
\[
 \mathfrak B_H=8\alpha^4t^2(1-t^2)
              =2\mathsf F_+(r)^2c.
 \tag{PC11}
\]
This is a genuine three-spin free zero-field model and a finite-coupling change. It verifies finite sharpness analytically; it is not a growing-smooth-source example and does not assert sharpness of the eventual power of \(N\).

## 4. Uniform original-scale theorem, including arbitrary outer depth

Fix the prescribed critical free state on \(\mathbb Z^3\) and a nonzero
\(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\). For every sufficiently large **real** \(N\), put
\[
 w_N(x)=f(x/N),\quad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\left(\sum_xw_N(x)\sigma_x\right)^2,\quad
 F_N(x)=\sum_yw_N(y)G_c(x-y),\quad
 \Phi_N=\sup_{x\in\mathbb Z^3}F_N(x),\quad n=\lceil N\rceil.
\]
The already reviewed original inputs, stated as MT29--MT31 and CCR7, are
\[
 \chi_n=\sum_{\|x\|_\infty\le n}G_c(x),\qquad
 c_fN^3\chi_n\le V_N\le C_fN^3\chi_n,\qquad
 \Phi_N\le C_f\chi_n,\qquad \chi_n\le Cn^2.
 \tag{PC12}
\]
The all-vertex bound is essential: roots need not lie in the source support or within a fixed outer depth. Its convolution-square proof in MT30 was reread; no radial monotonicity or new critical exponent is assumed.

Let \(H_-\le H_+\) be any finite nearest-neighbor subgraphs of the original lattice in the geometry of Section 2. Every coefficient lies in \([0,\beta_c]\); only the core coefficients change. Use a common physical source \(0\le u_N(x)\le w_N(x)\), extended by zero away from the graph. Its restrictions on the branch interiors are the actual \(M_j\) above. The source may vanish entirely, and no division by its possibly zero finite variance is made.

The number of branches, all internal cycles, the core size, roots, outer volume, branch geometry and source restriction may depend arbitrarily on \(N\). The decomposition, branch couplings and physical source must remain fixed during each core change. Then
\[
 0\le\mathsf F_\pm(r_j)\le F_N(r_j)\le\Phi_N,\qquad
 0\le d_{r_j}
    =F_{\Gamma_+,a}(r_j)-F_{\Gamma_-,a}(r_j)
    =E_{H_+}\sigma_{r_j}M-E_{H_-}\sigma_{r_j}M.
 \tag{PC13}
\]
Indeed the finite/full equality was proved above. Original coupling and source monotonicity, followed by fixed-source free exhaustion, bound the actual full-graph response by \(F_N\). The effective weights \(a\) are not compared coordinatewise to \(w_N\); their equality to the real physical response is what makes the comparison valid.

Similarly,
\[
 \sum_jV_j\le V_{H_+}(u_N)\le V_N,\qquad
 \mathcal C\le V_N.
\]
Equivalently one can compare each free branch correlation to \(G_c\) and then use its disjoint physical source allocation. Both routes preserve every original source coefficient at most once.

**Original-scale theorem.** Uniformly over all such choices, for all sufficiently large real \(N\),
\[
 \boxed{
 0\le\frac{\mathfrak B_H}{V_N^2}
 \le\frac{2\Phi_N^2}{V_N}\,\frac{\mathcal C}{V_N}
 \le C_f\,\frac{\chi_{\lceil N\rceil}}{N^3}
 \le\frac{C_f}{N}\longrightarrow0.}
 \tag{PC14}
\]
This follows directly from PC9--PC13. The constants depend only on the fixed probe and the established original-model constants, not on the chosen finite graph or its outer depth. In particular taking a supremum over all admissible finite decompositions at each \(N\) still gives a quantity tending to zero.

For a fixed decomposition changed through any number of monotone core stages, the \(b_j\) remain fixed and the \(d_{r_j}\) telescope. Therefore PC14 also bounds the entire integrated extra clock derivative
\[
 4\sum_jb_j\int dF_{\Gamma,a}(r_j)
 =\int[dD_H-dD_\Gamma(a)].
\]
Piecewise differentiable core paths give the usual derivatives; arbitrary ordered endpoints already suffice. No estimate is asserted for reusing the same branch source under an unrelated later decomposition without a new allocation argument.

The core term \(D_{\Gamma_+}(a)-D_{\Gamma_-}(a)\) is not bounded by PC14. The absolute branch fourth cumulants in PC7 have no sign premise and were not discarded. Consequently PC14 is neither an upper bound on \(D_{H_+}\) nor an upper bound on the original \(K_N=D_N/V_N^2\).

## 5. The previous CCR9 target is now rigorously excluded in its full stated class

Take the bridge form of CCR5: a free graph \(C_j\), with source \(M_j\) and marked vertex \(u_j\), is attached to the core root \(r_j\) by a fixed edge of transmission \(t_j\in[0,1)\). Let
\[
 F_j=\langle\sigma_{u_j}M_j\rangle_{C_j},\qquad
 V_j^{C}=\langle M_j^2\rangle_{C_j},\qquad
 X_j=-\kappa_{3,C_j\mid u_j+}(M_j)\ge0.
\]
The actual density on \(C_j\) conditional on \(r_j=+1\) is \(1+t_j\sigma_{u_j}\), with normalizer one. Its first three moments give exactly
\[
 f_j=t_jF_j,\qquad
 c_j=V_j^C-t_j^2F_j^2,\qquad
 b_j=2t_j(1-t_j^2)F_j^3+t_jX_j.
 \tag{PC15}
\]
Thus, in the notation of the unchanged previous manuscript,
\[
 \mathfrak B_H=Q_H+V_N^2\mathcal A_N,\qquad Q_H\ge0,
\]
\[
 \boxed{
 0\le\mathcal A_N
 =\frac4{V_N^2}\sum_jt_jX_jd_{r_j}
 \le\frac{\mathfrak B_H}{V_N^2}
 \le C_f\frac{\chi_{\lceil N\rceil}}{N^3}
 \le\frac{C_f}{N}.}
 \tag{PC16}
\]
In particular \(\liminf_{N\to\infty,\ N\in\mathbb R}\mathcal A_N>0\) is impossible for every sequence in the actual graph/source class stipulated in CCR9. That earlier text correctly left the input unproved; PC16 is new evidence showing that this proposed input cannot hold under its stated allocation constraints. No previous frozen file is amended.

PC3 also gives the direct pointwise bound
\(X_j\le2F_j(V_j^C-F_j^2)\).
Together with \(\sum_jV_j^C\le V_N\), \(F_j\le\Phi_N\) and \(d_{r_j}\le\Phi_N\), it already yields the looser but sufficient
\(\mathcal A_N\le8\Phi_N^2/V_N\).
PC14 provides the sharper common proof for both the bridge term and arbitrary one-port branches.

The previously adopted FT1 lower transfer still says \(K_N\ge\mathcal A_N\). Combining this true lower transfer with PC16 does not bound \(K_N\) above. Nor do the finite strict positivity in PC4 or the sharp three-spin example pay an original positive amplitude.

## 6. A quantitative cost for aggregating repeated decompositions

There is a useful upper bound even before deciding whether a proposed sum is a valid lower certificate. At a fixed \(N\), take any finite collection of admissible one-port comparisons indexed by \(k\), all relative to the same original envelope \(w_N\), and nonnegative coefficients \(\theta_k\). Write \(v_{k,j}(x)\) for the physical source assigned to the interior of its branch \(j\), extended by zero. Suppose a number \(L_N\ge0\) satisfies the explicit coefficientwise quadratic allocation
\[
 \sum_{k,j}\theta_k\,v_{k,j}(x)v_{k,j}(y)
 \le L_N\,w_N(x)w_N(y)
 \quad\hbox{for every }x,y\in\mathbb Z^3.
 \tag{PC17}
\]
This is a condition on actual source coefficients. It contains no fourth cumulant, unknown Binder ratio or assumed positive amplitude.

By comparison of each free branch with the original two-point function and nonnegativity,
\[
 \sum_k\theta_k\mathcal C_k
 \le\sum_{k,j}\theta_kV_{k,j}
 \le\sum_{x,y}G_c(x-y)
              \sum_{k,j}\theta_kv_{k,j}(x)v_{k,j}(y)
 \le L_NV_N.
\]
Applying PC9 to each comparison yields
\[
 \boxed{
 0\le\frac{\sum_k\theta_k\mathfrak B_{H_k}}{V_N^2}
 \le\frac{2L_N\Phi_N^2}{V_N}
 \le C_fL_N\frac{\chi_{\lceil N\rceil}}{N^3}.}
 \tag{PC18}
\]
For a single physical source partition, PC17 holds with \(L_N=1\). It also holds with \(L_N=1\) for a convex combination with \(\sum_k\theta_k\le1\), since each individual branch partition contributes at most \(w_N(x)w_N(y)\).

Accordingly an aggregated nonnegative branch correction of size at least \(\varepsilon V_N^2\) would require
\[
 L_N\ge c_f\varepsilon\,\frac{N^3}{\chi_{\lceil N\rceil}}
       \ge c_f'\varepsilon N.
 \tag{PC19}
\]
When \(L_N=o(N^3/\chi_{\lceil N\rceil})\), every such numerical sum tends to zero after original normalization. A large overlap budget is only a necessary condition. PC18 does not prove that an arbitrary overlapping sum is paid by the original \(D_N\), or license changing the branch decomposition during a telescoping argument. That remains a separate lower-allocation question.

## 7. What the newly read positive-pin sources do and do not supply

Four peer artifacts of Ising 3.3.4 were read in full at the assigned checkpoint. Their laws and source roles differ from the separated branch allocation used above.

**PN, the native root law.** Its original marked sourced-plus-vacuum experiment is enlarged by coins on the first current alone. The ordinary FK law \(\phi\), the marked-root law \(Q_x\), and the genuine pinned spin law are distinguished exactly:
\(dQ_x/d\phi=T_x/F_x\), whereas pinning \(\sigma_x=+1\) leaves the FK marginal \(\phi\) unchanged. The reverse density is \(F_x/T_x\). Its conditional formula for the same pin curvature retains an adverse susceptibility-bias term. One cannot discard that term or move a positive part into the conditional expectation. These density and finite moment calculations were checked against the displayed formulas. None is needed in the proof of PC14.

**PG, the existing GHS scope.** It correctly identifies the genuine positive pin with nonnegative induced fields, includes repeated indices, and removes the positive part only after the relevant conditional expectation. Its root-average identity
\[
 E_\pi\frac{-\kappa^+_{3,x}(M)}{VF_x}
 =\frac{D(M)}{V^2}-\frac2{V^2}\sum_xw_xF_x^3,
 \qquad \pi_x=\frac{w_xF_x}{V},
\]
does not independently lower-bound that average. The standard sign and the normalized upper bound were already available in its predecessors. This manuscript reuses the established GHS interface, not a newly inferred theorem from the peer's source-reading claims.

**PD and its complete review.** PD supplies a nonnegative deletion-loss representation from the earlier complement and visit identities. Its additional target pair is independent of the original sourced-plus-vacuum record; the root in that target pair cannot be identified with the original first endpoint, which always belongs to the deleted component. Its normalized FK coupling kernel preserves the entire original two-current record. The target-removal part is bounded by the old star seed, while the loss between surviving targets remains unpaid. Its separate implementation using the actual exterior vacuum has the explicit \(V/W^2\) cost and is not the unchanged-target kernel. The displayed finite normalization and decomposition were checked; the existing review was read as one prior nonauthor review, not counted as a new review vote here.

These complete sources contain genuine fixed-source infinite-current/FK completion statements with credited predecessor hypotheses. Their F/ST/SCC/ADS ancestor proofs were not newly read here, so those completion statements are not adopted as premises of PC1--PC19. The present proof is finite-spin algebra followed only by the already reviewed original spin two-point comparisons and fixed-source free exhaustion.

There is no conflict with the peer's still-open whole-source pin average. That average gives the full source \(M\) to every possible root. Our source allocation \(\sum_jV_j\le V_N\) is unavailable when the same full variance is repeated at every root. Moreover the CCR attachment roots can have zero physical source weight and lie arbitrarily far away, whereas the peer's probability \(\pi\) uses roots of positive physical source weight. No change between those root laws has been assumed. PC14 excludes the particular one-port transfer mechanism, not every possible positive-pin mechanism.

## 8. Failure boundary, smallest remaining structures, and source record

The failed attempt in this batch was concrete: try to pay CCR9 using a stronger positive-pin third-cumulant input. Finite pin strictness is real, but PC3 and the physical conditional-variance allocation force its entire permitted transfer contribution to vanish. The failure does not rely on a guessed critical exponent, the sign of a mixed sixth cumulant, or a false many-bridge inequality. The three-bridge and original-\(\beta_c\) eight-bridge failures in MT28 remain untouched.

The unbounded part left in the exact one-port identity is the core's own fourth response \(D_{\Gamma_+}(a)-D_{\Gamma_-}(a)\). A second unexcluded geometry has a source-bearing branch meeting the retained core at at least two distinct vertices. Then its conditional zero-field partition factor generally depends on their relative signs; after a core change, the branch free marginal and the conditional-variance contribution need not be fixed. Mixed-sign endpoint pin sectors also prevent applying the one-positive-pin GHS contraction to every sector. Consequently the cancellation of the fixed fourth term and the variance identity used above cannot simply be copied to such a geometry.

Two ports alone are not a positive-scale input. If the completed graph is a cactus, or has maximum block rank \(o(\chi_n^{1/3})\), CCR10--CCR15 already rule out variance retention. A meaningful subsequent trial must retain a source-relevant interacting cyclic core or otherwise exhibit a new source allocation that avoids PC17--PC19. The concurrent core-response branch investigates finite multiport identities; none of its new statements is a premise here.

Actual reading and provenance for this manuscript are as follows.

| Object at the assigned peer checkpoint | Full bytes / LF | Git blob | Use |
|---|---:|---|---|
| [positive-pin-native-root-law-batch32.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/positive-pin-native-root-law-batch32.md) | 21,391 / 235 | f55948285b9d7fb6a81a44286c1e596763a02534 | Whole text; exact root-law and signed-response comparison |
| [positive-pin-ghs-existing-scope-batch32.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/positive-pin-ghs-existing-scope-batch32.md) | 11,423 / 103 | c5006e1a6b8233ba3c421ae549727f2d6ee1cea0 | Whole text; established GHS/pin scope and prior attribution |
| [positive-pin-deletion-loss-batch33.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/positive-pin-deletion-loss-batch33.md) | 25,457 / 285 | 67dbf5bb08c8f1d19bfa6acbc07e938842478168 | Whole text; finite event/deletion distinction, no amplitude adoption |
| Complete nonauthor PD review, fetched by [exact Git blob](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/6461bfe6ab8f8871e189649a38962686ab8f0815) | 27,120 / 266 | 6461bfe6ab8f8871e189649a38962686ab8f0815 | Whole text; existing proof and ancestor-use boundary |

Repository AGENTS.md, this unit's ENTRY.md, input/problem.md and input/README.md were reread in full. AGENTS2.md was not read. CCR's complete 369-LF manuscript and its complete existing root review were reread; their author/reviewer roles remain unchanged. MT29--MT31 and their full all-vertex convolution proof were reread for PC12--PC13, and the FT manuscript's Sections 1--2 were reread for the lower-transfer scope. A guessed local block-scale filename was absent; the actual boundary-scale file was located by filename search. This was a navigation failure, not a mathematical failure or an unverified theorem premise.

Root selected the CCR9 direction, supplied the peer checkpoint and requested explicit original-model quantifiers. The PC3, PC9 and PC14--PC19 derivations were developed by this author. Root's designated review will separately decide the new proof; no reviewer status is supplied by this author. Source claims made by PN/PG/PD authors or their reviewers are not counted as this author's own primary reading.

No mathematical program, enumeration, simulation or old checker was executed. The finite sharpness and all inequalities were checked analytically. Python was used through uv only for file identities; the cached peer blobs were preserved outside peer directories. Only the two assigned new pinned-curvature files are written in this unit, and no earlier freeze, README, other unit, branch or remote ref is modified.

The original non-Gaussian conformal-limit problem is still unresolved, including the independent positive critical amplitude, fixed pure-power normalization, complete real-mesh field limit and all Schwartz mixed moments, OS properties and clustering, smooth separated kernels, and full Möbius covariance. This batch contributes a sharp actual-law finite bound and a uniform original-scale exclusion that removes the remaining fixed one-port pinned-curvature proposal from the list of possible positive-amplitude inputs.
