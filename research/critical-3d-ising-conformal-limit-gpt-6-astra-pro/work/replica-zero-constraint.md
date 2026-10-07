# Imaginary-field square constraints on genuine current deletion

Ising 3.3.1. Research date: 2026-10-07. Remote read checkpoint: `9a6f54e80dde7256554c160575daefc5797b2065`. Original obligation investigated: O3. This batch does not improve the `4^m` deletion horizon or establish a positive critical fourth defect.

## Decision

The current iteration uses only a small part of the exact replica identity. The intended improvement of its growing-step bound has not been obtained. This note instead extracts an all-frequency admissibility constraint from that identity. At imaginary field its left side is a positive sum of squares. Consequently every positive-probability remainder inherits all but at most one of the multiplicities of an original Lee--Yang zero. The leading derivatives satisfy an exact sum rule. A source-erasing current event makes the corresponding Laguerre expression uniformly positive for each fixed connected-source experiment; this gives a direct simplicity statement and explicit, but degenerating, zero-spacing bounds.

The purpose is to distinguish a genuine deletion kernel from a transition matching a few moments. A binomial calibration is rigid under the full squared generating-function identity. The old weight-reset process violates the imaginary-field identity by exactly one at an explicitly specified frequency, although it satisfies the first and sixth balances. It was already excluded by the eighth-order check; the new exclusion is not presented as a newly discovered failure of that process.

Simplicity of finite Lee--Yang zeros and elementary polynomial factorization are not claimed as literature-wide discoveries. The project deduction is the current-weighted multiplicity/derivative rule and its use as an admissibility audit. None of these statements puts the first variance-normalized zero in a bounded window in the actual critical model. That missing estimate is stated explicitly below.

[Exact checker](../checks/check_replica_zero_constraint.py) | [Source record](../input/sources/replica-zero-constraint.json) | [Self-review](review-replica-zero-constraint.md)

## 1. Model and the inherited identity

Let H be a finite free, zero-field Ising pair ferromagnet with finite nonnegative couplings. Edges of zero coupling do not connect positive-coupling components. Let w be a nonzero nonnegative source, M=sum_x w_x sigma_x, V=E M^2>0, and f_H(z)=E exp(zM). Every induced remainder A retains the original couplings and source coefficients; f_A(z)=E_A exp(zM_A), with f_empty=1 and zero-source remainders also assigned f_A=1.

Q_w is the actual complete marked component law of one sourced current and one independent vacuum current, after drawing ORDERED source marks a,b with mass w_a w_b G_H(a,b)/V. A repeated pair still retains its mark. Q_w is not the bare parity cluster or an independently coupled pair of enhanced clusters.

The published own-unit manuscript `replica-deletion-iteration.md`, Section 2, proves

