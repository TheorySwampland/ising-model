# Gaussian endpoints and normalized scale flow

**Later strengthening, 2026-10-02.** The [contact-compatible rotation theorem](contact-rotation-extension.md) removes the lower strict-doubling premise from the all-tangent symmetry conclusion below. Absence of the Coulomb tangent alone suffices; mixed contacts and white noise are allowed. The endpoint equivalences and their unresolved exact-model status are unchanged.

Written 2026-09-29. Saturation of the sharp susceptibility comparison at one fixed scale ratio forces convergence of the entire selected field sequence to the Coulomb Gaussian field. Its absence is equivalent to a strict upper bound on relative susceptibility growth, dual to the existing white-noise and lower-growth criterion. Together, the two endpoint exclusions make every normalized field tangent Euclidean invariant. More intrinsically, every minimal compact dilation-invariant tangent family consists of Euclidean-invariant laws. None of these statements proves uniqueness, regular variation, or a constant pure-power normalization for the exact model.

## Normalization and compact flow

Throughout, use the exact critical free nearest-neighbor Ising state in [the problem](../input/problem.md). Put

\[
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
Y_N(f)=\frac{1}{\sqrt{N^3\chi_N}}
\sum_x\sigma_xf(x/N),\qquad Q=[-1,1]^3.
\tag{1}
\]

Let \(\mathcal K\) be the compact set of subsequential laws of \(Y_N\). The [compactness theorem](compactness-route.md) supplies uniform Schwartz moment bounds and convergence of all mixed moments along every law-convergent subsequence. The [arbitrary-tangent theorem](arbitrary-tangent-covariance.md) identifies each covariance with a nonnegative radial measure

\[
C_\mu=c_\mu\delta_0+C_{\mu,0}(x)\,dx,
\qquad
M_\mu(R)=C_\mu(RQ),
\qquad M_\mu(1)=1.
\tag{2}
\]

The function part is continuous away from zero. Along a subsequence with field limit \(\mu\),

\[
\frac{\chi_{\lfloor RN\rfloor}}{\chi_N}
\longrightarrow M_\mu(R)
\tag{3}
\]

locally uniformly for \(R>0\). The boundary of \(RQ\) stays away from zero and carries no covariance mass. The uniform off-origin bounds on this family control thin boundary layers, so \((\mu,R)\mapsto M_\mu(R)\) is continuous. Every \(M_\mu(R)\) is positive: either the contact coefficient is positive, or the positive mass representation makes the nonzero function part positive at every nonzero point. Compactness gives a uniform positive lower bound when \(R\) ranges in a fixed compact subinterval of \((0,\infty)\).

Normalized dilation on this family is

\[
\mathcal D_R\mu
=\operatorname{Law}_\mu\left[
f\longmapsto\frac{Y(f(\cdot/R))}{\sqrt{R^3M_\mu(R)}}
\right].
\tag{4}
\]

It satisfies

\[
M_{\mathcal D_R\mu}(s)=\frac{M_\mu(Rs)}{M_\mu(R)},
\qquad
\mathcal D_R\mathcal D_s=\mathcal D_{Rs}.
\tag{5}
\]

