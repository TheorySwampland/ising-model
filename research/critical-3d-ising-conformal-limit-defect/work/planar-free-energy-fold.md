# Planar allocation interpolation and a comparison obstruction

Research date: 2026-10-08. This initial investigation proves additional structure for the exact planar model and rules out a specific, initially promising graph-uniform comparison for the folded interpolation. It stops at the subarea bound. The subsequent [finite-prism theorem](planar-prism-bound.md) now proves a perimeter-times-logarithm upper bound using a different, valid comparison to the coupled positive reference. A strict perimeter upper bound remains open.

## Actual planar model

Rotate the convention of [planar-area-bound.md](planar-area-bound.md) so the dual sheet lies in \(x=1/2\). For a finite planar set \(S\subset\mathbb Z^2\), flip the primal bonds

\[
\{(0,y,z),(1,y,z)\},\qquad (y,z)\in S.
\]

Let \(F(S)=-\log(Z^S/Z^+)\), with the ratio defined first for a finite patch in the prescribed infinite-volume critical free state, equivalently by the finite free-box limit. This is precisely the original bare twist free energy, with no change of model or critical coupling.

In a finite box symmetric about \(x=1/2\), fold its two halves. The two intralayer models are identical ferromagnets with coupling \(\beta_c\). On the finite interface \(\Gamma\), the rung couplings are

\[
h_p(S)=\beta_c(1-2\mathbf1_S(p)).
\]

Write \(X_p=\sigma_p\tau_p=2\mathbf1_A(p)-1\), where \(A\) is the allocation set from [replica-localization.md](replica-localization.md). The exact allocation weight is

\[
w_h(A)=Z_{H[A],2\beta_c}Z_{H[A^c],2\beta_c}
\exp\left(2\sum_{p\in A\cap\Gamma}h_p\right).
\tag{1}
\]

It is FKG for arbitrary real rung fields. This gives nonnegative rung covariances, \(\operatorname{Cov}_h(X_p,X_q)\ge0\). It does not identify their magnitude with the reflection-odd bond-difference bound used for the vector.

## Submodularity and rectangle concavity

The finite-interface defect cost is a symmetric submodular set function:

\[
\boxed{\quad
F_\Gamma(S)+F_\Gamma(T)
\ge F_\Gamma(S\cup T)+F_\Gamma(S\cap T),
\qquad F_\Gamma(S)=F_\Gamma(\Gamma\setminus S).
\quad}
\tag{2}
\]

For the first assertion, \(\partial_{h_p}\partial_{h_q}\log Z(h)=\operatorname{Cov}_h(X_p,X_q)\ge0\) proves supermodularity of \(\log Z\) in the rung fields by integration. The map \(S\mapsto h(S)\) reverses order and interchanges coordinatewise minimum and maximum with union and intersection. Subtracting \(\log Z(h(S))\) from the same reference \(\log Z(h(\varnothing))\) therefore gives (2). For the second assertion, global reversal of one complete layer sends \(h\) to \(-h\) and leaves all intralayer interactions unchanged.

For any fixed finite \(S,T\), all four local partition ratios have their specified free-box limits. Consequently

\[
F(S)+F(T)\ge F(S\cup T)+F(S\cap T).
\tag{3}
\]

The complement identity in (2) is stated only on a finite interface. No free energy for an infinite-complement insertion is being defined by (3).

For the rectangle \(S_{N,M}=\{1,\ldots,N\}\times\{1,\ldots,M\}\), write \(F(N,M)=F(S_{N,M})\) and \(F(0,M)=0\). Apply (3) to two width-\(N\) rectangles shifted by one unit. Translation invariance of the critical reference identifies their costs, while their union and intersection have widths \(N+1\) and \(N-1\). Thus

\[
2F(N,M)\ge F(N+1,M)+F(N-1,M).
\tag{4}
\]

The same holds in the other side length. These concave width sequences are nondecreasing: a negative increment would, by concavity, force \(F(N,M)\to-\infty\), contradicting the proved nonnegativity of every defect cost.

In particular the strip pressure

\[
\tau(M)=\lim_{N\to\infty}\frac{F(N,M)}N
=\inf_{N\ge1}\frac{F(N,M)}N
\tag{5}
\]

exists. The cycle lower bound and the elementary area upper bound give

\[
\frac{\kappa(\beta_c)}2\le\tau(M)\le2\beta_cM,
\qquad
\kappa(\beta)=\log\frac{1+\tanh^4\beta}{1-\tanh^4\beta}.
\]

