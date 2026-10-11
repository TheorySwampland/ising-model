# Parity-sensitive clustering from the actual Ising current

Written 2026-10-12. This note proves a finite-graph inequality for the exact zero-field ferromagnetic Ising class and transfers it to its field limits. When the limiting covariance is the target Riesz kernel, an even polynomial block has translation covariance of order at most \(|h|^{-4\Delta}\); an odd block has order at most \(|h|^{-2\Delta}\). Explicit cosine and sine bounds give the same distinction for bounded observables that determine the field law.

The earlier unit already proves qualitative clustering from association in [the compactness argument](../../critical-3d-ising-conformal-limit/work/compactness-route.md#clustering-from-covariance-decay). The addition here is the scale-preserving diagram bound, its parity improvement, and an entire-source summation. This does not construct the critical scaling limit or prove special-conformal covariance.

## Finite graph inequality

Let \(\langle\cdot\rangle\) be a zero-field Ising measure on a finite graph with nonnegative pair couplings. Take labeled sites \(x_1,\ldots,x_N\), allowing repeated locations, and a partition of their labels into \(A\sqcup B\). Put

\[
C_{ij}=\langle\sigma_{x_i}\sigma_{x_j}\rangle,
\qquad
\sigma_A=\prod_{i\in A}\sigma_{x_i},
\qquad
k_{A,B}(\pi)=\#\{\{i,j\}\in\pi:i\in A,j\in B\},
\tag{1}
\]

where \(\pi\) is a pairing of all \(N\) labels. When \(|A|,|B|\) are even,

\[
0\le\operatorname{Cov}(\sigma_A,\sigma_B)
\le \frac12\sum_{\pi\in\mathcal P_2(N)}
k_{A,B}(\pi)\prod_{\{i,j\}\in\pi}C_{ij}.
\tag{2}
\]

Every nonzero term on the right has at least two cross pairs. When \(|A|,|B|\) are odd,

\[
0\le\operatorname{Cov}(\sigma_A,\sigma_B)
=\langle\sigma_{A\cup B}\rangle
\le\sum_{\pi\in\mathcal P_2(N)}
\prod_{\{i,j\}\in\pi}C_{ij},
\tag{3}
\]

and every pairing has at least one cross pair. If the two cardinalities have opposite parity, the covariance is zero. These statements include an empty block, for which the covariance vanishes.

### Current derivation

First suppose that all sites are distinct and identify the label sets with vertex sets. For a source set \(S\), write

\[
Z_S=\sum_{\partial n=S}w(n),
\qquad
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!}.
\tag{4}
\]

Here the dimensionless couplings \(J_e\ge0\) include inverse temperature. The random-current expansion gives \(\langle\sigma_S\rangle=Z_S/Z_\varnothing\). Let \(T=A\sqcup B\), and let \(\mathcal F_A\) be the event that every connected component of the support of \(n_1+n_2\) contains an even number of vertices of \(A\).