This is the susceptibility version of [the exact normalized flow](normalization-flow.md#exact-normalized-flow). To see directly that it preserves \(\mathcal K\), apply (4) along a sequence defining \(\mu\) and use (3). Replacing the real scale \(RN\) by \(\lfloor RN\rfloor\) changes the smooth tests by \(O(N^{-1})\) in every Schwartz seminorm and the volume factor by \(1+O(N^{-1})\). The uniform moment bounds make these changes negligible. Thus \(\mathcal D_R\mu\) is again a field tangent. The same argument with \(R_j\to R>0\), using the positive normalizer, proves joint continuity. The inverse is \(\mathcal D_{1/R}\).

Define two particular normalized Gaussian laws:

\[
\begin{aligned}
\mathsf W &: \quad C_{\mathsf W}=\delta_0,\\
\mathsf G &: \quad C_{\mathsf G}(x)=\frac{1}{I_Q|x|},
\qquad I_Q=\int_Q|u|^{-1}\,du.
\end{aligned}
\tag{6}
\]

They are the unit-cube white-noise and Coulomb Gaussian laws. Both are fixed by (4). Their membership in \(\mathcal K\) is not assumed.

## A positive spectral defect

The [positive mass representation](radial-mass-representation.md) gives

\[
C_\mu=c\delta_0+
\frac{2\pi^2}{|x|}\int_{[0,\infty)}e^{-m|x|}\,d\nu(m)\,dx,
\qquad
\int\frac{d\nu(m)}{1+m^2}<\infty.
\tag{7}
\]

To separate normalization from the mass parameter, put

\[
K(m)=\int_Q\frac{e^{-m|u|}}{|u|}\,du,
\qquad
\mu_m(dx)=\frac{e^{-m|x|}}{|x|K(m)}\,dx,
\qquad
dw(m)=2\pi^2K(m)\,d\nu(m).
\tag{8}
\]

Then every \(\mu_m\) has unit cube mass, \(\mu_0=C_{\mathsf G}\), and

\[
C_\mu=c\delta_0+\int\mu_m\,dw(m),
\qquad c+w([0,\infty))=1.
\tag{9}
\]

For any fixed \(\lambda>1\), define

\[
D_\lambda(\mu)=1-\frac{M_\mu(\lambda)}{\lambda^2}.
\]

Changing variables in each cube integral gives the exact positive decomposition

\[
\boxed{
D_\lambda(\mu)
=(1-\lambda^{-2})c+
\int d_\lambda(m)\,dw(m),
\qquad
d_\lambda(m)=1-\frac{K(\lambda m)}{K(m)}.
}
\tag{10}
\]

Here \(d_\lambda(0)=0\), and \(d_\lambda(m)>0\) for every \(m>0\), because the integrand defining \(K\) decreases strictly. Thus \(D_\lambda\ge0\), and it is zero exactly when there is no contact and the mass measure is supported at zero. The unit normalization then gives the Coulomb covariance in (6).

At the other endpoint, positivity of the function part on every annulus gives

\[
1\le M_\mu(\lambda)\le\lambda^2,
\qquad
M_\mu(\lambda)=1\Longleftrightarrow C_\mu=\delta_0,
\qquad
M_\mu(\lambda)=\lambda^2\Longleftrightarrow C_\mu=C_{\mathsf G}.
\tag{11}
\]

These covariance equalities identify the full Ising tangent laws. The [contact theorem](contact-white-noise-criterion.md) identifies a pure-contact tangent as Gaussian white noise. The [Coulomb Gaussian lemma](euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent) identifies a Coulomb tangent as \(\mathsf G\): OS-null Laplacian tests give harmonicity of \(U_4\), the minimum over the three Ising pairing bounds removes its singularities, and the all-order Wick-defect inequality identifies the Gaussian hierarchy. Consequently the two equality cases in (11) occur exactly at \(\mathsf W\) and \(\mathsf G\), respectively.

## A quantitative covariance bound

The defect in (10) controls more than a zero set. Elementary differentiation and rescaling give

\[
K(0)=I_Q,\qquad K'(0)=-8,
\qquad K(m)\sim\frac{4\pi}{m^2}\quad(m\to\infty).
\tag{12}
\]

For the last relation, substitute \(v=mu\); the expanding cubes \(mQ\) exhaust \(\mathbb R^3\), and
\(\int_{\mathbb R^3}e^{-|v|}|v|^{-1}dv=4\pi\).
It follows that

\[
d_\lambda(m)\sim\frac{8(\lambda-1)}{I_Q}m\quad(m\downarrow0),
\qquad
d_\lambda(m)\longrightarrow1-\lambda^{-2}\quad(m\to\infty).
\]

Strict positivity and continuity on intermediate compact intervals therefore supply \(a_\lambda>0\) with

\[
d_\lambda(m)\ge a_\lambda\min(m,1).
\tag{13}
\]

In particular,

\[
c\le\frac{D_\lambda}{1-\lambda^{-2}},
\qquad
w([b,\infty))\le
\frac{D_\lambda}{a_\lambda\min(b,1)}
\quad(b>0).
\tag{14}
\]

For a signed Radon measure \(\eta\), write
\(\|\eta\|_{-4}=\int(1+|x|)^{-4}\,d|\eta|(x)\).
There is an absolute finite constant \(A\) such that

\[
\|\mu_m-\mu_0\|_{-4}\le A\min(m,1).
\tag{15}
\]

For \(m\le1\), use \(K(m)\ge K(1)>0\), \(|K(m)-I_Q|\le8m\), and \(|e^{-mr}-1|\le mr\). The density difference is bounded by a constant times \(m(1+r^{-1})\); this is integrable with the displayed weight in dimension three. For \(m\ge1\),
\(\mu_m(\mathbb R^3)=4\pi/[m^2K(m)]\)
is uniformly bounded by (12) and positivity on a compact interval. The weighted mass of \(\mu_0\) is finite, proving (15) in that range.

Since \(c+w([0,\infty))=1\), subtract \(\mu_0\) in (9), apply (13)–(15), and include the fixed finite norm of \(\delta_0-\mu_0\). This gives

\[
\boxed{
\|C_\mu-C_{\mathsf G}\|_{-4}
\le B_\lambda D_\lambda(\mu).
}
\tag{16}
\]

There is a quantitative higher-moment consequence on a strict reflected cut. Fix a coordinate reflection \(\vartheta\) and a real \(g\in C_c^\infty\) supported strictly in its positive half-space. Put

\[
h_g(z)=\int\Delta g(x)\Delta g(\vartheta x-z)\,dx,
\qquad L_g=\|(1+|z|)^4h_g(z)\|_\infty.
\]

The function \(h_g\) is smooth, compactly supported, and supported away from zero: if \(g\)'s support has normal distance \(a>0\), the normal coordinate of every point in \(\operatorname{supp}h_g\) is at most \(-2a\). The OS norm is \(\langle C_\mu,h_g\rangle\). Coulomb harmonicity gives \(\langle C_{\mathsf G},h_g\rangle=0\), so (16) proves

\[
0\le\|Y(\Delta g)\|_{\mathrm{OS},\mu}^2
\le B_\lambda L_g D_\lambda(\mu).
\tag{16a}
\]

For every positive-half-space polynomial \(A\), OS Cauchy–Schwarz therefore gives

\[
\left|\mathbb E_\mu[(\Theta Y(\Delta g))A]\right|
\le\sqrt{B_\lambda L_g D_\lambda(\mu)}\,
\|A\|_{\mathrm{OS},\mu}.
\tag{16b}
\]

For a fixed polynomial, its norm is uniformly bounded on \(\mathcal K\) by the inherited moment bounds. Thus (16b) is a square-root rate for a tested higher-moment Laplacian defect across that strict cut. It is an OS estimate, not a small ordinary variance for \(Y(\Delta g)\); it supplies no quantitative analytic-continuation bound at arbitrary configurations.

On each fixed compact annulus, all derivatives of the density difference satisfy the same linear estimate with an annulus- and derivative-dependent constant. For small \(m\), differentiate the smooth Yukawa density there and use its \(O(m)\) difference from \(\mu_0\); for large \(m\), the polynomial factors from differentiation and from \(K(m)^{-1}=O(m^2)\) are absorbed by exponential decay away from zero.

There is a tested lattice consequence, but not a lattice total-variation claim. Put
\(C_N=\chi_N^{-1}\sum_xG(x)\delta_{x/N}\)
and \(D_{\lambda,N}=1-\chi_{\lfloor\lambda N\rfloor}/(\lambda^2\chi_N)\). For every Schwartz test \(h\), subsequence compactness and (16) give

\[
\limsup_{N\to\infty}
\left[
|\langle C_N-C_{\mathsf G},h\rangle|
-B_\lambda\|(1+|x|)^4h\|_\infty D_{\lambda,N}
\right]\le0.
\tag{17}
\]

The finite-lattice deficit can be slightly negative, but all its limit points are nonnegative by (3) and (11). The atomic measures \(C_N\) do not converge in total variation to a continuous density; (17) asserts convergence only after a fixed test.

## One scalar saturation determines the field limit

Fix \(\lambda>1\) and any integer sequence \(N_j\to\infty\). Then

\[
\boxed{
\frac{\chi_{\lfloor\lambda N_j\rfloor}}{\chi_{N_j}}
\longrightarrow\lambda^2
\quad\Longleftrightarrow\quad
Y_{N_j}\longrightarrow\mathsf G
\text{ in law and every mixed Schwartz moment}.
}
\tag{18}
\]

For the forward implication, extract a field limit from any subsequence. Equation (3) and saturation give the upper equality case of (11), whose unique field law is \(\mathsf G\). Compactness then makes the entire chosen sequence converge to that law; uniform integrability supplies its moments. Conversely, law convergence to \(\mathsf G\) gives moment convergence, and the covariance-measure and boundary-layer identification in (3) gives the ratio limit. The same proof at the lower endpoint gives

\[
\frac{\chi_{\lfloor\lambda N_j\rfloor}}{\chi_{N_j}}
\longrightarrow1
\quad\Longleftrightarrow\quad
Y_{N_j}\longrightarrow\mathsf W
\text{ in law and every mixed Schwartz moment}.
\tag{19}
\]

In particular, (18) applied to all integers \(N\) is a full normalized-law convergence criterion involving only one scalar ratio at one fixed scale. The special rigidity of the extremal ratio replaces the two incommensurate scale conditions needed in the general normalization theorem. It still does not fix a pure-power amplitude.

There is also a law-level stability modulus. Fix a metric for law convergence on the common compact closure of sufficiently large-scale laws together with \(\{\mathsf G\}\), or fix any finite list of mixed Schwartz moments. For every tolerance \(\varepsilon>0\), some \(\delta>0\) and \(N_0\) make

\[
N\ge N_0,\qquad
\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}
\ge\lambda^2(1-\delta)
\tag{20}
\]

