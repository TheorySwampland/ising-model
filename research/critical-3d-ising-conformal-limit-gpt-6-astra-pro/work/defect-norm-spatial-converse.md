# A fourth-defect source norm and a spatially calibrated posterior converse

Research date: 2026-10-05. Starting main: `b9a75365ae77287a53977d72a1fbeafa332e4fd5`. Original obligation investigated: O3, with a subsidiary clarification of the normalization premise. The predecessor remains read-only. All five complete original obligations remain open.

The new finite deduction is a Holder inequality for the four-linear negative fourth cumulant on nonnegative sources. Its diagonal fourth root, evaluated at the absolute value of a signed source, is a genuine norm. Translation and finite covers then compare the normalized fourth defects of ANY two fixed nonzero nonnegative compact source shapes, uniformly in lattice scale. A single positive test detects Gaussianity of a stationary Ising field tangent; no independent choice of a larger low-defect envelope is necessary.

The spatial part joins this source result to the previously established selected-susceptibility mechanism and the pending [all-strength posterior theorem](all-strength-gaussian-posterior.md). An explicit inner-scale growth condition with exponent a>3/2 makes the actual normalized covariance kernels relatively compact in strong L2, including all diagonal cells. This is proved directly from lattice bounds and does not assume a unique covariance tangent. Consequently, on any sequence satisfying that condition, a vanishing fourth defect for ONE fixed positive test forces the entire microscopic nonlinear prediction advantage of every fixed smooth source to vanish, uniformly on bounded observation-strength intervals. Positive full-record excess is thus a valid non-Gaussian converse ON THIS SPATIALLY CONTROLLED CLASS. It is not such a converse on arbitrary Ising graphs or arbitrary critical sequences.

The strict growth hypothesis, an independent positive response, the original fixed-power limit, and special conformal covariance are not proved here. The known selector supplies the spatially controlled scales only if the upper susceptibility growth exponent is strictly larger than 3/2. No novelty priority is asserted for norm arguments, scale selection, or Gaussian characterization; the precise source/project dependencies are in [the source record](../input/sources/defect-norm-spatial-converse.json).

## 1. Four-linear Holder inequality from a fixed-pair Hessian

First take any finite zero-field pair-ferromagnetic Ising law with finite nonnegative couplings. Hidden vertices remain in the measure. For finitely supported real vectors write M_u=sum_i u_i sigma_i and

\[
 Q(u,v,w,z)=-\kappa_4(M_u,M_v,M_w,M_z),\qquad D(u)=Q(u,u,u,u).
 \tag{1}
\]

Lebowitz's inequality gives Q>=0 when all four vectors are nonnegative. The second input is DSS Corollary 1.3 (1.4): for each fixed spin pair i,j, the analytic function h -> Cov_h(sigma_i,sigma_j) has a maximum at h=0 over ALL real field directions. Its Hessian at zero is kappa4(sigma_i,sigma_j,sigma_k,sigma_l). Thus the matrix with its negative entries is PSD. This is the earlier [field-curvature deduction](field-curvature-and-pinning-budget.md), reconstructed rather than inferred from entrywise signs. Positive combinations imply that for fixed w,z>=0 the symmetric bilinear form Q(.,.,w,z) is PSD on arbitrary signed vectors. Hence

\[
 |Q(u,v,w,z)|^2\le Q(u,u,w,z)Q(v,v,w,z),\qquad w,z\ge0.
 \tag{2}
\]

This does NOT assert PSD of the four-index tensor flattened on arbitrary pair coefficients.

**Theorem 1.** For four nonnegative sources u_1,...,u_4,

\[
 \boxed{0\le Q(u_1,u_2,u_3,u_4)
       \le\prod_{j=1}^4D(u_j)^{1/4}.}
 \tag{3}
\]

