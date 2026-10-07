# Cactus obstruction to a squared half-graph comparison

Research date: 2026-10-08. Handoff from `graphical_estimate/ginibre_product`, with an independent algebra and articulation audit by `ginibre_product/polynomial`. No commit was made by this agent.

## Conclusion

The following tempting strengthening of allocation FKG is false for every graph-uniform finite constant \(C\):

\[
\operatorname{Cov}_{H,J,h}(X_a,X_b)
\le C\,G_{H,J}(a,b)^2,
\qquad X_a=\sigma_a\tau_a,
\tag{1}
\]

where the duplex law is

\[
\mu(\sigma,\tau)\propto
\exp\left[J\sum_{ij\in E(H)}(\sigma_i\sigma_j+\tau_i\tau_j)
+\sum_i h_i\sigma_i\tau_i\right],
\tag{2}
\]

and \(G_{H,J}\) is the free zero-field propagator of **one uncoupled layer**. The counterexample has positive identical intralayer couplings, arbitrary-sign on-site rungs satisfying \(|h_i|\le J\), free boundary, and a nearest-neighbor cubic embedding with unused edges assigned coupling zero.

One can fix

\[
J=\operatorname{atanh}(1/10)<1/6\le\beta_c.
\tag{3}
\]

No numerical estimate of \(\beta_c\) is needed: the elementary high-temperature bound gives uniqueness when \(6\tanh\beta<1\), hence in particular \(\beta_c\ge1/6\). Also \(\operatorname{atanh}(1/10)\le(1/10)/(1-1/100)=10/99<1/6\), by integrating \((1-t^2)^{-1}\) on \([0,1/10]\).

This disproves a general half-graph comparison lemma inside the admissible weakened cubic class. It does **not** refute comparison with the full homogeneous critical \(G_c\), a special theorem for the complete half-space at \(J=\beta_c\), or a critical perimeter upper bound. The original planar-patch question remains open by this calculation.

## Exact overlap weight

Set \(X_i=\sigma_i\tau_i\), so \(\tau_i=X_i\sigma_i\). Summing the remaining \(\sigma\) spins gives

\[
\mu(X)\propto e^{\sum_i h_iX_i}\,W_H(X),
\qquad
W_H(X)=\sum_\sigma
\exp\left[J\sum_{ij\in E(H)}(1+X_iX_j)\sigma_i\sigma_j\right].
\tag{4}
\]

Thus an edge has coupling \(2J\) when its two overlaps agree, and coupling zero otherwise. Equivalently, with \(A=\{i:X_i=+1\}\),

\[
W_H(X)=Z_{H[A],2J}Z_{H[A^c],2J}.
\tag{5}
\]

This is exactly the previously proved allocation FKG law; the counterexample preserves that property.

## Square calculation

Take a four-cycle with cyclic vertices \(a,b,c,d\), where \(a,b\) are adjacent terminals. Put field \(h>0\) on the two auxiliary overlap variables \(X_c,X_d\), and initially put no fields on \(X_a,X_b\). Define

\[
p=\cosh^2(2J),\qquad q=p^2+(p-1)^2,
\qquad z=e^{2h},\qquad y=z+z^{-1}.
\tag{6}
\]

For a fixed overlap configuration, its square weight is

\[
W_\square(X)=16\,\cosh(2J)^{n_{=}(X)}
\left[1+\tanh^4(2J)\mathbf1_{\{X_a=X_b=X_c=X_d\}}\right],
\tag{7}
\]

where \(n_=\) is the number of edges whose endpoint overlaps agree. To verify (7), the agreeing-edge graph is a forest unless all four overlaps agree; the only possible high-temperature cycle term is then the whole square.

After summing \(X_c,X_d\), the terminal weights, with a common factor \(16\) suppressed, are

\[
\begin{array}{c|c}
(X_a,X_b)&\text{weight}\\\hline
(+,+)&A=qz+p/z+2p\\
(-,-)&D=q/z+pz+2p\\
(+,-),(-,+)&B=p(y+1)+1.
\end{array}
\tag{8}
\]

Consequently their effective interaction has the form

\[
\text{constant}\times
\exp\{K(h)X_aX_b+b(h)(X_a+X_b)\},
\tag{9}
\]

with

\[
K(h)=\frac14\log\frac{AD}{B^2},
\qquad b(h)=\frac14\log\frac AD.
\tag{10}
\]

At \(h=0\), the two original Ising layers are independent. Thus

\[
\tanh K(0)=r^2,
\qquad
r=G_{\square,J}(a,b)=\frac{t+t^3}{1+t^4},
\qquad t=\tanh J.
\tag{11}
\]

The field increases the effective overlap coupling. In fact, direct differentiation of the rational expression gives

\[
\frac{d}{dy}\frac{AD}{B^2}
=\frac{2p(p-1)^2(y-4p^2+6p)}{B^3}.
\tag{12}
\]

Here \(y>2\) for \(h>0\). The derivative is strictly positive throughout \(1<p\le(3+\sqrt{17})/4\), and in particular at the exact choice (3). Hence

\[
K(h)>K(0)\qquad(h>0)
\tag{13}
\]

in that range.

## Exact rational certificate

