# Low-branching support budget and the all-tree majorant boundary

Research date: 2026-10-08. Unit: Ising 3.3.1. Every peer manuscript
remains read-only. This note extends the induced-path budget to one fixed positive
branch-density threshold. It also identifies an exact obstruction to extending
the same counting proof to every induced tree.

[Independent review](review-low-branching-support-budget.md) |
[Source record](../input/sources/low-branching-support-budget.json) |
[Count-entropy criterion](contact-count-entropy-reduction.md)

## 1. The unchanged source laws and the conclusion

Use the actual critical three-dimensional nearest-neighbor Ising
free state, unit unordered-edge coupling, the selected radii and
the original nonnegative macroscopic profiles of
[induced-path-likelihood-budget.md](induced-path-likelihood-budget.md) (IP). In particular the
two bulk supports lie in the scaled blocks centered at \(\pm3e_1\).
For fixed \(L>0\), retain the original reference source
\(p=1_{\Pi_{\lceil LR\rceil}}\), and write

\[
 C_{uv}\ge cR^6h_R\ge cR^{9/2},\qquad
 V_p/C_{uv}\le C_LR^{-2}.                                  \tag{LB1}
\]

For each complete finite component vertex set \(S\), all graph
degrees below are degrees in the **induced nearest-neighbor graph**
\(G=\mathbb Z^3[S]\). Let

\[
 n=|S|,\quad \ell=n-1,\quad m=|E(G)|=\ell+g,\quad
 B(S)=|\{x\in S:\deg_G(x)\ge3\}|.                         \tag{LB2}
\]

Only connected \(G\), positive bulk source weight and positive
contact with the queried patch matter. Such a support has
\(\ell\ge4R\). Let \(\mathcal A_{R,\varepsilon}\) denote all such
finite supports anywhere in space with

\[
                         B(S)\le\varepsilon\ell.           \tag{LB3}
\]

There is a fixed \(\varepsilon_*>0\), explicitly selectable by
LB17 below, and a fixed \(0<\Theta<1\), such that for every fixed
\(L\) and \(1\le q\le101/100\),

\[
 \mathbb E_{Q_p}\!\left[L_{uv}^q;
            C\in\mathcal A_{R,\varepsilon_*}\right]
 \le C_{q,L}R^{1/2}\Theta^{4R}\longrightarrow0.             \tag{LB4}
\]

The same family's support entropy and its count-subdensity entropy
therefore tend to zero. All laws, covariances and the likelihood
are the original ones; neither law is conditioned on this family
or renormalized after restriction. The family includes connected
cyclic supports as well as trees, with no spatial or length cutoff.
It includes every fixed bound on the number of degree-at-least-three
vertices for all sufficiently large \(R\).

In fact the q=1 case, together with the original uniform plane
localization, implies that the complementary high branch-density
event has probability tending to one under the bulk law; see LB21a.
Its remaining count entropy is not bounded here.

## 2. An activity bound for every finite connected induced support

Keep the inherited unnormalized connected-spanning current activity
\(W_S(a,b)\), with repeated marked endpoints interpreted by mod-two
sources, and the source sums \(A_{uv},A_p\). Define
\(t=\tanh\beta_c\), \(r=t^{-1}\). The exact total-current color
count, derived in the cyclic-support note, is

\[
 W_S(a,b)=2^{-\ell}
 \sum_{\substack{\partial j=a\triangle b\\
            \operatorname{supp}j\text{ connects and spans }S}}
                  \prod_e\frac{(2\beta_c)^{j_e}}{j_e!}.     \tag{LB5}
\]

For completeness, for a connected total current with \(M\) tagged
edge units the incidence matrix over \(\mathbb F_2\) has rank
\(n-1\); there are exactly \(2^{M-n+1}\) allocations of the units
to the prescribed first-current boundary. Multiplying their
binomial factors by the current factorials proves LB5, including
diagonal roots.

