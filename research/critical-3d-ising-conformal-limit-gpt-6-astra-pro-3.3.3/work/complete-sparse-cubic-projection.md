# Complete sparse cubic projection along one actual Ising law

2026-10-07, Ising 3.3.3, root investigator. SC1–SC40 have passed a [complete non-author review](review-complete-sparse-cubic-projection.md). The root read the entire revised author manuscript and all 682 review lines. The theorem below is conditional on the explicit two-point premises (P), (R) and the selected actual law described in §1. It combines finite Gram and random quadrature estimates with that same law's point kernels. It does not prove the original fixed-power, non-Gaussian conformal scaling limit.

## 1. Statement, experiment and exact scope

Use the prescribed infinite free critical state of the zero-field unit-coupling nearest-neighbor Ising model on Z³. Finite expectations E_N are in its free outer boxes. Assume

\[
0\le G_\infty(x,y)\le C_P(1+|x-y|_\infty)^{-p},
\qquad 1<p<3/2,
\tag{SC1-P}
\]

and, along a specified sequence of real meshes a↓0,

\[
c^2a^{-p}G_\infty(x,y)\longrightarrow |ax-ay|_2^{-p}
\quad\text{locally uniformly off the diagonal},\qquad c>0.
\tag{SC2-R}
\]

Choose one actual joint fixed-power body/plane law μ along a subsequence of those meshes, as in CP §2. That law and its original separated point kernels are fixed for every subsequent order, test and intensity. No further subsequence is selected below. Every finite free-box limit N→∞ is taken first.

Fix a real bulk test f∈C_c^∞((0,∞)×R²), with a positive normal support gap, and put

\[
X_a=c\,a^{3-p/2}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
\qquad X=\Phi(f).
\tag{SC3}
\]

Choose fixed α>0 and nonzero ρ∈C_c^∞(R²), ρ≥0, and a fixed rectangle K with a margin around its support. Observe an independent mask in the plane, independent also of the spins:

\[
P_B(z\in B)=\pi_{a,z}
=1-e^{-\alpha c^2a^{2-p}\rho(az)},\qquad
b_a=a^{p/2}/c,\quad 0<a\le1/2.
\tag{SC4}
\]

Plane cells are C_{a,z}=a(z+[0,1)²). Let ℓ_a(x) be their coordinatewise floor label, let f_a be the analogous sampled step function on three-dimensional cells, and define the plane step profile ρ_a on C_{a,z} by ρ_a=π_{a,z}/(αc²a^{2−p}). Then b_a²π_{a,z}=αa²ρ_a and ρ_a→ρ uniformly. These conventions apply to every subsequent cell kernel and exact sum.

At each realized mask, let L^{(3)}_{a,N,B} be the orthogonal projection of X_a onto the complete span of all σ_i and σ_iσ_jσ_k with i,j,k distinct in B. All coefficients may depend on the entire mask and the known finite Gibbs law. They do not additionally depend on observed spin values. This is also the best polynomial of total degree at most three: the constant and quadratic sectors are even and hence orthogonal to the odd target and odd features in the zero-field law.

Write

\[
\mathcal Q^{(3)}_{a,N}
=E_B E_N|L^{(3)}_{a,N,B}|^2.
\tag{SC5}
\]

Use H=L²(ρ dz), H₃=Sym³H with its ordered-product norm, and the same-law noisy record

\[
A(g)=\alpha\,\tau(\rho g)+\sqrt\alpha\,W_\rho(g),
\quad W_\rho\perp(\Phi,\tau),\quad
V=\operatorname{Cov}A=\alpha I+\alpha^2C,
\tag{SC6}
\]

where C has kernel |x−y|⁻p with measure ρ(y)dy. Define the bounded continuous feature map constructed in CG,

\[
\mathcal F_\alpha(g,h)
=A(g)+\frac16:A^{\otimes3}:_V(h),\qquad
\Gamma_\alpha=\mathcal F_\alpha^*\mathcal F_\alpha.
\tag{SC7}
\]

Normal ordering uses the complete V, including the noise term. The factor 1/6 is in the feature map, not in the ordered norm of H₃.

**Theorem.** Under SC1–SC4 and the selected actual law,

