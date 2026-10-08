# A common-mark dose process for independent-vacancy covariances

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author manuscript by frontier_intake with this unit's coordinating investigator root. Root proposed testing the actual rational-mask Russo derivative, paying it with the fresh-domain one-hole estimate, and using a finite dose grid under one monotone marking to strengthen CA's separate-dose concentration. Frontier_intake independently reconstructed those steps, their finite/countable limit order, the signed reduction and the full Schwartz Lipschitz extension below. This is author-side work, not independent review. Peer unit 3.3.3's root is the CA author and is a different investigator; the shared role name does not merge authorship. The author-stage text and its stated hypotheses remain unchanged. This canonical links the [complete nonauthor review](review-common-mark-independent-vacancy-covariance-process.md), which requires no mathematical or scope repair. Later variance improvements are separate deductions.

The new composition concerns covariance paths under a specified coupling of the ORIGINAL independent plane masks. It does not specify a joint spin-field process. On the unchanged CA scale list, conditional on a branch where the original Gaussian-source Binder deficit tends to zero, each fixed finite Schwartz covariance matrix concentrates uniformly over every fixed bounded dose interval around its own actual mean matrix. Those means are uniformly Lipschitz and have uniformly convergent subsequences. Their limit is not identified. No large-dose zero-tail, native-current estimate, positive Binder floor or original conformal-limit theorem follows.

## 1. A finite product derivative in the actual free-deletion model

Let H be a finite zero-field free ferromagnetic graph with finite couplings, and let I be a deterministic subset of its vertices. Fix rates q_i>=0 and real coefficient arrays c,d on H. For B subset I define C_B(c,d)=sum_{x,y}c_x d_y G_{H\B}(x,y), with the deleted kernel zero-extended. Thus a source coordinate deleted with its site contributes zero; it is not left as an independent spin. Define original full-graph potentials F_a^H(i)=sum_x a_x G_H(x,i) for a>=0, and set
\[
 p_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},\qquad
 \ell_i(c,d)=F_{|c|}^H(i)F_{|d|}^H(i),\qquad
 K_q^H(c,d)=\sum_{i\in I}q_i\ell_i(c,d).
 \tag{DC1}
\]
All normalizations included in c,d remain fixed when alpha or B changes. In particular no deleted variance is inserted as a new denominator.

Let U_i be independent Uniform(0,1) variables, drawn once, and put
\[
 B_\alpha=\{i:U_i\le p_i(\alpha)\},\qquad
 X(\alpha)=C_{B_\alpha}(c,d),\qquad
 m(\alpha)=E X(\alpha).
 \tag{DC2}
\]
For every fixed alpha, B_alpha has the original independent rational product law. For alpha<=beta the same realization satisfies B_alpha subset B_beta. If q_i=0 its flag is identically absent. Almost surely there is no flag at alpha=0.

Write B_\alpha^{-i} for the product mask of all sites other than i. Elementary differentiation of the finite product probabilities gives the exact formula
\[
 \boxed{\quad
 m'(\alpha)=
 \sum_{i\in I}\frac{q_i}{(1+\alpha q_i)^2}
 E\!\left[
 C_{B_\alpha^{-i}\cup\{i\}}(c,d)
       -C_{B_\alpha^{-i}}(c,d)\right].
 \quad}
 \tag{DC3}
\]
The expectation in each summand is under the actual independent OTHER flags at that dose, not a conditional annealed mask or a current posterior. At alpha=0 the formula is its right derivative. To verify it, expand m as a sum over subsets; differentiating the i-th Bernoulli factor pairs the term with flag i absent with the term having it present, leaving their difference and the unchanged product over other flags. The factor is p_i'=q_i/(1+alpha q_i)^2. The conditional arrival hazard q_i/(1+alpha q_i) is a different quantity and cannot replace this factor.

## 2. The one-hole inequality and the correct sign

The finite input is the same actual fresh-domain DSS inequality rederived in CA8. For any finite free graph A containing i,
\[
 0\le G_A(x,y)-G_{A\setminus\{i\}}(x,y)
       \le G_A(x,i)G_A(y,i).
 \tag{DC4}
\]
For x,y different from i, spin flip gives Cov_A(sigma_x,sigma_y|sigma_i)=G_A(x,y)-G_A(x,i)G_A(y,i). Conditional on sigma_i=+1 or -1 the remaining law is on the actual graph A\{i} with the induced finite fields. Original DSS bounds this conditional covariance above by the zero-field free covariance on that same deleted graph. Rearrangement gives the upper deletion loss in DC4; GKS gives its nonnegative direction.

