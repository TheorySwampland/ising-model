# A fixed lattice mixture with long susceptibility plateaus

Written 2026-09-29. This note constructs one stationary Gaussian field on the cubic lattice whose covariance satisfies the infrared bound, the sliding-scale susceptibility comparison, the axial positive-spectrum representation, the coordinate and diagonal mirror positivities, and both the scalar and unsimplified reflected Duminil-Copin–Panis inequalities. Its susceptibility even satisfies an all-scale lower bound \(cN^{14/9}\). Nevertheless, along an explicit sequence its susceptibility-normalized field converges to white noise, and its susceptibility ratios at every fixed scale factor tend to one.

This is a comparison field, not the critical Ising model. Its variables are Gaussian rather than binary spins. It is a sum of independent massive nearest-neighbor Gaussian fields; no local Markov property or nearest-neighbor scalar Hamiltonian is asserted for that sum. The construction identifies a limitation of the listed covariance properties, including the reflected inequality itself. It does not negate the research target or show that an Ising-specific contact-exclusion argument is impossible.

## Massive lattice Green function

Let

\[
\Delta f(x)=\sum_{|e|_1=1}[f(x+e)-f(x)],\qquad
\omega(p)=2\sum_{i=1}^3(1-\cos p_i),
\]

and, for \(0<m\le1\), put

\[
g_m(x)=\int_0^\infty e^{-m^2t}p_t(x)\,dt
=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
\frac{e^{ip\cdot x}}{m^2+\omega(p)}\,dp.
\tag{1}
\]

Here \(p_t\) is the transition kernel of the continuous-time walk with rate one along each nearest-neighbor edge. In particular \(g_m\ge0\), and it is the covariance of the centered massive Gaussian field with precision \(m^2-\Delta\).

The heat representation gives the exact identities

\[
\sum_xg_m(x)=m^{-2},\qquad
\sum_x|x|_2^2g_m(x)=6m^{-4}.
\tag{2}
\]

The second follows from \(\mathbb E|S_t|_2^2=6t\). Write

\[
\chi_N(m)=\sum_{|x|_\infty\le N}g_m(x).
\]

Uniformly for integers \(N\ge1\) and \(0<m\le1\),

\[
c\min(N^2,m^{-2})\le\chi_N(m)
\le C\min(N^2,m^{-2}).
\tag{3}
\]

For the upper bound, the Fourier integral gives \(p_t(x)\le p_t(0)\le C(1+t)^{-3/2}\), since \(\omega(p)\ge c|p|_2^2\) on the torus. Thus \(\mathbb P(|S_t|_\infty\le N)\le\min(1,CN^3(1+t)^{-3/2})\); integrating, with and without the killing factor, gives respectively the bounds \(CN^2\) and \(m^{-2}\). For the lower bound, the second moment inequality gives \(\mathbb P(|S_t|_\infty\le N)\ge1/2\) for \(t\le N^2/12\). Integrating on that interval proves (3).

The axial representation can be calculated exactly. For \(k\in[-\pi,\pi]^2\), define \(E_m(k)>0\) by

\[
\cosh E_m(k)=1+\frac{m^2+2\sum_{i=1}^2(1-\cos k_i)}2.
\]

The one-dimensional resolvent integral gives

\[
g_m(ne_1)=\int_{[-\pi,\pi]^2}
\frac{e^{-|n|E_m(k)}}{2\sinh E_m(k)}\,\frac{dk}{(2\pi)^2}.
\tag{4}
\]

This includes \(n=0\). The pushforward under \(u=e^{-E_m(k)}\) is a positive finite measure on \([0,1]\), with mass \(g_m(0)\). Restricting (4) to \(|k|_2\le1/n\) gives

\[
g_m(ne_1)\ge\frac c n
\qquad(1\le n\le m^{-1}).
\tag{5}
\]

Indeed \(E_m(k)\le C/n\) there, the numerator is bounded below, the reciprocal denominator is at least \(cn\), and the integration region has area comparable to \(n^{-2}\).

The MMS inequalities for these kernels are

\[
g_m(|x|_1e_1)\le g_m(x)\le g_m(|x|_\infty e_1),
\qquad g_m((n+1)e_1)\le g_m(ne_1).
\tag{6}
\]

