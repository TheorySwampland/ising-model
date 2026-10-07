# An actual full-mask upper budget for the complete cubic improvement

2026-10-07 UTC. Ising 3.3.3. The complete non-author [review](review-full-mask-cubic-upper-budget.md) accepts FC1–FC25 and every ordered-limit paragraph. No mandatory mathematical or source repair was found.

This note bounds the complete degree-at-most-three improvement over the complete mask-linear projection in the original critical Ising model. No observed site is deleted. For the original bulk Gaussian-weighted independent mask, there are constants \(N_0,\alpha_0,C\) such that

\[
 0\le \mathcal Q_{\le3,N,\alpha}(X)
            -\mathcal Q_{\le1,N,\alpha}(X)
 \le C\alpha^3 E X^2,
 \qquad N\ge N_0,\quad \frac{N}{\lambda_N}\le\alpha\le\alpha_0.
\tag{FC1}
\]

Here \(N\) is real, \(X\) is any deterministic nonnegative summable linear spin source in the same original law, and the polynomial coefficients may depend arbitrarily on the complete observed mask. In particular the result applies to the original full Gaussian source normalized by its actual variance and to \(\alpha_N=N^{-1/4}\).

The result is an upper bound for the complete cubic class, not the full nonlinear posterior. It supplies no positive limiting fourth amplitude. The lower restriction on \(\alpha\) is retained; this argument does not prove the same uniform bound for every arbitrarily small positive strength.

## 1. Inputs, attribution, and one fixed original law

The law is the infinite-volume critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). All finite computations below can first be made in genuine free boxes with the original nonnegative coupling \(\beta_c\).

The imported labelled current inequality is

\[
 0\le-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 \le2\min\{G_{xi}G_{jk},G_{xj}G_{ik},G_{xk}G_{ij}\}.
\tag{FC2}
\]

Repeated marks, including \(x=i\), are allowed. Its exact recorded source is own work/normal-ordered-kernel-notes.md, NK3, at commit 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a, blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd. Its current-switching and repeated-leaf source attribution is retained. This is not a new correlation inequality.

The other imported finite theorem is the complete highest-degree cubic Schur lower bound TC3/TC12 in own work/top-degree-coercivity.md at the same commit, blob be7bca1c15dbf8e7068a0b2c58477f6137893e6f. For any finite observed subset and every set of coefficients on its unordered distinct triples,

\[
 \inf_{\ell\ {\rm linear}}
 E\left|\sum_{|S|=3}d_S\sigma_S-\ell\right|^2
 \ge c_3\sum_{|S|=3}|d_S|^2,\qquad
 c_3=2^{-21}e^{-108\beta_c}>0.
\tag{FC3}
\]

The lower bound persists after eliminating the entire observed linear space. It is not coercivity of the whole raw linear/cubic Gram matrix. Zero-field spin flip makes even degrees orthogonal to the odd space. Both FC2 and FC3 pass through fixed-site/source free-box limits. Their proofs were previously independently audited in this branch.

The actual Gaussian-mask geometry and the good-event construction are taken from peer 3.3.2 work/complete-mask-cubic-gain.md, CG1–14, blob 928d5da185b7ce6eddb3fa32dbb8e68ee253c194, fetched at commit 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9. The source-wide covariance and bubble inputs are work/bulk-gaussian-reveal-calibration.md, blob eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb. The exact CG good-event proof is reconstructed below with no forced sites, retaining its smaller prefactor.

The separately read peer work/complete-mask-relative-calibration.md, CM1–28, blob 5d294317a0bbc247aebcc3e14108e584c2c64622 at that same commit, gives a two-sided relative calibration for one particular scalar cubic trial over the original complete linear baseline. It does not give an upper bound for the complete cubic optimizer. The new combination here is the complete Schur bound, positive fourth-response contraction, the exact Bernoulli squared-row average including repeated indices, and the unforced CG bad-event probability.

The finite signed-source estimate was first derived in this branch's frozen scratch fourth-response-spectral-budget.md, SHA256 17bffd125e8d81c2e043d2b29472ee27126161115c6d2ec508d6dfc1ebf344a6. It is fully rederived here, so this note does not require treating an unpublished scratch conclusion as an imported theorem.

No Binder lower rate, scaling-limit field, power-law hypothesis, Gaussian record limit, DSS deletion estimate, or polynomial-degree invariance of a heat-bath generator is used to prove FC1.

## 2. The complete finite-mask polynomial spaces

