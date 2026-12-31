# Natural-plane occupation measures and subcritical spatial energy

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: frontier_intake and this unit's coordinating investigator root. Root proposed the natural-plane measure extension after the VW author freeze, including profile rescaling, joint resolvent consistency and the possible two-dimensional energy threshold. Frontier_intake read the existing OP/OE/RC sources, reconstructed the exact normalizations, developed the whole-plane operator cutoff and completed the measure, moment and energy arguments below. This is new author work, requiring a separate nonauthor review. Neither author is counted as an independent reviewer of this manuscript. The canonical links the [complete nonauthor review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-natural-plane-occupation-measures.md), which found no required mathematical, normalization, source-attribution or scope correction. Author-freeze statements in this paragraph are historical; the complete review and subsequent immutable-object preservation are separate later acts.

The inherited bulk mechanisms are not new: OP Section 8 already constructs whole-space occupation measures and their noncommuting spectral description; OE proves small-diagonal energy bounds, diffuse limits and local positive probabilities for a bulk measure; peer335 RC makes a finite Riesz-capacity test explicit. The new application here is the naturally calibrated two-dimensional plane, whose bulk-relative precision grows like R and is outside OP's fixed-height hypothesis. VW supplies the needed full-Gaussian-plane cubic uniform integrability. The following arguments do not turn a plane observer into a bounded bulk multiplier.

The results have two distinct hypothesis ranges. Tightness, annealed intensity, the one-half spatial exponent, strict-subcritical Riesz energy and a positive-probability finite-plane Riesz capacity do not require vanishing Binder defect. The moving scalar W_3 comparisons, cubic mixed-moment passage and joint resolvent characterization additionally use the hypothetical same-SQ branch delta_R->0. No unique continuum operator or field law, almost-sure nonzero plane mass, positive native information, physical-kernel capacity or hard-plane mean screen is established.

## 1. One original current law and one base plane measure

Work in the original critical nearest-neighbor zero-field free Ising state on Z^3 and exactly the previously selected SQ integer radii. Keep
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad F_R=G w_R,\quad
 \lambda_R=F_R(0),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
 \tag{NPM1}
\]
The adopted same-SQ bounds are V_R comparable to R^3 lambda_R, lambda_R>=cR^(3/2), F_R<=lambda_R, and
G(i,j)<=C(lambda_R/R^3)max{1,[R/(1+|i-j|_infinity)]^(3/2)}.
The exact Gaussian reflection identity, already in OE3/SR20 and explicitly displayed in RC5, gives F_R(i)>=lambda_R w_R(i). These are original infinite-state inputs; no such lower bound is imposed on a finite free box or a genuine punctured domain.

The unchanged probability mathcal Q_R first samples ordered physical marks a,b with probability w_R(a)w_R(b)G(a,b)/V_R, then an original current with source set a triangle b and an independent original vacuum current. C is their complete marked positive-union component. Repeated marks retain their physical root, and zero-correlation sectors have zero mixture weight. C is finite almost surely in the existing fixed-scale complete-record construction. This is neither a collision-conditioned law nor the first current's native odd component.

On P={0} times Z^2 put a_R(i)=exp(-|i_parallel|_2^2/(2R^2)), extended by zero off P, and set
\[
 \lambda_{G,R}=\|\sqrt{a_R}G_P\sqrt{a_R}\|
              \asymp\lambda_R/R,\qquad
 q_{G,R}(i)=a_R(i)/\lambda_{G,R},\qquad
 \mu_R=\sum_{i\in C\cap P}q_{G,R}(i)\,\delta_{i_\parallel/R}.
 \tag{NPM2}
\]
Thus mu_R is an actual finite positive Radon measure on R^2, in the weak topology against bounded continuous functions; its total mass is the full Gaussian natural-plane variable in VW. At each fixed R, sum q_G<infinity and mu_R(1)<=sum q_G deterministically. The full Gaussian profile and its natural covariance norm are the explicit NP/VPR/VW profile, not a new normalization of the endpoint source.

## 2. Unconditional intensity and whole-space tightness

