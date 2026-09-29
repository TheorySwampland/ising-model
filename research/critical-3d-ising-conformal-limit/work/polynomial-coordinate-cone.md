# A coordinate spectral cone for the full polynomial space

Written 2026-09-29. Complete independent written reviews passed. Coordinate and diagonal polynomial reflection positivity force a spectral bound on the entire coordinate-time OS Hilbert space:

\[
\boxed{\qquad H_i\ge |P_j|\quad(j\ne i).\qquad}
\tag{1}
\]

The meaning is joint spectral support in \(E\ge\max_{j\ne i}|p_j|\). This improves the [mixed linear-space constraint](polynomial-mirror-compatibility.md) to every polynomial state, with a weaker cone than the Euclidean norm. It gives a joint complex translation domain for polynomial clusters. It does not prove the round cone \(E\ge|p|\), higher-point rotations, or special conformal covariance.

## Hypothesis

Let \(\Phi\) be a stationary random tempered distribution with finite continuous moments of every order. Assume cubic symmetry and full polynomial reflection positivity for the coordinate and diagonal mirrors

\[
\mathcal N=\{e_i\}\cup\{(e_i\pm e_j)/\sqrt2:i<j\}.
\tag{2}
\]

Compactly supported smooth tests are used for the polynomial algebra. The assumptions give continuity of translations of each such polynomial in ordinary \(L^2\). These hypotheses hold for the field tangents in this unit. No power law, radial covariance, Gaussianity, or quantitative Ising pairing bound is needed below.

For a coordinate normal \(n=e_i\), let \(\mathcal H_n\) be the OS Hilbert completion. Positive normal translations define a strongly continuous self-adjoint contraction semigroup \(e^{-tH_n}\), and tangential translations define commuting unitaries \(e^{iy\cdot P_n}\). Here is a direct verification of the contraction step. For a positive-half-space polynomial \(A\), put \(f(t)=\|\tau_{tn}A\|_{\rm OS}^2\). Reflection-positive Cauchy–Schwarz gives

\[
f(t)^2\le f(0)f(2t),\qquad
0\le f(t)\le\mathbb E|A|^2.
\tag{3}
\]

Iteration shows \(f(t)\le f(0)\), including the case \(f(0)=0\). Thus the translation preserves null vectors and is contractive. Symmetry of the reflected form gives self-adjointness, while \(\langle A,\tau_{tn}A\rangle_{\rm OS}=\|\tau_{tn/2}A\|_{\rm OS}^2\ge0\). Moment continuity gives strong continuity on the dense polynomial domain. Tangential translations preserve the reflected norm exactly and commute with this semigroup. The joint spectral theorem therefore supplies \((H_n,P_n)\), initially with \(H_n\ge0\).

## A finite orbit and its delayed kernel

Fix a compact-test polynomial \(B\), whose test supports lie in a ball of radius \(R\) centered at the origin. Collect its finite cubic orbit as a vector \((B_g)\). Let \(U_n\) be the real permutation involution implementing reflection of its labels. Define the ordinary covariance matrix, without requiring centering, by

\[
C_B(x)_{gh}=\mathbb E[\overline{B_g}\,\tau_xB_h].
\tag{4}
\]

It is bounded and continuous, is an ordinary positive-definite matrix kernel, and obeys

\[
C_B(\theta_nx)=U_nC_B(x)U_n.
\tag{5}
\]

Write \(x=(t,y)\) in the chosen normal frame. For any \(A>2R\), the OS vectors \(\tau_{An/2}B_g\) have joint spectral matrix measure \(M_{B,A}\), finite and positive semidefinite, with

\[
U_nC_B(A+t,y)
=\int e^{-tE+ip\cdot y}\,dM_{B,A}(E,p),
\qquad t\ge0,
\tag{6}
\]

supported initially in \(E\ge0\). Formula (6) follows directly by taking matrix elements of \(e^{-tH_n}e^{iy\cdot P_n}\). Different inherited normals have their own label involutions and OS spaces; no identification of those spaces is assumed.