Let \(X=\sum_x w_x^X\sigma_x\), with \(w_x^X\ge0\), and put
\(V_X=EX^2\), \(F_i=EX\sigma_i\ge0\). Start with finite target support and a finite observation set \(I\).

For each deterministic mask \(B\subset I\), let \(\mathcal P_{\le d}(B)\) be the span of all distinct spin monomials of degrees at most \(d\), with repeated powers reduced using \(\sigma_i^2=1\). Let \(P_{d,B}\) be its orthogonal projection in the actual spin \(L^2\) space and define

\[
 Q_{d,B}(X)=\|P_{d,B}X\|_2^2,\qquad
 \Delta_B(X)=Q_{3,B}(X)-Q_{1,B}(X).
\tag{FC4}
\]

All finite spin configurations on \(B\) have positive probability, so the distinct monomial Gram matrix is nonsingular. Empty masks have zero odd projection. Spin flip shows that constants and degree-two features add no projection of this odd target. Thus the only increment is obtained by adding every unordered distinct triple to the complete linear space.

For an independent random mask with its absent-site flags observed,
\(\mathcal Q_{\le d}(X)=E_B Q_{d,B}(X)\).
This is the optimum over all measurable mask-dependent polynomial coefficients with finite joint \(L^2\) norm. Indeed the spaces are a direct sum over the finite mask values, and orthogonal projection is performed independently in every mask. In particular,

\[
 0\le\Delta_B(X)\le V_X
\tag{FC5}
\]

for every mask, including masks on which a covariance control fails.

## 3. A signed-source response estimate on each good mask

Fix a nonempty deterministic \(B\) and write \(C_B=G_B-I\). Suppose its nonnegative off-diagonal row sums are at most \(q<1\). Then \(\|C_B\|_{\rm op}\le q\), even though \(C_B\) need not be positive semidefinite. Put
\(R_B=(I-C_B)^{-1}=\sum_{n\ge0}C_B^n\), which is entrywise nonnegative.

The exact linear regression coefficients are \(b=G_B^{-1}F_B\). Their signs are unrestricted. From \(b=F_B-C_Bb\), and then the nonnegative Neumann series, one gets

\[
 |b|\le R_BF_B.
\tag{FC6}
\]

Define the residual \(Y=X-\sum_{i\in B}b_i\sigma_i\) and the positive source envelope
\(X^+=X+\sum_{i\in B}|b_i|\sigma_i\). Its covariance vector on \(B\) satisfies

\[
 F^+=F_B+G_B|b|
 \le F_B+(I+C_B)R_BF_B
 =2R_BF_B.
\tag{FC7}
\]

This is a coefficient-envelope inequality in the same spin law, not a sign claim about \(G_B^{-1}\).

For a distinct triple \(S=\{i,j,k\}\), normal order by
\(\zeta_S=\sigma_i\sigma_j\sigma_k-G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i\).
Since \(Y\) is orthogonal to every observed spin,

\[
 E[Y\sigma_S]=E[Y\zeta_S]=\kappa_4(Y,\sigma_i,\sigma_j,\sigma_k)=:r_S.
\tag{FC8}
\]

The fixed sign of each positive-source fourth cumulant and the triangle inequality give
\(|r_S|\le-\kappa_4(X^+,S)\).
For any positive source \(Z\) with covariance vector \(F^Z\), FC2 gives
\[
 |\kappa_4(Z,i,j,k)|
 \le2\min(F_i^Z G_{jk},F_j^Z G_{ik},F_k^Z G_{ij}).
\tag{FC9}
\]

Multiply the first two bounds, sum over the ordered distinct triples and divide by six. Only at the last upper-bound step add nonnegative repeated-index terms. This yields

\[
 \sum_{|S|=3}|\kappa_4(Z,S)|^2
 \le\frac23\sum_{i,j,k\ {\rm distinct}}F_i^ZF_j^Z C_{ik}C_{jk}
 \le\frac23\|C_BF^Z\|_2^2.
\tag{FC10}
\]

Using FC7, entrywise positivity, and the commutation of \(C_B\) with its own resolvent, one obtains the crucial sharper form

\[
 \sum_{|S|=3}r_S^2
 \le\frac83\|C_BR_BF_B\|_2^2
 \le\frac8{3(1-q)^2}\|C_BF_B\|_2^2.
\tag{FC11}
\]

Replacing the right side prematurely by \(q^2\|F_B\|^2\) would lose the mask-averaged order needed below.

