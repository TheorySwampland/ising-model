# Squared-correlation vacancy influence: calibrated means and covariance fluctuations

> Adopted in Ising 3.3.3 batch 69 after one complete independent nonauthor review. The following author-v1 body is unchanged; current and root are authors. Scope clarification required by the review: The first shell bound K_q <= C log(2+R)/lambda_R^{pl,G} in DV23 holds for every real R >= 2; its subsequent R^(-1/2) log(2+R) decay and the stated scale-rate corollaries use the same selected SQ list. See [review](../../../../work/review-vacancy-influence-and-covariance-concentration.md) and [source audit](../../../vacancy-influence-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Authors: current_six_degree_continuation and root, with their contributions distinguished below. **Author v1 candidate for complete independent review.** Every earlier author freeze, review and peer file remains unchanged.

For the actual annealed plane-vacancy law of AV, the influence of one vacancy on another is bounded by the square of the original spin correlation, multiplied by the receiving site's activity. This gives a finite-mask spectral gap and an explicit covariance-variance bound. On the existing SQ list, the normalized deleted-domain covariances concentrate under both the independent and the annealed masks without a small-Binder premise. The same local influence estimate gives a quantitative error for CA's exact single-cavity dose calibration. None of these bounds makes the residual mean screen small.

## 1. Actual partitions, complete masks and the one-site input

Write \(\beta=\beta_c>0\), \(t=\tanh\beta\), \(P=\{x_1=0\}\), and
\(G(x,y)=G(x-y)=\langle\sigma_x\sigma_y\rangle_{\mathbb Z^3,\beta}^{\rm f}\).
A finite outer graph is an induced subgraph of the nearest-neighbor cubic lattice, with coupling \(\beta\) on each retained edge and free boundary. Intermediate graphs may have additional holes or weakened edges. All their two-point functions are bounded above by this original \(G\), by GKS.

For a finite zero-field pair-ferromagnetic graph \(H\), use
\[
 \bar Z_H=2^{-|H|}\sum_\sigma
 e^{\sum_{xy\in E(H)}J_{xy}\sigma_x\sigma_y},\qquad
 \rho_i(H)=\frac{\bar Z_{H\setminus i}}{\bar Z_H}
 =\left[E_{H\setminus i}^{\rm f}
 \cosh\!\left(\sum_{k\sim i}J_{ik}\sigma_k\right)\right]^{-1}.
 \tag{DV1}
\]
The factor two from summing the spin is canceled by the normalized reference. This identity is valid for arbitrary finite nonnegative pair couplings. For the cubic graphs above,
\(\operatorname{sech}(6\beta)\le\rho_i(H)\le1\).

Fix nonnegative \(q_i\) on \(P\), with \(Q=\sum_iq_i<\infty\), and a finite dose \(\alpha\ge0\). In every outer/window approximation retain these original deterministic \(q_i\). The independent mask and the AV annealed mask are
\[
 \Pi_\alpha=\bigotimes_{i\in P}{\rm Bernoulli}
 \left(\frac{\alpha q_i}{1+\alpha q_i}\right),\qquad
 \widehat\Pi_\alpha(B)=
 \frac{\Pi_\alpha(B)R(B)}{E_{\Pi_\alpha}R(B)},\qquad
 R(B)=\lim_{V\uparrow\mathbb Z^3}\frac{\bar Z_{V\setminus B}}{\bar Z_V}.
 \tag{DV2}
\]
The definition of \(R(B)\) is a limit of finite quotients, for each finite \(B\); it is not an infinite partition function. AV16–AV17 establish this construction. Both masks have finite \(B\) almost surely, retain every absence flag, and have positive annealed normalizer. Section 4 below gives the precise passages needed here.

For finite \(A\subset P\setminus\{i\}\), let \(\rho_i(A)\) be the DV1 free-limit ratio on \(\mathbb Z^3\setminus A\). Its no-other-hole value is the exact CA constant
\[
 \rho=\rho_i(\varnothing)=
 \left[E_{\mathbb Z^3\setminus i}^{\rm f}
 \cosh\!\left(\beta\sum_{k\sim i}\sigma_k\right)\right]^{-1},
 \qquad
 p_i(A)=\widehat\Pi_\alpha(i\in B\mid B\setminus i=A)
 =\frac{\alpha q_i\rho_i(A)}{1+\alpha q_i\rho_i(A)}.
 \tag{DV3}
\]
Translation invariance makes \(\rho\) independent of \(i\). Complete other-flags atoms in the support are positive, so the odds follow by cancellation of their actual weights. A zero \(q_i\) makes the flag identically absent; no division by its activity is used.

The finite DSS covariance domination, in the all-label form reconstructed in CA8, gives
\[
 0\le G_H(x,y)-G_{H\setminus i}(x,y)
 \le G_H(x,i)G_H(y,i).
 \tag{DV4}
\]
The removed kernel is extended by zero at \(i\). For \(x,y\ne i\), the actual conditional covariance given \(\sigma_i\) equals
\(G_H(x,y)-G_H(x,i)G_H(y,i)\). Its conditional law is on \(H\setminus i\) with fields \(\pm J_{ik}\); DSS bounds that covariance above by the zero-field free covariance on this same graph. GKS gives the left sign. If \(x=i\) or \(y=i\), the upper inequality is equality, including \(x=y=i\). If \(x=y\ne i\), the loss is zero. Thus all repeated physical labels and all sources on the deletion plane are retained.

## 2. A square bound on the actual two-hole cavity interaction

Fix a finite outer graph \(V\), a background hole set \(A\), and distinct \(i,j\notin A\). On \(H=V\setminus A\), multiply every present edge incident to \(j\) by \(s\in[0,1]\), leaving all other couplings fixed. Call the graph \(H_s\) and put \(\rho_i(s)=\bar Z_{H_s\setminus i}/\bar Z_{H_s}\). Differentiation of these finite normalized partitions gives
\[
 \frac{d}{ds}\log\rho_i(s)=
 -\sum_{\substack{k\sim j\\k\in H}}J_{jk}
 \bigl[G_{H_s}(j,k)-G_{H_s\setminus i}(j,k)\bigr].
 \tag{DV5}
\]
This exact formula also holds on an arbitrary finite pair-ferromagnetic graph. When \(k=i\), the edge is absent in the numerator graph, whose derivative contribution is zero; the zero extension in DV5 gives precisely that value. This incident-edge case is not removed from the sum.

At \(s=0\), \(j\) is an isolated fair spin, whose normalized partition is one. Therefore \(\rho_i(0)=\rho_{i,V}(A\cup j)\), whereas \(\rho_i(1)=\rho_{i,V}(A)\). By DV4 and domination by the original critical \(G\), the negative derivative in DV5 has absolute value at most
\(\sum_{k\sim j}J_{jk}G(j,i)G(k,i)\).

For original nearest neighbors \(j,k\), GKS applied to
\(\sigma_j\sigma_k\) and \(\sigma_k\sigma_i\) gives
\[
 G(j,i)\ge G(j,k)G(k,i)\ge t\,G(k,i).
 \tag{DV6}
\]
The same formula includes \(k=i\), since \(G(i,i)=1\) and \(G(j,i)\ge t\). The comparison \(G(j,k)\ge t\) follows by retaining just that one original edge. There are at most six incident edges, each at most \(\beta\). Integrating DV5 yields
\[
 \boxed{\quad
 0\le\log\rho_{i,V}(A\cup j)-\log\rho_{i,V}(A)
 \le C_\beta G(i,j)^2,\qquad C_\beta=\frac{6\beta}{\tanh\beta}.
 \quad}
 \tag{DV7}
\]
The constant is independent of \(V,A,i,j\). Fixed finite-hole free limits pass DV7 to \(\rho_i(A)\). Iterating its sign from the empty hole set also gives \(\rho\le\rho_i(A)\le1\). Only the finite identity DV5 is asserted for arbitrary pair graphs; the displayed homogeneous square bound uses the original cubic graph and DV6.

The derivative of \(a r/(1+a r)\) with respect to \(\log r\) is \(p(1-p)\le a\) when \(0<r\le1\). Thus the total-variation influence of flipping vacancy flag \(j\) on the complete one-flag conditional at \(i\) satisfies
\[
 c_{ij}:=\sup_A|p_i(A\cup j)-p_i(A)|
 \le C_\beta\alpha q_iG(i,j)^2\quad(i\ne j),\qquad c_{ii}=0.
 \tag{DV8}
\]
The supremum permits every background hole pattern in the finite eligible set. The same bound holds after the fixed-hole free limit. The activity factor is at the receiving site \(i\); exchanging it with \(q_j\) would give the wrong influence matrix.

## 3. Finite-mask gap and covariance variance

Define a deterministic square budget, including its harmless diagonal term,
\[
 K_q(i)=\sum_{j\in P}q_jG(i,j)^2,\qquad
 K_q=\sup_{i\in P}K_q(i)\le Q,\qquad
 \gamma(\alpha,q)=C_\beta\alpha K_q.
 \tag{DV9}
\]
For a finite eligible window \(W\), omit identically absent sites \(q_i=0\). At \(\alpha>0\) the actual finite annealed mask law \(\mu\) is strictly positive on its flag cube. Let \(L=\sum_{i\in W}(\mu_i-I)\) be its heatbath generator, with rate one at each site and \(\mu_i\) conditional expectation given every other flag. DV8 gives the **column** bound
\(\max_j\sum_{i\ne j}c_{ij}\le\gamma\).
A small unweighted row sum has not been assumed.

Here is the finite gap argument, to fix the orientation and normalization. Couple two chains by identical site clocks and identical uniforms at each refresh. If their current configurations differ on \(D\), changing the conditioning flags one at a time bounds the probability of disagreement at the refreshed site \(i\) by \(\sum_{j\in D}c_{ij}\). Consequently their Hamming distance \(d_H\) obeys
\[
 \frac{d}{ds}E d_H(X_s,Y_s)
 \le-(1-\gamma)E d_H(X_s,Y_s),\qquad
 \operatorname{Lip}_H(P_s h)
 \le e^{-(1-\gamma)s}\operatorname{Lip}_H(h).
 \tag{DV10}
\]
This proof applies to any strictly positive finite flag law satisfying that column bound. Heatbath is reversible. A nonconstant eigenfunction of \(-L\) has positive Hamming Lipschitz seminorm, and DV10 applied to it shows that its eigenvalue is at least \(1-\gamma\). The cube is connected and the chain is irreducible. The real finite spectral decomposition and
\(-\langle h,Lh\rangle_\mu=\sum_iE_\mu\operatorname{Var}_\mu(h\mid B\setminus i)\)
therefore give, if \(\gamma<1\),
\[
 \operatorname{Var}_\mu h\le
 \frac1{1-\gamma}
 \sum_{i\in W}E_\mu\operatorname{Var}_\mu(h\mid B\setminus i).
 \tag{DV11}
\]
For an empty active window or \(\alpha=0\), every relevant variance is zero. No infinite-volume Glauber process is asserted.

For summable real deterministic sources \(c,d\), use the original zero-extended free covariance
\(C_B(c,d)=\sum_{x,y\notin B}c_xd_yG_{\mathbb Z^3\setminus B}^{\rm f}(x,y)\),
or its finite-outer version. Define
\[
 F_{|c|}(i)=\sum_x|c_x|G(x,i),\quad
 \ell_i=F_{|c|}(i)F_{|d|}(i),\quad
 \mathcal B_q(|c|,|d|)=\sum_iq_i\ell_i.
\]
DV4, coefficient absolute values and GKS in each background graph imply
\[
 |C_A(c,d)-C_{A\cup i}(c,d)|\le\ell_i.
 \tag{DV12}
\]
For nonnegative \(c,d\) the difference also has a nonnegative sign. The general real-source inequality does not assert signed covariance monotonicity. It covers \(c=d\), overlapping sources, \(x=y\), and source sites equal to the deleted vertex.

Given all other flags, the variance of this two-value function is
\(p_i(A)(1-p_i(A))[C_A-C_{A\cup i}]^2\le\alpha q_i\ell_i^2\).
Hence DV11 proves for the finite annealed law
\[
 \operatorname{Var}_{\widehat\Pi_{\alpha,V,W}} C_B(c,d)
 \le\frac{\alpha}{1-\gamma(\alpha,q)}
 \sum_{i\in W}q_i\ell_i^2,\qquad \gamma(\alpha,q)<1.
 \tag{DV13}
\]
The original independent law has zero off-diagonal influences, or equivalently the ordinary product variance inequality, giving at every finite dose
\[
 \operatorname{Var}_{\Pi_{\alpha,W}} C_B(c,d)
 \le\alpha\sum_{i\in W}q_i\ell_i^2.
 \tag{DV14}
\]
DV14 is the elementary product part of the argument. The new dependence estimate is DV7–DV8 for the actual annealed flags.

## 4. The complete countable plane at each fixed scale

All preceding finite estimates first use a finite \(W\subset P\) and a finite source cutoff inside an outer free box. For any fixed finite hole set, the DV1 cosh expectation has a canonical free exhaustion limit. A finite deletion telescope gives \(R(B)\), independent of the telescope order, with
\(\operatorname{sech}(6\beta)^{|B|}\le R(B)\le1\).
With \(W\) finite there are only finitely many masks, and their positive normalized weights converge as the outer boxes increase. The same passage gives DV3, DV7 and the finite-window versions of DV13–DV14.

At fixed \(q,\alpha\), the product mask is finite almost surely and
\[
 E_{\Pi_\alpha}R(B)\ge\Pi_\alpha(\varnothing)
 =\prod_i(1+\alpha q_i)^{-1}\ge e^{-\alpha Q}>0.
\]
For \(W_n\uparrow P\), couple \(B_n=B\cap W_n\) under the complete independent law. Almost surely \(B_n=B\) eventually; also
\(\Pi_\alpha(B\not\subset W_n)\le\alpha\sum_{i\notin W_n}q_i\).
The bounded reweights \(R(B_n)\) and \(R(B)\) agree off that tail event. Their normalizers have the displayed lower bound. Thus the corresponding normalized finite-window annealed mask laws, embedded as full masks with no outside vacancy, converge in total variation. At this fixed \(q\), the tail argument is uniform for \(\alpha\) in each fixed interval \([0,A]\), using \(e^{-AQ}\).

After the outer limit, a fixed finite mask always uses the same free kernel on \(\mathbb Z^3\setminus B\). This common-kernel fact is sufficient to pass mask mixtures. It is not total-variation convergence of whole finite-box spin fields to an infinite field. Absolute summability bounds \(|C_B(c,d)|\le\|c\|_1\|d\|_1\) uniformly in \(B\); truncation errors are at most
\(\|c-c^{(n)}\|_1\|d\|_1+\|c\|_1\|d-d^{(n)}\|_1\).
They therefore pass both first and second mask moments at each fixed scale. Also \(\sum_iq_i\ell_i^2<\infty\).

Passing DV13–DV14 in this order gives the actual full-mask bounds
\[
 \boxed{\quad
 \operatorname{Var}_{\widehat\Pi_\alpha}C_B(c,d)
 \le\frac{\alpha\sum_iq_i\ell_i^2}{1-C_\beta\alpha K_q}
 \quad(C_\beta\alpha K_q<1),\qquad
 \operatorname{Var}_{\Pi_\alpha}C_B(c,d)
 \le\alpha\sum_iq_i\ell_i^2 .
 \quad}
 \tag{DV15}
\]
The annealed range is explicit. There is no use of a fourth-cumulant comparison, a twin ferromagnetic restriction, a small Binder defect, or a gap theorem for an infinite flag chain. Constants such as \(e^{AQ}\) are used only for the fixed-scale construction, before any scaling limit.

## 5. Quantitative calibration by the exact single-hole constant

Telescope DV7 over a finite \(A\). Since \(\rho\le\rho_i(A)\le1\), the exponential function has derivative at most one on the relevant logarithmic interval. Therefore
\[
 0\le\rho_i(A)-\rho
 \le\log\rho_i(A)-\log\rho
 \le C_\beta\sum_{j\in A}G(i,j)^2.
 \tag{DV16}
\]
In finite outer boxes the reference is \(\rho_{i,V}(\varnothing)\), which can depend on \(i,V\). Only after their free limit is it the translation-invariant \(\rho\). No finite box is assigned this infinite-state constant.

The actual annealed full conditional satisfies \(p_j(A)\le\alpha q_j\), so its marginal obeys the same bound. Average DV16 under the actual finite-set law to get
\[
 E_{\widehat\Pi_\alpha}
 [\rho_i(B\setminus i)-\rho]\le C_\beta\alpha K_q(i).
 \tag{DV17}
\]
In particular the bound uses the exact homogeneous no-hole reference and no finite-neighborhood error \(\epsilon_L\).

Put \(p_i^0=\rho\alpha q_i/(1+\rho\alpha q_i)\). From DV3,
\[
 0\le\widehat\Pi_\alpha(i\in B)-p_i^0
 \le\alpha q_i E_{\widehat\Pi_\alpha}[\rho_i(B\setminus i)-\rho]
 \le C_\beta\alpha^2q_iK_q(i).
 \tag{DV18}
\]
Every full conditional lies between \(p_i^0\) and \(\alpha q_i/(1+\alpha q_i)\). Averaging that conditional given the earlier flags preserves the bounds. Enumerating the countable plane and using one fresh uniform at each step therefore constructs CA's actual ordered coupling
\(B^0\sim\Pi_{\rho\alpha}\subset B^a\sim\widehat\Pi_\alpha\subset B^1\sim\Pi_\alpha\).
All sets are finite almost surely; all absence flags are retained. In this coupling a mismatch probability is exactly the difference of the corresponding marginals. For deterministic \(u_i\ge0\) with \(\sum_iq_i u_i<\infty\), Tonelli gives
\[
 E\sum_{i\in B^a\setminus B^0}u_i
 \le C_\beta\alpha^2\sum_iq_i u_iK_q(i)
 \le C_\beta\alpha^2 K_q\sum_iq_i u_i.
 \tag{DV19}
\]
The coupling argument needs no contraction assumption. DV16–DV19 hold at every fixed finite dose, whether or not \(\gamma<1\).

For nonnegative summable \(c,d\), telescope DV12 over the finite set \(B^a\setminus B^0\) in its actual successive induced free graphs. With
\(\mathcal D_\alpha(c,d)=E_{\Pi_\alpha}C_B(c,d)\) and
\(\mathcal A_\alpha(c,d)=E_{\widehat\Pi_\alpha}C_B(c,d)\), this proves
\[
 \boxed{\quad
 0\le\mathcal D_{\rho\alpha}(c,d)-\mathcal A_\alpha(c,d)
 \le C_\beta\alpha^2
 \sum_iq_iF_c(i)F_d(i)K_q(i)
 \le C_\beta\alpha^2K_q\,\mathcal B_q(c,d).
 \quad}
 \tag{DV20}
\]
For real sources, the same right side with \(|c|,|d|\) bounds the absolute mean difference, without the left sign. This refines CA10 by a directly computable square budget. It does not assert total-variation closeness of the two full masks or a small unweighted count of mismatches.

## 6. Consequences on the unchanged SQ list

Retain precisely PD16 and CA11–CA13:
\[
 \begin{gathered}
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(x,y),\quad b_R=w_R/\sqrt{V_R},\\
 \lambda_R^{\rm pl,G}
 =\left\|\bigl(\sqrt{w_R(i)}G(i,j)\sqrt{w_R(j)}\bigr)_{i,j\in P}
 \right\|_{\ell^2(P)\to\ell^2(P)},\qquad
 q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}.
 \end{gathered}
 \tag{DV21}
\]
The source normalization and full-plane operator remain original-state quantities. No deleted-domain variance, compact plane patch, or bounded-height bulk profile replaces them.

