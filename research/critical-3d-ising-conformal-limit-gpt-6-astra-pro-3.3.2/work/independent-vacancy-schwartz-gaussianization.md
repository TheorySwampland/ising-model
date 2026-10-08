# All Schwartz moments of an independently punctured field on a Gaussianizing branch

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's coordinating investigator. This is a new composition of the separately attributed CA covariance concentration, SD Schwartz/Lee--Yang estimates and CLK finite fourth-kernel comparison. Those manuscripts and other units are unchanged. The present text is an author candidate; independent review, actual preservation and publication are separate later actions. The candidate-stage wording is preserved as history. This canonical links the complete [nonauthor review](review-independent-vacancy-schwartz-gaussianization.md). The review requires no mathematical or scope repair; later developments are not premises of this frozen proof.

The result concerns the actual experiment that samples an independent plane mask and then samples a fresh free Ising model in its complement. On the same specified scale list, conditional on a branch where the original Gaussian-source Binder deficit tends to zero, every fixed Schwartz cylinder has an entire moment-generating function asymptotic to the Gaussian with its actual PRELIMIT averaged covariance. All mixed moments have the corresponding Wick asymptotics. The field laws are tight and every subsequential limit along that branch is Gaussian, possibly degenerate. Convergence or identification of the averaged covariance is not supplied. This neither proves the existence of that branch nor solves the original non-Gaussian conformal-limit problem.

## 1. Original normalization and the actual deleted-field experiment

Use the prescribed zero-field critical free nearest-neighbor Ising state on Z^3. For every real R>=1 put
\[
 g(u)=e^{-|u|^2/2},\qquad w_R(x)=g(x/R),\qquad
 V_R=E\left(\sum_xw_R(x)\sigma_x\right)^2,\qquad
 B_R=-\kappa_4\left(V_R^{-1/2}\sum_xw_R(x)\sigma_x\right)
     =2\delta_R .
 \tag{CG1}
\]
Thus V_R is always the variance in the original full state. It is not replaced by a random deleted-domain variance, a compact-source variance or a fitted scaling power. The retained SD framework gives 0<B_R<=2.

For a finite deterministic set B of deleted vertices, sample the genuine zero-field free state on Z^3\B, embed its field by zero at deleted coordinates, and define
\[
 \Psi_R^B(f)=V_R^{-1/2}\sum_{x\notin B} f(x/R)\sigma_x,\qquad
 C_{R,B}(f,h)=E_B\Psi_R^B(f)\Psi_R^B(h).
 \tag{CG2}
\]
For fixed R and Schwartz f the lattice source is summable, so this is a bounded random variable and all its moments and complex exponential moments exist. The spin field itself is a tempered lattice distribution. Its conditional mean is zero by spin flip. The notation E_B denotes the newly sampled induced free model, not original spins with their coefficients merely masked.

The domain statements below hold uniformly over all finite deterministic B. Consequently they may be integrated against any probability on such B at a fixed R. In the CA application B is finite almost surely because its independent inclusion probabilities have finite sum. No original-current posterior, collision conditioning or auxiliary vacuum is used as a replacement mask law.

## 2. A fourth-defect and covariance envelope uniform over the deleted domain

Fix ell>3 and let p_ell(f)=sup_u(1+|u|)^ell |f(u)|. SD3--SD4 give a constant A_ell independent of the real scale and the test. Their construction dominates |f(./R)| by a positive summable combination of integer translates of w_R, with total coefficient at most A_ell p_ell(f). The original variance square root and the original positive-source fourth-defect fourth root are subadditive and translation invariant. The proof uses translation invariance only in the original full state.

