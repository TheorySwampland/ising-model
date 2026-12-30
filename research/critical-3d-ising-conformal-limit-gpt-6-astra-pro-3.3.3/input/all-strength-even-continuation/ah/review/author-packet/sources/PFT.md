# Complete posterior fourth tensors and a small-strength budget

Adopted in Ising 3.3.3, batch 100, with the [complete independent nonauthor review](../../../../../../work/review-complete-posterior-fourth-tensor-and-small-strength-budget.md). Only this navigation paragraph is added to the exact frozen PFT-v1; its historical pending-review text and mathematical scopes remain unchanged. [Sources, roles and limits](../../../../../posterior-tensor-source-audit.md).

Ising 3.3.3. PFT-v1, 2026-10-09 UTC. Authors: retained_profile_continuation and root. Independent nonauthor review is pending. This successor preserves every PF, DO and SHF frozen object.

The original single-replica Gaussian experiment has a genuine complete-record fourth-cumulant tensor. At each fixed scale its finite-window tensors converge strongly, with an explicit summable-rate tail bound. Thus PF17's lower limit equals the full-record budget. On the existing SQ, strong-to-weak matched-density smoothing additionally bounds this actual tensor budget by the already published quantity e_R, uniformly over all finite observation windows and a sufficiently small fixed positive-strength interval. This is a vanishing absolute budget when the original Binder defect vanishes, not PF18's proposed bound linear in J_3.

## 1. Original experiment and the two conclusions

In the original critical free Ising state retain
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda,\quad
 Q=\sum_iq_i=W/\lambda,\quad s_i=\sqrt{q_i}\sigma_i.
 \tag{PFT1}
\]
R is fixed and real, at least one, unless a later statement explicitly uses SQ. The full source, rate and variance are unchanged. On one probability space with independent standard noises let Y_i(t)=sqrt(t)s_i+Z_i and O_I(t)=sigma(Y_i(t):i in I). Write O_all(t) for the countable record. There is one coordinate per physical vertex; repeated indices in tensors are retained.

For a finite I, extend the tensor by zero outside I cubed:
\[
 T_I(t)_{ijk}=1_{\{i,j,k\in I\}}
       \kappa_4(X,s_i,s_j,s_k\mid O_I(t)),\qquad
 T_\infty(t)_{ijk}=\kappa_4(X,s_i,s_j,s_k\mid O_{\rm all}(t)).
 \tag{PFT2}
\]
All these are random variables under the same true spin/noise law, not independent Gaussian fields. Set Q_I=sum_{i in I}q_i and Q_tail=Q-Q_I. The first conclusion is
\[
 \boxed{\ 
 E\|T_I(t)-T_\infty(t)\|_{\ell^2}^2
 \le W^2\{75^2t\,Q_{\rm tail}Q_I^3+
                 26^2(Q^3-Q_I^3)\},\qquad t\ge0 .
 }\tag{PFT3}
\]
In particular every deterministic increasing exhaustion has strong convergence in L2(Omega;ell2(ordered triples)), uniformly in this bound for 0<=t<=tau at each fixed finite tau. No scale-uniform claim for the displayed W,Q is made.

Define the actual complete budget
\[
 \mathcal Q_{4,R}^{\rm all}(t)
 =\frac1{6V}E\|T_\infty(t)\|_{\ell^2}^2 .
\]
Then, with exactly PF's finite-window budget,
\[
 \left|\sqrt{\mathcal Q_{4,R}(t;I)}
       -\sqrt{\mathcal Q_{4,R}^{\rm all}(t)}\right|
 \le\frac{W}{\sqrt{6V}}
 \{75^2tQ_{\rm tail}Q_I^3+26^2(Q^3-Q_I^3)\}^{1/2}.
 \tag{PFT4}
\]
Here N_R(t)=||E[X|O_all(t)]||_2^2-||L_all(t)||_2^2, where L_all is the orthogonal projection onto the closed linear span of all Y_i(t); the centered source and observations need no constant term. Thus PF17 strengthens to the unconditional complete-record implication
\[
 \boxed{\ 
 N_R(t)\le\frac{6t^3V}{(1-t)^3}
          \mathcal Q_{4,R}^{\rm all}(t),\qquad 0<t<1 .
 }\tag{PFT5}
\]
This is an identification by strong convergence, not a reversal of Fatou.

