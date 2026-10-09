# Collaborative check of the magnetic-center virial mechanism

Unit Ising 3.3.8, batch 05. Research date 2026-10-09 UTC.
Contributor: flow05. This is **coauthor mathematical checking, not an
independent review**. Flow05 proposed investigating magnetic-center
translation identities after completing PF. Root supplied the new analytic
center-periodicity argument, virial identity, and fixed-strength comparison.
The calculations in sections 1--4 were first returned while root was
developing the MC manuscript. After root supplied the complete manuscript,
flow05 read its entire exact version, including the source and failure record,
and checked the proof as written. Section 5 records that full-manuscript
scope and exact identity. This remains an author's collaborative check;
curvature05's separately assigned nonauthor review is a different record.
No previously frozen proof or checker was changed.

## 1. Center variables and the analytic strip

Use lattice-coordinate center c and dimensionless center b=c/L. The source
is
\[
 a_{L,c}(x)=\Gamma_L^{-1}
                \exp[-(x-c)\mathbin{\cdot}(x-c)/L^2].
\]
For complex c the square is the bilinear complex square, not absolute
modulus squared; this is the holomorphic extension. The normalizer always
remains the original center-zero Gamma_L.

The complete source MGF is period one in every real c-coordinate, by
translation invariance of the original state and reindexing the infinite
summable source. The same identity extends holomorphically to complex c.
It is enough to obtain uniform source estimates for real c in [0,1]^3.

For |y|<=eta L with eta<=1, the coefficient difference between a_(L,c+iy)
and a_(L,c) has a normalized Schwartz envelope of order |y|/L. Its
polynomial-Gaussian majorant is uniform in L>=2 and c in that fundamental
cube. The actual signed-source tile variance estimate hence gives
\[
 \|X_{L,c+iy}-X_{L,c}\|_2\le C|y|/L.
\]
The real parts of every interpolating complex source have a uniformly
bounded absolute-envelope variance. Their exponential moments are bounded
by the original signed-source subGaussian inequality.

For zeta=theta+i xi, |theta|<=A, use
\[
 e^U-e^V=(U-V)\int_0^1e^{V+t(U-V)}\,dt
\]
and Cauchy--Schwarz. This gives
\[
 |Z_L(\zeta,c+iy)-Z_L(\theta,c)|
 \le C_A(|\xi|+|y|/L).
\]
The constants do not use the deterministic supremum of X, which grows
with scale and would not give the required strip. Choose small fixed
eta_A,tau_A so the right side is at most one half. Since the real-source
MGF is at least one by Jensen, Re Z>=1/2 in the resulting product tube.
An upper bound follows from the same exponential moment bound.

Consequently the principal logarithm is bounded and holomorphic in c and
zeta there, and has the same center periodicity without a logarithm branch
ambiguity. Center derivatives in the cube strip are legitimate. The
compact reference psi is only smooth, so complex-L analyticity should
not be assumed. Fixed real log-L derivatives are instead obtained from
the source jets and quotient formulas. They remain holomorphic in c
and bounded on a slightly narrower center strip; 1/Z is uniformly
bounded. This is sufficient for their Fourier estimates.

## 2. The quartic magnetic factor in the center error

For a center-periodic holomorphic function bounded in a strip of width
eta_A L, every nonzero Fourier coefficient has a bound of the form
C_A exp(-c_A L |n|_1). Fixed center derivatives multiply by powers of n.
Dimensionless center derivatives multiply additionally by powers of L.
These polynomial factors can be absorbed into a slightly smaller
positive exponential rate.

Write
\[
 R_L(\zeta,c)=\zeta^2v_{L,c}/2-p_L(\zeta,c).
\]
For every complex c, spin flip makes p even in zeta and gives
p_L''(0,c)=v_(L,c). Thus R vanishes to order four in zeta at zero,
including after any center derivative.

