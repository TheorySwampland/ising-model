# One-spin GHS and a macroscopically separated fourth-defect certificate

Research date: 2026-10-04. Read starting main: `d5b6dd624e1318a198d956be065c033e3c2d8382`; preceding evidence restoration: `f82fd4d8cc4ee1bcf2a89e6e6d6727a51fce1110`. The original obligation is O3. The predecessor remains read-only. No original complete obligation is solved.

For each fixed nonzero nonnegative f in C_c^infty(R^3), this note obtains constants epsilon_f,c_f>0 such that the specified critical infinite free state satisfies, at every sufficiently large N,

\[
 \boxed{\delta_{N,f}^{\rm sep}(\lfloor\epsilon_f N\rfloor)
       \ge c_f\frac{N^3}{\chi_N^{7/2}}\ge c_f' N^{-4}.}       \tag{1}
\]

The original same-source denominator is retained. All six source distances are larger than a FIXED positive continuum distance after rescaling. On an unbounded sequence of source scales selected from established regular annuli, the stronger estimate

\[
 \boxed{\delta_{N,f}^{\rm sep}(\lfloor\epsilon_f N\rfloor)
       \ge c_f''\frac{\chi_N}{N^3}}                          \tag{2}
\]

holds. Both are decaying lower certificates, not a positive limiting fourth cumulant. This changes the separation quantifier in the preceding [magnetic-saturation note](magnetic-saturation-mesoscopic-defect.md), whose separation was only o(N); it does not amplify its magnitude to order one.

The finite ingredient is an elementary consequence of the classical GHS inequality, derived here by pinning one spin. No novelty of GHS, the pinning trick, or the two-point interpolation is claimed. The project contribution is the explicit macroscopic-mask estimate with its exact state, source weights, and scale quantifiers. Primary scopes and predecessor provenance are in [the source record](../input/sources/pinned-ghs-macroscopic-defect.json).

## 1. One pinned spin: an exact positive remainder

Let H be any finite free zero-field Ising graph with nonnegative finite pair couplings K_ij. Write G_ij=E sigma_i sigma_j and

\[
 U(x,a,b,c)=E\sigma_x\sigma_a\sigma_b\sigma_c
           -G_{xa}G_{bc}-G_{xb}G_{ac}-G_{xc}G_{ab}.
\]

For a marked site x let E_x^+ be expectation conditional on sigma_x=+1. Its probability is exactly 1/2. The spins other than x form an Ising model on the vertex-deleted graph, with the original couplings among surviving sites and site fields h_y=K_xy>=0. The mark itself is the constant +1. This conditional model is not the zero-field vertex-deleted model.

GHS asserts nonpositivity of all third spin cumulants in nonnegative fields. The formula and field hypothesis are [Lebowitz, GHS and other Inequalities, equation (1.8), printed page 88](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). For repetitions, kappa_3(sigma_a,sigma_a,sigma_b)=-2 E sigma_a Cov(sigma_a,sigma_b)<=0 by GKS/FKG. A cumulant containing the pinned constant is zero. Thus every labelled triple, including repetitions, is covered.

Zero-field spin flip gives E_x^+ O=E[(1+sigma_x)O]. Odd products acquire an extra sigma_x and even products are unchanged. Substituting these identities into the conditional third cumulant gives

\[
 \boxed{\kappa_{3,x}^+(\sigma_a,\sigma_b,\sigma_c)
       =U(x,a,b,c)+2G_{xa}G_{xb}G_{xc}\le0.}                 \tag{3}
\]

Consequently, for EACH anchor x among a quadruple,

\[
 \boxed{-U(x,a,b,c)\ge2G_{xa}G_{xb}G_{xc}.}                 \tag{4}
\]

This is a lower bound, in contrast with the usual tree-diagram upper bound. The four possible anchored stars may be maximized, not added. Already four coincident labels have -U=2 and four unit stars, disproving the sum without an allocation argument. No covariance-inverse cone assertion follows from (4).

For finite w>=0, w not identically zero, define

\[
 M=\sum_xw_x\sigma_x,\quad W=\sum_xw_x,\quad
 F_x=(Gw)_x,\quad V=E M^2=\sum_xw_xF_x,\quad
 D=3V^2-E M^4,\quad\delta=D/(2V^2).
\]

Multiply (3) by w_xw_aw_bw_c and sum. The exact decomposition is

\[
 \boxed{D=2\sum_xw_xF_x^3
          -\sum_xw_x\kappa_{3,x}^+(M,M,M).}                 \tag{5}
\]

The second term is nonnegative. Jensen with probability weights w_x/W gives

\[
 \boxed{D\ge2\sum_xw_xF_x^3\ge2V^3/W^2,\qquad
        \delta\ge V/W^2.}                                 \tag{6}
\]

For independent equal-weight spins, delta=1/n and V/W^2=1/n. Thus the coefficient one in this universal Ising bound is optimal. Equation (6) strengthens the restored 3/4 coefficient using the ADDITIONAL Ising GHS structure; it does not improve the general bounded Lee--Yang theorem as stated there. A prefactor improvement alone is not the macroscopic progress claimed in (1)--(2).

All statements pass to the critical infinite-volume free state by first fixing the finite marks or source support and exhausting genuine outer free boxes. Conditional probabilities cause no rare-event normalization issue: the pin event has probability 1/2 in every box and its limit. Only finitely many local spin moments enter. No fourth-cumulant monotonicity in couplings, no source-scale rate of volume convergence, and no CJN input is used.

## 2. Physical current meaning and source masks

The finite two-sourced-current identity is

\[
 -U(x_1,x_2,x_3,x_4)
 =2G_{12}G_{34}\,P^{12,34}(x_1\leftrightarrow x_3).
                                                               \tag{7}
\]

Connectivity is in the union of the two sourced current supports, with no added sourceless current. See [Aizenman, Theorem 5.4, equation (5.13)](https://arxiv.org/html/2112.04248). Repeated sources cancel modulo two, but marks remain. In the infinite free state P can be defined by the ratio in (7), the limit of the finite-box probabilities. In a disconnected finite graph the weighted term with zero denominator is zero.

For positive G_12 G_34, (4) anchored at x_1 gives the pointwise lower bound

\[
 P^{12,34}(x_1\leftrightarrow x_3)
 \ge G_{13}G_{14}/G_{34}.                                  \tag{8}
\]

This is not a geometric intersection estimate for augmented clusters. The three other anchor choices are separately valid. The ratio is necessarily at most one, by (3) and (7).

For the original nonnegative source w and integer r>=0 put

\[
 \delta_w^{\rm sep}(r)
 =\frac1{2V^2}\sum_{\min_{i<j}|x_i-x_j|_\infty>r}
            \prod_{i=1}^4w_{x_i}\,[-U(x_1,x_2,x_3,x_4)].    \tag{9}
\]

This is the joint probability of physical meeting AND separation when each endpoint pair is sampled from w_xw_yG_xy/V. It is not the probability conditional on separation. The meeting location is unrestricted.

Choose four nonnegative sources w_i<=w with disjoint supports whose mutual distances exceed r, and set F_i=Gw_i. Define the unnormalized mixed defect D_1234=-kappa_4(M_1,M_2,M_3,M_4). Then (4) gives

\[
 D_{1234}\ge 2\sum_xw_{1,x}F_2(x)F_3(x)F_4(x).              \tag{10}
\]

The 24 assignments of four distinct supports to four labels are disjoint. Permutation symmetry and the nonnegative kernel -U imply

\[
 \boxed{\delta_w^{\rm sep}(r)\ge\frac{12D_{1234}}{V^2}
       \ge\frac{24}{V^2}\sum_xw_{1,x}F_2(x)F_3(x)F_4(x).}   \tag{11}
\]

There is no four-to-one source normalization replacement. The sum on the right uses w_1 as its anchor distribution; it is not a sum of four stars for the same labelled tuple. This distinction is checked independently in the finite suite.

### A finite two-point-only, exterior-uniform certificate

There is also a directly evaluable finite version of (11). Let Lambda be an induced inner graph and B its attachment boundary: every edge from Lambda to an outer graph H must meet B. All sources lie in Lambda. Let G_Lambda^f be its free covariance and G_Lambda^w the covariance when all B spins are identified, with their common sign fair. Define V_Lambda^w=w^T G_Lambda^w w and F_i^f=G_Lambda^f w_i. Then every zero-field free exterior H satisfies

\[
 \boxed{\delta_{H,w}^{\rm sep}(r)\ge
 \frac{24\sum_x w_{1,x}F_2^f(x)F_3^f(x)F_4^f(x)}
      {(V_\Lambda^w)^2}.}                                  \tag{11a}
\]

Indeed G_H>=G_Lambda^f entrywise by GKS. For the upper second moment, add ferromagnetic bonds identifying B and send their couplings to infinity; GKS increases every even spin correlation. Once B is identified, summing the exterior spins leaves a factor independent of its common sign by zero-field spin flip, so the interior marginal is exactly the wired model on Lambda. Thus V_H<=V_Lambda^w. Substitute both comparisons into (11). This argument uses no monotonicity of a fourth cumulant. Parallel quotient edges are retained and quotient loops only contribute constants.

The denominator is an EVEN wired second moment, not the centered variance in the plus state. Formula (11a) needs neither an unknown infinite-volume normalizer nor a boundary error subtraction. It uses only two finite second-moment computations, not an FK/parity reliability expectation. At fixed Lambda it passes through free outer boxes to the specified infinite state. Its magnitude is not claimed comparable to the full defect, so it does not supersede stronger geometric certificates or supply a uniform critical lower bound.

## 3. A fixed macroscopic shape and an unconditional lattice bound

Use the exact critical nearest-neighbour state on Z^3 and

\[
 q(n)=G(0,n e_1),\qquad \chi_N=\sum_{|z|_\infty\le N}G(0,z).
\]

Fix nonzero nonnegative f in C_c^infty(R^3). Inside an open region on which f>0 choose four small nonnegative smooth bumps f_i<=f. Their supports lie around the four corners of a planar square of side ell>0, with maximum-norm radii at most ell/10. They are disjoint and remain in that positive region. The shape and ell are fixed before taking any limit. Choose epsilon_f>0 smaller than the minimum mutual support distance. All their cross displacements have maximum-norm lengths between 0.8ell and 1.2ell and l1 lengths at most a fixed D_f. Define w_{N,x}=f(x/N), w_{i,N,x}=f_i(x/N).

Elementary Riemann sums give W_{i,N}>=c_iN^3 for large N. MMS gives G(z)>=q(|z|_1), and q is nonincreasing. Hence every cross correlation in (10) is at least q(ceil(D_fN)), and

\[
 \sum_xw_{1,N,x}F_{2,N}(x)F_{3,N}(x)F_{4,N}(x)
 \ge\prod_{i=1}^4W_{i,N}\,q(\lceil D_fN\rceil)^3
 \ge c_fN^{12}q(\lceil D_fN\rceil)^3.                       \tag{12}
\]

The usual plateau/support comparison, using fixed-factor susceptibility doubling, gives

\[
 V_{N,f}\asymp_f N^3\chi_N.                                \tag{13}
\]

It is the variance in the infinite state, not a free box of radius N. One may prove its upper bound by support counting and summing G over displacements of size O(N), and the lower bound by restricting anchors to a plateau cube. Fixed-factor comparison is supplied by [ADC, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4): chi_L/L^2<=(C/beta_c)chi_l/l^2 for L>=l>=1, in d>2. It also gives chi_N<=CN^2.

Combining (11)--(13) proves the useful intermediate bound

\[
 \boxed{\delta_{N,f}^{\rm sep}(\lfloor\epsilon_fN\rfloor)
       \ge c_f\frac{N^6 q(\lceil D_fN\rceil)^3}{\chi_N^2}.} \tag{14}
\]

This already has fixed continuum separation and uses neither a scaling exponent nor a continuum-field construction.

To make (14) polynomial at EVERY sufficiently large N, use [Duminil-Copin--Panis, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2): in d=3 and at beta_c,

\[
 q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}},\qquad
 H_m=\sum_{k=0}^m(k+2)q(k).                                 \tag{15}
\]

