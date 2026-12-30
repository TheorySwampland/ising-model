# Independent review: exact-source conditional heat-bath drift

Ising 3.3.9, batch 12. Designated nonauthor reviewer: cycle_scale. Author: multi_terminal. This is the root-assigned full mathematical and scope review of [local-source-drift](../work/local-source-drift.md) and its [handoff](local-source-drift.md). It is not an author self-check or an additional review of the reviewer's periodic-decimation branch.

## 1. Verdict and immutable objects

**PASS. No author revision is requested.** I read the complete main text, including all LD1–LD30 statements, proofs and source/scope section, and the complete handoff. An initially truncated display of the main text was repaired by separate reads of the missing middle and final ranges before the verdict. The proof does establish the announced obstruction for the unregularized, exactly source-conditioned local heat-bath drift. Its \(L^1\) conclusion has a separate moment proof; it is not inferred merely from a large \(L^2\) norm.

The reviewed identities are:

| Object | Bytes | LF | SHA-256 | Git blob |
|---|---:|---:|---|---|
| work/local-source-drift.md | 28668 | 439 | f352cc54f92c39728d48ae16b32600f63c2c5709b9807bac020e2186352983a3 | c9ecd148a75c67e588dc29476ead7c3c2a7a99f7 |
| msg/local-source-drift.md | 14825 | 188 | 59942b0e5844c96483a59f05d8bbd6f874ae8d388e4f535d89e1b51c51c754a6 | eae6f74da34dcb8407a8c019e8e718828914c145 |

Both files were again checked against these identities during this review. They were not edited. The published own-unit baseline is \(60ba64860e3fa9414f83d673532a0076c490d4d3\); batch-12 mathematical intake is \(bc175f5bff3d515466877fba44e8a886c1953bf3\). The older peer source below is deliberately pinned at its actual adopted version.

The scale conclusion uses the explicitly inherited original-state compact-source susceptibility interface and critical divergence, alongside the score and finite GHS inputs specified below. It needs neither an anomalous exponent nor an assumed spin scaling limit. It proves no Gaussian-distance lower bound and no non-Gaussian limiting amplitude.

## 2. Actual source reading and proof dependency

I newly obtained the actual Ising 3.3.2 [DLR score structure text][DS] and completely read its §§1–3, including the parity proof of coercivity, the exponential envelope and the zero-frequency coefficient argument. I independently reconstructed those steps below. I did not replace that proof by its author's or another unit's PASS.

The fetched source content has 18737 bytes and 425 LF, SHA-256 \(11828d227c4c198dc8a5c1af1d5e0fcbefcf8fc05684aa9e8cf8713f380baf57\), and calculated Git blob \(a9fee930b54c4e04a7f174619f420dda6561327b\), exactly the author's pinned source identity at commit \(3af321246c5c24f3961748deda8c5d8b2675df69\). Whole-object identity verification is not a claim that I newly read all eight sections. Some later text was incidentally displayed while extracting the fetched response; only §§1–3 are the complete adopted reading range for this review.

I also newly read the following own-unit source ranges completely:

| Source | Exact object | Complete range actually read and used |
|---|---|---|
| [multi-terminal](../work/multi-terminal.md) | 30949 B / 574 LF; SHA-256 190f1bfba97e63922ae7497ae11d8cc37f2f226f35f9c1df1bcc8db3ddfe9143; blob 67c33dbc74fcf4fdf59bf28889da452f4acd08ba | §7, including MT29–MT32 and their original-source/all-space comparison context. LD7 uses the fixed compact positive-source \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\) interface and critical divergence. The present obstruction only needs \(V_N/Q_N\to\infty\). |
| [real-response](../work/real-response.md) | 18411 B / 362 LF; SHA-256 a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8; blob 11da5317724ca6acf22f66e39651bbfabae14733 | §§1–2, including the actual critical free-state conventions, finite positive-field GHS interface, bounded-source free-box passage and the recorded original GHS source paragraph. |

The susceptibility comparison and divergence remain inherited inputs. I did not newly reopen every older ancestor of MT29. The finite GHS statement carried by real-response is enough for the elementary fourth-moment upper bound reviewed here. Its primary pointer is Lebowitz, *Communications in Mathematical Physics* 35 (1974), equation (1.8), DOI 10.1007/BF01646608; the recorded [author PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf) was not newly opened during this review.

