# Original positive-current component transport across a thermal window

**PCT-v1, author candidate; Ising 3.3.1. Sole formation author: /root/plane_core_successor.** This manuscript is formed independently in a new directory. No reviewer has contributed a formula or repair. It is not yet independently reviewed or accepted. The original fixed-power, all-real-scale, non-Gaussian conformal-limit problem remains OPEN.

The paid candidate below concerns the actual marked positive component of one sourced integer current and one independent vacuum current, retaining both currents' entire internal integer counts. It is stronger as an observation than the single-current odd component. It does not retain the unmarked exterior currents as observed variables: those are summed with their exact squared vacuum partition. In particular, this is not a total-variation comparison of two entire homogeneous infinite current configurations.

The mechanism extends the old parity attenuation comparison to the actual integer-component record. Its only additional count cost is paid by a conditional positive-count calculation and the exact switched one-visit identity. The covariance differential inequality is credited old input; the new asserted scope is its use in this complete positive-record transport. The finite free-box covariance scale from the preceding failed white-boundary checkpoint is a consequence of NFV and sliding, not a new theorem here.

## 1. Exact original law, including its exterior and source factors

Let H be a finite nearest-neighbor subgraph of the cubic lattice, with free boundary and zero field. Write J for strictly positive internal edge couplings and w for any nonzero nonnegative source on H. Define
\[
 \omega_J(n)=\prod_{e\in E(H)}J_e^{n_e}/n_e!,\qquad
 z_A(J)=\sum_{\partial n=A}\omega_J(n),\qquad
 X_w=\sum_xw_x\sigma_x,\quad V_J=E_JX_w^2.
 \tag{PCT1}
\]
Choose ordered physical marks (a,b) with probability w_aw_b G_J(a,b)/V_J; given them sample independent currents of boundaries a triangle b and empty. Retain
\[
 r=(a,b,C,\kappa_1,\kappa_2),\quad
 C=C_a(n_1+n_2>0),\quad \kappa_i=n_i|_{E(C)}.
 \tag{PCT2}
\]
If a differs from b they belong to the same component by parity; if they coincide the physical root is retained. Singletons, internal zero counts, positive even counts and all factorials are retained. Denote this record probability by Q_{J,w}^+.

Zero-prior pairs need no conditional law. Empty F leaves the law unchanged. The current-source partition cancels against the actual mark prior. For every compatible record its exact probability is
\[
 Q_{J,w}^+(r)=\frac{w_aw_b}{V_J}
     \omega_J(\kappa_1)\omega_J(\kappa_2)
       \left[\frac{z_0(H\setminus C;J)}{z_0(H;J)}\right]^2.
 \tag{PCT3}
\]
Both crossing counts are zero; their weight is one. Both exterior currents are vacuum. This is PC5 at m=1, not a new factorization. The current partition z_0 is the normalized spin partition 2^{-|H|} sum exp(Hamiltonian); it is not the even-parity partition. No exterior or source normalizer is dropped.

