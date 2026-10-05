# All-strength Gaussian-record convergence from spatial Hilbert--Schmidt control

Research date: 2026-10-05. Read starting main: `b9a75365ae77287a53977d72a1fbeafa332e4fd5`. Original obligation investigated: O3. The predecessor remains read-only. The [restored transport proof](gaussian-observation-transport.md), [small-strength posterior proof](bulk-pin-posterior-chaos.md), and concurrent [tree-chain obstruction](mesoscopic-nonlinearity-obstruction.md) are preserved. No complete original obligation O1--O5 is discharged.

This note removes the small-observation-strength restriction from a **conditional Gaussian-branch theorem for complete coordinatewise Gaussian records**. The assumptions remain strong spatial L2 convergence of the normalized covariance, including the diagonal cells, and a vanishing fourth defect of a positive envelope source. No new critical sequence satisfying them is constructed. The earlier full-posterior note used Bernoulli erasure records; the direct likelihood theorem here is for Gaussian outputs, with a separate risk-based erasure posterior corollary below. At every fixed finite observation intensity, the entire Gaussian-record likelihood and all polynomially source-marked likelihoods converge strongly in some Lp, p>1, on one reference white-noise space. Full posterior linear sufficiency and centered Gaussian posterior convergence follow, and the Gaussian-record entropy equals its regularized Gaussian determinant in the limit.

The new finite ingredient is a dimension-free positive Renyi moment and W^(1,p) estimate controlled by BOTH the operator norm and squared Hilbert--Schmidt norm of the signal covariance. The transport theorem alone only controlled the operator norm. An analytic Ornstein--Uhlenbeck continuation lemma, together with uniform small-time Sobolev continuity, then lifts a small-strength convergence anchor to every fixed finite strength. No inverse heat operator is claimed bounded on all of Lp. The proof does not identify discrete erasure-record entropy with Gaussian-record entropy, remove the spatial HS hypothesis, or infer a positive critical fourth defect from generic microscopic prediction.

## 1. Finite coordinatewise experiment and two covariance budgets

Start with a finite zero-field pair-ferromagnetic Ising law mu, finite nonnegative couplings, and a finite observed set I. Hidden graph vertices remain in mu. Put G_ij=E sigma_i sigma_j for i,j in I and

\[
 X=A\sigma_I,\qquad A=\operatorname{diag}(a_i),\ a_i\ge0,
 \quad K=AGA,\quad \kappa=\|K\|_{\rm op},\quad B=\|K\|_{\rm HS}^2.
 \tag{1}
\]

The ordinary Gaussian observation Y=X+Z has reference gamma=standard Gaussian measure on its complete output coordinates. Its positive likelihood and a likelihood marked by any finite-spin real target U are

\[
 f(y)=e^{-\operatorname{tr}(A^2)/2}E e^{y\cdot A\sigma_I},
 \qquad g_U(y)=e^{-\operatorname{tr}(A^2)/2}E[Ue^{y\cdot A\sigma_I}].
 \tag{2}
\]

Write nu=f gamma. Then g_U=f m_U, where m_U=E[U|Y]. The diagonal observation precision and sigma_i^2=1 are essential: conditioning Y only adds the real site fields Ay to the original pair ferromagnet. Dense readouts would add quadratic spin interactions and are not covered.

DSS Corollary 1.3 (1.4), plus ferromagnetic association, gives 0<=C_h(i,j)<=G_ij for the CENTRAL covariance at every signed field h. Thus, for every posterior output,

\[
 0\preceq\operatorname{Cov}(X|Y)\preceq\kappa I,
 \qquad \|\operatorname{Cov}(X|Y)\|_{\rm HS}^2\le B.
 \tag{3}
\]

The first bound follows by testing on absolute vectors: v^T A C_h A v <= |v|^T K |v| <= kappa ||v||^2. The second follows by squaring the entrywise bounds. Neither asserts the generally false Loewner order C_h<=G for mixed-sign fields.

For P_t the Ornstein--Uhlenbeck (OU) semigroup with generator Delta-y.grad, Mehler's formula gives, also for every unchanged target U,

\[
 P_t f_A=f_{e^{-t}A},\qquad P_t g_{U,A}=g_{U,e^{-t}A}.
 \tag{4}
\]

The deterministic squared length ||A sigma_I||^2=tr(A^2) proves this exactly. In particular Hess log P_t f_A=e^(-2t) A C_(e^(-t)Ay) A is between zero and e^(-2t) kappa I.