The source input is the switching lemma in [Duminil-Copin's PIMS lecture, Lemma 4.3, printed p. 41](https://www.ihes.fr/~/duminil/publi/2017PIMS.pdf). Its source-swapping rule gives

\[
Z_\varnothing^2\operatorname{Cov}(\sigma_A,\sigma_B)
=\sum_{\substack{\partial n_1=T\\\partial n_2=\varnothing}}
w(n_1)w(n_2)\mathbf1_{\mathcal F_A^c}.
\tag{5}
\]

Each component contains an even number of vertices of \(T\), by the handshaking lemma. If \(\mathcal F_A\) fails, some component contains an odd number of vertices of \(A\), hence also an odd number of vertices of \(B\). Because \(|A|\) is even, there are at least two such components. Choosing one \(A\)-vertex and one \(B\)-vertex in each proves the pointwise bound

\[
\mathbf1_{\mathcal F_A^c}
\le\frac12\sum_{a\in A,b\in B}
\mathbf1_{\{a\leftrightarrow b\text{ in }n_1+n_2\}}.
\tag{6}
\]

For each chosen pair, another application of switching gives the exact identity

\[
\sum_{\substack{\partial n_1=T\\\partial n_2=\varnothing}}
w(n_1)w(n_2)\mathbf1_{\{a\leftrightarrow b\}}
=Z_{\{a,b\}}Z_{T\setminus\{a,b\}}.
\tag{7}
\]

Indeed the switching indicator associated with the two-point source set \(\{a,b\}\) is precisely their connection. Therefore

\[
\operatorname{Cov}(\sigma_A,\sigma_B)
\le\frac12\sum_{a\in A,b\in B}
C_{ab}\langle\sigma_{T\setminus\{a,b\}}\rangle.
\tag{8}
\]

For completeness, pairing domination uses the same lemma. In every current pair with combined source set \(T\), a fixed \(v\in T\) connects to at least one other source \(u\in T\setminus\{v\}\). A union bound followed by (7) gives

\[
\langle\sigma_T\rangle
\le\sum_{u\in T\setminus\{v\}}
C_{vu}\langle\sigma_{T\setminus\{v,u\}}\rangle.
\tag{9}
\]

Induction yields the Wick upper bound. Inserting it into (8) counts a resulting full pairing once for each of its cross pairs, proving (2). Spin-flip symmetry and the same Wick bound prove (3). In the \(2+2\) case, the factor \(k/2=1\) recovers the usual two cross-contraction Lebowitz bound.

### Repeated label and infinite volume

Repeated locations can be separated without a limit. Attach a distinct auxiliary leaf \(\tau_i\) to every labeled occurrence \(x_i\), with one fixed ferromagnetic coupling \(K>0\). Summing out all leaves multiplies the original partition function by a constant. The original spin marginal is unchanged, while conditionally on the original spins the leaves are independent with

\[
\mathbb E[\tau_i\mid\sigma]=t\sigma_{x_i},
\qquad t=\tanh K>0.
\tag{10}
\]

Every \(N\)-label moment or product covariance acquires the factor \(t^N\). A pair of distinct leaves has correlation \(t^2C_{ij}\), even when their underlying physical sites coincide. Thus every pairing product also acquires \(t^N\). Apply (2) or (3) to the distinct leaves and cancel this factor. The argument includes \(C_{ij}=1\) at repeated physical sites and hence includes every lattice collision.

All inequalities involve finitely many spin moments. They therefore pass to the specified infinite-volume free-box state by its defining limit. No continuity assertion about an infinite-current connectivity event is needed; every current calculation precedes that limit.

## Field and source bound

Let \(X_a(f)=b_a\sum_xf(ax)\sigma_x\), with any deterministic \(b_a>0\), and suppose a sequence has a joint moment limit \(X\) on Schwartz tests. Write

\[
Q(f,g)=\mathbb E[X(f)X(g)].
\tag{11}
\]

For real tests \(f_i\), choose nonnegative smooth Schwartz envelopes \(F_i\ge|f_i|\). Such envelopes exist: a smooth locally finite lattice partition with coefficients dominating the local suprema of \(|f_i|\) produces one with faster-than-polynomial decay. For compact tests the envelopes can be compactly supported. Multilinearity, the nonnegative spin covariance, and (2) give

\[
\left|\operatorname{Cov}\left(
\prod_{i\in A}X(f_i),\prod_{j\in B}X(f_j)
\right)\right|
\le\frac12\sum_{\pi}k_{A,B}(\pi)
\prod_{\{i,j\}\in\pi}Q(F_i,F_j)
\tag{12}
\]

for even blocks. For odd blocks the same statement holds with coefficient one on every pairing; opposite parities give zero. To justify (12), apply the finite-spin inequality to finite lattice sums, then pass to infinite sums using the rapid decay at fixed mesh, and finally pass along the moment-convergent sequence. Every factor has exactly the normalization of one covariance. In particular, no leftover power of \(a^{-1}\) appears.

An explicit bounded-source version is useful. Let

\[
U=X(f),\quad V=X(g),\qquad
A_0=Q(F,F),\quad B_0=Q(G,G),\quad D=Q(F,G)\ge0,
\tag{13}
\]

where \(F\ge|f|\), \(G\ge|g|\) are nonnegative envelopes. Then

\[
\boxed{
\begin{aligned}
|\operatorname{Cov}(\cos U,\cos V)|
&\le\tfrac12e^{(A_0+B_0)/2}D\sinh D,\\
|\operatorname{Cov}(\sin U,\sin V)|
&\le e^{(A_0+B_0)/2}\sinh D,\\
\operatorname{Cov}(\cos U,\sin V)
&=\operatorname{Cov}(\sin U,\cos V)=0.
\end{aligned}}
\tag{14}
\]

There is no positivity claim for the two signed trigonometric covariances. The bounds apply to their absolute values. For the bilinear complex covariance they imply

\[
|\operatorname{Cov}(e^{iU},e^{iV})|
\le e^{(A_0+B_0)/2}(1+D/2)\sinh D.
\tag{15}
\]

Replacing \(g\) by \(-g\) gives the corresponding conjugated convention.

### Entire-source summation

Pairing domination gives

\[
\mathbb E|U|^{2m}\le(2m-1)!!A_0^m.
\tag{16}
\]

Consequently \(\mathbb E e^{t|U|}\le2e^{t^2A_0/2}\) for every real \(t\ge0\); use \(e^{t|u|}\le2\cosh(tu)\) and the even moment series. Cauchy–Schwarz yields joint exponential integrability. All Taylor series below can therefore be integrated absolutely.

The formal Wick sum for two labeled source types has exponential generating function

\[
\mathcal W(u,v)=
\exp\{A_0u^2/2+B_0v^2/2+Duv\}.
\tag{17}
\]

Projection onto even degree in both \(u,v\) gives
\(e^{(A_0u^2+B_0v^2)/2}\cosh(Duv)\). The weight \(k/2\) in (12) is the operator \(\tfrac12D\partial_D\) on this series. Evaluating at \(u=v=1\) gives the first right-hand side of (14). The odd/odd projection of (17) is \(e^{(A_0u^2+B_0v^2)/2}\sinh(Duv)\), giving its second right-hand side. Global spin-flip symmetry gives the mixed-parity zeros. Taking absolute values of the cosine or sine Taylor coefficients only enlarges the bound.

These are bounds for genuine bounded cylinder observations, not just formal sources. A finite family \(X(f_1),\ldots,X(f_m)\) can be tested by \(\cos(\sum_it_iX(f_i))\) or \(\sin(\sum_it_iX(f_i))\), using the envelope \(\sum_i|t_i|F_i\). Finite real Fourier sums then inherit the appropriate parity rate by linearity. No total variation, relative entropy, or mixing coefficient uniform over all bounded cylinder functions is claimed.

## Translation and dilation consequence

Assume now that the entire covariance is

\[
Q(f,g)=A_*\iint f(x)g(y)|x-y|^{-p}\,dx\,dy,
\qquad A_*>0,\quad0<p<3.
\tag{18}
\]

For the target \(p=2\Delta\in(1,2)\). Fixed nonnegative Schwartz envelopes satisfy

\[
Q(F,\tau_hG)\le C_{F,G}(1+|h|)^{-p}.
\tag{19}
\]

For example their convolution is Schwartz. In its integral against \(|h-z|^{-p}\), the region \(|z|\le|h|/2\) costs \(C|h|^{-p}\). On the complementary region, rapid decay of the convolution handles \(|h-z|\ge1\); on \(|h-z|<1\), its value is \(O(|h|^{-M})\) and local integrability of the Riesz kernel handles the singularity. This proves (19) for large \(|h|\), with a constant enlarged for bounded \(h\).

All within-block factors in (12) remain fixed under common translation. The number of cross pairs has the parity of the degree of each block. Thus fixed even polynomials \(P,Q\) in finitely many field smearings obey

\[
|\operatorname{Cov}(P,\tau_hQ)|=O(|h|^{-2p}),
\tag{20}
\]

while fixed odd polynomials obey \(O(|h|^{-p})\); mixed parity gives zero. Here even and odd refer to simultaneous field sign reversal, so a polynomial may contain several degrees of the same parity. The constants may depend on the chosen polynomials and smearings. Equation (14) gives exactly the same rates for even and odd finite Fourier cylinders. In particular, the target rates are \(|h|^{-4\Delta}\) and \(|h|^{-2\Delta}\).

There is also a radial consequence relevant to the inherited Kelvin comparison. Suppose in addition that the full law is exactly scale covariant with dimension \(\Delta=p/2\), and define

\[
(T_\lambda X)(g)=\lambda^{\Delta-3}X(g(\cdot/\lambda)).
\tag{21}
\]

For compact tests whose second support stays away from the origin,

\[
Q\bigl(F,\lambda^{\Delta-3}G(\cdot/\lambda)\bigr)
=A_*\lambda^\Delta\iint
F(x)G(y)|x-\lambda y|^{-2\Delta}\,dx\,dy
=O(\lambda^{-\Delta}).
\tag{22}
\]

The individual source variances are unchanged by scaling. Hence even cosine witnesses have covariance \(O(\lambda^{-2\Delta})\), while odd sine witnesses have covariance \(O(\lambda^{-\Delta})\). The same holds for the appropriate polynomial blocks.

For the spin-flip-symmetric Kelvin comparison, a separating characteristic-functional witness can be chosen as a cosine. Equation (22) consequently improves the exponent in its pair-covariance estimate from \(\Delta\) to \(2\Delta\). It changes constants in the inherited [annular entropy argument](../../critical-3d-ising-conformal-limit/work/kelvin-entropy-amplification.md); it does not supply an entropy upper estimate or improve the established \(n/\log n\) testing order by itself.

## Scope and remaining gap

The exact finite-graph result (2), repeated-label extension, and source estimate are proved above. The translation rate needs the identified Riesz covariance; the dilation rate additionally needs full-law scaling. Neither covariance premise nor full-law scaling is proved here for the critical three-dimensional model.

The result reinforces that polynomial clustering and bounded characteristic-cylinder mixing are downstream of covariance control. It does not force equality of a field law with its Kelvin transform: common covariance and fast mixing remain compatible with different higher correlations. It also does not turn an upper fourth-cumulant bound into the nonzero fourth-cumulant lower bound needed for the non-Gaussian clause of [the exact problem](../input/problem.md).

The native current event in (5), rather than an auxiliary Gaussian field, supplies the proof. Gaussian pairings enter only as an upper bound. No substitute continuum model is proposed as a counterexample to the exact lattice statement.