The author's complete readings of 3.3.7 semigroup-stein and configuration-potential, 3.3.2 review-dlr-score-stein-and-sources, and dlr-score-smoothed-projection are recorded in the author handoff. I did not inherit those complete-read labels. No semigroup, Doob transform, white-noise limit, smoothed-projection theorem, or unvisited ancestor is a premise of the new proof reviewed below. The prior white-noise and smoothing results remain historical attribution in this review; they are not counted as newly established theorems. In particular, the covariance calculation in DS §3 is not itself called a white-noise law.

The new fixed-probe separation and decoder arguments are self-contained finite-observation arguments. They do not require a number-theoretic theorem, a spin Markov closure, or a continuum score equation.

## 3. LD1–LD7: exact original-state score and inherited positive noise

The actual law is the prescribed infinite critical free state on the full cubic lattice. Every original coupling remains \(\beta_c\). For the finite source,
\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
 D_x=\sigma_x-m_x,\quad v_x=1-m_x^2,\quad
 M=\sum_xw_x\sigma_x,\quad B=\sum_xw_xD_x.
\]
The rate-one single-site resampling generator \(L=\sum_x(E_x-I)\) has only finitely many nonzero summands on \(M\), so \(B=-LM\) is a valid cylinder identity without constructing an infinite trajectory.

For fixed exterior spins, the law of \(\sigma_x\) is \((1+s m_x)/2\). Writing any local \(F\) as its even part plus \(\sigma_x\partial_xF\) immediately gives
\[
 E[D_xF]=E[v_x\partial_xF].
\]
This proves the general LD2 derivative formula directly. With \(F=\sigma_y\), the covariance is \(\kappa\mathbf1_{\{x=y\}}\), where \(\kappa=Ev_0\). If \(x\ne y\) and \(x\not\sim y\), \(D_y\) omits \(\sigma_x\), so its covariance with \(D_x\) vanishes. For neighbors, \(\partial_xD_y=-\partial_xm_y<0\); finite \(\beta_c>0\) and \(v_x>0\) imply the strictly negative nearest-neighbor covariance. Cubic symmetry gives one constant \(a_\beta>0\).

Expansion over unordered edges gives
\[
 \operatorname{Var}B
 =\kappa\sum_xw_x^2-2a_\beta\sum_{\{x,y\}}w_xw_y
 =(\kappa-6a_\beta)Q+
 a_\beta\sum_{\{x,y\}}(w_x-w_y)^2.
\]
All weights are extended by zero, so the degree-six identity includes edges leaving the source support. Nonnegative weights give the sharper upper bound \(\operatorname{Var}B\le\kappa Q\). No independence statement is inferred from the finite covariance range.

### Strict positivity was actually checked

The function \(\tanh(\beta\sum_{i=1}^6s_i)\) is odd and permutation symmetric. Its Boolean polynomial has only degrees one, three and five. Its degree-five coefficient is
\[
 c_5=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
 =\frac{z^5}{2(1+z^2)(1+3z^2)}>0,\qquad z=\tanh(2\beta).
\]
The displayed identity follows by substituting the double- and triple-angle rational expressions; in particular the sign is exact and uses no numerical value of \(\beta_c\).

In a finite free box containing all weighted stars, condition on one lattice parity. The other parity is a product of conditional Bernoulli laws, with every conditional variance at least \(v_*=\operatorname{sech}^2(6\beta_c)\). Select five of the six neighbors of each weighted center on the conditioned parity. Distinct such cubic stars share at most two sites, so no selected five-set occurs in another star.