For clarity, the functional inequality needed below is reconstructed from [the transport note](gaussian-observation-transport.md#2-a-bi-lipschitz-heat-flow-map-without-a-small-strength-restriction). The velocity -grad log P_t f transports f gamma toward gamma. Its derivative is bounded between -kappa e^(-2t)I and zero, and its absolute velocity is at most e^(-t)sqrt(tr A^2). For each finite experiment its flow and inverse converge uniformly as t tends to infinity. The inverse limit pushes gamma to nu and has Lipschitz constant at most exp(kappa/2), by integrating kappa e^(-2t). Pullback of the Gaussian log-Sobolev inequality gives

\[
 \operatorname{Ent}_\nu(v^2)\le2C E_\nu|\nabla v|^2,
 \qquad C=e^\kappa.
 \tag{5}
\]

This uses an established heat-flow transport method, reconstructed here only for its input-specific bound. It concerns the continuous output law, not Ising Glauber dynamics. Neither a smallness condition on kappa nor a bound on tr(A^2) occurs in (5).

## 2. Fisher, entropy, positive Renyi moments, and gradients

Consider the auxiliary strength path Y_t=sqrt(t)X+Z, 0<=t<=1. Let m_t=E[X|Y_t], D_t=Cov(X|Y_t). The Brownian sufficient-statistic version is tX+W_t. Quotient differentiation of its bounded finite Bayesian weights gives dm_t=D_t dI_t, with I_t the innovation Brownian motion. Its quadratic variation therefore gives

\[
 \frac{d}{dt}E|m_t|^2=E\|D_t\|_{\rm HS}^2\le B,
 \qquad E|m_0|^2=0.
 \tag{6}
\]

For completeness, Gaussian integration by parts in the same finite mixture gives d H(law(Y_t)|gamma)/dt=(1/2)E|m_t|^2: alternatively use OU entropy dissipation, the identity f_t=P_(-log(t)/2)f_1, and J(f_t)=t E|m_t|^2. All terms are integrable at finite dimension because X is bounded. Thus, writing ell=log f and J=E_nu|grad ell|^2,

\[
 \boxed{J\le B,\qquad 0\le H(\nu|\gamma)=E_\nu\ell\le B/4.}
 \tag{7}
\]

The mean-zero starting law matters in (6). Posterior covariance is evaluated at real fields, so (3) applies at every t. The Gaussian-channel differentiation identities are reconstructed rather than treated as new general MMSE identities.

Here is an explicit positive Renyi interval; its constants are not optimized. Put

\[
 a=\frac1{8C(1+\kappa^2)},\qquad
 \lambda_0=\sqrt{a/C},\qquad K_a=\sqrt2\,e^{2aB},
 \qquad p=1+\lambda_0/8>1.
 \tag{8}
\]

The score norm v=|grad ell| is kappa-Lipschitz by (3), while E_nu v<=sqrt(B) by (7). Applying (5) to exponentials of v and integrating the resulting entropy differential inequality gives
E_nu exp[t(v-E_nu v)]<=exp(C kappa^2 t^2/2). This is the ordinary Herbst argument: for Lambda(t)=log E exp(tv), (5) gives t Lambda'-Lambda <= C kappa^2 t^2/2, and integrate after centering. Gaussian linearization, v^2<=2(Ev)^2+2(v-Ev)^2, and 4aC kappa^2<=1/2 imply

\[
 E_\nu e^{av^2}\le e^{2aB}(1-4aC\kappa^2)^{-1/2}\le K_a.
 \tag{9}
\]

The constant case kappa=0 is included. Lipschitz approximations justify the norm at its zero set.

Now tilt nu by e^(lambda ell), and write Lambda(lambda)=log E_nu e^(lambda ell) and D_lambda=lambda Lambda'-Lambda. Log-Sobolev (5) applied to e^(lambda ell/2), followed by the elementary entropy variational inequality for av^2, gives

\[
 D_\lambda\le\frac{C\lambda^2}{2}E_{\nu_\lambda}v^2
 \le\frac{C\lambda^2}{2a}(D_\lambda+\log K_a).
\]

The variational inequality follows from nonnegativity of relative entropy to the normalized e^(av^2) tilt. For 0<=lambda<=lambda_0 its coefficient is at most 1/2, hence D_lambda<=(C/a)log(K_a)lambda^2. Integrating the derivative of Lambda/lambda, and using (7), proves

\[
 \boxed{E_\gamma f^{1+\lambda}
 \le\exp\!\left[\lambda B/4+(C/a)(\log K_a)\lambda^2\right],
 \quad 0\le\lambda\le\lambda_0.}
 \tag{10}
\]

There is no circular integrability assumption: in each finite mixture ell is bounded below and grows at most linearly, so all its exponential moments under nu initially exist. Truncation then makes every use of (5) legitimate, and (10) is uniform in the dimension.

**Finite marked Sobolev theorem.** With p from (8),

\[
 \boxed{\|f\|_{W^{1,p}(\gamma)}\le C_{\kappa,B},\qquad
 \|g_U\|_{W^{1,p}(\gamma)}
       \le C_{\kappa,B}(E_\mu|U|^4)^{1/4}.}
 \tag{11}
\]

For U=1 the second assertion includes the first. To verify it, conditional covariance Cauchy--Schwarz and (3) give

\[
 \nabla m_U=\operatorname{Cov}(U,X|Y),\qquad
 |\nabla m_U|^2\le\kappa\operatorname{Var}(U|Y).
 \tag{12}
\]

Also E_nu|m_U|^r<=E_mu|U|^r and E_nu Var(U|Y)^r<=E_mu|U|^(2r). Since g_U=f m_U and grad g_U=f(grad m_U+m_U grad ell), Holder with exponents 2 for the first gradient term and 3 for the second bounds their Lp(gamma) integrals by Renyi moments at 2(p-1),3(p-1), moments of v from (9), and moments of U of orders 2p and 3p. Here lambda_0<=1/sqrt(8), so 3p<4; all those quantities are bounded by the right side of (11). The un-differentiated term is easier. In particular fixed polynomial marks of a uniformly all-moment-bounded source satisfy (11), with the SAME positive p.

The squared HS budget is doing essential work. A bound on kappa alone controls (5) but need not bound (7), (10), or spatially concentrated information when the number of surviving covariance modes grows.

## 3. A precise backward-stability lemma for OU smoothing

Place all finite observation spaces inside one isonormal Gaussian space over a real separable Hilbert space H; the gradient is the closed Gaussian Sobolev gradient. No nesting of grid partitions is needed. Let 1<p<infinity.

**Lemma.** Suppose h_n is bounded in W^(1,p)(gamma), and P_(t0)h_n converges strongly in Lp(gamma) for one t0>0. Then h_n converges strongly in Lp(gamma).

The only external semigroup input is bounded holomorphic extension of symmetric OU on Lp to a sector of positive angle. For example, Carbonaro--Dragicevic, arXiv:1609.03226v1, Proposition 5 and its infinite-dimensional version Proposition 41, give contraction in the sector |arg z|<arccos|1-2/p|. Finite cylindrical extensions are consistent; density gives the same action on the common Gaussian space. Sharpness of the angle is not used.

To prove the lemma, consider h_n-h_m. At every real t>=t0 its OU image tends to zero in Lp by contraction. Analyticity makes z -> P_z(h_n-h_m) uniformly bounded on compact subsets of the sector. For any fixed r>0 these images must be Cauchy in Lp: otherwise choose n_k,m_k and norm-one dual functionals l_k with |l_k(P_r(h_nk-h_mk))| bounded below. The scalar holomorphic functions l_k(P_z(h_nk-h_mk)) have a locally uniformly convergent subsequence by Montel's theorem. Their limit vanishes on the real interval [t0,infinity), hence vanishes identically by the identity theorem, a contradiction at r. Thus P_r h_n converges strongly for every r>0. This argument does not assume a compact embedding of a low-degree Gaussian subspace.

The needed uniform removal of the smoothing follows from an elementary rotation estimate,

\[
 \|P_r h-h\|_p
 \le c_p\arccos(e^{-r})\,\|\nabla h\|_p,
 \qquad c_p=(E|Z_1|^p)^{1/p}.                         \tag{13}
\]

Indeed set Z_theta=Z cos(theta)+Z' sin(theta), with Z,Z' independent standard Gaussian vectors. Its derivative W_theta=-Z sin(theta)+Z' cos(theta) is independent of Z_theta and is standard Gaussian. Integrate grad h(Z_theta).W_theta from theta=0 to arccos(e^(-r)), use Minkowski and the conditional one-dimensional Gaussian moment c_p, and then Jensen for the conditional expectation defining P_r. Cylindrical approximation gives (13) on the common space. Its right side tends uniformly to zero as r decreases to zero. The triangle inequality, first n,m to infinity and then r to zero, completes the Cauchy proof.

OU is injective on Lp: if P_t h=0, the same analyticity argument gives P_r h=0 for every r>0, and strong continuity at zero gives h=0. This will identify the limit. The lemma gives no uniform convergence rate without quantitative input about the anchor and analytic continuation.

A necessary warning is exact. The positive one-dimensional densities h_n=1+epsilon sin(nx), 0<epsilon<1, are uniformly bounded in every Lp. For every r>0,

\[
 P_rh_n=1+\epsilon e^{-(1-e^{-2r})n^2/2}\sin(ne^{-r}x)\longrightarrow1,
\]

but ||h_n-1||_1 tends to 2epsilon/pi. Their gradients instead satisfy
||h_n'||_2^2=epsilon^2 n^2(1+e^(-2n^2))/2. Thus bounded entropy or even bounded Renyi moments alone cannot replace the Sobolev hypothesis. The example is a density example, not an Ising counterexample.

## 4. Spatial assumptions and the small-strength anchor

Now use the specified infinite-volume critical FREE Ising state on Z^3, after taking finite free-box limits for every fixed finite observation experiment. Finite local marginals inherit DSS, association and the finite Wick hierarchy by bounded local reweighting; one may apply Sections 1--2 directly to these marginals. Only after that passage do observation/source supports grow.

Fix an observation cube D and a larger cube E containing D and the supports of finitely many compact smooth source probes. Take E to be grid-aligned (its corners can be chosen integral). Let D_N contain the cells selected inside D and let D^(N) be their union. Kernels on D_N are embedded using 1_(D^(N)); the boundary strip between D^(N) and D has vanishing measure, and strong L2 uniform integrability controls it. Put

\[
 \xi_N(x)=\frac{N^{3/2}}{\sqrt{\chi_N}}\sigma_{\lfloor Nx\rfloor},
 \qquad k_N(x,y)=\frac{N^3}{\chi_N}G(\lfloor Nx\rfloor,\lfloor Ny\rfloor).
 \tag{14}
\]

The theorem assumes, along the considered sequence:

* k_N converges strongly in L2(E x E) to a kernel C. The diagonal grid cells are INCLUDED. Denote its positive HS operator by K_E and its restriction to D by K_D.
* There is a fixed compact smooth psi>=0, supported in E, at least one on the observation region and source supports, whose normalized fourth defect tends to zero. Concretely, with X_N(psi)=(N^3 chi_N)^(-1/2)sum psi(i/N)sigma_i, assume -kappa4(X_N(psi))/(2 Var(X_N(psi))^2)->0. Variances are positive at finite N and bounded by the first assumption. Consequently the unnormalized fourth cumulant tends to zero as well.

One may enlarge E to include a suitable psi. Nothing here proves that these two assumptions hold on a new critical sequence. Strong L2 kernel convergence is stronger than covariance weak convergence or bounded operator norms. The tree-chain example has an unbounded HS square and is deliberately outside this theorem.

Let H=L2(E), W its reference isonormal Gaussian process, and e_(N,i)=N^(3/2)1_(cell i) its orthonormal step vectors. Observation strength s_N=alpha/chi_N produces the complete likelihood

\[
 f_{N,\alpha}(W)=E\exp\!\left\{\sqrt\alpha W(1_{D^{(N)}}\xi_N)
                   -\frac\alpha2\|1_{D^{(N)}}\xi_N\|_2^2\right\}.
 \tag{15}
\]

The coefficient of e_(N,i) in xi_N is sigma_i/sqrt(chi_N), so (15) is EXACTLY the native Gaussian experiment, with independent reference coordinates W(e_(N,i)). Add unused independent reference coordinates to compare different grids on the one space. It is not a Gaussian replacement of xi_N. The finite output signal covariance is alpha G_(D_N)/chi_N; its operator and HS norms are those of the corresponding step operator alpha K_(N,D).

For a fixed smooth probe f, the exact lattice source X_N(f) is the pairing of xi_N with f_N, the cellwise sampled version of f. The latter converges to f in L2; the bounded covariance operator controls the L2 source error. Positive-envelope Wick bounds upgrade it and the source bounds to every fixed moment. This keeps the original lattice sampling convention. Use polynomial marks U_N formed from any finite list of these sources, with an appropriate common psi. Their moments of all fixed orders are uniformly bounded.

Here is the small-strength anchor, rederived rather than inferred from weak convergence alone. Write S_(N,m)=E xi_N^(tensor m) on the relevant spatial region. At each even order the finite Ising Wick inequality and Aizenman Proposition 7.2 imply

\[
 0\le {\cal W}_m[k_N]-S_{N,m},\qquad
 \|{\cal W}_m[k_N]-S_{N,m}\|_{L^1(Q^m)}\longrightarrow0,
 \tag{16}
\]

where Q contains D and the source supports and psi>=1 there. To get the second assertion, integrate the pointwise fourth-defect bound against psi on every leg: the bound is a fixed combinatorial factor times -kappa4(X_N(psi)) times Var(X_N(psi))^((m-4)/2). The sampled envelope/cell convention changes only an eventually bounded lower plateau. Odd kernels vanish. The m=2 assertion is direct.

For each fixed pairing, its covariance product uses disjoint variable pairs. Strong L2 convergence of k_N therefore gives strong L2 convergence of that product, and of the finite Wick sum. Its squares are uniformly integrable. Equation (16), domination by this Wick sum, and convergence in measure now imply

\[
 S_{N,m}\longrightarrow {\cal W}_m[C]\quad\hbox{strongly in }L^2(Q^m).
 \tag{17}
\]

For marked kernels E[U_N xi_N^(tensor m)], contract the corresponding higher moment kernels against the fixed source functions; Cauchy--Schwarz and their step-function approximations preserve strong L2 convergence. This treats signed probes without a signed pointwise Ising comparison.

The complete Gaussian-reference likelihood has Wiener chaos coefficients alpha^(m/2) S_(N,m)/m!, with the usual norm identity ||I_m(h)||_2^2=m!||sym h||_2^2. For the unmarked likelihood, Wick domination gives the all-degree bound

\[
 \|f_{N,\alpha}\|_2^2
 \le\det(I-\alpha^2K_{N,D}^2)^{-1/2}
 \quad(\alpha\|K_{N,D}\|<1).
 \tag{18}
\]

To verify it, use independent auxiliary Gaussian fields Z_N,Z'_N of covariance k_N. Their bilinear exponential E exp(alpha <Z_N,Z'_N>_D) is the displayed determinant. Its power series dominates each Ising squared chaos coefficient because the kernels are nonnegative and Wick-dominated. A bound at alpha'>alpha, still within the displayed interval, makes the tail after degree m at most (alpha/alpha')^(m+1) times that determinant. The determinant is uniformly bounded using the HS norm and the operator gap; no trace bound is required.