Here is the full positive-form argument, including vanishing endpoints. For a,b>=0 put t_k=Q(a^(4-k),b^k), where this notation lists the four arguments rather than multiplying sources. Equation (2) gives t_k^2<=t_(k-1)t_(k+1) for k=1,2,3. All t_k are nonnegative. In particular,

`t_2^2 <= t_1 t_3 <= sqrt(t_0 t_2) sqrt(t_2 t_4)`.

If t_2>0, cancellation gives t_2^2<=t_0 t_4; if t_2=0 the assertion is immediate. The bounds on t_1 and t_3 then give t_k<=t_0^((4-k)/4)t_4^(k/4), including zero t_0 or t_4. Apply (2) first to u_1,u_2 with u_3,u_4 fixed, and then to u_3,u_4 with u_1,u_1 and u_2,u_2 fixed. The resulting four diagonal-pair terms Q(u_i,u_i,u_j,u_j) are bounded by sqrt(D(u_i)D(u_j)). Taking the fourth root proves (3).

Multilinearity and (3) imply the positive-source Minkowski inequality

\[
 D(u+v)^{1/4}\le D(u)^{1/4}+D(v)^{1/4},\qquad u,v\ge0.
 \tag{4}
\]

Indeed expand D(u+v) into its five mixed terms and use the just-proved t_k bounds; their sum is at most (D(u)^(1/4)+D(v)^(1/4))^4. Q's nonnegative entries make D monotone on the positive cone. Consequently

\[
 \boxed{\|v\|_{\mathrm{def}}:=D(|v|)^{1/4}}
 \tag{5}
\]

is an absolute norm on the finitely supported real source vectors. Triangle follows from |u+v|<=|u|+|v| and (4). Homogeneity is exact. Positive definiteness follows by retaining the coincident-label terms: Q(e_i,e_i,e_i,e_i)=2, so D(|v|)>=2 sum_i |v_i|^4. A useful signed mixed version is |Q(v_1,v_2,v_3,v_4)|<=product_j ||v_j||_def, by taking absolute values before contraction.

The absolute value in (5) cannot be dropped. On one edge with tanh K=1/2 and v=(1,-1), one has D(v)=-1, while D(|v|)=15. This exact pair-Ising guard distinguishes an unconditional source norm from a claim that every signed linear source has a negative fourth cumulant.

At fixed finite supports, (1)--(5) pass by free-box exhaustion to the specified infinite critical free state. No covariance inverse, posterior, scaling exponent, or disputed CJN coupling monotonicity occurs.

## 2. Fixed-shape fourth defects are comparable at every large lattice scale

This section uses translation invariance of the original zero-field state, but not criticality, a covariance power law, or a limit theorem. Let f,g be fixed nonzero nonnegative continuous compactly supported functions with positive plateaux on open cubes. Smooth compact positive tests are included. Put

\[
 w_{N,f}(x)=f(x/N),\quad V_N(f)=E M_{w_{N,f}}^2,\quad
 \delta_N(f)=D(w_{N,f})/[2V_N(f)^2].
 \tag{6}
\]

For all sufficiently large N there are constants 0<c_(f,g)<=C_(f,g)<infinity, depending on the fixed shapes but not N or the couplings of the stationary state, such that

\[
 \boxed{c_{f,g}\delta_N(f)\le\delta_N(g)
                      \le C_{f,g}\delta_N(f).}
 \tag{7}
\]

To prove this, choose a closed cube on which f>=a_f>0. A bounded number J of translates of an inner lattice cube of side proportional to N covers the lattice support of g(x/N). Integer translation vectors may depend on N, and their number and covering constants do not. Equivalently, for suitable lattice translations tau_(z_j,N),

\[
 0\le w_{N,g}\le A\sum_{j=1}^J\tau_{z_{j,N}}w_{N,f},
 \qquad A=\|g\|_\infty/a_f.
 \tag{8}
\]