The credited original one/two-visit formulas, including all repetitions, are
\[
 \mathcal Q_R(i\in C)=F_R(i)^2/V_R,\qquad
 \mathcal Q_R(i,j\in C)\le
           2F_R(i)F_R(j)G(i,j)/V_R,\qquad
 E\mu_R(1)\le1,\quad E\mu_R(1)^2\le2 .
 \tag{NPM3}
\]
The last two inequalities use the natural norm-one operator and the original source Cauchy--Schwarz normalization, as reconstructed in MP10/VPR32. In the common notation of NPM7 below, the first moment equals <v_R,A_R(1)v_R> and the two-visit bound gives E mu_R(1)^2<=2<v_R,A_R(1)^2v_R>; ||v_R||=||A_R(1)||=1 proves both bounds. They are not consequences of the defect-zero hypothesis.

For every deterministic nonnegative lattice function h on P, the first identity and the two Gaussian potential bounds give
\[
 \frac c{R^2}\sum_{i\in P}a_R(i)^3h_i
 \le E_{\mathcal Q_R}\sum_{i\in C\cap P}q_G(i)h_i
 =\frac1{\lambda_{G,R}V_R}\sum_{i\in P}a_R(i)h_iF_R(i)^2
 \le\frac C{R^2}\sum_{i\in P}a_R(i)h_i .
 \tag{NPM4}
\]
Indeed lambda_R^2/(lambda_(G,R)V_R) is comparable to R^(-2). All constants hold on the same SQ tail. The lower and upper observer weights are respectively the third and first powers of the plane Gaussian; they are not samplewise density bounds.

Lattice Gaussian sums now yield
\[
 E\int_{\mathbb R^2}(1+|x|_2^2)\,\mu_R(dx)\le C,\qquad
 E\mu_R\{|x|_\infty>L\}\le\tau(L),\qquad \tau(L)\longrightarrow0 .
 \tag{NPM5}
\]
For example one can choose a constant times a polynomial in L times exp(-cL^2), uniformly for R in the SQ tail. This is an ordinary two-dimensional lattice Gaussian tail, independent of delta_R.

For each A<infinity, the set of finite positive measures nu satisfying int(1+|x|^2)dnu<=A is compact in the stated weak topology: it has bounded mass and uniformly small spatial tails, hence is relatively compact, and lower semicontinuity makes it closed. Markov's inequality in NPM5 gives compact containment of the probability laws of mu_R. Thus those laws are tight without first retaining an observation window. This is OP22–24's compactness mechanism at the new plane normalization, not a new general compactness principle.

If a subsequence has mu_R converging in law to mu, then for every fixed nonnegative g in C_c(R^2), the second bound in NPM3 supplies uniform integrability of mu_R(g). NPM4 and Riemann sums therefore pass to give
\[
 c\int_{\mathbb R^2}g(x)e^{-3|x|_2^2/2}\,dx
 \le E\mu(g)
 \le C\int_{\mathbb R^2}g(x)e^{-|x|_2^2/2}\,dx,\qquad
 E\mu(1)^2\le2 .
 \tag{NPM6}
\]
The last bound is lower semicontinuity, not an asserted unconditional convergence of second moments. In particular each prescribed nonempty open region has positive mass with a positive probability, by choosing a nonzero compact test in that region and applying Paley--Zygmund. The same is true of total mass. No almost-sure nonzero plane mass or simultaneous full support assertion follows. The bulk WC no-zero-mass theorem used by OE does not apply to this plane observation and is not imported.

## 3. A common noncommuting plane pencil