For the second conclusion use only the already specified SQ and DO's original e_R. Fix 0<beta<=alpha_0<=1/64 within the published DO range and put
\[
 t_0=\frac{\beta}{60(1+\beta)}.
\]
There is a fixed finite C_beta, independent of R, I and t, such that
\[
 \boxed{\ 
 \sup_{I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \le C_\beta e_R,\qquad
 \mathcal Q_{4,R}^{\rm all}(t)\le C_\beta e_R,
 \quad R\ {\rm on\ SQ},\quad0<t\le t_0 .
 }\tag{PFT6}
\]
The bounded e_R is the same original-defect modulus constructed in DO14 and used in SHF3. It tends to zero on any specified same-SQ branch with delta_R to zero. Neither existence of that branch, an all-real bound PFT6, arbitrary strength below one, nor the relative PF18 upper bound C_tau J_3 is asserted.

## 2. A conditional Gaussian increment estimate

We give the finite increment argument so that PFT3 does not require an information-theoretic change of measure. Let B be any spin function with |B|<=1. Keep an existing record O, and reveal a finite disjoint set J by independent channels sqrt(t)s_j+Z_j. Then
\[
 E\left|E[B\mid O,Y_J(t)]-E[B\mid O]\right|^2
 \le t\sum_{j\in J}q_j .
 \tag{PFT7}
\]
Conditional on O, the prior of (B,s_J) is its actual conditional distribution. It need not be ferromagnetic, zero field, or a product measure. All relevant variables remain bounded, with |s_j|<=sqrt(q_j).

To prove PFT7, realize the additional observation as Z_a=a s_J+W_a for 0<=a<=t, with an independent standard Brownian motion W_a. Its likelihood conditional on s_J is exp(s_J dot Z_a-a|s_J|^2/2), so its endpoint is sufficient for the whole path. Bayes' formula and Ito's rule for the ratio of the two likelihood integrals give
\[
 dm_a=\sum_{j\in J}
       \operatorname{Cov}(B,s_j\mid O,Z_a)\,d\widetilde B_{a,j},
 \qquad m_a=E[B\mid O,Z_a],
 \tag{PFT8}
\]
where the innovation is Z_a minus the integral of E[s_J|O,Z_a]. Under the actual output law it is Brownian: its conditional drift is zero and its quadratic covariation is a times the identity. Bounded signals justify the likelihood change and the finite stochastic integrations; bounded m also gives the needed square-integrability. This derivation does not replace the physical prior by a Gaussian prior.

Ito isometry, followed by conditional covariance Cauchy--Schwarz, yields
\[
 E|m_t-m_0|^2
 =\int_0^t E\sum_{j\in J}\operatorname{Cov}(B,s_j\mid O,Z_a)^2\,da
 \le t\sum_{j\in J}q_j,
\]
because Var(B|record)<=1 and Var(s_j|record)<=q_j. At t>0, Z_t/sqrt(t) is the desired channel. At zero strength the increment is zero.

Apply this with O=O_I(t), which is independent of the additional noises conditional on spins, and exhaust J through I complement. Bounded conditional-expectation martingales converge in L2. Thus PFT7 passes to the full additional record with sum q_j=Q_tail. The expectation throughout is the original joint experiment.

## 3. Exact partition constants and the full tensor tail

The fourth cumulant of four variables is the sum over their set partitions pi of
\[
 (|\pi|-1)!(-1)^{|\pi|-1}
       \prod_{A\in\pi}E[\prod_{\ell\in A}U_\ell\mid O].
\]
For normalized variables U=(X/W,s_i/sqrt(q_i),s_j/sqrt(q_j),s_k/sqrt(q_k)), every product has absolute value at most one. The rates here are positive; a zero-rate extension is handled by setting the corresponding tensor entries to zero. The sum of absolute partition coefficients is
\[
 \sum_\pi(|\pi|-1)!=1+7+12+6=26.
\]
Consequently, for every observation sigma-field,
\[
 |\kappa_4(X,s_i,s_j,s_k\mid O)|
 \le26W\sqrt{q_iq_jq_k}.
 \tag{PFT9}
\]
There is no posterior sign assumption and no removal of repeated physical labels.

For the difference between O_I and O_all, telescope each product over its |pi| factors. Every undifferenced factor is bounded by one; PFT7 bounds each conditional-moment difference in L2 by sqrt(tQ_tail). The corresponding absolute coefficient sum is
\[
 \sum_\pi|\pi|(|\pi|-1)!=1+14+36+24=75.
\]
Thus every triple inside I satisfies
\[
 \|\kappa_4(X,s_i,s_j,s_k\mid O_I)
      -\kappa_4(X,s_i,s_j,s_k\mid O_{\rm all})\|_2
 \le75W\sqrt{q_iq_jq_k}\sqrt{tQ_{\rm tail}}.
 \tag{PFT10}
\]
Summing its square gives the first term in PFT3. Outside I cubed the zero extension differs from the full tensor, and PFT9 gives its second term because the remaining ordered weight sum is Q^3-Q_I^3. This proves PFT3 with no cross-term estimate or missing factor two.

Independently, bounded conditional-moment martingales give coordinatewise convergence on each fixed triple. PFT9 is a summable square envelope since Q<infinity. This supplies a second direct proof of strong convergence. PFT4 is the reverse triangle inequality in L2(Omega;ell2), and PFT5 now follows from PF17 in its stated correct direction.

For the Gaussian rates, Q_tail=lambda^(-1) sum_{i notin I}w_i. Hence the bound is directly evaluated from the original Gaussian tail. For cubes I=B_L and L/R at least a fixed positive constant, the ordinary lattice Gaussian tail gives sum_{i notin B_L}w_i<=C R^3 exp(-c(L/R)^2), after changing fixed constants. This is only a fixed-R observation-truncation estimate; W and lambda are not renormalized.

## 4. Exact finite strong-to-weak inputs

We next prove PFT6 first in a finite genuine induced free domain H, with zero signal outside H, and a finite source X=u^T xi on a finite set L. Write xi_i=sqrt(q_i) zeta_i^H, K=E xi xi^T, so 0<=K<=Id in operator order by the original Schur bound. The q_i and all normalizers still come from PFT1.

The published DO10/DO14 and SHF3 give, at fixed strong strength beta,
\[
 Y_\beta=\sqrt\beta\,\xi+N,\quad C_\beta=Id+\beta K,\quad
 \nu_\beta=\frac{dp_\beta}{dN(0,C_\beta)}
                 (C_\beta^{1/2}z),\quad z\sim\gamma_L,
\]
\[
 \epsilon_\beta=\|\nu_\beta-1\|_2^2\le\beta^3e_R,\qquad
 E_\gamma\nu_\beta^{-14}\le B_\beta<\infty .
 \tag{PFT11}
\]
The inverse exponent is legitimate because DO10 requires max(p,r)alpha_0<1 and 14alpha_0<=14/64<1. These bounds are uniform in H,L. Only one fixed finite exponent is used, not arbitrary moments at the same strength.

For 0<S=diag(d_i)<=tId, t<=t0, let C_S=Id+sqrt(S)Ksqrt(S), D=sqrt(S/beta), and
\[
 M=C_S^{-1/2}D C_\beta^{1/2},\qquad
 \nu_S=T_M\nu_\beta,\qquad
 T_Mf(z)=E f(M^Tz+(Id-M^TM)^{1/2}Z).
 \tag{PFT12}
\]
This is SHF's exact common degradation of the actual channel and its matched Gaussian reference. No covariance matrices are assumed to commute. Its norm r satisfies
\[
 r^2\le t(1+\beta)/\beta\le1/60.
\]
Reference-kernel Jensen for x to x^(-14) gives E nu_S^(-14)<=B_beta. All these moments are against the matched reference gamma, with the actual output subsequently having density nu_S.

Let p=S^(-1/2)u, v=C_S^(-1/2)p and a=M^Tv. The exact source regression identity and the push-through calculation SHF17--20 give
\[
 E[X\mid Y_S]-L_S(Y_S)=D_v\log\nu_S(C_S^{-1/2}Y_S),
\]
\[
 a=\beta^{-1/2}C_\beta^{1/2}(Id+SK)^{-1}u,\qquad
 |a|^2\le\frac{(1+\beta)(1+t)^2}{\beta}|u|^2 .
 \tag{PFT13}
\]
Indeed (Id+SK)^(-1)=Id-sqrt(S)C_S^(-1)sqrt(S)K has norm at most 1+t. The norm of p may diverge when a multiplier decreases to zero; it is never bounded or used as a cost.

## 5. Fourth derivative smoothing with the source direction

Exact matching and spin flip give nu_beta=1+sum_{n>=4}f_n, where the f_n are homogeneous Gaussian chaoses and sum ||f_n||_2^2=epsilon_beta. The complete density, not merely finitely many coefficients, is the DO input.

For j=1,2,3,4, the j-th derivative tensor of a degree-n chaos has squared L2 norm (n)_j times its squared norm, with (n)_j=n(n-1)...(n-j+1). Gaussian hypercontractivity gives the Hilbert-valued degree-m inequality ||F||_16<=15^(m/2)||F||_2. Its scalar proof is the complete unconditional RH18--RH19 section; positive OU kernels satisfy |P_aF|<=P_a|F|, so it extends to Euclidean tensor norms without a dimension factor.

The Mehler kernel acts by the n-th symmetric tensor power of M. Combining its contraction with derivative norms, the L16 triangle inequality and Cauchy--Schwarz over n gives
\[
 \|\nabla^j\nu_S\|_{16}^2
 \le\epsilon_\beta\sum_{n\ge4}(n)_j15^{n-j}r^{2n}
 \le C_j\epsilon_\beta r^8.
 \tag{PFT14}
\]
All tensor norms inside Lp are Hilbert--Schmidt norms. The last inequality follows by factoring r^8; the remaining series is uniformly convergent for 15r^2<=1/4.

For the one source direction, D_vT_Mf_n=T_M(D_af_n). The latter input has degree n-1 and squared norm at most n|a|^2||f_n||_2^2. After j-1 more derivatives the same calculation gives
\[
 \|\nabla^{j-1}D_v\nu_S\|_{16}^2
 \le\epsilon_\beta|a|^2
       \sum_{n\ge4}(n)_j15^{n-j}r^{2(n-1)}
 \le C_j\epsilon_\beta|a|^2r^6 .
 \tag{PFT15}
\]
This is where the dangerous small precision cancels. The series estimates also apply to chaos tails and therefore prove L16 convergence of every derivative tensor used. Their limits are the distributional derivatives of the density, and hence its ordinary smooth finite-mixture derivatives. The statements are not formal manipulations of an unbounded degree expansion.

## 6. The actual logarithmic tensor and its inverse moment

Differentiate log nu four times, with one slot v and three free tensor slots. The set-partition formula has one factor nu^(-k) for each partition with k blocks, coefficient (k-1)!, and exactly one derivative block containing v. The other blocks are nonempty ordinary derivatives. It holds for repeated indices and in arbitrary directions.

For a fixed partition, let A_1 denote the Hilbert norm of its directional block and A_2,...,A_k the ordinary block norms. Tensor products and permutations have norm at most their product. The actual output square integral is bounded by
\[
 E_\gamma \nu_S^{\,1-2k}\prod_{\ell=1}^k A_\ell^2
 \le(E_\gamma\nu_S^{-2(2k-1)})^{1/2}
       \prod_{\ell=1}^k\|A_\ell\|_{4k}^2.
 \tag{PFT16}
\]
This is first Cauchy--Schwarz and then k-factor Hölder. Since k<=4, inverse orders are at most14 and 4k<=16. On a probability space Lp norms increase with p, so PFT11--12 and PFT14--15 apply in precisely the same reference law.

The resulting bound for that partition is
\[
 C_\beta\epsilon_\beta |a|^2r^6
                 (\epsilon_\beta r^8)^{k-1}.
\]
The finitely many partition coefficients, epsilon_beta bounded uniformly by DO, and r^2<=1/60 therefore yield, by the L2 triangle inequality,
\[
 E_{\nu_S\gamma}\|\nabla^3 D_v\log\nu_S\|_{\rm HS}^2
 \le C_\beta\epsilon_\beta |a|^2r^6
 \le C_\beta t^3 e_R |u|^2 .
 \tag{PFT17}
\]
No fourth-cumulant sign at a mixed field has been used. The actual factor nu_S in the integral is essential; removing it would give a different inverse exponent.

Three physical observation derivatives are contractions by C_S^(-1/2), whose norm is at most one. The linear predictor in PFT13 has zero third derivative. Thus the same bound holds for the full physical third-derivative tensor of E[X|Y_S].

## 7. Unobserved source sites, true free exhaustion and the normalized budget

Fix a finite actual observed set I, with multiplier t on every observed coordinate, and a finite target support J. Work on L=I union J. On J outside I add independent auxiliary observations of multiplier epsilon, 0<epsilon<=t. PFT17 is uniform in epsilon because its only source-direction cost is a, not p. Restrict the physical derivative tensor to its three slots in I. Exponential-family differentiation gives
\[
 \partial_{y_i y_j y_k}E[X\mid Y_S]
 =t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y_S),
 \qquad i,j,k\in I.
\]
Consequently, after division by t^3,
\[
 E\sum_{i,j,k\in I}|\kappa_4(X,s_i,s_j,s_k\mid Y_S)|^2
 \le C_\beta e_R\sum_{i\in J} b_i^2/q_i
 \quad\text{when }X=\sum_{i\in J}b_i\zeta_i^H .
 \tag{PFT18}
\]

