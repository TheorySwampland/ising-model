# Joint source geometry after collision conditioning

Research date: 2026-10-08. The state is the homogeneous three-dimensional nearest-neighbor critical Ising free state. The four profiles remain fixed, nonzero, nonnegative functions \(f_i\in C_c^\infty(\mathbb R^3)\), with pairwise disjoint compact supports. No positive continuum fourth deficit is assumed.

## Result

Set
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad b_R>0,
\]
\[
Q(\mathbf x)=-U_4(x_1,x_2,x_3,x_4),\qquad
D_R=\sum_{\mathbf x}\prod_iw_{i,R}(x_i)Q(\mathbf x),
\]
and define the collision-conditioned ordered source law by
\[
\Pi_R(\mathbf x)=\frac{\prod_iw_{i,R}(x_i)Q(\mathbf x)}{D_R}.
\tag{JG1}
\]
Let \(\mathbf X=(X_1,X_2,X_3,X_4)\) have this law and put
\[
U=(X_2-X_1,X_3-X_1,X_4-X_1)\in\mathbb Z^9,
\qquad \rho_R(u)=P(U=u).
\]
For constants depending only on the fixed profiles and model, and all sufficiently large \(R\),
\[
\boxed{
\|\Pi_R\|_\infty\le CR^{-8},\qquad
\|\rho_R\|_\infty\le CR^{-5}.
}
\tag{JG2}
\]
Thus for any \(u_0\in\mathbb Z^9\) and \(r\ge0\),
\[
\boxed{
P\bigl(\|U-u_0\|_\infty\le r\bigr)
\le C(r+1)^9R^{-5}.
}
\tag{JG3}
\]
In particular, for every \(0<\delta<5/9\),
\[
\sup_{u_0}P\bigl(\|U-u_0\|_\infty\le R^{5/9-\delta}\bigr)
\le C_\delta R^{-9\delta}\longrightarrow0.
\tag{JG4}
\]
This controls concentration near any prescribed relative four-source configuration, allowing its common translation to range freely over the source window. Separate diffuse endpoint marginals do not imply such a conclusion: all four endpoints could otherwise share one random translation while their relative positions stayed deterministic.

The source-transport and MMS argument below gives a stronger result. For every \(\varepsilon>0\),
\[
\boxed{
\|\Pi_R\|_\infty\le C_\varepsilon R^{-111/13+\varepsilon},
\qquad
\|\rho_R\|_\infty\le C_\varepsilon R^{-72/13+\varepsilon}.
}
\tag{JG4a}
\]
In particular, for every \(0<\delta<8/13\),
\[
\boxed{
\sup_{u_0}P\bigl(\|U-u_0\|_\infty\le R^{8/13-\delta}\bigr)
\le C_\delta R^{-8\delta}\longrightarrow0.
}
\tag{JG4b}
\]
The extra input is an Ising source-transport comparison and a nonradial convolution lower bound for the actual critical covariance, not a new assumption about the fourth deficit.

## Finite current normalization

First take a finite connected free box \(\Lambda\) containing the source supports. Write \(G^\Lambda,Q^\Lambda,D_R^\Lambda\) for its spin correlations and mixed fourth deficit, and
\[
C_{ij}^\Lambda=\sum_{x_i,x_j}w_{i,R}(x_i)w_{j,R}(x_j)
G^\Lambda(x_i,x_j).
\]
The original current mixture chooses \(\mathbf x\) with probability
\[
\frac{\prod_iw_{i,R}(x_i)
G^\Lambda(x_1,x_2)G^\Lambda(x_3,x_4)}
{C_{12}^\Lambda C_{34}^\Lambda}
\]
and then samples the two pair-sourced currents. If \(E_4\) is the event that their source pairs join, the switching identity is
\[
Q^\Lambda(\mathbf x)
=2G^\Lambda(x_1,x_2)G^\Lambda(x_3,x_4)
P^\Lambda_{\mathbf x}(E_4).
\tag{JG5}
\]
Consequently, the exact finite conditional endpoint law is
\[
P^\Lambda(\mathbf X=\mathbf x\mid E_4)
=\frac{\prod_iw_{i,R}(x_i)Q^\Lambda(\mathbf x)}{D_R^\Lambda}.
\tag{JG6}
\]
At each fixed \(R\), these are finitely many spin-moment expressions. Their free-box limit gives (JG1), with a strictly positive denominator by the source-star bound below. No limiting nonlocal current event is required. Translation invariance is used only after this fixed-scale limit; it is not imposed on a finite free box.