Use bulk coordinates only to represent the same target. At fixed R put q_b=w_R/lambda_R, K_b=sqrt(q_b)Gsqrt(q_b), u_i=sqrt(lambda_R w_R(i)), and v_R=K_b^(1/2)u/sqrt(V_R). Then 0<=K_b<=I and ||v_R||=1. For any deterministic bounded real function g on R^2 define
\[
 D_R(g)=\operatorname{diag}
   \left(\frac{q_G(i)}{q_b(i)}g(i_\parallel/R)\,1_{\{i\in P\}}\right),
 \qquad A_R(g)=K_b^{1/2}D_R(g)K_b^{1/2}.
 \tag{NPM7}
\]
Off-plane entries are zero. For each fixed R this is a bounded operator: q_G/q_b=lambda_R/lambda_(G,R) on P, a finite number of order R. For g>=0, 0<=A_R(g)<=||g||_infinity A_R(1)<=||g||_infinity I and ||A_R(1)||=1. These are order comparisons of deterministic diagonal profiles compressed by the same K_b, not a Loewner comparison between original and deleted Ising covariances. Signed g gives a bounded self-adjoint operator by linearity.

Let nu_(R,g) denote the source spectral probability of A_R(g) against v_R when g>=0. It is supported on [0,||g||_infinity]. Define rho_(R,g)=law(Lambda_(R,g)E_0) with that spectral scale and an independent unit exponential. Each is an auxiliary scalar law separately; no joint coupling across profiles is prescribed.

For g>=0 smooth, compact and nonzero, set zeta(z)=exp(-|z|^2/2)g(z), and s_R=lambda_(zeta,R)/lambda_(G,R). The exact relations are
\[
 \mu_R(g)=s_R M_R^\zeta,\qquad
 A_R(g)=s_R B_R^\zeta,\qquad
 0<c_g\le s_R\le\|g\|_\infty .
 \tag{NPM8}
\]
Here B_R^zeta is VW's natural source operator for that fixed compact profile, with the unit-vector convention adjusted as in NPM7. The lower bound follows from the two fixed-profile norm comparisons; the upper follows directly from
||sqrt(g)sqrt(a_R)Gsqrt(a_R)sqrt(g)||<=||g||_infinity lambda_(G,R).
The zero test gives zero mass and operator exactly. For g=1, VW's full Gaussian profile applies directly. Neither case changes the original current law or V_R.

On a hypothetical branch of the same SQ with delta_R->0, VW and scaling of a scalar Wasserstein coupling consequently give
\[
 W_3\bigl(\mathcal L_{\mathcal Q_R}(\mu_R(g)),\rho_{R,g}\bigr)\to0
 \quad(g\in C_c^\infty,\ g\ge0,\ \text{or }g=1),
 \qquad \{\mu_R(1)^3\}_R\text{ is uniformly integrable}.
 \tag{NPM9}
\]
The bound on s_R, rather than any limit of s_R, suffices. This uses VW as a fixed-profile theorem. It does not upgrade its constants to uniformity over all varying lattice arrays.

## 4. A Gaussian operator-tail cutoff and fixed bounded continuous tests

The common operator also admits a uniform spatial cutoff. For L>=1 let e_L(i)=1_{|i_parallel|_infinity>LR}. Then on the same SQ tail
\[
 \|A_R(e_L)\|\le C e^{-L^2/4}.
 \tag{NPM10}
\]
To prove this, the equality of norms of T^*T and TT^* reduces the norm to sqrt(q_G e_L)G_P sqrt(q_G e_L). Schur with the positive weight sqrt(q_G e_L) on its support bounds it by
lambda_(G,R)^(-1) sup_i sum_j a_R(j)e_L(j)G(i,j).
For those j, a_R(j)<=exp(-L^2/4)exp(-|j|_2^2/(4R^2)). The SQ covariance envelope bounds the remaining sum by C lambda_R/R, uniformly in the plane center i. Indeed within distance R from i, drop the weight and sum R^(3/2)(1+distance)^(-3/2) over two-dimensional shells, giving CR^2; outside that distance the envelope K_R is bounded and the half-Gaussian lattice sum is O(R^2). Multiplication by lambda_R/R^3 gives the claim. Dividing by lambda_(G,R) comparable to lambda_R/R proves NPM10. This is a direct tail estimate; no extra natural calibration theorem for the broader half-Gaussian is assumed.

