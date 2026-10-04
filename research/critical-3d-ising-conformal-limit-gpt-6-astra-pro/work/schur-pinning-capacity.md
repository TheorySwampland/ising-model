# Schur pinning and a dilute critical covariance response

Research date: 2026-10-04. Starting main: `b215e1914a2d429739dac8ee213d97b37c4ce7b1`. Original obligation: O3. The preceding magnetic budget controls small deterministic perturbations. This note constructs an order-one covariance response at a larger, spatially distributed budget on the actual critical lattice. A Gaussian-compatible calibration then identifies why that response is not an original fourth-defect lower bound. The predecessor is read-only. No complete O1--O5 obligation is discharged.

The main finite statement is that conditioning any prescribed set of spins to plus, from a nonnegative-field reference, leaves a connected covariance no larger in Loewner order than the corresponding Gaussian Schur complement. A finite-field version is an inverse-covariance bound. These are deductions from the DSS theorem, not claims that Ising conditional laws are Gaussian or that free vertex deletion is Gaussian conditioning.

For a fixed nonzero nonnegative smooth compact source on the specified infinite critical free state, a dilute grid of spacing of order chi_N^(1/3), containing order N^3/chi_N sites, suffices to remove a fixed positive fraction of its variance. A fixed positive field at those sites already suffices; complete plus pins are a limit. The original variance is always the normalizer. This is a genuine all-scale perturbed-lattice statement, without a fitted exponent, selected scales, continuum uniqueness, or the tangent-rotation theorem.

## 1. Finite matrices and a second Schur complement

Use a finite zero-field pair-ferromagnetic graph with finite nonnegative couplings. For a dimensionless field vector g>=0, write m_i=E_g sigma_i, C=C_g for the connected covariance, and c_b=C(.,b). At finite fields all configurations have positive probability, so every nonempty finite marginal covariance matrix is positive definite and |m_i|<1.

The [preceding proof](field-curvature-and-pinning-budget.md) deduces fixed-pair fourth-slice positivity from DSS Corollary 1.3: the scalar function g -> Cov_g(sigma_a,sigma_b) has its maximum at zero even along signed field directions. Its Hessian is the fourth cumulant. For clarity, the ghost step needed here is reconstructed. Add a zero-field ghost * coupled to each i by g_i. Conditional on sigma_*=+1 the field is g. Let

\[
 T_{uv}=-\widehat\kappa_4(\sigma_*,\sigma_b,\sigma_u,\sigma_v)\succeq0.
 \tag{1}
\]

The repeated-label identities are T_**=2m_b and T_*i=2m_b m_i. Schur elimination of * gives, on original sites,

\[
 A_b:=[-\kappa_{3,g}(\sigma_b,\sigma_i,\sigma_j)]_{ij}
      =[T_{ij}-2m_bm_im_j]_{ij}\succeq0.
 \tag{2}
\]

If m_b=0 use a principal submatrix or a positive-field limit. This does not turn entrywise DSS into an asserted Loewner inequality; (1) is a Hessian argument and (2) is its ghost-spin Schur complement.

There is a further pivot inside (2). Exactly,

\[
 (A_b)_{bb}=2m_b(1-m_b^2),\qquad
 (A_b)_{ib}=2m_b C_{ib}.
\]

Schur elimination at b, retaining a zero b row in the remainder, therefore proves

\[
 \boxed{R_b(g):=-\partial_{g_b}C_g
       -\frac{2m_b}{1-m_b^2}c_bc_b^{\mathsf T}\succeq0.}
 \tag{3}
\]

For m_b=0 the subtracted rank-one matrix is zero and (2) suffices. Principal restrictions give (3) on any finite observed index set I containing b, with its own restricted covariance column. The other graph sites may be unobserved. Directions in the observed quadratic form may have either sign. A spin already fixed plus is omitted before using an inverse.

Only DSS Corollary 1.3 and elementary cumulant identities enter this derivation. Its source, and the separate lattice inputs below, are specified in [the source record](../input/sources/schur-pinning-capacity.json). No CJN coupling monotonicity is used.

## 2. A finite-field inverse-covariance comparison

Let I include the support of a finite field g>=0. Put G_I=C_{I,0}. Since b is an observed coordinate, C_I^(-1)c_b=e_b. Differentiating the inverse and using (3) gives

\[
 \partial_{g_b}C_I(g)^{-1}
 =C_I(g)^{-1}A_b(g)C_I(g)^{-1}
 \succeq \frac{2m_b(g)}{1-m_b(g)^2}e_be_b^{\mathsf T}.
 \tag{4}
\]