Let \(\tau(G)\) be the number of spanning trees of \(G\). For
every connected positive support in LB5, sum over the spanning
trees it contains; this is an upper bound. Fix one such tree \(T\).
After fixing all \(g\) non-tree currents, the parity on \(T\) is
uniquely determined. Every tree edge must be occupied. Its sum over
positive occupation of the prescribed parity is either

\[
 E=\cosh(2\beta_c)-1\quad\hbox{or}\quad O=\sinh(2\beta_c),
\]

and \(0<E<O\). The unrestricted non-tree edge sums are
\(e^{2\beta_c}\). Thus

\[
 W_S(a,b)\le \tau(G)e^{2\beta_cg}
                      (\sinh\beta_c\cosh\beta_c)^\ell.
                                                               \tag{LB6}
\]

For any marked plane point \(z\in S\cap\Pi\), restrict LB5 to
positive even currents on any one spanning tree and zero currents
elsewhere. This gives

\[
 A_p(S)\ge W_S(z,z)\ge\sinh(\beta_c)^{2\ell}.              \tag{LB7}
\]

It is not necessary to assume the false cyclic multiport comparison.
Bounding the bulk coefficients by their fixed supremum norms gives

\[
 A_{uv}(S)\le C n^2\tau(G)e^{2\beta_cg}
                     (\sinh\beta_c\cosh\beta_c)^\ell,
\quad
 L_{uv}(S)\le C_LR^{-2}n^2\tau(G)e^{2\beta_cg}r^\ell.
                                                               \tag{LB8}
\]

For a finite outer graph containing the full ambient collar of
\(S\), the number of edges crossing from \(S\) to its complement
is

\[
 b(S)=6n-2m=4\ell+6-2g.
\]

In one vacuum partition, retain arbitrary sourceless currents
internally and externally and arbitrary even currents on every
crossing edge. Also, retaining independent even currents on every
internal edge gives \(Z_G\ge\cosh(\beta_c)^m\). Consequently

\[
 \frac{Z_{H\setminus S}^2}{Z_H^2}
 \le\cosh(\beta_c)^{-2(m+b(S))}
 =\cosh(\beta_c)^{-2(5\ell+6-g)}.                         \tag{LB9}
\]

The crossing factor has not been counted twice: its exponent before
squaring is \(b(S)\), and the separate internal exponent is \(m\).
Combining LB1 and LB6–LB9 with the exact component probability
formula yields

\[
\begin{split}
 Q_{uv}(C=S)
 &\le CR^{-9/2}n^2\tau(G)e^{2\beta_cg}\cosh(\beta_c)^{2g}
                  [t(1-t^2)^4]^\ell,\\
 \mathbb E_{Q_p}[L_{uv}^q;C=S]
 &\le C_{q,L}R^{-2q-5/2}n^{2q}
       \tau(G)^q e^{2q\beta_cg}\cosh(\beta_c)^{2g}
                  [t^{2-q}(1-t^2)^4]^\ell.
\end{split}                                                \tag{LB10}
\]

The finite-to-infinite passage supporting this displayed original-law
bound is specified in Section 5; infinite normalizers are never
inserted into an exact finite-volume identity.

## 3. Branch count controls both cycle excess and embedding entropy

The degree sum and the maximum degree six give

\[
 2g-2=\sum_x(\deg_G(x)-2)\le4B(S),\qquad
                        g\le2B(S)+1.                       \tag{LB11}
\]

Also, selecting a spanning tree from \(m=\ell+g\) edges gives

\[
 \tau(G)\le {\ell+g\choose g}
 \le\exp\{\ell\zeta(g/\ell)\},\qquad
 \zeta(x)=(1+x)\log(1+x)-x\log x,\quad\zeta(0)=0.           \tag{LB12}
\]

Here \(\zeta\) is increasing. No cycle-expansion constant uniform
in an unrestricted excess is assumed.