If x=i or y=i, zero extension makes the upper inequality an equality, including x=y=i. If x=y differs from i, the deletion difference is zero. Thus coincident queries and coefficients supported on the deletion plane require no exception. This is an entrywise inequality. It is not a Loewner comparison of covariance matrices at arbitrary fields.

Apply DC4 to A=H\B with i not in B. For c,d>=0, coefficient positivity and GKS domination of every remaining potential by its original full-graph potential give
\[
 \begin{split}
 0&\le C_B(c,d)-C_{B\cup\{i\}}(c,d)
       \le F_c^H(i)F_d^H(i),\\
 \left|C_B(c,d)-C_{B\cup\{i\}}(c,d)\right|
       &\le \ell_i(c,d)\quad\hbox{for real }c,d.
 \end{split}
 \tag{DC5}
\]
The second inequality follows by taking absolute coefficients against the nonnegative deletion kernel, not by declaring a signed covariance monotone.

Consequently DC3 and DC5 imply
\[
 \boxed{\quad
 |m'(\alpha)|\le K_q^H(c,d),\qquad
 |m(\beta)-m(\alpha)|\le K_q^H(c,d)|\beta-\alpha|.
 \quad}
 \tag{DC6}
\]
For nonnegative c,d, X and m are nonincreasing, and -K_q^H<=m'<=0. For arbitrary real c,d only the absolute derivative bound is claimed. Even signed diagonal variances are not assigned a pathwise monotonicity without an additional argument.

The same marking also gives a direct expectation bound. Telescope the actual finite deleted set B_beta\B_alpha, using fresh induced domains at every step and then DC5. For beta>=alpha,
\[
 E|X(\beta)-X(\alpha)|
 \le\sum_i[p_i(\beta)-p_i(\alpha)]\ell_i(c,d)
 \le(\beta-\alpha)K_q^H(c,d).
 \tag{DC7}
\]
There is no replacement of the physical deletion covariance by a Gaussian Schur complement. This bound concerns increments of the covariance function of the mask, not increments of jointly sampled spins.

## 3. Countable masks and the fixed-scale critical limit

Now fix a real scale R, summable deterministic real sources c,d on Z^3, and nonnegative q_i on the plane P={x_1=0}, with sum_i q_i<infinity. For each finite deterministic B use the genuine critical free state on Z^3\B and its zero-extended covariance C_B. The full original-state potentials define ell_i and K_q as in DC1. At this fixed scale K_q<infinity, already from G<=1 and the l1 source bounds.

First prove DC4--DC5 with finite sources in finite true outer free boxes, then exhaust the box at fixed finite B and remove the l1 source cutoff. All covariances converge to the indicated fresh induced-domain quantities. Original GKS bounds make the right side no larger than the original infinite-state ell_i. This establishes DC5 for every finite B without a statement about conditioning an infinite exterior.

Use the same countable family of independent uniforms to define B_alpha. For a fixed M<infinity,
E|B_M|=sum_i p_i(M)<=M sum_i q_i<infinity.
Thus B_M is finite almost surely. On [0,M] every B_alpha is a subset of this same finite set, so the covariance process has finitely many jumps and is right-continuous with left limits. Taking the intersection over integer M gives this construction simultaneously on all bounded dose intervals. Each single-time mask remains precisely the original product law.

For a finite plane cutoff I_n increasing to P, let X_n use B_alpha intersect I_n in the already defined infinite-volume free model. On a fixed realization, eventually I_n contains B_M, so X_n=X on the entire interval [0,M]. Independently of that eventual equality, the deletion telescope gives the useful weighted bound
\[
 E\sup_{0\le\alpha\le M}|X_n(\alpha)-X(\alpha)|
 \le M\sum_{i\notin I_n}q_i\ell_i(c,d)
 \longrightarrow0 .
 \tag{DC8}
\]
For signed coefficients, use the absolute bound in DC5 at each deletion. For positive coefficients, the difference also has its expected monotone sign. The limit is at fixed R and M; it is not total-variation closeness of masks as R varies.

The finite-cutoff derivatives converge uniformly on every fixed [0,M] to the series in DC3 with the full countable other-flags law. Indeed the missing terms are bounded by sum_{i notin I_n}q_i ell_i. For a retained i, couple its full and truncated other masks with the same uniforms. They agree unless a site outside I_n is present by time M, an event of probability at most M sum_{j notin I_n}q_j. Each signed one-site difference is bounded by ell_i, so the retained derivative error is at most 2 K_q M sum_{j notin I_n}q_j. Both errors tend to zero.