The Fourier estimate must first be uniform in the small complex-zeta
tube; an estimate only for real theta would not by itself justify the
quartic factor. Each nonzero Fourier coefficient of R has a fourth-order
zero. On a fixed small zeta-circle, Cauchy or the maximum principle bounds
its quotient by zeta^4 with the same exponential L rate. Away from that
circle, divide directly. Thus for real |theta|<=A,
\[
 |\Delta_b R_L(\theta,0)|
 \le C_A\theta^4 e^{-c_A L}.
\]
The origin four-mark term gives delta_L>=2/Gamma_L^4. Since psi is compact
and bounded, Gamma_L<=sum psi(x/L)<=C L^3, so delta_L>=c L^(-12).
Another reduction of the exponential rate therefore permits the relative
form
\[
 |\Delta_b R_L(\theta,0)|
 \le C_A\theta^4\delta_L e^{-c_A' L}.
\]
These are deterministic original-state estimates, not finite-volume
asymptotic checks.

## 3. Direct virial algebra and two normalization checks

At b=0 let u_x=x/L, h_x=theta a_L(x), and
\[
 H_{xy}=G(x-y)-\operatorname{Cov}_{\mu_h}(\sigma_x,\sigma_y).
\]
As a functional of the source vector h, R has Hessian H. Let
\[
 \mathcal D=\partial_{\log L}+k_L\theta\partial_\theta,\qquad
 W(\theta)=\sum_{x,y}h_xh_yH_{xy}|u_x-u_y|^2.
\]
Direct differentiation at b=0 gives
\[
 \Delta_bR=2\mathcal D R-6\theta R_\theta
        +4\sum_{x,y}h_xh_y H_{xy}u_x\mathbin{\cdot}u_y,
\]
and
\[
 2\theta\partial_\theta\mathcal D R
 =2\mathcal D R+
       4\sum_{x,y}h_xh_yH_{xy}|u_x|^2.
\]
Symmetry of H converts their difference into
\[
 \boxed{\theta\partial_\theta[(\mathcal D-3)R]
        =W+\tfrac12\Delta_bR.}
\]
The convention at b=0 matters: fixed-b and fixed-c log-L derivatives
agree there. A formula at arbitrary b must include the center-motion
terms if it was derived at fixed c.

Set I(theta)=integral_0^theta W(s) ds/s. Integrating gives
\[
 (\mathcal D-3)R=I+\tfrac12\int_0^\theta \Delta_bR(s)\,ds/s.
\]
For E=theta R_theta-R,
\[
 (\mathcal D-3)E=W-I+
   \tfrac12\Delta_bR(\theta)
   -\tfrac12\int_0^\theta\Delta_bR(s)\,ds/s.
\]
This error expression does not require a new theta derivative of the
center-error estimate. On positive magnetic rays GHS gives
H_s<=H_theta for 0<=s<=theta, hence
W(s)<=(s/theta)^2W(theta). Therefore 0<=I<=W(theta)/2.
Spin flip handles negative theta.

Two limiting algebra checks were performed without running an old checker:

- A single spin at the origin with a_b=exp(-|b|^2), Gamma=1,
  has D_op R=W=0 at b=0 and Delta_b R=-6 theta R_theta.
  The formula integrates to (D_op-3)R=-3R and likewise for E.
  This checks the chain rule only: a one-spin graph does not have
  the original lattice translation periodicity, so no small center
  error is asserted for it.
- At fourth magnetic order,
  W(theta)=(theta^4/2) sum W_4 a_1a_2a_3a_4
  |u_1-u_2|^2+O(theta^6) and I=W/4+O(theta^6).
  The coefficient identity is consequently
  delta'+4k delta-3delta=
  3 sum W_4 a_1a_2a_3a_4 |u_1-u_2|^2 plus the center error.
  This matches the common-translation Gaussian volume contribution:
  the four-point center contributes exactly dimension three to
  twice the total squared-radius expectation.

## 4. Fixed magnetic strength and integration direction

The original reference convention was checked directly in RC1 of
work/retained-scale-curvature.md: psi is a nonnegative radial nonincreasing
compact smooth plateau. Thus Apsi=-u dot grad psi>=0 and G>=0 imply
\[
 k_L=\operatorname{Cov}(M_L\psi,M_L A\psi)/\Gamma_L^2\ge0.
\]
No new normalization choice is required.

The scalar Lee--Yang elasticities are
\[
 \theta R_\theta\le4R,\qquad \theta E_\theta\le4E.
\]
For one root with q=lambda theta^2, the q derivative of
4(q-log(1+q))-2q^2/(1+q) equals 2q^2/(1+q)^2>=0.
This proves the first bound. For the second, PF9 implies
S(s)/s^2 is decreasing, hence
\[
 E(\theta)=\int_0^\theta sS(s)\,ds
 \ge\theta^2S(\theta)/4=\theta E_\theta(\theta)/4.
\]
Evenness gives the same statements on negative rays.

If F is R or E, the virial lower bound and PF's uniform positive
comparison F>=c_A delta theta^4 give
\[
 F_h\ge(3-4k_L-r_A(L))F,\qquad
 r_A(L)\le C_Ae^{-c_A L},\qquad0<|\theta|\le A.
\]
The sign in replacing k theta F_theta by 4kF uses k>=0. Let
H_F(L)=Gamma_L^4 L^(-3) F_L(theta). Then
partial_logL log H_F>=-r_A(L). For M>=L,
\[
 F_M(\theta)\ge(M/L)^3(\Gamma_L/\Gamma_M)^4F_L(\theta)
       \exp[-\int_L^M r_A(u)\,du/u].
\]
The tail integral is at most C_A exp(-c_A L), after adjusting constants.
The integrating factor
exp[-integral_L^infinity r_A(u)du/u] has logarithmic derivative +r_A(L).
Multiplying H_F by it therefore gives a nondecreasing quantity.
Both integration directions and the endpoint sign were checked.

This is a true fixed-strength, arbitrary-endpoint comparison with the
original Gamma_L. It does not make F_L monotone without its displayed
factor, determine Gamma_L's exponent or constant amplitude, or select a
unique positive-defect law.

## 5. Completed check of the exact full MC manuscript

The fully read and checked source is
[magnetic-center-virial-batch-05.md](../work/magnetic-center-virial-batch-05.md),
**637 LF / 23,772 bytes**, SHA256
`ec6d5d5860b4bc8d8643b0f21740daea56a17ed437b26a9ee149bdb0c9464b4c`.
This covers the title and status, all sections 1--7, every displayed
formula MC1--MC35, and the complete source, review-role, and failure record.
The source hash was checked against the actual local file, rather than
taken only from the task message. This is no longer a proposal-only check.

**Outcome:** no mathematical or parameter-scope correction to this exact
MC version was identified. The conclusions remain coauthor-checked, not
independently reviewed by flow05.

| Exact manuscript range | Full-text check and result |
| --- | --- |
| Section 1, MC1--MC5 | The source and normalizer match PF and the existing RC1. Differentiating the actual radial nonincreasing reference proves k_L>=0. The main statements cover all real M>=L>=2, both deficits, and every fixed bounded strength interval, uniformly down to nonzero strengths arbitrarily close to zero. At zero strength the comparison is the zero identity. |
| Section 2.1--2.2, MC6--MC13 | Fixed-L summability gives joint entire source MGFs. Integer periodicity belongs to the infinite original state, not to a fixed free box. The complex Gaussian coefficient bounds leave enough width for the polynomial derivative factor. The L2 bound on the source difference and the signed-source exponential bound combine through Cauchy--Schwarz to give MC12. The real-source Jensen lower bound then puts Z in a bounded right-half-plane tube, fixing the logarithm branch. |
| Section 2.3, MC14--MC17 | The contour-shift sign gives exponential decay of every nonzero lattice-center Fourier mode. A fixed z tube supplies uniform fourth derivatives; integrating them along the real strength segment gives the exact theta^4 factor throughout [-A,A]. The dimensionless center Laplacian contributes L^2 and the Fourier weight norm(n)^2, both paid by a smaller exponential rate. The actual MC proof uses no complex-L analyticity or Fourier estimate of log-L derivatives. |
| Section 3, MC18--MC23 | At center zero, source differentiation gives D h=2 norm(u)^2 h and Delta_b h=(4 norm(u)^2-6)h. Differentiating the source functional uses the genuine tilted covariance Hessian H. Symmetry converts the radial and center-gradient terms to the ordered-pair separation weight, with coefficient +1 in MC23 and center error coefficient 1/2. The fixed-b/fixed-c distinction is explicitly respected. |
| Section 3, MC24--MC26 | The fourth-order zero pays the integral against ds/s. D commutes with theta partial_theta, giving the entropy identity from the explicit error expression without differentiating a bound. Positive-field GHS gives H_s<=H_theta, hence W(s)<=(s/theta)^2 W(theta) and I<=W/2. Evenness validates the absolute-strength integration convention on negative rays. |
| Section 4.1, MC27--MC29 | The PF lower bounds have a common theta^4 factor. The repeated-origin fourth cumulant term is exactly 2/Gamma_L^4; compact support gives Gamma_L<=C L^3. The resulting delta_L>=c L^-12 absorbs the exponential-error polynomial uniformly in strength. This finite-scale bound is not asserted to be a positive limiting defect. |
| Section 4.2 and section 5, MC30--MC32 | The one-root derivative in MC30 has the stated positive sign, and S(s)/s^2 decreasing gives the entropy elasticity with constant four. Combining these with k_L>=0 has the stated inequality direction. The logarithmic derivative of exp(-rho_A) is +r_A, so the integrating factor and both endpoint powers have the correct signs. The remainder integral is uniform over unbounded endpoint ratios. |
| Section 6, MC33--MC35 | Substitution of the actual PF entropy derivative gives the center-free radial relation. The uncompensated derivative retains the normalizer term with a minus sign. The leading separation coefficients W=theta^4 T_4/2+O_L(theta^6) and I=theta^4 T_4/8+O_L(theta^6) give the factor 3 T_4 in MC35. The O_A(exp(-c_A L)) coefficient error follows by dividing the uniform quartic error and taking theta to zero. |
| Section 7 and all scope statements | The proof keeps the prescribed original state, uses positivity only at real fields, and separates complex centers from source experiments. Its finite-strength comparison leaves Gamma_L in place and does not supply a pure-power amplitude, a positive limiting defect, an integrable normalized drift, or a full-sequence law. The manuscript correctly identifies this author's work as coauthor checking. |

This full-text pass checked how MC uses the already established source
moment and PF inputs. It did not relabel a short quoted-source check as a
new complete audit of TP, GW, or their dependencies, and no additional peer
theorem was adopted. The primary finite-graph GHS/DSS intake and its
fixed-source passage are the ones recorded in the frozen PF manuscript.

No mathematical program, old checker, or finite-size numerical experiment
was run for this full-text pass. The one-spin and fourth-order checks in
section 3 remain manual coauthor algebra checks with the stated limits.
PF was read-only and its SHA256 remained
`eb38d1a58b2dc4996f8c3d0f82f0867f941f4cf8413943ab06f47714ccebce59`.
No commit or staging operation was performed.
