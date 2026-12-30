# Magnetic saturation forces a mesoscopically separated fourth defect

Research date: 2026-10-04. Original obligation: O3, non-Gaussianity of the specified critical scaling limit. This note proves a scale-dependent lower bound in the ACTUAL critical infinite-volume free state, not a positive lower bound uniform in source scale. It does not close O3 or any other complete original obligation.

For any fixed nonzero nonnegative smooth compact source f, the main conclusion is

\[
 \delta_N^{\rm sep}(\lfloor\alpha_f\chi_N^{1/3}\rfloor)
       \ge c_f\frac{\chi_N}{N^3},\qquad N\ge N_f.                 \tag{1}
\]

Here delta is the original same-source average of the PHYSICAL double-current meeting probability. The superscript retains only configurations whose four marks are mutually farther apart than the displayed lattice distance; it does not condition or renormalize the source law. The distance tends to infinity but is o(N). Thus the lower bound cannot be carried solely by repeated or bounded-distance source marks. Its magnitude still tends to zero as a lower certificate, and its separation still vanishes in continuum units.

## 1. Relation to the preserved routes

The predecessor's `work/lee-yang-route.md` already derives the equivalence of a fixed real-field response deficit, a normalized first zero bound and a fourth-cumulant gap. Its `work/local-lee-yang-response.md`, `work/source-weight-zero-comparison.md` and `work/first-zero-covariance-cone.md` develop spatial zero velocities and explicitly leave a general covariance-cone estimate open. Those reductions are not new results of this batch.

The additional step here is a weighted Cauchy--Schwarz estimate using ALL Lee--Yang zeros, combined with saturation of the bounded source magnetization. It gives a lower defect proportional to V/W^2 rather than the (V/W^2)^2 supplied by combining the predecessor's first-zero bounds alone. The random-current pairing bound then removes a growing collision region at the cost of a spatial probability formed from w_x(Gw)_x. Neither the proposed general first-zero covariance cone nor a repaired CJN coupling-monotonicity theorem is used.

The public inputs and exact read-only predecessor locators are recorded in [the source record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/magnetic-saturation-mesoscopic-defect.json). This is a project-level continuation with no literature-priority claim. The general statements below rest on their proofs, not on finite regression counts or past review labels.

## 2. A bounded Lee--Yang variable has a quantitative fourth defect

Let X be a symmetric random variable, |X|<=W almost surely, with 0<V=E X^2, whose entire moment-generating function L(z)=E exp(zX) has only imaginary zeros. Put

\[
 D=3V^2-E X^4,\qquad \delta=\frac{D}{2V^2}.
\]

In the intended application X=M_w=sum_x w_x sigma_x and W=sum_x w_x, with w>=0 finitely supported. A nonnegative upper support bound W suffices; it need not be the smallest one.

**Theorem 1.** For all h>0,

\[
 m(h):=\frac{d}{dh}\log L(h)
 \ge\frac{hV}{1+D h^2/(6V)}.
                                                               \tag{2}
\]

Consequently

\[
 \boxed{D\ge\frac{3V^3}{2W^2},\qquad
        \delta\ge\frac{3V}{4W^2}.}                            \tag{3}
\]

**Proof.** Boundedness gives |L(z)|<=exp(W|z|). Paired Hadamard factorization of this even entire function of exponential type, using L(0)=1 and the imaginary zero location, gives

\[
 L(z)=\prod_j(1+r_j z^2),\qquad r_j=\rho_j^{-2}>0,
 \quad \sum_jr_j=V/2,\quad \sum_jr_j^2=D/12.                 \tag{4}
\]

Zeros are counted with multiplicity. Pairing the genus-one factors cancels their linear exponentials. The remaining exponential is constant by evenness and normalization; in particular there is no quadratic Gaussian exponential for a bounded nonconstant X. The zero set cannot be empty, since a zero-free function of this exponential type would then be constant. The sums converge, and the product and its derivatives converge locally uniformly. These assertions can alternatively be read from the standard Lee--Yang product, with boundedness excluding its possible Gaussian factor.

For h>0, weighted Cauchy--Schwarz gives