The means themselves converge uniformly by DC8. The finite product derivative identity and the fundamental theorem of calculus therefore pass to the limit. The uniformly convergent derivative series is continuous; equivalently each term is continuous by the common-uniform coupling and summable flag changes. Thus the actual countable-mask mean is continuously differentiable on finite dose intervals, with the one-sided interpretation at zero, and DC3, DC6 and DC7 remain valid.

This also specifies a safe outer-volume order. For a fixed finite mask cutoff there are only finitely many possible deleted sets; the genuine free/source limit may be taken for all of them before removing that cutoff. DC8 and the derivative bound then remove the plane cutoff. No scale limit is interchanged with an infinite random deletion telescope, and no annealed partition-ratio calibration is used to change the independent dose in DC3.

## 4. Uniform Gaussian-envelope and Schwartz budgets

Adopt the unchanged CA Gaussian source, original normalization and selected scale list S_Q:
\[
 \begin{gathered}
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=E X_{w_R}^2,\qquad b_R=w_R/\sqrt{V_R},\\
 q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G},\qquad
 \lambda_R=\sum_x w_R(x)G(0,x),\\
 V_R\asymp R^3\lambda_R,\qquad
 \sum_{i\in P}q_{R,i}\le C R^3/\lambda_R,\qquad
 \sup_z F_{w_R}(z)\le C\lambda_R .
 \end{gathered}
 \tag{DC9}
\]
The last three comparisons are exactly CA12, on its original sufficiently large S_Q tail. The plane normalization is not reselected. For arrays |c_R|<=C_c b_R and |d_R|<=C_d b_R, this gives
\[
 K_{q_R}(c_R,d_R)
 \le\frac{C_cC_d}{V_R}
      \sum_iq_{R,i}F_{w_R}(i)^2
 \le C C_cC_d .
 \tag{DC10}
\]
Hence their actual independent-mask mean covariances have a uniform dose Lipschitz constant. No Binder-vanishing hypothesis is needed for this deterministic mean regularity.

There is also a direct extension to all Schwartz probes, not just an approximation-based equicontinuity assertion. Fix ell>3 and p_ell(f)=sup_u(1+|u|)^ell |f(u)|. SD3 constructs for every real R>=1 an original-state positive envelope
\[
 |f(x/R)|\le\sum_{k\in\mathbb Z^3}
 a_{R,k}w_R(x-\lfloor R\rfloor k),\qquad
 a_{R,k}\ge0,\qquad
 \sum_k a_{R,k}\le A_\ell p_\ell(f).
 \tag{DC11}
\]
Its elementary integer-cube construction is uniform for real R because 1/2<=floor(R)/R<=1. The coefficients are summable multiples of (1+|k|)^{-ell}. This is a comparison of sources in the original full state, not translation invariance of a punctured state.

For c_{R,f}(x)=f(x/R)/sqrt(V_R), positivity, Tonelli, original translation invariance and the GLOBAL potential bound in DC9 yield
\[
 \begin{split}
 \sup_iF_{|c_{R,f}|}(i)
 &\le\frac{C A_\ell p_\ell(f)\lambda_R}{\sqrt{V_R}},\\
 K_{q_R}(c_{R,f},c_{R,h})
 &\le C_\ell p_\ell(f)p_\ell(h).
 \end{split}
 \tag{DC12}
\]
Write C_{R,B}(f,h)=C_B(c_{R,f},c_{R,h}) and m_R(alpha;f,h)=E C_{R,B_alpha}(f,h). Thus for every fixed real Schwartz pair its actual mean obeys
\[
 |m_R(\beta;f,h)-m_R(\alpha;f,h)|
 \le C_\ell p_\ell(f)p_\ell(h)|\beta-\alpha|
 \tag{DC13}
\]
uniformly on the same S_Q tail, in fact for all finite alpha,beta there. The derivatives are the actual countable Russo series. No Gaussian envelope is incorrectly imposed pointwise on an arbitrary Schwartz function; its countable positive translate envelope is what pays this bound.

The same original variance envelope SD4 and GKS give, for every finite B and real R,
|C_{R,B}(f,h)|<=A_\ell^2 p_\ell(f)p_\ell(h).
This deterministic bound is uniform in dose because it is uniform in B. A source can be zero or sign-changing, and repeated probes are allowed.