The adopted CLK16 comparison says, on a common finite vertex set and for 0<=J'<=J, that the zero-field fourth truncated correlation satisfies 0<=-U_4^{J'}(x_1,x_2,x_3,x_4)<=-U_4^J(x_1,x_2,x_3,x_4), including repeated labels. To use it for deletion, set the incident couplings of B to zero and put source coefficient zero at B. The extra isolated spins then have no effect. Apply this inequality first at finite sources in a finite free graph, and sum against nonnegative coefficients. GKS gives the analogous variance comparison. Free exhaustion followed by the summable source cutoff at fixed R gives
\[
 \begin{split}
 E_B|\Psi_R^B(f)|^2
 &\le E_B\Psi_R^B(|f|)^2
 \le A_\ell^2p_\ell(f)^2,\\
 0\le D_{4,R,B}(|f|)
 &:=-\kappa_{4,B}\bigl(\Psi_R^B(|f|)\bigr)
 \le A_\ell^4p_\ell(f)^4B_R,\\
 |C_{R,B}(f,h)|
 &\le A_\ell^2p_\ell(f)p_\ell(h).
 \end{split}
 \tag{CG3}
\]
The first inequality for a complex f is understood as the absolute-square bound; the covariance in the last line is complex bilinear with no conjugation. Positive correlations bound absolute coefficient sums.

The finite comparison, followed by SD's ORIGINAL-state envelope, is the reason these bounds are uniform in B. No translated environment is equated to a punctured environment. No general monotonicity of higher Ursell functions is assumed. For a fixed R the error from truncating any source is bounded by its lattice l1 tail divided by sqrt(V_R), deterministically in every deleted model, which justifies the moment and exponential passages used here.

## 3. Conditional all-order cumulants, including signed probes

For a nonnegative finite source a in any finite ferromagnetic model, the retained scalar Lee--Yang product and its paired-zero power sum give
\[
 E e^{zX_a}=e^{\gamma_a z^2/2}\prod_j(1+\alpha_{j,a}z^2),\qquad
 \alpha_{j,a}\ge0,\qquad D_4(a)=12\sum_j\alpha_{j,a}^2,
 \qquad
 |\kappa_{2m}(X_a)|\le
 \frac{(2m)!}{m}12^{-m/2}D_4(a)^{m/2},\quad m\ge2.
 \tag{CG4}
\]
Here X_a=sum_x a_x sigma_x is the linear spin observable. Its generating function and its scalar cumulants are distinguished explicitly. A possible Gaussian entire factor contributes only to order two. The power-sum inequality is sum alpha^m<=(sum alpha^2)^{m/2}. The fixed-source finite-volume and summable-source passages are those of SD9/UC16. The external input is the positive-source product; a signed-source Lee--Yang zero theorem is not required.

For clarity, the positive polarization calculation is repeated. For n positive sources, the mixed cumulant equals (1/n!) sum_{S subset [n]}(-1)^{n-|S|} times the scalar cumulant of their subset sum. Normalize each source by its p_ell seminorm and by sqrt(V_R). For every subset, its deleted-domain fourth root is at most its original-state fourth root, which is at most n A_ell B_R^{1/4}. CG4, the 2^n subsets, and n^n<=e^n n! give the positive-slot bound. Expanding the positive and negative parts of each real source costs a further factor at most 2^n. Zero probes are immediate. Exactly the SD constant therefore works uniformly in every B:
\[
 \left|\kappa_{2m,B}\bigl(
 \Psi_R^B(f_1),\ldots,\Psi_R^B(f_{2m})\bigr)\right|
 \le \frac{(2m)!}{m}K_\ell^{2m}B_R^{m/2}
       \prod_{j=1}^{2m}p_\ell(f_j),\qquad
 K_\ell=4e A_\ell12^{-1/4},\quad m\ge2 .
 \tag{CG5}
\]
Odd cumulants vanish. The f_j here are arbitrary fixed real Schwartz functions, with repetitions allowed; complex coefficient combinations follow by multilinearity. Positive/negative parts need not be smooth: the finite-source inequality and SD envelope require only summability and the seminorm bound. Smoothness is used for the later field space.

This is an all-order estimate for the conditional induced Ising law, before averaging the mask. The fourth-kernel comparison enters once, through CG3 and positive subset sums. It is not being extended without proof to a signed higher-order monotonicity statement.

## 4. An entire-cylinder approximation uniform in the mask

