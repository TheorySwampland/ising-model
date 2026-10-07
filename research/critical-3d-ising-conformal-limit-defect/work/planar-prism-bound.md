# A perimeter-logarithm bound for the critical planar twist

Research date: 2026-10-08. This note proves a quantitative upper bound for the original planar twist free energy in the prescribed critical three-dimensional Ising model. For every nonempty finite planar plaquette set \(S\subset\mathbb Z^2\), let \(A=|S|\), let \(P=|\partial_{\mathrm e}S|\) count nearest-neighbor planar edges with exactly one endpoint in \(S\), and let

\[
F(S)=-\log\frac{Z^S}{Z^+}.
\]

The defect flips the bonds between \((0,y,z)\) and \((1,y,z)\) for \((y,z)\in S\). As before, its ratio is the expectation of this finite insertion in the critical free state. Write \(\beta=\beta_c\), and use the established spatial infrared bound

\[
G_c(x)\le\frac{K_{\rm IR}}{1\vee\|x\|_\infty}.
\]

The main conclusion is

\[
\boxed{\quad
F(S)\le\beta K_{\rm IR}P
\left[3+\log\left(1+\frac{2A}{P}\right)\right].
\quad}
\tag{1}
\]

In particular an \(N\times N\) planar square satisfies

\[
\boxed{\quad
F(S_N)\le4\beta K_{\rm IR}N
\left[3+\log(1+N/2)\right]=O(N\log N).
\quad}
\tag{2}
\]

This improves the earlier qualitative subarea estimate. The proof uses a normalized comparison to the coupled positive reference, followed by a finite prism cut. It does not compare the frustrated propagator to that of an isolated half-space.

## A normalized comparison across the fold

Consider a finite graph \(H=(W,E_H)\), with two spins at every vertex and law

\[
\mu_h(\sigma,\tau)\propto
\exp\left[
\sum_{ab\in E_H}J_{ab}
(\sigma_a\sigma_b+\tau_a\tau_b)
+\sum_{a\in W}h_a\sigma_a\tau_a
\right],\qquad J_{ab}\ge0.
\tag{3}
\]

The two layers have identical intralayer couplings and no linear magnetic field. Let \(h^+\ge0\) be a reference rung field and suppose \(-h^+\le h\le h^+\) coordinatewise. Define

\[
L_h(a,b)=\mu_h(\sigma_a\sigma_b),\qquad
M_+(a,b)=\mu_{h^+}(\sigma_a\tau_b).
\]

Then

\[
\boxed{\quad
L_{h^+}(a,b)-L_h(a,b)\le M_+(a,b).
\quad}
\tag{4}
\]

All three quantities in (4) are normalized expectations; the two positive-reference quantities use the same intralayer couplings as the signed model.

**Proof.** Set \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), and let \(A_s=\{a:s_a\ne0\}\). Conditional on \(A_s\), the two nonzero color fields are independent free ferromagnets on the induced graphs, with couplings \(2J\). The allocation law has weight

\[
Z_{H[A_s],2J}Z_{H[A_s^c],2J}
\exp\left(2\sum_{a\in A_s}h_a\right).
\tag{5}
\]

The finite allocation FKG theorem proved in [replica-localization.md](replica-localization.md) implies stochastic monotonicity of this law in \(h\). Moreover

\[
S_h(a,b):=\mu_h(s_as_b)
\quad\hbox{is increasing in }h,
\qquad
T_h(a,b):=\mu_h(d_ad_b)
\quad\hbox{is decreasing in }h.
\tag{6}
\]

Indeed the conditional function defining \(S_h\) is

\[
\mathbf1_{a,b\in A_s}
\langle\sigma_a\sigma_b\rangle_{H[A_s],2J},
\]

which is nonnegative and increasing in \(A_s\), by ferromagnetic correlation monotonicity when vertices and edges are added. The analogous conditional function for \(T_h\) is decreasing. This includes coincident vertices and zero intralayer couplings.

Reversing every \(\tau\) spin sends \(h^+\) to \(-h^+\) and exchanges \(s,d\). Hence \(S_{-h^+}=T_{h^+}\). The field bounds and (6) give