One can obtain (6) from the standard finite-volume MMS inequality by adding a positive term \(\varepsilon\sum_x\phi_x^4\) to the massive Gaussian action, letting \(\varepsilon\downarrow0\) in each finite Dirichlet box symmetric under the comparison reflection, and then increasing those boxes. The finite-volume limit is dominated by the integrable massive Gaussian density. The resulting Dirichlet Green kernels increase to (1), by the killed-walk representation. This avoids assuming that a Gaussian single-site density satisfies the stronger-than-Gaussian integrability hypothesis in one formulation of MMS. The primary MMS statement and its geometric comparisons are recorded in [Aizenman–Duminil-Copin, Section 5.1](https://arxiv.org/abs/1912.07973v4), with the [exact TeX archived locally](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex).

## Fixed covariance and mirror positivity

For integers \(j\ge0\), set

\[
a_j=16^{-2^j},\qquad
m_j=a_j^4,\qquad R_j=m_j^{-1}=a_j^{-4}.
\tag{7}
\]

In particular \(a_{j+1}=a_j^2\) and \(R_{j+1}=R_j^2\). Define

\[
Z=\sum_{j\ge0}a_jg_{m_j}(0),\qquad
G(x)=Z^{-1}\sum_{j\ge0}a_jg_{m_j}(x).
\tag{8}
\]

The constant \(Z\) is finite and strictly positive: \(g_{m_0}(0)\le g_{m_j}(0)\le g_0(0)<\infty\), while \(\sum_ja_j<\infty\). Thus \(G(0)=1\). Let \(\phi_x\) be the centered stationary Gaussian field with this covariance. Equivalently, take independent fields with covariances \(g_{m_j}\), multiply them by \(\sqrt{a_j/Z}\), and sum in \(L^2\) at each site.

Every component is reflection positive for the site mirrors with normals

\[
e_i,\qquad (e_i\pm e_j)/\sqrt2.
\tag{9}
\]

This includes observables on the mirror itself. To see it first in a reflection-symmetric finite Dirichlet box, condition on the variables at sites in the plane. No nearest-neighbor edge joins the two open sides of any plane in (9). The two conditional Gaussian measures are independent and reflected copies, so the reflected expectation is a conditional absolute square. Increasing the boxes preserves this inequality. Independent products preserve reflection positivity, and summing the component fields commutes with reflection. Finite sums followed by their finite-dimensional Gaussian limit therefore prove reflection positivity for (8), for bounded continuous local observables and for local polynomials. Coordinate bond mirrors also have the usual positive Gaussian cross-edge kernel, though they are not needed for the diagonal-site argument.

The linear inequalities (6) pass to \(G\). Equation (4) gives the exact probability-measure representation

\[
q(n):=G(ne_1)=\int_{[0,1]}u^n\,d\nu(u),
\qquad \nu([0,1])=1.
\tag{10}
\]

Thus axial complete monotonicity holds starting at \(n=0\), not merely at positive separations. The Fourier infrared bound is immediate:

\[
\widehat G(p)=Z^{-1}\sum_j\frac{a_j}{m_j^2+\omega(p)}
\le\frac{Z^{-1}\sum_ja_j}{\omega(p)}.
\tag{11}
\]

All Gaussian moments obey Wick's rule. The field also has Gaussian association. For a finite covariance matrix \(C\) with nonnegative entries, interpolate between independent Gaussian vectors \(X,Y\) and identical ones by taking cross-covariance \(tC\), \(0\le t\le1\). Gaussian integration by parts gives

\[
\frac d{dt}\mathbb E[F(X)H(Y)]
=\sum_{i,j}C_{ij}\mathbb E[\partial_iF(X)\partial_jH(Y)]\ge0
\]

for bounded smooth coordinatewise increasing \(F,H\). The two endpoints prove association; approximation extends it to bounded increasing observables. None of these assertions turns the variables into Ising spins.

## Susceptibility and the scalar reflected inequality

Write \(\chi_N=\sum_{|x|_\infty\le N}G(x)\) and \(H_N=\sum_{k=0}^N(k+2)q(k)\). Equation (3) gives

\[
\chi_N\asymp Z^{-1}\sum_j a_j\min(N^2,R_j^2).
\tag{12}
\]

All comparison constants are independent of \(N\) and \(j\). Since \(\min(N^2,R^2)/N^2=\min(1,R^2/N^2)\) decreases with \(N\), (12) gives

\[
\frac{\chi_L}{L^2}\le C\frac{\chi_K}{K^2}
\qquad(L\ge K\ge1).
\tag{13}
\]

The MMS shell comparison then gives \(q(n)\le C\chi_n/n^3\le C/n\). Thus both the pointwise and sliding infrared bounds hold.

For \(R_j\le n\le R_{j+1}\), equation (5) applied to the next component gives \(q(n)\ge ca_{j+1}/(Zn)\). Applying it to the \(j\)-th component for \(1\le k\le R_j\) gives \(H_{4n}\ge ca_jR_j/Z\). Consequently

\[
nq(n)H_{4n}\ge cZ^{-2}a_{j+1}a_jR_j
=cZ^{-2}a_j^{-1}\ge c'>0.
\tag{14}
\]

The finitely many integers below \(R_0\) can be included by reducing \(c'\). Hence this single covariance satisfies the scalar reflected lower bound

\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}}
\qquad(n\ge1).
\tag{15}
\]