\[
\boxed{\quad
\lim_{a\downarrow0}\lim_{N\to\infty}\mathcal Q^{(3)}_{a,N}
=\mathcal Q^{(3)}_\alpha
:=\langle\mathbf b_f,\Gamma_\alpha^{-1}\mathbf b_f\rangle,
\quad \mathbf b_f=\mathcal F_\alpha^*X.
\quad}
\tag{SC8}
\]

The mesh limit here and throughout the theorem is along the fixed law sequence. The right side is the explained variance in the closed space of all finite smooth-test odd polynomials of degrees one and three in A. It is not the full nonlinear posterior energy. Both the source vector and the Gram are identified explicitly below.

The exact weak-noise limit of the complete cubic improvement is

\[
\boxed{\quad
\lim_{\alpha\downarrow0}\alpha^{-3}
\left(\mathcal Q^{(3)}_\alpha-\mathcal Q^{(1)}_\alpha\right)
=\frac16\|d_f\|_{H_3}^2,\qquad
\mathcal Q^{(1)}_\alpha=\alpha\langle v_f,(I+\alpha C)^{-1}v_f\rangle.
\quad}
\tag{SC9}
\]

Here v_f is the body-to-plane covariance density and d_f is the body-to-three-plane fourth-cumulant density. Their definitions and integrability are part of the proof. This formula does not prove that d_f is nonzero for the actual critical law.

## 2. Same-law kernels and the body source

### 2.1 What the existing point-kernel theorem supplies

CP3 proves, under the same (P), (R) sequence,

\[
[c a^{3-p/2}\Gamma_{\lfloor a^{-1}\rfloor}]^2
\longrightarrow
\int_{[0,1]^3\times[0,1]^3}|x-y|^{-p}\,dx\,dy
\in(0,\infty).
\tag{SC10}
\]

Thus the selected fixed-power law is a fixed positive scalar multiple of an actual block-normalized tangent. AS16 applies to every moment order on every compact subset of the separated configuration space, including coplanar configurations. It gives local uniform convergence of the original cellwise point kernels on this already selected sequence. This is a stronger input than weak moment convergence; the latter alone is not used to justify a strong kernel limit.

For the infinite-state planar cell kernels define

\[
u_{4,a}=c^4a^{-2p}U_{4,\infty},\qquad
u_{6,a}=c^6a^{-3p}U_{6,\infty}.
\]

The cumulant expansions and AS16 give their local uniform convergence off all diagonals to the same law's u₄ and u₆. The NK four-cycle and six-cycle squared majorants are common to every real mesh. Their integrability on a fixed enlarged plane window K_+ gives

\[
\boxed{
u_{4,a}\to u_4\text{ in }L^2(K_+^4),\qquad
u_{6,a}\to u_6\text{ in }L^2(K_+^6).
}
\tag{SC11}
\]

The first requires p<3/2, and the second requires p<5/3. Both apply in SC1's range. This follows by dominated convergence with the common squared envelopes, not by extracting an additional L² subsequence.

These are full trace cumulant densities. For completeness, the finite even moment kernel is bounded by the Wick sum of two-point kernels. Each pairing uses disjoint formal labels, and its planar singularity has integrable power p<2. The same cellwise inequality used by NK therefore supplies an integrable majorant for the moment Riemann sums, including all repeated lattice labels. Removing the pair-diagonal neighborhoods and then using AS16 identifies the plane moment kernels with the actual trace moments; the omitted integrals tend to zero. Cumulant subtraction then gives precisely u₄ and u₆, with no additional contact distribution. The bulk/plane case below has a fixed normal gap and is easier across the two supports.

### 2.2 The two source functions and their actual lattice versions

Define

\[
v_f(z)=\int_{\mathbb R^3}f(x)|x-(0,z)|^{-p}\,dx,
\]
\[
d_f(z_1,z_2,z_3)
=\int_{\mathbb R^3}
f(x)u_4(x,(0,z_1),(0,z_2),(0,z_3))\,dx.
\tag{SC12}
\]

The first function is smooth and bounded on K_+. The second is initially defined for three distinct plane points. It has a canonical L²(K_+³) extension up to null sets, as follows.

Let k_{ij}=|z_i−z_j|_∞⁻p. The body support is a positive distance from the plane. The finite four-point minimum-pairing inequality, multiplied by c⁴a⁻²p, therefore gives uniformly for all sufficiently small meshes and all finite containing free boxes