sufficient for the law and the chosen moments to be within \(\varepsilon\) of \(\mathsf G\). Such a metric is available from the common characteristic-functional equicontinuity, as in the normalized-flow note; adjoining the one Gaussian law also covers the case \(\mathsf G\notin\mathcal K\). Otherwise a sequence violating this conclusion with \(\delta\downarrow0\) would contradict (18). This compactness proof gives no explicit rate for higher moments. Equation (16), in contrast, is a linear covariance bound.

Thus a fixed nonzero nonnegative test with a uniformly positive normalized fourth defect

\[
\frac{-\kappa_4(Y_N(f))}{\mathbb E[Y_N(f)^2]^2}\ge\varepsilon>0
\quad\text{for all sufficiently large }N
\tag{21}
\]

excludes both Gaussian endpoints. The variance denominator is bounded above and away from zero for such a fixed test, by the block comparison. No bound of the form (21) has been proved for the exact critical model here.

## Strict upper growth is exactly the absence of a Coulomb tangent

The following statements are equivalent:

* \(\mathsf G\notin\mathcal K\).
* For some \(\delta>0\) and all sufficiently large integers \(N\),
    \[
    \chi_{2N}\le(4-\delta)\chi_N.
    \tag{22}
    \]
* For some \(A<\infty\), \(\varepsilon>0\), and \(N_0\),
    \[
    \frac{\chi_M}{\chi_N}\le
    A(M/N)^{2-\varepsilon}
    \qquad(M\ge N\ge N_0).
    \tag{23}
    \]