Expand the unconditioned parity spins in the standardized centered-product basis. The coefficient of the selected five-set is exactly
\[
 -w_xc_5\prod_{i\in A_x}\sqrt{u_i}.
\]
The absence of a raw degree-six term is essential: otherwise biased re-expansion could descend into the chosen degree-five term. Lower raw degrees cannot contribute, and the linear terms from centers on the free parity cannot contribute. Conditional Parseval therefore gives \(c_5^2v_*^5\) times the squared source mass on one parity. Conditioning in the opposite direction and retaining the larger parity mass proves
\[
 \operatorname{Var}B\ge \tfrac12c_5^2v_*^5Q.
\]
Pass bounded local expectations through increasing free boxes. Taking cube-indicator weights in the exact covariance identity, the edge-gradient/volume ratio tends to zero. Thus
\[
 s_D=\kappa-6a_\beta\ge\tfrac12c_5^2v_*^5>0.
\]
This is precisely the inherited DS mechanism, with the source quantifiers and finite-to-infinite passage intact.

### The fourth-moment constant is paid by tails

Conditionally on one parity, each opposite-parity score has mean zero and range of length two. The centered bounded-variable exponential estimate gives one-parity mgf at most \(\exp(t^2Q_{\rm parity}/2)\). Cauchy–Schwarz between the two parity exponentials, evaluated at \(2t\), gives
\[
 Ee^{tB}\le e^{t^2Q}.
\]
Optimization in \(t\) gives \(P(|B|\ge r)\le2e^{-r^2/(4Q)}\). Integrating the tail,
\[
 EB^4\le8\int_0^\infty r^3e^{-r^2/(4Q)}\,dr=64Q^2.
\]
The fourth-moment bound is not extracted by a coefficientwise comparison of two exponentials.

For a fixed nonzero nonnegative compact smooth \(f\), cell/Riemann estimates give \(Q_N,W_N\asymp_f N^3\), and the mean-value bound for nearest-neighbor differences gives the edge-gradient sum \(O_f(N)\), for all sufficiently large real \(N\). GKS and the on-site diagonal give \(V_N\ge Q_N\). The adopted MT29 interface gives \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\) and \(V_N/Q_N\to\infty\). These are the actual normalization inputs used later.

## 4. LD8–LD10: fixed source and the order of null sets

The genericity statement is stronger than selecting different weights at each lattice scale. It selects one \(\alpha\), hence one legal test \(f_\alpha=\psi e^{\alpha\cdot u}\), and then retains all positive integers and almost every real scale.

For a nonzero finite integer family \(q\), restrict to the measurable set of scales for which its entire support is active. For a fixed such \(N\),
\[
 F_q(N,\alpha)=\sum_xq_x\psi(x/N)e^{\alpha\cdot x/N}
\]
is not the zero function of \(\alpha\). Choose a direction \(h\) avoiding the finitely many hyperplanes \((x-y)\cdot h=0\). Along every affine line \(\alpha=\eta+th\), the exponents \(h\cdot x/N\) are distinct and all coefficients are nonzero. If derivatives of orders \(0,\ldots,k-1\) vanished at a point, the resulting Vandermonde matrix would force all \(k\) coefficients to vanish. Consequently the analytic line function is nonzero, its zeros are discrete, and Fubini over transverse \(\eta\) proves a null set in \(\alpha\)-space.

There are countably many finite integer families and integer scales. Removing those null sets first gives simultaneous separation at every positive integer for almost every \(\alpha\). For real scales, joint measurability and Fubini on bounded \(N\)-intervals and \(\alpha\)-boxes show that each \(q\) has a null set of bad scales for almost every fixed \(\alpha\). A further countable intersection gives the asserted conull scale set, including the already secured integers.

Every rational relation reduces to one of these integer families. Equality of two weighted-spin values yields a relation with coefficients in \(\{-2,0,2\}\), so the source map on its finite active spin set is injective. Its inverse on the finite image is Borel. This proves equality of the source-observation sigma-fields. At a nonempty good scale, the source value cannot be zero under any spin assignment, by the same rational independence, so a positive deterministic normalization also causes no degeneracy.

A full-measure set of \(\alpha\)'s meets every neighborhood of zero. Multiplication by \(e^{\alpha\cdot u}\) preserves the support and positivity set, and converges to multiplication by one in every smooth seminorm on the fixed compact support. Thus the source can be fixed arbitrarily close to the initially chosen \(\psi\).

The theorem does not assert rational independence for every real \(N\). All later projected-noise limits are along this good-scale set. The included integer subsequence already suffices to refute a proposed norm-vanishing statement quantified over every sufficiently large real scale and every fixed positive compact smooth test.

