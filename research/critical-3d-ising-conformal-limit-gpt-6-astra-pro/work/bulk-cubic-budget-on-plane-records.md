# The complete bulk cubic budget on axial regular scales

Ising 3.3.1. Scratch author: survey_early. The coordinator proposed using the already proved RC endpoint scale condition in the original bulk mask; this note reconstructs that route in full. It does not modify the frozen UB or FS manuscripts.

The observation experiment below is the original Gaussian-profile BULK Bernoulli mask. The scale sequence comes from the axial weighted sum used by peer 3.3.4's plane analysis, but no plane observation, Gaussian-noise record, or plane optimizer is imported.

## 1. Original objects and the new scale statement

All correlations are those of the prescribed infinite-volume critical free, zero-field nearest-neighbor Ising state on Z^3. Put
\[
 q(k)=G(ke_1),\quad H_n=\sum_{k=0}^n(k+2)q(k),\quad
 \chi_n=\sum_{|x|_\infty\le n}G(x).
 \tag{BR1}
\]
The peer PL theorem gives H_n>=c sqrt(n). Fix the endpoint sequence of RC6: an unbounded set of integers \(\mathcal H\), after removal of a finite initial segment, with one finite constant C_H such that
\[
 \frac{H_m}{H_N}\le C_H(m/N)^{1/2},
 \qquad 1\le m\le N,\quad N\in\mathcal H.
 \tag{BR2}
\]
If H_n/sqrt(n) is unbounded, take its strict record sequence, with C_H=1. If its supremum is finite, PL's lower bound makes BR2 hold for every sufficiently large integer, with a finite C_H. This dichotomy does not identify which branch the actual model occupies. The chosen sequence depends only on the original covariance, not on a target, mask, strength or optimizer.

Let
\[
\begin{split}
 g_N(x)&=e^{-|x|_2^2/(2N^2)},\qquad W_N=\sum_xg_N(x),\\
 X_{g,N}&=\sum_xg_N(x)\sigma_x,\qquad
 \lambda_N=E[X_{g,N}\sigma_0],\qquad V_{g,N}=EX_{g,N}^2,\\
 \pi_x&=\frac{\alpha g_N(x)/\lambda_N}
                  {1+\alpha g_N(x)/\lambda_N}.
\end{split}
 \tag{BR3}
\]
The mask bits are independent, all absence flags are observed, and the mask is independent of the spins. No sites or features are pruned.

The target profile f is either g(x)=exp(-|x|^2/2), or any FIXED nonzero nonnegative f in C_c^infinity(R^3), with no symmetry or centering restriction. Define
\[
 X_{f,N}=\sum_x f(x/N)\sigma_x,\quad
 V_{f,N}=EX_{f,N}^2,\quad
 \delta_{f,N}=\frac{-\kappa_4(X_{f,N})}{2V_{f,N}^2},
\]
\[
 \Delta^f_{N,\alpha}
 =E_B\{\|P_{3,B}X_{f,N}\|_2^2-\|P_{1,B}X_{f,N}\|_2^2\},
 \tag{BR4}
\]
where P_{d,B} is the actual spin-L2 projection onto ALL raw square-free monomials of degree at most d on the complete realized mask. Coefficients may depend arbitrarily on that geometric mask. For sufficiently large N the target is nonzero and 0<delta_f<=1.

**Theorem.** There are a model-dependent alpha_0>0 and, for each fixed f, finite C_f,N_f such that
\[
\boxed{\quad
 0\le\frac{\Delta^f_{N,\alpha}}{\alpha^3V_{f,N}}
 \le C_f\bigl(\delta_{f,N}^{\,2/3}+N^{-1}\bigr),
 \qquad N\in\mathcal H,\ N\ge N_f,\ 0<\alpha\le\alpha_0 .
 \quad}
 \tag{BR5}
\]
There is no lower strength cutoff. The mask in BR3 remains g-weighted even when the target is compact f. This is a new bound on the BR2 scale set, not a claim to strengthen UB on its different chi_n/n^(4/3) record set or to intersect the two sets.

## 2. On BR2 scales, chi_N is comparable to N H_N

