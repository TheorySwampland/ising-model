# Complete independent review of the growing local heating window

Reviewer: **survey_late**, Ising 3.3.2, 2026-10-12 UTC.

**Decision: PASS on the stated inherited critical inputs; zero outstanding
mandatory corrections.** The complete final [canonical manuscript](growing-local-energy-heating-window.md)
was read, including all six sections, equations (1)–(22), unnumbered
estimates, parameter scopes, source qualifications, and conclusion.

## 1. Exact object, independence, and sources

| Item | Reviewed value |
| --- | --- |
| Path | work/growing-local-energy-heating-window.md |
| UTF-8 bytes | 15833 |
| LF count | 407 |
| SHA256 | 1e5bd2c5a6a68e21f1b6134edc97b776357d03404353d132fd47bc32438dc92e |
| Git blob | 79681ed0353d552997e1e5912cebad2ff394dedb |
| Coverage | Entire statement and proof, (1)–(22) |

The quantitative construction is survey_early's, with the root agent's
regularized upper-bound choice in (2). This reviewer did not contribute
to either quantitative proof or to that regularization. Before the
canonical version, the reviewer completely read and checked the separate
continuous and discrete drafts. This final canonical received a new full
read and review; the earlier draft vote is not transferred automatically.

The reviewer previously participated in a different local-cooling
argument, and proposed a separate finite-energy observation during the
draft review. That extra observation is **not used in this manuscript**.
The canonical instead proves cooling admissibility by the root's
\(v_R\ge R^{-1}\) regularization. The review is therefore independent of
the new quantitative mechanism and of its actual admissibility argument.

After the first complete canonical read, the author corrected escaped
inline code ticks and changed “zero-order variance consequence” to the
accurate “variance consequence at parameter zero.” No mathematical
formula changed. The complete corrected object above was then read again.
There are no remaining requested changes.

The published batch-103 source was fetched through the GitHub plugin at
the manuscript's cited commit
4af10b00ac22092d1e9f75960ca2123916ded156. Its returned Git blob
944588a69d7fd3440feb4003c6d76a29afe332f9 matches the complete LHC object
previously reviewed by this reviewer. LHC's original-model energy
collapse, finite pairing, Gaussian quadratic estimate, and infrared
trace bound are adopted with their stated scope. This review does not
independently recertify their entire Euclidean-tangent, DSS, or classical
field ancestry.

## 2. Common initial input and regularization: (1)–(7)

The constants \(K,L\) are fixed before the uniformity claim. A fixed
larger marked cube and translation invariance supply one common
nonnegative energy envelope. GKS positivity of energy covariances bounds
the variance of each nonnegative coefficient part by that envelope's
variance. The inherited marked-cube collapse and \(R^{-1}\to0\) then give
\[
0<v_R=\max\{\operatorname{Var}_{\mu_c}E_R,R^{-1}\}\to0.
\]
The maximum is an upper-bound choice, not an asserted lower estimate for
the actual variance.

The \(R^{-4}\) trace scaling is correct. At most six nonzero entries per
matrix row and bounded endpoint shifts reduce the trace to a
squared-Coulomb shell sum. There are \(O(R^3)\) endpoints and an \(O(R)\)
row sum, giving one profile-independent \(C(K,L)\).

For all sufficiently large real \(R\), \(\ell_R=\log(B_*/v_R)>1\), so
the logarithms defining \(h_R\) are legitimate. Since \(v_R\ge R^{-1}\),
\[
h_R\le(\theta/\kappa)\log\log(B_*R)=O(\log\log R).
\]
Since \(v_R\to0\), this same \(h_R\) tends to infinity. Both claims can
hold together without a prescribed rate of energy collapse. In
particular \(2Kh_R/R^2\to0\), which will pay the complete cooling horizon.
Integer translations and fixed geometric enlargement do not change
these constants or select a subsequence of real scales.

