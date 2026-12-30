# Annealed plane vacancies: an exact Ising representation and variance collapse

第64批经[完整非作者审稿](../../../../work/review-annealed-vacancy-comparison-and-variance-collapse.md)采用。下文待审状态保留原冻结历史；数学正文保持，AV23? 的平均 screen 零尾仍开放。[来源与量词](../../../annealed-vacancy-source-audit.md)。

2026-10-08 UTC. Ising 3.3.3. Author: review_native_initial_cost. Root requested continuation of PS9?, then requested a complete account after the author independently supplied the vacancy density comparison, two-spin representation and fourth-moment identity. Root has not supplied a new mathematical step in this manuscript. This is an author candidate for complete independent review; every earlier frozen manuscript remains unchanged.

The original independent plane-deletion screen is bracketed by a distinct annealed vacancy model at two constant-related doses. At sufficiently small single-site vacancy activity, that annealed model is exactly a finite pair-ferromagnetic Ising model with two spins at each diluted site. The established fourth-clock comparison then gives a quantitative collapse of the deleted-domain bulk variance under the annealed mask, conditional on the original SQ Binder defect tending to zero. The averaged cross covariance still requires a large-dose estimate.

## 1. Normalized free partitions and the two mask laws

Let \(V\) be a finite graph with zero field, finite nonnegative pair couplings \(J_{xy}\), and a set \(I\subset V\) eligible for deletion. Suppose
\[
\sum_{y:y\sim i}J_{iy}\le L\quad(i\in I),\qquad
K_L=\cosh L .
\tag{AV1}
\]
For an induced \(U\subset V\), use the normalized spin partition and its free spin law
\[
\bar Z_U=2^{-|U|}\sum_{\sigma\in\{\pm1\}^{U}}
 e^{\sum_{xy\in E(U)}J_{xy}\sigma_x\sigma_y},
\qquad \bar Z_\varnothing=1.
\]
These are normalized spin partitions, not unnormalized spin sums or a silently altered current convention.

Fix \(q_i\ge0\) and \(\alpha\ge0\), and put \(r_i=\alpha q_i\), \(\pi_i=r_i/(1+r_i)\). Let \(\Pi_\alpha\) be the original independent law of \(B\subset I\) with these deletion probabilities. Define
\[
R_V(B)=\frac{\bar Z_{V\setminus B}}{\bar Z_V},
\qquad
\widehat\Pi_{\alpha,V}(B)
=\frac{\Pi_\alpha(B)R_V(B)}
       {E_{\Pi_\alpha}R_V(B)} .
\tag{AV2}
\]
The hat denotes this annealed mask law only; it is unrelated to the collision-conditioned current law used in LQ/OI. A zero \(r_i\) forces \(i\notin B\) in both mask laws.

For \(i\notin A\), summing its spin gives the exact one-site quotient
\[
\frac{\bar Z_{V\setminus A}}{\bar Z_{V\setminus(A\cup\{i\})}}
=E^{\mathrm f}_{V\setminus(A\cup\{i\})}
 \cosh\!\left(\sum_{\substack{j\sim i\\j\notin A}}J_{ij}\sigma_j\right)
\in[1,K_L].
\tag{AV3}
\]
The \(2\) from summing \(\sigma_i\) is canceled by its normalized spin factor \(1/2\). In particular \(K_L^{-|B|}\le R_V(B)\le1\), by any successive deletion order.

Conditional on all other flags having deleted set \(A\subset I\setminus\{i\}\), the annealed vacancy odds are exactly
\[
\frac{\widehat\Pi(i\in B\mid B\setminus\{i\}=A)}
     {\widehat\Pi(i\notin B\mid B\setminus\{i\}=A)}
=r_i\,\frac{\bar Z_{V\setminus(A\cup\{i\})}}
               {\bar Z_{V\setminus A}}
\in[r_i/K_L,r_i].
\tag{AV4}
\]
This keeps the actual partition ratio; it does not assert that the annealed flags are independent.

These full conditional bounds imply a coupling
\[
B_{\alpha/K_L}^{\mathrm{ind}}
\subset B_{\alpha}^{\mathrm{ann}}
\subset B_{\alpha}^{\mathrm{ind}}.
\tag{AV5}
\]
For completeness, enumerate \(I\). After conditioning only on previously sampled flags, the next annealed conditional probability is an average of its full conditional probabilities, hence still lies between \(r_i/(K_L+r_i)\) and \(r_i/(1+r_i)\). A common independent uniform at each step generates the correct sequential annealed law between the two independent Bernoulli arrays. No association property of the mask law is needed.