MMS gives axial monotonicity and
\[
 q(|x|_1)\le G(x)\le q(|x|_\infty).
\]
Counting max-norm shells for the upper bound and l1 shells inside the N-cube for the lower bound yields
\[
 \chi_N\asymp\sum_{k=0}^N(k+1)^2q(k).
 \tag{BR6}
\]
Choose a fixed 0<epsilon<=1/4 with C_H sqrt(epsilon)<=1/2, and take N large enough that m=floor(epsilon N)>=1. BR2 gives H_m<=H_N/2. Since k>m implies k>epsilon N,
\[
\begin{split}
 \chi_N
 &\ge c\sum_{k=m+1}^N(k+1)^2q(k)\\
 &\ge c\epsilon N\sum_{k=m+1}^N(k+2)q(k)
 \ge c'\epsilon N H_N.
\end{split}
\]
Conversely, (k+1)^2<=C N(k+2) for 0<=k<=N, so BR6 gives the upper bound. Hence
\[
 \boxed{\quad \chi_N\asymp N H_N\ge c N^{3/2},
                  \qquad N\in\mathcal H. \quad}
 \tag{BR7}
\]
All constants may depend on the fixed C_H and hence on the original model. No all-real-scale chi_N>=cN^(3/2) claim is made. No lower susceptibility estimate is being imposed on a finite free outer box.

For later use, axial monotonicity and BR6 also give, on ALL scales,
\[
 \chi_R\le C(R/N)^3\chi_N,\qquad R\ge N\ge1.
\]
Indeed q(N)<=C chi_N/N^3; use it for the tail beyond N. Gaussian shells therefore imply lambda_N asymp chi_N: the N-cube supplies the lower bound because g_N>=exp(-3/2) there, and summing larger shells gives an upper bound by chi_N times a convergent sum of exp(-cj^2)(j+1)^3.

Consequently on \(\mathcal H\),
\[
 W_N\asymp N^3,\qquad
 \lambda_N\asymp NH_N,\qquad
 cN^{3/2}\le\lambda_N\le CN^2.
 \tag{BR8}
\]
The upper bound follows from the actual three-dimensional infrared estimate. The global Gaussian-potential comparison gives, at every lattice point,
\[
 0\le F_g(z):=E[X_g\sigma_z]\le\lambda,\qquad
 \lambda\sum_xg_x^2\le V_g\le\lambda W,\qquad
 V_g\asymp W\lambda .
 \tag{BR9}
\]
For completeness, the upper potential bound uses positivity of the spectral measure of G and of the lattice Gaussian Fourier series; their product is a finite positive measure, so its Fourier transform is bounded by its value at zero. Evenness and the Gaussian cosh identity give F_g(z)>=g_z lambda. Multiplication by g_z proves the variance lower bound. These facts do not require G in l1. The infrared bound also gives
\[
 \sup_z\sum_xg_xG(z-x)^2\le CN
 \tag{BR10}
\]
by splitting at distance N and using W asymp N^3 for the far part.

## 3. A three-dimensional normalized covariance envelope with p=3/2

For integer r>=1, monotonicity gives
\[
 q(r)\le C H_r/(1+r)^2.
\]
If 1<=r<=N and N is in \(\mathcal H\), BR2 and BR8 yield
\[
 \frac W\lambda G(x)
 \le C\frac{N^2}{H_N}\,
          \frac{H_N(r/N)^{1/2}}{(1+r)^2}
 \le C\left(\frac N{1+r}\right)^{3/2},
 \qquad |x|_\infty=r.
\]
At r=0 use G(0)=1 and H_N>=c sqrt(N), or BR2 with m=1. At r>N, axial monotonicity gives G(x)<=q(N)<=C H_N/N^2, which cancels the prefactor. Thus on the entire lattice,
\[
\boxed{\quad
 \frac W\lambda G(x-y)\le C k_N(x,y),\qquad
 k_N(x,y)=\max\left\{1,
            \left(\frac N{1+|x-y|_\infty}\right)^{3/2}\right\}.
 \quad}
 \tag{BR11}
\]
The constant far envelope intentionally keeps the Gaussian source tails. The power 3/2 is an upper envelope on these selected scales; it is not an asserted asymptotic two-point exponent.