\[
|\mathfrak u_{4,a,N}(x,z_1,z_2,z_3)|
\le C_{f,K}\min\{k_{12},k_{13},k_{23}\}
\tag{SC13}
\]

on the body cells where f_a is supported. Here \(\mathfrak u_{4,a,N}\) uses a three-dimensional cell for its first argument and plane cells for its other three; all values still come from the same finite law. The body-to-plane two-point factors are uniformly bounded after rescaling. The planar factors obey the same cellwise power domination even when two lattice labels coincide.

Squaring the minimum is bounded, for example, by k₁₂k₁₃. Its integral over K_+³ is finite for p<2: integrate z₂ and z₃ independently at a fixed z₁. Integrating |f_a| over its fixed compact body support supplies only a fixed factor. Consequently the functions

\[
v_{f,a}(z)=b_a^{-1}E_\infty[X_a\sigma_{(0,\ell_a(z))}],
\quad
d_{f,a}(\mathbf z)=b_a^{-3}
\kappa_{4,\infty}(X_a,\sigma_{(0,\ell_a(z_1))},
\sigma_{(0,\ell_a(z_2))},\sigma_{(0,\ell_a(z_3))})
\tag{SC14}
\]

are well defined as plane-cell step functions. Their exact sum forms are

\[
v_{f,a}(z)=\int f_a(x)g_a(x,(0,z))\,dx,\qquad
d_{f,a}(\mathbf z)=\int f_a(x)\mathfrak u_{4,a}(x,\mathbf z)\,dx.
\tag{SC15}
\]

For example b_a⁻³ times the coefficient c a^(3−p/2) in X_a is c⁴a^(3−2p), exactly the three-dimensional cell volume a³ times the fourth point-kernel normalization.

For distinct plane points, the compact body support stays in a separated four-point configuration. AS16 and uniform convergence of the sampled smooth f give convergence of the integrals in SC15. The common squared bound just proved then yields

\[
v_{f,a}\to v_f\ \text{uniformly on }K_+,\qquad
d_{f,a}\to d_f\ \text{in }L^2(K_+^3).
\tag{SC16}
\]

This proves in particular d_f∈H₃. The same bounds and fixed-test moment passage identify its integrals with the actual mixed cumulants of X and the trace.

## 3. The continuous Gram and its complete source

Use the same-law operators

\[
U_{1,3}:H_3\to H,\quad
U_{2,2}:H^{\otimes2}\to H^{\otimes2},\quad
U_{3,3}:H_3\to H_3
\]

obtained by splitting u₄ and u₆ into one/three, two/two, and three/three variables, with measure ρ dz on each coordinate. SC11 and boundedness of ρ make them Hilbert–Schmidt. Let \(\mathsf S_3\) be symmetrization and \(B_\alpha=I+\alpha C\). CG's explicit Gram is

\[
\Gamma_\alpha=
\begin{pmatrix}V&K_\alpha\\K_\alpha^*&D_{3,\alpha}\end{pmatrix},
\quad
K_\alpha=\frac{\alpha^4}{6}U_{1,3},
\tag{SC17}
\]
\[
D_{3,\alpha}
=\frac16V^{\otimes3}\big|_{H_3}
+\frac{\alpha^4}{4}\mathsf S_3(V\otimes U_{2,2})\mathsf S_3\big|_{H_3}
+\frac{\alpha^6}{36}U_{3,3}.
\tag{SC18}
\]

The factors arise from six fully crossing Gaussian pairings, nine covariance-times-fourth-cumulant terms, and one sixth cumulant, divided by 36. The trace need not be Gaussian.

CG constructs the bounded feature map on the smooth finite tensor core before extending it to all H⊕H₃. Conditioning on the independent noise and integrating out the centered spin-flip trace gives the exact identity

\[
E[\mathcal F_\alpha(g,h)\mid W_\rho]
=\sqrt\alpha W_\rho(g)+\frac{\alpha^{3/2}}6I_3(h).
\]

The first and third Gaussian chaoses are orthogonal, and E I₃(h)²=6||h||². Hence

\[
\Gamma_\alpha\succeq M_\alpha
:=\operatorname{diag}(\alpha I,\alpha^3I/6)>0.
\tag{SC19}
\]

Thus the full inverse exists and the feature image is closed. No microscopic uniform raw Gram bound is needed or valid.

The target source is exactly