## 5. LD11–LD17: original outside neighbors and exact normalization

Let \(S_N\) be the active source set, \(I_N\) the weighted centers whose six neighbors all lie in \(S_N\), and \(J_N=S_N\setminus I_N\). At a good scale, the contribution \(B_{I,N}\) is measurable from \(M_N\): its whole star is known from the encoded active spins. The remaining outside spins are still sampled under the original infinite state.

For \(x\in J_N\), choose a neighbor \(y\notin S_N\). The globally nonnegative smooth function \(f\) satisfies \(f(y/N)=0\) and \(\nabla f(y/N)=0\). Taylor's theorem along this one-step segment gives \(w_{N,x}\le C_fN^{-2}\). There are at most \(C_fN^3\) active centers, so
\[
 Q_{\partial,N}=\sum_{x\in J_N}w_{N,x}^2\le C_fN^{-1}.
\]
This proof uses no surface-area estimate and remains valid with internal zero sets, disconnected active sets and irregular support boundary. Nonnegativity is used precisely at the zero-gradient step.

Writing \(C_N=E[B_N\mid M_N]\),
\[
 B_N-C_N=B_{\partial,N}-E[B_{\partial,N}\mid M_N].
\]
Conditional projection is an \(L^2\) contraction, and the weights in this boundary sum are nonnegative. The actual infinite-state negative score covariances therefore give
\[
 E(B_N-C_N)^2\le EB_{\partial,N}^2
 \le\kappa Q_{\partial,N}\le C_fN^{-1}.
\]
No free boundary is imposed on the active source. This estimate would not follow merely by deleting unknown outside neighbors, and the manuscript does not make that substitution.

Orthogonality of conditional expectation now gives
\[
 \operatorname{Var}C_N
 =s_DQ_N+a_\beta\sum_{\{x,y\}}(w_{N,x}-w_{N,y})^2
 -E(B_N-C_N)^2,
\]
so \(\operatorname{Var}C_N/Q_N=s_D+O_f(N^{-2})\). The error due to the boundary is in fact smaller than the gradient error after this division.

Since \(M_N\) is the conditioning variable,
\[
 E(C_NM_N)=E(B_NM_N)=\kappa Q_N.
\]
Both variables have zero mean, so the exact least-squares coefficient is
\[
 \lambda_N=\frac{\kappa Q_N}{V_N}>0,\qquad
 \inf_\lambda E(C_N-\lambda M_N)^2
 =\operatorname{Var}C_N-\frac{\kappa^2Q_N^2}{V_N}.
\]
Division by \(Q_N\), followed by \(Q_N/V_N\to0\), proves LD15.

For \(\mathcal T_N=C_N/(\lambda_N\sqrt{V_N})\) and \(Y_N=M_N/\sqrt{V_N}\), the normalization \(E(\mathcal T_NY_N)=1\) is exact. Direct expansion gives
\[
 \frac{Q_N}{V_N}\|\mathcal T_N-Y_N\|_2^2
 =\frac{\operatorname{Var}C_N}{\kappa^2Q_N}-\frac{Q_N}{V_N}
 \longrightarrow\frac{s_D}{\kappa^2}.
\]
The constant, powers of \(V_N\), and direction of divergence all agree with LD16–LD17.

## 6. LD18–LD23: a separate \(L^1\) proof and its test class

Let \(R_N=C_N-\lambda_NM_N\). The actual zero-field positive-source fourth upper bound \(EM_N^4\le3V_N^2\) follows from the inherited finite positive-field GHS inequality: the third pressure derivative is nonpositive for \(h\ge0\), vanishes at zero by spin symmetry, and its right derivative at zero is the fourth cumulant. Bounded finite-support observables pass this statement through free boxes. No signed-source version is used here.