The inherited estimates on the already selected SQ list \(\mathcal R\) are
\[
 V_R\asymp R^3\lambda_R,\quad
 \lambda_R^{\rm pl,G}\asymp\lambda_R/R,\quad
 \lambda_R^{\rm pl,G}\ge c\sqrt R,\quad
 \sup_iF_{w_R}(i)\le C\lambda_R,\quad
 \lambda_R\le CR^2 .
 \tag{DV22}
\]
Here the last inequality follows from the retained original infrared bound
\(G(x)\le C/(1+\|x\|_\infty)\), including \(G(0)=1\), by summing its Gaussian-weighted three-dimensional shells. The same infrared input occurs explicitly in AQ11 and CR18. The other estimates are the retained PD/CA same-list inputs. No assertion that this entire list holds at every critical real scale is added.

For every \(j\in P\), split the defining sum for \(K_{q_R}(j)\) at \(\|i-j\|_\infty=R\). In the inner region use \(w_R\le1\) and two-dimensional shells; in the exterior use \(G(i,j)^2\le C/R^2\) and \(\sum_{i\in P}w_R(i)\le CR^2\). For all real \(R\ge2\), with integer rounding absorbed in constants,
\[
 K_{q_R}\le C\,\vartheta_R,\qquad
 \vartheta_R:=\frac{\log(2+R)}{\lambda_R^{\rm pl,G}}
 \le C R^{-1/2}\log(2+R)\longrightarrow0 .
 \tag{DV23}
\]
This uniform-in-center estimate needs no radial monotonicity of \(G\). The plane square-shell mechanism is already present in CR23; the full Gaussian tail and its use for the actual vacancy influence are made explicit here.