\[
 \left(\sum_j r_j\right)^2
 \le\left(\sum_j\frac{r_j}{1+h^2r_j}\right)
       \left(\sum_jr_j+h^2\sum_jr_j^2\right).
                                                               \tag{5}
\]

One may first use finite sums and then pass by monotone convergence; every displayed sum is finite. Since m(h)=2h sum_j r_j/(1+h^2r_j), substitution of (4) proves (2). In particular D>0. The tilted mean is bounded by W for every h. At h=sqrt(6V/D), (2) therefore yields

\[
 W\ge\frac V2\sqrt{\frac{6V}{D}},
\]

which proves (3). The field convention is exp(hX), with no additional factor beta hidden in h. QED.

Define the effective source count n_eff=W^2/V. Then (3) reads delta>=3/(4 n_eff). Independent equal spins have n_eff=n and delta=1/n. Thus the order 1/n_eff cannot be improved on the basis of these general hypotheses alone, and a universal prefactor cannot exceed one. The prefactor 3/4 is not claimed optimal.

Lee--Yang is essential here. The symmetric bounded variable with probabilities P(X=0)=2/3, P(X=1)=P(X=-1)=1/6 has V=1/3 and D=0. It does not obey (3); its mgf (2+cosh z)/3 has nonimaginary zeros. Boundedness and spin-flip symmetry alone do not justify (5) with positive r_j.

## 3. Application in the fixed critical free state

For a finite zero-field ferromagnetic Ising graph, the ordinary weighted Lee--Yang theorem applies to M_w for nonnegative weights, including zero weights. For the specified infinite critical free state, first hold the finite support fixed and exhaust by genuine outer FREE boxes. The local spin probabilities converge. Hence the moment-generating functions converge locally uniformly, with the common bound exp(W|z|); Hurwitz preserves zero-freeness in each open half-plane. The limit is not identically zero because its value at zero is one. The limiting source remains bounded, so Theorem 1 applies directly.

Write, in that SAME infinite state,

\[
 G(x,y)=E\sigma_x\sigma_y,\quad
 F_x=(Gw)_x,\quad V=\sum_xw_xF_x,\quad W=\sum_xw_x,
 \quad \delta_\infty(w)=\frac{3V^2-E M_w^4}{2V^2}.
\]

Then

\[
 \boxed{\delta_\infty(w)\ge 3V/(4W^2).}                     \tag{6}
\]

No domain monotonicity of D or delta is asserted. The same formula holds separately in every finite free graph using that graph's own V. The infinite-volume step above is at fixed source, before letting its scale grow. This is not a substitution of free-box marginal laws for the infinite-state marginal.

For comparison, the predecessor's bounds 12/R^4<=-kappa_4(M_w/sqrt V), R<=2W/sqrt V, by themselves give only delta>=3V^2/(8W^4). Equation (6) improves that particular combination by a factor 2W^2/V. This comparison does not claim to dominate every historical current lower certificate.

## 4. Removal of a growing collision region

Let

\[
 U(x_1,x_2,x_3,x_4)
 =E\prod_{i=1}^4\sigma_{x_i}
   -G_{12}G_{34}-G_{13}G_{24}-G_{14}G_{23}.
\]

Finite current switching, followed by fixed-point free-box exhaustion, gives

\[
 0\le -U\le 2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}.
                                                               \tag{7}
\]

All label repetitions are included, with coincident current sources cancelled modulo two. The same inequality follows for each pairing from the usual two-sourced-current formula. No sourceless auxiliary currents have been added.

For an integer r>=0, define

\[
 \delta_w^{\rm sep}(r)=\frac1{2V^2}
  \sum_{\min_{i<j}|x_i-x_j|_\infty>r}
       \left(\prod_iw_{x_i}\right)(-U(x_1,x_2,x_3,x_4)).       \tag{8}
\]

Keep the original denominator V^2. Set

\[
 p_x=\frac{w_xF_x}{V},\qquad
 B_w(r)=\sum_{|x-y|_\infty\le r}p_xp_y.
                                                               \tag{9}
\]

