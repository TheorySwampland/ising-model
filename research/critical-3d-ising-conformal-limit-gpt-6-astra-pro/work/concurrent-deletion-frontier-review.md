# Concurrent deletion interfaces: adopted read-only reviews

Ising 3.3.1, 2026-10-07. These two independently prepared reading reports are retained to make the route decision reproducible. They were first written in scratch during read-only examination of other units; that historical wording in the reports describes their preparation. This file adopts them inside this unit only. No peer file was edited. The root read both reports, independently checked the one-step jump conversion and the cumulative-loss versus jump distinction, and retained their explicit limits of proof review. The reports do not certify every earlier dependency in those units.

The [continuation frontier](continuation-frontier-2026-10-07.md) states the resulting decision. Its [source record](../input/sources/continuation-frontier-2026-10-07.json) pins the peer files. Neither these peer results nor their review labels are premises of the new [fixed-target IIC theorem](iic-fixed-target-localization.md).

## Report A: published HQ and the original-source response criterion

## Published HQ and original-source deletion: review at 36721ad

Date: 2026-10-07. Read-only review for Ising 3.3.1.

All new retrievals in this review use the fixed remote commit
**36721ad31a54f84965e18069de05c8c2c9e664d6** of TheorySwampland/ising-model.
Only this scratch memorandum was written. No repository file was changed.

### Findings

The published -2 proof now supplies the precise full two-source inequality (HQ) required by the previously read 3.3.5 Dirichlet fusion bridge. Its theorem is unconditional for the actual infinite-volume critical free nearest-neighbor Ising state. The earlier failure to retrieve its sources at 731a34c is a historical fact about that older snapshot, not the source status at 36721ad.

The 3.3.4 deletion-transfer theorem supplies a useful quantitative criterion for a positive ORIGINAL normalized fourth deficit. It does not prove that its additional response hypothesis holds. It therefore does not yet give a positive probability of a macroscopic original-variance jump anywhere in the current-deletion lifetime.

### 1. What the published HQ theorem actually proves

Here Q denotes the local trace-free bond vector, not the sourced-current component law Q_w. In the actual critical state, set

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,\qquad
P=I-\frac{\boldsymbol1\boldsymbol1^{\mathsf T}}3,\qquad Q=PK.
\]

The main theorem, equations (30) and (42), proves a bounded ordinary covariance multiplier and constants C<infinity and kappa such that

\[
\kappa\ge\operatorname{sech}^{4}(6\beta_c)>0,\qquad
\|\mathsf F(k)-\kappa P\|
\le C\sum_j(1-\cos k_j)
\quad\text{for almost every }k\in[-\pi,\pi]^3.
\]

Equivalently, for every pair of finite real vector coefficient arrays h,g,

\[
\left|\operatorname{Cov}(Q(h),Q(g))
-\kappa\sum_xh_x^{\mathsf T}Pg_x\right|
\le C\,\mathcal D(Ph)^{1/2}\mathcal D(Pg)^{1/2},
\qquad
\mathcal D(h)=\sum_{x,j}|h_{x+e_j}-h_x|^2.
\tag{HQ}
\]

The complex version follows by real/imaginary polarization, changing at most an absolute constant. The arrays are arbitrary: they may be signed, different on the two sides, and vary in support, size, and shape. This is the full finite-array estimate required by 3.3.5. It is not merely a bound for a fixed smooth scaling profile.

No scalar field-law limit, Gaussian premise, stronger two-point power bound, continuum rotation, or critical-exponent identification is assumed.

#### Proof points independently checked

The main proof through equation (46), and the corresponding core review, were read. The following were reconstructed from the displayed formulas:

1. The existing signed-profile variance theorem extends to the centered symmetric differences S_ij=K_i-K_j and hence to the bounded positive matrix multiplier on Ran P. Symmetrization gives axial evenness component by component.
2. Actual site and bond RP yield a positive translation contraction. A source centered at normal layer one has support in layers zero through two, so its Hausdorff sequence starts at covariance lag two, not at lag zero.
3. The high/low spectral split yields an axiswise Poisson part plus a remainder with derivative bounded by 50C_a sin(omega). The correction has the necessary minus sign. Positive mollification establishes the essential corner limit without assigning an arbitrary value to a null fiber.
4. The diagonal reflection calculation retains the index-two sublattice, its factor 1/2, and the high-momentum alias. Evenness and the bounded second derivative near pi remove that alias at quadratic cost. Passing through good nonzero tangential fibers avoids assuming the zero fiber is good.
5. The missing third coordinate is supplied by the common positive matrix correction and u_ij=u_il-u_jl. It is not inferred from three unrelated scalar estimates. Uniform pair bounds pass to the specified closed-octant representative before the axis argument.
6. Parseval and Fourier Cauchy--Schwarz give the exact two-array Dirichlet estimate. The finite-energy lower bound uses two finite-set DLR conditionings on the bipartite lattice; its positive coefficient belongs to ordinary covariance.

These checks found no additional unproved hypothesis at the interface. They are a mathematical review, not a formal verification or a new reconstruction of every earlier source theorem used for the initial variance bound.

#### Source convention and reflection scope

For strict positive-half support, including all local bond endpoints, the contact term in (HQ) vanishes exactly between a source and its reflection. Equations (43)--(46) give

\[
0\le\|Q(h)\|_\theta^2\le C\mathcal D(Ph),
\]

and consequently the following unnormalized squared OS norm upper bounds for a fixed positive physical gap:

| Convention | Profile class stated in the source | Upper bound |
|---|---|---|
| Symmetric centered stencil | Fixed C_c^1 profile | O(N) |
| Midpoint, explicitly centered | Fixed C_c^2 profile | O(N) |
| Common-anchor outgoing difference | Fixed C_c^1 profile | O(N^2) |

The midpoint-to-symmetric coefficient error is O(N^-2), while the outgoing error is only O(N^-1). The main proof estimates these as physical bond polynomials and retains their different variance costs.

The positive kappa is a contact coefficient. It does not give a lower bound for a separated reflected norm or for the scalar-packet response. The covariance limit of N^-3/2 Q(h(. /N)) is a nonzero contact distribution; that statement alone does not establish a Gaussian field law, higher-moment convergence, or moment identification for arbitrary weak limits.

The axial supplement was inspected for its statement and scope, rather than reaudited through all equations (47)--(60). It adds canonical axial quadratic coefficients and a transverse-first reflection estimate. It explicitly does not give a joint o(|k|^2) remainder, a compact three-dimensional source improvement beyond O(N), or a new nonzero mixed response.

### 2. Consequence for the previously conditional 3.3.5 bridge

The defining stencil, projection, covariance convention, and full finite two-array quantifier in (HQ) agree with 3.3.5's dirichlet-fusion-transfer.md. That bridge was previously read in full. At the present commit its blob is unchanged.

Thus its sole previously unverified new premise can now be supplied by the published theorem reviewed above. The combined result gives actual critical-lattice bounds

\[
|\operatorname{Cov}(Q_i(x),Q_j(y))|
\le C(1+|x-y|_\infty)^{-5},
\qquad
|\operatorname{Cov}(Q_i(x),B_j(y))|
\le C(1+|x-y|_\infty)^{-7/2},
\]

with the bridge's fixed-order integer difference extensions.

All of that bridge's limitations remain: arbitrary two-spin insertions require its common three-normal separation geometry; the orders and directions are fixed before the distance threshold; there is no uniform analytic radius; and the improved Q-Q exponent is not automatically an outgoing d_ij-d_kl estimate. The exact outgoing stencil contains additional first differences of bond energies.

This is a logical combination of two published proofs. It does not mean that the older 3.3.5 file's historical conditional-status paragraph has already been edited.

### 3. The new deletion-transfer criterion

The entire 3.3.4 main proof and its review were read. It works with the actual infinite critical state and a fixed original source

\[
w_{N,x}=g(x/N)^2,\qquad
0\ne g\in C_c^\infty,\quad g\ge0.
\]