## 5. An elementary monotone-grid process lemma

Let X_R(alpha), 0<=alpha<=M, be right-continuous nonincreasing real random paths. Suppose their means m_R are L-Lipschitz, with the same finite L, and let
v_R=sup_{alpha in[0,M]} Var X_R(alpha).
No independence between values at different doses is required. For N>=1 take the uniform grid alpha_j=jM/N. Monotonicity of both X_R and m_R gives the pointwise deterministic estimate
\[
 \sup_{0\le\alpha\le M}|X_R(\alpha)-m_R(\alpha)|
 \le
 \max_{0\le j\le N}|X_R(\alpha_j)-m_R(\alpha_j)|
       +\frac{LM}{N}.
 \tag{DC14}
\]
For alpha between consecutive grid points, bound X_R(alpha) from above by its left endpoint and below by its right endpoint, then use the corresponding mean differences, each at most LM/N. This proves both deviation directions. The supremum is measurable: a right-continuous path minus a continuous mean has the same supremum over a countable dense set with the terminal endpoint included.

Chebyshev and the elementary maximum-square bound give
\[
 \begin{split}
 P\!\left(\sup_\alpha|X_R-m_R|>
       \varepsilon+\frac{LM}{N}\right)
       &\le\frac{(N+1)v_R}{\varepsilon^2},\\
 \left\|\sup_\alpha|X_R-m_R|\right\|_2
       &\le\sqrt{(N+1)v_R}+\frac{LM}{N}.
 \end{split}
 \tag{DC15}
\]
If v_R->0, first hold N fixed, take R along that sequence, then send N to infinity. This proves convergence of the pathwise supremum to zero in L2 and in probability. If the paths are uniformly bounded, the same conclusion holds in every fixed finite Lp by bounded interpolation. No L-infinity norm convergence is claimed. If a quantitative v_R is available, N=ceil(v_R^{-1/3}) when 0<v_R<=1 gives an O((1+LM)v_R^{1/3}) L2 bound; no rate is needed below.

The random paths themselves need not be Lipschitz. They are allowed to jump. What the argument controls is their distance from uniformly regular deterministic means, using their order and their separate-dose fluctuation bounds.

## 6. Conditional application to CA and signed Gaussian envelopes

Retain CA's ORIGINAL independent rational masks at their actual dose alpha. Its annealed comparison and positive calibration rho enter only through the previously proved variance bound. Write
e_R(M)=sqrt(2delta_R/3)+sqrt(eta_R(M/rho)),
where rho>0 and eta_R are precisely CA1/CA14. For each fixed M, eta_R(M/rho)->0 on S_Q. On a hypothesized SAME-LIST sequence R_n with delta_{R_n}->0, CA17 and its positive-source extension prove
\[
 \sup_{0\le\alpha\le M}
 \sqrt{\operatorname{Var}C_{R,B_\alpha}(a_R,a_R)}
 \le K^2 e_R(M),\qquad 0\le a_R\le Kb_R .
 \tag{DC16}
\]
The sufficiently large tail also satisfies CA's required small-single-site activity condition. This is an adopted theorem, not a new proof that a Binder-vanishing branch exists.

For 0<=c_R<=C_cb_R and 0<=d_R<=C_db_R, rescale the two sources to envelope one and use
C(c,d)=[V(c+d)-V(c)-V(d)]/2.
The centered L2 triangle inequality applied to DC16 gives standard deviation at most 3 C_c C_d e_R(M). Their covariance path is nonincreasing by DC5, and its mean has Lipschitz constant at most C C_c C_d by DC10. Therefore DC14--DC15 prove
\[
 E\left[\sup_{0\le\alpha\le M}
 |C_{B_\alpha}(c_R,d_R)-E C_{B_\alpha}(c_R,d_R)|^2\right]
 \longrightarrow0
 \tag{DC17}
\]
on exactly that same hypothesized sequence. This upgrades a supremum of individual variances to a statement about one explicitly coupled path.

For real Gaussian-envelope arrays, write c=c^+-c^- and d=d^+-d^-. Their covariance is the signed sum of four positive-pair covariances, each covered by DC17, with the SAME masks at every dose. The supremum triangle inequality proves DC17 for these real arrays too. This is a positive-part reduction; it does not assign monotonicity to the signed path or a Loewner order to the full covariance matrix. A finite family has only finitely many entries, so the simultaneous maximum of their path errors also converges to zero in L2.