Let \(c,d\) be nonnegative deterministic coefficients on \(V\), with coefficients at deleted vertices extended by zero. Put
\[
C_B(c,d)=G^{\mathrm f}_{V\setminus B}
 \left(\sum_{x\notin B}c_x\sigma_x,\sum_{y\notin B}d_y\sigma_y\right),
\quad
\mathcal D_{\alpha,V}=E_{\Pi_\alpha}C_B,\quad
\mathcal A_{\alpha,V}=E_{\widehat\Pi_{\alpha,V}}C_B.
\]
GKS and the nonnegative coefficients make \(C_B\) decrease as \(B\) increases. Therefore
\[
\boxed{\quad
\mathcal D_{\alpha,V}\le\mathcal A_{\alpha,V}
\le\mathcal D_{\alpha/K_L,V}.
\quad}
\tag{AV6}
\]
Neither \(r_i\le1\) nor a reflection is needed for AV2–AV6.

## 2. The annealed spin law is an exact site-vacancy model

At \(i\in I\), let the independent reference variable \(S_i\) have probabilities
\[
\rho_i(1)=\rho_i(-1)=\frac1{2(1+r_i)},\qquad
\rho_i(0)=\frac{r_i}{1+r_i};
\tag{AV7}
\]
outside \(I\), use a fair \(\pm1\) variable. Tilt their product law by
\(e^{\sum_{xy}J_{xy}S_xS_y}\).
If \(\Xi\) is its normalizer, then directly summing by \(B=\{i:S_i=0\}\) gives
\[
\Xi=\sum_{B\subset I}\Pi_\alpha(B)\bar Z_{V\setminus B},
\qquad
\mathbb P(B)=\widehat\Pi_{\alpha,V}(B),
\qquad
(S_x)_{x\notin B}\mid B\sim\mu^{\mathrm f}_{V\setminus B}.
\tag{AV8}
\]
Spins at \(B\) are zero, not signed hard pins; no pin-induced field is present. Thus \(\mathcal A_{\alpha,V}\) is precisely the covariance of the two linear \(S\)-observables with coefficients \(c,d\) in this annealed spin law. All means vanish by global spin flip.