Let real deterministic arrays satisfy
\(|c_{R,x}|\le C_cb_R(x)\), \(|d_{R,x}|\le C_db_R(x)\), with fixed constants. At each fixed \(R\) these are summable. Positivity and DV22 give
\[
 \ell_R^*:=\sup_i F_{|c_R|}(i)F_{|d_R|}(i)
 \le C C_cC_d\,\frac{\lambda_R}{R^3},\qquad
 \mathcal B_{q_R}(|c_R|,|d_R|)\le C C_cC_d,\qquad
 \sum_iq_{R,i}\ell_{R,i}^2\le C(C_cC_d)^2\frac{\lambda_R}{R^3}.
 \tag{DV24}
\]
Indeed the second bound follows by multiplying the square of
\(\sup_iF_{w_R}(i)/\sqrt{V_R}\) by
\(\sum_iq_{R,i}\le CR^3/\lambda_R\); the third is at most \(\ell_R^*\mathcal B_{q_R}\).
Sources on the plane, repeated arrays and coincident summation labels are included.

For every fixed \(A<\infty\), DV23 makes
\(\sup_{0\le\alpha\le A}\gamma(\alpha,q_R)<1/2\) on an eventual tail of the **same SQ list**. DV15 and DV24 therefore yield
\[
 \boxed{\quad
 \sup_{0\le\alpha\le A}
 \max\!\left\{
 \operatorname{Var}_{\widehat\Pi_{\alpha,R}}C_B(c_R,d_R),
 \operatorname{Var}_{\Pi_{\alpha,R}}C_B(c_R,d_R)\right\}
 \le C_{A,c,d}\frac{\lambda_R}{R^3}
 \le \frac{C_{A,c,d}}R .
 \quad}
 \tag{DV25}
\]
In particular the centered \(L^2\) norms are \(O_{A,c,d}(R^{-1/2})\). There is no assumption \(\delta_R\to0\). These suprema are of individual dose-specific variances, not expectations of a pathwise supremum over a dose process. The full normalized bulk variance \(C_B(b_R,b_R)\), positive reflected cross covariance and every entry of a fixed finite real covariance matrix are covered. Its deterministic mean matrix need not converge without extraction.