\[
\boxed{\quad
\mathbf b_f=(\alpha v_f,\ \alpha^3d_f/6).
\quad}
\tag{SC20}
\]

Indeed E[XA(g)]=α E[Xτ(ρg)]. In E[X:A³:_V], all three covariance pairings cancel against the full V subtractions; the remaining cumulant is α³ times the body/three-trace cumulant. The independent W has no mixed higher cumulant with X.

It is useful to work in the equivalent coefficient metric

\[
\|(g,h)\|_\alpha^2
=\alpha\|g\|_H^2+\frac{\alpha^3}{6}\|h\|_{H_3}^2.
\tag{SC21}
\]

Then \(\mathcal A_\alpha=M_\alpha^{-1}\Gamma_\alpha\) is bounded, self-adjoint in this metric and at least the identity. Its action is

\[
\mathcal A_\alpha
\begin{pmatrix}g\\h\end{pmatrix}
=
\begin{pmatrix}
B_\alpha g+\alpha^3U_{1,3}h/6\\
\alpha U_{1,3}^*g+\mathcal H_\alpha h
\end{pmatrix},
\tag{SC22}
\]
\[
\mathcal H_\alpha
=B_\alpha^{\otimes3}\big|_{H_3}
+\frac{3\alpha^2}{2}\mathsf S_3(B_\alpha\otimes U_{2,2})\mathsf S_3\big|_{H_3}
+\frac{\alpha^3}{6}U_{3,3}.
\tag{SC23}
\]

The unique continuous optimal coefficient w_*=(g_*,h_*) satisfies
\(\mathcal A_\alpha w_*=(v_f,d_f)\).

## 4. The complete finite normal equation on fixed smooth trials

For each mask use the finite normal-ordered features TS3 and let

\[
\Gamma_{a,N,B}=E_N[\mathcal V_B\mathcal V_B^T],\qquad
F_{a,N,B}=E_N[X_a\mathcal V_B].
\]

Normal ordering is an invertible triangular change from the raw degree-one/three span. It does not change L^{(3)} or its explained variance. The TC highest-degree Schur bound and the finite linear bound make every finite feature Gram strictly positive, with the stated empty-space convention.

For fixed smooth g and symmetric finite-rank smooth h, sample the trial

\[
w_{a,B}(g,h)=(b_ag(ai):i\in B;\ b_a^3h(aS):S\in{\textstyle\binom B3}).
\tag{SC24}
\]

No Hilbert-space optimizer is directly sampled. All such smooth trials are dense in the continuous coefficient space.

### 4.1 A common output comparison without pointwise L² evaluation

Let P_a^(r) be ordinary averaging over products of r plane cells, r=1,3. For an unweighted L² function F on K_+^r, define \(\mathcal J_{r,a}F\) at the observed r-label rows by b_a^r times that cell average, with unordered distinct triples for r=3. The exact coefficient norm identities are

\[
E_B\|\mathcal I_{1,a}F_a\|^2
=\alpha\int\rho_a|F_a|^2,
\]
\[
E_B\|\mathcal I_{3,a}F_a\|^2
=\frac{\alpha^3}{6}\int
\mathbf1_{\{\text{row cell labels distinct}\}}
\rho_a^{\otimes3}|F_a|^2
\tag{SC25}
\]

for deterministic step functions F_a. Here \(\mathcal I\) denotes step evaluation, and \(\mathcal J=\mathcal I P_a\). Since ρ_a→ρ uniformly, P_aF→F in unweighted L² for all real meshes, and the equal-cell region shrinks to the null geometric diagonals, these identities imply

\[
E_B\|\mathcal J_{1,a}F_1\|^2+
E_B\|\mathcal J_{3,a}F_3\|^2
\longrightarrow
\alpha\|F_1\|_H^2+\frac{\alpha^3}{6}\|F_3\|_{H_3}^2.
\tag{SC26}
\]

In the triple identity the removed contribution tends to zero even though the averaged functions depend on a: its L² norm is at most the L² distance P_aF−F plus the L² norm of F restricted to the equal-cell set. The first tends to zero by strong cell averaging and the second by absolute continuity of the integral. Bounded profile weights preserve these estimates.

All deterministic residual outputs below belong to unweighted L² on the enlarged compact set. The smooth identity terms have this property directly; the U₄/U₆ actions have it by SC11 and Cauchy–Schwarz with bounded profile weights; the W/D terms have it by their tensor construction in WQ. Thus SC26 applies without choosing point values of arbitrary Hilbert representatives.