Here is a finite pair-Ising realization when
\[
0\le r_i\le1\quad(i\in I).
\tag{AV9}
\]
For each \(i\) with \(r_i>0\), introduce two Ising spins \(\tau_i,\tau_i'\) and set
\[
S_i=\frac{\tau_i+\tau_i'}2,\qquad
J_i^{\mathrm{int}}=-\frac12\log r_i\ge0.
\tag{AV10}
\]
Retain one ordinary spin when \(r_i=0\) or \(i\notin I\). A pair with its internal interaction \(J_i^{\mathrm{int}}\tau_i\tau_i'\), before the physical interactions are added, gives total weight \(e^{J_i^{\mathrm{int}}}\) to each aligned value and \(2e^{-J_i^{\mathrm{int}}}\) to the two configurations with \(S_i=0\). Dividing by \(2e^{J_i^{\mathrm{int}}}+2e^{-J_i^{\mathrm{int}}}\) proves AV7 exactly. The internal normalized partition is \(\cosh J_i^{\mathrm{int}}\).

Every original edge between two paired sites becomes four edges of coupling \(J_{ij}/4\); an edge between a paired and an ordinary site becomes two edges of coupling \(J_{ij}/2\); an edge between two ordinary sites keeps its coupling. All these are nonnegative. Together with the internal edges, their interaction is exactly
\[
\sum_{ij}J_{ij}S_iS_j+\sum_{i:r_i>0}J_i^{\mathrm{int}}\tau_i\tau_i'.
\tag{AV11}
\]
The normalized partition of this expanded Ising graph is \(\Xi\prod_{i:r_i>0}\cosh J_i^{\mathrm{int}}\); the extra factor cancels from every normalized observable.

A source \(X_f(S)=\sum_x f_xS_x\) uses coefficients \(f_i/2,f_i/2\) at the two spins of a paired site, and \(f_i\) at an ordinary site. Conditional on the vacancy mask it is exactly \(X_{f,V\setminus B}\), with the original \(f\) restricted and zero-extended. This includes sources supported on the plane itself. Replacing its paired coefficients by \(f_i,f_i\) would give the wrong source and is not done.

At \(r_i=1\), the internal coupling is zero, which is allowed. At \(r_i=0\) the single-spin definition gives exact identification without an infinite finite-graph coupling; it also agrees with the \(r_i\downarrow0\) limit. At \(\alpha=0\) the whole construction is the original graph and the empty mask. AV9 is a sufficient range for a pair-ferromagnetic representation; the fourth-order conclusions below are not asserted from this representation when an internal coupling would be negative.

## 3. The fourth-clock input and the exact variance identity

For a nonnegative source \(f\), define
\[
V_B(f)=E^{\mathrm f}_{V\setminus B}X_{f,V\setminus B}^2,\quad
D_B(f)=-\kappa^{\mathrm f}_{4,V\setminus B}(X_{f,V\setminus B}),\quad
D_{\mathrm{ann}}(f)=-\kappa_{4,\mathrm{ann}}(X_f(S)).
\tag{AV12}
\]
All fourth powers expand with nonnegative source coefficients and retain repeated physical labels.

The specific input is CLK16: on a finite zero-field pair-Ising graph, if \(J_e\ge|\kappa_e|\), the fourth Ursell functions satisfy \(|U_\kappa(x_1,x_2,x_3,x_4)|\le-U_J(x_1,x_2,x_3,x_4)\), including coincidences. Its complete finite-group/normalized-clock proof and complete review were reread for this manuscript. In particular, the fourth deficit is nonnegative and increases with nonnegative couplings. No general higher-order cumulant theorem or signed-coupling differentiation is imported.

Apply this comparison to the expanded graph of AV10–AV11, with fixed nonnegative source coefficients just specified. Increase each finite internal coupling to \(T_i\ge J_i^{\mathrm{int}}\). As all \(T_i\to\infty\), unequal pairs are suppressed, and the aligned configurations are in one-to-one correspondence with original spin configurations on \(V\). The physical couplings sum to the original \(J_{ij}\), and the paired source coefficients sum to \(f_i\). Finite normalized moments therefore converge to the original moments. The common factors \(e^{\sum_iT_i}\) cancel. The fourth-clock bound gives
\[
0\le D_{\mathrm{ann}}(f)\le D_\varnothing(f).
\tag{AV13}
\]
The same fourth-clock comparison, cutting edges incident to \(B\) and retaining only surviving source coefficients, gives \(0\le D_B(f)\le D_\varnothing(f)\). Adding the discarded nonnegative terms in the original four-source sum justifies the final inequality. Isolated removed spins have zero source coefficients, so they add no spurious fourth-deficit term.

Now use the actual conditional law in AV8. The conditional means are zero, and
\[
E_{\mathrm{ann}}X_f(S)^2=E_{\widehat\Pi}V_B(f),\qquad
E_{\mathrm{ann}}X_f(S)^4
=E_{\widehat\Pi}\{3V_B(f)^2-D_B(f)\}.
\]
Negate the fourth-moment expression and add three times the square of the second-moment expression, with that square outside the mask expectation. This yields the exact three-term identity
\[
\boxed{\quad
D_{\mathrm{ann}}(f)
=E_{\widehat\Pi}D_B(f)
-3\operatorname{Var}_{\widehat\Pi}(V_B(f)).
\quad}
\tag{AV14}
\]
In particular, under AV9,
\[
\boxed{\quad
0\le3\operatorname{Var}_{\widehat\Pi}(V_B(f))
=E_{\widehat\Pi}D_B(f)-D_{\mathrm{ann}}(f)
\le D_\varnothing(f).
\quad}
\tag{AV15}
\]
For a zero source all terms vanish. The variance here is under the annealed mask \(\widehat\Pi\), not the original independent mask \(\Pi\).

## 4. Fixed-scale free limits and the complete countable mask

Return to the prescribed nearest-neighbor critical free state on \(\mathbb Z^3\), with \(P=\{x_1=0\}\) and \(L=6\beta_c\). Fix one real scale \(R\) and deterministic \(q_i\ge0\) on \(P\) with \(\sum_iq_i<\infty\). Use the original infinite-state \(q_i\) and source coefficients in every finite approximation. No free-box normalization is substituted for them.

First keep a finite observation window \(I\subset P\), and exhaust by finite free boxes containing \(I\). For a fixed \(B\subset I\), AV3 expresses \(R_V(B)\) as a product of finitely many reciprocal local expectations in successively deleted free graphs. Each such free state has its standard GKS exhaustion limit; the local cosh observable is bounded and its expectation is at least one. Hence
\[
R(B):=\lim_{V\uparrow\mathbb Z^3}R_V(B)
\quad\hbox{exists,}\qquad
K_L^{-|B|}\le R(B)\le1,\qquad R(\varnothing)=1.
\tag{AV16}
\]
The value is independent of the chosen finite deletion order, since the finite quotients are. This is a limit of finite partition quotients; no infinite partition function is defined.

For a nonnegative summable source \(f\), set \(W=\sum_xf_x<\infty\). Uniformly in deleted sets, \(|X_{f,V\setminus B}|\le W\). Source truncation gives uniform convergence of second and fourth moments, with errors at most \(2W\sum_{\mathrm{tail}}f_x\) and \(4W^3\sum_{\mathrm{tail}}f_x\), respectively. Thus finite source cutoffs can first be passed through the free limits and then removed. The finite family of mask probabilities converges by AV16 with a strictly positive denominator, so AV6 and AV13–AV15 pass at fixed \(I,R\).

Under the original full independent mask, \(B\) is finite almost surely: \(\sum_i\pi_i\le\alpha\sum_iq_i<\infty\). Its empty-set probability is \(\prod_i(1+r_i)^{-1}>0\). Define the full annealed mask explicitly on this countable set of finite subsets:
\[
\widehat\Pi_{\alpha,R}(B)
=\frac{\Pi_{\alpha,R}(B)R(B)}
       {E_{\Pi_{\alpha,R}}R(B)}.
\tag{AV17}
\]
Its denominator is at least \(\Pi_{\alpha,R}(\varnothing)>0\), and it too has finitely many vacancies almost surely. All absence flags are part of these mask laws.

To pass observation windows, couple \(B_n=B\cap I_n\) on the original independent flags. Almost surely \(B_n=B\) for all sufficiently large \(n\), since \(B\) is finite. Thus \(R(B_n)\to R(B)\), and \(0<R(B_n)\le1\). Dominated convergence passes the normalizers and the reweighted probabilities. Equivalently the finite-window mask laws, embedded as full masks with no outside vacancy, converge in total variation, since the original tail-flag probability tends to zero and the annealed normalizers tend to a positive value.

After the free outer limit, conditional on each finite \(B\) the spin law is the same prescribed free state on \(\mathbb Z^3\setminus B\). The preceding mask convergence therefore also passes its joint mask/spin mixture; it does not claim total-variation convergence of whole finite-volume spin configurations to an infinite spin field. The \(W^2,W^4\) bounds pass all terms of AV14–AV15. AV6 passes for summable nonnegative \(c,d\) in exactly the same way. This constructs the full annealed model as the stated ordered limit of the finite models and, under \(\alpha q^*\le1\), their pair-ferromagnetic realizations. No new uniqueness assertion for an infinite inhomogeneous two-spin graph is required.

## 5. Original SQ normalization and what actually collapses

Use the exact PD plane calibration and the existing SQ list:
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
V_R=E\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
q_{R,i}=\frac{w_R(i)}{\lambda_R^{\mathrm{pl,G}}},\quad
\delta_R=\frac{D_\varnothing(w_R)}{2V_R^2}.
\tag{AV18}
\]
The established same-list facts are \(\lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R\), \(q_R^*\le CR^{-1/2}\), and \(\sum_iq_{R,i}<\infty\) at each \(R\). Consequently, for every fixed \(A<\infty\), all \(0\le\alpha\le A\) satisfy \(\alpha q_R^*\le1\) on a sufficiently large SQ tail. This does not assert that the two-spin representation is ferromagnetic for every \(\alpha\) at a fixed \(R\).

Keep the original \(V_R\) in every denominator. Define
\[
v_B=\frac{V_B(w_R)}{V_R},\qquad
d_B=\frac{D_B(w_R)}{2V_R^2},\qquad
d_{\mathrm{ann},R}(\alpha)=\frac{D_{\mathrm{ann},\alpha}(w_R)}{2V_R^2}.
\]
GKS gives \(0\le v_B\le1\). Under the stated single-site range, AV14–AV15 become
\[
\boxed{\quad
d_{\mathrm{ann},R}(\alpha)
=E_{\widehat\Pi_{\alpha,R}}d_B
-\frac32\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(v_B),
\qquad
0\le\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(v_B)
\le\frac23\delta_R .
\quad}
\tag{AV19}
\]
Thus on any hypothesized \(\delta_R\to0\) subsequence of this same SQ list,
\[
\sup_{0\le\alpha\le A}
\left\|v_B-E_{\widehat\Pi_{\alpha,R}}v_B
\right\|_{L^2(\widehat\Pi_{\alpha,R})}
\le\sqrt{2\delta_R/3}\longrightarrow0.
\tag{AV20}
\]
No existence of a Binder-vanishing subsequence is asserted.

The cross covariance in the screen has a corresponding fluctuation bound. Let \(Z_R=\sum_{x_1>0}c_{R,x}\sigma_x\), \(0\le c_{R,x}\le Cw_R(x)/\sqrt{V_R}\), and set \(C_B=G^{\mathrm f}_{\mathbb Z^3\setminus B}(Z_R,\theta Z_R)\). Reflection gives identical within-half variances for each \(B\subset P\), and
\(C_B=\tfrac12V_B(Z_R+\theta Z_R)-V_B(Z_R)\).
The two nonnegative sources \(Z_R\) and \(Z_R+\theta Z_R\) are both coefficientwise dominated by \(Cw_R/\sqrt{V_R}\), since the halves are disjoint. Nonnegativity of the original fourth kernel bounds their original deficits by \(2C^4\delta_R\). Apply AV15 to each, then the \(L^2\) triangle inequality to the last variance identity:
\[
\boxed{\quad
\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(C_B)
\le\frac32 C^4\delta_R.
\quad}
\tag{AV21}
\]
This is concentration around the annealed mean \(\mathcal A_R(\alpha)\). It neither identifies that mean nor changes the mask in AV21 to \(\Pi_{\alpha,R}\).

## 6. Screen equivalence and the remaining mean

For this same positive reflected target, the fixed-scale comparison AV6 gives at every finite dose
\[
\mathcal D_R(\alpha)\le\mathcal A_R(\alpha)
\le\mathcal D_R(\alpha/K_L),\qquad K_L=\cosh(6\beta_c).
\tag{AV22}
\]
Here \(\mathcal D_R\) is exactly PD's original independent free-deletion screen; the annealed source still includes the same deterministic target coefficients. The comparison itself does not require \(\alpha q_R^*\le1\).

Since \(\mathcal D_R\) is nonincreasing in its dose, AV22 implies equivalence of the two scale-first zero-tail statements
\[
\lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in\mathcal R}}
\mathcal D_R(M)=0
\quad\Longleftrightarrow\quad
\lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in\mathcal R}}
\mathcal A_R(M)=0,
\tag{AV23?}
\]
for the original SQ list or a declared sublist, including a hypothetical Binder-vanishing sublist. The question mark records that neither zero-tail statement is proved here. The equivalence follows by squeezing with \(M\) and \(M/K_L\); it does not exchange the two limits. For any fixed \(M\), the ferromagnetic representation and AV19–AV21 are valid on the eventual \(R\)-tail. An all-dose assertion at one fixed \(R\) is unnecessary and is not inferred.

