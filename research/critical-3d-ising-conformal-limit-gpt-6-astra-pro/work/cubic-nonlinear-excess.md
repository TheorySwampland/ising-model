# A contact-corrected cubic witness for native nonlinear prediction

Research date: 2026-10-05. Read starting main: `a4c37a67507c47c07168f750051d51ad120e9670`. Original obligation: O3. The predecessor is read-only. No original obligation is completed.

The recent [native channel comparison](native-channel-universality.md) compares complete observation experiments but does not supply a nonlinear excess over their covariance-based predictors. This note supplies an exact cubic witness and a lower bound in terms of the original fourth defect, after removing repeated observation labels. On the actual critical lattice this removal loses only O(1/chi_N) of the defect, uniformly over all large scales. Thus a nonvanishing fourth defect would force nonvanishing nonlinear prediction at any fixed positive inverse-susceptibility intensity. The unconditional lower certificate obtained here still vanishes. This is a calibrated implication and a native decaying lower bound, not an independently proved order-one critical excess.

The target probe is changed explicitly by the known covariance matrix. It is not silently identified with the original fixed smooth probe. The binary and erasure experiments use a fixed-coefficient linear benchmark; the Gaussian experiment uses its ordinary optimal linear benchmark. No rare all-plus record is substituted for a typical transcript. Source locators and scopes appear in [the source record](../input/sources/cubic-nonlinear-excess.json).

## 1. Finite source and complete binary experiment

Let a zero-field pair-ferromagnetic Ising model have finite nonnegative couplings. Let I be a finite observed set, which also contains the support of a nonzero source w>=0. All hidden vertices remain in the model. G denotes the marginal matrix (E sigma_i sigma_j) on I, not the covariance of a newly imposed free model on I. Set

\[
 M=w^T\sigma,\quad F=Gw,\quad V=w^TGw,\quad \nu=w^Tw,\quad
 D=-\kappa_4(M)=3V^2-E M^4,\quad \delta=D/(2V^2).
 \tag{1}
\]

Write U(i,a,b,c)=kappa_4(sigma_i,sigma_a,sigma_b,sigma_c). Lebowitz's zero-field inequality gives -U>=0, including repeated labels. Define the defect with three distinct OBSERVATION labels by

\[
 D^{[3]}=-\sum_{i\in I}\sum_{a,b,c\in I\ {\rm pairwise\ distinct}}
 w_iw_aw_bw_c U(i,a,b,c).
 \tag{2}
\]

The target label i is not required to differ from a,b,c. Since -U>=0, 0<=D^[3]<=D. The binary identities sigma_a^2=1 give

\[
 -U(i,a,a,b)=2G_{ia}G_{ab},\qquad -U(i,a,a,a)=2G_{ia}.
\]

Counting the three placements of a repeated observation label proves EXACTLY

\[
 \boxed{D-D^{[3]}=6\sum_a w_a^2F_a^2-4\sum_a w_a^3F_a
 =6\sum_a w_a^2F_a(F_a-w_a)+2\sum_a w_a^3F_a.}            \tag{3}
\]

The nonnegative last form uses F_a>=w_a. This is a same-source identity with the original V, not conditional renormalization on distinct labels.

Let Y_i=sigma_i epsilon_i, where the epsilon_i are independent signs with mean r=sqrt(q), 0<q<1, independent of the spin field. Thus BSC crossover probability is (1-r)/2, not q. Define

\[
 R=(1-q)I+qG=\operatorname{Cov}(Y),\quad
 u=Rw,\quad U_q=u^T\sigma,\quad A=w^TRw,
 \quad \ell(Y)=rF^TY.
 \tag{4}
\]

R is positive definite. Cov(Y,U_q)=rGu=rRGw, so ell is the optimal fixed-coefficient linear predictor of U_q from the COMPLETE output vector. Its coefficients use only G and w. Define the nonlinear excess

\[
 \mathcal N_q(w)=E|E[U_q\mid Y]-\ell(Y)|^2
 =\operatorname{Var}(E[U_q\mid Y])-\operatorname{Var}(\ell(Y))\ge0.
 \tag{5}
\]

The identity follows by orthogonal projection; U_q and all outputs are centered. The covariance correction u=Rw is part of the theorem. Since w>=0 and G>=0 entrywise, u>=0 as well.