Fix real Schwartz functions f_1,...,f_k. For z in C^k define
\[
 F_z=\sum_{j=1}^k z_j f_j,\qquad
 r(z)=\sum_j|z_j|p_\ell(f_j),\qquad
 u_R(z)=K_\ell^2 r(z)^2\sqrt{B_R},\qquad
 {\cal M}_{R,B}(z)=E_B e^{\Psi_R^B(F_z)} .
 \tag{CG6}
\]
All covariance and cumulant forms below are complex multilinear. At each fixed R, the generating function is entire because the finitely many sampled l1 sources bound the exponent deterministically, uniformly in B.

On the balanced convex region u_R(z)<1, CG5 gives a normally convergent cumulant series, with
\[
 {\cal M}_{R,B}(z)=
 \exp\left\{\tfrac12 C_{R,B}(F_z,F_z)+{\cal R}_{R,B}(z)\right\},
 \qquad
 |{\cal R}_{R,B}(z)|
 \le\sum_{m\ge2}\frac{u_R(z)^m}{m}
 \le \frac{u_R(z)^2}{2(1-u_R(z))}.
 \tag{CG7}
\]
This identity first holds near zero, where the actual generating function has its usual analytic logarithm. Both that generating function and the exponential of the normally convergent cumulant series are analytic on the whole connected region; the identity theorem extends their equality there. This constructs the required branch without assuming that an arbitrary signed source has Lee--Yang zeros on an axis.

Using CG3 in the quadratic term gives the explicit conditional estimate
\[
 \left|{\cal M}_{R,B}(z)
       -e^{C_{R,B}(F_z,F_z)/2}\right|
 \le e^{A_\ell^2r(z)^2/2}
       \left[\exp\!\left\{\frac{u_R(z)^2}{2(1-u_R(z))}\right\}-1\right].
 \tag{CG8}
\]
It is uniform in B. On a branch B_R->0, each fixed compact set of z eventually has u_R<=1/2, and the right side is O(B_R), with a constant depending on that compact set and the fixed probes. This part of the argument uses no covariance concentration and applies to any law of finite masks: it approximates that law's mixture by the corresponding mixture of centered Gaussians with RANDOM conditional covariance.

## 5. The CA input and the extension from Gaussian envelopes to all Schwartz probes

Now specialize to the exact CA original independent rational plane mask. Keep the unchanged PD/AV/CA selected list of real scales, denoted S_Q, the plane P={x_1=0}, and its fixed Gaussian plane normalization lambda_R^{pl,G}. Explicitly the coefficients and inclusion probabilities are
\[
 q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G},\qquad
 \Pi_{\alpha,R}(i\in B)=
 \frac{\alpha q_{R,i}}{1+\alpha q_{R,i}},\qquad i\in P,\quad \alpha\ge0.
 \tag{CG9}
\]
Here lambda_R^{pl,G} is precisely the unchanged quantity of CA11--CA12 and its referenced PD calibration, not a newly chosen normalization. The needed adopted facts are sum_i q_{R,i}<infinity at each R, q_R^*->0 on S_Q and the CA covariance-concentration statement below. The law in CG9 is a product law on site flags. After sampling it, sample the actual free spins in Z^3\B as in CG2.

For any deterministic real arrays |c_{R,x}^{(j)}|<=C_j w_R(x)/sqrt(V_R), CA19 proves on every hypothesized SAME-LIST branch R_n in S_Q with delta_{R_n}->0 that
\[
 \sup_{0\le\alpha\le M}
 \operatorname{Var}_{\Pi_{\alpha,R_n}}
 \left(E_B\left\{
    \left[\sum_xc_{R_n,x}^{(i)}\sigma_x\right]
    \left[\sum_yc_{R_n,y}^{(j)}\sigma_y\right]\right\}\right)
 \longrightarrow0
 \qquad(M<\infty).
 \tag{CG10}
\]
Deleted coordinates in the sums are zero. This is an adopted theorem of CA, including its exact cavity-calibrated transfer from the annealed mask to the independent one. Its proof retains the actual original V_R and a finite single-vacancy ratio rho>0, and supplies no convergence rate for the finite-box boundary error. The supremum concerns separate variances at each dose, not a pathwise supremum of a jointly coupled process. Existence of the Binder-vanishing branch is not asserted.