Uniform assertions apply to integers N>=N_g, where the sampled source is nonzero and its support has the stated physical margin. Write

\[
M_N=\sum_xw_{N,x}\sigma_x,\quad
V_N=E M_N^2,\quad F_{N,x}=E(M_N\sigma_x),\quad
\delta_N=-\kappa_4(M_N)/(2V_N^2).
\]

The inherited matrix is

\[
L_{xy}=-\kappa_4(M_N,M_N,\sigma_x,\sigma_y)/(2V_N).
\]

The DSS signed-field covariance maximum gives L positive semidefinite through its finite-field Hessian. Lebowitz gives entrywise nonnegativity, and repeated-spin identities give L_xx=F_x^2/V. With D_xx=sqrt(w_x/F_x), A=DLD has trace one and

\[
A\succeq0,\qquad \operatorname{Tr}(A^2)\le\delta_N.
\]

This does not use deterministic Loewner monotonicity under a particular deletion.

Only the deterministic spectral operator is placed in an auxiliary Dirichlet box:
H_N=N^2 Delta^D. The spin law remains the original infinite-volume state. For 0<s<=1 and J_N,s(x,y)=-(H_N^s)_xy>=0 off the diagonal, define

\[
C_N(x,y)=\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)\ge0,
\]

\[
\mathcal T_{N,s}=
\frac1{2V_N}\sum_{x\ne y}J_{N,s}(x,y)
\sqrt{\frac{w_{N,x}w_{N,y}}{F_{N,x}F_{N,y}}}\,C_N(x,y).
\]

The sum is ordered. Its weights are frozen at the original source and original state. The new actual inequality, equation (4.7), is

\[
\boxed{\delta_N\ge c_{g,s}(1+\mathcal T_{N,s})^{-3/(2s)}.}
\]

The proof combines a trace-one spectral/Jensen estimate with the exact signed decomposition

\[
A=\frac{uu^{\mathsf T}}V-\frac{DCD}{2V},\qquad
u_x=\sqrt{w_xF_x},
\]

and a uniformly bounded geometric Dirichlet energy of u. The nonpositive off-diagonal entries of H_N^s turn the displayed minus sign into the positive response term. The geometric bound uses the original positive-probe variance comparisons and a reverse triangle inequality for sqrt(F_x); it does not assume an unknown power law or differentiability of G.

#### What remains an unproved hypothesis

Any one of the following would close a positive deficit criterion:

- Uniform boundedness of T_N,s for one fixed s>0.
- A uniform positive bracket at one fixed t>0 in equation (5.6):
  \[
  \delta_N\ge c_Rt^{3/2}
   [1-C_gt-\mathcal F_N(t)/2]_+^2.
  \]
- A uniform positive-exponent small-time bound F_N(t)<=C t^gamma.
- The stronger normalized fusion bound, equation (6.1),
  \[
  \eta_N(x,y):=\frac{C_N(x,y)}{F_{N,x}F_{N,y}}
  \le C\min\{(|x-y|/N)^\alpha,1\},\qquad 0<\alpha\le2.
  \]

None is proved in this source. The last one would bound T_N,s for 0<s<alpha/2 by a direct killed-walk subordination argument.

For a branch delta_Nj -> 0, the paper proves divergence of every positive fractional response, and an explicitly ordered saturation:
first N_j -> infinity at fixed t>0, then t -> 0, gives F -> 2; reversing the limits gives zero. Individual finite-source continuity does not exclude that behavior.

If a response bound is eventually uniform in all N, every existing block-variance tangent is non-Gaussian. If it holds only on an unbounded subsequence, it gives at least one non-Gaussian tangent and the tangents along that subsequence. Neither case would itself prove fixed-power normalization, full-field uniqueness, or high-order Möbius covariance.

### 4. Relation to the variance-clock jump target

The new criterion supplies no unconditional uniform d>0 with delta_N>=d, and hence no unconditional positive lifetime jump probability.

There is a simple conditional interface with the clock already under study. In every finite outer box, the first complete sourced-plus-vacuum deletion has