For a polynomial source mark, replace every probe by a constant multiple of the positive psi envelope before applying Wick domination. The resulting majorant is an auxiliary Gaussian expectation of |Z_N(psi)|^r |Z'_N(psi)|^r exp(alpha <Z_N,Z'_N>_D). Holder bounds it by bounded Gaussian source moments and the square root of (18) at 2alpha. Choose one safely small alpha_0>0 with 4alpha_0 sup_N||K_(N,E)||<1. Equations (17)--(18), including this marked tail, prove strong L2 convergence of f_(N,alpha_0) and g_(U_N,N,alpha_0), for EVERY fixed polynomial mark. This is a statement about all chaos degrees, not just fixed-dimensional spin probes.

## 5. Lifting the complete likelihood to every finite intensity

**All-strength theorem.** Under the two assumptions in Section 4, for every fixed alpha in (0,infinity), there is p_alpha>1 such that f_(N,alpha) and every fixed polynomially marked g_(U_N,N,alpha) converge strongly in L^(p_alpha)(gamma) on the common reference space.

Indeed strong HS convergence supplies uniform bounds on kappa_(N,alpha)=alpha||K_(N,D)|| and B_(N,alpha)=alpha^2||K_(N,D)||_HS^2. Section 2 gives uniform W^(1,p_alpha) bounds for these densities and marks. Decrease p_alpha if necessary, still keeping it greater than one and below two. Choose t0>0 such that alpha e^(-2t0) is in the safe anchor interval. By (4), P_(t0) sends each full-intensity density or mark exactly to its anchor version, which converges strongly in L2 and hence in L^(p_alpha). Section 3 proves the asserted unsmoothed convergence. This is the step that combines spatial kernel control, all degrees, and the complete record; it cannot be replaced by entropy boundedness alone.