Arbitrary Schwartz functions need not be bounded by a fixed multiple of the Gaussian. To pass beyond this hypothesis, choose a fixed smooth cutoff 0<=chi<=1, chi=1 on the unit ball, chi=0 outside the radius-two ball. Let f^{(L)}(u)=chi(u/L)f(u). For every fixed L this is compactly supported and is bounded by some finite constant times g(u), with that constant independent of R. Also p_ell(f-f^{(L)})->0 as L->infinity. CG3 implies, deterministically for every B and R,
\[
 \begin{split}
 |C_{R,B}(f,h)-C_{R,B}(f^{(L)},h^{(L)})|
 &\le \varepsilon_L(f,h),\\
 \varepsilon_L(f,h)
 &=A_\ell^2\{p_\ell(f-f^{(L)})p_\ell(h)
       +p_\ell(f^{(L)})p_\ell(h-h^{(L)})\}
 \longrightarrow0 .
 \end{split}
 \tag{CG11}
\]
For real random variables, their standard-deviation difference is at most the L2 norm of their difference, since centering is an orthogonal projection. Apply CG10 at fixed L, followed by CG11, and let R_n grow BEFORE L. It follows that, for every fixed real Schwartz pair,
\[
 \boxed{\quad
 \sup_{0\le\alpha\le M}\tau_{ij}(\alpha,R_n)\longrightarrow0,\qquad
 \tau_{ij}(\alpha,R)=
 \sqrt{\operatorname{Var}_{\Pi_{\alpha,R}}
        C_{R,B}(f_i,f_j)} .
 \quad}
 \tag{CG12}
\]
The truncation error is uniform in the dose because CG11 is uniform in B. No uniform Gaussian-envelope constant as L grows, no automatic power rate and no simultaneous source-cutoff/scale exchange is used. Entrywise concentration of each fixed finite Schwartz covariance matrix is the resulting extension of CA19.

## 6. Averaging the actual generating functions around the prelimit mean covariance

Let bar C_{alpha,R}(f,h)=E_{Pi_{alpha,R}} C_{R,B}(f,h), and let cal M_{alpha,R}(z) denote the generating function of the actual mask-then-free-spin mixture. This averaged covariance is deterministic and positive semidefinite on real tests; CG3 bounds it uniformly. Define the complex centered variable
\[
 W_B(z)=\tfrac12\{C_{R,B}(F_z,F_z)
                      -\bar C_{\alpha,R}(F_z,F_z)\}.
 \quad
 E_\Pi W_B=0,\qquad
 |W_B|\le A_\ell^2r(z)^2,\qquad
 E_\Pi|W_B|^2
 \le\tfrac14\left(\sum_{i,j}|z_i z_j|\tau_{ij}(\alpha,R)\right)^2 .
 \tag{CG13}
\]
The final inequality is the L2 triangle inequality for centered REAL covariance entries with complex coefficients. It needs no order of complex numbers and no matrix-valued concentration theorem.

The elementary complex identity e^w-1-w=w^2 integral_0^1(1-v)e^{vw}dv gives
\[
 \left|E_\Pi e^{W_B}-1\right|
 \le \tfrac12e^{A_\ell^2r(z)^2}E_\Pi|W_B|^2 .
 \tag{CG14}
\]
Average CG8 first, then factor out exp(bar C(F_z,F_z)/2) and apply CG13--CG14. For any compact K in C^k, on the sufficiently large B_R->0 tail there is a finite C_{K,f} such that
\[
 \begin{split}
 \sup_{z\in K}
 \left|{\cal M}_{\alpha,R}(z)
       -e^{\bar C_{\alpha,R}(F_z,F_z)/2}\right|
 &\le C_{K,f}\left[
       B_R+\sum_{i,j}\tau_{ij}(\alpha,R)^2\right],\\
 \sup_{0\le\alpha\le M}\sup_{z\in K}
 \left|{\cal M}_{\alpha,R_n}(z)
       -e^{\bar C_{\alpha,R_n}(F_z,F_z)/2}\right|
 &\longrightarrow0 .
 \end{split}
 \tag{CG15}
\]
All constants on this display depend only on the fixed family, compact K and chosen seminorm, once B_R is sufficiently small. The actual mean covariance is retained at EVERY prelimit scale and dose. An unproved limit for it is never inserted into an exponential. The conditional Ising remainder is O(B_R); the mixing error is paid by the variance of the conditional covariance.