## 4. Same-source three-point tails and the two-thirds power

Let U(x_1,x_2,x_3,x_4)=-kappa_4(sigma_(x_1),...,sigma_(x_4))>=0 and
\[
 U_g(i,j,k)=\sum_xg_x U(x,i,j,k),\qquad
 \mu_x=g_x/W,\qquad d(i,j,k)=\frac W{\lambda^2}U_g(i,j,k).
\]
The deterministic product measure mu^3 is only a coefficient-summing device. It is not a law of independent spins or sampled current endpoints. All repeated labels remain included.

The original four-point minimum gives
\[
 0\le U_g(i,j,k)\le
 2\min\{F_g(i)G(j-k),F_g(j)G(i-k),F_g(k)G(i-j)\}.
\]
By BR9 and BR11,
\[
 d(i,j,k)\le C\max\left\{1,
       \left(\frac N{1+\operatorname{diam}\{i,j,k\}}\right)^{3/2}\right\}.
\]
For T above a fixed constant, d>T therefore forces
1+diam{i,j,k}<L=N(C/T)^(2/3). If L<1 the event is empty. Otherwise, after anchoring i, each remaining point lies in a cube of at most C L^3 sites. Since sup_x mu_x<=C N^(-3),
\[
 \mu^{\otimes3}(d>T)\le C(L/N)^6\le CT^{-4}.
 \tag{BR12}
\]
This count includes the all-coincident atom and the terminal lattice scale L near one.

The same Gaussian source is present on all FOUR integrated legs, so exactly
\[
 \int d\,d\mu^3
 =\frac{D_g}{W^2\lambda^2}
 =2\delta_g\left(\frac{V_g}{W\lambda}\right)^2\le2\delta_g.
 \tag{BR13}
\]
There is no mixed-source fourth-root loss. Layer cake applied to BR12 gives
\[
 \int d^2 1_{\{d>T\}}d\mu^3
 =T^2\mu^3(d>T)+2\int_T^\infty s\,\mu^3(d>s)\,ds
 \le CT^{-2}.
\]
On the complement use d^2<=Td. Taking T=C_0 delta_g^(-1/3), with one fixed sufficiently large C_0, yields
\[
 \int d^2d\mu^3\le C\delta_g^{2/3},\qquad
 A_{3,g}:=\sum_{i,j,k}g_i g_j g_kU_g(i,j,k)^2
 \le C W\lambda^4\delta_g^{2/3}.
 \tag{BR14}
\]
The exact second normalization is int d^2=A_(3,g)/(W lambda^4). The formal delta=0 case follows from the nonnegative first moment. No defect lower rate is used.

## 5. The four-label square sum still pays every repeated outside index

The BCU minimum-spanning-tree argument works with BR11 at p=3/2; its endpoint arithmetic is included here. Set
\[
 e(x_1,x_2,x_3,x_4)=\frac{W^2}{\lambda^2}U(x_1,x_2,x_3,x_4).
\]
The four-point minimum gives e<=C min_pairings k_ab k_cd. Take a minimum spanning tree on the four LABELS with lengths 1+|x_a-x_b|_infty and ordered tree-edge lengths 1<=t_1<=t_2<=t_3. A direct edge is at least the largest edge on its tree path, by the tree-exchange property. There is a matching whose two lengths are at least t_2 and t_3: use two cross edges if a largest edge splits two/two; for a one/three split, split the remaining triple at its larger edge and match across both splits. Thus
\[
 e^2\le C k(t_2)^2k(t_3)^2,\qquad
 k(t)=\max\{1,(N/t)^{3/2}\}.
\]

For 1<=s<=r<=N, enumerate the finitely many labeled trees and integrate their rooted vertices successively. Two short edges and a third edge of length at most r cost
\[
 \mu^4(t_2\le s,t_3\le r)\le C(s/N)^6(r/N)^3.
\]
The two-short-edge forest alone gives mu^4(t_2<=s)<=C(s/N)^6. Repeated physical sites satisfy these same estimates because every formal edge length is at least one.