The limits are the Gaussian observation likelihood and its Gaussian source marks. To identify them explicitly, diagonalize K_D with eigenvalues lambda_j>=0, sum lambda_j^2<infinity, and set b_j=alpha lambda_j/(1+alpha lambda_j). The reference coordinates Z_j=W(e_j) are independent standard Gaussians. The density is

\[
 f_\alpha=
 \exp\left\{\frac12\sum_jb_j(Z_j^2-1)
              +\frac12\sum_j[b_j-\log(1+\alpha\lambda_j)]\right\}.
 \tag{19}
\]

The random series converges in L2 and almost surely, and the deterministic series converges absolutely. Finite products of the normalized one-dimensional densities form a martingale. They have uniformly bounded Lr moments whenever (r-1)alpha||K_D||<1, because the logarithms of those moments are bounded by a constant times sum lambda_j^2. Thus they converge in Lr to the positive density (19) of mean one. This constructs the limit without a finite trace of K_D.

Finite Gaussian conditioning constructs its marked densities for the joint Gaussian field of covariance C and the chosen sources; their polynomial marks lie in Lr for r sufficiently close to one. Their OU images at t0 equal the small-intensity marked limits, by independent Gaussian integration and then finite-mode approximation. OU injectivity from Section 3 therefore identifies both the density and every mark at full intensity. The operator-zero case gives f_alpha=1, with the same conditional interpretation.