To count vertex sets, choose an anchor in the nonzero support of
\(u_R\), at most \(C_uR^3\) choices, and choose any canonical
spanning tree of each induced graph. Root it at the anchor. Its
unrooted number of degree-at-least-three vertices is at most
\(B(S)\), because removing edges cannot increase degree.

Order the children by the six coordinate directions and encode the
rooted ordered tree by its preorder offspring sequence. This
sequence determines its ordered abstract shape. Nonroot vertices
have at most five children and the root at most six. The number
of vertices with at least two children is at most \(B+1\).
For a tree of maximum degree six, the number of leaves is at most
\(4B+2\). Hence the number of non-unary entries is at most
\(5B+3\), and we use the harmless larger bound \(5B+6\).

Given their positions, each non-unary entry has at most six possible
values \(0,2,3,4,5,6\). Invalid degree words may be counted.
For each abstract shape, assigning coordinate increments to its
edges has at most \((6/5)^6 5^\ell\) possibilities: root edges have
at most six choices, and every other edge has at most five after
excluding its parent direction. Repeated sites, extra induced
chords and invalid orderings may be counted. Dropping those
constraints only increases the bound. The tree's embedded vertex
set determines its induced graph, so extra chords require no
additional choice or \(n^{2g}\) factor. Thus

\[
 \#\{S:\ |S|-1=\ell,\ B(S)\le B,\ A_{uv}(S)>0\}
 \le C_uR^3 5^\ell
           \sum_{k\le5B+6}{\ell+1\choose k}6^k.             \tag{LB13}
\]

This overcount is over all space, not a bounded box.

If \(B\le\varepsilon\ell\), \(0<\varepsilon<1/12\), and
\(\ell\ge6/\varepsilon\), then
\(g\le3\varepsilon\ell\) and \(5B+6\le6\varepsilon n\).
The standard binomial entropy bound gives

\[
 \sum_{k\le6\varepsilon n}{n\choose k}6^k
 \le e^{n\eta(6\varepsilon)},\qquad
 \eta(x)=-x\log x-(1-x)\log(1-x)+x\log6.                   \tag{LB14}
\]

In particular the cost per edge goes to one as the allowed branch
density tends to zero. Finite excess alone cannot replace this
assumption: all trees already have excess zero and may have a
positive branch density.

## 4. One fixed positive density threshold and count entropy

Set

\[
 q_*=101/100,\quad b_*=13/50,\quad
 \lambda_*=5b_*^{2-q_*}(1-b_*^2)^4<1.                  \tag{LB15}
\]

The strict inequality and its uniform applicability to
\(\lambda_q(t)=5t^{2-q}(1-t^2)^4\), \(1\le q\le q_*\), are
the exact IP15–IP16 input. Define

\[
 \Omega(\varepsilon)=\eta(6\varepsilon)
       +q_*\zeta(3\varepsilon)
       +3\varepsilon[2q_*b_*+2\log\cosh b_*].             \tag{LB16}
\]

Choose once and for all

\[
 0<\varepsilon_*<1/12,
 \qquad \Theta=\lambda_*e^{\Omega(\varepsilon_*)}<1.        \tag{LB17}
\]

Such a fixed positive number exists because
\(\Omega(\varepsilon)\to0\). This is an explicit scalar criterion;
no additional finite-graph fixture or numerical critical-temperature
estimate is needed. It is independent of \(R\), of the fixed patch
factor \(L\), and of the profile-dependent constants in LB1.

For \(R\) sufficiently large that \(4R\ge6/\varepsilon_*\),
combine LB10–LB17. The spanning-tree entropy contributes
\(e^{q_*\ell\zeta(3\varepsilon_*)}\), and the remaining excess
factor contributes at most
\(e^{3\varepsilon_*\ell(2q_*b_*+2\log\cosh b_*)}\).
Consequently