## Two-point input and the joint bound

The already audited critical two-point estimates are
\[
\frac{c}{(1+\|x-y\|_\infty)^2}
\le G(x,y)\le
\frac{C}{1+\|x-y\|_\infty}.
\tag{JG7}
\]
The lower estimate and its primary-source scope are recorded in [the source-window response note](../work/collective-response-transfer.md), equation (12); the upper estimate is the ordinary infrared bound in the same display.

Compact disjoint source supports have a strictly positive minimum physical separation. Therefore every source tuple with positive weight satisfies
\[
c_fR\le\|x_i-x_j\|_\infty\le C_fR
\quad(i\ne j).
\tag{JG8}
\]
The upper half of (JG7) and the finite switching identity (JG5), passed through the fixed-scale spin limit, imply
\[
0\le Q(\mathbf x)
\le2G(x_1,x_2)G(x_3,x_4)
\le CR^{-2}.
\tag{JG9}
\]
For the denominator, the credited source-star inequality gives
\[
Q(\mathbf x)\ge
2G(x_1,x_2)G(x_1,x_3)G(x_1,x_4)
\ge cR^{-6}.
\]
Its finite component proof is reproduced in [the same response note](../work/collective-response-transfer.md), equations (17)–(18). Since each fixed positive profile has \(\sum_x f_i(x/R)\asymp R^3\),
\[
D_R\ge cb_R^4R^6.
\tag{JG10}
\]
Combining (JG9)–(JG10) with boundedness of the four fixed profiles proves the first inequality in (JG2). More precisely,
\[
\Pi_R(\mathbf x)
\le CR^{-8}\prod_i f_i(x_i/R).
\tag{JG11}
\]
The extra two powers relative to using only \(Q\le2\) come from the two macroscopically separated pair correlations in the exact switching normalization.

## Exact translation fiber

For \(u=(u_2,u_3,u_4)\), put \(u_1=0\) and define the profile-only fiber weight
\[
p_{R,u}(x)=\prod_{i=1}^4f_i((x+u_i)/R),
\qquad S_R(u)=\sum_xp_{R,u}(x).
\]
Translation invariance of the critical spin state gives the exact disintegration
\[
\boxed{
\rho_R(u)=\frac{b_R^4Q(0,u_2,u_3,u_4)S_R(u)}{D_R},
\qquad
P(X_1=x\mid U=u)=\frac{p_{R,u}(x)}{S_R(u)}.
}
\tag{JG12}
\]
The conditional formula applies when \(\rho_R(u)>0\). The entire fourth correlation cancels on a translation fiber. This does not make the relative coordinate law profile-only: its first formula retains \(Q(0,u_2,u_3,u_4)\).

There are at most \(CR^3\) possible common translations, and the profiles are bounded. Hence \(S_R(u)\le CR^3\), uniformly in \(u\). Summing (JG11) along the fiber gives
\[
\rho_R(u)\le CR^{-8}S_R(u)\le CR^{-5},
\]
which proves the second inequality in (JG2). Counting the at most \(C(r+1)^9\) relative tuples in a box proves (JG3)–(JG4).

There is also an exact macroscopic description of each nondegenerate fiber. If \(u_R/R\to v=(v_2,v_3,v_4)\) and
\[
A(v)=\int_{\mathbb R^3}\prod_i f_i(t+v_i)\,dt>0,
\qquad v_1=0,
\]
then the conditional law of \(X_1/R\) given \(U=u_R\) converges to the density
\[
\frac{\prod_i f_i(t+v_i)}{A(v)}.
\tag{JG13}
\]
This follows directly from Riemann sums of the fixed profiles in (JG12). It is a conditional statement for the stated fibers; it does not assert that the random relative tuple avoids fibers with \(A(v)=0\).

## Susceptibility refinement

