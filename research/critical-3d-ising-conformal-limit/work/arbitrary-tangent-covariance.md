# Radiality of arbitrary covariance tangents

Written 2026-09-29. Independent full written reviews passed. The argument below proves that every susceptibility-normalized covariance tangent is radial, including a possible contact term. It complements the selected-scale construction in [the radial tangent note](radial-tangent-field.md). It does not identify one profile or establish rotational invariance of the field law.

The new analytic step replaces finite transverse plane traces by an outward normal shift. The shift produces bounded reflection-positive kernels, whose spectral measures have a consistent limit. After removing a physical-space contact term, local integrability forces the resulting spectral density to vanish at large momentum. The mirror argument then needs only an \(o(M^2)\) complex-growth bound.

## Analytic statement

Let

\[
C=c\delta_0+C_0(x)\,dx,\qquad c\ge0,
\tag{1}
\]

be a positive Radon measure on \(\mathbb R^3\), regarded as a tempered covariance distribution. Assume the following.

* \(C_0\) is nonnegative and locally integrable, with a continuous representative on \(\mathbb R^3\setminus\{0\}\).
* For some \(A<\infty\),
    \[
    C_0(x)\le A|x|^{-1}\qquad(|x|\ge1).
    \tag{2}
    \]
* The distribution is invariant under signed coordinate permutations and is reflection positive for the mirrors with normals
    \[
    \mathcal N=\{e_i\}
    \cup\{(e_i\pm e_j)/\sqrt2:i<j\}.
    \tag{3}
    \]

Reflection positivity is tested with smooth compact functions supported strictly inside the corresponding open half-space. Positive definiteness of \(C\) may be included as a covariance hypothesis, but the proof derives positive definiteness of \(C_0\) directly from these assumptions.

Then both \(C_0\) and \(C\) are rotationally invariant. More precisely, with the Bochner convention

\[
C_0(x)=\int e^{ik\cdot x}\,d\gamma_0(k),
\]

one has

\[
\begin{gathered}
d\gamma_0(k)=F(k)\,dk,\qquad F\ge0,\\
F\text{ real analytic on }\mathbb R^3\setminus\{0\},\\
F(k)\le B(1+|k|^{-2}),\qquad
\lim_{R\to\infty}\sup_{|k|\ge R}F(k)=0,
\tag{4}
\end{gathered}
\]

and \(F\) is radial. No plane trace of \(C_0\), normal-fiber integrability of \(F\), homogeneous scaling, or power bound at the physical origin is assumed.

## Removing the contact term

For a mirror with normal \(n\), write \(x=(t,u)\in\mathbb R\times n^\perp\). If both test arguments lie strictly in \(t>0\), their reflected displacement has normal component \(t_x+t_y>0\). Consequently \(\delta_0\) makes zero contribution to the reflection-positive form. Thus \(C_0\) retains every reflection positivity in (3).

The contact term is itself invariant under every orthogonal map. Subtracting it also preserves all the stated mirror and cubic invariances. It remains to prove the claim for \(C_0\).

## A bounded shifted kernel

Fix an allowed normal \(n\) and \(\varepsilon>0\). Define

\[
C_\varepsilon(t,u)=C_0(|t|+\varepsilon,u).
\tag{5}
\]

This definition is made separately for each chosen normal. The shift need not preserve positivity for the other mirrors.

The function \(C_\varepsilon\) is bounded and continuous on all of \(\mathbb R^3\): its arguments remain a distance at least \(\varepsilon\) from the physical origin, and (2) bounds its tail. It is even in \(t\). It is reflection positive for this normal, since its form on positive times is the original form with every normal coordinate translated by \(\varepsilon/2\).

There is also ordinary positive definiteness in the full three-dimensional translation group. Here are the matrix details.

Fix transverse points \(u_1,\ldots,u_m\), and put

\[
H_\varepsilon(t)
=\big[C_0(t+\varepsilon,u_a-u_b)\big]_{a,b=1}^m,
\qquad t\ge0.
\tag{6}
\]

This is a bounded continuous matrix-valued function. Its block-Hankel matrices are positive:

\[
\sum_{i,j}v_i^*H_\varepsilon(t_i+t_j)v_j\ge0,
\qquad t_i\ge0,\quad v_i\in\mathbb C^m.
\tag{7}
\]