For the first equivalence, if (22) fails, the asymptotically sharp upper bound \(\limsup\chi_{2N}/\chi_N\le4\) supplies a sequence approaching four. Equation (18) gives a Coulomb tangent. Conversely, a sequence converging to \(\mathsf G\) violates every eventual strict gap in (22). Equivalently, continuity and (11) show that the maximum of \(M_\mu(2)\) over a compact family excluding \(\mathsf G\) is strictly below four.

Iterating (22), and bracketing \(M/N\) between adjacent powers of two, proves (23) with exponent \(\log_2(4-\delta)<2\), after adjusting the constant. Conversely, (23) excludes a Coulomb tangent: choose a fixed \(r>1\) so large that \(Ar^{2-\varepsilon}<r^2\), and pass to the limit in the ratio at scale \(r\).

For every fixed \(\lambda>1\), this also gives

\[
\mathsf G\in\mathcal K
\quad\Longleftrightarrow\quad
\limsup_{N\to\infty}
\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}=\lambda^2.
\tag{24}
\]

The strict relative estimate (23) implies \(\limsup\log\chi_N/\log N<2\). The converse is not asserted: an absolute upper growth exponent does not by itself control ratios between all sufficiently large pairs of scales. Equation (24) can detect near-quadratic relative windows without an a priori exponent.