## 2. Exact cubic response and a certified estimator

For distinct a,b,c, put W_abc=Y_aY_bY_c. Independent channel noise gives

\[
 E[\sigma_j W_{abc}]=r^3E[\sigma_j\sigma_a\sigma_b\sigma_c].
\]

For E[Y_j W_abc], the factor is r^4 if j is outside {a,b,c}, and r^2 times the remaining two-spin correlation when j is one of those three sites. Substituting u=(1-q)w+qF and ell=rF^TY cancels the r^5 terms and proves

\[
 \boxed{E[(U_q-\ell(Y))Y_aY_bY_c]
 =r^3(1-q)\kappa_4(M,\sigma_a,\sigma_b,\sigma_c).}         \tag{6}
\]

This is why both the covariance correction and the distinctness condition are needed. Summing (6) with w_aw_bw_c, let T=w^TY and H=T^3-3AT. Since

\[
 T^3-\sum_{a,b,c\ {\rm distinct}}w_aw_bw_cY_aY_bY_c
 =3\nu T-2\sum_a w_a^3Y_a,
\]

the difference is a linear function of the outputs. The residual U_q-ell is orthogonal to every such function. Hence, with P=E[U_q|Y],

\[
 \boxed{E[(P-\ell)H]=-q^{3/2}(1-q)D^{[3]}.}             \tag{7}
\]

The observed signs Y form a marginal of a zero-field pair-ferromagnet: attach a leaf Y_i to each sigma_i with coupling atanh(r). Consequently the usual positive-source Wick bound applies to T: E T^6<=15A^3. Also E T^4>=A^2 by Cauchy--Schwarz. Spin flip makes E H=0, and

\[
 E H^2=E T^6-6AE T^4+9A^3\le18A^3.
\]

Cauchy--Schwarz with (7) gives the finite full-record lower bound

\[
 \boxed{\mathcal N_q(w)\ge
 \frac{q^3(1-q)^2(D^{[3]})^2}{18(w^TRw)^3}.}             \tag{8}
\]

No finite-degree assumption is imposed on the optimal predictor P. A single explicit cubic competitor proves (8). More precisely, set c=E[YH], H_perp=H-c^TR^(-1)Y, b=-q^(3/2)(1-q)D^[3], and v_H=E H_perp^2. If v_H>0, the estimator

\[
 \ell(Y)+(b/v_H)H_{\perp}
\]

reduces mean-square error relative to ell by exactly b^2/v_H. Since v_H<=E H^2, it realizes at least the bound in (8). If v_H=0, (7) forces b=0 and no division is made. Computing this optimized coefficient can use fourth/sixth moments; only the baseline ell and corrected target u use solely two-point data. This is not a theorem that those higher moments are already numerically known at beta_c.

## 3. Complete erasure and Gaussian observations

For independent erasure observations at probability q, standardize Z_i=B_i sigma_i/sqrt(q). Flags B and all selected spins are part of the record. Their second moments and cross-moments with ANY centered linear target are the same as for BSC_q: Cov(Z)=R and Cov(Z,U)=sqrt(q)G u. Thus the two experiments have the same best fixed-coefficient linear explained variance.

The general symmetric-channel ordering gives I_U(erasure_q)>=I_U(BSC_q), where I_U(C)=Var(E[U|C]). Here is the needed argument. With all other outputs fixed, m=E[sigma_i|O], c=Cov(U,sigma_i|O), and a squared local reliability random variable B in [0,1] of mean q, the information increment is

\[
 c^2 E\frac{B}{1-m^2B}.
\]

Convexity brackets it between c^2 q/(1-m^2q) (BSC) and c^2 q/(1-m^2) (erasure). Replace independent coordinates successively. Degenerate conditional spins have c=0 and contribute zero. This qualitative ordering is already in the native-channel and earlier bracketing notes; no DSS or rate estimate is needed here. Consequently the erasure nonlinear excess above its fixed-coefficient linear predictor is at least (8), without subtracting a channel approximation error. A mask-dependent linear rule is a different benchmark and is not asserted to obey this bound.

There is also an exact transfer to ordinary Gaussian observations Z_i=sqrt(s)sigma_i+N_i with independent standard N_i. Let