To obtain (7), apply the original reflection positivity to small bumps about the points \((t_i+\varepsilon/2,u_a)\), with coefficients given by the components of \(v_i\). All normal coordinates are strictly positive; continuity away from zero permits the bumps to shrink.

The bounded semigroup extension in [Neeb–Ólafsson, Remark 3.2(b), together with Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1) says that \(H_\varepsilon(|t|)\) is an ordinary positive-definite matrix-valued function on \(\mathbb R\). Equivalently, there is a finite positive-semidefinite matrix-valued measure \(Q_\varepsilon\) on \([0,\infty)\) such that

\[
H_\varepsilon(t)=\int e^{-Et}\,dQ_\varepsilon(E),\qquad t\ge0.
\tag{8}
\]

One can obtain the matrix measure by applying the bounded scalar Hankel representation to \(v^*H_\varepsilon(t)v\), and then polarizing; uniqueness of scalar Laplace transforms supplies consistency and positivity.

For arbitrary full-space points \((s_i,u_i)\) and coefficients \(a_i\), choose \(v_i=a_i e_i\) in the matrix positive-definiteness statement. This gives

\[
\sum_{i,j}\overline{a_i}a_j
C_0(|s_i-s_j|+\varepsilon,u_i-u_j)\ge0.
\tag{9}
\]

In terms of (8), the same conclusion follows from the Schur product of the positive matrix measure and the positive matrix \([e^{-E|s_i-s_j|}]\). Thus \(C_\varepsilon\) is positive definite on \(\mathbb R^3\).

Normal reflection invariance of \(C_0\) gives

\[
C_\varepsilon(t,u)=
\begin{cases}
C_0(t+\varepsilon,u),&t\ge0,\\
C_0(t-\varepsilon,u),&t<0.
\end{cases}
\]

Ordinary translation continuity in \(L^1_{\mathrm{loc}}\), applied separately on the two half-spaces, proves \(C_\varepsilon\to C_0\) in \(L^1_{\mathrm{loc}}\). No monotone domination toward the plane is needed. At large \(|x|\), the outward shift increases the Euclidean radius, so (2) gives the uniform majorant \(A/|x|\). Local convergence and this tail bound imply

\[
C_\varepsilon\longrightarrow C_0
\quad\text{in }\mathcal S'(\mathbb R^3).
\tag{10}
\]

Positive definiteness is closed under this convergence. Therefore \(C_0\) has a positive tempered Bochner measure \(\gamma_0\).

## A consistent Laplace measure

For each \(\varepsilon>0\), the bounded continuous covariance \(C_\varepsilon\) has a finite Bochner measure \(\gamma_\varepsilon\), of total mass \(C_0(\varepsilon,0)\). Finite-measure disintegration supplies a joint Laplace–Fourier representation

\[
C_\varepsilon(t,u)
=\int_{[0,\infty)\times n^\perp}
e^{-E|t|}e^{ik\cdot u}\,d\mu_\varepsilon(E,k),
\tag{11}
\]

where \(\mu_\varepsilon\) is positive and finite.