Fix one nonnegative g in C_b(R^2), with norm at most L_0. There are nonnegative smooth compact approximations g_n with norm at most L_0+1, uniform error epsilon_n->0 on boxes of radii L_n->infinity. For example cut off outside a slightly larger box and mollify a nonnegative continuous extension; compact-set uniform continuity permits the required error. Thus |g-g_n|<=epsilon_n+(2L_0+1)1_{|x|_infinity>L_n}. Diagonal order and NPM10 imply
\[
 \|A_R(g)-A_R(g_n)\|
 \le\epsilon_n+C(2L_0+1)e^{-L_n^2/4},\qquad
 E|\mu_R(g)-\mu_R(g_n)|
 \le\epsilon_n+(2L_0+1)\tau(L_n).
 \tag{NPM11}
\]
Both bounds are uniform in R. The first uses ||A_R(1)||=1 and the positive envelope for a possibly signed difference of the diagonal tests. For any fixed t>=0, resolvent subtraction, with both inverses of norm at most one, bounds the difference between
<v_R,(I+tA_R(g))^(-1)v_R> and its g_n version by t times the first bound. The corresponding actual Laplace difference is bounded by t times the second.

For each fixed n, NPM9 makes the actual scalar Laplace transform and its source resolvent agree asymptotically along the defect-zero branch. First take that scale limit, then n->infinity in NPM11. Hence for every fixed nonnegative bounded continuous g and every fixed finite t,
\[
 E_{\mathcal Q_R}e^{-t\mu_R(g)}
 -\langle v_R,(I+tA_R(g))^{-1}v_R\rangle\longrightarrow0 .
 \tag{NPM12}
\]
No supremum over arbitrary g=g_R is asserted. Compact-time equicontinuity for this one fixed g can be deduced from the first-moment and spectral bounds but is not needed below.

This also gives the moving W_3 comparison in NPM9 for every such fixed g. To see the endpoint rather than just weak convergence, take any subsequence and then a common weak subsequence of its compactly supported spectral probabilities and tight actual scalar laws. NPM12 identifies the two limits by Laplace uniqueness. Domination 0<=mu_R(g)<=L_0 mu_R(1) and VW's paid cube uniform integrability pass the actual third moments; the reference scales are at most L_0 and have exponentially dominated cubic tails. The quantile proof in VW22 then gives W_3 on that subsequence, and a contradiction gives it on the whole branch. There is no prelimit moment assumption above order three.

## 5. Joint actual-measure limits and their consistent resolvents

Restrict now to a defect-zero branch and any further subsequence with mu_R converging in law to mu in the weak space of finite positive measures. For every fixed nonnegative g in C_b,
\[
 E e^{-\mu(g)}
   =\lim_R\langle v_R,(I+A_R(g))^{-1}v_R\rangle .
 \tag{NPM13}
\]
The limit is along this same actual-measure subsequence. It exists because mu_R(g) converges weakly and NPM12 makes the deterministic resolvent difference vanish. Taking g=sum_j t_j g_j for any finite list of fixed nonnegative bounded continuous tests and nonnegative real t_j gives their joint Laplace functional.

Consistency comes from the already existing random measure mu. We do not assert that the finite-R function g -> <v_R,(I+A_R(g))^(-1)v_R> is itself the Laplace functional of a joint positive random measure, or that separately sampled spectral exponentials have the right joint law. Different A_R(g_j) generally do not commute. No unique continuum covariance operator, joint diagonalization or field Gaussianity is used.

For each fixed nonnegative g, its spectral probabilities converge along this measure subsequence to a uniquely determined probability nu_g on [0,||g||_infinity]. In fact every spectral subsequential limit has resolvent transform E exp(-t mu(g)) for every t>0, by NPM12. On a compact interval the resolvent determines the probability: expand at zero to get all moments and use polynomial density. This differentiation concerns a bounded spectral variable, not a critical current transform with unpaid moments. Thus mu(g) has law Lambda_g E_0, allowing a zero atom. In particular the limiting total mass has all finite moments; this fact alone says nothing about convergence of higher prelimit moments.

There is a precise conditional uniqueness statement. If the deterministic resolvents in NPM13 converge along the whole branch to fixed values on a countable determining cone of nonnegative continuous compact tests, including rational nonnegative combinations and a mass/tail determining family, then tightness and Laplace uniqueness imply one occupation-measure limit. That deterministic convergence is not proved here. Without it, NPM13 describes every actual subsequential law, and need not describe a unique law.