A useful precise extension is already contained in the proof: a uniformly marked-Sobolev family with any strongly convergent small-intensity anchor can be lifted by Section 3. The explicit identification (19) uses the stated Gaussian-branch moment assumption. No general non-Gaussian continuum observation construction is asserted without its own anchor.

## 6. Full posterior, finite spatial statistics, and exact Gaussian-record entropy

Let U_N=X_N(f) be an UNCHANGED compact probe, v=Cov(Phi(f),Phi(f)), and u(x)=Cov(Phi(f),Phi(x)) on D. Then u belongs to L2(D). Write

\[
 m_\alpha(W)=\sqrt\alpha\,W((I+\alpha K_D)^{-1}u),
 \qquad v_\alpha=v-\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle\ge0.
 \tag{20}
\]

The limiting conditional law under the true output f_alpha gamma is N(m_alpha,v_alpha). At finite N, write c_(N,i)=Cov(U_N,sigma_i) and use the ordinary optimal linear predictor from ALL native Gaussian outputs:

\[
 \ell_N(Y)=\sqrt{\alpha/\chi_N}\,
 c_N^{\mathsf T}[I+(\alpha/\chi_N)G_{D_N}]^{-1}Y.
 \tag{21}
\]

Its reference-space coefficient converges in L2(D) to that in (20), by norm convergence of K_(N,D), convergence of the cross covariance, and the uniformly bounded positive resolvents. This retains the original source and normalizer, not a covariance-corrected source.