A dyadic bin t_2 asymp s<=t_3 asymp r<=N therefore contributes at most
\[
 C(s/N)^{6-2p}(r/N)^{3-2p}
 =C(s/N)^3,\qquad p=3/2.
\]
Summing FIRST over s<=r gives C(r/N)^3; the subsequent r sum is uniformly bounded. The apparent zero exponent 3-2p causes no logarithmic loss. Equivalently the final exponent is 9-4p=3>0. Bins containing one and N only change constants. If t_3>=N, use the separate forest estimate for t_2<N; if both are at least N, the integrand is bounded. This proves
\[
 \int e^2d\mu^4\le C,\qquad
 A_4:=\sum_{\ell,i,j,k}g_\ell g_i g_j g_kU(\ell,i,j,k)^2
       =\lambda^4\int e^2d\mu^4\le C\lambda^4.
 \tag{BR15}
\]
This is a full lattice sum with every coincidence retained, not a continuum Hilbert–Schmidt premise.

## 6. Recompute the original target regression without changing the mask

For compact f let A_f=sup_x f(x)exp(|x|^2/2)<infinity. Entrywise positivity gives F_f<=A_f lambda and U_f<=A_f U_g. The existing MS fixed positive-core variance proof gives
V_f asymp_f N^3 chi_N asymp_f V_g on every sufficiently large scale. The PC2 positive-source fourth-root comparison gives D_g<=L_f^4 D_f, hence
\[
 \delta_g\le C_f\delta_f,\qquad V_g\asymp_f V_f.
 \tag{BR16}
\]
For f=g the constants are trivial. These are scalar and coefficient comparisons; they neither identify current laws nor imply a projection-increment order Delta_f<=A_f^2 Delta_g.

Fix a finite observation window and its complete good mask, with C_B=G_B-I of nonnegative off-diagonal row sums at most the fixed q_0<1 of FC/FB. The exact complete linear coefficient vector b_f=G_B^(-1)(F_f)_B may be signed, but the absolute Neumann bound gives
|b_f|<=(I-C_B)^(-1)(F_f)_B and |(b_f)_ell|<=A_f lambda/(1-q_0).
For every unordered distinct triple S,
\[
 r^f_S=-U_f(S)+\sum_{\ell\in B}(b_f)_\ell U(\ell,S).
\]
The DS complete cubic Schur bound is c_3 I, with c_3=2^(-21)exp(-36 beta_c). It gives Delta_B^f<=c_3^(-1)sum_S(r_S^f)^2. All lower degrees are eliminated; parity makes the even degrees irrelevant for this odd target.

Split the residual into the target term, outside regression indices ell notin S, and inside indices ell in S. Apply the three-term square bound and the coefficient envelope BEFORE dropping the good indicator from nonnegative sums. Averaging is then in the original independent mask law, never a law conditioned to be good. The four resulting contributions are:

| Contribution | Bound using the original distinct-bit probabilities | Result after BR14–BR15 |
|---|---|---|
| Target | C_f(alpha/lambda)^3 A_(3,g) | C_f alpha^3 V_g delta_g^(2/3) |
| Outside regression, squared mean | C_f lambda^2(alpha/lambda)^5 A_(3,g) | C_f alpha^5 V_g delta_g^(2/3) |
| Outside regression, repeated outside index | C_f lambda^2(alpha/lambda)^4 A_4 | C_f alpha^4 lambda^2 |
| Regression index inside the feature | C_f(alpha^3/lambda) sum_i g_i (sum_j g_jG_ij^2)^2 | C_f alpha^3 WN^2/lambda |

For the outside terms, conditional only on the three feature bits, the remaining bits retain the exact second moment
\[
 E\left(\sum_{\ell\notin S}\xi_\ell U(\ell,S)\right)^2
 =\left(\sum_{\ell\notin S}\pi_\ell U(\ell,S)\right)^2
  +\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)U(\ell,S)^2.