For each fixed k<=3 and bounded continuous real tests g_1,...,g_k, the continuous mapping theorem and total-cube uniform integrability give convergence of the actual mixed moments along the same measure subsequence. For nonnegative tests one also has on the entire defect-zero branch
\[
 E_{\mathcal Q_R}\prod_{j=1}^k\mu_R(g_j)
 -\sum_{\pi\in S_k}
       \langle v_R,A_R(g_{\pi(1)})\cdots A_R(g_{\pi(k)})v_R\rangle
 \longrightarrow0,\qquad k=1,2,3.
 \tag{NPM14}
\]
For k=1 it is exact by the one-visit identity. For k=2,3 use the just-proved scalar W_3 comparison for each of the finitely many nonnegative subset-sum tests. Its k-th moment matches k!<v_R,A_R(g)^k v_R>. The alternating sum over the k formal slots extracts k! times the scalar product and k! times the symmetrized operator-product sum; division cancels that factor. Repeated tests keep distinct formal slots. Signed tests follow by expanding each into its continuous positive and negative parts. This does not require convergence of individual unsymmetrized operator products.

The UI assertion used here is explicit: absolute products are bounded by (product_j||g_j||)mu_R(1)^k, and cubes of total mass are already uniformly integrable. It is not deduced from bounded third moments. The joint law is the law of actual occupation measures, not a common coupling manufactured from one-dimensional exponential representations. OP18 and OP24–25 already contain this architecture for bounded BULK precision; NPM8–NPM12 are the natural-plane interface that was absent from that fixed-height theorem.

## 6. A two-dimensional near-diagonal bound without defect collapse

Return to the entire prescribed SQ tail, without imposing delta_R->0. Write d(x,y)=|x-y|_infinity on R^2. For every 0<=r<=1 the same original two-visit bound gives
\[
 \begin{split}
 E[(\mu_R\otimes\mu_R)\{d\le r\}]
 &\le\frac{2\lambda_R^2}{V_R\lambda_{G,R}^2}
      \sum_{i\in P}a_R(i)
      \sum_{\substack{j\in P\\|j-i|_\infty\le rR}}a_R(j)G(i,j)\\
 &\le C(r+R^{-1})^{1/2}.
 \end{split}
 \tag{NPM15}
\]
To check every dimension factor, sum_i a_R(i) is O(R^2), and
2lambda_R^2 sum_i a_R(i)/(V_R lambda_(G,R)^2)<=C R/lambda_R.
For m=floor(rR)<=R, the SQ envelope and two-dimensional shells give
sum_(|z|<=m)G(0,z)<=C lambda_R R^(-3/2)(m+1)^(1/2).
Their product is at most C R^(-1/2)(rR+1)^(1/2). This includes m=0 and every coincident observer site. In particular the expected sum of squared atoms is at most CR^(-1/2). The exponent is one half, rather than the three halves in OE's three-dimensional bulk measure.

The whole-space second moment is bounded by two from NPM3; no spatial tail approximation or independence between visits was used in NPM15. Restricting either measure factor to a deterministic region only decreases these nonnegative bounds.

## 7. Strict-subcritical energy, diffuse limits and finite-plane capacity

For s>0 define the regularized energy
\[
 I_{s,R}(\nu)=\iint(R^{-1}+|x-y|_\infty)^{-s}\,\nu(dx)\nu(dy).
 \tag{NPM16}
\]
It includes self-atoms with weight R^s. The unregularized Riesz energy of a nonzero finite-R atomic measure would be infinite, so it is not substituted here.