For nonnegative sources with the same envelopes, DV20 gives the quantitative calibrated mean comparison
\[
 \boxed{\quad
 \sup_{0\le\alpha\le A}
 [\mathcal D_{\rho\alpha,R}(c_R,d_R)-\mathcal A_{\alpha,R}(c_R,d_R)]
 \le C_{A,c,d}\,\vartheta_R
 =O_{A,c,d}(R^{-1/2}\log(2+R)).
 \quad}
 \tag{DV26}
\]
The bracket is nonnegative at each dose. For real sources use its absolute value. The precise finite-\(R\) statements are DV15 and DV20 with \(\gamma\), \(K_q\) and \(\mathcal B_q\) retained. They can be inspected for separately declared growing-dose ranges; this manuscript uses only fixed bounded intervals followed by the original scale limit.

## 7. Remaining mean-screen obligation

For the positive reflected target of PD, let \(\mathcal D_R,\mathcal A_R\) have exactly the laws and normalizers above. The original screen still requires
\[
 \lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in\mathcal R}}
 \mathcal D_R(M)=0,
 \quad\hbox{equivalently the AV constant-dose annealed zero tail.}
 \tag{DV27?}
\]
This is not proved. The statement may instead be restricted to a declared same-list branch \(\delta_R\to0\); existence of such a branch is not asserted. DV25 removes that hypothesis from the fluctuation estimate, not from any unproved recovery conclusion.