If the fixed probes already have Gaussian envelopes, CA supplies its quantitative delta-plus-calibration-error bound for the second term. For arbitrary Schwartz probes this proof gives the displayed convergence by a cutoff argument, without claiming the same rate.

## 7. All mixed moments and finite-dimensional limits

Fix n tests, allowing repetitions. Both functions in the difference in CG15 are entire. Cauchy's integral formula on a fixed polydisc for their relevant mixed derivative gives
\[
 \sup_{0\le\alpha\le M}
 \left|
 E_{\alpha,R_n}\prod_{j=1}^n\Psi_{R_n}^B(f_j)
 -\sum_{\pi\in\operatorname{Pair}(n)}
     \prod_{\{a,b\}\in\pi}\bar C_{\alpha,R_n}(f_a,f_b)
 \right|\longrightarrow0 .
 \tag{CG16}
\]
Here Pair(n) denotes all pairings of [n]. For odd n the pairing sum is zero and the mixture moment is exactly zero by conditional spin flip. For n=2 the identity is exact at every scale. For all even n>=4 this is the full Wick asymptotic, including signed noncompact probes and repeated slots. Taking mixed derivatives is justified by the locally uniform complex estimate, not by convergence of only the fourth moment or by a formal cumulant expansion after mask averaging.

For any deterministic doses alpha_n in [0,M], the finite covariance matrices are bounded. Whenever a subsequence of their ACTUAL means converges to a matrix C_*,
\[
 \big(\Psi_{R_n}^B(f_1),\ldots,\Psi_{R_n}^B(f_k)\big)
 \ \Longrightarrow\ {\cal N}_k(0,C_*),
 \qquad
 \text{all its mixed moments converge to the same Gaussian moments}.
 \tag{CG17}
\]
The limit matrix may be singular. For example convergence in distribution follows by putting z=i t in CG15 and using the continuous Gaussian characteristic function; the moment conclusion already follows from CG16. No convergence of the matrix on the whole scale list is claimed.

This Gaussian criterion and the positive-source Lee--Yang mechanism are classical and were already used for the unpunctured field in SD. The additional deduction here is their uniform deleted-domain form, the Schwartz-tail extension of CA and the exact original independent-mask mixture conclusion with its prelimit mean.

## 8. Tightness as tempered distributions and identification of every limit

For completeness the second-moment envelope also gives field tightness; it is not inferred from finite-dimensional convergence alone. Let h_n, n in N^3, be the real normalized Hermite basis of L2(R^3), with harmonic-oscillator eigenvalue 2|n|+3. There are C_ell,a_ell<infinity such that
\[
 p_\ell(h_n)\le C_\ell(1+|n|)^{a_\ell}.
 \tag{CG18}
\]
One direct justification is to dominate the weight (1+|u|)^ell by finitely many polynomial weights of an integer degree larger than ell, apply the ordinary H^2-to-L-infinity Sobolev bound in three dimensions to each polynomial times h_n, and then use the raising/lowering formulas. Each multiplication by u_j or derivative partial_j changes a Hermite index by one with coefficient bounded by a constant times sqrt(1+|n|). The resulting finite sum of L2 norms has polynomial growth. This only proves existence of a polynomial exponent; no sharp exponent is needed.

