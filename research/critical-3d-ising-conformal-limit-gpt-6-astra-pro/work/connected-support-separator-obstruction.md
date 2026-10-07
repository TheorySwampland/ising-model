# A cyclic obstruction to the tree multiport comparison

Research date: 2026-10-08. Unit: Ising 3.3.1. This note concerns
one connected-support activity inequality; it does not disprove an
averaged entropy estimate or close the original O1–O5 problem.

[Independent review](review-connected-support-separator-obstruction.md) |
[Source record](../input/sources/connected-support-separator-obstruction.json) |
[Exact checker](../checks/check_connected_support_separator.py) |
[Count-entropy remainder](contact-count-entropy-reduction.md)

The tree comparison

\[
 A_{uv}(S)A_p(S)\le 2A_{up}(S)A_{vp}(S)                 \tag{CS1}
\]

does not extend to cyclic supports. In fact it fails on an induced
nearest-neighbor cubic-lattice support, with a separating coordinate
plane, uniform edge coupling, and two point sources reflected in that
plane. The explicit support is a ten-cycle with one additional leaf.
The failure holds whenever

\[
                  0<\tanh\beta\le 1/3.                 \tag{CS2}
\]

The separately established infrared estimate \(\beta_c<13/50\), whose
precise input and reading boundary are stated in Section 6, puts the
actual three-dimensional critical coupling inside CS2. Thus the
obstruction is stronger than a nonuniform-coupling or abstract-cluster
counterexample. Its sources are fixed point masses, so it does not
settle the original macroscopic smooth-source likelihood question.

## 1. Definitions and the exact color-count factor

Let \(S\) be a finite connected induced support, with positive edge
couplings \(J_e\). Write

\[
 w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 W_S(a,b)=\sum_{\substack{\partial n_1=a\triangle b,\ \partial n_2=\varnothing\\
                \operatorname{supp}(n_1+n_2)\text{ connects every vertex of }S}}
                  w_J(n_1)w_J(n_2).                      \tag{CS3}
\]

The notation \(a\triangle b\) means mod-two sources, so it is empty
when \(a=b\); the equal endpoint remains a marked root. These are
unnormalized internal activities. Given nonnegative source vectors,

\[
 A_{uv}=\sum_{a,b\in S}u_av_bW_S(a,b),\quad
 A_p=\sum_{z,z'\in P}W_S(z,z'),\quad
 A_{up}=\sum_{a\in S,z\in P}u_aW_S(a,z),                 \tag{CS4}
\]

and similarly for \(A_{vp}\), where \(P=S\cap\Pi\). The sum defining
\(A_p\) is ordered and includes its diagonal. These are the activities
in the inherited component-likelihood formula, as read in
[component-likelihood-low-moment-budget.md](component-likelihood-low-moment-budget.md), (LM1)–(LM7);
they are not defined through any conjectured moment comparison.

For a fixed total current \(m=n_1+n_2\) whose positive support is
connected and spans \(S\), regard its \(M=\sum_em_e\) edge units as
distinguishable. The incidence matrix of this connected multigraph
over \(\mathbb F_2\) has rank \(|S|-1\). For either source vector
\(a\triangle b\), the number of allocations of its units to the first
color with that boundary is exactly \(2^{M-|S|+1}\). The second
color is then sourceless, because \(\partial m=a\triangle b\).
Combining the binomial factors with the current factorials gives

\[
 \boxed{\quad
 W_S(a,b)=2^{1-|S|}
 \sum_{\substack{\partial m=a\triangle b\\
        \operatorname{supp}m\text{ connects and spans }S}}
                   \prod_e\frac{(2J_e)^{m_e}}{m_e!}.
 \quad}                                                  \tag{CS5}
\]

This also covers diagonal roots and the one-vertex support. In
particular, there is no omitted partition-function factor in CS5.

All multiplicities in CS5 can be summed exactly into three edge
classes:

\[
 \begin{array}{c|ccc}
 \text{total current on }e&0&\text{positive even}&\text{odd}\\ \hline
 \text{weight}&1&E_e=\cosh(2J_e)-1&O_e=\sinh(2J_e).
 \end{array}                                             \tag{CS6}
\]

This gives an exact finite sum over \(3^{|E(S)|}\) configurations,
not a truncation of integer currents.

## 2. Closed formulas for a cycle and an attached leaf