Send epsilon to zero at fixed finite H,L,R,t. Conditional moments in a finite Gaussian mixture converge pointwise; the source is bounded, and the partition estimate PFT9 with its source bound controls all tensor entries independently of epsilon. Mixture densities admit a common Gaussian-times-exponential-linear integrable envelope. Dominated convergence therefore passes the actual squared tensor integral. Zero-rate auxiliary coordinates become independent noise and can be discarded. No estimate of an exploding derivative in an auxiliary coordinate is required.

For the intended full source in finite H take b_i=w_i on H, zero elsewhere; then sum b_i^2/q_i<=lambda W. Keep R,t,I fixed and exhaust genuine free H. Uniform source tails and finite spin marginal convergence pass every conditional source moment, and the same finite-mixture domination passes its squared tensor. The normalizer on the resulting inequality is the original V, not the variance recomputed on H. Hence in the original infinite free state
\[
 \mathcal Q_{4,R}(t;I)
 \le C_\beta e_R\,\lambda W/V\le C_\beta e_R
 \quad\text{on the stated SQ}.
 \tag{PFT19}
\]
The last comparison is the inherited same-SQ normalization. It is independent of the finite set I, so it proves the supremum in PFT6. The complete-record conclusion follows from PFT3--4. All steps fix R before the observation exhaustion and before the scale limit.