The established square subarea theorem also implies \(\tau(M)/M\to0\), because \(\tau(M)/M\le F(M,M)/M^2\). These statements do not bound \(\tau(M)\) uniformly in its width.

## Sign of the paired interpolation

In the area interpolation, set \(h_p=\beta_c(1-2s)\) on \(S\) and \(+\beta_c\) outside. Denote \(u_p(s)=\mu_s(X_p)\). Reversing one complete layer in the state at parameter \(1-s\) produces the same fields on \(S\) and fields \(-\beta_c\) outside; it reverses \(X_p\). Since \(X_p\) increases with the allocation set, allocation FKG and field monotonicity prove

\[
\boxed{u_p(s)+u_p(1-s)\ge0,
\qquad p\in S,\quad 0\le s\le1/2.}
\tag{6}
\]

This is an exact sign for the paired integrand, which was previously bounded only in absolute value. The finite-box statement passes to the unique critical states; the globally reversed exterior field is handled by gauge covariance, not by an infinite exponential tilt.

The already proved even boundary lemma also improves the constant of the depth bound. At planar depth \(d_S(p)\), choose \(r=d_S(p)-1\). The two specifications agree on the radius-\(r\) neighborhood of the endpoints of the observed rung. Its even bond expectation has boundary oscillation at most \(2m_c(r)\), by [even-response-bound.md, equation (7)](even-response-bound.md). Averaging over the two exterior laws preserves that bound. Hence

\[
0\le u_p(s)+u_p(1-s)\le2m_c(d_S(p)-1),
\]

\[
\boxed{0\le F(S)\le2\beta_c\sum_{p\in S}m_c(d_S(p)-1).}
\tag{7}
\]

For squares this gives \(F(S_N)\le2\beta_cN^2m_c(r)+8\beta_cNr\). It sharpens a constant, not the unknown spatial rate; it does not improve the order beyond the existing \(o(N^2)\).

## Why the odd-normal theorem does not close this interpolation

The normal vector uses the layer-exchange-odd observable

\[
B_{ab}=\tfrac12(\sigma_a\sigma_b-\tau_a\tau_b)
=s_ad_b+d_as_b.
\]

Its two-point function contains one increasing and one decreasing color correlation. Allocation FKG bounds their product by the product of their expectations, which yields the successful two-propagator theorem.

The free-energy interpolation instead differentiates the rung field and observes

\[
X_p=\sigma_p\tau_p=2\mathbf1_A(p)-1.
\]

Two such observables are both increasing functions of \(A\). FKG gives the opposite direction of covariance information: nonnegativity rather than a product upper bound. Substituting the odd-normal estimate for this rung covariance would change the observable in the exact interpolation identity.

A tempting repair is to compare rung covariances with the square of the uncoupled ferromagnetic half-graph propagator:

\[
\operatorname{Cov}_{H,J,h}(X_a,X_b)
\stackrel{?}{\le} C\,G_{H,J}(a,b)^2,
\tag{8}
\]

uniformly in the finite half-graph and signed rung fields \(|h_p|\le J\). Equality with \(C=1\) holds when all rung fields vanish, because the two layers are then independent. But (8) is false for every graph-uniform finite \(C\), even with positive equal intralayer couplings bounded by \(\beta_c\).

## Exact obstruction to the uniform half-graph comparison

The detailed calculation, including its exact rational checks and cubic embedding, is in [overlap-cactus-obstruction.md](../msg/overlap-cactus-obstruction.md). Its mechanism and proof are summarized here.

Fix \(J=h=\operatorname{atanh}(1/10)<1/6\le\beta_c\). Take a square whose adjacent terminals are \(a,b\), and whose other two vertices carry rung field \(+h\). Let

\[
p=\cosh^2(2J),\qquad Q=p^2+(p-1)^2,
\qquad z=e^{2h},\qquad y=z+z^{-1}.
\]

After summing its auxiliary overlaps, its terminal weights, up to a common positive factor, are

\[
W_{++}=A=Qz+p/z+2p,
\qquad W_{--}=D=Q/z+pz+2p,
\qquad W_{+-}=W_{-+}=B=p(y+1)+1.
\]

Thus the effective terminal law is proportional to

\[
e^{K(h)X_aX_b+b(h)(X_a+X_b)},
\quad K(h)=\tfrac14\log(AD/B^2),
\quad b(h)=\tfrac14\log(A/D).
\tag{9}
\]

If \(r=G_{\square,J}(a,b)=(t+t^3)/(1+t^4)\), \(t=\tanh J\), then \(\tanh K(0)=r^2\). Direct differentiation gives