Define the negative Hermite Hilbert norm of a distribution phi by
||phi||_{-p}^2=sum_n(1+|n|)^{-2p}|phi(h_n)|^2. Choose p with 2p>2a_ell+3, since there are O((1+m)^2) indices of total degree m. CG3 and Tonelli give, uniformly over R, every finite deterministic B, and every mixture of such masks,
\[
 E\|\Psi_R^B\|_{-p}^2
 \le A_\ell^2
       \sum_{n\in{\mathbb N}^3}(1+|n|)^{-2p}p_\ell(h_n)^2
 <\infty .
 \tag{CG19}
\]
In particular the field belongs almost surely to this Hilbert space. Balls in the -p space have compact closure in the -(p+1) space because the diagonal inclusion coefficients tend to zero. Markov's inequality gives uniform concentration on those compact sets. The larger negative Hermite Hilbert space embeds continuously into S': a Schwartz test has rapidly decreasing Hermite coefficients, as follows by applying powers of the harmonic oscillator, and the same estimates hold uniformly on bounded Schwartz sets. Thus these laws are tight in a common separable Hilbert space and hence as tempered distributions. The actual lattice distribution agrees with its Hermite expansion by the standard Schwartz Hermite convergence, which the same rapid-coefficient estimates yield.

On the hypothesized same-list B_R->0 branch, take ANY convergent subsequence of these field laws with deterministic bounded doses. Its finite test vectors are distributional limits of CG15. To identify them without silently assuming convergence of their mean matrices, first take a further subsequence of each bounded finite matrix. CG17 makes the already fixed finite-vector law Gaussian on that further subsequence. Therefore it is Gaussian in the original chosen field limit as well. The argument applies to every finite Schwartz family. Equivalently its characteristic functional is centered Gaussian with a continuous positive semidefinite covariance bounded by A_ell^2 p_ell(f)p_ell(h). A zero or degenerate covariance is allowed.

All fixed Schwartz mixed moments along a field-convergent subsequence also converge to the same Gaussian moments. One can see the needed uniform integrability directly from CG15 on compact real z-sets: exponential moments of each fixed linear combination are uniformly bounded on the branch; for finitely many probes, exp(c sum |Psi(f_j)|) is bounded by the sum over 2^k sign choices of exp(c sum +/-Psi(f_j)). These bounds control all polynomial tails. This is a statement about fixed cylinder moments, not an unproved uniform integrability theorem for every distribution-space norm.

## 9. Quantifiers, remaining gates and relation to the original goal

The conditional estimates CG3--CG8 and field tightness hold for every real scale and every finite deleted set. The covariance concentration and Gaussianizing conclusion require the SAME previously specified CA list and a hypothesized subsequence on it with delta_R->0. Their dose uniformity is on each fixed [0,M]. It is not uniform in unbounded alpha at one R, a large-dose/scale interchange, or tightness of a path-valued dose process.

The paper does not identify the actual averaged covariance with a Schur complement, a Dirichlet Green function or any local elliptic operator. It does not prove that a plane-screened covariance mean vanishes when the dose is sent to infinity after the scale, nor that it converges without extraction. Covariance concentration, even when upgraded to all moments, does not supply that missing mean estimate.

The sampling convention is essential throughout: first independent plane flags with their original rational probabilities, then the newly induced zero-field free spin law, normalized by original V_R. There is no assertion of total-variation closeness of entire masks, no actual pin-history replacement, no signed-source stochastic monotonicity and no original-current witness theorem. The variances in CG12 are separate-dose variances.

For the original problem one still needs the fixed pure-power normalization, the full all-real-mesh non-Gaussian spin-field limit with all Schwartz mixed moments, and its stated reflection positivity, clustering and separated-point full conformal covariance. The Gaussianizing branch here is a conditional diagnostic of one alternative, not a proof that the desired original non-Gaussian branch exists or is unique. The original target remains OPEN.

## 10. Exact source identities and actual scope

All six repository objects below were actually fetched by their named paths at commit 24d83b0cf1733542643f25404c0ed8aa1cc61afe, and their complete strings, bytes, literal LF, SHA-256 and returned server Git identities matched at 2026-10-08 11:39:23 UTC. This is a source-path identity check, distinct from the mathematical reading scopes. Own paths are in research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/; CA paths are in the corresponding 3.3.3 unit; CLK paths are in research/critical-3d-ising-conformal-limit-defect/.