## 7. All fixed Schwartz covariance paths

The direct mean Lipschitz estimate DC13 already applies to all fixed Schwartz probes. To transfer concentration beyond Gaussian envelopes, use a fixed smooth cutoff 0<=chi<=1, equal to one on the unit ball and zero outside radius two, and f^{(L)}(u)=chi(u/L)f(u). For fixed L the normalized source is bounded by a fixed multiple of b_R, independent of R. The constant may grow with L, which is why the order of limits matters.

The SD variance envelope and coefficient positivity imply, for every finite B and every real R,
\[
 \begin{split}
 |C_{R,B}(f,h)-C_{R,B}(f^{(L)},h^{(L)})|
 &\le\varepsilon_L(f,h),\\
 \varepsilon_L(f,h)
 &=A_\ell^2[
 p_\ell(f-f^{(L)})p_\ell(h)
 +p_\ell(f^{(L)})p_\ell(h-h^{(L)})]\longrightarrow0 .
 \end{split}
 \tag{DC18}
\]
The same deterministic bound holds uniformly over the entire common-mask path and over its means. Thus the supremum difference between the two centered covariance paths is at most 2epsilon_L. Apply DC17 at fixed L, then let R_n grow, and only then let L grow. For any finite fixed real Schwartz family f_1,...,f_k,
\[
 \boxed{\quad
 E\!\left[
 \max_{1\le i,j\le k}\sup_{0\le\alpha\le M}
 \left|C_{R_n,B_\alpha}(f_i,f_j)
          -m_{R_n}(\alpha;f_i,f_j)\right|^p\right]
 \longrightarrow0,\qquad 1\le p<\infty .
 \quad}
 \tag{DC19}
\]
For p=2 this follows as stated; the uniform deterministic SD bound gives every other fixed finite p. Repeated probes and zeros are included. This conclusion concerns the covariance matrix of the fresh free model, as a function of the common mask. It does not sample spins jointly across doses.

The matrices of actual means are positive semidefinite at each dose and uniformly bounded, and DC13 bounds each entry's Lipschitz constant. For a fixed finite family, every sequence has a subsequence on which those means converge uniformly on [0,M] to a deterministic continuous Lipschitz positive semidefinite matrix curve. One direct proof extracts entrywise convergence on a countable dense dose set and then uses the common Lipschitz constants and a finite grid to make the convergence uniform. No covariance operator or boundary condition is thereby identified. Along any such subsequence, DC19 yields
\[
 \max_{i,j}\sup_{0\le\alpha\le M}
 |C_{R_n,B_\alpha}(f_i,f_j)-C_*(\alpha;i,j)|
       \longrightarrow0\quad\hbox{in probability}.
 \tag{DC20}
\]
For nonnegative probes each corresponding entry of this limit curve is nonincreasing. Only extraction, not convergence of the whole sequence, is asserted.

## 8. Limits, remaining gaps and the unchanged CG scope

The finite product derivative and the one-hole bounds require no small-Binder assumption. The critical finite-mask and countable-mask laws are built at fixed R first. Original source cutoffs, true free outer boxes and the finite plane cutoff are removed in the order justified in Section 3. The uniform constants are then taken only along the unchanged CA list. In the path theorem M is fixed, and the CA small-Binder sequence is hypothetical. Grid refinement is taken after the fixed-grid variance limit; the non-Gaussian Schwartz cutoff is taken after the corresponding fixed-cutoff scale limit.

Uniform Lipschitz means plus centered concentration do not identify the means. Even an abstract deterministic path X_R(alpha)=c, c>0, satisfies both properties and has a positive large-dose tail. This is only a logical example, not an Ising counterexample. The proof gives no lower response, no susceptibility-scale contraction, and no justification for sending M to infinity jointly with R or claiming an R-first zero-tail.

There is no newly specified spin-field process. For each dose one may separately sample fresh spins in the deleted model, but the common uniforms specify only the MASKS and hence their conditional covariance functions. Marginal spin laws and covariance paths do not determine the cross-dose joint spin law. No tightness, Gaussian process limit or increment control for such unspecified spins follows from DC19--DC20. A matrix curve can also remain degenerate or depend on the extracted sequence.

This note neither changes nor retroactively expands the separately frozen CG manuscript. CG's explicitly stated covariance variances are separate-dose quantities, and its all-moment Gaussianizing composition has its own author and independent-review procedure. The present proof uses CA17--CA19 and the older SD3--SD4 directly; it does not take CG's new all-order or distribution-space assertions as premises. The new contribution here is the actual dose derivative and the common-mark uniform covariance path consequence, including the direct Schwartz mean Lipschitz budget.

