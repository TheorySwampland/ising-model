# Vector projection of a straight-line deformation

## Question

Can a precisely defined, scalar-free local line probe have a controlled long-distance spectral weight in the critical lattice model? The vector construction below makes this a concrete lattice question. It does not identify a continuum displacement operator. Its useful features are exact gauge covariance, an exact expression in finite deformation ratios, a nonzero lattice variance, and a longitudinal positivity channel.

The vector sector of the four bonds around a twist line is established in [Billó et al., equation (3.15) and §4](https://arxiv.org/pdf/1304.4110). The following coordinate construction fixes an infinite-volume convention and the exact finite-deformation normalization; it is not a novelty claim for that sector. The source interprets its measured vector as displacement under a conformal-defect hypothesis. Here that identification remains to be proved.

## Geometry

Use primal coordinates \((x,y,z)\in\mathbb Z^3\). Put \(\eta_e=-1\) precisely for edges

\[
e=\{(x,0,z),(x,1,z)\},\qquad x\ge1,
\tag{1}
\]

and put \(\eta_e=+1\) on all other edges. The negative dual plaquettes form the half-plane \(y=1/2,\ x\ge1/2\). Its boundary is the dual line \(L=\{(1/2,1/2,z):z\in\mathbb R\}\). Exactly the primal `xy` plaquettes centered at \((1/2,1/2,k)\), \(k\in\mathbb Z\), have negative holonomy. Other `xy` plaquettes meet zero or two negative bonds, and every `yz` plaquette meets zero or two; the `xz` plaquettes meet none.

At slice \(z=k\), let \(e_{+x}(k)\) and \(e_{-x}(k)\) be the `y` edges at \(x=1\) and \(x=0\), respectively. Let \(e_{+y}(k)\) and \(e_{-y}(k)\) be the `x` edges at \(y=1\) and \(y=0\). These are the four sides of the frustrated primal plaquette. Flipping any one is the addition or removal, modulo two, of the corresponding adjacent dual plaquette. It replaces one segment of \(L\) by a three-segment elementary bulge in the indicated transverse direction.

The straight infinite background means the unique DLR state \(\mu_\eta\) constructed in [the thermodynamic argument](thermodynamic-limit.md), with coupling magnitudes \(\beta_c\). It is not defined by an infinite exponential relative to the bulk state. Finite free-sheet approximations whose signs stabilize locally converge to this state.

## Probe and symmetry

For \(d\in\{+x,-x,+y,-y\}\), write

\[
Q_d(k)=\exp[-2\beta_c\eta_{e_d(k)}\sigma_{\partial e_d(k)}],
\qquad q=\mu_\eta(Q_d(k)).
\tag{2}
\]

The notation \(\sigma_{\partial e}=\sigma_u\sigma_v\) is used for an edge \(e=uv\). The value \(q\) is independent of \(k,d\), by translation along the line and the transverse symmetries proved next. The elementary bound is \(e^{-2\beta_c}\le q\le e^{2\beta_c}\); the subsequent [segment-shift theorem](line-shift.md) improves it to an explicit strict \(q<1\). Define

\[
V_i(k)=\frac{Q_{+i}(k)-Q_{-i}(k)}{2q},\qquad i=x,y.
\tag{3}
\]

Consider the square symmetries about \((1/2,1/2)\). A transverse reflection or quarter-turn preserves the set of frustrated plaquettes. The pulled-back sign field consequently differs from \(\eta\) by a gauge coboundary on the full cubic complex. Choose \(g\) with \(g_ug_v=\eta_{uv}\eta_{r u,r v}\). Then

\[
(T_r\sigma)_u=g_u\sigma_{r u},\qquad
Q_d(k)(T_r\sigma)=Q_{r d}(k)(\sigma).
\tag{4}
\]

Gauge covariance and uniqueness make \(T_r\) a symmetry of \(\mu_\eta\). Its overall spin sign is irrelevant for these even observables. More explicitly, reflection \(x\mapsto1-x\) can use \(g_u=-1\) for \(y\ge1\) and \(+1\) for \(y\le0\), while reflection \(y\mapsto1-y\) needs no gauge factor. The first swaps \(Q_{+x},Q_{-x}\) and fixes the two `y` directions; the second swaps the `y` pair and fixes the `x` pair. A quarter-turn sends \((V_x,V_y)\) to \((V_y,-V_x)\), with the stated pullback convention.

Thus \(V\) is an exact transverse vector, even under the global Ising symmetry, and

\[
\mu_\eta(V_i)=0,\qquad
\mu_\eta(V_i(0)V_j(n))=\delta_{ij}C(n).
\tag{5}
\]

Reflection in one transverse coordinate kills the off-diagonal entries and the quarter-turn equates the diagonal entries. This eliminates the identity and scalar sector by symmetry. It still permits mixing with other operators in the same square-group representation, including continuum transverse spins that agree modulo four. Symmetry alone does not select the protected displacement operator.

Writing \(s=\sinh(2\beta_c)\), the probe is explicitly

\[
V_x(k)=\frac{s}{2q}
\left(\sigma_{\partial e_{+x}(k)}+\sigma_{\partial e_{-x}(k)}\right),
\qquad
V_y(k)=\frac{s}{2q}
\left(\sigma_{\partial e_{-y}(k)}-\sigma_{\partial e_{+y}(k)}\right).
\tag{6}
\]

It is a rotated and rescaled basis for the vector sector in the cited paper. Equation (6) follows directly by expanding (2), with the single negative bond in (1); no dual continuum model is invoked.

## Exact shape ratio

For \(n\ne0\), the two flipped bonds are distinct. Let

\[
\mathcal R_{d,d'}(n)
=\frac{\mu_\eta(Q_d(0)Q_{d'}(n))}{q^2}.
\tag{7}
\]

This is exactly the thermodynamic limit of

\[
\frac{Z_{\eta^{e_d(0),e_{d'}(n)}}Z_\eta}
{Z_{\eta^{e_d(0)}}Z_{\eta^{e_{d'}(n)}}}.
\]

Only finite bond flips occur in each ratio. The thermodynamic statement follows from local convergence and positive bounded tilts. Expanding (3) gives

\[
\boxed{\quad
\mu_\eta(V_i(0)V_j(n))
=\frac14\sum_{\alpha,\gamma\in\{\pm1\}}
\alpha\gamma\,\mathcal R_{\alpha i,\gamma j}(n).
\quad}
\tag{8}
\]

This is a linear combination of ratios, not of their logarithms. Replacing \(\mathcal R\) by \(\log\mathcal R\) is not an exact identity. The connected logarithms individually cancel counterterms whose increments from the two bulges are additive; that qualification is proved in [the local response note](lattice-response.md). Here the vector projection supplies an additional symmetry selection.

## Fixed-lattice control

Set \(M=e^{2\beta_c}\sinh(2\beta_c)\). From (3), \(\|V_i\|_\infty\le M\), and each slice probe uses four spins. The uniform clustering bound therefore gives, for integers \(n>r\ge0\),

\[
|C(n)|\le8M^2m^+_{B_r(0)}(0)\xrightarrow[r\to\infty]{}0.
\tag{9}
\]

The bound holds for the displayed infinite-volume kernel. The same bound applies to the centered covariance in finite-volume approximations when the indicated neighborhoods fit; arbitrary approximants need not have zero vector mean, so their raw two-point function is not covered before taking the limit. The estimate has no decay exponent. The longitudinal transfer argument in [the spectral note](line-spectral.md) further proves

\[
C(n)=\int_{[0,1]}\lambda^n\,d\rho(\lambda),\qquad n\ge0,
\qquad \rho(\{1\})=0.
\tag{10}
\]

In particular this vector covariance is nonnegative and log-convex along the straight line, even though arbitrary signed energy covariances need not be positive. The special geometry retains positive couplings crossing a plane perpendicular to the line.

The subsequent [local energy calculation](vector-energy-bound.md) determines the total spectral mass exactly. If \(P_4\) is the product of the four plaquette spins, (6) gives \(V_x^2=(s^2/(2q^2))(1+P_4)\) and \(V_y^2=(s^2/(2q^2))(1-P_4)\). Square symmetry equates their expectations, so

\[
C(0)=\frac{s^2}{2q^2}>0,
\qquad \mu_\eta(P_4)=0.
\tag{11}
\]

This exact identity supersedes the earlier crude finite-energy lower bound. The same local-energy note proves a uniform inverse-transfer estimate \(\int\lambda^{-1}d\rho\le K_4C(0)\), \(K_4=e^{32\beta_c}\coth^4\beta_c\). It excludes an atom at zero and gives \(C(n)\ge C(0)K_4^{-n}>0\). These are local nondegeneracy statements, not positive mass near \(\lambda=1\); they still allow exponential decay. The later [spatial-folding theorem](replica-localization.md) improves the earlier inverse-distance upper estimate to \(C(n)\le2K_{\rm IR}^2(s/q)^2/n^2\) and \(\rho([1-\varepsilon,1])=O(\varepsilon^2)\). Neither side identifies a macroscopic displacement limit.

## Missing estimate

For a conformal line defect with a correctly normalized displacement field, the protected dimension would be 2 and the separated kernel proportional to \(|z|^{-4}\). This conditional prediction suggests the testable question

\[
\text{Does the actual lattice vector satisfy }
\quad n^4C(n)\longrightarrow c_V\in(0,\infty),
\quad\text{with controlled operator matching?}
\tag{12}
\]

Even a sharp two-sided estimate would be a useful intermediate goal. Neither the exponent nor a positive limit is a premise of the work above. An upper estimate of the appropriate strength would improve the now proved \(O(\varepsilon^2)\) spectral tail to, for example, \(\rho([1-\varepsilon,1])\lesssim\varepsilon^4\); a matching lower tail or regular-variation statement would address nonvanishing. The folding theorem gives finite inverse-gap moments below order two. Its endpoint at order two and the stronger displacement normalization remain unresolved.

At mesh \(a\), an elementary bulge has normal displacement and line length both of order \(a\), so identifying (3) with displacement would require a factor of order \(a^{-2}\), with its normalization fixed by a proved shape Ward identity. The covariance would then require \(a^{-4}C(\lfloor z/a\rfloor)\) control. Equation (9) alone cannot bound this rescaling. Moreover, the Gaussian obstruction in [the bridge note](bulk-bridge.md) applies even if a nonzero displacement limit is obtained: a separate interaction-sensitive comparison to four smooth bulk legs remains necessary.

The subsequent [contact-limit theorem and normalization obstruction](vector-contact-response.md) sharpen this warning: the elementary vector with this pure multiplicative normalization is not tight as an ordinary random distribution, even after deterministic centering. A displacement construction must handle contact terms or genuine operator mixing; this does not exclude a renormalized shape Schwinger functional.

At the weaker contact normalization, the [joint vector theorem](vector-joint-contact.md) now identifies two independent white noises, with all mixed Schwartz moments and the Gaussian response to actual Schwartz sources. It uses the four-energy identity (6) in one fixed signed state. The displacement and bulk questions above remain unchanged.