For every fixed positive alpha the all-strength theorem implies

\[
 \boxed{E_{\rm true}|E[U_N|Y]-\ell_N(Y)|^2\to0,}
 \qquad
 \boxed{E_{\rm true}|\operatorname{Var}(U_N|Y)-v_\alpha|\to0.}
 \tag{22}
\]

It also implies, for d_BL the bounded-Lipschitz distance,

\[
 \boxed{E_{\rm true}\,d_{\rm BL}
   (\mathcal L(U_N-E[U_N|Y]\mid Y),N(0,v_\alpha))\to0.}
 \tag{23}
\]

Here is the inverse-likelihood step. The exact posterior r-th moment is g_(U_N^r)/f_N. Strong Lp convergence gives convergence in reference probability of every such ratio, since f_alpha>0 almost surely. The Cauchy--Schwarz inequality g_(U_N)^2/f_N<=g_(U_N^2), and its higher-moment Jensen variants, give uniform integrability of the TRUE-weighted posterior moments, because the right sides converge in Lp. The linear forms (21) have uniformly bounded reference Gaussian moments of every order, and Holder with (10) controls their true-weighted tails. These statements prove (22), including the cross term, by convergence in probability and truncation.

For (23), take any subsequence and then a further subsequence on which all marked ratios converge almost surely on the reference space. At each such output, their limits are the moments of the Gaussian conditional law (20). Gaussian moment determinacy and convergence of all these moments give weak convergence of the conditional laws, also after centering. This includes v_alpha=0. The bounded metric and strong L1 convergence of f_N then give (23) by dominated convergence and the subsequence principle. Conditional moments converge in their corresponding integrated senses. Joint versions for a fixed finite list of sources follow by multi-index marks and the same argument. No total-variation convergence of a discrete spin source to a continuous Gaussian is asserted.

This genuinely rules out residual information outside macroscopic spatial statistics on the stated branch: approximate (I+alpha K_D)^(-1)u by finitely many smooth L2(D) probes. Their observed linear statistics approximate (21) in true mean square by the uniform covariance bound. Combining with (22) makes the complete posterior mean arbitrarily well approximable by such fixed spatial probes, in the order N to infinity then spatial approximation to infinity. For bounded continuous source functions, marked approximation and (23) yield the corresponding Gaussian conditional prediction. It is not a bound obtained merely by truncating microscopic polynomial degree.