## 3. Actual derivatives and the positive third-moment bound: (8)–(13)

At a fixed scale the energy has finite support and is bounded. Its
normalized local likelihood can be differentiated directly under the
original infinite state. Equivalently, fixed-support free outer-volume
approximations pass to the same identities before any scale limit.
All derivatives in (8) are therefore actual derivatives of the claimed
law; the growing terminal parameter does not exchange a scale limit with
a thermodynamic derivative.

For the fixed matrix \(A\), the established two-replica contractions give
\(EZ^2=T_s\) and \(EZ^4\le9T_s^2\). Differentiating the actual product
likelihood gives
\[
T_s'=E[Z^2(Y_s(\sigma)+Y_s(\tau))].
\]
The centered energies are independent and their sum has variance
\(2v_s\), proving the coefficient \(3\sqrt2\) in (9).
No derivative of \(G_s^{1/2}\) occurs. The underlying comparison permits
indefinite \(B_s\); nonnegative diagonal entries of \(A\), if present in
the general finite formulation, only add a constant to the spin energy.

Under the temporary bounds \(T_s\le2C,\ v_s\le1\), the chosen
\(\lambda=(2\sqrt{2C})^{-1}\) satisfies \(\lambda b_s\le1/2\).
The Gaussian log Laplace upper bound is at most
\[
\frac{\lambda^2(2C)}{4(1-1/2)}=\frac18.
\]
This proves (10), including its numerical constant.