Let \(S_B\) be the cubic Gram Schur complement after eliminating all linear features. FC3 gives \(S_B\succeq c_3I\). Raw and normal-ordered cubic bases have the same complement, since they differ only by linear terms. Therefore the exact finite-dimensional projection formula and FC11 prove

\[
 \Delta_B(X)=r^TS_B^{-1}r
 \le A_q\|C_BF_B\|_2^2,\qquad
 A_q=\frac8{3c_3(1-q)^2}.
\tag{FC12}
\]

If there are fewer than three sites, the increment is zero and the inequality still holds. All estimates remain valid after passing to the original infinite spin law on fixed sites.

## 4. Independent masks: the repeated-index term is retained

Let independent mask probabilities on finite \(I\) be \(\pi_i\), put \(\Pi=\operatorname{diag}\pi_i\), \(C=G_I-I\), and define

\[
 \kappa=\|\Pi^{1/2}G_I\Pi^{1/2}\|_{\rm op},\qquad
 \beta_{\rm row}=\sup_i\sum_{k\ne i}\pi_kG_{ki}^2,\qquad
 S_F=\sum_i\pi_iF_i^2.
\tag{FC13}
\]

The joint covariance inequality \(FF^T\preceq V_XG_I\) implies
\(S_F\le\kappa V_X\).
The weighted \(C\) matrix is entrywise nonnegative and bounded by the weighted covariance. For any signed vector, taking its absolute value in the quadratic form proves
\(\|\Pi^{1/2}C\Pi^{1/2}\|_{\rm op}\le\kappa\).
This is an absolute-envelope norm argument, not an entrywise-to-Loewner comparison.

Because \(C_{kk}=0\), \(\xi_k\) is independent of the inner row sum. Expanding that row's exact second moment gives

\[
 \begin{split}
 E_B\|C_BF_B\|_2^2
 ={}&\sum_k\pi_k\left(\sum_i\pi_iC_{ki}F_i\right)^2\\
 &+\sum_{k,i}\pi_k\pi_i(1-\pi_i)C_{ki}^2F_i^2\\
 \le{}&(\kappa^2+\beta_{\rm row})S_F
 \le(\kappa^3+\beta_{\rm row}\kappa)V_X.
 \end{split}
\tag{FC14}
\]

The second line is the genuine repeated-index Bernoulli contribution. It must not be replaced by a product with \(\pi_i^2\) or discarded as a forbidden feature collision. The original features remain distinct triples; this repetition was introduced by the valid upper bound FC10.

For the event
\(\mathsf G_q=\{\max_{k\in B}\sum_{i\in B\setminus k}G_{ki}\le q\}\),
FC5 and FC12 imply the general finite estimate

\[
 E_B\Delta_B(X)
 \le V_X\left[
 A_q(\kappa^3+\beta_{\rm row}\kappa)
 +P(\mathsf G_q^c)\right].
\tag{FC15}
\]

This compares the original complete polynomial spaces directly. It neither deletes features nor compares an original optimum with a retained optimum.

## 5. Original bulk Gaussian mask and spectral inputs

Now use real \(N\), and retain the peer's exact original mask:

\[
 w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
 \lambda_N=\sum_xw_xG(x),\quad
 \pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N}.
\tag{FC16}
\]

The covariance \(G\), \(\lambda_N\), and all mask probabilities are those of the original infinite state and do not change with a finite free-box approximation. The actual source/infrared/susceptibility estimates give, for one common real tail,

\[
 W\asymp N^3,\quad
 cN^{4/3}\le\lambda_N\le CN^2,\quad
 (G*w)(z)\le\lambda_N,\quad
 \sup_z\sum_xw_xG(z-x)^2\le CN.
\tag{FC17}
\]

The stronger known \(\lambda_N/N^{4/3}\to\infty\) is not needed in the estimates below. The lower power is inherited from the original-unit susceptibility theorem, through the credited peer Gaussian comparison; no new susceptibility rate is claimed.

The positive weighted kernel \(\sqrt wG\sqrt w\) has Schur weight \(\sqrt w\), since its action on that weight is at most \(\lambda_N\sqrt w\). It therefore has operator norm at most \(\lambda_N\). Since \(\pi_i\le\alpha w_i/\lambda_N\), the quantities in FC13 on every finite observation window satisfy

\[
 \kappa\le\alpha,\qquad
 \beta_{\rm row}\le C\alpha N/\lambda_N,\qquad
 m:=\sum_x\pi_x\le\alpha W/\lambda_N<\infty.
\tag{FC18}
\]

Finite free-box covariances are entrywise dominated by \(G\), so the same upper bounds apply there with the original probabilities fixed.