### 4.2 All blocks and sources on the same coefficient scale

The complete block matrix is

\[
\Gamma_{a,N,B}
=\begin{pmatrix}G_{N,B}&K_{N,B}\\K_{N,B}^T&H_{N,B}^\zeta\end{pmatrix},
\qquad
H_{N,B}^\zeta=W_{N,B}+D_{N,B}+U_{6,N,B}.
\tag{SC27}
\]

The needed estimates, each proved first uniformly in finite outer boxes, have the following exact interfaces after N→∞:

| Actual term acting on the fixed trial | Continuous output in coefficient scale | Complete error input |
| --- | --- | --- |
| G_B(b_ag) | \(\mathcal J_{1,a}(B_\alpha g)\) | Single-row independent mask variance and Riesz mean, SM/WQ20–23 |
| K_B(b_a³h) | \(\mathcal J_{1,a}(\alpha^3U_{1,3}h/6)\) | Both disjoint and shared sources in KQ31, then SC11 |
| K_B^T(b_ag) | \(\mathcal J_{3,a}(\alpha U_{1,3}^*g)\) | The other direction of KQ31, then SC11 |
| W_B(b_a³h) | \(\mathcal J_{3,a}(B_\alpha^{\otimes3}h)\) | WQ13, including input tensor diagonals and all cross overlaps |
| D_B(b_a³h) | \(\mathcal J_{3,a}((3\alpha^2/2)\mathsf S_3(B_\alpha\otimes U_{2,2})h)\) | WQ13, including the surviving identity/noise contribution |
| U₆,B(b_a³h) | \(\mathcal J_{3,a}(\alpha^3U_{3,3}h/6)\) | BF24, CO's complete overlaps, then SC11 |
| F_{1,B} | \(\mathcal J_{1,a}v_f\) | SC14–16 |
| F_{3,B} | \(\mathcal J_{3,a}d_f\) | E[X_aζ_S]=κ₄(X_a,σ_S), SC14–16 |

Every difference in the table tends to zero in annealed squared Euclidean coefficient norm. For the three entries ending with SC11, the pre-limit theorem ends with the original deterministic lattice kernel. Strong L² convergence of that kernel makes its integral action converge in unweighted L² by Cauchy–Schwarz in the input variables. Comparing its step output with the cell average of the limit and then using SC25 supplies exactly the stated coefficient norm convergence. No extra source law or sublimit appears in this step.

For the source rows, the same conversion follows directly from SC16 and SC25. F₃ uses only distinct output sites; SC16's full-volume bound also controls the deleted repeated output cells.

It follows by summing these finitely many error estimates that, with

\[
r_{a,N,B}(g,h)=F_{a,N,B}-\Gamma_{a,N,B}w_{a,B}(g,h),
\]
\[
\mathfrak r(g,h)=(v_f,d_f)-\mathcal A_\alpha(g,h),
\tag{SC28}
\]

one has

\[
E_B\|r_{a,\infty,B}(g,h)
-(\mathcal J_{1,a}\mathfrak r_1,\mathcal J_{3,a}\mathfrak r_3)\|^2
\longrightarrow0.
\]

SC26 and the triangle inequality therefore prove the full residual identity

\[
\boxed{\quad
\lim_{a\downarrow0}\lim_{N\to\infty}
E_B\|r_{a,N,B}(g,h)\|^2
=\|(v_f,d_f)-\mathcal A_\alpha(g,h)\|_\alpha^2.
\quad}
\tag{SC29}
\]

This is for the entire normal equation, with all observed linear features and all distinct observed triples present.

## 5. From the residual identity to the complete optimum

The target second moments are uniformly bounded by the global (P) bound and the integrable three-dimensional diagonal p<3. For each fixed a the target and mask windows are finite. All Gram entries and target covariances pass to the prescribed free state as N→∞. The finite coercivity bounds preserve invertibility. Finitely many possible masks then give the ordinary inner limits of the averaged scores and optimum; no infinite-dimensional inverse is passed through this limit.

Let (g_j,h_j) be smooth finite-tensor approximations to w_* in the metric SC21. Their coefficient norms stay bounded. Boundedness of \(\mathcal A_\alpha\) and SC29 give