A finite cover of a fixed compact box by a smaller open cube, with a positive overlap margin, proves this after rounding; it does not require an exactly periodic smooth source. Monotonicity, (4), and exact translation invariance give D(w_(N,g))^(1/4)<=AJ D(w_(N,f))^(1/4). Reversing f,g gives the other inequality. The same covering argument applied to the L2 norm of M_w, using G>=0, gives uniform two-sided comparison of V_N(f) and V_N(g). Combining those two comparisons proves (7). This uses the norm in one fixed INFINITE state; it does not translate a free finite box and silently keep its boundary.

**Single-test consequence.** Vanishing of delta_N for any one such f, along any chosen sequence, is equivalent to its vanishing for every fixed nonzero nonnegative compact shape. In particular it supplies the vanishing positive ENVELOPE defect needed in the posterior theorem, however large the fixed observation region is. The constants may depend on that region; no uniform statement over regions escaping to infinity is inferred.

Under a convergent field-law subsequence with the usual Ising moment convergence, one zero limiting fourth cumulant on a nonzero positive compact test forces the limiting field to be Gaussian. If the test has positive limiting variance, (7) makes every positive compact fourth defect vanish. If its limiting variance is zero, the same covering comparison makes every compact-test variance vanish, giving the zero Gaussian field directly. Equivalently the unnormalized D comparison preceding (7) transfers the zero limiting fourth cumulant before division by variance. The finite Wick hierarchy (Aizenman Proposition 7.2) then makes every higher Wick defect vanish. For signed compact tests use a positive compact envelope before applying that hierarchy. Moment determinacy of the resulting Gaussian marginals and Cramer--Wold give joint Gaussianity. Schwartz tests follow by the established covariance-seminorm approximation, or by continuity of the random tempered distribution after compact approximation. Conversely, if the tangent is non-Gaussian, EVERY nonzero nonnegative compact smooth test has strictly negative limiting fourth cumulant. This is an Ising/translation statement, not a statement about arbitrary stationary non-Gaussian fields.

## 3. A native spatial condition that supplies strong Hilbert--Schmidt compactness

Return to the critical nearest-neighbour FREE state on Z^3. Let G(z)=E sigma_0 sigma_z, chi_N=sum_(|z|_infinity<=N)G(z), and X_N(f)=M_(w_N,f)/sqrt(N^3 chi_N). Consider an unbounded sequence of integers N for which, for some fixed a in (3/2,2) and K_0<infinity,

\[
 \boxed{\chi_r/\chi_N\le K_0(r/N)^a
        \quad\text{for every integer }1\le r\le N.}
 \tag{9}
\]

This is a condition on ALL inner lattice scales, not merely chi_N>=cN^a at the terminal scale. The lattice inputs are MMS, positive axial transfer spectra, and ADC Theorem 5.6's d>2 sliding-scale susceptibility estimate. Fixed-radius outer bounds chi_(RN)<=K_R chi_N then hold without additional hypotheses. The old [selected-scale note](selected-bubble-source-scales.md) already used (9) to bound the overlap norm; its selector and threshold are credited below. The stronger spatial conclusion needed here is derived explicitly.

On any fixed bounded cube E define the step covariance kernel, with its diagonal cells retained,

\[
 k_N(x,y)=\frac{N^3}{\chi_N}
              G(\lfloor Nx\rfloor-\lfloor Ny\rfloor),\qquad x,y\in E.
 \tag{10}
\]

**Theorem 2.** The kernels (10) are relatively compact in strong L2(E x E). Every sequence satisfying (9) has a subsequence converging strongly there, and the same can be arranged on every fixed cube by diagonal extraction. Every limit has an ordinary locally square-integrable density, with no covariance contact mass. No unique limit is asserted.

Here are the short-distance and continuity arguments, so no rotation or high-order analytic continuation theorem is needed. Set q(r)=G(r e_1), nonincreasing by MMS. Averaging q(|z|_1)<=G(z) on a smaller cube gives q(r)<=C chi_r/r^3. Combining this with (9), G(z)<=q(|z|_infinity), and chi_N>=N^a/K_0 gives, including z=0,