\[
J_0=\frac{V_{\rm original}-V_{\rm remainder}}{V_{\rm original}}\in[0,1],
\qquad E J_0=\delta.
\]

If one of the new response criteria established delta_N>=d>0 uniformly, then with epsilon=d/2,

\[
P(\max_j J_j\ge d/2)\ge P(J_0\ge d/2)
\ge \frac{d/2}{1-d/2}=\frac{d}{2-d}.
\]

The same lower bound passes as a liminf through the fixed-source free outer exhaustion, since the original second and fourth moments converge. Thus a successfully closed response criterion would already force a first-deletion jump, and consequently a lifetime jump. It is not a new proof of the missing response hypothesis.

HQ does not supply that hypothesis. It controls the centered trace-free local bond vector. The deletion criterion involves the positive scalar even-channel covariance of a growing M_N^2 with every relevant sigma_x sigma_y, divided by the original F_xF_y. In particular, scalar trace response, nonlocal pairs, source weighting, and the required uniform microscopic fusion gain are absent from the HQ conclusion. A positive contact coefficient cannot be substituted for any of these quantities.

### 5. Frontier wording that should change

Replace a present-tense statement that HQ is unavailable or only reported in the forum with: the -2 full-array contact-subtracted gradient bound is now published and has been checked at 36721ad. Keep the 731a34c 404 only in dated provenance.

The previously conditional symmetric-Q fusion bridge now has its stated new input available. Its stronger point bounds can be recorded as a combined actual theorem with the stencil and fixed-order restrictions retained.

Keep the original non-Gaussian amplitude, stress N/F lower-response issue, and macroscopic original-variance jump probability open. Record 3.3.4 deletion-transfer as a quantitative criterion and a Gaussian-branch saturation theorem, not an unconditional positive-deficit theorem.

The 3.3.4 status file itself preserves its older, weaker outgoing o(N^3) result and historically reports the then-unavailable peer HQ source. Those passages describe its publication-time reading boundary. They do not supersede the now-readable stronger peer proof.

### 6. Fixed source records

All links below are at commit 36721ad31a54f84965e18069de05c8c2c9e664d6.

| Source | Blob | Reading/checking scope |
|---|---|---|
| [-2, msg/anisotropic-contact-covariance.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) | b40f98171767a6d13992d307873b901de4184b8b | Main proof (1)--(46); axial supplement statement and limitations |
| [-2, msg/anisotropic-contact-covariance-review.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md) | 25723314cc9e57e100a8c8f8433086dcbe091f7b | Complete core review through (46) |
| [3.3.4, work/deletion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md) | b66744db36854cf9c1e79ea23b843d9969c9b0c5 | Full main proof and scope |
| [3.3.4, work/review-deletion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-deletion-transfer.md) | c02e9e0e88d25c864d01ad16097165209756e694 | Full review |
| [3.3.4, output/status.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/status.md) | cb7bd2a4f456a99e8da811e999b8f57575e4aa11 | Opening scope and Sections 12--14 |
| [3.3.5, work/dirichlet-fusion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/36721ad31a54f84965e18069de05c8c2c9e664d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md) | a51e8ffcc5823000693a74635c7f653fd8845463 | Previously read full proof; unchanged blob reconfirmed at 36721ad |


## Report B: actual history and lattice dissipation

## Read-only audit of Ising 3.3.2 batch 19: horizon and dissipation

Date: 2026-10-07. Reviewer: survey_early. Repository snapshot: **3a82d7c8b77aa04006ef700a4a708bc7219d0a7c** (batch-19 commit 091f624d is included). All files were fetched through the GitHub connector at this ref. No repository file was modified for this task.

### Verdict

The batch provides unconditional finite-source lower bounds and a useful all-order Gaussian dissipation identity. It does **not** prove a positive scale-uniform probability of a macroscopic jump measured in the **original initial variance**, either during a bounded horizon or over the complete lifetime, for the original fixed smooth/Gaussian critical source. It therefore does not supply the missing non-Gaussian fourth-defect amplitude.

