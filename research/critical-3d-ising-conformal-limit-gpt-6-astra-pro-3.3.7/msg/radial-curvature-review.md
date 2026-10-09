# Complete nonauthor review of radial curvature — batch007

**Unit:** Ising 3.3.7. **Reviewer:** root / Lacia.
**Date:** 2026-10-09 UTC.
**Verdict:** **PASS** for the complete frozen RC1–RC28 manuscript and every
unnumbered mathematical consequence within its stated finite or ordered-limit
scope. No author mathematical correction, file edit, or checker rerun was needed.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Independence, complete reading, and exact identity

The reviewer did not derive the new marked-leg curvature formula, the new
second-jet realization, the variance-matching IFT construction, or the cubic
infrared estimates. Root framed the branch's research question and received
intermediate results, which is not a mathematical contribution or a prior
independent review. Root authored the earlier PT path and co-developed the
earlier GC fixed-cylinder endpoint; that inherited authorship is disclosed.
Those older results already have their own nonauthor proof reviews.

This audit covers the **entire** new proof, handoff, checker source and stored
output. An initially batched tool response was truncated; the omitted proof
passages and the handoff were retrieved in smaller complete ranges before this
verdict. No complete-read claim is based on truncated text.

The reviewer also freshly read the complete actual PT manuscript, the complete
adopted PT-review Sections 5–8, the actual GC Section 3 (definition, killed-walk
construction, and full dyadic kernel proof), and GC31–GC32 with their retained
boundary diagonal and normalization. The older complete critical-continuity
proof chain is retained without another redundant replay; RC imports no new
critical-continuity estimate or rate.

| Reviewed artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [work/radial-curvature.md](../work/radial-curvature.md) | 31,664 | 510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40 | 37ff7629ee6bbc59519d5ad415e3f85471929c98 |
| [msg/radial-curvature.md](radial-curvature.md) | 11,619 | 8860679f003daf10493ed56edcfa6d9ae9a5de00c548a5e4a57a60b4949286f8 | 3dd07aa892fce6fcd260a45a0f1c4cc9ef0fa8a0 |
| [check/radial_curvature.py](../check/radial_curvature.py) | 6,619 | ee0c8de92ed3c7173d4352105766da5b1d165072e741cd9bb0e9638ea2bcdc96 | f3af74bae1e3ff1e2f37bf39364124861612bd13 |
| [check/radial_curvature.json](../check/radial_curvature.json) | 1,187 | bc9e7f67ee89ce4594704922203d3f03758dcec7b0d98cce1447c10a0a3905a8 | f0f118b3d48e2396ff2a89c8886e9b6cf5628749 |

The hashes and complete byte lengths were independently recomputed. The four
files remain unchanged. Local link, final-newline, control-character and
delimiter checks found no defect. These are artifact checks, not new mathematical
experiments. This review file does not assign itself a self-referential hash.

## 2. Finite density and the first derivative

For finite \(Q=D-J>0\), a small two-sided interval of \(t\) and of the quadratic
parameters retains a uniform positive lower quadratic bound. Choosing the
interval with \(t>-1+\epsilon\) makes every required local logarithmic moment
integrable, including products of two scores with fixed polynomial insertions.
All normalized differentiation in RC2 is justified. Global sign reversal
continues to center every coordinate.

Regression on \(\phi_x=\sqrt{g_x}Z_x\) gives

\[
 E[\phi_u\phi_v-G_{uv}\mid Z_x]
 =\frac{G_{ux}G_{vx}}{g_x}(Z_x^2-1).
\]

The two scalar expectations against \(\log|Z|\) and \(Z^2/2\) both equal one.
For the unstandardized quadratic insertion, this yields

\[
 C'(0)=G\,\operatorname{diag}(g_x^{-1}-\tau_x'(0))\,G.
\]

Multiplication by \(G^{-1}\) on both sides establishes necessity as well as
sufficiency. It is stronger than a cancellation of the individual diagonal
entries, and the stated unique first jet is correct.

The spectral argument for \(G\ge0\) is also correct: for the nonnegative
symmetric matrix \(T=D^{-1/2}JD^{-1/2}\), Perron positivity bounds every
eigenvalue in absolute value by its largest one; \(I-T>0\) puts that value
below one. Its Neumann series shows strict Green positivity exactly within
interaction components. Thus the later strict off-diagonal signs do not
assume irreducibility when the graph is disconnected.

