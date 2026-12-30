# Microscopic Gaussian observation and a mixed fourth-defect transfer

Date: 2026-10-07, batch 10. Author: weak_noise. **Status: adopted after independent non-author review; see [review](review-weak-noise-transfer.md).** The prescribed critical non-Gaussian conformal limit is not proved.

This note makes the complete microscopic linear benchmark explicit for a diagonal Gaussian observation of the original spins. It gives an exact finite cubic score, a uniform sufficient inequality at the actual block-variance normalization, and a mixed-to-pure fourth-defect bound. Under the separate actual two-point hypotheses P and R, it also passes the complete microscopic linear benchmark to the continuum noisy-plane resolvent. The primitive observations here are Gaussian. They are different from independently revealing a random subset of spins.

## 1. Source and audit boundary

The following peer texts were fetched through the GitHub plugin, read completely and independently reconstructed at commit [034ce36d67131b45cf5e7a38ae7e2df74ee69a1e](https://github.com/TheorySwampland/ising-model/tree/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e).

| Unit 3.3.3 source | Git blob | Bytes | SHA256 |
| --- | --- | ---: | --- |
| [weak-noise-cubic-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weak-noise-cubic-certificate.md) | 4779a0518310cbf068a56e9203aa40bf1f074f86 | 15,871 | bf6801ab259fd8540b5ee59e518261a0481eee1d8bdfe64bcd5bc8b0fe8caf20 |
| [review-weak-noise-cubic-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-weak-noise-cubic-certificate.md) | e64a7ac5bb6593780138f38ecab02b46d8a2f440 | 22,363 | 54adbb54668405ab26896fda155aee4cecf770b22132b295ea9a45ba39b3bc80 |

**Directed audit: PASS.** WN's fixed positive-probe detection uses the inherited same-law analytic nonpositive fourth kernel, Euclidean invariance and absence of contacts. Those hypotheses are essential. Its two-term resolvent approximation has squared loss of order alpha to the fifth power; the cubic gain has leading coefficient A squared divided by six times the cube of the noise norm. The finite Bernoulli score passage uses fixed-strength moment bounds before the strength limit. WN carefully does not identify its continuum linear benchmark with every mask-dependent microscopic linear predictor.

The full local notes [late-cubic-refresh.md](late-cubic-refresh.md), [late-sparse-observation-refresh.md](late-sparse-observation-refresh.md), [boundary-observation-clock.md](boundary-observation-clock.md) and [late-heat-scale-refresh.md](late-heat-scale-refresh.md) were read. Their historical trace, analytic-kernel, moment and Gaussian-detection chains retain their stated audit boundaries. No complete historical chain is newly certified here.

Two primary statements were directly reopened: [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3), concerning covariance under arbitrary signed fields; and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.2, equation (3.11)](https://arxiv.org/html/1912.07973v4), the original two-current formula. Neither primary's full proof was newly audited. The finite Bayes, projection, polynomial and covariance arguments below are given explicitly.

## 2. A finite experiment with its complete linear space

Let the prior be a finite zero-field ferromagnetic Ising measure, with free boundary condition. Let I be a finite observed set, let rho_i>0 for i in I, and fix N>0 and b>0. Put

\[
 \langle g,h\rangle_H=N^{-2}\sum_{i\in I}\rho_i g_i h_i,
 \qquad T(g)=b\sum_{i\in I}\rho_i g_i\sigma_i.
 \tag{WT1}
\]

For a centered real linear spin observable X, define

\[
 (Cg)_i=b^2N^2\sum_{j\in I}\rho_jG(i,j)g_j,
 \qquad v_i=bN^2E[X\sigma_i].
 \tag{WT2}
\]

C is positive self-adjoint on H, and
E[T(g)T(h)]=<g,Ch>_H, E[XT(g)]=<v,g>_H. C need not be invertible.

Choose rates r_i=b^2N^2rho_i. With independent standard Brownian motions, observe

\[
 Y_i(s)=sr_i\sigma_i+\sqrt{r_i}\,W_i(s),\qquad
 Z_\alpha(g)=b\sum_i\rho_i g_i\frac{Y_i(\alpha)}{\alpha r_i}.
 \tag{WT3}
\]

The likelihood at time s is proportional to
exp(sum_i Y_i(s)sigma_i - s sum_i r_i sigma_i squared/2). The second term is spin independent. Therefore conditioning on the full record leaves the original edge couplings and adds only the fields Y_i(s). This is BO's finite diagonal experiment.

There is the exact identity in joint law with all spins,

\[
 Z_\alpha(g)=T(g)+\alpha^{-1/2}\mathcal W_H(g),\qquad
 E\mathcal W_H(g)\mathcal W_H(h)=\langle g,h\rangle_H,
 \tag{WT4}
\]

where the Gaussian family is independent of the entire prior. Indeed, its covariance is
b squared sum_i rho_i squared g_i h_i divided by r_i, equal to WT1. Every individual observation Y_i(alpha) lies in the finite linear span of the Z_alpha(g)'s. Consequently the following is the **complete microscopic** linear predictor for this experiment:

\[
 R_\alpha=(I+\alpha C)^{-1},\qquad
 k_\alpha=\alpha R_\alpha v,\quad
 \ell_\alpha=Z_\alpha(k_\alpha),\quad
 Q_\alpha=E\ell_\alpha^2=\alpha\langle v,R_\alpha v\rangle_H.
 \tag{WT5}
\]

The normal equation is (C+alpha inverse I)k=v. The positive diagonal Gaussian variance makes it nonsingular even when C is singular. The prior is not assumed Gaussian. The complete nonlinear predictor is m_alpha=E[X|Y(alpha)].

## 3. Exact finite cubic gain and original posterior response

Take h in H with n=||h||_H squared>0 and put Y=T(h), nu=EY squared. Define

\[
 \widetilde\ell_\alpha=\alpha Z_\alpha(v)-\alpha^2Z_\alpha(Cv),\qquad
 \mathcal C_\alpha=Z_\alpha(h)^3-3(\nu+n/\alpha)Z_\alpha(h).
 \tag{WT6}
\]

Only three finite linear statistics are used. Their coefficient arrays can depend deterministically on the finite graph and N. This is not yet a claim about three fixed smooth profiles. The exact linear error is

\[
 \epsilon_\alpha^2=E|\ell_\alpha-\widetilde\ell_\alpha|^2
 =\alpha^5\langle C^2v,R_\alpha C^2v\rangle_H.
 \tag{WT7}
\]

To verify it, k_alpha-alpha v+alpha squared Cv equals alpha cubed R_alpha C squared v. Pair this difference with the record covariance C+alpha inverse I. One resolvent cancels. There is no small-norm assumption on alpha C.

Let m_4=EY to the fourth power, m_6=EY to the sixth power, and S_0=m_6-6nu m_4+9nu cubed. Independent Gaussian expansion gives

\[
 S_\alpha:=E\mathcal C_\alpha^2
 =6(n/\alpha)^3+18\nu(n/\alpha)^2
   +9(m_4-\nu^2)n/\alpha+S_0.
 \tag{WT8}
\]

In detail, writing eta for the independent scalar noise of variance n/alpha, the cubic splits into Gaussian degrees three, two, one and zero:
the Wick cube of eta; 3Y times the Wick square of eta; 3(Y squared-nu)eta; and Y cubed-3nu Y. Their squared norms give WT8. Thus S_alpha is positive whenever n>0. Normal ordering uses the **actual finite variance** nu+n/alpha and imposes no orthogonality to the actual linear record space.

Set

\[
 A=-\kappa_4(X,Y,Y,Y),\quad
 A_0=-\kappa_4(T(v),Y,Y,Y),\quad
 A_1=-\kappa_4(T(Cv),Y,Y,Y),\qquad
 b_\alpha=-A+\alpha A_0-\alpha^2A_1.
 \tag{WT9}
\]

Since independent Gaussian coordinates contribute no fourth cumulant, b_alpha=E[(X-tilde ell_alpha) C_alpha] exactly. In particular, all correlated Gaussian noise terms cancel. For the score J(P)=2E[XP]-EP squared,

\[
 P_\alpha=\widetilde\ell_\alpha+(b_\alpha/S_\alpha)\mathcal C_\alpha,
 \qquad
 J(P_\alpha)-Q_\alpha
 =\frac{b_\alpha^2}{S_\alpha}-\epsilon_\alpha^2,
 \tag{WT10}
\]

\[
 E|m_\alpha-\ell_\alpha|^2
 \ge \frac{b_\alpha^2}{S_\alpha}-\epsilon_\alpha^2.
 \tag{WT11}
\]

WT10 follows by expanding the score around the two-term linear predictor. Its linear score is Q_alpha-epsilon_alpha squared; its mixed term is the actual b_alpha. The score identity J(P)=Em_alpha squared-E|m_alpha-P| squared proves WT11. No convergence of posteriors is used.

BO's finite martingale identity also gives an exact reading in the original random-field posterior:

\[
 E|m_\alpha-\ell_\alpha|^2
 =\int_0^\alpha\left\{
 E\sum_i r_i\operatorname{Cov}_{Y(s)}(X,\sigma_i)^2
 -\|(I+sC)^{-1}v\|_H^2\right\}\,ds.
 \tag{WT12}
\]

The second integrand is Q_s prime, by the spectral calculus of C. This is an integrated signed difference between the actual posterior response and its complete linear score derivative. WT12 does not give a pointwise sign for that difference. The observation precision is distinct from a spatial heat time.

## 4. A dimension-free sufficient lower bound

Suppose X and h have nonnegative spin coefficients, ||C||<=1, EX squared<=V with V>0, and 0<n<=n_+. Then v and Cv have nonnegative entries. Moreover

\[
 \|v\|_H^2\le V,\qquad
 \operatorname{Var}T(v),\operatorname{Var}T(Cv)\le V,\qquad
 \nu\le n_+.
 \tag{WT13}
\]

The first inequality follows from |<v,g>| squared<=EX squared <g,Cg>, taking the supremum over unit g. The remaining assertions use ||C||<=1. The valid positive-source spin pairing inequality yields m_4<=3nu squared and m_6<=15nu cubed. Cauchy gives m_4>=nu squared; hence S_0<=18nu cubed. For 0<alpha<=1,

\[
 S_\alpha\le60 n_+^3\alpha^{-3}.
 \tag{WT14}
\]

The positive-source fourth-current bound gives, for positive linear U,
0<=-kappa_4(U,Y,Y,Y)<=2E[UY]nu. For example, the lower bound E[UY cubed]>=E[UY]EY squared from GKS gives the upper bound after subtracting the three pairings. Thus

\[
 0\le A_0,A_1\le2\sqrt V\,n_+^{3/2},\qquad
 \epsilon_\alpha^2\le V\alpha^5.
 \tag{WT15}
\]

If A>=a_0>0, choose

\[
 0<\alpha\le\alpha_*:=
 \min\left\{1,\frac{a_0}{32\sqrt V\,n_+^{3/2}}\right\}.
 \tag{WT16}
\]

Then b_alpha<=-A+alpha A_0<=-a_0/2; the negative alpha squared A_1 term can be retained without taking its absolute value. Combining WT7, WT14 and WT15 yields

\[
 \boxed{J(P_\alpha)-Q_\alpha\ge
 \frac{a_0^2}{480 n_+^3}\alpha^3.}
 \tag{WT17}
\]

Indeed the cubic term is at least a_0 squared alpha cubed/(240 n_+ cubed), while the linear cost is at most a_0 squared alpha cubed/(1024 n_+ cubed). All constants are independent of the number of observed sites. No positive a_0 has been established for the critical lattice problem.

## 5. A mixed defect forces a pure magnetic fourth defect

For a finite nonnegative spin source w, write D(w)=-kappa_4(M_w). The DSS arbitrary-field comparison implies that for every signed source u and every pair of sites i,j,

\[
 -\kappa_4(\sigma_i,\sigma_j,M_u,M_u)\ge0.
 \tag{WT18}
\]

For verification, the scalar function Cov_{tu}(sigma_i,sigma_j) has its maximum at t=0. Its second derivative there is the fourth cumulant displayed in WT18. This is a directional derivative statement, not an assertion that entrywise covariance comparison implies a matrix order.

For w>=0, contraction of WT18 against w_iw_j gives
D double-prime(w)[u,u]=-12kappa_4(M_w,M_w,M_u,M_u)>=0. Thus D is convex on the nonnegative cone. It is nonnegative and homogeneous of degree four. Its fourth root q is the gauge of the convex sublevel set D<=1 and is subadditive. Explicitly, if a=q(w)>0 and b=q(z)>0, convexity applied to w/a and z/b gives D((w+z)/(a+b))<=1. Zero cases follow by continuity.

For positive linear X,Y, differentiate q(Y+tX)<=q(Y)+tq(X) at t=0 when D(Y)>0. This proves

\[
 \boxed{[-\kappa_4(X,Y,Y,Y)]^4
       \le[-\kappa_4(X)]\,[-\kappa_4(Y)]^3.}
 \tag{WT19}
\]

If D(Y)=0, the subadditivity inequality gives D(Y+tX)<=t to the fourth power D(X), and its nonnegative coefficients force the mixed term to vanish. Thus WT19 includes that case. No all-order cumulant inequality with an actual spectator moment is used.

Under the assumptions of Section 4, D(Y)=3nu squared-m_4<=2n_+ squared. Consequently

\[
 \boxed{A\ge a_0>0\quad\Longrightarrow\quad
       -\kappa_4(X)\ge\frac{a_0^4}{8n_+^6}.}
 \tag{WT20}
\]

This implication will not require identification of a limiting plane sigma algebra. A mixed finite-lattice amplitude with the uniform normalization below already enforces a pure magnetic amplitude.

The exact missing mixed amplitude has an original-current interpretation. Write X=sum_x a_x sigma_x and Y=sum_y d_y sigma_y with a_x,d_y>=0. The finite switching identity gives

\[
 A=2\sum_{x,y,z,t}a_xd_yd_zd_t\,
 G(x,y)G(z,t)\,
 \mathbf P^{xy,zt}(x\leftrightarrow z\text{ in }n_1+n_2).
 \tag{WT21}
\]

These are the two original sourced currents, without two added vacuum currents. Repeated labels are retained with the usual symmetric-difference source convention. WT21 is a finite-source identity before free exhaustion. It gives no lower bound on joining at separated macroscopic locations.

## 6. Actual block normalization at every real scale

Return to the prescribed critical infinite free state on Z cubed. Fix nonzero nonnegative f in C_c smooth at a positive gap from the site plane, and nonzero nonnegative rho in C_c smooth(R squared). Fix h>=0 in C_c smooth with rho h not identically zero. For every sufficiently large real N, let L=floor N and use the established infinite-volume block variance Gamma_L squared. In an admissible finite free box Lambda define

\[
 X_{N,\Lambda}=\Gamma_L^{-1}\sum_x f(x/N)\sigma_x,
 \quad I_N=\{z\in\mathbb Z^2:\rho(z/N)>0\},\quad \rho_z=\rho(z/N),
 \tag{WT22}
\]

\[
 \lambda_N=\lambda_{\max}
   \big(\sqrt{\rho_z}\,G_\infty((0,z),(0,w))\sqrt{\rho_w}\big)_{z,w\in I_N},
 \qquad b_N=(N^2\lambda_N)^{-1/2}.
 \tag{WT23}
\]

The source h in WT1 is h(z/N), and b=b_N. The normalization lambda_N is fixed from the specified infinite free state while Lambda varies. It is finite and positive. The primitive observation rates are r_z=rho_z/lambda_N.

The infinite-plane C has norm one by construction. In a finite box, G_Lambda<=G_infinity entrywise by GKS. For any signed g, bound its quadratic form by the absolute-coefficient quadratic form of the infinite kernel. This proves ||C_Lambda||<=1. It does not assert G_Lambda<=G_infinity in the positive-semidefinite order.

A fixed finite cover by translates of the side-L block gives EX_{N,Lambda} squared<=V_f uniformly, exactly as in BO30. Also n_N=N inverse squared sum_z rho_z h(z/N) squared converges to the positive integral of rho h squared, so n_N<=n_+ and n_N>0 for every sufficiently large real N. Thus all conclusions WT13–WT20 apply uniformly to the actual model, with no two-point power hypothesis P or R.

For later comparisons of observation experiments, the two covariance-generated profiles can also be controlled in the supremum norm. The following elementary argument supplies the needed scale bounds without pointwise monotonicity of G in a coordinate.

### A translation and Cauchy estimate

Choose a square patch B of side m comparable to N on which rho_z>=rho_0>0, and let S_B=sum_{z in B} sigma_(0,z). Translation invariance and Cauchy give, for every normal shift t and tangential shift u,

\[
 0\le\operatorname{Cov}(S_B,\tau_{(t,u)}S_B)
 \le\operatorname{Var}(S_B).
 \tag{WT24}
\]

The covariance on the left is the sum of G((t,u+d)) times the triangular overlap |B intersect (B-d)|. For |d|_infinity<=m/2 this overlap is at least c m squared. Hence any such translated plane window has total two-point mass at most C Var(S_B)/m squared. A fixed number of windows covers each fixed multiple of N, uniformly in the center and in t. The Rayleigh quotient for the constant vector supported on B gives lambda_N>=rho_0 Var(S_B)/|B|. Therefore

\[
 \sup_z\sum_{w\in I_N}\rho_wG_\infty((0,z-w))\le C_\rho\lambda_N,
 \qquad
 \chi_N:=\sum_{|x|_\infty\le N}G_\infty(x)\le C_\rho N\lambda_N.
 \tag{WT25}
\]

The second inequality sums the uniform plane-window bound over O(N) heights. The same translation and overlap argument using a three-dimensional block proves fixed-ratio comparison and translated-window control for chi_N. In particular Gamma_L squared is comparable to N cubed chi_N, and a compact bulk source satisfies

\[
 F_{N,\Lambda}(z):=E[X_{N,\Lambda}\sigma_{(0,z)}]
 \le C_f\chi_N/\Gamma_L.
 \tag{WT26}
\]

For completeness, the lower comparison Gamma_L squared>=c N cubed chi_{cN} comes from the overlap count in a central displacement cube. Translated-window control covers the larger chi_N by a constant number of such small windows. The upper comparison follows from Gamma_L squared<=L cubed chi_{c'N}. This uses only a positive translation-invariant covariance and its nonnegative entries, and is valid for real N after floor comparisons.

Since v_N=(N/sqrt(lambda_N))F_N, WT25 and WT26 show

\[
 \|v_{N,\Lambda}\|_\infty\le C_{f,\rho},\qquad
 \|C_{N,\Lambda}v_{N,\Lambda}\|_\infty\le C_{f,\rho}.
 \tag{WT27}
\]

The second bound uses the first bound in WT25 and the nonnegative matrix entries. The actual infrared estimate G(x)<=C/(1+|x|) further gives lambda_N<=C_rho N. The lower bound lambda_N>=c_rho chi_N/N follows already from WT25. These are all-scale deterministic estimates; the existence of selected scales with larger chi_N is a distinct input if an observation comparison needs it.

Let A_{N,Lambda}=-kappa_4(X_{N,Lambda},T_N(h),T_N(h),T_N(h)). If an actual bound

\[
 \liminf_{N\to\infty}\liminf_{\Lambda\uparrow\mathbb Z^3}
       A_{N,\Lambda}>0
 \tag{WT28}
\]

were proved, WT17 would give a positive order-alpha-cubed gain over the complete microscopic Gaussian linear predictor at one fixed sufficiently small alpha, with the same ordered limits. WT20 would simultaneously give a nonzero pure fourth cumulant for the fixed positive bulk test in the actual Gamma-normalized field. Every corresponding all-moment tangent would be non-Gaussian. A lower bound only on a selected sequence gives only the corresponding selected-scale consequence. WT28 is not established by the present argument.

At fixed N all sources and observed sites are finite. Spin polynomial moments converge through free exhaustion, and the finite inverse in WT5 is continuous in its matrix entries. Thus A, Q and every displayed polynomial score have well-defined fixed-N outer limits. No infinite-dimensional posterior is required. The finite true-posterior inequalities may safely be passed through ordered liminf. A fixed positive score by itself is not used as a substitute for the missing mixed amplitude.

## 7. Conditional passage of the complete microscopic linear benchmark

This section separately assumes the actual global bound P, G(x)<=C(1+|x|)^(-p), with 1<p<2, and the locally uniform off-diagonal Riesz limit R along one real mesh sequence a decreasing to zero, using fixed c>0. It also retains the already constructed same-law body and plane trace with fixed mixed-moment convergence. These assumptions are not established for the original model here.

Replace the spectral calibration in Section 6 by N=1/a and b=c a^(2-p/2). Keep the same fixed rho. Then

\[
 (C_ag)(z)=c^2a^{2-p}\sum_w\rho(aw)G((0,z),(0,w))g(w),\qquad
 v_a(z)=c a^{-p/2}E[X_a\sigma_{(0,z)}],
 \tag{WT29}
\]

and the primitive rates are r_{a,z}=c squared a^(2-p) rho(az). The Gaussian noise in the coarse record has the exact covariance alpha inverse a squared sum rho(az)g(az)h(az). The full microscopic linear score is WT5 with C_a,v_a, before taking any limit.

Here is a direct proof of its limit. Embed the finite weighted space into L squared(R squared,dz) by mapping g to the step function sqrt(rho(az))g(z) on the cell az+[0,a) squared. Extend the embedded C_a by zero on the orthogonal complement of those step functions. Its integral kernel is

\[
 K_a(x,y)=c^2a^{-p}\sqrt{\rho(az)}\,
     G((0,z),(0,w))\sqrt{\rho(aw)},
 \quad x\in az+[0,a)^2,\ y\in aw+[0,a)^2.
 \tag{WT30}
\]

The limiting kernel is K(x,y)=sqrt(rho(x)) |x-y|^(-p) sqrt(rho(y)). Both are supported in one fixed compact set for small a. P and a lattice sum bound their Schur integrals within distance epsilon of the diagonal by C(epsilon^(2-p)+a^(2-p)). The contribution z=w is explicitly O(a^(2-p)). Outside that diagonal strip, R and uniform continuity of sqrt(rho) give uniform kernel convergence, and therefore convergence of the remaining Schur integrals. Sending a to zero, then epsilon to zero, proves

\[
 \|K_a-K\|_{L^2\to L^2}\longrightarrow0.
 \tag{WT31}
\]

The positive bulk-plane gap and P/R give uniform convergence of the covariance density v_a to
v(z)=integral f(t,y)(t squared+|y-z| squared)^(-p/2) dt dy on the compact observation support. Hence its embedded version converges to sqrt(rho)v in L squared. The two-point sums involved have separated supports; the free outer-volume limit is taken first.

The resolvent identity, with both inverse norms at most one, now gives for every fixed alpha>0

\[
 Q_{a,\alpha}\longrightarrow
 Q_\alpha=\alpha\langle v,(I+\alpha C_\rho)^{-1}v\rangle_{L^2(\rho)},
 \quad (C_\rho g)(z)=\int |z-y|^{-p}\rho(y)g(y)\,dy.
 \tag{WT32}
\]

For clarity about zeros of rho, the map g to sqrt(rho)g identifies L squared(rho) with the subspace of L squared supported where rho>0. The limiting kernel and covariance vector lie in this subspace. The extra orthogonal-complement identity in the resolvent does not contribute to WT32. No lower bound on rho at its support boundary is required.

This proves convergence of the **whole finite microscopic linear supremum** for the diagonal Gaussian experiment, not merely of the supremum of fixed-test limiting scores. It uses only a finite compact observation region. It does not concern the noiseless complete infinite plane or an independently chosen random reveal mask.

## 8. Three fixed smooth tests and the order of limits

In the conditional setting of Section 7, choose a compact smooth cutoff chi equal to one near the support of rho, and set h_0=chi v, h_1=chi C_rho v. Both are fixed smooth tests. The convolution defining C_rho v is smooth because derivatives can be transferred to the compact smooth factor rho v in the locally integrable Riesz kernel. Together with the fixed h, these are the three tests of WN.

For each fixed alpha>0, the actual diagonal Gaussian records in these tests converge jointly in all fixed moments to T(g)+alpha inverse square root W_rho(g), together with X_a. Gaussian independence is exact at every mesh, and the finite noise Gram matrices converge by Riemann sums. The conditional trace moment theorem and positive-source Wick envelopes supply the spin moment passage. No triangular-array Bernoulli central limit theorem or likelihood convergence is needed here.

Use the fixed limiting constants nu, n and lambda_alpha=b_alpha/S_alpha in the three-test polynomial of WN. Its finite score converges by the fixed fourth and sixth moments, while the complete microscopic linear benchmark converges by WT32. Therefore, with the outer free volume first and then the chosen mesh sequence,

\[
 \lim_{a\to0}\lim_{\Lambda\uparrow\mathbb Z^3}
       [J_{a,\Lambda}(P_{a,\alpha})-Q_{a,\Lambda,\alpha}]
 =\frac{b_\alpha^2}{S_\alpha}-\epsilon_\alpha^2,
 \tag{WT33}
\]

\[
 \lim_{\alpha\downarrow0}\alpha^{-3}
 \lim_{a\to0}\lim_{\Lambda\uparrow\mathbb Z^3}
       [J_{a,\Lambda}(P_{a,\alpha})-Q_{a,\Lambda,\alpha}]
 =\frac{[-\kappa_4(X,T(h),T(h),T(h))]^2}{6\|h\|_{L^2(\rho)}^6}.
 \tag{WT34}
\]

For a non-Gaussian actual law in the inherited analytic class, WN's fixed positive-probe detection makes this coefficient positive. That law's existence and non-Gaussianity remain assumptions. At a fixed sufficiently small strength, WT33 then gives a strict improvement over every microscopic linear predictor of the actual diagonal Gaussian observation. The order-alpha-cubed coefficient is obtained only after the fixed-strength lattice limits.

The finite algebra WT6–WT10 also works at simultaneous small strengths if its covariance-generated arrays and actual finite normal-ordering constants are retained. This note does not assert WT34 for an arbitrary diagonal schedule alpha=alpha(a) with three fixed limiting tests: the unknown convergence rate of v_a would enter the linear cost at order alpha times the squared coefficient error, which need not be negligible relative to alpha cubed.

## 9. Failure record and exact remaining input

Finite positivity does not provide WT28. For example, take n independent ferromagnetic two-spin pairs (s_j,t_j), with E[s_j t_j]=r in (0,1), and X=n inverse square root sum s_j, Y=n inverse square root sum t_j. Their covariance is r, their variances are one, but -kappa_4(X,Y,Y,Y)=2r/n and -kappa_4(X)=2/n. This is a different finite model. It isolates the invalid inference from a positive microscopic interaction or a positive leading linear prediction to a uniform nonlinear amplitude.

The exact original model still needs a nonvanishing quantity in WT21/WT28, or another mechanism that establishes a pure normalized fourth defect. The actual spectral normalization removes an operator-norm obstacle and makes the microscopic benchmark finite and exact. The conditional Riesz argument separately identifies a fixed smooth macroscopic benchmark. Neither argument proves the missing amplitude, a fixed pure-power Gamma asymptotic, full-sequence field convergence, clustering, or special conformal covariance.

The separate mask comparison being developed in this batch may use WT27's bounded arrays and WT17's exact Gaussian score. Such a comparison must name its own Bernoulli law, full mask-dependent linear benchmark, error and scale quantifier. No observation experiments are equated merely because their limiting linear records contain Gaussian noise.

## 10. Finite verification

[weak_noise_transfer.py](../check/weak_noise_transfer.py) enumerates all spin configurations on a four-site path, a four-site cycle and a five-site graph, with exact rational tanh couplings. For each graph it integrates polynomials in the independent microscopic Gaussian noises analytically, through degree six. The three observation strengths include a rational value satisfying the uniform certificate condition. The [result](../check/weak-noise-transfer-result.json) has 9 strength records and 96 exact assertions, all passing.

The assertions compare the primitive-noise expansion with the complete microscopic linear score, exact fifth-order loss, correlated-noise cancellation, cubic variance and full cubic score. They also check the mixed-to-pure fourth-defect inequality and the explicit lower-bound constants on those finite examples. A nonzero linear/cubic covariance is deliberately retained, so a false orthogonality assumption would fail the check. This is a finite algebra calibration; it supplies no critical scale estimate, no posterior convergence test and no proof of WT28. The general arguments remain the proofs in Sections 2–8.