\[
\lim_{j\to\infty}\lim_{a\downarrow0}\lim_{N\to\infty}
E_B\|r_{a,N,B}(g_j,h_j)\|^2=0.
\tag{SC30}
\]

For each fixed j, the trial score has limit

\[
\lim_{a\downarrow0}\lim_{N\to\infty}
E_B J_{a,N,B}(w_{j,a,B})
=J_\alpha(g_j,h_j)
:=2E[X\mathcal F_\alpha(g_j,h_j)]
-E|\mathcal F_\alpha(g_j,h_j)|^2.
\tag{SC31}
\]

One way to verify this is the actual fixed-test joint moment passage: SL gives A_a and the same body law; WQ49–53 identifies the normal-ordered cubic trial using the full random-mask covariance and its vanishing repeated-label correction. All fixed mixed moments used in SC31 converge. Equivalently the source and block-action table, paired with the bounded coefficient second moments, gives the same quadratic score limit. Neither argument needs higher moments of the true optimized predictor.

CG's bounded feature map yields J_\alpha(g_j,h_j)→Q^{(3)}_α. The remaining issue is the random finite inverse. TS resolves it without a uniform raw Gram lower bound or a uniform sup norm for the dense sequence:

\[
E_B[Q_{a,N,B}-J_{a,N,B}(w_{j,a,B})]
\le C(1+M^2)E_B\|r_{a,N,B}(g_j,h_j)\|^2
+V_*P_B(E_M)
+(E_B|J_{a,N,B}(w_{j,a,B})|^2)^{1/2}P_B(E_M)^{1/2},
\tag{SC32}
\]

where E_M={||K_B||>M}. NK gives P_B(E_M)≤C/(M−√6s₂)², and TS18 gives

\[
\sup_j\limsup_{a\downarrow0}\sup_N
E_B|J_{a,N,B}(w_{j,a,B})|^2<\infty.
\tag{SC33}
\]

The latter uses coefficient-norm concentration and E||Γ_B||²≤C; it is not inferred from each trial's separate sup-norm bound.

Take the outer and mesh limits in SC32 with j and M fixed. Then let j→∞ with M still fixed, using SC30–33. Finally let M→∞. The upper error tends to zero. The lower inequality Q_{a,N,B}≥J_{a,N,B}(w_{j,a,B}) and SC31 give the matching lower limit. This proves SC8 with precisely the indicated order of approximations.

## 6. The actual optimal predictor and its continuous interpretation

For every fixed smooth trial, completion of the square gives

\[
E_B E_N|L^{(3)}_{a,N,B}-P_{j,a,N,B}|^2
=\mathcal Q^{(3)}_{a,N}-E_BJ_{a,N,B}(w_{j,a,B}).
\tag{SC34}
\]

After the ordered limits its value is Q^{(3)}_α−J_\alpha(g_j,h_j), which tends to zero as j→∞. Each fixed trial converges jointly with every fixed finite family of body, plane and noisy-record tests to \(\mathcal F_\alpha(g_j,h_j)\), by SL and WQ53. The latter tends in the limiting law's L² to \(\mathcal F_\alpha(w_*)\). The usual approximation argument for bounded Lipschitz test functions therefore gives the same joint weak limit for the actual optimal cubic predictor.

This is an L² approximation within each actual probability space followed by a joint weak limit. It is not a literal L² distance between predictors on different Gibbs probability spaces. No higher-moment convergence of L^{(3)} is asserted.

The continuous feature image is exactly the closure of finite smooth-test odd polynomials of degrees one and three in A, by CG. Nothing in SC34 identifies the full σ(A)-conditional expectation or the full microscopic boundary posterior.

## 7. Exact cubic improvement and its small-intensity coefficient

Let

\[
S_\alpha=D_{3,\alpha}-K_\alpha^*V^{-1}K_\alpha
\succeq\alpha^3I/6,\qquad
g_\alpha=B_\alpha^{-1}v_f,
\]
\[
e_\alpha=d_f-\alpha U_{1,3}^*g_\alpha,\qquad
\widehat S_\alpha=\frac6{\alpha^3}S_\alpha.
\tag{SC35}
\]

The source Schur identity in CG, with SC20, gives the exact formula

\[
\boxed{\quad
\mathcal Q^{(3)}_\alpha-\mathcal Q^{(1)}_\alpha
=\frac{\alpha^3}{6}
\langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle_{H_3}.
\quad}
\tag{SC36}
\]