The source explicitly states L(beta_c)=infinity. The MMS and infrared inputs are its footnote 1 and (1.6). No d>=4 lower bound is transplanted into d=3.

The interpolation used next is already in the predecessor's `work/susceptibility-bound.md`; its short proof is retained here for the exact dependence. MMS shell comparison gives sum_(k<=m)(k+1)^2q(k)<=C chi_m. Split H_m at 1<=r<=m. Infrared q(k)<=C/(k+1) controls the inner part by Cr; the outer part is at most C chi_m/r. With r=ceil(sqrt(chi_m)), or the direct H_m<=C(m+1) when that r exceeds m, one gets

\[
 H_m\le C\sqrt{\chi_m}.
\]

Using chi_(4n)<=C chi_n and chi_n<=Cn^2, the denominator in (15) is at most Cn sqrt(chi_n). Therefore

\[
 q(n)\ge\frac{c}{n\sqrt{\chi_n}},\qquad
 q(\lceil D_fN\rceil)\ge\frac{c_f}{N\sqrt{\chi_N}}.         \tag{16}
\]

Only fixed-factor comparisons enter the second statement. Equations (14) and (16) prove (1), including the coarser explicit c_f' N^(-4) bound. The constants need not be numerically computable from the present paper inputs. These are rigorous existential constants, not certified numerical amplitudes.