\[
 q_*(s)=E\tanh^2(s+\sqrt{s}N),\qquad
 s/(1+s)\le q_*(s)\le s.                                \tag{9}
\]

The first inequality is the fair-spin best linear prediction bound; the second follows from the posterior identity E tanh^2=E tanh and tanh being one-Lipschitz. Use q=q_*(s) in (4) and keep the same target U_q. The preceding convexity gives I_U(Gauss_s)>=I_U(BSC_q).

For an arbitrary source u put c=Gu and define L(t)=t c^T(I+tG)^(-1)c. Diagonalizing G shows L(t) is nondecreasing for t>=0. The Gaussian linear explained variance is L(s), while the BSC linear explained variance is L(q/(1-q)). By (9), q/(1-q)>=s. Therefore

\[
 \boxed{\mathcal N^{\rm Gauss}_{s}(U_q)
 \ge\mathcal N_q(w),\qquad q=q_*(s).}                    \tag{10}
\]

Here N^Gauss is the complete Gaussian-output posterior excess over its ordinary best linear predictor. This avoids an error of order 1/chi_N that would arise from comparing nominal intensities loosely. It does NOT say the two posterior laws are identical. Unlike rare-record variance suppression, the Gaussian-channel excess is exactly zero for a Gaussian prior with covariance G. A positive right side in (10) is therefore a genuinely nonlinear response calibration.

## 4. Uniform removal of contact terms on the actual critical lattice

Use exactly the critical infinite-volume free state on Z^3. Fix f>=0, nonzero, smooth and compactly supported. Let I_N be the lattice points in a fixed larger cube dilated by N, let w_x=f(x/N), and use the actual marginal G on I_N. All indices in (1)--(10) lie in I_N, and w is zero outside its original support. Define chi_N by summing the INFINITE-STATE G(0,z) over |z|_infinity<=N.

MMS, fixed-factor susceptibility comparison and elementary plateau/source counting give, at every sufficiently large N,

\[
 V_N\asymp_f N^3\chi_N,\quad W_N:=\sum_xw_x\asymp_f N^3,
 \quad \nu_N\asymp_f N^3,\quad
 \max_{i\in I_N}F_i\le C_f\chi_N,\quad
 \|G_{I_N}\|\le C_f\chi_N.                              \tag{11}
\]

These are reconstructed as follows. A containing displacement cube and fixed-factor comparison bound every row sum. A smaller plateau cube inside {f>0} supplies order N^3 anchors and a fixed-radius multiple of chi_N for the variance lower bound. The upper bound follows by summing all displacements in a containing cube. The operator bound is Schur's row-sum bound, since G is symmetric and nonnegative. No covariance tangent or exponent is used.

The one-spin-pinned GHS identity from [the pinned-GHS note](pinned-ghs-macroscopic-defect.md) is kappa_3(M,M,M|sigma_x=+)=-D_x+2F_x^3<=0. Summing w_x and applying Jensen gives D>=2V^3/W^2. For clarity, the pinned law is the vertex-deleted Ising graph WITH the nonnegative neighbour fields from the fixed plus spin. Thus (11) implies D_N>=c_f N^3 chi_N^3.

The exact contact identity (3) and (11) now yield

\[
 0\le D_N-D_N^{[3]}\le6\nu_N\max_iF_i^2
 \le C_fN^3\chi_N^2,
 \qquad
 \boxed{D_N^{[3]}\ge(1-C_f/\chi_N)D_N.}                 \tag{12}
\]

Critical susceptibility diverges. Therefore D_N^[3]>=D_N/2 eventually, at all large scales. The proof uses a lower bound on D only to compare the explicitly bounded contact loss; it does not substitute a lower bound into an unrelated upper error estimate.

Fix 0<alpha_0<=alpha<=T<infinity and take q_N=alpha/chi_N. For large N, q_N<=1/2 and A_N=(1-q_N)nu_N+q_NV_N<=C_(f,T)N^3. Insert (12) into (8), divide by the ORIGINAL V_N, and use D_N=2delta_N V_N^2. There is c_(f,alpha_0,T)>0 such that