Choose \(h=J=\operatorname{atanh}(1/10)\). Then

\[
p=\frac{10201}{9801},\qquad
q=\frac{104220401}{96059601},\qquad z=\frac{11}{9},
\]

\[
A=\frac{334752800}{78594219},\qquad
D=\frac{165989600}{39135393},\qquad
B=\frac{4040800}{970299}.
\tag{14}
\]

Writing \(R=AD/B^2\), one obtains

\[
R=\frac{86821067767}{83349667467},\qquad
r=\frac{1010}{10001},\qquad
r^2=\frac{1020100}{100020001},
\tag{15}
\]

and the exact strict comparison

\[
R-\left(\frac{1+r^2}{1-r^2}\right)^2
=\frac{1936223124589080500}{250048502303245247002401}>0.
\tag{16}
\]

Since \(\tanh K(h)=(\sqrt R-1)/(\sqrt R+1)\), (16) proves

\[
\alpha:=\frac{\tanh K(h)}{r^2}>1.
\tag{17}
\]

All compensating fields used next obey the required bound. First \(q>p\) and \(z>1\) imply \(A>D\), so \(b(h)>0\). Also

\[
zD-A=(z-1)[p(z+z^{-1}+3)-q],
\]

\[
p(z+z^{-1}+3)-q=\frac{399719200}{96059601}>0.
\tag{18}
\]

Thus \(A<zD\), and

\[
0<b(h)<h/2.
\tag{19}
\]

The fractions in (14)–(18) were independently recomputed using Python's exact `Fraction` arithmetic through `uv run`; decimal numerical evidence is not used in the proof.

## Cactus chain

Join \(N\) copies of the square so that square \(i\) has terminals \(a_{i-1},a_i\), and consecutive squares share precisely their terminal \(a_i\). No other vertices or edges are shared. Give every auxiliary vertex field \(+h\). Give the terminal vertices the fields

\[
h_{a_0}=h_{a_N}=-b(h),\qquad
h_{a_i}=-2b(h)\quad(1\le i<N).
\tag{20}
\]

Equation (19) proves that every rung field has magnitude at most \(h=J\).

For each fixed overlap configuration, the zero-field Ising partition functions in (4) factor across the articulation vertices:

\[
W_H(X)=2^{-(N-1)}\prod_{i=1}^N W_{\square_i}(X|_{\square_i}).
\tag{21}
\]

Indeed, two zero-field Ising graphs glued at a single vertex have partition function equal to the product of the two partition functions divided by two. The partial partition function of either graph with that vertex fixed is independent of the fixed sign by global spin reversal. This applies to the agreeing-edge graph for every fixed \(X\); equivalently, each articulation belongs to exactly one of the two color sets in (5).

Summing the auxiliary overlaps now uses (9) independently in each square. The fields (20) cancel the induced \(b(h)\) field exactly, leaving the terminal law

\[
\mu(X_{a_0},\ldots,X_{a_N})\propto
\exp\left[K(h)\sum_{i=1}^N X_{a_{i-1}}X_{a_i}\right].
\tag{22}
\]

It is a zero-field free Ising chain, so

\[
\operatorname{Cov}(X_{a_0},X_{a_N})
=\langle X_{a_0}X_{a_N}\rangle
=\tanh K(h)^N.
\tag{23}
\]

The single-layer zero-field spin propagator also factors across articulation vertices. Conditional spin reversal gives \(\mathbb E[\sigma_a\mid\sigma_v]=G(a,v)\sigma_v\) inside a block, and recursively

\[
G_{H,J}(a_0,a_N)=r^N.
\tag{24}
\]

Combining (17), (23), and (24) gives the unbounded ratio

\[
\frac{\operatorname{Cov}(X_{a_0},X_{a_N})}
{G_{H,J}(a_0,a_N)^2}
=\alpha^N\longrightarrow\infty.
\tag{25}
\]

## Cubic embedding and scope

The half-graph can be drawn in \(\mathbb Z^2\) with \(a_i=(i,0)\), square \(i\)'s other two vertices \((i,(-1)^i)\) and \((i-1,(-1)^i)\), and only the specified cycle edges retained. Adjacent squares alternate sides of the terminal chain. Unused nearest-neighbor edges, including potential edges between separate square auxiliaries, have coupling zero. Put the two copies in adjacent coordinate planes of \(\mathbb Z^3\) and join matching vertices by their rungs. This realizes (2) with nearest-neighbor cubic couplings of magnitude at most \(J<\beta_c\).

The obstruction is caused by loops: the overlap law has genuine additional interactions after one integrates the original Ising spins. Allocation FKG survives, but it does not prevent nonnegative fields on auxiliary sites from increasing the effective terminal overlap interaction. Repeating the increase and compensating the induced one-site fields amplifies it exponentially.

The complete homogeneous critical half-space contains many edges absent from this example. Replacing \(G_{H,J}\) by the full critical \(G_c\) also enlarges the comparison substantially; both correlations in the cactus calculation decay exponentially with separation. Consequently (25) must not be reported as a counterexample to a critical bulk-propagator comparison or as a negative result about the planar loop's perimeter law. It precisely closes the proposed graph-uniform, same-half-graph squared-comparison route.