The law throughout is the independent rational plane mask followed, when a covariance is evaluated, by a fresh zero-field free Ising model. It is not the spin law conditioned on observed values, the annealed partition-ratio mask, a native first-current record or a four-mark collision-conditioned law. The original normalization V_R is never replaced. The original conformal-limit problem, its non-Gaussian amplitude and the mean-screen identification remain open.

## 9. Exact sources and reading/author boundaries

The CA main and complete nonauthor review were actually fetched by immutable object and freshly read in full, 350 and 322 lines respectively. Both were also fetched by their exact paths at commit 24d83b0cf1733542643f25404c0ed8aa1cc61afe, and their complete strings and returned server Git identities matched. The paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. This proof adopts CA's actual fresh-domain one-hole bound, original Gaussian plane calibration, and original independent-mask concentration on the same declared scale list. Its elementary product differentiation does not require the cavity calibration to be reproved here.

| Source | Actual Git blob; UTF-8 B / literal LF; SHA-256 | Actual fresh scope and use |
| --- | --- | --- |
| CA work/cavity-calibrated-independent-vacancies.md | 88e1072bb9567e38c83d8a03d62909959c137afc; 20876 /350; 81218b5187f3ef1aa8c0463f3d4e3f63af4b58fd450a069dd5a0373539077316 | Full 1--350. Reconstructed one-hole direction/repeated labels, independent rational law, original budget and CA17--CA19. Other CA finite calibration steps were read; their full ancestor audit is not claimed anew. |
| CA work/review-cavity-calibrated-independent-vacancies.md | 72c86ca8e530df64ecca86a024fdda6efe2957f1; 26130 /322; ebd17133214185272170377855be059fba38c6cebee79311c300971091cf6d75 | Full 1--322. Exact assumptions, signed reduction, list/tail order and the prior AV author/reviewer boundary checked. Peer unit's root and this unit's root are not merged identities. |
| Own work/schwartz-defect-tangent.md, SD | 27ef8230523c78b41ca443801188119f90d42d78; 20416 /294; 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 | Fresh 1--151, specifically the complete integer-translate construction SD3 and variance SD4. No new whole-paper audit of Lee--Yang, all-order cumulants or fourth-defect limits is needed for this note. |
| CG author manuscript, All Schwartz moments of an independently punctured field on a Gaussianizing branch | 0cfbcebbed2df8a679cd4f2e53f752dca66c8a51; 25994 /276; 496dc7bad4167409f35c4aefae86a5348c73160afca7da93db996263af1d8911 | Fresh 1--151 and 188--276 for orientation, source pointers and separation of the two scopes; 152--187 were not freshly read. No new CG mathematical conclusion is adopted and no independent CG review is claimed. |

All four complete fetched strings had their UTF-8, literal LF, SHA-256 and Git identities independently recomputed at 2026-10-08 11:58:54 UTC. SD's old positive envelope is explicitly reconstructed in DC11--DC12; original variance domination in DC18 uses its already published variance half only. Original DSS is used at CA's precise finite covariance interface, including the fresh deleted graph and arbitrary induced fields. This note does not claim a new external primary-paper retrieval or full DSS proof audit, and it does not extend DSS to a Loewner statement.

The Russo product identity and monotone finite-grid lemma are elementary steps proved above, not claimed as newly discovered general probability theorems. Their application to CA's precise independent law and unchanged normalized fields is the new composition. No broad novelty or absence-of-literature claim is made. No numerical experiment, enumeration or Monte Carlo calculation supports any conclusion. All older author manuscripts, including CG, and every peer file remain unchanged. This complete new author text is frozen in session memory only and still requires a separate nonauthor review and any separately authorized preservation. The final memory-only statement preserves author-freeze history. The raw candidate was actually saved as b48b4b56ad2e8923520668475db8887d9f4ee363 and fully read back at 2026-10-08 12:07:24 UTC. The separately actual complete raw-review prefix is 7f4f72737909a940636a63d4c07b67ff590575fc, 23355 B /139 LF, SHA-256 526a327387b3c391e8a44ab1e789a54bec184d5c8589e7a8cda0b18ef4f5f6c4, with complete readback at 2026-10-08 12:45:47 UTC. Canonical binding and path/tree/commit/ref publication are separate later operations.