The p_x form a probability distribution. It is the one-mark marginal of the source-pair law w_xw_yG(x,y)/V, not the a priori law w_x/W.

**Theorem 2.** In each finite free graph and in the specified infinite free state,

\[
 0\le\delta_w-\delta_w^{\rm sep}(r)\le6B_w(r),
 \qquad
 \boxed{\delta_w^{\rm sep}(r)
   \ge\left[\frac{3V}{4W^2}-6B_w(r)\right]_+.}              \tag{10}
\]

**Proof.** For the bad event |x_1-x_2|_infty<=r, use the CROSS pairing in (7), not G_12 G_34. Summing first over x_3,x_4 gives

\[
 \frac1{2V^2}\sum_{|x_1-x_2|_\infty\le r}
     \left(\prod_iw_{x_i}\right)(-U)
 \le\frac1{V^2}\sum_{|x-y|_\infty\le r}w_xw_yF_xF_y
 =B_w(r).                                                   \tag{11}
\]

There are six labelled pairs. Permutation symmetry gives the same estimate for each, and nonnegativity permits a union bound despite overlaps. This proves the first assertion; (6) proves the second. QED.

The rougher but useful bound B_w(r)<=(2r+1)^3 max_x p_x yields

\[
 (2r+1)^3\le\frac{V^2}{16W^2\max_x(w_xF_x)}
 \quad\Longrightarrow\quad
 \delta_w^{\rm sep}(r)\ge\frac{3V}{8W^2}.                   \tag{12}
\]

For points on a proper subgraph one may replace (2r+1)^3 by its maximal r-ball count. The exact budget in (9) is usually better.

To state the physical meaning, draw two independent ordered source pairs from nu_w(x,y)=w_xw_yG(x,y)/V and then the corresponding two sourced currents in outer free boxes. The limit of the probability of their PHYSICAL union connecting the first mark of one pair to the first mark of the other, AND all four marks being farther than r apart, is exactly (8). Equivalently, define the limiting connection probability by -U/(2G_12G_34). For zero denominators in a disconnected finite graph set the weighted contribution to zero. No conditional-on-separation normalization is introduced. The statement concerns meeting somewhere in the full physical support; it does not confine the meeting location to an observed inner box.

## 5. Quantitative consequence for every fixed smooth source shape

Let f>=0 be nonzero in C_c^infty(R^3), w_{N,x}=f(x/N), and use the critical infinite free state. Write W_N,V_N,F_{N,x},delta_N,delta_N^sep for the preceding quantities and

\[
 \chi_N=\sum_{|z|_\infty\le N}G(0,z).
\]

The fixed-ratio susceptibility comparison and elementary source geometry give constants c_V,C_V,C_W,C_P>0, depending only on f and the fixed model, such that for all sufficiently large N,

\[
 c_VN^3\chi_N\le V_N\le C_VN^3\chi_N,\qquad
 W_N\le C_WN^3,\qquad
 \max_x p_{N,x}\le C_P/N^3.                                 \tag{13}
\]

Here is the argument without a presumed critical exponent. Choose a small cube on which f>=b>0. For every displacement |z|_infty<=sN, sufficiently small fixed s>0, at least cN^3 anchor pairs stay inside that cube. Therefore V_N>=cN^3 chi_floor(sN). The d>2 sliding-scale bound chi_L/L^2<=(C/beta_c)chi_l/l^2 compares this with chi_N. For the upper bound, support size is O(N^3), f is bounded, and all source displacements lie in a cube of radius DN. Thus F_{N,x}<=||f||_infty chi_ceil(DN)<=C_f chi_N on the source support, again using the fixed-ratio bound (or monotonicity if D<=1). Summation proves the V upper bound and division by the V lower bound proves the p maximum. The W estimate is simple support counting. A plateau around a nonzero location causes no change: only displacements and anchor counts are used.

Putting A_f=3c_V/(4C_W^2), (6) and (10) give the concrete scale estimate

\[
 \delta_N\ge A_f\frac{\chi_N}{N^3},\qquad
 \delta_N^{\rm sep}(r)\ge
 \frac{[A_f\chi_N-6C_P(2r+1)^3]_+}{N^3}.                  \tag{14}
\]