With a=R^(-1), the exact layer-cake bound
(a+d)^(-s)<=1+s int_0^1(a+r)^(-s-1)1_{d<=r}dr, NPM15 and NPM3 imply
\[
 \sup_{R\in{\rm SQ}}E I_{s,R}(\mu_R)\le C_s
       \quad(0<s<1/2),\qquad
 E I_{1/2,R}(\mu_R)\le C\log(2+R).
 \tag{NPM17}
\]
Finite initial calibrated scales can be included by enlarging constants. The integral is proportional to int_0^1(a+r)^(-s-1/2)dr. For 0<s<1/2 the same calculation, retaining the boundary term at epsilon, gives
\[
 E\iint_{\{d\le\epsilon\}}(R^{-1}+d)^{-s}\,d\mu_R\,d\mu_R
       \le C_s(\epsilon+R^{-1})^{1/2-s},
       \qquad 0\le\epsilon\le1 .
 \tag{NPM18}
\]
This is spatial near-diagonal UI in the ordered epsilon-after-scale limit, not a claim of uniform integrability of the random energy variables themselves. The diagonal contribution is at most C R^(s-1/2) and vanishes in this strict range.

For any weak random-measure limit along the SQ, with or without defect collapse, the energy conclusion is
\[
 E I_s(\mu)\le C_s,\qquad
 I_s(\mu)=\iint |x-y|_\infty^{-s}\,\mu(dx)\mu(dy),
          \quad0<s<1/2 .
 \tag{NPM19}
\]
For completeness take k_(s,T)=min(T,d^(-s)), with diagonal value T. It is bounded continuous, and its integral against nu tensor nu is a continuous nonnegative function of a finite positive measure in the chosen topology. Expectation lower semicontinuity is enough. The elementary comparison
k_(s,T)<= (1+T^(1/s)/R)^s(R^(-1)+d)^(-s)
allows passage for fixed T, followed by monotone convergence as T increases. This is OE's truncated-energy argument with the newly proved exponent in NPM15. No squared-mass UI or convergence of energy expectations is silently assumed.

Taking a countable cofinal set of s below one half makes these conclusions simultaneous almost surely. The limit has no atoms. Every Borel set that it charges positively has Hausdorff dimension at least one half: when I_s(nu)<infinity, restrict to points where the s-potential is bounded by M; their centered ball masses are at most M r^s. Restrict the measure there and recenter covering balls at a factor-two radius cost. Every zero-s-Hausdorff-measure set has zero restricted mass. Increase M and then let s tend to one half. This statement is vacuous on an outcome where mu=0 and is not samplewise absolute continuity.

There is also an unconditional finite-scale spatial capacity consequence, explicitly using RC's variational mechanism. Let B_R^P={i in P:|i_parallel|_infinity<=R}, let mu_R^B be the restriction of mu_R to this core, and m_R^B=mu_R^B(1). NPM4 gives E m_R^B>=a_0>0 on the SQ tail and NPM3 gives E(m_R^B)^2<=2. Thus
\[
 \mathcal Q_R\{m_R^B\ge a_0/2\}\ge p_0:=a_0^2/8 .
 \tag{NPM20}
\]
For a nonempty finite set A in the physical plane define
Cap_s(A)=[inf_(nu probability on A) sum_(i,j)nu_i nu_j(1+|i-j|_infinity)^(-s)]^(-1), with empty-set value zero. The kernel is finite and positive, including its diagonal; no claim of equivalence to an unmentioned capacity convention is needed. On the intersection of NPM20 and I_(s,R)(mu_R^B)<=2C_s/p_0, which has probability at least p_0/2 by Markov and a union bound, normalize mu_R^B by its mass. Its physical kernel energy is R^(-s)I_(s,R)/(m_R^B)^2. Hence
\[
 \mathcal Q_R\{\operatorname{Cap}_s(C\cap B_R^P)\ge c_sR^s\}
       \ge p_0/2,\qquad
 c_s=\frac{a_0^2p_0}{8C_s}>0,\qquad 0<s<1/2 .
 \tag{NPM21}
\]
The same calculation at s=1/2 gives only the corresponding R^(1/2)/log(2+R) budget. These are complete-component plane capacities under the original law, not native capacities and not normalized prediction energies for the actual Ising kernel. A subset relation from native to complete components has the wrong direction to transfer these lower bounds. The orders below one half are also far below the physical order-three-halves kernel comparison relevant in OE/RC. No hard-plane mean-screen conclusion follows.