This verifies the numerical inequality directly; it does not apply an Ising theorem to a non-Ising measure.

There is even a stronger all-scale susceptibility lower bound than the [strict \(4/3\) refinement](susceptibility-growth-refinement.md). When \(R_j\le N\le R_{j+1}\), the \(j\)-th and \((j+1)\)-st terms in (12) imply

\[
\chi_N\ge c\max\{a_j^{-7},a_j^2N^2\}\ge cN^{14/9}.
\tag{16}
\]

For the last inequality split at \(E_j=a_j^{-9/2}\), where the two terms coincide. Below \(E_j\), \(a_j^{-7}=E_j^{14/9}\ge N^{14/9}\); above it, \(a_j^2N^{4/9}\ge a_j^2E_j^{4/9}=1\). Small \(N\) are again absorbed into the constant. In particular \(\chi_N/N^{4/3}\to\infty\).

The bubble diverges as well. Cauchy–Schwarz and (12), at \(N=R_j\), give

\[
B_{R_j}:=\sum_{|x|_\infty\le R_j}G(x)^2
\ge\frac{\chi_{R_j}^2}{(2R_j+1)^3}
\ge ca_j^2R_j=ca_j^{-2}\longrightarrow\infty.
\tag{17}
\]

## The unsimplified reflected inequality