Choose alpha_f>0 with 162 C_P alpha_f^3<=A_f/2, and put r_N=floor(alpha_f chi_N^(1/3)). For N large enough r_N>=1, and (2r_N+1)^3<=27 alpha_f^3 chi_N. Hence

\[
 \boxed{\delta_N^{\rm sep}(r_N)
       \ge \frac{A_f}{2}\frac{\chi_N}{N^3}>0.}              \tag{15}
\]

Critical susceptibility diverges; for a precise sufficient input, the critical bubble divergence theorem in d=3 implies this because 0<=G^2<=G. The sliding-scale bound with l=1 also gives chi_N<=CN^2. Consequently

\[
 r_N\longrightarrow\infty,\qquad r_N/N\longrightarrow0.
                                                               \tag{16}
\]

No power-law lower bound, selected-scale regularity, or existence of eta is used. The conclusion holds for every sufficiently large integer N in the specified infinite state. At fixed N it is the limit through outer free boxes. It does NOT prescribe an outer-box radius proportional to N or a convergence rate for that exhaustion.

## 6. Nonvacuous check and remaining gap

The exact checker supplies a finite calibration where (10) is strictly positive after deleting all nearby mark configurations, not merely repeated marks: a free 64-vertex nearest-neighbour path with tanh J=255/256, unit weights and r=2. Correlations and separated four-point cumulants are computed independently by path products and a moment transfer recursion. The path embeds as an induced subgraph of Z^3. Its coupling and geometry are not the prescribed critical box; this calibration supports the finite algebra, not critical-scale uniform positivity.

The new actual-lattice bound (15) is stronger than a bare positivity statement and removes a diverging microscopic collision layer. Its limitations are equally quantitative. The certified right-hand side is at most C/N by the infrared upper bound, so this certificate tends to zero. This is NOT an upper bound on delta_N itself. Also r_N/N->0, so (15) is not a lower bound at four fixed separated continuum balls.

For diagnostic power counting only, if chi_N were asymptotic to a constant times N^(3-2Delta), then this certificate would have order N^(-2Delta) and r_N would have order N^(1-2Delta/3). On a quadratic-susceptibility branch these read N^(-1) and N^(2/3). These are conditional translations of (15), not newly proved exponents or a refutation of a Gaussian tangent.

A next decisive step must amplify the surviving native meeting probability to a positive scale-independent lower bound, or obtain an independent critical response loss at h=O(V_N^(-1/2)). Maximizing (2) instead uses h=sqrt(6V_N/D_N), whose ratio to V_N^(-1/2) is sqrt(3/delta_N); it can diverge on a Gaussianizing sequence. Saturation at that larger source-dependent tilt cannot be silently substituted for the missing fixed-normalized-field response. Another prefactor improvement alone will not close this gap.

The general spatial Lee--Yang covariance-cone comparison considered during this batch remains unproved; exploratory small-graph tests are not entered as a theorem or a dependency. No claim is made that its truth or falsehood follows from (3)--(15). O1/O2 normalization and uniqueness, the final-field OS conjunction, and special conformal covariance likewise remain open.

## 7. Verification scope

The [checker](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_magnetic_saturation.py) uses integer/rational arithmetic for spin enumeration, all-zero Cauchy--Schwarz inequalities, collision budgets, and transfer/path checks. Real tilts are chosen so their spin weights are rational; logarithms are enclosed by positive rational series with explicit remainder bounds. Reports separate these exact finite checks from the infinite-dimensional and infinite-volume proofs. Negative controls include a bounded non-Lee--Yang zero-defect variable and an invalid promotion of a decaying certificate to a uniform one. The [report](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/magnetic-saturation-checks.json) records the actual counts and the nonvacuous path margin.

Self-review checked the h convention, factors 2/6/12, fixed-support order of limits, Gaussian-factor exclusion, cross-pairing choice at collisions, source normalizer, all-six-pair union bound, and the dependence of r_N on the ACTUAL chi_N. No independent-agent, proof-assistant or all-history certification is asserted. The existing CJN quarantine and all historical proof/check/report bytes are preserved.