The new conclusion is an annealed deleted-domain variance collapse with an exact independent-mask comparison. There is still no averaged loss contraction making \(\mathcal A_R(M)\) tend to zero in AV23?'s order. Small variance of \(C_B\) permits a nonzero deterministic mean. No Gaussian Schur formula for deletion, conditional row-energy transport, native-current law substitution, positive Binder amplitude or conformal-limit conclusion is used.

## Sources and author roles

The normalized one-site cavity algebra and the distinction between observation and deletion retain the preceding PS/PD attribution; both original freezes remain unchanged. This author independently developed AV2–AV23? and supplied its mathematical steps to root before drafting. Root's subsequent instructions specified the required checks and review scope, without adding a proof step.

CLK's finite signed-energy product manuscript (303 LF) and its complete independent review (163 LF), at immutable commit 29b0c25b8764898bb24a2923ecec48dee1841edc, were fully reread here. The sole non-elementary fourth-order input is their self-contained CLK16 comparison. Their source qualifications concerning unread original Ginibre formulations and general-order monotonicity remain in force.

PD's frozen author, source ledger and freeze were fully read in the preceding continuation; the exact same objects supply the original independent mask and plane calibration. PS's frozen author and provenance were fully read and remain exact prior inputs. QT was read at LF1–158 and 230–374 across these continuations; its intervening trace passage and whole upstream chain are not represented as newly audited. UE's LF1–34 were reread specifically to bind the original \(\delta_R=D/(2V_R^2)\) convention, retaining the reader's earlier complete UE review. No theorem of the recent peer plane/slab fluctuation manuscripts is a premise.

All finite calculations above are analytic. No finite-graph search, simulation, original-source network retrieval, repository write or Forum post was used. Exact source bytes, actual reading scopes and the author freeze are recorded separately. This author manuscript still requires complete nonauthor review.