In particular this gain is positive if and only if e_α≠0; no uncontrolled denominator is involved. From SC17–18,

\[
\widehat S_\alpha
=B_\alpha^{\otimes3}
+\frac{3\alpha^2}{2}\mathsf S_3(B_\alpha\otimes U_{2,2})\mathsf S_3
+\frac{\alpha^3}{6}U_{3,3}
-\frac{\alpha^4}{6}U_{1,3}^*B_\alpha^{-1}U_{1,3}
\quad\text{on }H_3.
\tag{SC37}
\]

All operators here are fixed by the same μ and profile. Since C≥0 is bounded, ||B_α⁻¹||≤1. For α in a fixed bounded interval near zero, the displayed formula gives

\[
\|\widehat S_\alpha-I\|=O(\alpha),\qquad
\widehat S_\alpha\succeq I,\qquad
e_\alpha\to d_f\text{ in }H_3.
\tag{SC38}
\]

Thus \(\widehat S_\alpha^{-1}\to I\) in operator norm. Substitution in SC36 proves SC9. In terms of the original micro experiment the order is

\[
\lim_{\alpha\downarrow0}\alpha^{-3}
\lim_{a\downarrow0}\lim_{N\to\infty}
\{\mathcal Q^{(3)}_{a,N}-\mathcal Q^{(1)}_{a,N}\}
=\frac16\int|d_f(z_1,z_2,z_3)|^2
\prod_{i=1}^3\rho(z_i)\,d\mathbf z.
\tag{SC39}
\]

The complete linear limit in the inner expression is the already proved SM theorem. Its stated nonnegative-body-test case extends to the present real f by choosing nonnegative smooth f₁,f₂, with the same positive support gap, such that f=f₁−f₂. The exact quadratic identity Q(f₁−f₂)=2Q(f₁)+2Q(f₂)−Q(f₁+f₂), valid for the finite linear projection and the continuous resolvent, passes the limit from the three nonnegative tests. There is no joint schedule α=α(a).

For a single fixed smooth trace probe h with ||h||_H>0, write A_{f,h}=−κ₄(X,T(h),T(h),T(h)). Cauchy–Schwarz gives

\[
\frac{A_{f,h}^2}{6\|h\|_H^6}\le\frac16\|d_f\|_{H_3}^2.
\tag{SC40}
\]

Thus the earlier WN three-test coefficient is a lower certificate for the full cubic coefficient identified here. The optimal cubic space can use an arbitrary symmetric kernel, rather than only a rank-one cube. For nonzero nonnegative separated product f and nonzero ρ, WN's previously proved same-law analytic criterion implies d_f≠0 whenever μ is non-Gaussian; a Gaussian law gives d_f=0. This reuses that conditional criterion. No actual strict amplitude is supplied by SC39 or SC40.

## 8. Fixed sources, review status and original gaps

The root read each complete source manuscript listed below and every complete companion review, including the 529-line WQ review and the 291-line TS review. This synthesis awaits its own complete non-author review. These statements are proof dependencies with their explicit assumptions, regardless of branch authorship.