\[
 \mathbb E_{Q_p}[L_{uv}^q;\mathcal A_{R,\varepsilon_*}]
 \le C_{q,L}R^{1/2-2q}
            \sum_{\ell\ge4R}(\ell+1)^{2q}\Theta^\ell
 \le C_{q,L}R^{1/2}\Theta^{4R}.                            \tag{LB18}
\]

The harmless factor \(e^{\eta(6\varepsilon_*)}\) from \(n=\ell+1\)
is included in the constant. The last inequality follows by writing
\(\ell=4R+j\) and summing the polynomially weighted geometric
series. This proves LB4. Since
\(x\log_+x\le x^{q_*}/(q_*-1)\),

\[
 \mathbb E_{Q_p}[L_{uv}\log_+L_{uv};\mathcal A_{R,\varepsilon_*}]
                         \longrightarrow0.                \tag{LB19}
\]

Let \(M\) be the queried contact count and \(q_k=Q_p(M=k)\).
Define the two bulk subdensities with respect to this same original
reference count law by

\[
 l_{\rm low}(k)=Q_{uv}(M=k,\mathcal A_{R,\varepsilon_*})/q_k,
 \qquad
 l_{\rm rest}(k)=Q_{uv}(M=k,\mathcal A_{R,\varepsilon_*}^{c})/q_k,

 l_{\rm count}=l_{\rm low}+l_{\rm rest},\qquad k\ge1.       \tag{LB20}
\]

Zero denominators use the inherited absolute-continuity convention.
Conditional Jensen for \(L_{uv}1_{\mathcal A}\), and the same
\(\phi(x)=x\log_+x\) inequality as C14–C16, give

\[
 H_{\rm low,count}\le
  \mathbb E_{Q_p}[\phi(L_{uv});\mathcal A]\to0,
 \quad H_{\rm rest,count}\le H_{\rm count}
 \le H_{\rm rest,count}+H_{\rm low,count}+\log2.             \tag{LB21}
\]

Thus along a selected branch with \(\delta_R\to0\), the required
condition \(H_{\rm count}=o(\log(1/\delta_R))\) is equivalent
to the same condition for the remaining subdensity. Under the
inherited almost-sure finiteness of the critical source components,
the remaining supports with nonzero bulk weight have \(B(S)>\varepsilon_*
(|S|-1)\). This is an actual count-entropy reduction, but the
entropy of those remaining records is still unproved.

There is also a useful unconditional probability consequence.
Let E_low denote the event B(C)<=epsilon_*(|C|-1), without imposing
contact with a finite patch. The q=1 case of LB18 is exactly a
bound on Q_uv(E_low, M>0), because L_uv is the unrenormalized bulk
subdensity. The inherited uniform localization estimate in
[HE Section 2](horizon-entropy-clearing-criterion.md) gives
Q_uv(M=0)<=C/L for every fixed integer L>=8. Hence

\[
 Q_{uv}(E_{\rm low})
 \le C_LR^{1/2}\Theta^{4R}+C/L,\qquad
 \lim_{R\to\infty}Q_{uv}(E_{\rm low})=0.
 \tag{LB21a}
\]

For the second assertion first take the selected-radius limsup at
each fixed L, then let L tend to infinity. The event on the left
does not depend on L; no choice L(R) is made. Complete original
components are almost surely finite, as before. Thus the high
branch-density remainder carries asymptotically full original bulk
mass even without a vanishing-defect assumption. This gives a
specific typical-geometry lower bound; it does not control that
remainder's count likelihood relative to the original plane law,
or establish a positive fourth-defect amplitude.

## 5. Outer volumes and fixed-source normalization

In each finite original graph \(H\), begin with the exact formulas

\[
 Q_{uv,H}(C=S)=\frac{A_{uv}(S)}{C_{uv,H}}
                  \frac{Z_{H\setminus S}^2}{Z_H^2},\quad
 Q_{p,H}(C=S)=\frac{A_p(S)}{V_{p,H}}
                  \frac{Z_{H\setminus S}^2}{Z_H^2}.          \tag{LB22}
\]