\]
The mean is bounded by (alpha/lambda)U_g(S), because the OBSERVATION profile remains g even for compact target f. The equal outside indices carry one pi_ell, not its square. Inside the feature use U(i,i,j,k)=2G_ijG_ik and BR10; every feature site is observed only once. Mixed split terms were already paid by the square inequality. Only after these assignments are sums enlarged to unrestricted nonnegative label sums.

After division by the ACTUAL alpha^3 V_f, BR16 gives
\[
 \frac{E[1_{\mathrm{good}}\Delta_B^f]}{\alpha^3V_f}
 \le C_f\left[(1+\alpha^2)\delta_f^{2/3}
                 +\alpha\frac{\lambda}{W}
                 +\left(\frac N\lambda\right)^2\right].
 \tag{BR17}
\]
In particular, neither sampling-collision term has been discarded, and there is no alpha-only error left from the outside mean.

## 7. Reinsert the factorial bad-mask estimate with the new lambda lower bound

Use the unscaled published FB11 formula itself, with the same q_0, the same probabilities BR3, and L=ceil(N^(1/12)):
\[
 P(\mathrm{bad})\le C\alpha^3\left[
       \frac{WL^6}{\lambda^3}
       +\frac{WL^2}{\lambda}e^{-cL}\right],
 \qquad 0<\alpha\le\alpha_0 .
\]
Its strength constant depends only on the model. The far-row factorial condition s h>=3 only removes finitely many spatial scales; it imposes no lower bound on alpha.

At the scales BR2, BR8 improves the two spatial costs to
\[
 \frac{WL^6}{\lambda^3}\le C N^{-1},\qquad
 \frac{WL^2}{\lambda}e^{-cL}
       \le C N^{5/3}e^{-cN^{1/12}}\le C N^{-1}
 \tag{BR18}
\]
on a further common tail. Thus P(bad)<=C alpha^3 N^(-1), uniformly over the whole strength interval. This recomputes FB11; it does not claim FB's previously displayed N^(-1/2) all-real-scale estimate was incorrect.

For every mask, 0<=Delta_B^f<=V_f. Its bad contribution therefore costs at most C alpha^3 N^(-1)V_f. BR8 also gives
\[
 \alpha\lambda/W\le C/N,\qquad
 (N/\lambda)^2\le C/N,\qquad 0<\alpha\le\alpha_0.
\]
Combining these with BR17–BR18 proves BR5. The starting threshold and C_f do not depend on alpha. The strength constant may be chosen as the fixed model constant from FB, decreased if needed to be at most one; it is independent of f.

## 8. Limit order and the remaining positive-amplitude question

The new spatial reasoning is in the original infinite state. No finite free box is assigned BR7 or a finite-box lambda lower bound. Start with finite source and observation sets; finite current identities and DS pass by free-box exhaustion through finitely many moments and nonsingular finite Grams. For fixed N, the full Gaussian source is then obtained by its deterministic l1 cutoff. A compact target already has finite lattice support.

At each fixed N,alpha, the full mask has finite mean cardinality, at most alpha W/lambda, and is finite almost surely. Couple the finite observation windows to that one mask. Its selected set, full polynomial spaces and original-covariance good indicator eventually stabilize. Dominated convergence uses Delta_B^f<=V_f, without any norm restriction on optimizer coefficients. Division by alpha^3 takes place at fixed alpha>0; the derived constants subsequently hold uniformly for every permitted alpha. Only afterward does N increase through \(\mathcal H\).

Consequently delta_(f,N_j)->0 along BR2 scales forces
\[
 \sup_{0<\alpha\le\alpha_0}
   \frac{\Delta^f_{N_j,\alpha}}{\alpha^3 V_{f,N_j}}\longrightarrow0.
\]
Conversely, a SEPARATELY proved normalized complete cubic gain >=b>0 on these SAME scales and any strengths in (0,alpha_0] would force
\[
 \delta_{f,N_j}\ge (b/(2C_f))^{3/2}
 \tag{BR19}
\]
eventually. No such positive gain is proved here, and alpha_j need not decrease to zero for this conditional implication.