## 3. Hermite coefficients and all marked-leg multiplicities

### 3.1 The logarithmic coefficients

After division by \(A(a)=E|Z|^a\), the expression
\(E[|Z|^aH_{2n}(Z)]\) is a monic polynomial of degree \(n\). Its roots
\(0,2,\ldots,2n-2\) follow from Gaussian orthogonality because the corresponding
powers are ordinary polynomials of lower degree. Differentiating at zero is
legitimate by the local Gamma integral. It gives

\[
 c_{2n}=\frac{(-1)^{n-1}2^{n-1}(n-1)!}{(2n)!},\qquad n\ge2.
\]

The \(H_2\) coefficient is exactly removed by the quadratic term in \(f\).
Hermite completeness applies because the centered logarithm belongs to
Gaussian \(L^2\). There is no appeal to the nonintegrable pointwise derivative
\(1/Z\).

The covariance sum is
\(\sum_{n\ge2}(2n)!c_{2n}^2r^{2n}\). Comparing the recurrence of its coefficients
to the elementary equation
\((1-r^2)A''-rA'=1\) for \(A=(\arcsin r)^2/2\) proves

\[
 E[f(X)f(Y)]=F(r)=\tfrac12[(\arcsin r)^2-r^2].
\]

The resulting \(B=F'\) has positive coefficients and starts at
\((2/3)r^3+(8/15)r^5\). Both this normalization and its sign are correct.

### 3.2 The quadratic projection

The normalized two-mark generating function in RC10 removes the direct pairing
of the external coordinates. With one mark at each score site, only equal
Hermite degrees \(k\) contribute, with coefficient \(k\,k!c_k^2r^{k-1}\).
With both marks at the first score site, the degrees are \(k+2,k\), giving
\((k+2)!c_{k+2}c_kr^k\). The exact relation

\[
 c_{k+2}=-\frac{k}{(k+2)(k+1)}c_k
\]

makes the latter sum \(-rB(r)\). Interchanging score sites gives the same
coefficient. Thus the whole projection, with both cross terms and both
diagonal terms, is

\[
 E[(\phi_u\phi_v-G_{uv})f(X)f(Y)]
 =-rB(r)(a_ua_v+b_ub_v)+B(r)(a_ub_v+b_ua_v).
\]

As a direct low-degree check in the review, setting both marks equal to \(X\)
gives \(r(1-r^2)B(r)\). The \(r^4\) coefficient is \(2/3\): the equal-\(H_4\)
term contributes \(4/3\), while the \(H_6,H_4\) term contributes \(-2/3\).
This confirms the otherwise easy-to-miss negative diagonal projection. It is
an analytic calculation, not another execution of the checker.

The manuscript's passage from finite Hermite polynomials to \(f\) is justified.
For complex \(|r|<1\), the bivariate quadratic form diagonalizes into
coefficients \(1/(1+r)\) and \(1/(1-r)\), whose real parts are positive.
On any smaller closed disk they are bounded below by positive constants.
Logarithmic singularities remain integrable against this Gaussian majorant.
Regression coefficients are analytic with denominators \(1-r^2\), so the
marked integral is analytic there. Its Taylor coefficients at zero are the
finite Gaussian pairings already computed, and the displayed absolutely
convergent series determines it. Coincident external marks do not invalidate
the generating function.

### 3.3 Equal score sites

The distinct-site formula must not be evaluated at \(r=1\). RC11 instead
uses the scalar law proportional to
\(|z|^t e^{-(1+t)z^2/2}\), whose second moment is exactly
\((t+1)/(1+t)=1\). Its normalized second derivative therefore gives
\(E[(Z^2-1)f(Z)^2]=0\). Centering the score is essential here and is performed
correctly. Regression transfers this cancellation to any external quadratic
observable.

## 4. The complete covariance and inverse-covariance response

Under the stationary first jet, the centered score is
\(A=\sum_xf(\phi_x/\sqrt{g_x})\). Normalized second differentiation gives

\[
 C''_{uv}(0)
 =E[(\phi_u\phi_v-G_{uv})A^2]
   -\sum_x\eta_xG_{ux}G_{vx}.
\]

The first term is precisely the joint cumulant with two centered copies of
the score; there is no extra omitted normalization term. The equal score-site
part vanishes by the preceding argument. Summing RC10 over **ordered**
distinct pairs gives

\[
 M_{xy}=\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}\ (x\ne y),\qquad
 M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
\]

The factors two in both entries are consistent with that ordered sum. Hence
\(C''=G(M-\operatorname{diag}\eta)G\). Since \(C'(0)=0\), differentiating the
inverse introduces no quadratic first-derivative term and gives

\[
 P''(0)=\operatorname{diag}\eta-M.
\]

For a positive Green correlation, \(B(\rho)>0\). Every interacting component
therefore has a strictly negative off-diagonal precision curvature, including
its original nonedges. No local second jet can remove it. Choosing
\(\eta_x=M_{xx}\) removes only the diagonal; invertibility of \(G\) makes full
second-order covariance stationarity impossible whenever an edge is present.
The manuscript correctly distinguishes inverse covariance from the
microscopic Gibbs quadratic form at positive \(t\).

## 5. Constructive local tuning and the exact hard endpoint

### 5.1 Arbitrary finite jets

For the exponent in RC13, direct differentiation gives value
\(\alpha_x=\log g_x^{-1}\) and first derivative \(g_x\eta_x/2\) at zero.
Multiplication by \(t\) and exponentiation therefore give
\(\tau'_x(0)=g_x^{-1}\), \(\tau''_x(0)=\eta_x\), with \(\tau_x(t)\ge0\).
At infinity its exponent is
\((2\alpha_x+g_x\eta_x/2)/t+O(t^{-2})\), so

\[
 \tau_x(t)-t\longrightarrow2\alpha_x+g_x\eta_x/2.
\]

This is the required bounded, convergent remainder for a fixed graph, even
when the chosen second jet is negative.

The extension of the already approved Laplace majorant is valid for any finite
bound \(A\) on the negative part of that remainder. The inequality
\(\log r-r^2/2\le-1/2-(r-1)^2/2\), together with \(Q>0\), bounds each orthant
integrand by

\[
 e^{-|V|t/2+A|V|}\exp[-t|r-\mathbf1|^2/4]
\]

for sufficiently large \(t\), for example \(t\ge4A\) after increasing a
harmless fixed threshold. After \(r=1+u/\sqrt t\), this is a single integrable
majorant with any fixed polynomial insertion, including the zero-radius
boundary. At \(r=1\), the remaining diagonal factor is independent of all
signs. Its cancellation leaves exactly the original \(J\)-Ising weight.
Thus the claimed finite endpoint and every polynomial moment are proved.

For a family with bounded Gaussian diagonals above and below and bounded
second jets, the same explicit exponent gives \(\tau_x(t)\ge ct\) and
\(|\tau_x(t)-t|\le C\) uniformly for \(t\ge1\). In the inherited conditional
radius argument the only contraction needed is
\(q_{\min}-d\ge ct\), and the zero-field radius still differs from one by
\(O(t^{-1})\). The conditional Lipschitz and moment argument, followed by the
same exact critical sign-kernel comparison, therefore extends with modified
constants. No growing-volume cost or new mixing rate disappears.

### 5.2 Matching all individual variances

The derivative of the map \(V_x(t,s)=E_{t,s}\phi_x^2\) with respect to \(s_y\)
is \(-G_{xy}^2\) at zero. The entrywise square is strictly positive definite:

\[
 a^{\mathsf T}(G\circ G)a
 =\|G^{1/2}\operatorname{diag}a\,G^{1/2}\|_{\rm HS}^2>0
 \quad(a\ne0).
\]

The finite implicit-function theorem applies to the smooth local integral
map. The diagonal first-derivative equations force \(1/g\) by the same
invertible matrix; the diagonal second equations give exactly

\[
 \eta=(G\circ G)^{-1}\operatorname{diag}(GMG).
\]

All first jets are positive, so the branch is positive for sufficiently small
positive \(t\). A cutoff supported in that finite positive interval blends it
with PT by a convex combination. This retains positivity, exact local matching
near zero, and the same finite hard endpoint. It asserts local uniqueness,
not global uniqueness or a volume-uniform matching interval.

For the two-site example, direct multiplication yields the displayed common
jet and remaining curvature

\[
 \eta=\frac{2rB(r)(1-r^2)}{1+r^2},\qquad
 C''_{12}=\frac{2B(r)(1-r^2)^2}{1+r^2}>0.
\]

The row-sum choice in RC17 is equally exact: its precision curvature has
diagonal \(\sum_{y\ne x}w_{xy}\) and off-diagonal \(-w_{xy}\).
The source contraction is the negative Dirichlet form with each unordered
edge counted once. It is valid for signed real sources as well as positive
ones. It is not a proved criticality condition.

## 6. Actual cubic Green estimates

The actual matrix is \(Q_L=\beta_c(6I-A)_{\Lambda_L\Lambda_L}\), retaining
diagonal six at boundary vertices. It is a killed Gaussian precision and has
an ordinary free-boundary Ising sign law at radius one. These two boundary
facts are compatible and correctly distinguished.

The upper bound in GC9 requires only the local symbol
\(q(k)\asymp|k|^2\), its derivative estimates, integrability \(2s<3\), and a
dyadic Fourier sum. All hold at \(s=1\); the fractional subordination formula
with its singular \(1/\Gamma(1-s)\) is not used at that endpoint. Nonnegative
Green convergence instead follows from the ordinary nearest-neighbor walk.

The new lower bound is sound. If \(k=t+O(\sqrt t)\), elementary upper and
lower Stirling bounds give

\[
 e^{-t}t^k/k!\ge c\,t^{-1/2}
\]

with a constant depending only on the fixed window: the exponent
\(-t+k+k\log(t/k)\) stays bounded below, by Taylor's formula for
\(\log(1+(k-t)/t)\). The window centered at \(t-n/2\) contains
\(c\sqrt t\) valid integers, and both \(k\) and \(k+n\) remain in such a
window when \(|n|\le\sqrt t\). Products and the integer sum yield the
one-coordinate \(t^{-1/2}\) lower bound. The three independent Poisson
differences give \(ct^{-3/2}\). Integrating from \(T\) to \(2T\), where
\(T\asymp(1+|z|)^2\), gives \(G_\infty(z)\ge c/(1+|z|)\).
No precise local central limit theorem is needed.

The exit decomposition carries exactly the factor \((6\beta_c)^{-1}\) in
both terms. For \(x,y\) in a sufficiently small central fraction of the cube,
the exit point remains a distance of order \(L\) from \(y\), so the exit
contribution is at most \(C/L\). Choosing the fraction \(\delta\) sufficiently
small makes this at most half the unrestricted lower bound even at the
largest permitted separation \(2\sqrt3\delta L\). Increasing the fixed lower
threshold on \(L\) handles the added one in that bound. RC21 follows uniformly
for every pair in that interior region.

The correlation gap is uniform and independent of volume:

\[
 g_{L,x}(1-\rho_{L,xy}^2)
 =\operatorname{Var}(\phi_x\mid\phi_y)
 \ge\operatorname{Var}(\phi_x\mid\phi_{V\setminus\{x\}})
 =1/(6\beta_c).
\]

Together with \(g_{L,x}\le g\), this puts all distinct correlations below
one fixed \(r_*<1\). The analytic quotient \(B(r)/r^3\) has a positive finite
extension to zero, so \(w_{L,xy}\asymp G_L(x,y)^3\).
The diagonal coefficient has an extra correlation power and is bounded by
\(\sum_y C(1+|x-y|)^{-4}<\infty\). Every claimed uniform constant is justified.

## 7. Logarithmic row mass and \(L\log L\) variance curvature

On fixed pairs, killed-walk monotonicity and the correlation gap allow passage
through \(B\). The resulting coefficient is

\[
 w(z)=\frac2gB(G_\infty(z)/g)
 =\frac{4}{3g^4}G_\infty(z)^3+O_\beta(G_\infty(z)^5).
\]

The factor \(g^{-4}\) is correct: one inverse \(g\) is outside \(B\), and
three arise from its cubic argument. The tail is comparable to \(|z|^{-3}\);
each dyadic annulus has a bounded positive total mass, giving logarithmic
growth of the row sum. The diagonal coefficient instead has a summable
fourth-power majorant, which permits its full dominated-convergence passage.
The central finite row inherits the lower bound by restriction to RC21.

For \(q_x=G_L(0,x)\), the exact variance identity is

\[
 C''_{00}(0)
 =\sum_{x\ne y}q_xw_{L,xy}q_y
  +\sum_xq_x^2(M_{L,xx}-\eta_{L,x}).
\]

The upper Green bound gives \(\sum_xq_x^2\le CL\). The row bound and
\(2q_xq_y\le q_x^2+q_y^2\) give an upper bound \(CL\log(2+L)\) for the
positive sum. Uniformly bounded jets and bounded \(M_{xx}\) make the entire
second sum only \(O(L)\).

For the lower bound, the shell
\(\delta L/4\le|x|_\infty\le\delta L/2\) has \(cL^3\) sites. For
\(y=x+z\), \(1\le|z|_\infty\le\delta L/8\), both external Green factors
are at least \(c/L\), and the internal weight is at least
\(c(1+|z|)^{-3}\). The \(z\)-sum is \(c\log L\). These are ordered
terms of the nonnegative double sum, so no cancellation or double-count
correction is necessary. The result is \(cL\log L\); subtracting \(O(L)\)
proves the stated eventual two-sided bound. Its dependence on the jet bound
only changes constants and the minimum volume.

If the single variance is instead required to have zero second derivative,
then
\(\sum_x\eta_xq_x^2=q^{\mathsf T}Mq\ge cL\log L-CL\).
Dividing by the positive \(\sum q_x^2\le CL\), once the numerator is positive,
forces \(\max_x\eta_x\ge c'\log L-C'\). This lower-bounds the maximum
positive jet, not its minimum or every individual site. The manuscript states
this distinction.

For PT, differentiating its explicit coefficient gives
\(\eta_{L,x}=2(1-g_{L,x}^{-1})\), uniformly bounded. Thus the divergence
applies to the already published actual-coupling path, without changing the
original Ising interaction.

## 8. Interpretation and exact limits of the conclusion

RC28 is a finite-volume expansion with remainder \(o_L(t^2)\). The result
rules out a uniform ordinary second-derivative bound at the Gaussian start
for bounded local second jets, even at one fixed continuous coordinate.
It does not identify a derivative of an independently constructed
infinite-volume positive-\(t\) law and does not imply divergence at fixed
positive \(t\). A shrinking interval or a volume-dependent Taylor remainder
can coexist with all the proved coefficient statements.

The continuous variance is distinct from the Ising-spin variance, which is
identically one. The three-Green structure is derived from the fourth Hermite
pairing; no continuum perturbation theory is transferred as a theorem.
The logarithmic jet cost does not forbid a scale-dependent or nonanalytic
critical adjustment. The row-sum choice is finite algebra and carries its own
diverging coefficient. The exact hard endpoint supplies no uniform control
of intermediate scales or of the original fourth-response integral.

All of these limits are explicit in the proof and handoff. The original
non-Gaussian amplitude, pure-power normalization, all-real-mesh field and
mixed-moment convergence, full OS including clustering, smooth separated
kernels and full Möbius covariance remain open.

## 9. Checker and source audit

The complete checker source uses independent bivariate Gaussian monomial
pairing counts to test its marked formula. Its loops give exactly:

| Category | Count |
|---|---:|
| Marked bivariate pairings | \(4\cdot5\cdot5\cdot3=300\) |
| Adjacent logarithmic Hermite coefficient identities | 19 |
| Independent arcsine-kernel convolution coefficients | 20 |
| Formal-constant coincident-site cancellations | 4 |
| Two-site matrix equalities | 8 |
| Total | 351 |

The JSON's stored run time is 2026-10-09T04:45:33.189527+00:00, its script
SHA256 matches the actual file, and its PASS categories and total match these
loops. The finite rational checks calibrate fragile coefficients; they do
not test the volume estimates or stand in for a proof. No checker was
executed during this review, and no old experiment was repeated.

The inherited artifact identities were independently matched:

| Dependency | SHA256 |
|---|---|
| work/pinning-tangent.md | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| msg/pinning-tangent-review.md | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 |
| work/gaussian-cluster.md | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |

No other-unit theorem or fresh external theorem is adopted. The author
accurately labels its exploratory literature search as a search with no
adopted paper. The new Green lower bound and all new response formulas are
proved in the manuscript; no numerical critical-temperature value occurs.

**Final disposition:** the complete new RC branch passes independent review
at the frozen identities above. Its evidence supports the specific next
research question of scale-dependent tuning and original growing-source
fourth-response control, and closes the proposed bounded-jet second-order
shortcut.