Jensen gives \(EC_N^4\le EB_N^4\le64Q_N^2\). Since \(V_N\ge Q_N\) and \(0<\kappa\le1\),
\[
 \lambda_N^4EM_N^4
 \le3\kappa^4Q_N^4/V_N^2\le3Q_N^2.
\]
The elementary inequality \((a+b)^4\le8(a^4+b^4)\) proves the displayed constant
\[
 ER_N^4\le8(64+3)Q_N^2=536Q_N^2.
\]
The previous least-squares limit gives \(ER_N^2\ge s_DQ_N/2\) eventually along the good scales. Hölder interpolation in the form
\[
 E|R_N|\ge\frac{(ER_N^2)^{3/2}}{(ER_N^4)^{1/2}}
\]
therefore gives \(E|R_N|\ge c\sqrt{Q_N}\). The upper bound follows from \(ER_N^2\le\operatorname{Var}C_N\le\kappa Q_N\). Dividing by \(\lambda_N\sqrt{V_N}=\kappa Q_N/\sqrt{V_N}\) proves
\[
 \|\mathcal T_N-Y_N\|_1\asymp_f\sqrt{V_N/Q_N}.
\]
This is the announced natural-coefficient statement. It is not a claim that this \(\lambda_N\) minimizes an \(L^1\) objective.

For any real Lipschitz \(g\), changing \(\sigma_x\) changes \(Y_N\) by \(2w_{N,x}/\sqrt{V_N}\), so
\[
 |\partial_xg(Y_N)|\le\operatorname{Lip}(g)w_{N,x}/\sqrt{V_N}.
\]
The exact score identity and \(Ev_x=\kappa\) give
\[
 |E[\mathcal T_Ng(Y_N)]|
 =\frac{\sqrt{V_N}}{\kappa Q_N}
 \left|\sum_xw_{N,x}E[v_x\partial_xg(Y_N)]\right|
 \le\operatorname{Lip}(g).
\]
For \(\|g\|_\infty\le1\), Cauchy–Schwarz gives \(|E[Y_Ng(Y_N)]|\le1\), proving LD22. A bounded witness extracting a fixed fraction of the diverging \(L^1\) norm must have the correspondingly diverging Lipschitz constant in LD23.

This is why the manuscript's large norm cannot be promoted to a Wasserstein lower bound or a failure of Gaussian convergence. The dual witness may resolve the increasingly fine discrete image. The proof restricts one attempted small-remainder norm argument and leaves cancellations against controlled smooth tests open.

## 7. LD24–LD28: decoder, actual projection, and the one-sided gap bound

At a good scale the finite image of \(Y_N\) has \(2^{|S_N|}\) distinct points and a positive minimum separation \(d_N\). For independent standard Gaussian \(Z\), put \(U=Y_N+\varepsilon Z\), \(\varepsilon>0\). Conditional independence gives
\[
 E[B_N\mid U]=E[C_N\mid U].
\]
This equality is a Markov-observation identity; it is not an invalid use of the tower property for two unrelated sigma-fields.

Decode \(U\) by its nearest exact source value. The decoder is correct whenever \(|\varepsilon Z|<d_N/2\). Because \(|B_N|\le2W_N\), its projected function satisfies \(|C_N|\le2W_N\), and the squared error of evaluating \(C_N\) at a wrong decoded point is at most \(16W_N^2\). The Gaussian tail gives
\[
 P(\text{wrong decode})\le2e^{-d_N^2/(8\varepsilon^2)}.
\]
Conditional expectation minimizes squared error. Consequently
\[
 \operatorname{Var}C_N-\operatorname{Var}E[B_N\mid U]
 =E(C_N-E[C_N\mid U])^2
 \le32W_N^2e^{-d_N^2/(8\varepsilon^2)}.
\]
The reverse comparison \(\operatorname{Var}E[B_N\mid U]\le\operatorname{Var}C_N\) follows from conditional Jensen. This proves the full squeeze used in LD25–LD26.

If \((W_N^2/Q_N)e^{-d_N^2/(8\varepsilon_N^2)}\to0\), the normalized projected variance tends to \(s_D\). In particular,
\[
 \varepsilon_N\le d_N/\sqrt{32\log(N+2)}
\]
makes the exponential factor at most \((N+2)^{-4}\), while \(W_N^2/Q_N=O_f(N^3)\). This pays the sufficient condition with no unmentioned scale comparison.