It is more precise to say “a vanishing source-dependent lower bound and an unresolved normalization balance” than to describe every result as conditional on a positive defect. H8 is unconditional, but its scale is \(1/\gamma\), where \(\gamma=V/W^2\le\delta\). The dissipation statements are unconditional identities, but their two main terms have no controlled difference.

### Sources actually read

All paths below have prefix
`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/`.

| Path | Git blob | Reading scope |
| --- | --- | --- |
| work/true-deletion-horizon.md | b3821c8aba4263f28fd7b7e0d9e748d979b0797a | Complete Sections 1–7, H1–H35. |
| work/review-true-deletion-horizon.md | 32b25db90d51e6dfcaaf61d1229bd0c48c3af815 | Complete review. |
| work/lattice-deficit-dissipation.md | 787a49a5d5a88e361ecab75806f2f246ed63573f | Complete Sections 1–8, RD1–RD41. |
| work/review-lattice-deficit-dissipation.md | e711b9dc417b930ede5fb650c61b39a76333d9cb | Complete review. |
| work/gaussian-dissipation-sign-gap.md | 7efc506510c3527211e8311af8ddf42653f2c97a | Complete GS1–GS12. |
| work/gaussian-pinning-residual.md | 0c6f58edae860f97418ff68417417b3cfd7210f9 | AP1–AP15, AP23–AP47 and AT1–AT11; in particular the AP5–AP6 premise and AP36–AP39 derivation relevant to H34. |

The saved read cache and source-pins.json are in this directory. The pinned annealed D-supermartingale proof was independently audited earlier. The finite-tilt positive-field Loewner/operator input was independently audited in the preceding batch. The present audit reconstructs the new deductions; it does not claim to reprove every old primary result supporting the Binder and susceptibility bounds in AP36.

### 1. Actual deletion lower bound: correct and compatible with small defect

With the original weights restricted to every remainder, define \(W=\sum w\), \(F=Gw\), \(V=w^TGw\), \(D=3V^2-E M_w^4\), \(\delta=D/(2V^2)\), \(\gamma=V/W^2\). The full sourced-plus-vacuum component has exact occupancy

\[
Q_w(x\in K)=F(x)^2/V. \tag{H4}
\]

The normalizer is the actual pair-source variance, including repeated formal marks. Ordinary spin GKS gives, for a deterministic hole,

\[
V(A)-V(A\setminus K)\ge\sum_{x\in K}w_xF_A(x).
\]

After exact occupancy and weighted Jensen,

\[
E_Q\Delta V\ge V(A)^{-1}\sum_xw_xF_A(x)^3
\ge V(A)^2/W(A)^2.
\]

Combining with \(E_Q\Delta V=D(A)/(2V(A))\) gives the genuine but source-dependent lower bound \(\delta\ge\gamma\). With \(v_j=EV_j\) and decreasing source mass,

\[
v_{j+1}\le v_j-v_j^2/W^2,\qquad
EV_m\le V/(1+m\gamma),\quad
E(1-V_m/V)\ge m\gamma/(1+m\gamma). \tag{H8}
\]

The reciprocal recursion, zero absorption, and exceptional \(v_j=W^2\) case are treated correctly. H10's potential recursion also has the correct constant 2 in its reciprocal-square bound. H11's nonnegative supermartingale \(W_j^2+\sum_{i<j}V_i\) gives

\[
E\tau_a\le[(1-a)\gamma]^{-1}.
\]

The retained square-variance estimate gives the opposite lower order \(E\tau_a\gtrsim_a1/\delta\) as \(\delta\to0\), without the invalid step \(E\sum_{j<\tau}D_j\le D_0E\tau\).

For the actual dense source, \(W_N\asymp N^3\), \(V_N\asymp N^3\chi_N\), so \(\gamma_N\asymp\chi_N/N^3\). H8 needs \(m\asymp1/\gamma_N\) for constant cumulative loss. To contradict the upper loss \(E\ell_m\le2m\delta_N\) one would need \(m\delta_N\to0\) and \(m\gamma_N\gtrsim1\), impossible because \(\delta_N\ge\gamma_N\). Choosing a longer count does not create a jump lower bound.