\[
\frac{d}{dy}\frac{AD}{B^2}
=\frac{2p(p-1)^2(y-4p^2+6p)}{B^3}>0
\]

at the chosen coupling. Hence \(\tanh K(h)>r^2\). The exact values are

\[
r=\frac{1010}{10001},\qquad
\frac{AD}{B^2}=\frac{86821067767}{83349667467},
\qquad 0<2b(h)<h.
\tag{10}
\]

Now join \(N\) squares through successive single articulation vertices, using adjacent vertices of each square as its terminals \(a_{j-1},a_j\). Give all auxiliary vertices rung field \(+h\), the two endpoint terminals field \(-b(h)\), and each internal shared terminal field \(-2b(h)\). All fields remain within \([-J,J]\).

At fixed overlaps, the original zero-field color partition function factors across each articulation with a factor \(1/2\), independent of the overlap values. Consequently integrating the auxiliary overlaps leaves exactly a zero-field Ising chain on the terminal overlaps, with coupling \(K(h)\): the chosen negative fields cancel all induced fields. Therefore

\[
\operatorname{Cov}(X_{a_0},X_{a_N})=\tanh K(h)^N.
\]

The uncoupled one-layer spin propagator factors across the same articulations and equals \(r^N\). Hence

\[
\boxed{\quad
\frac{\operatorname{Cov}(X_{a_0},X_{a_N})}
{G_{H,J}(a_0,a_N)^2}
=\left(\frac{\tanh K(h)}{r^2}\right)^N
\longrightarrow\infty.
\quad}
\tag{11}
\]

The half-graph is a nearest-neighbor planar chain of squares with alternating detours. Place its two copies in adjacent cubic coordinate planes, join corresponding vertices by their rungs, and set unused nearest-neighbor couplings to zero. This realizes the example within the deterministic **weakened** cubic class \(|\kappa_e|\le\beta_c\). The elementary high-temperature uniqueness criterion \(6\tanh\beta<1\) supplies the lower bound on \(\beta_c\) used above; no numerical critical estimate is needed.

The loop-induced overlap interactions allow auxiliary rung fields to strengthen the effective terminal interaction; allocation FKG remains valid throughout. Thus positive association cannot justify (8), with any universal constant, by itself.

The qualification is essential: this graph omits edges present in the complete homogeneous half-space, and its comparison is with its own uncoupled half-graph propagator. Both sides of (11) still decay exponentially with separation. The calculation does not disprove a bound using the full critical \(G_c\), or a special theorem for a homogeneous planar patch at \(J=\beta_c\). It does decisively rule out the graph-uniform half-graph lemma that would otherwise have been a shortcut in the planar interpolation.

## Limitation of the structural result

Submodularity, complement symmetry, rectangle concavity, and zero area density also do not alone force a perimeter-times-logarithm bound. A simple algebraic calibration is

\[
\mathcal F(S)=c|\partial S|+d|S|^\alpha,
\qquad c,d>0,\quad 1/2<\alpha<1.
\]

The boundary cut function and the concave cardinality function are submodular. This cost is translation invariant and nonnegative, has a perimeter lower bound and subarea square growth, but \(\mathcal F(S_N)\asymp N^{2\alpha}\) exceeds \(N\log N\). On a finite interface, replacing the cardinality term by \(d\min\{|S|,|\Gamma\setminus S|\}^\alpha\) and using its internal cut boundary gives a complement-symmetric submodular version with that finite-patch limit. Constants can be chosen small enough to respect a linear-in-area elementary upper bound as well. This is an abstract check of what the structural premises imply, not an auxiliary Ising model or a counterexample to the requested critical result.

## Review and next estimate

The reviewer `graphical_estimate/even_fk_audit` independently checked the exact-model submodularity, finite-interface complement identity, rectangle concavity and monotonicity, and sign of the paired integrand. The even boundary refinement in (7) uses the already reviewed boundary-oscillation lemma. The cactus construction and its exact rational arithmetic were independently checked by `graphical_estimate/ginibre_product` and its `polynomial` reviewer; their complete derivation is linked above.

The rung-field response remains distinct from the successful reflection-odd vector bound. The false comparison (8) and the logical role of allocation FKG are explicit, so that route need not be retried under an invalid independent-half domination premise. The later [prism proof](planar-prism-bound.md) obtains the perimeter-times-logarithm estimate by bounding \(L_+-L_h\) by the cross-layer propagator of the coupled positive model while restoring a finite cut. It does not restore (8) or claim the sharper perimeter law.