## 8. Fixed-scale laws, chronology and exact source scope

Every mu_R is built only after the fixed-R original infinite current law is constructed. Begin with fixed physical source tuples and true free outer boxes, retain the complete closed component record including zero crossing counts and repeated roots, then use the established localization to remove the containing cube. Restore the summable ordered Gaussian endpoint mixture with its true variance normalization. Observer tails use the deterministic sum q_G, finite at this R. Any finite list of mass, kernel or test functions therefore passes by the existing complete-record TV and finite-hole interfaces before R varies. The R-uniform spatial bounds in NPM4–NPM18 concern the restored translation-invariant state; neither MMS nor the Gaussian lower potential is assigned to arbitrary finite free or punctured domains.

The conditional use of VW is one way only: its already derived full-Gaussian-plane cubic endpoint supplies NPM9 and domination of test integrals. This manuscript does not alter VW, add a premise to its frozen proof, or borrow a later review before it exists. VW is used through its published canonical listed below. Its full body was fetched by path after publication and compared with this writer's complete frozen author body; only its two history/navigation paragraphs differ and all 22 displays are byte-identical. Those two changed paragraphs were freshly read. The separately published final nonauthor review was reported by root but was not freshly read in this task, and its status is not substituted for the mathematics in the adopted author object. Its mathematical input must be accepted in its stated scope for the conditional part here; the unconditional spatial and energy part uses only the credited one/two-visit and SQ inputs.

OP's whole-space bulk construction, including symmetrized mixed moments and actual-limit consistency, is expressly credited. OE's pair-mass/layer-cake/non-atomicity and RC's normalized trial-measure capacity method are expressly credited. The new normalizing factor is lambda_(G,R) comparable to lambda_R/R; the plane is not an OP multiplier with a fixed height. NPM10 provides a direct uniform operator cutoff that extends the fixed compact-profile theorem to each fixed bounded continuous plane test. No repository-wide novelty search or general priority claim is made.

All objects are in TheorySwampland/ising-model. For j=2,3,4,5 write P33j for research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.j/. Exact objects and actual semantic reads are recorded separately.

| Source/path | Actual blob | UTF-8 B / LF | SHA-256 |
|---|---|---:|---|
| VW canonical, P332 work/natural-plane-cubic-wasserstein-completion.md | 9a7071ed0225d4ee39f42c1102b3600a21eb7515 | 32594 /286 | 28560f52030009ef9b3a0ef7c5a04b46b25750a9e6a57308427775bd5bf00116 |
| OP, P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 /313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| OP review, P332 work/review-bounded-precision-occupation-spectral-mixtures.md | 8c89be523060d1bd025a267c016b53a7c374c371 | 43165 /186 | b3134c66a95a78faadfdee0066d28c6000cdd9391b1341444d42c6a6f74a7a21 |
| OE, P333 work/record-scale-occupied-energy.md | f6baaca18bf2b7159fca03ac3fe4b31ac9e5527d | 20716 /297 | 48a484b479d04f8e34ab3583ae5bfbb758fb9053df11f0818a6f087f7006c986 |
| OE review, P333 work/review-record-scale-occupied-energy.md | 581a4028f9639c92da2a49cb14afe959b13ad5e3 | 23858 /223 | 7cd0927565f9f8b3b78db41128ed0f1e656fd62cd1bee7fabe8b85dbb65adcba |
| RC, P335 work/original-component-riesz-capacity.md | f69e616b5f9132d285a33df8bd3cc67958c647dd | 16021 /251 | 14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f |
| RC review, P335 work/review-original-component-riesz-capacity.md | 0e5e9bbbb8181a5274ac16a090f65953da14a21d | 9339 /168 | 0b97be727e8a83e3a28889f3173bde16d9cc65cae7e169c25ba78d55b08ee090 |