## 6. The unforced good-event probability

Set \(\eta=\frac12\operatorname{sech}^2(6\beta_c)\), \(q_0=1-\eta/2\) and \(R=\lceil N^{1/12}\rceil\). The proof of CG10 is used with no forced sites. We give the smaller prefactor explicitly rather than using its coarse \(m+3\) bound.

Call a selected root locally bad if it has at least two other selected sites within max-norm distance \(R\). The total probability mass of potential selected neighbors in such a ball is at most
\(v_R=C\alpha R^3/\lambda_N\).
Counting ordered distinct root-neighbor-neighbor triples and applying independence gives

\[
 P(\text{some selected root is locally bad})\le Cm v_R^2.
\tag{FC19}
\]

For any potential root \(z\), let
\(Z_z=\sum_{|x-z|_\infty>R}\xi_xG(z-x)\).
The root bit does not enter \(Z_z\), so conditioning on its selection changes none of its terms. Its mean is at most \(\alpha\), and each summand is at most \(C/R\). Choose \(s=R/C_0\) so \(sG(z-x)\le1\) on the far range. Independence and \(e^u-1\le(e-1)u\) on \([0,1]\) give
\[
 \log E e^{sZ_z}\le(e-1)s\alpha.
\tag{FC20}
\]

Choose one fixed \(\alpha_0\le\eta/[16(e-1)]\). Then
\(P(Z_z>\eta/4\mid \xi_z=1)\le e^{-cR}\).
On the complement of the local-bad event there is at most one near neighbor, whose correlation is at most \(1-\eta\) by the finite covariance lower bound. If also \(Z_z\le\eta/4\), its whole row is at most \(1-3\eta/4<q_0\).

Union over the selected roots, weighting each potential root by its inclusion probability. This proves, for the original full mask or any observation restriction,

\[
 P(\mathsf G_{q_0}^c)
 \le Cm[(\alpha R^3/\lambda_N)^2+e^{-cR}]
 \le C\left[
 \frac{\alpha^3WR^6}{\lambda_N^3}
 +\frac{\alpha W}{\lambda_N}e^{-cR}\right].
\tag{FC21}
\]

No conditional Palm contribution adds a constant three here. Both the near and far estimates have the actual factor \(m\). All estimates are uniform for \(0<\alpha\le\alpha_0\); no rare-mask assumption is used.

## 7. The complete original cubic upper bound

Insert FC18 and FC21 into FC15. On one common real-scale tail, for every \(0<\alpha\le\alpha_0\),

\[
 \begin{split}
 \mathcal Q_{\le3}(X)-\mathcal Q_{\le1}(X)
 \le CV_X\left[
 \alpha^3+\frac{\alpha^2N}{\lambda_N}
 +\frac{\alpha^3WR^6}{\lambda_N^3}
 +\frac{\alpha W}{\lambda_N}e^{-cR}\right].
 \end{split}
\tag{FC22}
\]

This is an absolute upper bound for the complete original polynomial optimum, with all mask-dependent coefficients allowed. The same bound holds uniformly in finite observation windows before the ordered passage below.

If \(N/\lambda_N\le\alpha\le\alpha_0\), the second term is at most \(\alpha^3\). By FC17 and \(R\asymp N^{1/12}\),

\[
 \frac{WR^6}{\lambda_N^3}\le CN^{-1/2},\qquad
 \frac{W}{\lambda_N\alpha^2}e^{-cR}
 \le\frac{W\lambda_N}{N^2}e^{-cR}
 \le CN^3e^{-cN^{1/12}}.
\tag{FC23}
\]

The last two coefficients are bounded, and even vanish, with one scale threshold independent of \(\alpha\). This proves FC1. The interval is nonempty for every sufficiently large real \(N\), since \(N/\lambda_N\le CN^{-1/3}\to0\). In particular \(\alpha_N=N^{-1/4}\) lies in it eventually, and

\[
 0\le\mathcal Q_{\le3,N,\alpha_N}(X)
              -\mathcal Q_{\le1,N,\alpha_N}(X)
 \le CN^{-3/4}EX^2.
\tag{FC24}
\]

The constant is independent of the deterministic positive target coefficients. They may depend on \(N\), provided each fixed-scale source is summable and all quantities refer to the same original law.

## 8. Fixed-scale construction and outer/source/window limits