The preceding result needs only the classical two-point powers. A stronger scale-dependent version follows from the already audited MMS and Duminil-Copin–Panis input; the relevant primary statement is [Theorem 1.3 and the footnote accompanying equation (1.6)](https://arxiv.org/html/2404.05700v2). Let
\[
\chi_R=\sum_{\|z\|_\infty\le R}G(0,z).
\]
The [susceptibility audit](susceptibility-growth-audit.md), equations (SG3)–(SG8), gives, for fixed positive separation and bounded diameter as in (JG8),
\[
G(x_i,x_j)\le\frac{C\chi_R}{R^3},
\qquad
G(x_i,x_j)\ge\frac{c}{R\sqrt{\chi_R}}.
\tag{JG14}
\]
For clarity, the upper estimate follows from \(q(n)\le C\chi_n/n^3\), where \(q(n)=G(0,ne_1)\), and the MMS upper comparison. For the lower estimate, choose \(n\asymp R\) beyond the largest relevant \(\ell^1\) distance. MMS and the audited Duminil-Copin–Panis bound give
\[
G(x_i,x_j)\ge q(n)
\ge\frac{c}{\chi_{4n}+n\sqrt{\chi_{4n}}}
\ge\frac{c'}{R\sqrt{\chi_R}}.
\]
The last step uses the fixed-ratio comparison \(\chi_{CR}\le C'\chi_R\) and \(\chi_R\le CR^2\). All constants are uniform over the original source supports.

Thus switching and the source star respectively give
\[
Q(\mathbf x)\le\frac{C\chi_R^2}{R^6},
\qquad D_R\ge\frac{cb_R^4R^9}{\chi_R^{3/2}}.
\]
The same proof yields
\[
\boxed{
\|\Pi_R\|_\infty\le\frac{C\chi_R^{7/2}}{R^{15}},
\qquad
\|\rho_R\|_\infty\le\frac{C\chi_R^{7/2}}{R^{12}}.
}
\tag{JG15}
\]
These strengthen (JG2) whenever \(\chi_R/R^2\) is small, and imply (JG2) through the unconditional bound \(\chi_R\le CR^2\). No pure susceptibility power or regular scale sequence is assumed.

## Nonradial convolution lower bound

For any one of the fixed nonnegative profiles, write
\[
w_R(z)=b_Rf(z/R),\qquad
F_R(z)=\sum_yG(z,y)w_R(y).
\]
For every \(\varepsilon>0\),
\[
\boxed{
F_R(z)\ge c_{f,\varepsilon}R^{-\varepsilon}\chi_Rw_R(z)
\quad\text{for every }z\in\mathbb Z^3,
}
\tag{JG18}
\]
for all sufficiently large \(R\). Unlike the radial estimate in [the shifted-current note](../work/shifted-current-seed.md), this estimate applies to every fixed nonnegative smooth profile; it permits an arbitrarily small power loss.

Here are the discrete approximation details. Fix an integer \(k\ge1\). For \(Q_n=\{y\in\mathbb Z^3:\|y\|_\infty\le n\}\), there are constants \(c_k,C_{f,k}>0\) such that
\[
\frac1{|Q_n|}\sum_{y\in Q_n}f(t-y/R)
\ge c_kf(t)-C_{f,k}(n/R)^k
\quad(n\ge1,t\in\mathbb R^3).
\tag{JG19}
\]
To prove this, let \(v(s)\) be the vector of monomials of total degree below \(k\), including its constant entry, and let \(e_0\) be evaluation at zero in this basis. The matrices
\[
A_n=\frac1{|Q_n|}\sum_{y\in Q_n}v(y/n)v(y/n)^{\mathsf T}
\]
converge to the positive definite Gram matrix of these monomials for uniform measure on \([-1,1]^3\). Hence \(A_n^{-1}\) is uniformly bounded for \(n\ge n_k\). The weights
\[
a_{n,y}=|Q_n|^{-1}e_0^{\mathsf T}A_n^{-1}v(y/n)
\]
reproduce evaluation at zero for every such polynomial and satisfy \(|a_{n,y}|\le C_k/|Q_n|\). Taylor expansion of \(f(t-y/R)\) through degree \(k-1\), followed by the reproducing identity, gives
\[
f(t)\le C_k|Q_n|^{-1}\sum_{y\in Q_n}f(t-y/R)
 +C_{f,k}(n/R)^k.
\]
Nonnegativity of \(f\) justifies replacing the possibly signed reproducing weights by their absolute upper bound. This proves (JG19) for \(n\ge n_k\). For \(n<n_k\), the term \(y=0\) gives the stronger lower bound \(f(t)/|Q_{n_k}|\), after adjusting constants. The same bound without an error also holds for \(n=0\).

Choose \(0<\eta<1\), \(r=\lfloor R^{1-\eta}\rfloor\), and \(k\) with \(k\eta>2\). If \(f(t)\ge R^{-2}\), then (JG19) implies, uniformly for \(0\le n\le r\),
\[
\sum_{y\in Q_n}f(t-y/R)\ge c_k|Q_n|f(t)
\tag{JG20}
\]
for sufficiently large \(R\). The error is at most \(C_{f,k}R^{-k\eta}=o(R^{-2})\), uniformly over those radii.

The MMS lower comparison and axial monotonicity give
\[
G(0,y)\ge q(\|y\|_1)\ge q(3\|y\|_\infty).
\]
The kernel on the right is a nonnegative linear combination of indicators of centered cubes. Explicitly, with \(a_n=q(3n)\),
\[
\sum_{y\in Q_r}a_{\|y\|_\infty}f(t-y/R)
=a_r\sum_{y\in Q_r}f(t-y/R)
 +\sum_{n=0}^{r-1}(a_n-a_{n+1})\sum_{y\in Q_n}f(t-y/R).
\tag{JG21}
\]
Every coefficient is nonnegative. Therefore (JG20) gives
\[
F_R(z)\ge c_kb_R f(z/R)
\sum_{y\in Q_r}q(3\|y\|_\infty)
\ge c_k'\chi_rw_R(z)
\tag{JG22}
\]
whenever \(f(z/R)\ge R^{-2}\). The last comparison is uniform in \(r\): the MMS shell comparison gives \(\chi_r\asymp\sum_{j\le r}(j+1)^2q(j)\), and grouping \(j\) into triples shows this sum is at most a constant times \(\sum_{n\le r}(n+1)^2q(3n)\).

The same monotonicity shows
\[
\chi_r\ge c(r/R)^3\chi_R\ge c'R^{-3\eta}\chi_R.
\tag{JG23}
\]
Indeed, for \(F_N=\sum_{j\le N}(j+1)^2q(j)\), one has \(q(r)r^3\le CF_r\), and the tail from \(r+1\) to \(R\) is at most \(Cq(r)R^3\). Combine this with \(F_N\asymp\chi_N\). Floors only change constants for large \(R\).

It remains to handle \(0<f(z/R)<R^{-2}\). Such \(z\) lies in the bounded source support. The classical lower bound (JG7), summed over any fixed positive subregion of that same profile, gives \(F_R(z)\ge cb_RR\). Since \(\chi_R\le CR^2\), the desired right side in (JG18) is at most \(Cb_RR^{-\varepsilon}\) in this regime. At a zero profile value the claim is immediate. Taking \(\eta=\varepsilon/3\) proves (JG18) for \(0<\varepsilon<3\); larger \(\varepsilon\) follow from any smaller positive value.

## Conditional source atom and relative transport

The exact finite source-transport inequality, including repeated source coordinates, is
\[
Q^\Lambda(a,b,c,d)\ge G^\Lambda(a,z)Q^\Lambda(z,b,c,d).
\tag{JG24}
\]
Its current proof and normalization are recorded in [shifted-source-transport.md](shifted-source-transport.md) and its [independent review](shifted-source-transport-review.md). Taking the fixed-scale spin limit preserves it.

For every fixed choice of the other three endpoints having positive conditioning probability, (JG24) gives
\[
\sum_y w_{i,R}(y)Q(x_1,\ldots,y,\ldots,x_4)
\ge F_{i,R}(x_i)Q(\mathbf x).
\]
Thus the actual conditioned endpoint law obeys
\[
\boxed{
P(X_i=x\mid(X_j)_{j\ne i})
\le\frac{w_{i,R}(x)}{F_{i,R}(x)}
\le\frac{C_\varepsilon R^\varepsilon}{\chi_R}.
}
\tag{JG25}
\]
At zero source weight the probability is zero, without taking a quotient. Conditioning on fewer of the other endpoints averages the fully conditioned laws, so the same upper bound holds for every partial conditioning.

This also gives a direct bound for the entire relative tuple without first invoking individual endpoint diffusion. Fix \(u\) with \(S_R(u)>0\). Apply (JG24) successively to sources 2, 3, and 4, starting from \((x,x+u_2,x+u_3,x+u_4)\). Then
\[
Q(x,y_2,y_3,y_4)
\ge Q(0,u_2,u_3,u_4)\prod_{j=2}^4G(x+u_j,y_j).
\]
After summing the three \(y_j\) and the original first-source coefficient,
\[
D_R\ge Q(0,u_2,u_3,u_4)
\sum_xw_{1,R}(x)\prod_{j=2}^4F_{j,R}(x+u_j).
\tag{JG26}
\]
Equation (JG18), applied to each of the three factors with exponent \(\varepsilon/3\), now yields
\[
D_R\ge c_\varepsilon R^{-\varepsilon}\chi_R^3
Q(0,u_2,u_3,u_4)b_R^4S_R(u).
\]
The exact fiber formula (JG12) proves
\[
\boxed{\|\rho_R\|_\infty\le C_\varepsilon R^\varepsilon\chi_R^{-3}.}
\tag{JG27}
\]
No new source profile is inserted in the denominator: the transported correlations in (JG26) are summed against the original four weights.

For the full joint law, the existing endpoint diffusion estimate gives \(\|\pi_{1,R}\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\). Apply (JG25) successively in the chain rule for the other three endpoints, allocating a quarter of the chosen power loss to each factor. This proves
\[
\boxed{\|\Pi_R\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\chi_R^{-3}.}
\tag{JG28}
\]

## Optimization without a susceptibility exponent

Combine (JG15) with (JG27)–(JG28). The elementary inequality \(\min(A,B)\le A^{6/13}B^{7/13}\) cancels the susceptibility powers because \((7/2)(6/13)-3(7/13)=0\). Therefore, after choosing the auxiliary power loss to give the desired final \(\varepsilon\),
\[
\|\rho_R\|_\infty
\le C_\varepsilon
\left(\frac{\chi_R^{7/2}}{R^{12}}\right)^{6/13}
\left(\frac{R^{13\varepsilon/7}}{\chi_R^3}\right)^{7/13}
=C_\varepsilon R^{-72/13+\varepsilon},
\]
\[
\|\Pi_R\|_\infty
\le C_\varepsilon
\left(\frac{\chi_R^{7/2}}{R^{15}}\right)^{6/13}
\left(\frac{R^{-3+13\varepsilon/7}}{\chi_R^3}\right)^{7/13}
=C_\varepsilon R^{-111/13+\varepsilon}.
\tag{JG29}
\]
This proves (JG4a). Counting relative tuples and taking \(\varepsilon=\delta\) gives (JG4b). The two compared estimates are actual bounds on the same original source law; this optimization does not select or retune a source family.

## Entropy, collision, and scope

For Shannon entropy with the natural logarithm, (JG2) gives
\[
H(\mathbf X)\ge8\log R-C,
\qquad H(U)\ge5\log R-C.
\tag{JG16}
\]
Likewise, for independent draws \(\mathbf X,\mathbf X'\) from \(\Pi_R\) and their relative tuples \(U,U'\),
\[
P(\mathbf X=\mathbf X')\le CR^{-8},
\qquad P(U=U')\le CR^{-5}.
\tag{JG17}
\]
Equation (JG3) also bounds \(P(\|U-U'\|_\infty\le r)\), by conditioning on one independent draw. These independence statements concern two draws from the law, not the four source endpoints inside one draw.

The stronger estimate (JG4a) improves these entropy and collision conclusions to
\[
\liminf_{R\to\infty}\frac{H(\mathbf X)}{\log R}\ge\frac{111}{13},
\qquad
\liminf_{R\to\infty}\frac{H(U)}{\log R}\ge\frac{72}{13},
\]
\[
P(\mathbf X=\mathbf X')\le C_\varepsilon R^{-111/13+\varepsilon},
\qquad
P(U=U')\le C_\varepsilon R^{-72/13+\varepsilon}.
\tag{JG30}
\]

The result supplies control of the joint relative triple. Its atom bound alone does not give the same exponent for one pair difference by simply dropping the other two relative coordinates, and it does not exclude concentration of \(U/R\) inside a shrinking macroscopic box whose lattice side is larger than \(R^{8/13}\). No full-dimensional continuum density, positive normalized fourth deficit, convergence of a nonlocal current law, or non-Gaussian scaling limit is concluded.

The separate [endpoint diffusion theorem](../work/endpoint-diffusion.md) still supplies the individual-coordinate exponent \(3-o(1)\). The new relative result follows from additional source transport, MMS cube domination, and the separated-pair switching bound. The full-joint result also uses the existing endpoint theorem once in its conditional chain rule.

## Verification

The finite switching normalization, source-star and source-transport bounds, two-point input, susceptibility estimate, and endpoint diffusion theorem are previously audited statements linked above. The new calculations are the exact disintegration, joint and relative ratios, nonradial discrete convolution argument, conditional source bound, and susceptibility-power optimization. The [independent manuscript review](joint-source-geometry-review.md) passed these calculations, their finite-volume passage, and the generalized relative-coordinate statement in [joint-endpoint-geometry.md](../work/joint-endpoint-geometry.md). A separate research-lead reconstruction also passed. No numerical test, source retuning, or commit is used.