Keep \(R,L,S\) fixed and exhaust by genuine free outer boxes.
Eventually these boxes contain the full collar of \(S\), where
LB9 applies. The finite covariances converge to the original
\(C_{uv},V_p\); the exact closed component records have their
inherited fixed-source limits. This first proves LB8 and LB10 for
each fixed atom in the original infinite law, with LB1 applied only
after the fixed-source limit. Then take the nonnegative countable
sum over all finite supports, using LB13, and finally let \(R\)
grow. No volume-uniform full-collar assertion for arbitrary
boundary-touching supports is made. No unproved UI interchanges a
volume limit with the unbounded-length support family. All constants
may depend on the fixed profiles and on fixed \(L\); \(L\) is not
allowed to grow silently with \(R\).

## 6. Why the same proof does not sum all induced trees

The preceding small-density criterion is not merely an invitation
to enumerate progressively more tree shapes. The unrestricted
version of this particular upper-majorant method has an exact
failure boundary.

On a tree the exact activity is \(W_0t^{-d_T(a,b)}\), where
\(W_0=\sinh(\beta_c)^{2\ell}\). Keep the sharper marked-pair
distance instead of replacing it by \(\ell\). For \(q\ge1\),
the finite-sum convexity bound is

\[
 \left(\sum_{a,b}u_av_bt^{-d_T(a,b)}\right)^q
 \le n^{2(q-1)}\|u\|_\infty^q\|v\|_\infty^q
                  \sum_{a,b}t^{-q d_T(a,b)}.              \tag{LB23}
\]

One may retain the original endpoint support restrictions in the
last sum, and then drop them for the upper majorant described next.
The prefactor is polynomial in \(n\). The unchanged diagonal
plane lower bound and full-collar bound give the per-edge weight

\[
                    z=t^2(1-t^2)^4.                       \tag{LB24}
\]

Root at one marked bulk endpoint. Replace the actual induced
lattice trees by abstract coordinate-slot trees: each nonroot
vertex has the five slots other than its parent direction. Distinct
children occupy distinct slots. Their coordinate images are allowed
to collide with earlier vertices or to create additional nearest-
neighbor chords. Thus injectivity, self-avoidance and the induced-
tree condition have all been relaxed. Dropping the endpoint's
spatial block restriction and the plane-contact restriction is a
further explicit enlargement. This defines a positive upper
majorant; it is not the actual embedded-tree count.

For a side branch, including its first edge, let \(T(z)\) be the
nonnegative generating series. Independently occupying each of its
five forward slots gives exactly

\[
                         T=z(1+T)^5.                       \tag{LB25}
\]

The series is the smallest nonnegative solution, obtained by
iteration from zero. Writing \(s=T/(1+T)\), its inverse relation
is \(z=s(1-s)^4\), increasing for \(0\le s\le1/5\).
For the weight LB24, if \(t^2\le1/5\), the smallest solution is

\[
                         T=\frac{t^2}{1-t^2}.              \tag{LB26}
\]

The actual critical bound \(t<13/50\) puts it strictly in this
range, so the side-branch series itself is finite. This is not a
failure caused by choosing a divergent side-branch solution.

For a marked source backbone of length \(j\ge1\), there are at
most six initial directions and five subsequent directions. Its
internal vertices have four side-branch slots each, and its two
endpoints have five each, giving \(4j+6\) slots in total. After
also dropping the polynomial factor in LB23, the relaxed marked-
pair sum contains the geometric series with exact term

\[
 \frac65(1+T)^6
       \left[5z\,t^{-q}(1+T)^4\right]^j.
\]

The original source separation only imposes \(j\ge4R\), and
does not repair convergence of this series. Its per-backbone-edge
factor is exactly

\[
 \boxed{\ \mu_q=5z\,t^{-q}(1+T)^4=5t^{2-q}.\ }            \tag{LB27}
\]