Finally the full GAUSSIAN-RECORD relative entropy converges exactly:

\[
 \boxed{H(f_{N,\alpha}\gamma\mid\gamma)\longrightarrow
 \frac12\sum_j[\alpha\lambda_j-\log(1+\alpha\lambda_j)]
 =-\frac12\log\det{}_2(I+\alpha K_D).}
 \tag{24}
\]

Strong Lp convergence for p>1 makes f_N log f_N uniformly integrable and convergent in L1. Compute the limit from the finite products in (19); the scalar summands are bounded by alpha^2 lambda_j^2/2, so the series converges. The regularized determinant is defined by this series, not by a possibly divergent trace. The previous [sparse-record entropy bracket](sparse-transcript-entropy.md) was for erasure records. Equation (24) is an equality for Gaussian records only; no equality of the raw erasure entropies or posteriors follows simply from channel-risk comparison.

### Rare exact records: posterior transfer without an entropy identification

For the actual critical model, the [native-channel comparison](native-channel-universality.md) gives an additional corollary: (22)--(23) hold for the COMPLETE independent Bernoulli-p_N spin record, with p_N=alpha/chi_N, and with its own optimal fixed-coefficient linear predictor

\[
 \ell_N^{\rm er}=c_N^{\mathsf T}[(1-p_N)I+p_NG_{D_N}]^{-1}(B_i\sigma_i)_i.
 \tag{24a}
\]

The true erasure record includes the entire mask, not only these linear features. Here the imported comparison is rechecked at the level needed: for a fixed Lipschitz target H(X_N(f)), complete explained variances I_er and I_gauss obey 0<=I_er-I_gauss<=C_(H,alpha) N^(-1/3). Its finite argument conditions on all other outputs, writes the remaining binary gain as c^2 E[A/(1-m^2 A)], and brackets A with its constant and zero/one distributions at fixed mean reliability. DSS bounds the conditional source slope by its zero-field positive envelope, and bounds E m_i^2 by sum_(j!=i)q_jG_ij^2. Summing the exact endpoint gap gives sum_i q_i F_i^2 sum_(j!=i)q_jG_ij^2. The source estimate sum F_i^2<=C chi_N, the infrared bubble estimate O(N), and chi_N>=cN^(4/3) make this O(N^(-1/3)); matching Gaussian reliability differs from its nominal strength by O(s^2), with summable O(chi_N^(-1)) error. These are the preceding note's single-spin, independent-channel bounds, not an import to an overlap or adaptive posterior.

To justify the corollary beyond a scalar risk slogan, put Z_N(h)=(p_N N^3)^(-1/2)sum B_i sigma_i h(i/N). For fixed smooth h, splitting B_i=p_N+(B_i-p_N) shows that its first part is sqrt(p_N chi_N)X_N(h). Conditional on the entire spin configuration, the second part has deterministic covariance tending to the L2 inner product, and maximal coefficient O((p_NN^3)^(-1/2))->0; the infrared chi_N<=CN^2 suffices. The conditional triangular-array characteristic-function expansion is uniform in the spins. Thus finite vectors of these statistics and U_N converge to their joint Gaussian observation limits. Uniform covariance bounds and smooth L2 approximation extend this to (24a), whose embedded kernel converges to the one in (20). Consequently (U_N,ell_N^er) converges to (U,m_alpha).

For any bounded Lipschitz H define F_H(z)=E H(z+sqrt(v_alpha)Z). Gaussian full-record posterior convergence already proves I_gauss(H(U_N)) -> Var(F_H(m_alpha)), and the native-channel comparison gives the same limit for I_er. Moreover joint convergence just established gives E[H(U_N)F_H(ell_N^er)] and E[F_H(ell_N^er)^2] both tending to E[F_H(m_alpha)^2]. Expanding the square therefore proves

\[
 E_{\rm er}|E[H(U_N)\mid B,\sigma_B]-F_H(\ell_N^{\rm er})|^2\to0.
 \tag{24b}
\]

For H(z)=z, use the linear Lipschitz risk comparison and convergence of the exact linear explained variance directly. The source squares are uniformly integrable by Wick bounds; the squares of (24a) are uniformly integrable because their Gaussian distributional limit and exact second moments converge together. No higher-moment bound for a potentially spiky erased-record linear kernel is assumed. This gives the first assertion (22) with (24a). Truncating z^2 gives convergence of the posterior second moment to (ell_N^er)^2+v_alpha in L1, hence conditional variance convergence. A finite bounded-Lipschitz net on compact source intervals, together with the uniform second-moment tail bound and tightness of ell_N^er, upgrades (24b) to expected d_BL convergence of the whole posterior to N(ell_N^er,v_alpha). Translation invariance of d_BL then gives (23). These are assertions for the original source, not a deliberately restricted estimator.