Compare an ordered weakening J'<=J, positive on the changed edges F. Put
\[
 s_e=J'_e/J_e,\quad
 N_e(r)=1_{\{e\subset C\}}(\kappa_{1,e}+\kappa_{2,e}),\quad
 W(r)=\prod_{e\in F}s_e^{N_e(r)},\quad
 B_U=\frac{z_0(U;J')}{z_0(U;J)},\quad q=V_{J'}/V_J.
 \tag{PCT4}
\]
The exact Radon--Nikodym derivative and its normalization are
\[
 \frac{dQ_{J',w}^+}{dQ_{J,w}^+}(r)
    =\frac{W(r)}q\left[\frac{B_{H\setminus C}}{B_H}\right]^2,
 \qquad
 q=E_{Q_{J,w}^+}\!\left[
       W\left(\frac{B_{H\setminus C}}{B_H}\right)^2\right].
 \tag{PCT5}
\]
The ratio on the right generally depends on the complete random C.

For each fixed induced U, interpolate J(u)=J-u(J-J'). Differentiating normalized spin partitions gives
\[
 \frac d{du}\log B_U(u)
       =-\sum_{\substack{e\in F\\e\subset U}}(J_e-J'_e)G_{U,J(u)}(e).
\]
Domain GKS, with absent edges contributing zero, implies B_U>=B_H. Also 0<q<=1 by source positivity and GKS. Consequently
\[
 \boxed{\quad
 \max\{1-q,\ \|Q_{J',w}^+-Q_{J,w}^+\|_{\rm TV}\}
 \le E_Q(1-W)
 \le\sum_{e\in F}(1-s_e)E_QN_e .
 \quad}
 \tag{PCT6}
\]
Here TV is sup over events. Indeed PCT5 gives dQ'/dQ>=W/q>=W, and q>=E W. The final bound follows from 1-s^n<=n(1-s) and the finite product inequality. This is a true finite-interval estimate. Its structure is credited to unit 2's exact parity attenuation theorem; applying that old theorem directly to this larger record would be invalid.

For clarity the signed infinitesimal remainder also remains explicit. Along a differentiable strengthening with nonnegative edge velocities v_e, the record score is
\[
 \partial_t\log Q_t(r)
  =\sum_e\frac{v_eN_e(r)}{J_e}
     -2\sum_ev_e\{G_{H,J}(e)
                   -1_{\{e\subset H\setminus C\}}G_{H\setminus C,J}(e)\}
     -\partial_t\log V_J.
 \tag{PCT7}
\]
The last two displayed contributions are subtracted and nonnegative before subtraction. Their mean exactly compensates the mean count score. No assertion that either remainder is small is made. PCT6 uses their correct sign through the exact finite ratio; it does not approximate the response by the count term.

## 2. Paying all positive integer counts by an actual covariance operator

Assume J_e<=B. Condition the original joint marked-current law on its marks, each current's edge parities, and each current's positive-support indicators. The source constraint is now determined; the remaining counts factor over edges and currents. An odd edge has conditional mean J coth J; a positive even edge has mean J coth(J/2); a zero edge has mean zero. These formulas follow by differentiating respectively sinh J and cosh J-1. Since coth x<=1+1/x,
\[
 E[n_{i,e}\mid\hbox{these marks, parities and supports}]
       \le B+2
 \tag{PCT8}
\]
on a positive edge. The complete C is measurable under this conditioning. No independence of unconditioned component membership and edge counts is assumed.

If F consists of edges internal to a deterministic vertex set D, degree six gives, conditionally and then in expectation,
\[
 E_Q\sum_{e\in F}N_e\le6(B+2)E_Q|C\cap D|.
 \tag{PCT9}
\]
Each of the two occupied-edge sets has at most three times as many edges as its vertices in C intersect D. The bound includes positive even edges in both currents.

Let C_D^J=(G_J(x,y))_{x,y\in D}, F_x=E_J(X_w\sigma_x). The finite switching identity, with ordered labels retained, is
\[
 G_J(a,b)\,P_J^{a\triangle b,\varnothing}(a\leftrightarrow x)
       =G_J(a,x)G_J(x,b).
\]
Switch sources at x in the total current; on the right the two source paths guarantee the connection, including coincident labels. Contracting by w_aw_b gives
\[
 Q_{J,w}^+(x\in C)=F_x^2/V_J,\qquad
 E_Q|C\cap D|=\frac{\sum_{x\in D}F_x^2}{V_J}
                    \le\lambda_D(J):=\|C_D^J\|_{\rm op}.
 \tag{PCT10}
\]
For the last inequality, covariance Cauchy--Schwarz gives (h dot F)^2<=V_J h^T C_D^J h for every real h. Taking the supremum over Euclidean unit h proves the assertion. The source may extend outside D; no minimum of its potential, source mass, or pair probability appears.

Thus, if J_e>=b>0 on F and max_F(J_e-J'_e)<=d,
\[
 \boxed{\quad
 \max\{1-V_{J'}/V_J,\ \|Q_{J',w}^+-Q_{J,w}^+\|_{\rm TV}\}
       \le Kd\,\lambda_D(J),\qquad K=6(B+2)/b .
 \quad}
 \tag{PCT11}
\]
Both sides may be capped at one. PCT11 is uniform over all nonzero nonnegative sources. It uses the true upper-coupling covariance on D. It does not replace it by a covariance in a smaller free graph.

## 3. An actual two-sided local window around the original critical law

Let D be a finite cube, A_D its internal nearest-neighbor adjacency, and start with the original critical free law, either in a finite containing free cube H or on the whole lattice. Add s>=0 to every internal D edge, keeping all other couplings critical. Write C_D(s) for its actual spin covariance on D and lambda(s)=||C_D(s)||. Along this bounded local perturbation,
\[
 C_D'(s)=C_D(s)A_D C_D(s)-\mathcal R_D(s),\qquad
 \mathcal R_D(s)_{xy}=-\sum_{\{u,v\}\in E(D)}
                       \kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v)\ge0.
 \tag{PCT12}
\]
This is the existing FBF differential identity restricted to the changed edges. The entrywise fourth sign is sufficient. No positive-semidefinite order for the full matrix mathcal R_D is claimed.

The positive critical couplings make C_D(s) strictly positive entrywise, so its largest eigenvalue is simple and has a positive unit eigenvector p(s). Differentiation and the exact remainder give
\[
 \lambda'(s)=\lambda(s)^2p(s)^TA_Dp(s)
                 -p(s)^T\mathcal R_D(s)p(s)
       \le6\lambda(s)^2,\qquad
 \lambda(s)\le\frac{\lambda(0)}{1-6s\lambda(0)}
       \quad(6s\lambda(0)<1).
 \tag{PCT13}
\]
This Riccati bound is an old differential method, not the new observable theorem. The stronger native inverse-covariance note already supplies its finite-record susceptibility window (16)--(19), including signed linear-probe resolvents; no such covariance window is claimed as new here. It supplies a legitimate interval envelope while retaining the location and sign of the subtracted term.

Now change any internal D couplings by a deterministic signed profile d_e with |d_e|<=delta; all exterior and crossing couplings remain exactly critical. Assume delta<=min{1,beta_c/2}, and set b=beta_c/2, B=beta_c+1 and K=6(B+2)/b. Require also 6 delta lambda(0)<1. Compare both models with the actual common upper model J^+=beta_c+delta on E(D). PCT11 costs at most K delta lambda(delta) from J^+ to critical, and 2K delta lambda(delta) from J^+ to the signed perturbed model. Therefore
\[
 \boxed{\quad
 \|Q_{J+d,w}^+-Q_{J,w}^+\|_{\rm TV}
       \le\frac{3K\delta\lambda(0)}{1-6\delta\lambda(0)}.
 \quad}
 \tag{PCT14}
\]
If a=K delta lambda(delta)<=1/2, the same two ordered comparisons give
\[
 1-2a\le V_{J+d}/V_J\le(1-a)^{-1},\qquad
 |V_{J+d}/V_J-1|\le2a .
 \tag{PCT15}
\]
The lower bound follows from V_{J+d}>= (1-2a)V_{J^+} and V_{J^+}>=V_J; when 1-2a>=0 this division is legitimate. The upper bound uses V_{J+d}<=V_{J^+}. These source normalizers are not subsequently reset to one.

For the original infinite critical law and D=Lambda_r, lambda(0)<=chi_{2r}, where chi_n=sum_{|x|_infty<=n}G_c(x). ADC sliding gives chi_{2r}<=C chi_r. Thus every deterministic signed local profile with
\[
 \delta_r\chi_r\longrightarrow0
 \tag{PCT16}
\]
has vanishing PCT14 error and its own variance ratio tending to one, uniformly over all nonzero nonnegative summable sources w_r. In particular the original full Gaussian source is included, even if it extends outside D.

For a genuine critical free cube D=Lambda_r, with all its internal edges changed and no exterior edges, lambda(0)=||C_r^{f}||. The already credited NFV/sliding consequence gives ||C_r^{f}|| asymp chi_r, so PCT14--16 also give the actual finite free-box complete positive-record window on both sides of beta_c. Only the upper bound ||C_r^{f}||<=chi_{2r} is used for that implication. For completeness the lower calibration follows by choosing one sufficiently large fixed J and n=floor(r/J): NFV captures at least half the bulk variance of the indicator source on Lambda_n inside the free Lambda_r, while displacement counting gives that bulk variance at least c n^3 chi_n. Its Rayleigh quotient is therefore at least c chi_n, and sliding gives chi_n>=c_J chi_r. Bounded small radii are absorbed in the constants. This repeats an old-input consequence, with no new independent vote. The identity does not identify a finite free covariance with an infinite heated covariance. It gives neither an infinite homogeneous supercritical law nor pure-power field normalization.

## 4. Fixed-parameter infinite-volume and full-source passage

Here the finite perturbation D,d is fixed before an outer-volume limit. The complete critical current law and finiteness of its marked positive component are supplied by PC at m=1, with its exact original source prior. The relevant local-count construction and local absolute-continuity passage are also explicitly in CT section 5.

For clarity, the finite whole-current density for two currents is
\[
 \mathscr L_d=e^{-2F(d)}(V_J/V_{J+d})
                  \prod_{e\in E(D)}(1+d_e/J_e)^{n_{1,e}+n_{2,e}},
 \quad F(d)=\log E_J e^{\sum_{e\in E(D)}d_e\sigma_e}.
 \tag{PCT17}
\]
This identity is old CT3, used at fixed parameters only. Both directions have finite local count moments uniformly in a free exhaustion, by increasing the finitely many couplings in the current generating function; source variances are between sum w_x^2 and (sum w_x)^2 for a fixed compact source. The bounded spin local tilt and finite-source correlations converge. Cylinder equality therefore identifies the perturbed entire-current law with its actual free-volume limit and density PCT17. The density is strictly positive and finite, so component finiteness transfers. This step uses no asymptotic energy-collapse or likelihood-window theorem.

Complete finite records are countable and each fixes finitely many internal counts and all its zero crossing counts. The same local count limits give convergence of each record atom to its full component probability. Since the limiting component is finite almost surely, these probabilities sum to one; hence the finite-volume record laws converge in TV. PCT11 and PCT14 pass to them at fixed D,d,w. The bound lambda_D(H)<=lambda_D(infinity) follows from entrywise covariance monotonicity and the positive Perron eigenvector; alternatively take the finite matrix limit.

For w in ell^1, condition both ordered marks to lie in a finite B. This is exactly the law with source w1_B at probability V(w1_B)/V(w), at each of the compared couplings. Summability gives convergence of the source moments and of the record laws in TV. The constants above are independent of B and w, so restore the full source before taking r to infinity. No tail rate or source confinement is an unstated premise of PCT16. This fixed-parameter use of PCT17 does not assert that the entire-current likelihood tends to one under PCT16.

## 5. Homogeneous cooling of the original complete component

There is a further actual infinite-state consequence. Let w>=0 be any nonzero source supported in Lambda_N, N integer, and beta=beta_c-h with 0<=h<=beta_c/2. Put t=h chi_N. There are constants C,t_0>0, independent of N and w, such that for 0<t<=t_0,
\[
 \boxed{\quad
 \max\left\{1-\frac{V_{\beta,w}}{V_{c,w}},
       \|Q_{\beta,w}^+-Q_{c,w}^+\|_{\rm TV}\right\}
                 \le C t^{1/3}.
 \quad}
 \tag{PCT18}
\]
At t=0 both differences vanish. This is homogeneous weakening on every lattice edge; no global RN density is presumed. HC already proves the same sufficient susceptibility window, with a stronger quantitative error for its smooth spin sources. The new asserted conclusion here concerns the complete positive integer-component law, not that spin-variance window.

To prove it choose a genuine finite free cube H=D_R, R=ceil(LN), L>=L_0. Critical positive-component localization and its exact deletion comparison give
\[
 1-V_{H,c,w}/V_{c,w}\le C/L,\qquad
 \|Q_{H,c,w}^+-Q_{c,w}^+\|_{\rm TV}\le C/L.
 \tag{PCT19}
\]
These are old PC8/12 (or the m=1 reflected screen). At criticality ||C_H||<=chi_{2R}<=C L^2 chi_N by sliding. Homogeneously cool every H edge and apply PCT11:
\[
 \max\{1-V_{H,\beta,w}/V_{H,c,w},
           \|Q_{H,\beta,w}^+-Q_{H,c,w}^+\|_{\rm TV}\}
           \le C tL^2 .
 \tag{PCT20}
\]
GKS then gives V_{beta,w}>=V_{H,beta,w} and V_{beta,w}<=V_{c,w}. Its relative loss is at most C/L+CtL^2.

At every fixed homogeneous beta in (0,beta_c], the finite reflected two-current screen and the free-volume local-count passage give
\[
 Q_{\beta,w}^+(C\not\subset D_R)
      \le\frac{12(\sum w)^2G_\beta(2(R-N)e_1)}{V_{\beta,w}}
      \le \frac{C}{L}\frac{V_{c,w}}{V_{\beta,w}}.
 \tag{PCT21}
\]
The second inequality uses G_beta<=G_c and precisely the old critical positive-cone/sliding bound, not a new off-critical power law. In the first passage the lower-coupling model is its unique subcritical free state; at beta_c it is the prescribed critical free state. The screen itself allows homogeneous beta and does not depend on critical energy collapse. It proves component finiteness first by sending R to infinity at fixed beta,w. Exact recordwise deletion then identifies PCT21 with ||Q_beta,w^+-Q_H,beta,w^+||_TV, retaining V_beta,w.

Take L=ceil(t^{-1/3}) times a fixed sufficiently large constant. For small t, the variance ratio just obtained is at least 1/2, and all three TV errors PCT19--21 are O(t^{1/3}). This proves PCT18 without integrating an infinite-volume derivative.

For the original full Gaussian w_N(x)=exp(-|x|_2^2/(2N^2)), the same conclusion of vanishing TV and variance loss holds whenever h_N chi_floor(N)->0, over all real N:
\[
 V_{\beta_N,w_N}/V_{c,w_N}\longrightarrow1,\qquad
 \|Q_{\beta_N,w_N}^+-Q_{c,w_N}^+\|_{\rm TV}\longrightarrow0.
 \tag{PCT22}
\]
Here is the tail order. First fix M and restrict w_N to Lambda_ceil(MN). Sliding makes its PCT18 parameter at most C M^2 h_N chi_floor(N), hence its error tends to zero. The old HF13--14 block estimate makes the critical truncated/full variance ratio at least 1-C_q M^{-q}. By GKS the cooled full variance is at most the critical full variance and at least the cooled truncated variance. Thus its liminf ratio is at least 1-C_q M^{-q}; send M to infinity. At each coupling the exact mark-truncation TV is 1-V(truncated)/V(full). The same inequalities bound the limsup of both such tails by C_q M^{-q}, and the two truncated laws converge by PCT18. Sending M to infinity proves PCT22. No rate for changing M with N is claimed. Rounding alters only the fixed sliding constants.

## 6. Source credit, exact scope, and unpaid quantities

The source ledger distinguishes personal fresh full reads, prior exact full reads reused after identity checking, bounded comparison reads, and unread ancestors. In particular:

- [PC](https://github.com/TheorySwampland/ising-model/blob/7d47200de447c2b42f9a1c10b4cb51718e82e94c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/even-source-positive-current-localization.md) and its [complete review and reception](https://github.com/TheorySwampland/ising-model/blob/7d47200de447c2b42f9a1c10b4cb51718e82e94c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-even-source-component-localization.md) prove the positive integer-record factorization and critical spatial localization, with a complete independent review and explicit maintainer reception. Its author was inactive at that reception; no later original-author acceptance is invented.
- [Unit 2's native thermal theorem](https://github.com/TheorySwampland/ising-model/blob/7d47200de447c2b42f9a1c10b4cb51718e82e94c/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md), with its [full historical review](https://github.com/TheorySwampland/ising-model/blob/7d47200de447c2b42f9a1c10b4cb51718e82e94c/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability-review.md), proves PCT6's exact attenuation strategy for the smaller parity record; PCT4--11 provide the necessary integer-record extension and count payment.
- NFV and the reflected-current sources supply the original finite screen and source-positive cone. FBF supplies the exact signed covariance derivative. CT supplies only the fixed-local whole-current construction used in section 4; its energy-collapse window is not an assumption of this manuscript.
- DPB, thermal response/stability, HF, homogeneous native windows and HC were inspected to exclude treating their already paid spin/parity results as new. No DPB port lower tail, raw fourth-order monotonicity, positive residue, or Gaussian field limit is used above.
- The exact one-visit switching contraction is old. The Schur covariance inequality, conditional edge-count calculation, and their use with the complete integer-record attenuation are hand-derived here.

This is a bounded repository comparison, not a claim of literature-wide priority. PCT18's exponent is a sufficient coarse radius choice, not a thermal critical exponent. The new local window is source-uniform at one finite perturbation support; the homogeneous full-source conclusion has its separate fixed-Gaussian scope. The finite-free, local infinite, and homogeneous infinite models are not interchanged.

All bounds are absolute TV or source-variance ratios. They do not pay a relative error on a vanishing-probability selected event, an inverse deletion-loss moment, the original PS16 signed information budget, or a positive lower response. Neither PCT7 nor PCT12's signed remainder is shown to vanish. The original fixed anomalous pure power, unique all-real field law, persistent non-Gaussianity, OS hierarchy and conformal covariance remain OPEN. No mathematical computation, simulation, enumeration or CAS was used.