On a cycle, a connected spanning support omits at most one edge.
For a diagonal source, the odd-edge set is either empty or the whole
cycle. Thus, for a cycle with \(L\) vertices,

\[
 W_{C_L}(a,a)=2^{1-L}
 \left[\prod_eE_e\left(1+\sum_eE_e^{-1}\right)+\prod_eO_e\right].
                                                               \tag{CS7}
\]

For distinct endpoints \(a,b\), their two cycle arcs are \(I,J\).
The odd-edge set is exactly one of these arcs, so

\[
 W_{C_L}(a,b)=2^{1-L}\left[
 \prod_{e\in I}O_e\prod_{e\in J}E_e
                  \left(1+\sum_{e\in J}E_e^{-1}\right)
 +\prod_{e\in J}O_e\prod_{e\in I}E_e
                  \left(1+\sum_{e\in I}E_e^{-1}\right)
                         \right].                         \tag{CS8}
\]

Every allowed edge-parity pattern and every allowed omitted edge is
present in these formulas. Their derivation directly checks the
connectivity restriction that a generic unconditioned switching
identity would not preserve.

Attach a new leaf \(v\) at a cycle vertex \(p_0\). Let its even and
odd positive weights be \(E_\ell,O_\ell\). For cycle vertices \(a,b\),

\[
 W_S(a,b)=\frac{E_\ell}{2}W_{C_L}(a,b),\qquad
 W_S(a,v)=\frac{O_\ell}{2}W_{C_L}(a,p_0),\qquad
 W_S(v,v)=\frac{E_\ell}{2}W_{C_L}(p_0,p_0).             \tag{CS9}
\]

The leaf edge is necessarily occupied. Its parity is even unless
exactly one endpoint mark is at the leaf. The factors \(1/2\) in
CS9 are the change of the color factor in CS5. The leaf coupling
cancels from the ratio in CS1, so it can also be set equal to every
cycle coupling.

## 3. Uniform coupling, a plane separator, and reflected roots

Take the following ten cycle vertices, in their cyclic order:

\[
\begin{split}
 &(0,0,0),(1,0,0),(2,0,0),(3,0,0),(3,0,1),\\
 &(3,0,2),(2,0,2),(1,0,2),(0,0,2),(0,0,1).
\end{split}                                               \tag{CS10}
\]

Add the leaf \(v=(0,0,-1)\), joined to \(p_0=(0,0,0)\), and set
\(u=(0,0,1)\). In the activities use unit point masses at these
two roots. These eleven vertices induce exactly a ten-cycle
and the leaf in the cubic lattice: no extra nearest-neighbor chords
are present. Put

\[
 \Pi=\{z=0\},\qquad
 P=S\cap\Pi=\{(j,0,0):j=0,1,2,3\}.                       \tag{CS11}
\]

The plane separates \(u,v\), and reflection in it sends \(u\) to
\(v\). All edges have the same coupling \(\beta>0\). Although
the support itself is not reflection invariant, such asymmetric
component records are allowed in the reflection-invariant cubic
model; CS1 was an asserted comparison on each support record.

Write \(q=\tanh\beta\), so
\(E=2q^2/(1-q^2)\), \(O=2q/(1-q^2)\). After division by a single
positive common factor, the uniform cycle kernel at cycle distance
\(d\) has the polynomial representatives

\[
\begin{split}
 h_0(q)&=2q^2+q^{10}(10-8q^2),\\
 h_d(q)&=q^d[d+(2-d)q^2]
           +q^{10-d}[10-d+(d-8)q^2],\quad 1\le d\le4.
\end{split}                                               \tag{CS12}
\]

For clarity, starting from CS7–CS8, first divide the cycle kernel by
\(2^{-9}E^{10}q^{-10}\) and then multiply by \(2q^2\).
This gives CS12, including \(d=0\). Thus every \(h_d\) is positive
on \(0<q<1\), even though individual polynomial coefficients can
be negative.

By the distances along the lower side of the rectangle and CS9,

\[
 \frac{A_{uv}A_p}{2A_{up}A_{vp}}
 =\frac{h_1(4h_0+6h_1+4h_2+2h_3)}
 {2(h_1+h_2+h_3+h_4)(h_0+h_1+h_2+h_3)}.                 \tag{CS13}
\]

In particular, ordered distinct plane roots have their factor two,
and the four diagonal roots give \(4h_0\). There is no removal of
diagonal marks or replacement of full positive support by an odd
backbone in this formula.