### 2. Sparse-source sharpness is inside the critical model, but uses a different source family

H16–H23 place \(n\) unit source marks far apart in the **same original critical cubic state**, with pair correlations at most \(\varepsilon_n=n^{-6}\). GKS keeps that bound valid on all induced remainders.

If \(k\) marks survive, \(k\le V_A\le k[1+(k-1)\varepsilon_n]\) and \(1\le F_A(x_i)\le1+(k-1)\varepsilon_n\). Exact occupancy bounds the probability of removing at least two marks in a step by \(3k\varepsilon_n\). At most \(n\) steps are possible. Thus with probability at least \(1-3n^2\varepsilon_n\), exactly one mark is removed at each step and

\[
\max_{j\le n}|V_j/V_0-(1-j/n)|\le n\varepsilon_n.
\]

The repeated-spin expansion H20 is correct:
\(EM^4=3n^2-2n+(12n-16)S_2+24S_4\).
Lebowitz/GKS give \(D_0=2n+O(n^{-4})\), \(V_0=n+O(n^{-4})\), hence \(\delta_n=1/n+O(n^{-6})\).

This is a useful actual-model example of complete cumulative erosion with many small jumps. On its high-probability event each normalized jump is at most \(1/n+2n\varepsilon_n\), which tends to zero. It cannot supply the missing positive macroscopic-jump event. Its separated-spike sources are not one fixed smooth profile \(f(x/N)\), so it is not a counterexample to the original target.

The finite outer-box statements are uniform. The manuscript only takes subsequential limits of bounded finite-history statistics at fixed source and horizon; it does not assume a unique infinite random-deleted-domain history.

### 3. Surviving-pair covariance response: exact reformulation, no new positive amplitude

H28 splits the deterministic loss into direct source removal \(J_A(K)\) and a nonnegative surviving-pair covariance decrease \(C_A(K)\). With

\[
s_A=\frac{\sum_xw_xF_A(x)^3}{V(A)^2},\qquad
\Gamma_A=\frac{E_Q C_A(K)}{V(A)},
\]

the sharp interval is

\[
s_A\le\delta_A-\Gamma_A=E_QJ_A(K)/V(A)\le2s_A. \tag{H30}
\]

The activity formula H31 has exactly \(V(A)^2Z(A)^2\) in the denominator: one variance from the native source law and one from relative loss. This was checked directly. H32 is the old pinned-GHS third-cumulant row identity with factor \(1/(2V^2)\); it is correctly distinguished from the pure surviving-pair response.

For the initial fixed Gaussian source, \(s_N\le C\chi_N/N^3\le C/N\), and therefore

\[
0\le\delta_N-\Gamma_N\le C/N. \tag{H33}
\]

The optional relative integral H34 follows from AP5–AP6, whose proof uses the old rate \(N^{3/4}\log(2+N)B_N\to\infty\) and \(\chi_N\le CN^2\). It is not a scale-independent lower bound on \(B_N=2\delta_N\). H35 carries the source-removal error uniformly to genuine remainders with \(V_A\ge(1-a)V_N\), by GKS and the actual denominator.

These bounds identify \(\Gamma_N\) with the existing defect up to a small error. They do not make \(\Gamma_N\) or \(\delta_N\) uniformly positive and do not turn an expected loss into a lower probability for a fixed positive jump.

H24's proposed contraction of \(D/V\) remains explicitly unproved. H26 is an exact symmetrization with an extinction term; H27's negative activity contribution blocks a termwise ordering argument, not the full conjecture. Even a proof would change a factor in the horizon, not its source-uniform order.

### 4. Raw all-order dissipation: proof and normalization both retained

For \(\mathcal F(h)=\tfrac12\langle h,Gh\rangle-\log E e^{M_h}\), the signed-test Hessian is \(G-C_h\). The previously audited positive-field Loewner theorem makes it positive semidefinite when \(h\ge0\). This proves positive-cone convexity and integer-translation source-convolution contraction.