## Yukawa regularization

For \(m>0\), multiply the ordinary covariance by the scalar Yukawa kernel,

\[
C_{B,m}(x)=C_B(x)G_m(x),
\qquad G_m(x)=\frac{e^{-m|x|}}{4\pi|x|}.
\tag{7}
\]

This is an auxiliary covariance, not a change to the Ising model. It is integrable, is positive definite, and preserves every delayed reflected matrix positivity. For ordinary positivity one may approximate \(G_m\) by smooth positive-definite covariances and pass in distributions. For delayed positivity, the scalar reflected Yukawa kernel is positive, so its product with the reflected matrix kernel is positive by the Gram tensor-product argument. The product also preserves (5).

Let

\[
h_m(t,p)=\int_{\mathbb R^2}e^{-ip\cdot y}C_{B,m}(t,y)\,dy.
\]

It is continuous, including at \(t=0\), and, with a constant \(K_B\),

\[
\|h_m(t,p)\|
\le K_B\int_{\mathbb R^2}G_m(t,y)\,dy
=\frac{K_B}{2m}e^{-m|t|}.
\tag{8}
\]

The bound is uniform in real transverse momentum and in the inherited normal. Continuity at zero follows by dominated convergence using \(G_m(t,y)\le G_m(0,y)\), integrable in two dimensions.

Transverse Fourier localization of delayed positivity, followed by continuity in \(p\), makes \(U_nh_m(A+t,p)\) a bounded positive matrix Hankel kernel for every \(p\). Its finite positive matrix Laplace measure satisfies

\[
U_nh_m(A+t,p)=\int e^{-tE}\,dM_A(E,p),\qquad
\|M_A([0,\infty),p)\|\le C_{B,m,A}.
\tag{9}
\]