Along the straight path tg, ferromagnetic field monotonicity and the exact one-site field identity give m_b(tg)>=tanh(tg_b). Thus integrating (4) yields

\[
 \boxed{C_I(g)^{-1}\succeq G_I^{-1}
               +\operatorname{diag}_{i\in I}(\sinh^2g_i),}
 \qquad
 \boxed{C_I(g)\preceq
       [G_I^{-1}+\operatorname{diag}(\sinh^2g)]^{-1}.}
 \tag{5}
\]

Indeed integral_0^1 2g_b tanh(tg_b)/(1-tanh^2(tg_b)) dt=sinh^2g_b. Inversion reverses the order of positive definite matrices. All inverses in this note are FINITE marginal inverses; no inverse of an infinite-volume covariance operator is introduced.

For g=h 1_S with finite h>0 and S subset I, Woodbury rewrites (5) as

\[
 C_I(h1_S)\preceq G_I-
 G_{I,S}[G_{S,S}+\sinh^{-2}h\,\mathbf1_S]^{-1}G_{S,I}.
 \tag{6}
\]

Here bold 1_S means the identity MATRIX on S. The right side is a Gaussian noisy-observation comparator, not an identification of the perturbed Ising measure with that Gaussian experiment.

## 3. Complete plus pins and an iteration that is valid

Taking h to infinity in (6) gives

\[
 \boxed{C_{I\mid\sigma_S=+}\preceq
 G_I-G_{I,S}G_{S,S}^{-1}G_{S,I}.}
 \tag{7}
\]

The covariance on pinned coordinates is zero. A direct one-coordinate calculation also proves (7) from ANY nonnegative-field reference q, with G replaced by C_q. Increase the field only at b by s. Binary reweighting gives

\[
 m_b(s)=\tanh(s+\operatorname{atanh}m_b(0)),\qquad
 c_b(s)=\frac{1-m_b(s)^2}{1-m_b(0)^2}c_b(0).
\]

Integration of (3) from s=0 to infinity consequently gives

\[
 C_{q\mid\sigma_b=+}\preceq C_q-
 \frac{C_q(.,b)C_q(b,.)}{C_q(b,b)}.
 \tag{8}
\]

The rank-one integral is exactly c_b(0)c_b(0)^T/(1-m_b(0)^2), since after changing variable to m it is the integral of 2m/(1-m_b(0)^2)^2 from m_b(0) to 1. After each plus pin the remaining Ising graph has nonnegative fields. Schur complements are monotone: their quadratic form on a remaining vector v is inf_z (z,v)^T C(z,v), so A<=B implies Schur_S(A)<=Schur_S(B). Repeated (8), this monotonicity, and successive minimization give (7) for many pins from q. This is a legitimate matrix iteration, unlike multiplying zero-field scalar fourth-cumulant factors after the reference changes.

Two domain guards are exact. On a three-site path with tanh K=1/2, pinning its endpoints to opposite signs leaves the middle spin unbiased with variance 1, whereas the zero-field Gaussian Schur complement there is 3/5. All-plus pinning instead gives middle variance 9/25. On a single edge with tanh K=1/2, free deletion of one endpoint leaves variance 1; plus conditioning leaves 3/4, exactly the Schur value. Neither mixed-sign pins nor free vertex deletion satisfies the asserted upper bound.

For a finite real source M=sum_i w_i sigma_i, w may now be signed, let V=w^T G_I w and F_S=G_{S,I}w. Define the dimensionless covariance energy

\[
 \mathcal E_{S,h}(w)=\frac{F_S^{\mathsf T}
 [G_{S,S}+\sinh^{-2}h\,\mathbf1_S]^{-1}F_S}{V},
 \quad 0\le\mathcal E_{S,h}(w)\le1.
 \tag{9}
\]

For h=infinity use the zero-noise convention. The bounds (6)--(7) imply

\[
 \boxed{\operatorname{Var}_{h1_S}(M)/V\le1-\mathcal E_{S,h}(w).}
 \tag{10}
\]

For every trial charge a on S the numerator in (9) is at least

\[
 \frac{(a^{\mathsf T}F_S)^2}
 {a^{\mathsf T}[G_{S,S}+\sinh^{-2}h\,\mathbf1_S]a}.
 \tag{11}
\]

This is ordinary positive-matrix Cauchy--Schwarz. No equilibrium measure, inverse-positivity conjecture, or signed GKS comparison is required.