\[
 \frac{N^3}{\chi_N}G(z)
 \le C K_0\left(\frac{1+|z|_\infty}{N}\right)^{a-3}
 \quad (|z|_\infty\le N).
 \tag{11}
\]

At larger but bounded rescaled distances use the fixed-factor outer comparison. Elementary cell geometry therefore gives an integrable squared majorant for (10), and more explicitly

\[
 \boxed{\sup_N\int_{E^2\cap\{|x-y|<\varepsilon\}}
                      |k_N(x,y)|^2\,dx\,dy
          \le C_{E,a,K_0}\varepsilon^{2a-3}}
 \quad (0<\varepsilon<\varepsilon_E).
 \tag{12}
\]

Constants can absorb finitely many initial N. For pairs within the same or adjacent cells, (11) bounds k_N by C(|x-y|+N^(-1))^(a-3), which is at most C|x-y|^(a-3). Thus (12) includes the actual diagonal contribution, whose full-cell integral is O_E(N^3/chi_N^2)<=C N^(3-2a). It has not been removed by redefining the kernel.

Off the diagonal, normalized kernels are equicontinuous after interpolation. For reference the additive lattice gradient bound reconstructed in Section 3 of [the tangent note](axial-cone-tangent-rotation.md) is

\[
 |G(z+e_i)-G(z)|\le\frac{16}{m}q(\lfloor m/4\rfloor),
 \qquad m=|z|_\infty\ge2.
 \tag{13}
\]

Only its elementary proof is reused. If the maximal coordinate is n, the transverse test (delta_0+delta_(z_perp))/sqrt(2) has positive axial Laplace transform q(j)+G(j,z_perp). The bound exp(-js)(1-exp(-s))<=(2/j)exp(-floor(j/2)s), together with MMS monotonicity of both summands, gives 0<=G(j,z_perp)-G(j+1,z_perp)<=(4/j)q(floor(j/2)). The two diagonal reflections comparing z-e_1, z+e_i, and z+e_1 give (13). At coordinate ties use either maximal coordinate and the same inequalities. Constants at the finitely many small radii can be enlarged. This argument uses the published positive transfer representation and MMS, not a relative-gradient formula or the claimed full rotation theorem. ADC Proposition 5.3 states the representation below criticality; derive this inequality there and then let beta increase to beta_c. For the free state this passage is justified directly: G_beta^f=sup_Lambda G_(Lambda,beta)^f, so sup_(beta<beta_c)G_beta^f=sup_Lambda sup_(beta<beta_c)G_(Lambda,beta)^f=G_(beta_c)^f by finite-volume analyticity and GKS. The inequality has no diverging beta-dependent constant. The finite transverse test has total spectral mass q(0)+G(0,z_perp)<=2. No uniformly bounded pointwise Fourier density or disputed endpoint appendix estimate is imported.

At distances at least epsilon N, (13) gives a uniform Lipschitz bound for multilinear interpolants of N^3G/chi_N. Arzela--Ascoli gives locally uniform subsequential convergence off zero. Its cellwise version converges uniformly away from the diagonal. Combining it with (12) proves strong L2 compactness. Covariance positivity passes on smears. Likewise the L1 short-distance mass is O(epsilon^a); hence no delta contact remains and the exact susceptibility normalization identifies integral_([-1,1]^3) C(z) dz=1 for a displacement-kernel limit. Boundary cells cause no problem by off-origin uniform convergence and the short-distance bound. This also makes the limit nonzero.

## 4. A calibrated converse for complete microscopic prediction

Fix a nonzero nonnegative compact smooth test f_0. For any other fixed real compact smooth test g, observe all spins in D_N, where D is a fixed cube containing the source support with a margin. Use the original normalized target X_N(g), and Gaussian observations Y_i=sqrt(alpha/chi_N) sigma_i+Z_i. Write