The whole finite image lies in an interval of length \(2W_N/\sqrt{V_N}\). Pigeonhole gives
\[
 d_N\le \frac{2W_N}{\sqrt{V_N}(2^{|S_N|}-1)}
 \le C_fN^{3/2}e^{-c_fN^3},
\]
using a positive inner region for \(|S_N|\ge c_fN^3\) and \(V_N\ge Q_N\asymp N^3\). This is an upper bound, not a lower bound or a Diophantine estimate. It cannot pay any polynomial-resolution assertion. The stated sufficiently fine decoder noise may have to be much smaller still.

The manuscript correctly keeps the earlier Gaussian-smoothed regime \(N\varepsilon_N\to\infty\) outside the obstruction. I have not independently re-reviewed that historical theorem here. The new decoder neither assumes it nor contradicts it.

## 8. LD29–LD30: cubic identity and the generator normalization

Set \(M^{(x)}=M-w_x\sigma_x\), which omits \(\sigma_x\). Direct half-difference gives
\[
 \partial_xM^3=3w_x(M^{(x)})^2+w_x^3.
\]
Applying the exact DLR identity, then expanding \((M-w_x\sigma_x)^2\), yields
\[
 E(BM^3)
 =3E(\mathscr VM^2)
 -6\sum_xw_x^3E(v_xM\sigma_x)
 +4\kappa\sum_xw_x^4,\qquad
 \mathscr V=\sum_xw_x^2v_x.
\]
The coefficient four consists of the three diagonal terms from that square and the additional cubic half-difference term. Replacing \(B\) by \(E[B\mid M]\) inside its pairing with \(M^3\) is legitimate. Replacing it by \((\kappa Q/V)M\) would need a separate controlled remainder, which this calculation does not supply.

For the specified resampling generator,
\[
 \Gamma(M,M)=\frac12[L(M^2)-2MLM]
 =\sum_xw_x^2(1-\sigma_xm_x).
\]
Indeed one update at \(x\) has conditional squared displacement \(2w_x^2(1-\sigma_xm_x)\). Thus \(\Gamma(M,M)\) is generally different pointwise from \(\mathscr V=\sum_xw_x^2(1-m_x^2)\), although both expectations equal \(\kappa Q\). Their products with \(M^2\) cannot be interchanged on that ground. LD30 states the correct pointwise quantity and keeps the unresolved fourth-response pairing visible.

## 9. Scope accepted and execution record

The review accepts the following new content together:

- One fixed legitimate compact smooth test, arbitrarily close to any initial nonzero nonnegative compact smooth test, has exact finite-source coding at every integer scale and a conull set of real scales.
- The conditional local drift retains the actual infinite-state microscopic noise up to an \(O_f(N^{-1})\) squared boundary error, without assumptions on the surface geometry or a substituted outer law.
- Its optimal scalar \(L^2\) regression has the stated original-scale residual, and the naturally normalized residual also has a separately established diverging \(L^1\) norm.
- Controlled Lipschitz pairings explain why these norms do not establish a macroscopic law obstruction.
- A finite-noise retention statement is proved only with the displayed exact minimum-gap condition. No useful polynomial window is inferred.

The positive compact test is a sufficient legal test for this method obstruction. The original problem's non-Gaussian criterion remains existence of at least one **real Schwartz** probe; it is not restricted to nonnegative probes. The proof does not establish that criterion for its chosen test or any other test.

Nothing here identifies \(\Delta_\sigma\) or the pure-power constant \(c\), proves full-mesh convergence, all Schwartz mixed moments, non-Gaussianity of a spin tangent, OS/clustering, smooth separated kernels, or Möbius covariance. It also does not exclude a specially chosen source with substantial image collisions, a genuinely coarse conditioning, useful-scale smoothing, a nonlocal Poisson response, or a different fourth-amplitude mechanism.

There was **no mathematical program execution** in this review: no old checker, new enumerative scan, numerical \(\beta_c\), random test, or decoder simulation. Metadata-only uv run commands checked byte/LF counts, UTF-8/control bytes, SHA-256 and Git-blob identities. The fetched DS whole-content identity was calculated without storing a new peer file in the unit. No author file, old file, other-unit file or README was modified, and no remote publication was performed.

The sole written deliverable is this designated review. The author's two frozen objects remain the objects in §1; no review-requested repair or changed proof dependency is pending.

[DS]: https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-structure.md