For clarity, the construction of (11) uses no joint density assumption. Disintegrate \(\gamma_\varepsilon(dq,dk)=\eta_k(dq)\nu_\varepsilon(dk)\), with \(\eta_k\) a probability measure. Its normal Fourier transforms \(h_k(t)\) are continuous and positive definite. Normal reflection makes them even. Transverse Fourier localization of reflection positivity shows that the Hankel matrices \([h_k(t_i+t_j)]\) are positive for almost every \(k\). First use rational times and rational complex coefficients, obtaining a single exceptional null set, and then use continuity. Proposition 3.1 of the cited source gives probability measures on \(E\ge0\) representing each \(h_k\). The measures depend measurably on \(k\), because their Laplace transforms at rational positive times determine them and are measurable. Combining them with \(\nu_\varepsilon\) proves (11). This is the finite-measure part of the argument already used in [spectral density regularity](spectral-density-regularity.md#measurable-one-dimensional-representation).

If \(\varepsilon'>\varepsilon\), then for \(t\ge0\),

\[
C_{\varepsilon'}(t,u)
=C_\varepsilon(t+\varepsilon'-\varepsilon,u).
\]

Uniqueness of the joint Laplace–Fourier transform of finite measures therefore gives the exact consistency relation

\[
d\mu_{\varepsilon'}(E,k)
=e^{-(\varepsilon'-\varepsilon)E}\,d\mu_\varepsilon(E,k).
\tag{12}
\]

Define the positive, possibly infinite measure

\[
d\mu_n(E,k)=e^E\,d\mu_1(E,k).
\]

It is sigma finite, and (12) implies

\[
d\mu_\varepsilon=e^{-\varepsilon E}\,d\mu_n
\quad\text{for every }\varepsilon>0.
\tag{13}
\]

Moreover,

\[
C_0(t,0)=\int e^{-tE}\,d\mu_n(E,k)\longrightarrow0
\quad(t\to\infty)
\]

by (2). Monotone convergence, or dominated convergence after fixing any positive time, excludes \(\mu_n(\{0\}\times n^\perp)\).

Fourier transformation of \(e^{-E|t|}\), followed by (13), gives

\[
\gamma_\varepsilon(A)=
\int e^{-\varepsilon E}
\int_{\mathbb R}\mathbf1_A(qn+k)
\frac{E}{\pi(q^2+E^2)}\,dq\,d\mu_n(E,k).
\]

These are increasing positive measures as \(\varepsilon\downarrow0\). Equation (10) identifies their distributional limit with \(\gamma_0\). Testing first with nonnegative compactly supported smooth functions shows that the monotone measure limit is locally finite and equals \(\gamma_0\). Thus

\[
\boxed{
\gamma_0(A)=
\int_{(0,\infty)\times n^\perp}
\int_{\mathbb R}\mathbf1_A(qn+k)
\frac{E}{\pi(q^2+E^2)}\,dq\,d\mu_n(E,k).
}
\tag{14}
\]

This ordinary positive resolvent representation is the replacement for finite transverse plane traces. It is valid for every allowed normal separately. The total mass of \(\mu_n\) over a compact transverse set is not asserted finite.

## Spectral mass and a density

Gaussian testing gives

\[
\gamma_0(B(0,R))
\le C R^3 I(R),
\qquad
I(R):=\int e^{-R^2|x|^2/2}C_0(x)\,dx.
\tag{15}
\]

For \(0<R\le1\), local integrability and (2) imply

\[
I(R)\le C+C R^{-2},\qquad
\gamma_0(B(0,R))\le C R.
\tag{16}
\]

In particular \(\gamma_0(\{0\})=0\). For \(R\ge1\), \(I(R)\le I(1)<\infty\). Since \(C_0(x)\,dx\) has no atom at the physical origin, dominated convergence gives \(I(R)\to0\). Consequently

\[
\gamma_0(B(0,R))=o(R^3)\qquad(R\to\infty).
\tag{17}
\]

The directional comparison from [spectral density regularity](spectral-density-regularity.md#directional-comparison) applies unchanged to (14). Indeed the ratio of resolvent densities under a normal translation is

\[
\frac{q^2+E^2}{(q+h)^2+E^2},
\]

which is uniformly comparable to one when the two normal momenta stay between fixed positive multiples of the observation radius. Positivity makes this comparison valid also for an infinite \(\mu_n\).

Here is the local geometry. At \(k_0\ne0\), put \(R=|k_0|\), choose \(i\) with \(|(k_0)_i|\ge R/\sqrt3\), and choose signs so that the components add in absolute value in

\[
n_1=e_i,\qquad
n_2=(e_i+\epsilon_j e_j)/\sqrt2,\qquad
n_3=(e_i+\epsilon_l e_l)/\sqrt2.
\]

These normals have determinant of magnitude \(1/2\) and \(|n_a\cdot k_0|\ge R/\sqrt6\). Their inverse basis matrices are uniformly bounded. For a sufficiently small universal \(c_0\), translating a set \(A\subset B(k_0,c_0R)\) by \(h\), \(|h|<c_0R\), can therefore be performed by three such normal translations while keeping every relevant normal momentum comparable to \(R\). Equation (14) gives

\[
M^{-1}\gamma_0(A)\le\gamma_0(A+h)\le M\gamma_0(A)
\tag{18}
\]

with universal \(M\).

Average over \(h\) using a smooth probability density \(\eta_R\) supported in this small ball, bounded by \(CR^{-3}\). Fubini gives

\[
M^{-1}\gamma_0(A)\le
\int_A J_R(k)\,dk
\le M\gamma_0(A),
\qquad
J_R(k)=\int\eta_R(y-k)\,d\gamma_0(y).
\tag{19}
\]

Thus \(\gamma_0\) is absolutely continuous off zero, with an essentially locally bounded density \(F\) satisfying

\[
F(k)\le C R^{-3}\gamma_0(B(0,2R))
\quad\text{near }k_0,\qquad R=|k_0|.
\tag{20}
\]

Equation (16) excludes the remaining point mass. Equations (16), (17), and (20) give, initially almost everywhere,

\[
0\le F(k)\le B(1+|k|^{-2}),\qquad
\operatorname*{ess\,sup}_{|k|\ge R}F(k)\longrightarrow0.
\tag{21}
\]

The convergence at infinity is uniform in direction because the constants in (18)–(20) are universal.

## Stieltjes continuation without integrable fibers

For a fixed normal, introduce the weighted measure

\[
d\sigma_n(E,k)
=\frac{E}{\pi(1+E^2)}\,d\mu_n(E,k).
\tag{22}
\]

For every compact transverse set \(K\),

\[
\sigma_n((0,\infty)\times K)
\le4\gamma_0(\{qn+k:1\le q\le2,\ k\in K\})<\infty.
\tag{23}
\]

The inequality follows by integrating the resolvent in (14) over \(1\le q\le2\). Since \(\gamma_0=F\,dk\), the transverse marginal of \(\sigma_n\) is also absolutely continuous with respect to transverse Lebesgue measure. Disintegrate it to obtain finite measures \(\rho_{n,k}\) for almost every transverse \(k\). Equation (14) becomes

\[
F(qn+k)=S_{n,k}(q^2),\qquad
S_{n,k}(z)=
\int_{(0,\infty)}
\frac{1+E^2}{z+E^2}\,d\rho_{n,k}(E),
\tag{24}
\]

almost everywhere. These are ordinary Stieltjes functions, holomorphic off the nonpositive real axis. In particular,

\[
|S_{n,k}(re^{i\theta})|
\le\sec(\theta/2)S_{n,k}(r),
\qquad r>0,\quad|\theta|<\pi.
\tag{25}
\]

Unlike the finite-trace argument, this does not claim that \(q\mapsto F(qn+k)\) is integrable. The weight in (22) is sufficient.

The analytic reconstruction in the existing density proof now applies using the local bound (20). At a nonzero momentum, use the three normals above as a local basis. For a real reference normal momentum \(q_{\rm ref}\ne0\), continuation in \(|z|\le|q_{\rm ref}|/4\) satisfies

\[
|S_{n,k}((q_{\rm ref}+z)^2)|
\le2S_{n,k}(q_{\rm ref}^2).
\tag{26}
\]

Consequently the bounded measurable density has uniformly bounded one-variable holomorphic extensions on almost every line in each of the three basis directions. On a sufficiently small real cube, rescale to \([-1,1]^3\) and use an ellipse of parameter \(8\) in each separate variable. If \(a_\nu\) are the tensor Chebyshev coefficients and \(M_0\) bounds the density locally, the separate bounds and Fubini give

\[
|a_\nu|\le C M_0\,8^{-\nu_i}
\quad(i=1,2,3),\qquad
|a_\nu|\le C M_0\,8^{-|\nu|_1/3}.
\tag{27}
\]

The resulting series converges normally on the product of ellipses of parameter \(3/2<8^{1/3}\). Completeness of the tensor polynomials identifies it almost everywhere with the original density. The analytic representatives agree on overlaps and give a real-analytic \(F\) off zero. The inequalities (21) now hold pointwise.

We also need (25) at every fixed real transverse momentum, rather than almost every one. Choose good transverse momenta \(k_j\to k\). For compact subsets of the cut plane, the Stieltjes ratio estimate bounds \(S_{n,k_j}(z)\) by a constant times

\[
S_{n,k_j}(1)=F(n+k_j),
\]

which stays bounded by continuity. Montel compactness gives a holomorphic subsequential limit. On positive real \(z\), continuity of \(F\) identifies it uniquely with \(F(\sqrt z\,n+k)\); thus all subsequences give the same continuation. Inequality (25) passes to the limit. This also covers transverse \(k=0\), since the reference normal momentum is nonzero. No inverse Fourier transform of a nonintegrable normal fiber is used.

## A vanishing strip bound

Fix the third momentum \(u\in\mathbb R\), and write

\[
f(x,y;u)=F(\sqrt x,\sqrt y,u),\qquad x,y>0.
\]

For \(L\ge1\), define

\[
G_L(a,b)=e^{-a^2-b^2}f(Le^a,Le^b;u),
\qquad
A_L=\|G_L\|_{L^2(\mathbb R^2)}.
\tag{28}
\]

Equation (21) bounds the real integrand by a Gaussian times a constant multiple of \(1+(e^a+e^b)^{-1}\). This is an \(L^2\) majorant independent of \(L\). At every fixed real \((a,b)\), the momentum tends to infinity as \(L\to\infty\), so (21) gives

\[
A_L\longrightarrow0.
\tag{29}
\]

Continuing one variable using (25) gives, for \(|t|<\pi\),

\[
\|G_L(\,\cdot+it,\cdot)\|_2,\quad
\|G_L(\cdot,\,\cdot+it)\|_2
\le e^{\pi^2}\sec(t/2) A_L
\le\frac{C A_L}{\pi-|t|}.
\tag{30}
\]

The pointwise Gaussian majorant also permits contour shifting in each variable separately. Plancherel therefore yields, for \(0<h<\pi\),

\[
\int_{\mathbb R^2}
e^{2h\max(|\xi|,|\eta|)}
|\widehat G_L(\xi,\eta)|^2\,d\xi\,d\eta
\le\frac{C A_L^2}{(\pi-h)^2}.
\tag{31}
\]

Fourier inversion now defines a joint holomorphic extension when

\[
b_0=|\operatorname{Im}z_1|+|\operatorname{Im}z_2|<\pi.
\]

Cauchy–Schwarz and

\[
\int_{\mathbb R^2}
e^{-2(h-b_0)\max(|\xi|,|\eta|)}\,d\xi\,d\eta
=\frac{2}{(h-b_0)^2}
\]

give, on choosing \(h=(\pi+b_0)/2\),

\[
|G_L(z_1,z_2)|\le C A_L\delta^{-2},
\qquad
\delta=\pi-|\operatorname{Im}z_1|-|\operatorname{Im}z_2|.
\tag{32}
\]

Undoing the Gaussian and using principal logarithms gives a continuation of \(f\) to

\[
\{(x,y):x,y\notin(-\infty,0],\
|\arg x|+|\arg y|<\pi\}.
\tag{33}
\]

Continuations for different \(L\ge1\) agree by uniqueness on the positive real quadrant. If \(|x|/L\) and \(|y|/L\) stay between fixed positive constants, the real parts of the logarithms are bounded; hence (32) gives

\[
|f(x,y;u)|\le C A_L
(\pi-|\arg x|-|\arg y|)^{-2}.
\tag{34}
\]

The difference from the power-bound proof is the vanishing coefficient \(A_L\), rather than an explicit power of \(L\).

## Mirror cancellation

Fix a squared planar radius \(R>0\). Use the complex rotation parametrization

\[
x(w)=\frac{R(w+1)^2}{4w},\qquad
y(w)=-\frac{R(w-1)^2}{4w},\qquad x+y=R.
\tag{35}
\]

The original coordinate chart makes \(f(x(w),y(w);u)\) holomorphic off the real \(w\)-axis. The orthonormal frame rotated by \(\pi/4\) has its two normal reflections among (3), and gives another chart holomorphic off the imaginary axis. The charts coincide on the physical unit-circle arcs, which lie in every component of their overlap. The identity theorem therefore glues them to

\[
H:\mathbb C^\times\to\mathbb C
\quad\text{holomorphic}.
\tag{36}
\]

This is the same chart construction as in [the mirror theorem](mirror-radiality.md#complex-rotation-and-cubic-cancellation); no homogeneous scaling is involved.

Let \(M=\max(|w|,|w|^{-1})\). Choose the original or rotated chart so that its angular coordinate has imaginary part of magnitude at least \(|w|/\sqrt2\). Directly from (35), for large \(M\),

\[
|x|\asymp RM,\qquad |y|\asymp RM,\qquad
\pi-|\arg x|-|\arg y|\ge c/M.
\tag{37}
\]

For example, when \(x\) is nonreal the exact identity
\(\sin\delta=R|\operatorname{Im}x|/(|x||y|)\)
gives the last estimate after this chart choice. The estimate near zero follows by replacing \(w\) with \(w^{-1}\).

Set \(L=RM\), which is at least one for all sufficiently large \(M\). Equations (29), (34), and (37), applied in the chosen chart, show

\[
|H(w)|=o(M^2)
\quad\text{both as }|w|\to\infty
\text{ and as }|w|\to0.
\tag{38}
\]

The bounds are uniform on each circle \(|w|=\text{constant}\); taking the maximum of the two chart coefficients still gives a quantity tending to zero.

Laurent coefficient estimates now eliminate every power \(w^m\) with \(|m|\ge2\). The little-\(o\) statement is sufficient also for the endpoint powers \(m=\pm2\). Cubic quarter-turn symmetry gives \(H(-w)=H(w)\), eliminating \(w\) and \(w^{-1}\). Thus \(H\) is constant.

It follows that \(F\) is invariant under rotations in the first two momentum coordinates at every fixed third momentum. Permuting coordinates gives the rotations generating \(SO(3)\). Hence \(F\) is radial. Fourier uniqueness makes \(C_0\) radial as a distribution, and continuity makes this pointwise away from zero. Adding \(c\delta_0\) proves the analytic statement.

## Application to arbitrary Ising tangents

Use the exact critical free nearest-neighbor Ising state and write

\[
\nu_N=\frac1{\chi_N}\sum_{x\in\mathbb Z^3}G(x)\delta_{x/N},
\qquad
H_N(x/N)=\frac{N^3}{\chi_N}G(x).
\tag{39}
\]

The [two-point regularity note](two-point-regularity.md#compactness-without-an-exponent) proves local uniform subsequential compactness of the interpolants \(H_N\) off zero.

There is a useful outer bound for every sequence of scales. [Aizenman–Duminil-Copin, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) gives, in dimension three,

\[
\frac{\chi_L}{L^2}\le
\frac{C}{\beta_c}\frac{\chi_\ell}{\ell^2},
\qquad L\ge\ell\ge1.
\tag{40}
\]

The source's nearest-neighbor Griffiths–Simon assumptions include this model. MMS gives \(q(m)\le C\chi_m/m^3\). Therefore, for \(m=|x|_\infty\ge N\),

\[
H_N(x/N)\le
C\frac{N^3\chi_m}{\chi_Nm^3}
\le C\frac Nm.
\tag{41}
\]

In particular every off-origin tangent \(C_0\) satisfies (2), after changing the norm constant.

The positive measures \(\nu_N\) have uniformly bounded mass on each compact set: their mass on a cube of radius \(R\ge1\) is at most \(C R^2\) by (40), and their mass on the unit cube is exactly one. From any sequence \(N\to\infty\), choose a subsequence with local weak measure convergence and local uniform convergence of \(H_N\) away from zero. Riemann sums identify the measure limit off zero with \(C_0(x)\,dx\). Positivity and local finiteness then give exactly

\[
C=c\delta_0+C_0(x)\,dx,\qquad
c\ge0,\qquad C_0\in L^1_{\rm loc}.
\tag{42}
\]

No derivative of a delta function can occur in a positive Radon measure. An atom at the physical origin is not excluded here.

The entire limit is a covariance distribution. For compact tests, the susceptibility-normalized field covariance is

\[
\int\left[
N^{-3}\sum_x f(x/N)g(x/N+z)
\right]d\nu_N(z).
\tag{43}
\]

The bracket converges uniformly on bounded displacement sets to \(\int f(u)g(u+z)\,du\). The common mass bounds justify passage to the limit, proving positive definiteness. The same lattice field forms pass the coordinate and diagonal reflection positivities to the limit: strict half-space supports remain on the appropriate lattice side, and the corresponding site-plane reflections preserve the nearest-neighbor model. This is the vertex-cut conditional-square argument recorded in [the reflection note](reflection-rigidity.md). Cubic invariance also passes.

Near the boundary of the unit cube, the uniform off-origin bounds make the mass of a shrinking boundary layer tend to zero. Hence

\[
c+\int_{[-1,1]^3}C_0(x)\,dx=1.
\tag{44}
\]

The limit is nonzero, although \(C_0\) itself may vanish. All hypotheses of the analytic statement are now verified, proving

\[
\boxed{\text{Every susceptibility-normalized covariance tangent is radial.}}
\tag{45}
\]

This includes a possible radial contact term. It does not remove that term, establish nonzero correlations away from the origin on every sequence, or select one radial function.

The same conclusion transfers to covariance tangents obtained by normalization with a fixed positive smooth smear: its variance is comparable to \(N^3\chi_N\), so the ratio of the two normalizations stays between positive constants and can be made convergent along a further subsequence. Multiplication of a radial covariance by a positive scalar preserves radiality.

This statement includes arbitrary meshes \(a\downarrow0\), not only inverse integers. Put \(N=\lfloor1/a\rfloor\) and \(r_a=aN\to1\), and write \(W_N(f)=(N^3\chi_N)^{-1/2}\sum_x\sigma_xf(x/N)\). For the fixed-smear normalizer \(b(a)\), the exact relation is

\[
X_a(f)=d_a W_N(f(r_a\,\cdot)),
\qquad d_a=b(a)\sqrt{N^3\chi_N}.
\]

The variance comparison keeps \(d_a\) between two positive constants. The common Schwartz covariance seminorm and \(f(r_a\,\cdot)\to f\) in Schwartz space give

\[
\mathbb E\left|W_N(f(r_a\,\cdot))-W_N(f)\right|^2\longrightarrow0.
\]

Along any field or covariance subsequence, extract further so that \(d_a\to d>0\) and the integer-scale covariance converges. Its limit is then multiplied by \(d^2\), and is radial by (45). This proves the claim for every arbitrary-mesh covariance tangent. The same comparison transfers the moment and clustering statements below; the common higher-moment bounds control the corresponding test-replacement errors.

## Consequence and limitation

There is a clustering consequence independent of the spectral argument. Every field subsequential covariance obtained above has the form \(c\delta_0+C_0\,dx\), with \(C_0\in L^1_{\rm loc}\) and tail bounded by \(A/|x|\). For Schwartz smears \(f,g\), its covariance under a distant relative translation tends to zero. The contact contribution is a Schwartz cross-correlation. For the function contribution, split \(C_0\) into a compactly supported integrable part and a bounded function vanishing at infinity; convolution of either with the Schwartz cross-correlation tends to zero. The Ising association estimate and uniform moments, as proved in [the compactness note](compactness-route.md#clustering-from-covariance-decay), then give

\[
\operatorname{Cov}\!\left(
P(Y(f_1),\ldots,Y(f_m)),
Q(Y(\tau_zg_1),\ldots,Y(\tau_zg_n))
\right)\longrightarrow0
\quad(|z|\to\infty)
\tag{46}
\]

for polynomial observables \(P,Q\). The compact-test association argument extends to Schwartz tests by approximation in Schwartz space; the moment bounds control polynomial errors, and stationarity makes the bounds for translated-test errors uniform in \(z\). This holds also when \(C_0=0\), and transfers to fixed-smear-normalized field subsequences by the bounded normalization comparison. It uses only the sliding-scale infrared bound, covariance compactness, and association.

Equation (45) and the existing off-origin compactness also imply an additive angular statement for the full lattice family. For every compact annulus \(K=\{r\le|x|_2\le R\}\),

\[
\sup_{O\in O(3)}\sup_{z\in K}
|H_N(Oz)-H_N(z)|\longrightarrow0,
\tag{47}
\]

using the interpolants from (39). Otherwise a sequence violating (47), a convergent subsequence of orthogonal maps, and locally uniform covariance compactness would produce a nonradial tangent. This is an error normalized by \(\chi_N/N^3\); it is not a relative error normalized by \(G(x)\), which can be much smaller on an irregular scale.

The selected-scale theorem additionally removes the contact term, supplies a nonzero off-origin covariance with explicit inner and outer bounds, and extracts a field subsequence with every mixed moment. The present argument does not prove uniqueness, regular variation, a pure-power amplitude, non-Gaussianity, higher-point rotational invariance, or special conformal covariance.

## Review record

The compactness-route investigator, the conformal-route investigator, and the research lead independently read and passed the full written proof. Their checks covered the finite-matrix Hankel extension, the primary scope of Neeb–Ólafsson Remark 3.2(b), the \(L^1_{\rm loc}\) and tempered shift limits, joint Laplace consistency, increasing resolvent measures, weighted transverse disintegration, analytic reconstruction, removal of exceptional fibers by Montel compactness, uniform spectral decay, and the \(o(M^2)\) two-chart cancellation. The Ising application, arbitrary-mesh normalization passage, polynomial Schwartz clustering, and additive angular statement were also checked. The scope of the sliding-scale infrared bound was re-read directly in Aizenman–Duminil-Copin v4. The selected-scale construction and its separate two-power mirror extension retain their independent reviews and additional conclusions.