\[
 \mathcal N_N^{\rm G}(g,\alpha)
  =E\left|E[X_N(g)\mid Y]
       -\sqrt{\alpha/\chi_N}\,c_N^{\mathsf T}
          [I+(\alpha/\chi_N)G_{D_N}]^{-1}Y\right|^2,
 \quad c_{N,i}=E[X_N(g)\sigma_i].
 \tag{14}
\]

This is complete nonlinear prediction minus its ordinary best linear predictor. There is no changed source, degree cutoff, selected output event or missing mask weight.

**Theorem 3.** Along every sequence satisfying (9),

\[
 \boxed{\delta_N(f_0)\to0
       \quad\Longrightarrow\quad
       \sup_{0\le\alpha\le T}\mathcal N_N^{\rm G}(g,\alpha)\to0
       \quad\text{for every fixed }T<\infty.}
 \tag{15}
\]

The same implication holds for independent BSC observations with squared reliability alpha/chi_N and independent exact erasures with that probability, using each experiment's own best FIXED-COEFFICIENT linear predictor. It does not change the erasure benchmark to arbitrary mask-dependent coefficients.

To prove (15) at a fixed positive alpha, take an arbitrary subsequence. Theorem 2 extracts a further subsequence with the full strong L2 covariance premise on a sufficiently large enclosing cube. Equation (7) supplies a vanishing fourth defect for a fixed positive smooth envelope that is at least one on D and every source support. Its normalized variance is bounded by the fixed-factor susceptibility comparison (and is nonzero by a plateau lower bound), so its normalized fourth cumulant tends to zero. The [all-strength posterior proof](all-strength-gaussian-posterior.md), Sections 4--6, now applies and proves that (14) tends to zero on that further subsequence. No common covariance limit across different further subsequences is needed. The subsequence criterion for a nonnegative scalar sequence proves fixed-alpha convergence along the entire original sequence satisfying (9).

For clarity, the inherited all-strength theorem is a mathematical dependency, not an independent new result of this note. Its proof was read in full: the finite positive Renyi and marked W^(1,p) estimates use both covariance norms; strong L2 kernels and the Ising Wick hierarchy give the small-strength all-degree anchor; bounded holomorphic OU continuation and uniform gradient continuity remove the strength cutoff; positivity of the limiting density and source-marked integrability control the inverse likelihood. None of these steps is replaced by covariance weak convergence or a generic entropy argument here.

Uniformity on [0,T] follows from a direct finite Lipschitz bound. Gaussian-channel differentiation gives d I_U(s)/ds=sum_i E Cov(U,sigma_i|Y_s)^2. For U=X_N(g), DSS and the positive |g| envelope bound each covariance in absolute value by F_i=sum_x |g(x/N)|G(x,i)/sqrt(N^3 chi_N). Source counting and outer comparison give sum_i F_i^2<=C_g chi_N. Therefore the complete explained variance is uniformly Lipschitz in alpha. Its optimal linear part has derivative at most ||c_N||^2/chi_N<=C_g, by differentiating its positive resolvent. Their difference is equi-Lipschitz, and equals zero at alpha=0. Finite grids in [0,T] prove (15).

For erasure/BSC, [native channel universality](native-channel-universality.md) supplies the uniform O_T(N^(-1/3)) complete-risk comparison with Gaussian observations on this actual lattice. The respective linear risks differ by O_T(chi_N^(-1)): the BSC/erasure risk is L(q/(1-q)), the Gaussian risk is L(q), where q=alpha/chi_N and L(s)=s c_N^T(I+sG)^(-1)c_N has derivative at most ||c_N||^2<=C_g chi_N. This proves the other two implications. These comparisons use the SINGLE pair-Ising field with independent coordinate channels, never replica-overlap or adaptive observations.