A nonzero deterministic residual covariance is consistent with DV25–DV26. In particular their proof supplies no lower deletion-response loss and does not remove VT's local DSS slack or compulsory twin contact cancellation. It does not turn the fourth-moment condition into Gaussian conditional independence, a Schur-complement identity or a Markov property of a limit field. The order remains finite graph/window construction, fixed-\(R\) complete mask, original \(R\)-tail at bounded dose, then a separately justified large-dose question. Native/hard recovery, a positive original Binder floor and the full non-Gaussian conformal-limit goal remain open.

## Sources, bounded duplication check and roles

The actual mask laws and fixed-scale construction are [AV, AV1–AV6 and AV16–AV18](../../../../work/annealed-vacancy-comparison-and-variance-collapse.md), with its [complete independent review](../../../../work/review-annealed-vacancy-comparison-and-variance-collapse.md). The exact \(\rho\), complete ordered coupling, all-label DSS deletion bound and deterministic source budget are [CA, CA1–CA13](../../../../work/cavity-calibrated-independent-vacancies.md), with its [complete independent review](../../../../work/review-cavity-calibrated-independent-vacancies.md). Both published author bodies and both complete reviews were freshly read in full at the immutable source pin recorded in the ledger. Their previous fourth-deficit variance proofs are acknowledged antecedents; neither AV's fourth-cumulant comparison nor its small-defect variance estimate is a premise of the present deduction.