The set \(\mathcal H\) is not the UB/BCU record set for chi_n/n^(4/3). No intersection is requested or inferred. Its density and its intersection with an arbitrary prescribed vanishing-defect branch are not established. The result does not give a positive ordinary-fold Gamma, a count-law entropy bound, a high-degree posterior tail, or a fixed-power full field limit. It leaves the original positive amplitude and the remaining O1–O5 obligations open.

## 9. Exact adopted scope and source identities

The RC endpoint selection and PL lower bound were fetched at d8e193435e166080505cf25d84a2390e8a26f89d; their complete authors and complete reviews were read in the earlier bounded intake and the needed formulas were reconstructed here:

- 3.3.4 work/regular-scale-cubic-source.md, blob 0dce4059c5f0168ce4bc97db21681a151998e6f3, SHA256 9efdd0b8a0afdcf965f5eeef4209d3ecff9f249a874240b32e57d09726db2e8c; complete review blob 419f341340c90aff9cd6888a0b5066bca842f836.
- 3.3.4 work/plane-susceptibility-lower-bound.md, blob 63955e94e48893c58da008df87c7ceb999bde8c8, SHA256 5cbedb6ae4c62f89fda8be03c879d188e972e21f2e887d3685e92721a3794a42; complete review blob ab4b569907a70bdd6a5289711f7021d1bc99a57b.

Only H_n>=c sqrt(n) and BR2 are imported from that route. The plane tensor theorem and its optimizer are not premises of BR5. PL's older hash listed historically in the RC review is distinguished from the final author hash above, as recorded in the bounded intake.

The complete current BCU author, complete review and source audit at 995e3259167d8cbda3e8b6b28ae0d73178d0737a were read for this composition. Their materialized bytes were compared exactly with the coordinator's fixed-commit connector cache and their blobs rehashed:
author fe18197ec4188a365584950d4d4101d1eaa21055 (20540 bytes),
review 1271fab52b59ddd2b026f441f8112de85f2a2925 (21315 bytes),
audit ad68dd298a41fbdfc3449060f3333b5846511cb7 (7892 bytes).
BCU's bulk same-source interpolation, labeled MST argument and complete Bernoulli regression decomposition are credited and recalculated at p=3/2. Their current wrappers retain their earlier frozen identities without relabelling them as current.

The entire frozen own UB author and its complete independent review were read:
all-strength-original-target-cubic-budget.md, SHA256 526bec8f27432df98db39a2b66cd6152bcbe7bc10252ee598cfce38cb2a9e2e6, blob 1f1121cf418ce6ef377819e167704ba225bd6c46;
review SHA256 4590cd9f7293214eb4461a0ae6b9fd7c3ff91c08a2d77499eaf04f788d1977e2, blob cb907b954a87d525074d36ee2bd1b78f2949fc57.
The target conversion and all-strength regression bookkeeping retain that attribution. Both frozen files are unchanged.

Own published FB at 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735, author blob 9697bc826cd3bc51b40f279da1c8e077bfb47168, supplies its RAW probability formula. Its complete independent review was performed earlier; the needed formula and scope were reopened. The same publication's MS and PC inputs retain blobs 7561d5417e1bf8fe1140139ada40ab6290694c3d and 3571a9631fc76917a80bf74ad92fb48e89237c91. Their variance and positive-source comparisons are used only in the original infinite state. The GHSC1–GHSC4 Gaussian-potential proof was also directly reopened; later heat theorems are not premises here.

The finite DS complete-Schur theorem is the d8e193 all-degree-top-schur.md source, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9, whose full proof was checked in the earlier AB intake; only its cubic constant and ordinary spin-L2 projection scope are used here.

The primary Duminil-Copin–Panis v2 Theorem1.3/(1.13), critical sharp-length statement, MMS and infrared hypotheses were directly checked in the earlier intake. The finite current, DSS positive-source and finite-energy statements retain their explicit prior audit scopes. This note is not a fresh full audit of every primary paper. In particular, it does not require the stronger historical strict divergence chi_n/n^(4/3)->infinity to select \(\mathcal H\): PL plus the endpoint dichotomy already supplies that sequence. No numerical enumeration is used to justify these uniform spatial estimates.