Let \(D(q)\) be the numerator in CS13 minus its denominator. Exact
expansion gives

\[
\begin{split}
 D(q)/q^2={}&4+4q-14q^2-40q^3-50q^4-28q^5-32q^6
             -100q^7-82q^8\\
 &+4q^9+28q^{10}-76q^{11}-178q^{12}-116q^{13}-32q^{14}\\
 &+260q^{15}+590q^{16}+216q^{17}-462q^{18}-364q^{19}
             +100q^{20}+112q^{21}.                      \tag{CS14}
\end{split}
\]

For \(0<q\le1/3\), discard all positive terms except the constant
\(4\), and bound every negative monomial by its value at \(q=1/3\).
The resulting exact rational bound is

\[
 \frac{D(q)}{q^2}\ge
 4-\sum_{\substack{j:\,\operatorname{coeff}_{q^j}\{D/q^2\}<0}}
             |\operatorname{coeff}_{q^j}\{D/q^2\}|\,3^{-j}
 =\frac{148175762}{1162261467}>0.                         \tag{CS15}
\]

Together with the positive denominator in CS13, this proves the
strict reverse of CS1 throughout CS2. This is an elementary symbolic
interval proof; no numerical estimate of \(\beta_c\) enters it.

At the single exactly checkable coupling \(\beta=\log(5/4)\), the
ratio is

\[
 \frac{A_{uv}A_p}{2A_{up}A_{vp}}
 =\frac{488224685140059749774005871769}
       {320010639860938265882213331250}>1.                \tag{CS16}
\]

CS14–CS15, rather than this one-coupling check, give the critical
coupling conclusion.

## 4. Simpler nonuniform examples and the lack of a universal constant

These examples explain how the cyclic failure was found; CS10–CS15
are the stronger uniform and geometrically relevant conclusion.
For a four-cycle with alternating weak and strong edges, write
\(e=\cosh(2\epsilon)-1\), \(o=\sinh(2\epsilon)\),
\(E=\cosh(2J)-1\), \(O=\sinh(2J)\). Its cycle matrix has the form

\[
 \begin{pmatrix}d&a&b&c\\a&d&c&b\\b&c&d&a\\c&b&a&d\end{pmatrix},
\quad\begin{split}
 8d&=e^2E^2+2eE^2+2e^2E+o^2O^2,\\
 8a&=o[(e+1)(E^2+O^2)+2eE],\\
 8b&=2oO(eE+e+E),\\
 8c&=O[(E+1)(e^2+o^2)+2Ee].
 \end{split}                                             \tag{CS17}
\]

Take \(u=0,v=1,P=\{2,3\}\), with
\(e^\epsilon=101/100\), \(e^J=3/2\). The ratio in CS1 is
\(199874648200125570496489025/96830245027912168441482242>1\).
These two ports do not separate the roots, so this example alone
would not address the physical separator.

Instead attach a leaf at vertex \(1\), use it as \(v\), and take
\(u=0,P=\{1,2,3\}\). The ports now contain an articulation vertex
and separate the sources. For any positive leaf coupling the ratio is

\[
 \frac{a[3d+2(a+b+c)]}{2(a+b+c)(d+b+c)}.
                                                               \tag{CS18}
\]

At the same exact two cycle couplings this equals
\(4618726215484617197557497199435/
3280981521376506812092210482326>1\). As \(\epsilon\downarrow0\),
CS18 tends to

\[
 \frac{E^2+O^2}{2EO}=\coth(2J).                         \tag{CS19}
\]

Letting \(J\downarrow0\) subsequently shows that no finite universal
constant can replace the factor two for all finite ferromagnetic
graphs with arbitrary positive couplings, even with separating ports.
An explicit induced cubic subgraph with separating plane ports and
nonuniform couplings is also recorded by the checker. Strongly
coupled subdivisions can likewise embed the four-cycle construction
while preserving its limiting ratio. None of these nonuniform facts
is needed to infer the uniform critical counterexample from CS15.

## 5. Consequences and exact limitations

For every finite free outer box containing CS10 and its leaf, the
event that the marked sourced-plus-vacuum component has precisely
this vertex set has positive weight. Its two source laws contain the
same exterior factor \(Z_{H\setminus S}^2/Z_H^2\). Consequently,
the violated comparison is an actual component-activity comparison
inside the uniform cubic model, not a law assembled from arbitrary
cluster weights. Using a larger queried plane patch changes no
activity on this record once it contains all four points in CS11.