**Useful contrapositive.** On such a spatially controlled sequence, if for some fixed g and T one has liminf_N sup_(alpha<=T) N_N(g,alpha)>0, then liminf_N delta_N(f_0)>0. Otherwise a further sequence with delta_N(f_0)->0 would contradict (15). The same holds for a fixed alpha with a positive excess. Every field-law tangent along that sequence is consequently non-Gaussian, and (7) supplies a strictly negative fourth cumulant for every fixed positive compact test. If only limsup excess is positive, first choose the corresponding subsequence; the conclusion is subsequential. No lower bound on the physical excess is supplied by this theorem.

One may equivalently phrase the contrapositive as an existential modulus: for any fixed epsilon>0 there are d_epsilon>0 and N_epsilon, with the other budgets and shapes fixed, so that on admissible N>=N_epsilon an excess sup_(alpha<=T)>=epsilon forces delta_N(f_0)>=d_epsilon. No explicit rate or numerical value for d_epsilon follows from the compactness/OU argument.

## 5. Availability of the spatial class and its sharp missing endpoint

The selector in [selected-bubble-source-scales.md](selected-bubble-source-scales.md), Section 4, is inherited, not claimed new. Its short proof clarifies the remaining premise. Define rho=limsup_n log(chi_n)/log n. If rho>3/2, choose 3/2<a<rho and b>2. There are T_j->infinity for which chi_(T_j)/T_j^a is arbitrarily large. Maximize over ALL positive integers n the function

\[
 \frac{\chi_n}{n^a+T_j^{a-b}n^b}.
 \tag{16}
\]

Infrared chi_n<=Cn^2 makes it tend to zero at infinity, so a maximizer N_j exists; choosing the reference values large enough makes N_j->infinity. Writing s=(N_j/T_j)^(b-a), maximality gives

\[
 \frac{\chi_r}{\chi_{N_j}}
 \le\frac{(r/N_j)^a+s(r/N_j)^b}{1+s}
 \le(r/N_j)^a\quad(r\le N_j).
 \tag{17}
\]

Thus (9) holds with K_0=1. This does not prove rho>3/2. The existing unconditional statement rho>=3/2 is not sufficient; the endpoint cannot be silently crossed. The spatially calibrated converse is therefore a genuine model-specific implication on an explicitly selectable branch, not unconditional non-Gaussianity or uniqueness.

The strict square-integrability threshold is real for the broader covariance argument. The positive-definite lattice covariance G_*(z)=(1+|z|_2^2)^(-3/4), a positive mixture of Gaussian kernels, has chi_N comparable to N^(3/2), while sum_(|z|<=N)G_*(z)^2 is comparable to log N. Thus the normalized HS square N^3 sum G_*^2/chi_N^2 diverges logarithmically. This is the predecessor's scalar endpoint calibration, not an Ising counterexample. It checks that replacing a>3/2 by a=3/2 in (12) is invalid. The connected tree-chain calibration separately explains why generic microscopic nonlinear excess without spatial compactness is not a Gaussianity criterion; (9) and Theorem 2 are precisely the added spatial protection here.

## 6. Verification and research verdict

The exact checker independently enumerates finite pair-Ising models, constructs the four-source tensors and their PSD slices, checks mixed log-convexity, four-source Holder and Minkowski expansion, source-norm homogeneity and diagonal lower bounds. It includes the signed-source failure, bounded lattice-cover counts, exact dyadic tail algebra and the two-power selector algebra. It does not numerically certify the critical susceptibility exponent, select an actual critical subsequence, or simulate a limiting posterior.

The main positive additions are source-shape comparability with a single-test Gaussianity criterion, strong spatial covariance compactness under a native all-inner-scale inequality, and the full-record non-Gaussian converse on that calibrated class. The limiting proof is written, with dependencies kept explicit; the pending all-strength result is restored separately rather than counted as new. No independent-agent, proof-assistant, full-history or literature-priority certification is claimed. The next original-target advance must prove the strict spatial regime where needed, obtain an independent constant-order response on it, or directly estimate native current meeting. More posterior constants, larger finite graphs or a vanished channel difference do not complete O3, O1/O2 or special conformal covariance.