## 4. Regular annuli retain the stronger susceptibility-sized bound

ADC Definition 5.11 calls Ann(m/2,4m) regular when, among other properties, every two values of G there are comparable with a fixed constant (P1), and chi_(2m)>=(1+c)chi_m (P4). Theorem 5.12 supplies unbounded dyadic regular scales at criticality in d>2. Its correlation-length cutoff is infinite here: (16) and chi_N<=CN^2 give q(n)>=c/n^2, which excludes exponential decay. The source theorem includes beta=beta_c. No assertion that EVERY critical scale is regular is used.

For any z in a regular annulus, P1 and P4 give

\[
 c\chi_m\le\sum_{y\in\Lambda_{2m}\setminus\Lambda_m}G(y)
           \le C m^3G(z),\qquad
 G(z)\ge c\chi_m/m^3.                                     \tag{17}
\]

Let m_j=2^(k_j) be the unbounded regular sequence and choose integer N_j nearest to m_j/ell. Then ell N_j/m_j tends to one. By the fixed bump geometry above, all cross displacements of their lattice supports are inside Ann(m_j/2,4m_j) for large j. Fixed-factor susceptibility comparisons identify chi_(m_j)/m_j^3 up to f-dependent constants with chi_(N_j)/N_j^3. Thus (17) replaces each q in (12) by c_f chi_(N_j)/N_j^3. Dividing by the original V_(N_j,f)^2 as in (11) proves (2).