Thus summing arbitrary side branches cancels the entire
\((1-t^2)^4\) collar gain that made the path series summable.
Restoring the nonnegative polynomial factor \(n^{2(q-1)}\) from
LB23 cannot cure divergence of the already divergent base series.

The standard high-temperature path bound gives
\(t_c\ge1/5\): a source-to-source high-temperature expansion
can be bounded by self-avoiding paths, hence by at most
\(6\cdot5^{j-1}\) nonbacktracking paths of length \(j\).
In a finite high-temperature graph expansion, every edge set with
boundary \(\{x,y\}\) contains a self-avoiding path from x to y.
Deleting that path leaves an even edge set disjoint from its edges.
For each prescribed path, the latter positive sum is at most the
full even partition sum. Dividing therefore gives
\(G_H(x,y)\le\sum_{\gamma:x\to y}t^{|\gamma|}\), including
the usual value one at equal sites. It follows that
\(\sum_yG_H(0,y)\le1+6t/(1-5t)\) when \(5t<1\),
uniformly in the free outer graph. Free exhaustion preserves that
bound. Applied at
\(\beta_c\), a hypothetical \(5t_c<1\) would contradict the
inherited divergence of the actual critical susceptibility
(also implied by its divergent critical bubble). Equivalently,
the same high-temperature criterion locates the ferromagnetic
critical point at or above \(\operatorname{arctanh}(1/5)\).
This argument specifies the critical-susceptibility interface;
it does not identify susceptibility on the relaxed slot tree with
the actual cubic susceptibility.

It follows that \(\mu_1\ge1\), and \(\mu_q>1\) for every
\(q>1\) in the range considered here. Hence this unrestricted
slot-tree upper majorant is infinite even before its polynomial
convexity cost is restored. This disproves the proposed extension
of **this summation proof**, not an actual induced-tree moment or
entropy estimate. Excluded self-intersections, excluded chords,
additional plane contacts, sharper exterior partition gains or a
direct averaging identity could change the real sum. None is
controlled by the present majorant.

## 7. Route reassessment and reading scope

The new positive result removes a fixed low-branch-density class,
including cyclic records, from the count-entropy target. It does
not produce a positive original-scale quartic defect or a positive
macroscopic nonlinear excess. The exact cancellation LB27 identifies
why repeatedly adding arbitrary tree decorations within this
method will not close the original target. Further work needs an
estimate that retains actual geometry, plane contact, exterior
interactions, or an averaged identity on the branching-dense
remainder; merely listing more finite topologies is insufficient.

Directly read inputs:

- [Induced-path proof](induced-path-likelihood-budget.md), full manuscript, SHA256
  `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac`.
  IP1–IP2 supply the original source normalizers and laws;
  IP15–IP16 supply \(\beta_c<13/50\) and the strict scalar gap.
  Its primary infrared source and exact certificate are inherited
  inputs; this note does not claim to have repeated their primary
  audit or rerun that certificate.
- [Contact-count proof](contact-count-entropy-reduction.md), C14–C16 and their
  surrounding definitions, SHA256
  `fda163cd35608b1210c6dc3707f2fad60a85316867756c636e55455fcbb4f500`.
  Its unchanged-reference submeasure argument is applied to the
  larger family in LB20–LB21.
- [Horizon proof](horizon-entropy-clearing-criterion.md), Section 2:
  the already adopted original uniform zero-contact bound C/L,
  used only in LB21a. Its full support-entropy premise is not used.
- The connected total-current color count was independently
  reconstructed in
  [connected-support-separator-obstruction.md](connected-support-separator-obstruction.md); a complete short
  derivation is also included before LB6.

No new numerical fixture is required for the present extension:
the activity, graph-count, continuity and generating-series
arguments are given above. The proof is written only inside Ising 3.3.1. No peer manuscript
was modified.