The decay in (8) makes its support a subset of \([m,\infty)\). The bounded matrix Laplace representation is the same one used in [the strict-cut proof](higher-point-analyticity.md#one-strict-cut). All constants are uniform in the other real coordinates of momentum. Equivalently, the positive convolution in (19) below constructs the joint measure and these fibers directly.

## Both normal half-plane branches

Let \(F_m(q,p)\) be the full Fourier transform of the integrable matrix covariance (7). Splitting its normal-time integral into \([-A,A]\) and its two tails, and using (5), gives

\[
\begin{aligned}
F_m(q,p)=W_A(q,p)
&+e^{-iqA}U_n\int\frac{dM_A(E,p)}{E+iq}\\
&+e^{iqA}\int\frac{dM_A(E,p)}{E-iq}U_n,
\end{aligned}
\tag{10}
\]

where \(W_A(q,p)=\int_{-A}^A e^{-iqt}h_m(t,p)\,dt\) is entire in \(q\). Formula (10) initially agrees with the real Fourier transform and then defines holomorphic branches on each of \(\Re q>0\) and \(\Re q<0\). From (8)–(9),

\[
\|F_m(q,p)\|\le
C_{B,m,A}e^{A|\Im q|}\bigl(1+|\Re q|^{-1}\bigr).
\tag{11}
\]

The same formulas and bounds hold when any allowed normal is chosen as the time coordinate. They do not require the label action to be trivial or the composite covariance to be radial.

## A joint logarithmic diamond

Fix a real third momentum. In a plane with orthogonal inherited normals \(n_1,n_2\), restrict first to positive real coordinates \(q_1,q_2\) and put \(q_1=e^a,q_2=e^b\). Bound (11) provides separate holomorphic continuations in

\[
|\Im a|<\frac\pi2,\qquad |\Im b|<\frac\pi2,
\]

with the other coordinate real. Fix \(0<\alpha<\pi/2\), choose \(L>A\tan\alpha\), and multiply the function by

\[
\exp[-L(e^a+e^b)-(a^2+b^2)].
\tag{12}
\]

On a shifted \(a\)-line with \(|\Im a|\le\alpha\), (11) is bounded by a constant times

\[
(1+e^{-\Re a}/\cos\alpha)
\exp\!\left[
Ae^{\Re a}|\sin(\Im a)|
-Le^{\Re a}\cos(\Im a)
-Le^b-(\Re a)^2-b^2
\right].
\]

Thus the damped function has a uniform \(L^2(\mathbb R^2)\) bound on these lines, and on the corresponding shifted \(b\)-lines. This includes both signs of each shift. The [separate-strip Fourier argument](mirror-radiality.md#joint-continuation-at-a-fixed-offset) then reconstructs a joint holomorphic function in

\[
|\Im a|+|\Im b|<\alpha.
\tag{13}
\]

Explicitly, the four shifted \(L^2\) bounds control the Fourier transform with exponential weight \(e^{\alpha\max(|\xi|,|\eta|)}\); Fourier inversion converges locally uniformly inside (13). Dividing by the nonvanishing factor (12) recovers the desired continuation. Varying \(\alpha\) and using uniqueness yields the diamond with \(\alpha\) replaced by \(\pi/2\). Different choices of damping give the same germ because they agree on positive real \((q_1,q_2)\).

## A disk across both spectral cuts

Choose coordinate time \(e_0\), one coordinate spatial direction \(e_1\), and fix the remaining real momentum \(u\). Write the spatial component as \(p>0\). Use the diagonal frame

\[
n_+=\frac{e_1+e_0}{\sqrt2},\qquad
n_-=\frac{e_1-e_0}{\sqrt2},\qquad
q_\pm=\frac{p\pm q_0}{\sqrt2}.
\tag{14}
\]

Both normals are inherited. For \(|q_0|<p\), both \(q_\pm\) have positive real parts and

\[
|\arg q_+|+|\arg q_-|<\frac\pi2.
\tag{15}
\]

Conversely, within \(|\Re q_0|<p\), (15) is exactly \(|q_0|<p\): writing \(q_0=x+iy\), the sum of the two acute angles is below \(\pi/2\) precisely when \(y^2<(p+x)(p-x)\). The joint diamond therefore produces a single holomorphic continuation of \(F_m(q_0,p,u)\) to the whole disk \(|q_0|<p\).

This disk agrees with the right normal branch (10) on the real interval \((0,p)\), and with the left normal branch on \((-p,0)\). The identity theorem identifies both branches with the same disk function on their respective half-disks. Hence their boundary distributions agree across

\[
q_0=iE,\qquad 0<E<p.
\tag{16}
\]

This two-sided matching is essential. A continuation from one half-plane alone can continue a Cauchy transform to another branch and would not prove that its measure vanishes.

At the upper imaginary axis in (10), the entire window and the \((E-iq_0)^{-1}\) term have no jump. Matrix Stieltjes inversion therefore makes the \((E+iq_0)^{-1}\) jump zero on (16), so

\[
M_A((0,p),p,u)=0.
\tag{17}
\]

Multiplication by the invertible involution \(U_{e_0}\) and by \(e^{-iq_0A}\) cannot remove a nonzero jump. Positivity permits checking inversion on scalar matrix polarizations. Spatial coordinate reflection gives the result for \(p<0\), and repeating the argument for the other spatial coordinate gives joint regularized spectral support in

\[
E\ge\max(|p_1|,|p_2|).
\tag{18}
\]

The joint measure's transverse marginal has density \((2\pi)^{-2}U_nh_m(A,p)\). Positivity therefore gives absolute continuity in \(p\); the Laplace transforms at countably many rational \(t\ge0\) and uniqueness identify almost every conditional fiber with (9). Thus the fiber conclusion gives (18) as a statement about the positive joint spectral measure. The direct fiber formula after (19) gives the same identification.

## Removing the auxiliary Yukawa factor

The regularization has a direct positive spectral interpretation. Let \(M_{B,A}\) be the original joint measure in (6). With \(\omega_m(p)=\sqrt{|p|^2+m^2}\), define the finite positive shell measure

\[
d\nu_{m,A}(E,p)=
\frac{e^{-A\omega_m(p)}}{2\omega_m(p)}
\delta_{\omega_m(p)}(dE)\frac{d^2p}{(2\pi)^2}.
\]

Multiplying (6) by the Fourier–Laplace representation of \(G_m(A+t,y)\) gives exactly

\[
M_{B,m,A}=M_{B,A}*\nu_{m,A}.
\tag{19}
\]

It is a positive convolution, with a scalar shell measure. For clarity, the corresponding finite fiber at every real \(p\) is

\[
M_A(J,p)=\int
\frac{e^{-A\omega_m(p-k)}}{2\omega_m(p-k)}
\mathbf1_J\!\left(E+\omega_m(p-k)\right)
\,dM_{B,A}(E,k).
\tag{19a}
\]

It satisfies \(M_{B,m,A}(dE,dp)=(2\pi)^{-2}M_A(dE,p)\,d^2p\). The weight in (19a) is bounded for \(m>0\), and its total integral over \(p\) is finite. Fourier–Laplace uniqueness identifies it with (9).

Suppose the original positive matrix measure had nonzero mass outside (18). Its trace then has positive mass on some compact set with

\[
E<|p_j|-\delta
\tag{20}
\]

for a fixed coordinate \(j\) and \(\delta>0\). Choose \(m>0\) sufficiently small and restrict \(\nu_{m,A}\) to a small positive-mass shell neighborhood with \(E'<\delta/4\), \(|p'_j|<\delta/4\). Every resulting sum of points still has \(E+E'<|p_j+p'_j|\). Equation (19) would then give positive regularized mass outside (18), a contradiction. Thus \(M_{B,A}\) itself satisfies (18).

No claim that \(\nu_{m,A}\) approximates a delta measure is required. Only its positive mass arbitrarily near \((E,p)=(0,0)\), for sufficiently small \(m\), is used.

Finally, forward translation multiplies the spectral measure of a polynomial OS vector by \(e^{-2tE}>0\), which leaves its support unchanged. The argument therefore applies to any compact polynomial vector, after shifting its support far enough into the positive half-space. Those vectors are dense in \(\mathcal H_n\). The spectral projection onto the complement of (18) consequently vanishes on the entire Hilbert space, proving (1).

## Complex translations and the remaining gap

For every \(A,B\in\mathcal H_n\), the matrix element of the joint translation operators extends holomorphically to

\[
\Re z_0>|\Im z_1|+|\Im z_2|,
\qquad
\left|\langle A,e^{-z_0H_n}e^{i(z_1P_1+z_2P_2)}B\rangle\right|
\le\|A\|\,\|B\|.
\tag{21}
\]

The complex exponential product in (21) is defined by joint functional calculus; neither factor needs to be defined separately on \(B\). Indeed, (18) bounds the modulus of the combined spectral multiplier by one, with an exponential margin on compact subsets. This applies to the nonlinear sector, including pair-versus-pair channels, unlike projection onto the linear subspace.

The cone in (18) is larger than the round positive-energy cone: it allows \(\max(|p_1|,|p_2|)\le E<\sqrt{p_1^2+p_2^2}\). The subsequent [round-cone theorem](polynomial-round-cone.md) excludes that remaining spectral region by propagating the two-sided disk around spatial momentum circles. Neither proof identifies coordinate and diagonal OS Hilbert spaces by a continuous rotation. Whole-cluster translation bounds still do not control arbitrary simultaneous complex rotations of internal configurations. Those are substantive remaining symmetry questions.

## Review

Two independent collaborating reviewers and the research lead read and passed the complete proof. They checked the OS contraction, finite orbit and label action, Yukawa fibers, both normal half-plane branches, exponential damping, the exact diagonal disk, two-sided jump cancellation, disintegration, positive-convolution recovery, dense-state passage, and the final polynomial translation domain. The requested explicit support center and fiber identification are included above. The review does not establish the round spectral cone or higher-point rotation invariance.
