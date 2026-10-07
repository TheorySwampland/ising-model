# Review of the lattice vector response

Reviewed [vector-response.md](../work/vector-response.md) in full on 2026-10-08. The review checked its geometry, compensated symmetry, exact ratio identity, support and finite-energy constants, and the interface to [line-spectral.md](../work/line-spectral.md). The separate transfer-operator proof was not duplicated, and no numerical tests were rerun.

## Verdict

The vector construction and equations (1)–(12) pass the algebraic and hypothesis checks below. An initially ambiguous finite-volume sentence following (9) was reported to the research lead and corrected: for arbitrary approximating boxes the uniform estimate is for the *centered covariance*. Such boxes need not preserve the transverse symmetries and their means \(\mu_\Lambda(V_i)\) need not vanish. The raw two-point function equals the covariance in the canonical infinite-volume state, or in a symmetry-preserving finite approximation. The corrected passage was inspected; no unresolved error remains. The reviewed work file was not edited by this reviewer.

A delegated geometry-only check independently verified the half-plane, frustrated plaquettes, all four bulges, both transverse reflections, and the quarter-turn gauge action. It found no geometry or gauge error and performed no numerical tests or file edits.

## Geometry

The dual plaquette of the negative primal edge from \((x,0,k)\) to \((x,1,k)\) occupies

\[
\{y=1/2,\ x'\in[x-1/2,x+1/2],\ z'\in[k-1/2,k+1/2]\}.
\]

Their union over \(x\ge1,k\in\mathbb Z\) is exactly the claimed half-plane. An `xy` plaquette at \(y\in[0,1]\) has negative holonomy precisely when its two vertical sides straddle the step between \(x=0\) and \(x=1\). `yz` plaquettes contain matched negative bonds at their two longitudinal slices, and `xz` plaquettes contain none. Thus the unique frustration line is \(x=y=1/2\).

The four adjacent dual plaquettes have transverse intervals respectively \([1/2,3/2]\), \([-1/2,1/2]\) in the `x` direction, and the same two intervals in the `y` direction. Taking the symmetric difference of the branch sheet with any one of them removes its common boundary segment from \(L\) and inserts its other three boundary edges. The proposed four single-edge flips therefore are exactly the four directed elementary bulges.

## Compensated symmetry

For the reflection \(r_x(x,y,z)=(1-x,y,z)\), the product \(\eta_{uv}\eta_{r_xu,r_xv}\) is negative precisely on all bonds crossing between \(y=0\) and \(y=1\), at every integer \(x\). It is exactly the coboundary of \(g=-1\) for \(y\ge1\), \(g=+1\) for \(y\le0\). The reflection \(r_y(x,y,z)=(x,1-y,z)\) preserves the sign pattern directly.

More generally, for a transverse symmetry \(r\), the equation

\[
g_ug_v=\eta_{uv}\eta_{ru,rv}
\]

gives

\[
\eta_{uv}(T_r\sigma)_u(T_r\sigma)_v
=\eta_{ru,rv}\sigma_{ru}\sigma_{rv}.
\]

Consequently \(T_r\) preserves the Gibbs specification after reindexing, and uniqueness makes it a symmetry of the state. It sends the finite-flip density at \(e_d\) to the one at \(e_{rd}\), with no extra factor. A counterclockwise quarter-turn \(r(x,y,z)=(1-y,x,z)\) gives \(V\circ T_r=(V_y,-V_x)\) in the stated pullback convention. The lifted spin transformations can differ by a global Ising flip; these even bond observables are unaffected, so their square-group vector action is well defined.

Translation along \(z\) and transitivity of this square action prove that \(\mu_\eta(Q_d(k))\) is a single value \(q\). The pointwise bounds on \(Q_d\) give the displayed bounds on \(q\). Each transverse reflection changes the sign of one vector component and preserves the other, so both means and all off-diagonal longitudinal two-point functions vanish. A quarter-turn equates the diagonal functions. This establishes (5), including the absence of a scalar component by exact symmetry.

## Explicit probe and ratio

Writing \(c=\cosh(2\beta_c)\), \(s=\sinh(2\beta_c)\), each positive edge has \(Q=c-s\sigma_e\) while the single negative edge \(e_{+x}\) has \(Q=c+s\sigma_e\). The constants cancel in the opposite differences, giving both signs and the coefficient \(s/(2q)\) in (6).