The support also has strictly positive probability in the original
infinite free state. There are 11 internal edges and 44 crossing
edges once the finite outer box contains its complete collar. In the
normalized spin partition ratio, integrate the 11 support spins against
their independent uniform reference measure while keeping the exterior
spins fixed. The incident interaction is at most 55 beta, so

\[
 \frac{Z_H}{Z_{H\setminus S}}\le e^{55\beta},\qquad
 \frac{Z_{H\setminus S}^2}{Z_H^2}\ge e^{-110\beta}>0.
                                                               \tag{CS20}
\]

At fixed roots and any fixed plane patch containing P, the original
source covariance and plane variance have positive finite limits.
The exact closed-component passage therefore retains positive atom
mass. This finite-energy bound establishes only the existence and
positive mass of the record; it is not a macroscopic entropy estimate.

With the separately established critical-temperature input below,
CS15 rules out a proof of CS1 based just on current switching,
connected support, a plane separator, uniform critical coupling,
and reflected point roots: those hypotheses all hold in the example.
A cycle-erasure operation cannot prove this particular pointwise
comparison without an additional term or a compensating average over
other support records.

This result does **not** disprove any of the following:

- a support-averaged likelihood entropy or low-moment bound;
- a comparison specialized to the original macroscopic smooth source
  profiles, whose supports and distances from the plane grow with scale;
- a comparison after summing over records with compensating weights;
- the original global collision candidates or the original
  non-Gaussian scaling-limit objective.

The example has fixed point roots one lattice spacing from the plane.
It gives no macroscopic positive variance jump and no lower bound on
the original quartic amplitude. Separately, even a valid portwise
product inequality would still require an averaged likelihood-product
estimate: mixed-source contact lower tails are not density \(L^p\)
bounds. The actual remaining entropy problem continues to concern
the sum over all permitted connected records in the prescribed
macroscopic geometry.

## 6. Inputs, reading boundaries, and exact reproducibility

- Activity definitions and the tree comparison are the published
  [component-likelihood-low-moment-budget.md](component-likelihood-low-moment-budget.md),
  Git blob `3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555`, at commit
  `1c11cc551e54a8b81d6dbb12edce0313979dc548`. That proof pins the
  inherited component formula to unit-2
  `msg/plane-vacuum-clearing.md`, blob
  `f858933975587f6cb144c791107958c9fa82beb7`; its stated source context
  is commit `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`.
  CS5–CS19 are directly rederived here and do not assume the desired
  likelihood inequality.
- The actual-critical input is the separately reviewed
  [induced-path-likelihood-budget.md](induced-path-likelihood-budget.md),
  Section 4, IP11–IP15, Git blob
  `67f769c0e42446e0d7588eb2cda35a109cc77cef`, SHA256
  `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac`.
  That section was directly read for this note. Its source is
  Fröhlich–Simon–Spencer, Theorem 3.1, with unit nearest-neighbor
  coupling: \(\beta_c\le W/6\). Its own exact walk-sum and Gaussian-tail
  certificate gives \(W<698471/448000<39/25\), hence
  \(0<\tanh\beta_c<\beta_c<13/50<1/3\).
  The primary FSS pages and that separate walk-sum program were not
  re-audited by this note's author; this paragraph records the precise
  independently checked input, rather than claiming a fresh primary
  review. The primary link is
  <https://math.caltech.edu/SimonPapers/65.pdf>.
- The standalone [checker](../checks/check_connected_support_separator.py)
  and its [exact output](../output/connected-support-separator-checks.json)
  give two reconstructions:
  CS5–CS6 over every edge-class configuration, and CS7–CS9 in closed
  form. They agree on all 324 kernel entries in five examples, including
  the uniform ten-cycle witness. They check the geometric induced-edge
  condition, plane separation, all activity ratios, and the exact
  symbolic coefficients and sign bound CS14–CS15. The report has no
  floating-point decision, current cutoff, random seed, or timing field.
  It was run successfully using
  `uv run --offline python checks/check_connected_support_separator.py`
  from this unit.
  This computation supports the displayed finite algebra; the color
  count, cycle classification, and interval proof are given explicitly
  above and do not rest on a finite numerical probe.

The proof and reproducibility records are confined to Ising 3.3.1.
Every peer unit remains read-only. No failure of a more restricted
macroscopic averaged theorem is inferred from this pointwise witness.