The construction also satisfies the original reflected sum used in [Duminil-Copin–Panis, Theorem 1.2](https://arxiv.org/abs/2404.05700v2), rather than only its consequence (15). The [archived source](../input/arxiv/2404.05700v2/source/mainv3.tex) labels that theorem `prop: intermediate step lower bound`. Let \(\mathcal R_n(x_1,x_2,x_3)=(2n-x_1,x_2,x_3)\), and define

\[
D_n(G)=\sum_{\substack{x,y\in[-n,n]^3\cap\mathbb Z^3\\y\sim x}}
[G(x)-G(\mathcal R_nx)]\,G(y-\mathcal R_ny).
\tag{18}
\]

Then \(D_n(G)\ge c>0\) for all sufficiently large \(n\). A temperature factor multiplying this sum can be absorbed into \(c\).

Here is a direct uniform gradient lower bound sufficient for this claim. Let \(h_t(l)\) denote the one-dimensional continuous-time walk kernel. It is the distribution of the difference of two independent Poisson variables of mean \(t\), and

\[
h_t(l)=e^{-2t}I_{|l|}(2t),\qquad
h_t(l)-h_t(l+2)=\frac{l+1}{t}h_t(l+1)
\quad(l\ge0).
\tag{19}
\]

The recurrence follows either from the power series of \(I_l\) or its elementary neighboring-order identity. For \(t\in[n^2,2n^2]\) and \(|l|\le2n\),

\[
h_t(l)\ge c/n.
\tag{20}
\]

For completeness, in the Poisson convolution restrict the common summation variable to an interval of length proportional to \(\sqrt t\) around \(t\). Both Poisson arguments then lie within a fixed multiple of \(\sqrt t\) of their means. Stirling's bounds make each Poisson probability at least \(c/\sqrt t\); summing at least \(c\sqrt t\) such products proves (20). Bounded small \(t\ge1\) are included by continuity and positivity.

Telescoping (19) across \(k\) terms gives, for \(1\le k\le n/2\),

\[
h_t(n-k)-h_t(n+k)\ge c k/n^2
\quad(t\in[n^2,2n^2]).
\]

The three-dimensional heat kernel is a product. For \(|u_2|,|u_3|\le n\), multiply the last inequality by the two transverse lower bounds (20), and integrate on \(t\in[n^2,2n^2]\). If \(mn\le1\), the killing factor stays bounded below there. Thus

\[
g_m((n-k,u))-g_m((n+k,u))\ge c k/n^2.
\tag{21}
\]

Now fix \(R_j\le n\le R_{j+1}\). In (18), restrict to

\[
x=(n-k,u_2,u_3),\quad
1\le k\le\lfloor R_j/4\rfloor,\quad
\lceil n/4\rceil\le u_i\le\lfloor n/2\rfloor,
\qquad y=x-e_1.
\]

All selected points lie in the box. The next component, whose mass is \(R_{j+1}^{-1}\le n^{-1}\), contributes at least \(ca_{j+1}k/(Zn^2)\) to the first factor by (21). Every other component has a nonnegative reflected difference, so discarding them is legitimate. The \(j\)-th component contributes at least \(ca_j/[Z(k+1)]\) to the second factor by (5), because \(|y-\mathcal R_ny|_1=2(k+1)\le R_j\). There are at least \(cn^2\) transverse choices and \(cR_j\) choices of \(k\). Therefore

\[
D_n(G)\ge cZ^{-2}a_ja_{j+1}R_j
=cZ^{-2}a_j^{-1}\ge c'>0.
\tag{22}
\]

All summands outside the restricted set are nonnegative. For \(x\) in the box, \(|x_1|\le|2n-x_1|\), and these two nonnegative integers have the same parity. Evenness of \(h_t\) and telescoping (19) therefore give \(h_t(x_1)\ge h_t(2n-x_1)\). The transverse factors in the heat-kernel product and the killing factor are nonnegative, so the same reflected comparison holds for each \(g_m\) and for \(G\). This completes the unsimplified check without a presumed massive asymptotic formula.

## Long plateau and white-noise limit

Choose the integer scales

\[
N_j=a_j^{-17/4}=2^{17\cdot2^j}.
\tag{23}
\]

They lie far between the component range and its susceptibility crossover:

\[
N_j/R_j=a_j^{-1/4}\to\infty,
\qquad N_j/E_j=a_j^{1/4}\to0.
\]

Put \(S_j=\sum_{i\le j}a_iR_i^2\). The rapid decrease of \(a_i\) gives \(S_j=a_j^{-7}(1+o(1))\) and \(\sum_{i>j}a_i=O(a_j^2)\). For any fixed \(\lambda>0\), (2) bounds the mass lost from the first \(j+1\) components outside the cube of radius \(\lambda N_j\) by

\[
\sum_{i\le j}a_i\sum_{|x|_\infty>\lambda N_j}g_{m_i}(x)
\le\frac{6R_j^2}{\lambda^2N_j^2}S_j
=O_\lambda(a_j^{1/2})S_j.
\tag{24}
\]

Floors change only constants. The contribution of later components inside that cube is, by (3), at most

\[
C_\lambda N_j^2\sum_{i>j}a_i
=O_\lambda(a_j^{1/2})S_j.
\tag{25}
\]

It follows that

\[
\chi_{\lfloor\lambda N_j\rfloor}
=Z^{-1}a_j^{-7}(1+o(1)),\qquad
\boxed{\frac{\chi_{\lfloor\lambda N_j\rfloor}}{\chi_{N_j}}\to1}
\quad(\lambda>0).
\tag{26}
\]

Thus the susceptibility's finite logarithmic scale increments tend to zero along this sequence, despite (16). The estimates are uniform when \(\lambda\) ranges over a fixed compact subset of \((0,\infty)\).

Define the normalized covariance measures and fields by

\[
\mu_N=\chi_N^{-1}\sum_xG(x)\delta_{x/N},\qquad
Y_N(f)=(N^3\chi_N)^{-1/2}\sum_x\phi_xf(x/N).
\tag{27}
\]

Equations (24)–(25), also with an arbitrary fixed small inner radius, show \(\mu_{N_j}\to\delta_0\) vaguely. The mass of every fixed annulus tends to zero, and the mass of every fixed cube containing zero tends to one. Equation (13) gives the common outer mass bound \(\mu_N([-R,R]^3)\le CR^2\) for \(R\ge1\), so convergence also holds against Schwartz tests.

For compact smooth \(f,g\), the field covariance is

\[
\mathbb E Y_N(f)Y_N(g)
=\int\left[N^{-3}\sum_xf(x/N)g(x/N+z)\right]d\mu_N(z).
\tag{28}
\]

The bracket converges uniformly on compact displacement sets to \(\int f(u)g(u+z)\,du\). Its rapid decay, uniformly in \(N\), and the common mass bound extend this passage to Schwartz tests. Consequently

\[
\mathbb E Y_{N_j}(f)Y_{N_j}(g)\to\int f(u)g(u)\,du.
\tag{29}
\]

The same mass bound and discrete Schwartz convolution bound give a uniform Schwartz-seminorm bound on all these covariances. The strong-dual tightness criterion and Lévy theorem used in [the compactness note](compactness-route.md#one-test-compactness-criterion) therefore apply. Since the fields are Gaussian, (29) proves convergence in law in strong \(\mathcal S'(\mathbb R^3)\) to standard real white noise. Wick's rule also proves every mixed-moment convergence. The lattice fields define tempered distributions almost surely: Gaussian one-site tails and a countable union bound give polynomial growth of \(|\phi_x|\), sufficient for every Schwartz sum in (27).

## Every covariance tangent remains radial

The comparison does not evade the radial Källén–Lehmann structure of continuum covariance tangents. This can be checked directly in Fourier space, without assuming an angular asymptotic for the lattice Green function.

On each fixed compact momentum set, the Fourier transform of \(\mu_N\) is the periodic density

\[
F_N^{\rm lat}(k)=\frac{N^2}{Z\chi_N}
\sum_j\frac{a_j}{(Nm_j)^2+N^2\omega(k/N)}.
\tag{30}
\]

Replace \(N^2\omega(k/N)\) by \(|k|_2^2\), calling the resulting radial function \(F_N^{\rm cont}\). Define the positive measures

\[
\tau_N=\sum_j\frac{N^2a_j}{Z\chi_N[1+(Nm_j)^2]}
\delta_{(Nm_j)^2}.
\tag{31}
\]

Their total masses are uniformly bounded above and below by (12), because \((1+s)^{-1}\asymp\min(1,s^{-1})\). View them on the compact interval \([0,\infty]\). Along a subsequence they converge weakly to a finite measure \(\tau\). For \(k\ne0\),

\[
F_N^{\rm cont}(k)=\int\frac{1+s}{|k|_2^2+s}\,d\tau_N(s)
\longrightarrow
c_\infty+\int_{[0,\infty)}\frac{1+s}{|k|_2^2+s}\,d\tau(s),
\quad c_\infty=\tau(\{\infty\}).
\tag{32}
\]

The integrand at \(s=\infty\) is one. All these densities are bounded by \(C\max(1,|k|_2^{-2})\), which is locally integrable in three dimensions. On a fixed compact momentum set the relative error in replacing \(N^2\omega(k/N)\) by \(|k|_2^2\) is \(O(N^{-2})\), with the value at \(k=0\) immaterial for integration. Therefore (30) and (32) have the same local distributional limit.

The common physical-space mass bound ensures subsequential tempered convergence of \(\mu_N\); Fourier continuity identifies every such limit with (32). In physical space it has the radial form

\[
c_\infty\delta_0+
\frac1{4\pi|x|_2}
\int_{[0,\infty)}(1+s)e^{-\sqrt s|x|_2}\,d\tau(s).
\tag{33}
\]

The function term is locally integrable: its integral on a fixed ball is bounded by a constant times \(\int(1+s)\min(1,s^{-1})\,d\tau\), with the expression at zero interpreted by its finite limit. Thus every tangent has a radial positive Källén–Lehmann mixture, allowing precisely the contact term represented by mass escaping to \(s=\infty\). Along (23), that contact term is the entire limiting covariance.

## Consequence for the research route

This one fixed field has arbitrarily long susceptibility plateaus in logarithmic scale, exact lattice mirror positivity including site-plane variables, complete monotonicity including \(q(0)\), a uniform power lower bound stronger than \(N^{3/2}\), bubble divergence, and the full reflected lower inequality. Its covariance tangents also obey the radial positive-mass representation. These properties therefore cannot by themselves imply a positive lower limit for susceptibility scale drift, a uniform lower growth ratio greater than one, or exclusion of a pure contact tangent.

The Ising problem retains structure not encoded by this comparison, including its binary single-site law and its fixed local interaction. A successful contact-exclusion argument must use such additional information, or a stronger consequence of it than the covariance inequalities verified here. No assertion about the actual critical Ising contact coefficient is proved in this note.

## Review

An independent reviewer, the compactness-route coordinator, and the research lead each read the complete proof and passed the construction. The review checked the finite-volume MMS passage, mirror positivity including plane variables, the finite axial measure at zero separation, uniform Green bounds, both reflected inequalities and the source's exact summation geometry, plateau normalization, strong-dual convergence and moments, and the compactified Källén–Lehmann representation. The requested details about reflection-symmetric boxes, Gaussian association, and nonnegative discarded reflected summands are included above. No numerical experiment is used as proof.