The four bumps, continuum separation epsilon_f, and full source f remain fixed along this sequence. Only the observation scales are selected. No critical exponent, full covariance convergence, rotation theorem, or non-Gaussian limit assumption has entered. This quantifier is stronger in separation than the previous all-scale mesoscopic bound, but weaker in scale coverage; both estimates remain in the registry with their actual quantifiers.

## 5. Why the new lower estimates do not close O3

Every finite-support marginal is non-Gaussian already. The new issue addressed here is a quantitative amount of that defect at four different CONTINUUM locations as the support grows. Neither (1) nor (2) remains separated from zero. The latter certificate is at most C/N by chi_N<=CN^2. The former also decays: the same (15) interpolation with q(n)<=C chi_(4n)/n^3 gives chi_N>=cN^(4/3), as proved in the predecessor, hence N^3/chi_N^(7/2)<=CN^(-5/3). These are upper bounds on the displayed CERTIFICATES, not on delta itself.

The exact decomposition (5) identifies a remaining nonnegative quantity. The star contribution is explicit in two-point functions; the rest is the negative third cumulant of M in the one-spin-pinned state, averaged with w_x. On a candidate small-defect branch both terms may be small relative to V^2. No estimate here makes the pinned remainder of order V^2, nor permits adding infinitely many independently counted pinning contributions.

In fact GHS and the new pin inequalities hold in subcritical and high-dimensional Ising models too. They cannot alone turn a decaying lower certificate into a positive limiting one. The macroscopic bound is a new usable lattice estimate in this project, not a solution of non-Gaussianity, normalization, uniqueness or special conformal covariance. Reopen amplification only with a source-normalized estimate that changes the vanishing magnitude, not another rearrangement of (4).

Exploratory covariance-inverse computations motivated this return to GHS, but no general inverse-cone claim is retained. One ill-conditioned floating inverse produced an apparent positive off-diagonal entry; exact rational inversion made that entry zero. It is not a counterexample and is not a proof input. The undeleted and pinned laws in (3) are explicitly defined; no random-deleted-domain convergence or Gaussian conditioning rule is inferred.

## 6. Verification boundary

The [new checker](../checks/check_pinned_ghs_defect.py) builds exact integer spin sums and independently conditions each marked spin. It checks the full labelled third-cumulant identity, GHS signs, star lower bounds, their sharp source contraction, original-denominator mixed and masked four-point inequalities, a finite free/wired two-point certificate uniform in the exterior, and macroscopic placement in regular annuli. It rejects summing all four unallocated stars and conditioning the separated mark law without retaining its mass. No numerical critical temperature or critical simulation is used.

The [report](../output/pinned-ghs-defect-checks.json) distinguishes those finite checks from the written infinite-volume and asymptotic proof. Classical GHS was checked in the original PDF, including screenshots of printed pages 87--88; lattice theorem dimensions and cutoffs were checked in the primary HTML versions. The restored magnetic proof and report remain byte-preserved and their checker was rerun. Self-review covered repeated pins, nonnegative field signs, all six distances, the 24 disjoint assignments, fixed-f geometry, regular-scale rounding, powers of N and chi, and the distinction between a lower certificate and the defect itself. No independent-agent, full-history or proof-assistant certification is claimed.