\[
S_h\ge S_{-h^+}=T_{h^+},\qquad
T_h\ge T_{h^+}.
\tag{7}
\]

Independent global color flips, conditional on the allocation, make mixed \(s,d\) two-point functions vanish. Consequently

\[
L_h=S_h+T_h,\qquad
M_+=S_{h^+}-T_{h^+},
\]

so

\[
L_h\ge2T_{h^+}=L_{h^+}-M_+.
\]

This is (4). The positive-reference model is ferromagnetic, so \(M_+\ge0\). No estimate on an unnormalized signed numerator is used. \(\square\)

## Cutting a finite prism

Work first in a free cubic box symmetric about \(x=1/2\), large enough to contain the construction and its full nearest-neighbor collar. Fold it onto the half-graph with coordinates \((r,p)\), where \(r\ge0\), \(p=(y,z)\), and the two physical representatives are

\[
a^{\rm L}=(-r,p),\qquad a^{\rm R}=(r+1,p).
\]

The positive rung field is \(h^+_{r,p}=\beta\mathbf1_{r=0}\), and the defect field is \(h_{r,p}=\beta(1-2\mathbf1_S(p))\mathbf1_{r=0}\). Fix an integer \(R\ge0\), and consider the finite prism

\[
\Omega_R=\{(r,p):0\le r\le R,\ p\in S\}.
\tag{8}
\]

Let \(D_R\) be the intralayer edges with exactly one endpoint in \(\Omega_R\). They consist precisely of

* \(P\) lateral edges at each depth \(r=0,\ldots,R\);
* \(A\) cap edges between depths \(R\) and \(R+1\).

There is no intralayer lower cap, since the half-graph ends at \(r=0\). Interpolate the couplings on every edge of \(D_R\) from zero to \(\beta\), in both layers simultaneously:

\[
J_{ab}(t)=
\begin{cases}
t\beta,&ab\in D_R,\\
\beta,&ab\notin D_R,
\end{cases}
\qquad 0\le t\le1.
\tag{9}
\]

Let \(Z_h(t)\) and \(Z_+(t)\) be the signed and positive partition functions with these identical intralayer couplings, and put \(F_R(t)=\log Z_+(t)-\log Z_h(t)\).

At \(t=0\), reverse \(\tau_a\) for every \(a\in\Omega_R\). The only intralayer edges on which the spin-product sign changes belong to \(D_R\), and their couplings vanish. Among nonzero rungs, precisely those indexed by \(S\) change sign. Therefore this transformation gauges the signed model into the positive one exactly:

\[
F_R(0)=0.
\tag{10}
\]

Layer interchange preserves each model along the whole interpolation. Differentiation gives

\[
F_R'(t)=2\beta\sum_{ab\in D_R}
\left[L_{+,t}(a,b)-L_{h,t}(a,b)\right]
\le2\beta\sum_{ab\in D_R}M_{+,t}(a,b),
\tag{11}
\]

where (4) applies at every \(t\). The factor two counts the restored edge in each layer.

Unfolding the positive reference produces a ferromagnetic cubic model with couplings between zero and \(\beta_c\). By GKS monotonicity and exhaustion,

\[
M_{+,t}(a,b)
\le G_c\big(b^{\rm R}-a^{\rm L}\big),
\qquad 0\le t\le1.
\tag{12}
\]

This compares to the ordinary full-space critical model. In particular, the large mirrored separation remains in the right-hand side even though \(a,b\) are nearest neighbors in the half-graph.

For a lateral edge at depth \(r\), the displacement in (12) is a coordinate permutation or reflection of \((2r+1,1,0)\). For a cap edge it is \((2R+2,0,0)\). Integrating (11), using (10), and then taking the free-box limit gives the sharper propagator form

\[
\boxed{\quad
F(S)\le2\beta\left[
P\sum_{r=0}^{R}G_c(2r+1,1,0)
+A\,G_c(2R+2,0,0)
\right],\qquad R\ge0.
\quad}
\tag{13}
\]