The vector sector in [Billó et al., equation (3.15)](https://arxiv.org/pdf/1304.4110) is consistent with this construction. For example label the four corners \(1=(1,1)\), \(2=(0,1)\), \(3=(0,0)\), \(4=(1,0)\), so that the paper's negative edge \(41\) is the present right edge. With \(A=\sigma_{41}+\sigma_{23}\) and \(B=\sigma_{34}-\sigma_{12}\), its basis is \(D_1=A-B,D_2=A+B\). The present basis is therefore a rotation and positive rescaling of that basis. The source's displacement interpretation and protected exponent use continuum conformal-defect assumptions; the working note correctly keeps those assumptions conditional.

For \(n\ne0\), the flipped edges are distinct, so the product of their densities is exactly the simultaneous-flip density. At finite volume,

\[
\frac{Z_{\eta^{e,f}}Z_\eta}{Z_{\eta^e}Z_{\eta^f}}
=\frac{\langle Q_eQ_f\rangle_\eta}
{\langle Q_e\rangle_\eta\langle Q_f\rangle_\eta}.
\]

Local convergence and strictly positive bounded denominators give (7), even if the finite-volume one-point ratios are not equal before the limit. Expanding the two differences in (3) gives (8) with coefficient \(1/4\). The sum of the four signs is zero, so subtracting the disconnected constant also leaves that identity unchanged. The expression is linear in the ratios themselves; replacing them by logarithms is not an exact operation. The working note states this distinction correctly.

## Constant and spectral interface

Both components depend on the four corners of one plaquette. Their numerator in (6) has absolute value at most \(2s\), and \(q\ge e^{-2\beta_c}\), hence \(\|V_i\|_\infty\le e^{2\beta_c}s=M\). The two slice supports are at distance \(|n|\). The previously reviewed clustering bound with \(|A|=4\) gives precisely the coefficient \(8M^2\) in (9). Choosing \(r=\lfloor n/2\rfloor\) gives the required limit as \(n\to\infty\).

The spectral theorem requires a bounded real centered observable on a single slice in the same straight background, with all longitudinal bonds positive. Every condition is met. Its measure consequently has total mass \(C(0)\), has no atom at \(1\), and permits an atom at \(0\). Nonnegativity and log convexity follow through that stated theorem. No extension to multi-slice or bent-line probes is being used.

There are four internal edges among the four plaquette vertices. The total number of distinct edges incident to this set is \(4\cdot6-4=20\). Conditional on all exterior spins, each energy exponent lies in an interval of length at most \(40\beta_c\). Each of the 16 configurations therefore has conditional probability at least \(e^{-40\beta_c}/16\), and exactly eight configurations have four-spin product \(+1\).

If \(a=\sigma_{\partial e_{+x}}\), \(b=\sigma_{\partial e_{-x}}\), then

\[
V_x^2=\frac{s^2}{4q^2}(a+b)^2
=\frac{s^2}{q^2}\mathbf1_{\{ab=1\}}.
\]

The infinite-volume mean is zero, so this is the required variance integrand. Combining the conditional probability bound with \(q\le e^{2\beta_c}\) gives exactly

\[
C(0)\ge \frac{s^2}{q^2}\frac{e^{-40\beta_c}}2
\ge\frac{s^2}{2}e^{-44\beta_c}>0.
\]

The constant is deliberately weak but valid. It proves positive total spectral mass, not positive mass near the endpoint \(1\).

## Limit and missing estimate

The thermodynamic limit is taken for each fixed local probe and separation. No claimed simultaneous mesh limit is used. Positive total mass, no endpoint atom, and clustering allow a contact-only limit measure or an exponentially decaying covariance; they do not prove the desired power law. The fixed-mesh modulus does not bound \(a^{-4}C(\lfloor z/a\rfloor)\).

The suggested tail \(\rho([1-\varepsilon,1])\lesssim\varepsilon^4\) is consistent with a \(C(n)\lesssim n^{-4}\) estimate: choose \(n\) of order \(\varepsilon^{-1}\), on which \(\lambda^n\) is bounded below by a positive constant over that interval. A matching nonzero asymptotic needs more information. The proposed factor \(a^{-2}\) for a displacement probe is dimensional motivation from displacement amplitude times segment length; the working note correctly requires a separate operator-matching and shape-Ward argument. It does not infer bulk non-Gaussianity from this vector channel.