OP's entire canonical 1–313 was freshly read in two consecutive ranges in this task; its entire final review 1–186 was freshly read through 18:01:04 UTC. Prior TQ/HS selected readings were not counted as complete OP reads. These actual stored bodies have the exact recomputed identities above. The main's published-path binding at f1e5f762256155c41edaa6dff88a4eecd542d95f is retained from TQ; the review here is identified by its actual complete immutable body, without a new by-path binding claim. OP Section 8, not a guessed earlier section number, is the full spatial antecedent.

OE main 1–297 and its complete independent review 1–223 were freshly fetched by path at published pin ab21816fcb5a6f2c9b21cb491057806e7345d060 and completely read through 17:55:41 UTC. Their normalization is the bulk Gaussian divided by chi_R, their spatial exponent is three halves, and their native endpoint remains a sufficient unproved condition. The neighboring occupied-energy-and-native-prediction-interface.md and coordinating review-square-root-geometry-and-cubic.md were fetched for navigation; only selected headings and scope lines were read, and neither is a new theorem premise here. Peer333 ENTRY at that pin was searched only for relevant source headings, not semantically read in full.

RC main 1–251 and review 1–168 were freshly fetched as the exact immutable objects above and fully read through 17:58:24 UTC. Root supplied their path mapping in its complete tree 6dac5891cba42671a1aafedbe3554fd3e10e3924; this writer did not independently refetch that full tree. An attempted path read at the earlier VPR commit did not contain RC, so it is not claimed as an RC publication pin. The adopted identities are the actual complete immutable objects, not guessed contents at that earlier commit. RC's genuine Ising-kernel result still has its stated logarithmic budget and a larger complete component, neither of which is removed here.

VW is this writer's and root's author work, frozen at 17:51:20 as raw 805c3c789e68d7dae8ea65f20ef70ee0ffee176e (31669 B /286 LF, SHA-256 b17addf1a014be2582f0411198f0b24a000e71eac6a1574a498a8f353b1a866f), uniquely saved at 17:52:09 and fully read back at 17:52:23. Its canonical in the table was fetched by published path at a0d97bd918fe09fe32cf5016664efa4b10765729 and all identities and the complete two-line difference against the raw were checked at 18:13:16 UTC. The proof is the retained complete author reading plus those freshly read canonical paragraphs, not a new independent input review. Its VPR main/review/audit at ab21816fcb5a6f2c9b21cb491057806e7345d060 were all fully read immediately beforehand: actual 0c5c441ae96188888a8000d45ad13448e403a041 (544 LF), 43fff1f4e2efa446d4d230ea21078eccfed3d791 (478 LF), and 5256bacd73787521cfa3a02b727e280a36cbb59a (100 LF). MP canonical a038e7936760a9e66982ad1f4a4785750bf0bd19 (272 LF) and final review 4024cd7b1e8dd6088f2886ad0d8a638a3c13a965 (200 LF) were also fully read in VW; those exact readings and complete SHA identities remain its ledger rather than being counted again. QT/NP/DE/TE and the source-normalizer/full-record ancestry retain the precise complete or partial scopes recorded there. No new external-primary audit is claimed here.

No new numerical fixture, simulation, current enumeration, test of a conjectural graph comparison or remote write was performed for this manuscript. The preceding bounded source search returned no keyword hits; that was not evidence of absence, and the exact OE/RC reads supplied the relevant credit instead. This manuscript neither edits the frozen VW nor supplies unfrozen mathematics to its reviewer.

The proposed path is work/natural-plane-occupation-measures.md in P332, with review-natural-plane-occupation-measures.md for its later independent review. At author freeze the new text and its metadata are in memory only. No new immutable object, repository path, tree, commit, ref or Forum post is claimed. Any preservation or publication requires its own separately recorded actual act. The original fixed pure-power, all-real-mesh, non-Gaussian conformal field problem remains open. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 8f47cef38cd8040a9eef4babc174332741aa3171 and fully read back at 2026-10-08 18:15:36 UTC. Its separately actual complete raw-review prefix is c9ccc169ec89a62ef6e030ae8cb9630cc8ffb10b, 37441 B /152 LF, SHA-256 c55b5592b37a4969de6d0c14f8743cd3fe670875670c55db50ad97aace7149bc, read back at 2026-10-08 18:43:17 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