## 4. A dilute set giving an order-one response in the actual critical state

Return to the critical free nearest-neighbour state on Z^3. Fix nonzero f>=0 in C_c^infty(R^3), set w_N(x)=f(x/N), M_N=sum_x w_N(x)sigma_x, V_N=E M_N^2, and

\[
 \chi_N=\sum_{|x|_\infty\le N}G(0,x),\qquad q(r)=G(0,re_1).
\]

The lattice inputs are MMS, q decreasing and q(|x|_1)<=G(0,x)<=q(|x|_infinity), and the d>2 sliding-scale estimate chi_L/L^2<=C chi_l/l^2 for L>=l>=1 at beta_c. They are Proposition 5.1 and Theorem 5.6 of Aizenman--Duminil-Copin, arXiv:1912.07973v4; no four-dimensional triviality theorem is used. They imply fixed-factor susceptibility comparison and chi_N<=CN^2. Critical divergence chi_N->infinity follows, for example, from Duminil-Copin--Panis Theorem 1.8, since G^2<=G for Ising. None of these inputs assumes an exponent.

Choose nested fixed cubes D compactly contained in D' on which f>=a_f>0. For x in ND, x+Lambda_(rho_f N) lies in ND' for a fixed rho_f>0, after rounding at large N. Positivity, the lattice inputs and elementary source counting give

\[
 V_N\asymp_f N^3\chi_N,\qquad
 F_{N,x}:=(Gw_N)_x\ge c_f\chi_N\quad(x\in ND).
 \tag{12}
\]

For the variance upper bound sum over displacements in a containing cube of radius O_f(N). For its lower bound restrict anchors to a plateau cube and displacements to a fixed smaller cube; each displacement has order N^3 such anchors. These are the same source-normalization arguments used previously, reconstructed here rather than assuming a pointwise covariance tangent.

Set

\[
 \ell_N=\lceil\chi_N^{1/3}\rceil,\qquad
 S_N=(\ell_N\mathbb Z^3)\cap ND,\qquad k_N=|S_N|.
 \tag{13}
\]

Because chi_N>=1, chi_N<=ell_N^3<=8chi_N. The upper bound chi_N<=CN^2 ensures ell_N/N->0, and hence

\[
 k_N\asymp_f N^3/\chi_N,\qquad
 \ell_N\to\infty,\qquad k_N/N^3\to0.
 \tag{14}
\]

This deterministic set is chosen using chi_N, not from a sampled spin/current configuration. No algorithm for evaluating the unknown critical susceptibility exactly is claimed.

The crucial packing estimate is an upper bound on the covariance BETWEEN the sparse sites. For x in S_N, its other sites have differences ell_N z. The maximum-norm shell at integer radius k has 24k^2+2<=26k^2 sites. For any decreasing nonnegative q and integers ell,k>=1,

\[
 \sum_{r=(k-1)\ell}^{k\ell-1}(r+1)^2q(r)
 \ge q(k\ell)\int_{(k-1)\ell}^{k\ell}u^2du
 \ge\tfrac13\ell^3 k^2q(k\ell).
\]

Furthermore sum_(r=0)^R (r+1)^2 q(r)<=chi_R: the l1 shell at radius r>=1 has 4r^2+2 sites, each with correlation at least q(r), and lies in Lambda_R. These two facts prove

\[
 \sum_{y\in S_N}G(x,y)
 \le1+78\ell_N^{-3}\chi_{\lceil C_fN\rceil}
 \le B_f<\infty.                                       \tag{15}
\]

The diagonal G(x,x)=1 is retained. The bound is independent of N and of the pin x. It uses the full infinite critical covariance, not correlations in a newly imposed free box of size N.

Now use the trial charge a=1_S in (11). Equations (12)--(15) give

\[
 \mathcal E_{S_N,h}(w_N)
 \ge\frac{c_f^2 k_N\chi_N^2}
 {V_N(B_f+\sinh^{-2}h)}
 \ge\eta_{f,h}>0,                                      \tag{16}
\]

where h>0 is FIXED before N grows; the hard-pin case is included. Decrease eta if necessary so 0<eta<1. Thus the actual perturbed critical state satisfies at every sufficiently large N

\[
 \boxed{\operatorname{Var}_{h1_{S_N}}(M_N)
          \le(1-\eta_{f,h})V_N,\qquad
        |S_N|\asymp_f N^3/\chi_N.}                        \tag{17}
\]