[PD16–PD21](../../../../work/reflection-plane-erasure-deletion-bound.md) was freshly reopened for the exact full-plane normalization and target, while its complete earlier independent review retains its declared scope. The original infrared estimate is an established input stated in [AQ11](../../../../work/adaptive-bubble-quantiles-and-local-total-parity.md) and [CR18](../../../../work/covariance-row-pruning.md); no new complete infrared-paper audit is claimed. [VT15–VT16?](../../../../work/twin-activity-response-and-contact-cancellation.md) identifies the remaining response budget and is context, not a premise of the new influence proof. DV4 uses the original DSS theorem with the exact field-to-deletion rearrangement in CA8.

A bounded duplication check used one exact, untruncated 4,257-entry immutable repository tree, 37 selected unit entry/readme and nearby work texts, and three additional direct sources. Exact text keyword scans covered those 37 texts; selected setup/conclusion ranges were read where the titles were close. CR's relevant ranges describe a pruned **spin marginal**, not the annealed vacancy flag law. Its plane square sum is credited above. AV/CA give small-Binder variance estimates and qualitative calibrated error; their complete texts do not contain DV7–DV15 or the quantitative replacement DV20. Other nearby annealed/current-clock works use different current-component laws. No exhaustive repository-wide or literature-wide novelty claim is made. GitHub code-search responses explicitly reported an incomplete index and were not used as evidence of absence. Exact paths, hashes and reader ranges accompany this manuscript.

Current supplied the two-hole interpolation, squared flag influence, finite column-contraction proof and covariance fluctuation application. Root supplied the finite-set telescope through the actual annealed cavity expectation and the quantitative exact-\(\rho\) mismatch/mean consequence, and checked the scope and proof interfaces. These are author contributions. The ordinary finite heatbath argument and product variance inequality are proved or identified as standard mechanisms, not claimed as new general theorems. A complete independent reviewer must review this new combination; no author-side check is labeled independent certification. No simulation, floating-point search or numerical regression is used as mathematical evidence.