The lower counterpart is [the white-noise criterion](contact-white-noise-criterion.md): absence of \(\mathsf W\) is equivalent to eventual \(\chi_{2N}\ge(1+\delta)\chi_N\). Together with (22), exclusion of both Gaussian endpoints is therefore exactly an eventual two-sided strict doubling bound.

## The point-insertion lemma permits ultraviolet exponents below three

The [summable-envelope construction](euclidean-tangent-field.md#an-integrable-tail-point-insertion-lemma) was stated with ultraviolet exponent \(1<u<2\). Retain its requirement that the entire covariance is represented by a function, with no contact term. Its proof extends to

\[
1<u<3,
\qquad
0\le C(x)\le w(|x|),
\quad w\text{ nonincreasing},
\quad w(r)\le Ar^{-u}\ (r\le1),
\quad \int_1^\infty w(r)\,dr<\infty.
\tag{25}
\]

All the other polynomial reflection-positivity, pairing, separated-analyticity, and round-spectrum inputs remain unchanged. Here are the exponent-dependent steps.

For a radial mollifier of radius less than \(t/8\), the reflected insertion grid has row bound

\[
K_t=2\sum_{k\ge1}w(kt/2)\le B^2t^{-u}
\qquad(0<t\le1).
\tag{26}
\]

The ultraviolet sum uses \(\sum k^{-u}<\infty\), requiring only \(u>1\). The tail is bounded by a constant times \(t^{-1}\int_1^\infty w\), which is absorbed by \(t^{-u}\). The endpoint pairing count, OS root estimate, and null descent are unchanged, and yield \(\|T_{t,\epsilon}\|\le\sqrt{K_t}\).

For the strong point limit, special insertions stay separated from each other and from the endpoint supports. Each remaining endpoint pair is integrated against compact envelopes with majorant \(|x-y|^{-u}\). This is locally integrable precisely in the required range \(u<3\). Different covariance pairs use disjoint integration variables, so higher-degree polynomials impose no stronger integrability condition. The same observation makes every full moment measure absolutely continuous, with no collision-diagonal mass.

The limits therefore give bounded self-adjoint \(T_t\), exact heat consistency, and \(\|T_t\|\le Bt^{-u/2}\) for small \(t\). The full ordered round tube uses \(t=\min(d/2,1/2)\), where \(d\) is its minimum margin. Its entire angular continuation exists at every order; the initial growth need not itself prove a rotation identity.

In the endpoint-cluster induction, invariance at order \(2k\) makes the two endpoint norms independent of the imaginary angle. Only two middle operators remain, with \(t\asymp e^{-|\operatorname{Im}\theta|}\), giving

\[
|S_{2k+2}(R_{a+ib}x)|\le C_xe^{u|b|}.
\tag{27}
\]

The entire angular function has period \(\pi/2\). Since \(u<3<4\), every nonconstant Fourier mode is killed by contour shifting. Thus the induction starts from radial covariance and proves rotations at every order. The previously proved finite-mirror analyticity needs boundedness away from collisions, not \(u<2\); the round polynomial cone likewise imposes no such ultraviolet restriction. No other step of the construction uses that earlier upper bound.

Consequently (25), together with radial covariance and the retained Ising tangent properties, implies Euclidean invariance of the full moment hierarchy and law, as well as reflection positivity at every affine plane. This extension still requires an integrable one-dimensional radial tail. It asserts bounded sandwiched point insertions, not an unsandwiched point operator.

## Endpoint-free compact families are Euclidean

Let \(\mathcal A\subset\mathcal K\) be a nonempty compact family invariant under all normalized dilations (4). Suppose

\[
\mathsf W\notin\mathcal A,
\qquad \mathsf G\notin\mathcal A.
\tag{28}
\]

Continuity and the two equality cases in (11) give constants

\[
1<q_-\le M_\mu(2)\le q_+<4
\qquad(\mu\in\mathcal A).
\tag{29}
\]

Applying this to \(\mathcal D_R\mu\) and using (5) gives the same inequalities for \(M_\mu(2R)/M_\mu(R)\), for every \(R>0\). Dyadic iteration, with monotonicity between adjacent scales, yields uniformly in \(\mu\)

\[
M_\mu(r)\le A
\begin{cases}
r^\alpha,&0<r\le1,\\
r^\beta,&r\ge1,
\end{cases}
\qquad
0<\alpha<\beta<2.
\tag{30}
\]

One may initially take \(\alpha=\log_2q_-\), \(\beta=\log_2q_+\), and then weaken the exponents slightly to make the displayed inequalities strict. In particular \(M_\mu(r)\to0\) as \(r\downarrow0\), so every contact coefficient vanishes.

The radial mass representation makes \(C_{\mu,0}(r)\) nonincreasing. Integrating over the Euclidean ball of radius \(r\), contained in \(rQ\), gives

\[
C_{\mu,0}(r)\le\frac{3M_\mu(r)}{4\pi r^3}.
\tag{31}
\]

Equations (30)–(31) therefore give a uniform ultraviolet exponent \(u=3-\alpha\in(1,3)\), and an infrared exponent \(v=3-\beta>1\). Their piecewise envelope is nonincreasing and integrable at infinity. The extended point-insertion lemma applies to every member of \(\mathcal A\), proving:

\[
\boxed{\text{Every law in an endpoint-free compact dilation family is Euclidean invariant.}}
\tag{32}
\]

Taking \(\mathcal A=\mathcal K\), this conclusion holds whenever both Gaussian endpoint tangents are absent. Equivalently, it holds under an eventual lattice bound

\[
1+\delta\le\frac{\chi_{2N}}{\chi_N}\le4-\varepsilon
\qquad(N\ge N_0),
\quad\delta,\varepsilon>0.
\tag{33}
\]

This condition implies no unique field law or homogeneous covariance. It supplies uniform relative-scale control sufficient for symmetry.

Under (33), for every fixed rotation \(R\), order \(n\), and Schwartz tests, compactness and all-tangent Euclidean symmetry give the full-family identities

\[
\mathbb E\prod_{j=1}^nY_N(f_j\circ R)
-\mathbb E\prod_{j=1}^nY_N(f_j)
\longrightarrow0.
\tag{34}
\]

Otherwise a subsequence with a nonvanishing difference would have a further moment-convergent subsequence with a rotation-invariant limit. The same argument gives infinitesimal rotational Ward identities. For example, with \(Bf=x_1\partial_2f-x_2\partial_1f\),

\[
\sum_{i=1}^n\mathbb E\left[
Y_N(Bf_i)\prod_{j\ne i}Y_N(f_j)
\right]\longrightarrow0.
\tag{35}
\]

Replacing derivatives by centered differences of mesh \(N^{-1}\) changes each test by \(O(N^{-2})\) in every Schwartz seminorm, so the lattice version also follows. Equations (34)–(35) hold for joint cumulants as well, since each is a fixed polynomial in moments. They do not supply special conformal identities or a non-Gaussian lower bound. Condition (21), if established, would be one sufficient way to obtain (33).

## Minimal families and recurrence

Every nonempty compact invariant family contains a minimal nonempty compact invariant subfamily: order such subfamilies by inclusion and use compactness for intersections of chains. Let \(\mathcal A\) be minimal. If it contains \(\mathsf W\) or \(\mathsf G\), the corresponding Gaussian fixed singleton is already an invariant subfamily, so minimality makes \(\mathcal A\) that singleton. If it contains neither, (32) applies. Therefore

\[
\boxed{\text{Every minimal compact normalized-dilation family consists of Euclidean laws.}}
\tag{36}
\]

In particular, every tangent's two-sided dilation-orbit closure contains a Euclidean tangent. The same is true in its large-scale omega-limit set: the nested compact sets
\(\overline{\{\mathcal D_R\mu:R\ge T\}}\)
have a nonempty intersection as \(T\to\infty\); that intersection is invariant in both directions, and hence contains a minimal family. A uniformly recurrent tangent, meaning one whose orbit closure is minimal, is itself Euclidean invariant.

There is a sharper formulation for a possible asymmetric tangent. If \(\mu\) is not Euclidean invariant, its compact two-sided orbit closure cannot satisfy (28), by (32). Thus

\[
\mu\text{ not Euclidean invariant}
\quad\Longrightarrow\quad
\mathsf W\text{ or }\mathsf G
\text{ belongs to its dilation-orbit closure}.
\tag{37}
\]

Neither (36) nor (37) asserts that a minimal family is a singleton, that its members are homogeneous, or that the lattice orbit approaches one of them uniquely. No contraction of the flow has been established.

## A nonsummable tail supplies a Coulomb limit along further dilations

The mass representation gives an intrinsic version of one obstruction in (37). For any \(\mu\in\mathcal K\), put \(h(R)=M_\mu(R)/R^2\). It is positive and nonincreasing. Moreover,

\[
\int_1^\infty h(R)\,\frac{dR}{R}<\infty
\quad\Longleftrightarrow\quad
\int_1^\infty C_{\mu,0}(r)\,dr<\infty.
\tag{38}
\]

Indeed, Tonelli writes the left side as
\(\frac12\int\max(1,|x|_\infty)^{-2}\,dC_\mu(x)\).
Its contact and bounded-region parts are finite, and radial integration outside that region compares its remaining part to \(\int_1^\infty C_{\mu,0}(r)dr\).

Suppose these integrals diverge. For each integer \(j\ge2\), there are arbitrarily large \(A\) with

\[
h(2^{2j}A)\ge(1-1/j)h(A).
\tag{39}
\]

Otherwise an eventual fixed-factor contraction, iterated at scale \(2^{2j}\), would make \(h(R)\le CR^{-a}\) for some \(a>0\), contradicting divergence in (38). Choose such \(A_j\to\infty\) and set \(R_j=2^jA_j\). Monotonicity then gives, for every fixed \(r>0\),

\[
\frac{h(rR_j)}{h(R_j)}\longrightarrow1,
\qquad
M_{\mathcal D_{R_j}\mu}(r)
=r^2\frac{h(rR_j)}{h(R_j)}\longrightarrow r^2.
\tag{40}
\]

Every limit of these dilated laws has saturated covariance and hence is \(\mathsf G\). Compactness proves convergence of the whole chosen dilation sequence, with every moment. Thus a nonsummable tail yields a Coulomb Gaussian tangent in the large-scale orbit closure, even when the starting mass measure has no atom at zero. This does not make its point-insertion operator bounded, nor does it show that the original undilated field was Gaussian.

## Remaining normalization problem and review

The new scalar equality case is a genuine convergence criterion at an extremal covariance. Away from the endpoints, strict two-sided scale bounds prove symmetry but do not force a single scale ratio, a homogeneous tangent, or convergence of the slowly varying normalization. The Ising-specific input is the identification of the two Gaussian endpoint laws; positive spectral mixtures alone do not determine the higher hierarchy.

For the exact model, neither endpoint exclusion in (33), nor a full-family saturation limit in (18), has been proved here. The original full pure-power non-Gaussian conformal limit remains unresolved. The explicit covariance defect (16) and the conditional non-Gaussian criterion (21) isolate quantitative inputs that would strengthen normalization control without pretending that a thermal or geometric exponent has been established.

The research lead and two independent collaborating reviewers read and passed the complete note. Their checks covered susceptibility normalization and floor errors, continuity of the compact flow, the positive mass defect and weighted total-variation estimate, scalar saturation and full chosen-sequence convergence, the strict relative-growth equivalence, the entire ultraviolet extension against the inherited analyticity and spectral hypotheses, compact-family and minimal-family symmetry, full-family Ward limits, and the nonsummable-tail selection. The tested Laplacian addition (16a)–(16b) received separate complete written reviews from the research lead and the operator reviewer, including its strict support, OS rather than ordinary variance, and square-root-rate scope. The law-level modulus explicitly includes the Gaussian comparison law in its metric domain. No uniqueness, regular-variation, pure-power-amplitude, or special conformal conclusion is asserted without its stated additional hypotheses.