For fixed f this removes a nonvanishing fraction of the original source variance using a vanishing density of field sites, mutually separated by a diverging lattice distance. It is a connected-variance response, not a statement about uncentered second moments or about the original zero-field fourth cumulant.

All uses of (5)--(11) in the infinite state are justified at a fixed N first: fix I=supp(w_N) union S_N, take increasing free outer boxes, and pass their finitely many marginal probabilities. Finite-energy positivity makes G_I and G_SS strictly positive definite, and gives positive probability to the all-plus event. Matrix inversion is then continuous. Finite-field reweighting has a positive denominator. Only after this fixed-set passage is N increased. There is no uniform random-domain or infinite-covariance-inverse limit hidden here.

## 5. Calibration: sparse pins can suppress variance on a Gaussian branch

The energy in (9) is deliberately a Gaussian-compatible comparator. A genuine pair-Ising example shows why (17) cannot by itself prove non-Gaussianity.

Take k disjoint stars, each with one center and m leaves, all edge tanh couplings equal to a fixed t in (0,1), and M the sum of ALL spins. In each star write its center as a fair sign epsilon and its leaves as epsilon xi_j, where the xi_j are independent signs of mean t. Different stars are independent. Put

\[
 a_m=1+mt,\qquad v_m=a_m^2+m(1-t^2),\qquad V=kv_m.
 \tag{18}
\]

Pin the k centers plus. Exactly,

\[
 \operatorname{Var}(M\mid\text{centers}+)=km(1-t^2),\qquad
 \frac{\operatorname{Var}(M\mid\text{centers}+)}{V}\to0
       \quad(m\to\infty).                               \tag{19}
\]

The center covariance matrix is the identity, and each center/source covariance is a_m. The Schur loss is k a_m^2, EXACTLY the actual covariance loss. In fact equality holds in (7) as a matrix: after subtracting center regression, distinct leaves are independent with variances 1-t^2.

The original normalized M nevertheless converges to N(0,1) whenever k->infinity, with m allowed to grow. Each normalized star block has mean zero, variance one, and absolute value at most (m+1)/sqrt(v_m)<=C_t. Its characteristic function at u/sqrt(k) is 1-u^2/(2k)+O_t(|u|^3/k^(3/2)), uniformly in m, by the Taylor remainder. Raising to the k-th power proves the Gaussian limit. The pin density 1/(m+1) tends to zero, and if chi_eff:=V/[k(m+1)], then k is comparable to total_volume/chi_eff as m grows. This example has growing vertex degree and is NOT the fixed cubic lattice or a counterexample to its CFT target.

For the actual set S_N the finite-field perturbation is also not a fixed normalized smooth tilt: using (15),

\[
 h^2 k_N\le\operatorname{Var}_0\left(h\sum_{i\in S_N}\sigma_i\right)
              \le h^2 B_f k_N\longrightarrow\infty.       \tag{20}
\]

The lower bound uses nonnegative correlations, and k_N>=c_fN follows from chi_N<=CN^2. Gaussian convergence of a fixed collection of normalized smooth probes does not control this diverging microscopic tilt or the rare all-plus event.

The positive surplus Schur_S(C_q)-C_(q|S+) is well-defined and nonnegative, but no critical lower bound on that surplus, no likelihood-controlled transfer back to the unperturbed fourth cumulant, and no identification with zero-field deletion damage are established here. Those are extra tasks, not consequences of (17).

## 6. Verification and route decision

The [standalone checker](../checks/check_schur_pinning.py) uses exact finite spin probabilities, rational inverses and exact Schur pivots. It tests (3)--(8), including hidden vertices and positive-field references; noisy-observation/source identities; hard pins versus direct conditioning; mixed-sign and deleted-graph guards; the integer packing estimate; and the star Gaussian-compatible mechanism. The lattice theorem rests on the written argument and the stated primary inequalities, not on finite cubes, synthetic kernels or numerical critical simulations.

This batch changes the high-budget question from an absent response mechanism to a proved all-scale dilute-field covariance response. The star calibration prevents mistaking that response for an O3 solution. After the recent pinning batches, further changes of pin constants or of the Gaussian Schur comparator are not prioritized. Preserve these results and return the next bounded investigation to the independent native scale-normalization/uniqueness problem; reopen amplification only with a controlled excess response or a valid transfer to the original source-weighted current event. All five original obligations remain open. No independent-agent, proof-assistant, all-history audit or literature-priority certification is claimed.