## 8. A weaker modulus in the initial energy, and the boundary of the result

Let J_3(R)=Q_{4,R}^{all}(0) be exactly PF's full initial tensor energy and delta_R=-kappa_4(X)/(2V^2). Since X=sum_i u_i s_i with u_i=w_i/sqrt(q_i) and ||u||^2=lambda W, tensor Cauchy--Schwarz gives
\[
 4\delta_R^2 V^4
 \le (\lambda W)^3\,6VJ_3(R),\qquad
 \delta_R^2\le\frac32\left(\frac{\lambda W}{V}\right)^3J_3(R).
 \tag{PFT20}
\]
This full-source identity passes by absolute summability at fixed R; PFT9 also supplies the needed initial tensor square finiteness. On SQ the ratio is bounded. DO14's explicit
\[
 e_R=\inf_{m\ge2}
       \{C_m\alpha_0\delta_R^{1/(m+1)}+C3^{-(2m+1)}\}
\]
therefore yields a bounded nondecreasing modulus omega(z), tending to zero as z decreases to zero, for which
\[
 \sup_{I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \le C_\beta\,\omega(J_3(R)),\qquad 0<t\le t_0,\ R\ {\rm on\ SQ}.
 \tag{PFT21}
\]
One may take the minimum of the uniform upper bound for e_R and the infimum of C'_m z^(1/(2m+2))+C3^(-(2m+1)). Both branches bound e_R, so this gives a bounded nondecreasing modulus on all z>=0. No growth control of C'_m is needed: fix m first, send z to zero, then increase m.

The modulus is not asserted linear or a fixed power. PFT21 does not prove PF18 for arbitrary tau<1 or all real radii. The nonlinear-response consequence on the same defect-zero SQ was already supplied by SHF; it is credited rather than claimed anew. The new stronger object controlled here is the actual conditional fourth-tensor square, including the finite-window supremum. PFT3 additionally removes PF17's observation-exhaustion ambiguity without any SQ or defect assumption.

Root proposed and supplied the fixed-R 26 bound, the 75 coefficient tail and its summable-rate completion framework. Retained_profile_continuation independently checked those steps, supplied the conditional filtering proof and exact limit details, and developed the high-order matched logarithmic derivative bound PFT11--21 without a new root proof input. Both are authors of this combined manuscript. The writer's older SHF coauthorship and other reviews are not new independent votes for those sources or for PFT.

Sources are the fully read peer335 PF251 and its complete review221, report264; the fully reread published SHF329; selected DO1--225 and its review1--153; and the complete unconditional HC40 extraction. Exact pins, identities and actual reading scopes are in the companion. No fresh primary-paper reading, numerical test, source-code execution, filesystem use, peer mutation or branch/ref update is claimed. Only two new orphan objects are created. The original non-Gaussian conformal scaling-limit problem remains open.