For finite source support and observation window, first work in a genuine finite free box. FC2–3, Schur projection, covariance rank-one bounds and the Bernoulli expansion are finite statements. Use the original \(G\), \(\lambda_N\) and probabilities in the definition of the good rule. Finite-box \(G_H\le G\) makes that rule sufficient for the row bound on \(G_{H,B}-I\), and all spectral upper budgets remain valid by positive domination. No threshold-crossing continuity of a changing finite-box good event is assumed.

At fixed source/window and fixed \(N,\alpha\), free-box moments converge to the original moments. Each finite Gram matrix is nonsingular in the limit, so its finite projections converge. Source variance is bounded by its original value. This establishes the fixed-window inequality in the original law.

For a nonnegative \(\ell^1\) source, remove a deterministic finite-support cutoff at this fixed scale. The omitted spin sum has absolute value at most its coefficient \(\ell^1\) tail, so it tends to zero in \(L^2\). Projection contraction and Cauchy–Schwarz pass both projection energies, uniformly in the mask; the original source variance is retained. No changing block or finite-volume normalization is introduced.

Finally increase the observation window under one coupling of the full independent mask. Because \(\sum\pi_x<\infty\), the full realized mask is finite almost surely, and eventually every selected site belongs to the window. The complete polynomial spaces, their Gram matrices and the original-covariance good indicator then agree exactly. Their energies are bounded by \(V_X\), and FC5 dominates the increment. Thus dominated convergence passes to the complete full-mask optimum. No moment bound on an optimizer's coefficients is required.

Equivalently the annealed spaces are direct sums over the countably many finite masks. Their maskwise orthogonal projections define an admissible joint \(L^2\) predictor because each projection energy is at most \(V_X\). This justifies the complete-class interpretation in FC4 without a hidden uniform coefficient bound.

Only after these fixed-\(N,\alpha\) passages are the all-real-scale estimates and varying-strength interval used. No uniform outer-volume exhaustion rate or simultaneous box/scale limit is asserted.

## 9. Relation to the earlier scalar calibration and remaining questions

For the particular normalized original Gaussian source \(X_N=M_w/\sqrt{V_N}\), CM26 supplies a scalar trial inside the same complete cubic class. On the common interval above, its gain is comparable to \(\alpha^3B_N^2\), where \(B_N=-\kappa_4(X_N)\), while FC1 bounds the complete gain from above by \(C\alpha^3\). Thus the two distinct statements can be combined as

\[
 c\alpha^3B_N^2
 \le\mathfrak G_{N,\alpha}
 \le\mathcal Q_{\le3,N,\alpha}(X_N)
        -\mathcal Q_{\le1,N,\alpha}(X_N)
 \le C\alpha^3.
\tag{FC25}
\]

The lower side retains CG/CM authorship and their Binder-rate input. The upper side FC1 uses neither that rate nor a nonzero lower bound on \(B_N\). It is not a relative upper bound by \(\alpha^3B_N^2\).

For \(\alpha<N/\lambda_N\), the term \(\alpha^2N/\lambda_N\) in FC22 need not be \(O(\alpha^3)\). Its origin is the genuine Bernoulli repeated-index term in FC14 after the response norm was enlarged. The argument therefore does not claim the all-strength conclusion. Recovering a sharper distinct-triple cancellation would require another proof.

The complete nonlinear posterior can improve beyond degree three. FC1 does not replace its existing \(O(\alpha^2)\) bound by \(O(\alpha^3)\), does not give a uniform polynomial-degree tail, and does not identify the microscopic boundary sigma-field with a continuum trace. The proof controls each original mask directly, so it avoids the invalid inference from a small deletion loss to closeness of polynomial optima.

All conclusions remain compatible with \(B_N\to0\). The original non-Gaussian conformal scaling limit, pure-power normalization, full-law uniqueness and special conformal covariance remain unresolved.


## Adoption provenance

The reviewed 341-line author object has 19,292 bytes, SHA256
eca56a1d5738f9f43cd72a8b3d3e2827197c29849676a29454b80abd6b57d460,
Git blob e536ebc00aecada06cbb7466234976b5b0cc1c6c. Root read it and
the complete 167-line non-author review in full and reconstructed
the finite Schur, signed-envelope, Bernoulli and bad-mask steps.
Adoption changes only the opening status and adds this section.
All mathematics from FC1 through FC25 and all limit orders are unchanged.
The [source audit](../input/full-cubic-source-audit.md) and
[exact manifest](../input/full-cubic-source-manifest.json) preserve
the two complete CG/RT and CM intake records and each reader's
actual source scope. They also separate the later conditional
boundary criterion from the inputs to this theorem.