For \(X=\lambda Y_s\), the portion \(0<X\le a\) contributes at most
\(aEX^2\). The remaining portion satisfies
\[
X^3\mathbf1_{\{X>a\}}
\le (216/e^3)e^{-a/2}e^X.
\]
Thus (11) controls precisely the positive third moment. The chosen
cutoff \(a=2\log(c_3M/(\lambda^2v_s))\) is positive on the stated range
and makes the tail term equal to \(\lambda^2v_s\). Division by
\(\lambda^3\) yields the first line of (12). The second follows from
\[
64\ge e^{1/2}(216/e^3)e^{1/8},\quad
B_*=64/\lambda^2=512C,\quad \kappa=2/\lambda.
\]
The negative tail only decreases \(EY_s^3=v_s'\), so (13) is valid
without an absolute third-moment estimate or variance monotonicity.

If \(v_0=0\), the energy is constant almost surely and all its finite
tilts are identical. Otherwise equivalence of the local tilted laws
ensures \(v_s>0\) at every finite parameter. The logarithmic argument
does not cross an unhandled zero-variance point.

## 4. First exit and the original likelihood: (14)–(18)

Writing \(w_s=\log(B_*/v_s)\) converts (13) into
\(w_s'\ge-\kappa w_s\). Integration gives
\(w_s\ge\ell_R e^{-\kappa s}\), which is exactly (14).
The function \(U_R\) is increasing. Grönwall applied to (9), followed by
\(\int_0^s\sqrt{U_R(u)}\,du\le s\sqrt{U_R(s)}\), proves (15).

The two initial bounds are strict relative to the exit barriers:
\(v_0<1\) and \(T_0\le C<2C\). At a first exit before the proposed horizon,
(14) would give \(v_s\le U_R(h)<1\), and (15) would give
\(T_s<2C\) under (16). Thus neither exit is possible. At \(h=h_R\),
\[
U_R(h_R)=B_*e^{-\ell_R^{1-\theta}},\qquad
h_R\sqrt{U_R(h_R)}\to0,
\]
so the argument controls the entire growing interval. It does not
iterate an asymptotic estimate an unpaid number of times.

The upper trace increment in (17) has the correct factor
\(3\sqrt{2B_*}\). Its nonnegative lower sign follows from GKS because the
trace is a polynomial with nonnegative coefficients in nonnegative
two-point correlations.

Both integrations in (18) keep the original center:
\[
m_s-m_0=\int_0^s v_u\,du,\qquad
g_0(s)=\int_0^s(s-u)v_u\,du.
\]
The bounds \(sU_R(s)\) and \(s^2U_R(s)/2\) are correct. Continuing to
\(2S\), then using \(g_0(S)\ge0\), yields
\[
\chi^2(\mu_S\Vert\mu_0)
\le e^{2S^2U_R(2S)}-1.
\]
The quantity \(P_R=h_R^2B_*e^{-\ell_R^{1-\theta}}/2\) tends to zero
and uniformly bounds every nonnegative-profile original log normalizer
through \(h_R\). This verifies all positive-profile claims in (6).

## 5. Cooling, signed profiles, and all real likelihood orders: (19)–(22)

Regularization has already paid nonnegative couplings throughout the
cooling interval \([0,2h_R]\). GKS gives \(G_{-u}\le G_c\); the
nonnegative-coefficient trace is therefore at most \(C\).
Expanding the Gaussian quadratic comparison at zero at each actual
cooled base gives \(\operatorname{Var}_{\mu_{-u}}H\le C/2\).
Twice integrating yields \(g_0(-u)\le Cu^2/4\).

The elementary exponential difference bound and Cauchy–Schwarz use this
last estimate at \(2u\), giving
\[
g_0(-u)\le u\sqrt{v_R}(1+e^{Cu^2/2}).
\]
The exponent has the correct factor one half. Uniformly for \(u\le h_R\),
its upper bound \(C_R\) tends to zero because
\[
h_R^2=O((\log\log(1/v_R))^2)=o(\log(1/v_R)).
\]
This uses the original variance, and does not assert that the cooled
energy variance is monotone.

The signed parts in (20) are centered under the same original state.
Hölder gives component parameters \(2u,-2u\); interchanging the components
for \(u<0\) leaves the same \((P_R+C_R)/2\) bound. In the forward
\(\chi^2\), \(g_R(2s)\) therefore invokes component parameters \(\pm4s\).
The negative component uses cooling through \(8|s|\le2h_R\).
The manuscript explicitly retains these multipliers, and the regularized
bound pays them. The reverse \(\chi^2\) requires only the smaller
\(\pm s\) arguments. Both expressions are bounded by
\(e^{P_R+C_R}-1\), as in (21).

For every real \(p\), the two density formulas in (22) are exact.
All such moments exist at each fixed scale because the local likelihood
is positive and bounded above and below. The stated combined budget
\[
2\max\{1,|p|,|1-p|\}|s_R|\le h_R
\]
puts all original log-normalizer arguments inside the interval covered
by (20). Their exponents thus tend to zero for that fixed \(p\), in
either likelihood direction. This also explains precisely why
\(|s_R|=o(h_R)\) permits every fixed order, whereas no all-order claim
is made at the maximal fixed coefficient in (7).

Full-configuration TV contracts under measurable observation maps. The
existing LHC Cauchy–Schwarz/pairing estimate uses only forward
\(\chi^2\) and the original absolute-source variance envelope. Hence it
transfers every already bounded fixed mixed moment on the claimed
windows, with no changed normalization. The text correctly withholds a
new anomalous-exponent moment bound.

## 6. Scope of acceptance

The canonical supplies a quantitative continuation beyond fixed strength,
with explicit variance, trace, original-normalizer, and signed-likelihood
budgets. All constants are common to the stipulated profile class.
No numerical decay rate for the critical energy variance, or optimality
of the sufficient log-log window, is inferred.

No new computational test is needed for these deterministic implications,
and none is used here as an infinite-scale proof. The substantial
critical input remains the inherited energy collapse explicitly named in
the manuscript. The proof does not address a homogeneous supercritical
infinite-volume law, remove a boundary error, select the anomalous pure
power, or establish the full non-Gaussian conformal limit.

Only this newly authorized review file was written. The batch-103 frozen
manuscript and all other units remain unchanged by the reviewer.