Only the endpoint ratio needs a thermodynamic limit: \(S,R\) are fixed, the finite-volume identity is exact, and (12) bounds the integrand uniformly in the containing box. At \(t=1\), the ratio is the expectation of the bounded local insertion \(\exp(-2\beta\sum_{e\in E_S}\sigma_e)\) in the homogeneous free ferromagnet. Ordinary bulk free-state local convergence passes this expectation to the prescribed state; its lower bound \(e^{-2\beta A}>0\) passes the logarithm as well. Signed-state uniqueness is unnecessary for this step. Thus the proof neither differentiates an infinite-volume partition function nor assumes an infinite-prism gauge transformation. Holes or multiple components of \(S\) cause no change to the argument.

The same proof allows any finite folded set \(\Omega\) whose trace on \(r=0\) equals \(S\). Writing \(\partial_H\Omega\) for its intralayer edge boundary gives the more general variational cut bound

\[
F(S)\le2\beta\inf_{\substack{\Omega\ \mathrm{finite}\\
\Omega\cap\{r=0\}=\{0\}\times S}}
\sum_{ab\in\partial_H\Omega}G_c(b^{\rm R}-a^{\rm L}).
\tag{13a}
\]

The summand is unchanged when the edge endpoints are exchanged, by coordinate reflection symmetry of \(G_c\). The prism is an explicit admissible competitor.

## Optimization and strip pressure

The infrared bound applied to (13) proves, for every integer \(R\ge0\),

\[
\boxed{\quad
F(S)\le2\beta K_{\rm IR}
\left[P\sum_{r=0}^{R}\frac1{2r+1}
+\frac{A}{2R+2}\right].
\quad}
\tag{14}
\]

For nonempty finite \(S\), \(P>0\). Set \(R=\lfloor A/P\rfloor\). The elementary estimates

\[
\sum_{r=0}^{R}\frac1{2r+1}
\le1+\frac12\log(2R+1),
\qquad
\frac{A}{2R+2}\le\frac P2,
\qquad
2R+1\le1+2A/P
\]

give (1), including the case \(R=0\). The empty patch has \(F(\varnothing)=0\) separately. For an \(N\times M\) rectangle, \(A=NM\), \(P=2(N+M)\). The strip pressure from [planar-free-energy-fold.md](planar-free-energy-fold.md) consequently obeys

\[
\boxed{\quad
\tau(M)=\lim_{N\to\infty}\frac{F(N,M)}N
\le2\beta K_{\rm IR}[3+\log(1+M)].
\quad}
\tag{15}
\]

The previous strictly positive lower bound on \(\tau(M)\) remains unchanged. Thus the proved width dependence lies between a positive constant and a logarithm.

If the additional, currently unproved bulk summability condition

\[
\sum_{r\ge0}G_c(2r+1,1,0)<\infty
\tag{16}
\]

holds, then (13) with \(R\to\infty\) gives the perimeter estimate

\[
F(S)\le2\beta P\sum_{r\ge0}G_c(2r+1,1,0).
\tag{17}
\]

Here \(S\) is kept finite during that limit, and the cap term vanishes by the infrared bound. Condition (16) is unnecessary for the unconditional result (1). The present argument determines neither a perimeter counterterm nor a continuum limit after subtracting it, and it makes no claim about nonplanar loops or the bulk non-Gaussian conformal limit.

The later [disorder-composition theorem](disorder-composition.md) transfers this homogeneous bound to finite planar-flux changes in arbitrary critical signed backgrounds. Combined with a [dyadic rectangular filling](nonplanar-loop-bound.md), it also gives \(O(\ell\log^2\ell)\) for every finite closed, possibly nonplanar loop. Those extensions use additional exact composition and chain arguments; they do not follow from a single prism alone.

## Review

The prism construction and comparison (4) were developed in a delegated FK investigation. Two independent reviewers checked the allocation monotonicity, layer symmetry, gauge at the cut endpoint, factor two, mirror distances, cap count, optimization, and finite-volume limit. The research lead independently reproduced the same argument; another delegated check of the normalized comparison also passed. The review record is in [the accompanying message](../msg/planar-prism-bound.md). The ingredients are the finite allocation FKG theorem already proved in this unit, ferromagnetic GKS monotonicity, and the established critical infrared bound; no new external correlation estimate is assumed.