The bounded conditional errors also tend to zero in probability over the independent mask, by Markov's inequality after averaging the spin/noise conditional error. This is not an assertion for every deterministic mask or for a rare all-plus output. This argument establishes the erasure POSTERIOR corollary using native risk comparison and joint spatial-statistic convergence. It still does NOT prove erasure-record entropy equality or automatic convergence of every unbounded polynomial of the erased-record linear predictor: equation (24) remains specific to Gaussian records.

All conclusions above hold for each fixed finite intensity; no uniform statement as alpha tends to infinity, no convergence rate, and no all-scale validity of the two branch assumptions are inferred.

## 7. An unconditional native all-scale Sobolev budget

There is also an actual critical-model conclusion not requiring the Gaussian branch. Let D_N be a cube of n_N lattice sites, set mathcal B_N=sum_(|z|_infinity<=diameter(D_N))G(0,z)^2, and observe every site through Gaussian strength

\[
 s_N=\frac{\alpha}{\sqrt{n_N\mathcal B_N}},\qquad 0\le\alpha\le T<\infty.
 \tag{25}
\]

Translation invariance gives ||s_N G_(D_N)||_HS^2<=alpha^2, and its operator norm is at most its HS norm, hence at most alpha. The finite theorem, applied after fixed-support free exhaustion, supplies p_T>1 and constants independent of N such that

\[
 \boxed{\sup_{N,\alpha\le T}\|f_{N,s_N}\|_{W^{1,p_T}(\gamma_{n_N})}<\infty.}
 \tag{26}
\]

In particular Holder gives a uniform power-contiguity estimate P_N(A)<=C_T gamma_(n_N)(A)^(1-1/p_T) for every measurable record event A. Marks with a uniform fourth moment satisfy the same estimate (26). Compact susceptibility-normalized Ising probes and fixed polynomial marks have the needed moment bounds by Wick and the fixed-factor susceptibility comparison. This is a positive Renyi AND gradient estimate on the complete actual record at every scale. Its density scale is the bubble budget (25), not automatically alpha/chi_N. It does not assert convergence or that any original CFT obligation is completed.

Under the explicit HS assumption, alpha/chi_N instead supplies bounded operator and HS budgets and leads to Sections 5--6. The distinction is necessary: the connected tree-chain calibration has k surviving modes and HS square of order k, so its positive microscopic nonlinear prediction does not contradict (22).

## 8. Verification, limitations, and route decision

The finite checker independently enumerates rational Gibbs laws and real field tilts, verifies the posterior Hessian and marked covariance identities, the HS and scalar operator majorants, and the conditional Cauchy bound. It also checks complete erasure records, their exact linear normal equations and the Gaussian/erasure linear-risk discrepancy. Symbolic checks fix the entropy/OU scaling factors, the Renyi absorption constants, the Gaussian product normalization and moment threshold, and the marked Hermite expansion with repeated indices. Negative controls retain the positive Sobolev hypothesis, distinguish an HS budget from an operator-only bound, and retain the one-dimensional Gaussian L2 threshold at large intensity. No finite check is represented as a proof of an infinite-dimensional analytic semigroup theorem or a critical limit.

The proof was self-reviewed for the reference/true measure switch, signal amplitude versus intensity, diagonal grid cells, all-degree marked tails, non-nested grid embeddings, the scalarized analytic continuation argument, uniform small-time removal, positivity of the limiting likelihood, and moment determinacy. The sources distinguish DSS, Wick, heat transport, and OU analyticity from the deductions in this note. No independent-agent, proof-assistant, or literature-priority certification is claimed.

The specific all-strength Gaussian posterior/entropy obstruction is now removed UNDER the stated spatial HS and small-envelope-defect assumptions. They remain hypotheses on a candidate branch, not newly proved properties of the exact critical lattice. A substantive next O3 advance must independently control the lattice spatial HS regime or produce a fixed-macroscopic nonlinear response incompatible with (22), or prove native current meeting directly. The deterministic phase order, fixed pure-power amplitude, uniqueness of the unconditioned field, and special conformal covariance remain separate open targets. Do not replace these tasks by another improvement of the explicit Renyi exponent.