\[
 \boxed{\frac{\mathcal N_{q_N}(w_N)}{V_N}
 \ge c_{f,\alpha_0,T}\delta_N^2
 \ge c'_{f,\alpha_0,T}\frac{\chi_N^2}{N^6}.}             \tag{13}
\]

The same bound holds for the erasure excess at q_N. For Gaussian observations at s_N=alpha/chi_N, use q_N=q_*(s_N) in the target correction. Then q_N chi_N lies in [alpha/(1+alpha/chi_N),alpha], so the same compact-intensity argument and (10) prove (13) for the Gaussian excess. The target's variance is at most ||R||^2 V_N<=C_(f,T)V_N, because R is a polynomial in G; it is also at least (1-q_N)^2V_N. Hence normalizing by its own variance instead changes only constants, not the vanishing issue.

The known all-scale bound chi_N>=cN^(4/3) gives the optional coarser certificate cN^(-10/3). Its input is Duminil-Copin--Panis (1.13), not an assumed exponent: putting X=chi_(4n), MMS gives q(n)<=CX/n^3, infrared gives X<=Cn^2, and splitting sum_(k<=4n)(k+2)q(k) at sqrt(X) bounds it by Csqrt(X). Substitution into (1.13) gives n^3<=C[X^2+nX^(3/2)]<=C'nX^(3/2), hence chi_N>=cN^(4/3). This repeats the predecessor interpolation and claims no novelty for it.

First prove the finite statements in free boxes containing I_N, then send their boundaries to infinity at FIXED N. All spin moments are local and bounded. Complete binary/erasure alphabets are finite; Gaussian observations are finite mixtures of fixed Gaussian densities, with (sum mu U k)^2/(sum mu k)<=sum mu U^2 k ensuring convergence of explained variance. Only after this fixed-support passage let N grow. No finite free I_N model replaces the actual marginal.

## 5. Calibration, limitations, and next obstruction

For independent spins with w_i=1, D=2|I| but D^[3]=0; the complete BSC and erasure posterior means are exactly linear. Using raw D in (8) would be false. On a three-site path with tanh(K)=1/2, w=(1,1,1), r=1/2, exact enumeration gives D=179/4, D^[3]=6, A=29/8, N_q=33/3640 and E[(P-ell)H]=-9/16. The orthogonal cubic score has variance 12285/352, so its exact improvement is 33/3640: it exhausts the nonlinear odd-output sector in this three-output example. The universal lower bound (8) is 9/24389 and is valid but not sharp.

The correction u_N=(1-q_N)w_N+q_NG_(I_N)w_N is a covariance-determined, nonnegative, SCALE-DEPENDENT source on the observation cube. A statement for one unchanged continuum test function is NOT obtained by renaming u_N as f. No critical exponent, full convergence or special conformal covariance follows.

Equation (13) shows that a nonzero limiting fourth defect cannot be invisible to these nonlinear prediction experiments. It does not prove such a defect exists. Indeed the displayed unconditional certificate chi_N^2/N^6 is at most C/N^2 by the infrared susceptibility bound, so it vanishes. This bounds the CERTIFICATE, not the excess itself. There is no reverse implication from one arbitrary observed nonlinear statistic to a positive delta_N without a separately controlled upper remainder. The all-degree microscopic sufficiency and strong-intensity posterior questions remain open.

The bounded contribution of this batch is calibration: a cubic response retains essentially the entire source fourth defect after an explicit contact subtraction, and passes to complete native experiments without an approximation error. Further progress on O3 must establish a scale-uniform lower bound on this source-normalized response or on the original current meeting probability by an independent mechanism. Repeating the cubic algebra or improving its constant does not do that. The deterministic-phase numerical attempts in this session produced neither proof nor counterexample and are not registered as a theorem.

## 6. Verification scope

[The checker](../checks/check_cubic_excess.py) uses integer Gibbs/Walsh sums and exact rational complete-output probabilities. It independently checks the label contraction, contact removal, channel normal equations, cubic identity, score orthogonalization, finite Wick bound, complete nonlinear risks and erasure transfer. It includes the independent-spin negative control and a sharp three-output example. No Gaussian numerical quadrature is used: Gaussian transfer is an analytic channel-order argument. No critical-temperature simulation, independent-agent review or formal certification is claimed. General statements rely on the proof and declared primary inequalities, not finite test counts.