| Source | Actual Git blob; UTF-8 B / LF; SHA-256 | Root's fresh reading and adoption |
| --- | --- | --- |
| Own work/schwartz-defect-tangent.md, SD | 27ef8230523c78b41ca443801188119f90d42d78; 20416 /294; 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 | All 294 lines read in this continuation; SD3--4 and SD9--14 rechecked. Adopt original Schwartz envelope, positive-source scalar product and factorial signed polarization. |
| Own work/review-schwartz-defect-tangent.md | ab843aa560dba860a0c352a738500e84d7a189dc; 13528 /108; 42b8641968e128449df0b1190add8b94bebf08c152bfbb847faf9d6e3b4a2565 | All 108 lines freshly read. Earlier review roles and source scopes remain those of that report; no second independent review of this new composition is claimed. |
| CA work/cavity-calibrated-independent-vacancies.md | 88e1072bb9567e38c83d8a03d62909959c137afc; 20876 /350; 81218b5187f3ef1aa8c0463f3d4e3f63af4b58fd450a069dd5a0373539077316 | All 350 lines freshly read, initially at afd9d8302e086817aa26ab05be7eeca040e4d7e2. Reconstructed finite cavity, coupling and covariance transfer; adopt its CA11--19 fixed-list original-mask theorem. |
| CA work/review-cavity-calibrated-independent-vacancies.md | 72c86ca8e530df64ecca86a024fdda6efe2957f1; 26130 /322; ebd17133214185272170377855be059fba38c6cebee79311c300971091cf6d75 | All 322 lines freshly read. CA reviewer's prior AV authorship is retained; AV has its own separate review. This is not a new full re-audit of every CA ancestor. |
| Defect work/signed-energy-product.md, CLK | 4b31d0e121b4678328a042b8ca4518afc62bb4b0; 11241 /303; 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5 | All 303 lines freshly read. Reconstructed the finite four-state clock comparison and CLK16, including repeated labels. Later signed-uniqueness claims are not inputs here. |
| Defect msg/signed-energy-product-review.md | ea7d2b39e8d9b95ac7eef359b0dc595babf773ef; 9803 /163; 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6 | All 163 lines freshly read. Adopt the finite comparison with its explicit normalizers; no claim of a new review of all Ginibre-history inputs. |

CA's 53-line input/cavity-calibration-source-audit.md was also freshly read in full, actual 7ddd0867410f7f326d9ce074613028411e90777c. Only the CLK and CLK-review provenance entries of its 2356-line source ledger 44e621d27c598eb3ca0a5c1651da9d594ea7d146 were inspected; that is not described as a whole-ledger read. These readings keep each unit's assertions tied to its assumptions and proof, not to unit rank.

The positive-source primary check was Newman (1975), https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf, actual parsed lines 0--147: setup, positive-source theorem, Proposition2 paired product and Theorem3/(2.4) power sum, with the nearby moment statements in that range. This is not a fresh full-paper audit or a fresh reading of Theorems8--10. SD's older independent matrix/root and UC proofs retain their own original source audits. The finite CLK proof was reconstructed from the actual peer manuscript, not attributed to a newly read original Ginibre paper.

No numerical experiment, current enumeration or new sampling computation supplies this proof. No other unit, earlier source file, path, tree, commit, ref or Forum was modified to derive it. This author candidate is frozen only after its internal checks and remains subject to a separate complete nonauthor review. The raw candidate was subsequently saved as 0cfbcebbed2df8a679cd4f2e53f752dca66c8a51 and fully read back at 2026-10-08 11:48:08 UTC. The separate complete raw-review prefix was saved as 03a46042c67fa5873cfd8d291a62c845c9efb8a3, 28529 B /134 LF, SHA-256 748aef025db62b5f93550cf9e3c5a56bca8f161cee6fac379392ec76a0bd7827, and fully read back at 2026-10-08 12:07:25 UTC. Canonical binding and path/tree/commit/ref publication remain distinct subsequent actions.