\[
 E_{Q_w} f_{H\setminus K}(z)^2
 =\frac{f_H(z)f_H''(z)-f_H'(z)^2}{V}.
 \tag{1}
\]

Its blob `1f86ff555e55b3428ede262d2fde9a10c2028ce3` was rechecked against the current remote path. Its entire proof is retained in the verification package. In brief, split two replicas into their agreement set P and its complement; the two interaction energies cancel across that cut and become 2K internally. The squared source sum lives on P. A connected total current on S has incidence rank |S|-1, so its two-color parity fraction is 2^(1-|S|), including a repeated marked singleton. Decompose the marked connected component and reconvert both exterior current partitions to spin partitions. The coefficient is precisely B_w(S) Z_(H minus S)^2/(V Z_H^2)=Q_w(S). The remaining replicas are at the ORIGINAL K, not 2K. Every sum is finite or absolutely summable.

The same proof for a finite real field vector h, using the test exp(i h dot (sigma-sigma')), gives the characteristic-function identity below. No division by an original complex zero is performed.

## 2. Positive squares at imaginary field

Write phi_H(h)=E_H cos(h dot sigma), which is real by zero-field spin flip. For a fixed nonnegative current source u let V_u=E M_u^2 and let D_u denote the derivative in field direction u. The exact identity is

\[
 \boxed{
 (D_u\phi_H(h))^2-\phi_H(h)D_u^2\phi_H(h)
 =V_u\,E_{Q_u}\phi_{H\setminus K}(h)^2\ge0.}
 \tag{2}
\]

All fields on the right are restricted to the genuine remainder. To check the signs directly, f_H(ih) is real, E M_u exp(i h dot sigma) is purely imaginary, and E M_u^2 exp(i h dot sigma) is real. Expanding the source-square tilt of the two replicas produces exactly (2).

For the scalar field h=s w put phi(s)=f_H(is), phi_A(s)=f_A(is). Equation (2) becomes

\[
 \boxed{\phi'(s)^2-\phi(s)\phi''(s)
       =V\sum_K Q_w(K)\phi_{H\setminus K}(s)^2.}
 \tag{3}
\]

Positivity is specific to the REAL imaginary-field parameter s and real symmetric source laws. The analogous terms at a general complex z need not be nonnegative. Signed current-source weights are not allowed.

## 3. Multiplicity inheritance and the leading-derivative budget

Suppose phi has a zero at s_0 of finite multiplicity m>=1. Write phi(s)=a(s-s_0)^m+O((s-s_0)^(m+1)), a nonzero. Direct differentiation gives

\[
 \phi'(s)^2-\phi(s)\phi''(s)
 =m a^2(s-s_0)^{2m-2}+O((s-s_0)^{2m-1}).
 \tag{4}
\]

Every term on the right side of (3) is a nonnegative square of a real analytic function. If one positive-Q term had order below m-1, its positive leading square could not cancel with the others. Therefore

\[
 \boxed{\operatorname{ord}_{s_0}\phi_{H\setminus K}\ge m-1
       \quad\text{for EVERY }K\text{ with }Q_w(K)>0.}
 \tag{5}
\]

A zero-source remainder has order zero, not infinity. Comparing the coefficient of degree 2m-2 yields

\[
 \boxed{
 E_{Q_w}\left[
 \left(\frac{\phi_{H\setminus K}^{(m-1)}(s_0)}{(m-1)!}\right)^2\right]
 =\frac mV\left(\frac{\phi_H^{(m)}(s_0)}{m!}\right)^2.}
 \tag{6}
\]

At least one positive-Q remainder has exactly order m-1. These are pointwise finite-kernel statements, stronger than an assertion about a typical or averaged multiplicity. They depend on the whole generating-function identity, not merely its first few Taylor coefficients at zero.

If all source coefficients are nonnegative integers, W=sum w_x and

\[
 f_H(z)=e^{-Wz}P_H(e^{2z})
\]

with a real probability polynomial P_H of degree W. All its nonzero roots are on the unit circle by the weighted Lee--Yang theorem; P_H(0)>0. Thus (5) is equivalently the exact polynomial divisibility

\[
 \boxed{\gcd(P_H,P_H')\text{ divides }P_{H\setminus K}}
 \tag{7}
\]

for every positive-Q remainder. The polynomial derivative in (7) is with respect to its own variable, not the field parameter. Both the scalar argument and the infinite-volume fixed-source passage below allow arbitrary nonnegative real coefficients; integrality is used only for this finite polynomial checker.

## 4. Erasing a source and a strict finite-frequency bound

Let B be the support of a tested field h, and assume one finite tree T of strictly positive coupling edges contains both B and the support of the deletion source u. Define

\[
 p_T=\prod_{e\in T}\tanh^2 K_e>0.
\]

Given the two current parity graphs, an edge is certainly positive in their union if either parity is odd. If both are even its union-open probability is tanh^2 K_e; these indicators are independent conditional on the parities. This follows by summing the two even Poisson series, whose joint zero probability is sech^2 K_e. A common-uniform coupling therefore puts an independent Bernoulli graph with these parameters inside the union. Opening all T edges makes the marked component contain B, since both source marks lie in T. Consequently

\[
 \boxed{Q_u(K\supset B)\ge p_T.}
 \tag{8}
\]

No unconditional current-edge FKG property is assumed. If the field is erased then phi_(H minus K)(h)=1, so (2) gives

\[
 \boxed{(D_u\phi_H(h))^2-\phi_H(h)D_u^2\phi_H(h)
       \ge V_u p_T.}
 \tag{9}
\]

For a scalar source whose support lies in a single positive-coupling component, choose T spanning that support, allowing hidden zero-source vertices. At every scalar zero s_j,

\[
 \boxed{|\phi'(s_j)|\ge\sqrt{V p_T}>0.}
 \tag{10}
\]

Thus its real characteristic zeros are simple; combined with ordinary Lee--Yang, all complex zeros of f are simple. For disconnected active components, f is their product. Each component factor has simple zeros, so a zero's multiplicity is exactly the number of active factors sharing it. This agrees with (5): an actual current deletion affects only one such component.

The statement also shows that, at a zero of the finite multivariate characteristic function, its partial derivatives at any specified finite collection of vertices in the same connected component have one common nonzero sign. Each derivative is nonzero by applying (9) with u=e_x. Opposite signs at x,y would allow a positive combination u=a e_x+b e_y with D_u phi=0, contradicting (9). This concerns imaginary FIELD directions; it is NOT monotonicity of zeros under changes of an edge coupling.

### Explicit scalar spacing bounds

A sharper constant than p_T is q=Q_w(K contains supp(w)). It is positive under the preceding connected-support hypothesis. Equation (3) is at least Vq. Also

\[
 \phi(s)^2+\frac{\phi'(s)^2}{V}\le1,
 \tag{11}
\]

because (E cos(sM))^2<=E cos^2(sM), while (E M sin(sM))^2/V<=E sin^2(sM). The vector (sqrt(V) phi,-phi') never vanishes. Its continuous argument theta, chosen zero at s=0, has

\[
 \theta'(s)=\frac{\sqrt V[\phi'^2-\phi\phi'']}
 {V\phi^2+\phi'^2}\ge\sqrt V q.
\]

Hence there are infinitely many positive characteristic zeros, the first satisfies s_1<=pi/(2 sqrt(V)q), and consecutive ones have gap at most pi/(sqrt(V)q). Since |phi''|<=V and consecutive simple-zero derivatives have opposite signs with magnitude at least sqrt(Vq), their gap is at least 2sqrt(q/V). Thus

\[
 \boxed{2\sqrt{q/V}\le s_{j+1}-s_j\le\frac{\pi}{\sqrt V q}.}
 \tag{12}
\]

These bounds are only finite-source quantitative bounds. The coupling/tree constants may be extremely small and are not claimed sharp. For one fair spin the argument speed is constant and the first-zero upper bound is exact.

## 5. A rigid calibration and the inadmissible reset

Let the original source be the sum of n independent equal-weight fair spins. Then f_H(z)=cosh(z)^n, V=n, and (1) reads

\[
 E f_{\rm remainder}(z)^2=\cosh(z)^{2n-2}.
 \tag{13}
\]

A useful algebraic rigidity statement does not require the candidate remainders to be Ising. Put r=n-1. Let a probability mixture of symmetric laws each be supported on {-r,-r+2,...,r}. If (13) holds, then almost every candidate law is exactly the sum of r independent fair signs.

Indeed write f_xi(z)=e^{-rz}P_xi(e^{2z}), where P_xi is a probability polynomial of degree at most r. The identity becomes

\[
 E P_\xi(x)^2=((1+x)/2)^{2r}.
\]

Near x=-1 all summands are real squares. Successively comparing the first nonzero even Taylor coefficient forces all derivatives of P_xi of order below r to vanish there almost surely. Finite degree and normalization P_xi(1)=1 give P_xi(x)=2^{-r}(1+x)^r. General mixtures cause no differentiation problem: the coefficients lie in [0,1], and there are finitely many of them. The support/parity restriction is part of this calibration and is not asserted for arbitrary real-weight sources.

The previous local persistence manuscript's artificial process starts with n=4^k independent spins of coefficient 1/sqrt(n). It replaces them by the empty source with probability 1/n, otherwise by n/4 independent spins of coefficient 2/sqrt(n). These changes RESET coefficients and are not induced-domain deletion. At

\[
 s_0=\pi\sqrt n/2
\]

the original characteristic function has multiplicity n, so the true left side of (3), divided by V=1, equals cos(s_0/sqrt(n))^(2n-2)=0. But both candidate branches have squared characteristic value one: the empty law does, and the other gives cos(pi)^(n/2)=1. The fake average is therefore EXACTLY ONE. This excludes that process through the full identity, in addition to the already retained eighth-order rejection. It does not prove that every process satisfying (1) has the sought polynomial deletion horizon.

A simple parent zero gives only order >=0 in (5). It need not survive deletion: with a single-site source on any connected graph, the original f is cosh(wz), while every actual deletion erases that source and leaves f_A=1. No interlacing of first zeros is inferred.

## 6. Actual critical finite-source passage and the missing uniform scale

Take the prescribed infinite-volume critical free state on Z^3. Fix any finite nonnegative source w. A finite positive-coupling tree T spans its support. In all sufficiently large TRUE free outer boxes, the bound p_T=(tanh beta_c)^(2|E(T)|) is identical. The characteristic function and its first two derivatives are finite-source spin expectations. Exhausting outer boxes therefore passes (9)--(12) as inequalities for the limiting characteristic function, with q replaced by p_T if no infinite current law is introduced. Finite-support boundedness gives local uniform entire convergence as well. No random-domain uniqueness, whole-current scaling limit, or critical exponent is needed.

Consequently each fixed finite critical source has simple Lee--Yang zeros. For w_(N,x)=f(x/N), however, a tree spanning a dense positive source can require O_f(N^3) edges. The displayed lower bound is exponentially small on that scale. The simplicity result and its spacing estimate DO NOT put the first variance-normalized zero in a bounded window.

The precise scalar diagnostic is worth retaining. Let y_1 be the first positive imaginary zero of f_H and a_1=sqrt(V)y_1. The ordinary paired Lee--Yang product f(z)=exp(Bz^2) product(1+r_j z^2), r_j=y_j^(-2), gives V=2(B+sum r_j), D=12sum r_j^2. Hence

\[
 \boxed{\frac6{a_1^4}\le\delta\le\frac3{a_1^2}.}
 \tag{14}
\]

The lower bound keeps one positive-zero pair. The upper bound uses sum r_j^2<=r_max sum r_j<=r_max V/2. These are elementary consequences of the known product, not a new first-zero theorem. A positive lower fourth defect on the original source sequence would follow from a uniformly bounded a_1. Conversely, delta->0 forces a_1->infinity. The present q/tree estimate does not provide the required uniform bound.

### Connected Gaussian calibration

For each n take a path of n spins with every edge coupling J_n=exp(-n)>0 and all source weights one. Every graph is connected and every finite-source zero is simple by Section 4. Relative to n independent spins, the likelihood ratio lies in [exp(-2epsilon_n),exp(2epsilon_n)], epsilon_n=(n-1)exp(-n). For X_n=M_n/sqrt(n),

\[
 |E_{J_n}e^{zX_n}-E_0e^{zX_n}|
 \le (e^{2\epsilon_n}-1)e^{(\Re z)^2/2}.
\]

The independent generating functions cosh(z/sqrt(n))^n converge locally uniformly to exp(z^2/2). Thus so do the interacting ones. Every fixed absolute moment converges as well, since |X_n|<=sqrt(n) and n^(q/2)(exp(2epsilon_n)-1)->0. In particular the own-variance standardized defect tends to zero. Since exp(z^2/2) is bounded away from zero on each compact disk, eventually the finite generating functions have no zero in that disk. All standardized zeros escape despite finite simplicity and the exact replica identity. This auxiliary sequence changes couplings and is not the prescribed critical model.

## 7. Verification and scope

The new checker uses separately computed full spin laws for the Laurent generating functions, and the unchanged all-multiplicity current oracle for Q. It checks EVERY Laurent coefficient, exact gcd divisibility for each positive-probability remainder, the leading-derivative identity at an algebraic phase, and general signed imaginary fields represented by rational points on the unit circle. No floating root finder supplies a mathematical conclusion. Disconnected identical components make the inherited gcd nontrivial; connected examples test square-freeness. The scalar field derivative and polynomial derivative are implemented separately.

The exploratory finite linear program on restricted independent-spin candidates did not produce an improved iteration bound and is not evidence for a universal theorem. It motivated the exact polynomial argument; none of its floating objectives or tolerances is used in the final proof or verification. The connected-Gaussian calibration is analytic, not a simulation.

The original positive macroscopic response or capacity lower bound remains missing. This batch is an admissibility/spectral audit, not an advancement of the iteration horizon or completion of any O1--O5 obligation. Further scalar algebra should not be counted as a replacement for that spatial estimate. Other units and prior checkers remain unchanged. Ordinary Git DNS failed and current connector discovery did not expose a write action. This is a local research artifact unless a later publication record explicitly says otherwise. Complete-checkout consistency and central generated views were not run; no partial-inventory substitute is used.