The opposite-direction Bregman divergences combine into one Hessian integral of weight 1, not 2. Thus for the rate-one-per-neighbor lattice generator,

\[
D\mathcal F(h)[\Delta_dh]=-\mathscr D(h),\qquad \mathscr D(h)\ge0.
\]

For a variance-normalized heat source the exact equation is instead

\[
\partial_sH_s(z)=\lambda_sD_s(z)-\mathscr D(|z|f_s).
\]

The positive normalization compensation is essential; raw contraction is not normalized contraction.

For the original sampled Gaussian, RD18–RD22 correctly subtract the variance component of \(E_N=N^2(\Delta_c-\Delta_d)f_N\):
\(r_N=E_N-\langle f_N,GE_N\rangle f_N\),
\(\lambda_N=c_N+\langle f_N,GE_N\rangle\),
\(\operatorname{Cov}_0(X_N,M_{r_N})=0\).

The envelope \(1<\alpha<\sqrt2\) and identity \(w_{\alpha N}^2/w_N=w_{\beta N}\), \(\beta^2=\alpha^2/(2-\alpha^2)\), justify the actual endpoint \(L^2(\nu_N)\) domain. The central-difference coefficient, positive alias-complete Fourier variance comparison, and \(N^{-2}\) residual order are correct.

UC11 plus positive-form Cauchy–Schwarz and the scalar Lee–Yang bound yield

\[
\partial_{\log N}H_N(z)
=\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)+\epsilon_N(z),\qquad
|\epsilon_N(z)|\le CN^{-2}|z|^4B_N. \tag{RD32–34}
\]

No lower limiting \(B_N\) is needed for this Binder-relative error estimate.

### 5. Logarithmic deficit interface and exact missing sign

The Lee–Yang product gives \(H=\sum[x-\log(1+x)]\) and \(D=2\sum x^2/(1+x)\). Direct differentiation verifies

\[
2H\le D\le4H,\qquad
H_N(z)\ge\frac{B_Nz^4}{24(1+z^2\sqrt{B_N/12})}.
\]

The constants 2, 4 and 24 in RD39–40 are correct. Since \(0<B_N\le2\) at each finite scale, RD41 follows:

\[
\partial_{\log N}\log H_N(z)
=\lambda_ND_N(z)/H_N(z)-N^2\mathscr D(|z|f_N)/H_N(z)
+\eta_N(z),\quad|\eta_N(z)|\le C_ZN^{-2}.
\]

The integrable residual removes only the explicit lattice/continuum source error. It gives no sign, absolute integral, or tail-Cauchy control for the difference of the two principal terms.

GS1–GS3 express that exact missing quantity as the centered radial cross-response \(z^2\langle a_N,A_{N,|z|}1\rangle_{\nu_N}\), up to the known error. PSD of \(A\), even reflection symmetry, and an upper operator bound do not give a sign to this cross term. The complete real-tilt variance lower bound gives an **upper** bound on dissipation, so its direction does not fill the gap.

At fourth order the missing lower comparison is \(d_N\ge c_NB_N/3\) modulo an appropriate integrable relative error. AP4–AP8 isolate \(d_N=P_N+R_N\), with \(\int P_N/B_N<\infty\), but the positive residual \(R_N/B_N\) is only bounded above and has long-time average constraints; no needed pointwise lower bound or positive-part integrability is proved.

The hypothetical GS12 would make the positive variation of each fixed-tilt \(H_N(z)\) integrable. Together with nonnegativity it would imply scalar convergence, but still allow a zero limiting deficit. Its separate fixed-\(z\) error hypothesis cannot be sent to \(z\to0\) without uniformity. The manuscript correctly states this caveat.

### Consequence for the current 3.3.1 route

These are reusable exact interfaces, especially H30–H35 and RD32–41. They do not complete the critical geometry input for the 3.3.1 complete-lifetime variance-clock certificate. The unresolved tasks remain a positive macroscopic original-variance jump probability or another uniform defect lower bound, and separately the fixed-power, full-field, OS/clustering and conformal obligations. No new contradiction with a slowly Gaussianizing fixed smooth source was found.