| Input | Exact source used |
| --- | --- |
| Same actual law and all separated point kernels | CP §2/CP3 at 074b34ab1cebc3184cfd507df86851f0e2837c99, blob 910a56868c377a7b703ca44ea9fa8c5c299e6457; AS §3/AS16 at 3a82d7c8b77aa04006ef700a4a708bc7219d0a7c, blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a. The full prior proofs and reviews were read before publication; these exact interfaces were reopened for this synthesis. |
| Noise record and complete linear optimum | SL at 4ed9ab75e9af1c18a3b1684746be01d52e81bcf6, blob 7fc53abfeee95250f5fd8c4670724ccffe7121cc; SM at b1255c0b5899795ac4e9cc8f6cfd91ea4954462f, blob 55e1aebcdd1b824d8db30dbae972cb45411ad440. |
| Finite Schur and kernel control | TC at a6e044821338edaaf3219505998759d73d82ac6e, blob be7bca1c15dbf8e7068a0b2c58477f6137893e6f; NK at c64b99d9bf778c90171b1febc2ddc0c763fab6b7, blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd. Complete author and independent review texts read. |
| Entire sixth-cumulant action | BF at b26971f2a0304ebd52324a9b2f9514b03d0babca, blob 98def246f7930ade930b3b717a03fd414d3c0f45; CO and SR in the same batch. Complete author and review texts read. |
| Both cross actions KQ1–31 | Frozen author SHA256 0e2057f21363d5428f0075a98a78cf65fc614fd35f35705ab00c34c104f114fc, blob 2d75febb1943cefc106ae4d745d12971bf081bf7, 472 lines; complete independent review e9117431b4008f0b458aa58a54b5750a9d97aee54661229f12e26909a5d6c1a5, 334 lines. Both read. |
| Continuous Gram CG1–25 | Frozen author SHA256 f7880241e53b89351763ccfcad054452b3b3237a76139c1a348ef5c001b58f09, blob 984a565aac3834876b6fb47a9b4e3b1df9c80203, 349 lines; complete independent review 85605e7c578695fc28652495a47df66995f22368ddea1806899785c8aca7bb95, 368 lines. Both read. |
| Wick/fourth action and normal-order meaning WQ1–54 | Frozen author SHA256 6573c4347e3dc94b28a3bcf29b112d0949322205ab070d5da99d2740c54a2059, blob 735a46bbee5cf07dc65238502370d89e41fd2891, 578 lines. Complete non-author review SHA256 3421635f4f1293cade49f35c3d14cf9423e4376eaa38e8c855818d164d4640d2, blob 99a9652f96e058039730867b3d5ccd4eb5c8db51, 529 lines. Both read. |
| Dense trial and bad-mask passage TS1–24 | Revised frozen author SHA256 ed6fc378581d20b9ffd8e395a56c8d40b2842526f2c24216df3fbb76e7ed2312, blob f02ed6deae0a3d824dce30d8d85457acc5dbf298, 321 lines. Root author; complete non-author review SHA256 f7dd28aa89d5a373a43f5211093255d9220492296ec32a103374e0e3be93e8f1, blob 6e226b1af17b89c3580d6eb6060eb454a47c3298, 291 lines. Both read. The review records the original object and its sole scope repair, explicitly limiting uniform mesh suprema to 0<a≤1/2. |

The new steps supplied by this synthesis are the same-law strong sixth-kernel bridge, the body-to-three-plane L² source identification, assembly of the complete residual identity with its coefficient metric, the correct dense-trial/exceptional-mask passage to the actual optimum, and its full small-intensity coefficient. The independently established component estimates remain separately attributable.

The theorem retains the additional (P), (R), strict exponent interval and selected law. It neither proves (P) nor a unique fixed-power full-real-mesh law. Its positive improvement is equivalent to a nonzero explicitly identified source residual at fixed α, but it does not prove that residual nonzero in the actual original critical problem. Degree three is fixed: no all-degree or complete nonlinear posterior approximation, Markov reconstruction, SG4b, strictly nonzero original Binder limit, or all-order special conformal covariance follows from this result.


## Publication and source-location note

The mathematical text above is the reviewed v2 author object, SHA256 4c712cf82d70aae450a5f5a6f68cefd9bc588758256ac72a53f65cbb94fe15bd, Git blob 792f93dcd8a34b8d60f75cd4093a32e39280f2b4. Only its opening review status changed and this note was appended. The complete review records the preserved v1 identity and both scope repairs: signed-target polarization of the complete linear baseline, and the positive H-norm required in SC40.

The full component publications and their reviews are [CG](continuous-noisy-cubic-gram.md), [KQ](linear-cubic-cross-quadrature.md), [WQ](wick-fourth-action.md), [TS](sparse-trial-score-stability.md), [NK](normal-ordered-kernel-notes.md), [SR](sparse-row-norm.md), [CO](overlapping-sixth-cumulants.md) and [BF](disjoint-triple-fluctuation.md). The same-law interfaces remain [AS](analytic-four-point-shape.md), [CP](cubic-boundary-extension.md), [SL](sparse-plane-linear-observation.md), [SM](sparse-mask-complete-linear.md) and [WN](weak-noise-cubic-certificate.md). Historical scratch identities in the original source table refer to exact reviewed input bytes; publication status notes do not alter those inputs' mathematics.

This result closes the specified complete degree-three variational passage. The actual power/Riesz premises, original unique full fixed-power limit, strict non-Gaussian amplitude, full nonlinear boundary sufficiency and all-order special conformal covariance remain separate open obligations.
