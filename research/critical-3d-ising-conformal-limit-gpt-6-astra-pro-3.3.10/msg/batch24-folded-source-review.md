# Complete independent review of the surface source and folded predictor

**Unit:** Ising 3.3.10. **Date:** 2026-10-12 UTC.  
**Reviewer:** /root/fsp_independent_review.  
**Author of the reviewed candidate:** /root/native_review.  
**Verdict:** **PASS at the exact frozen identity below, within the stated scope.**

This reviewer did not form the candidate, supply any of its arguments before
the freeze, or edit its main manuscript. The task was received after the
complete mathematical candidate was frozen. This is one noncontributor
review. The author's eventual reception and the parent's integration are
not additional independent votes.

## 1. Exact object, reading method, and verdict boundary

The complete reviewed object is
[work/folded-source-next.md](../work/folded-source-next.md):

- 39,819 UTF-8 bytes, 834 LF;
- Git blob 5e6b4856266dd421d66b29f9b7a74ce610a3eccd;
- SHA256 2daa724278932e9dc5255a13b952fc2e7aa849fb1f70298625c662dc59d4a38b.

The identity was checked before reading and again after the proof audit,
at 2026-10-12 15:39:04 UTC. It was unchanged. All twelve sections and all
unnumbered material were read in four contiguous ranges, LF1--210,
211--440, 441--680, and 681--834. This was not a selected-equation check.
Every directly used main manuscript listed in Section 14 was then read
in full. The reviewer reconstructed the new calculations and checked
the invoked interfaces at their actual sources; their existing status
strings or other reviewers' verdicts were not used as proof evidence.

No correction to the frozen mathematics is requested. The accepted scope is:

| Part | Accepted conclusion |
|---|---|
| FSP1--17 | The actual single-HT-law source representative, surface OS source cost, original annular kernel minorization, and the fixed-data free-state passage, at their legal geometries. |
| FSP18--22 | Precisely scoped adoption of the actual q/t product and source-cluster exterior, the site-plane isometry, and the displayed likelihood/projection identities. |
| FSP23--31 | The finite folded experiment with the actual membership marginal, its bounded-loss error, the actual signed inverse-pair-Gram bound, and the residual accounting. |
| FSP32 | The stated conditional Holder implication from a supplied density moment; the density hypothesis is not proved by this manuscript. |
| FSP33 | The still-unpaid SSH scale budget, retained as an additional condition and not accepted as a theorem. |

In particular this PASS does not assert a polynomial stress-source fee,
the critical \(L^{-6}\) squared source budget, a full-plane approximation
uniform in the original mesh, a positive normalized plane response, or
any solution or strict refutation of the complete original problem.

## 2. Geometry and every stated surface count

With the plaquette center half-integral in the first two coordinates and
integral in the third, \(D_L\) has side counts \(2L,2L,2L+1\).
The vertex count and the three directional edge counts are respectively
\[
 |D_L|=(2L)^2(2L+1)=8L^3+4L^2,
 \qquad
 (2L-1)2L(2L+1),\ (2L-1)2L(2L+1),\ (2L)^3.
\]
Their edge sum is \(24L^3-4L\). Requiring the entire exterior collar
\(D_{L+1}\subset\Lambda\) makes the vertices incident to outer edges
exactly the ordinary boundary \(\Sigma_L\). The interior is \(D_{L-1}\).
Subtracting the vertex and edge polynomials at \(L-1\) gives
\[
 n_L=24L^2-16L+4,\qquad
 b_L=72L^2-72L+20.
\]
Also
\[
 |\Sigma_L\cup(D_{L+1}\setminus D_L)|-1
 =|D_{L+1}|-|D_{L-1}|-1=48L^2+16L+15=t_L.
\]
At \(L=1\), the interior is empty, the box has 12 vertices and 20 edges,
and the exterior routing graph has 80 vertices and a 79-edge spanning
tree. Thus the polynomial formulas cover the smallest allowed box;
they have not implicitly used a nonempty interior.

The rectangular outer layer is connected in the nearest-neighbor graph.
Every boundary vertex has an outward neighbor in that layer. The
resulting graph using only outer edges is connected. Separately, the
graph of inner edges on \(\Sigma_L\) is connected: its faces connect
around the box surface, and at \(L=1\) it is the whole box.
Consequently both routing trees used later exist with precisely the
claimed numbers of edges.

The proof only requires \(D_L\), not its routing collar, to lie strictly
on the stress side of the reflection. The new spin representative is
supported on \(\Sigma_L\). A routing tree touching a plane or a source
site does not enlarge that support and does not add an edge to the model.
Every tree parity used below is specified to be zero away from the
appropriate inner boundary marks.

## 3. Partial spin summation retains both actual probability laws

The use of normalized uniform spin averages is consistent with SSH's
unnormalized HT vacuum partition: expanding every edge factor and
averaging all spins leaves exactly the edge subsets of even parity.
There is no remaining factor of two or \(\cosh\beta\) in the ratio
defining the physical probability.

No outer edge touches \(I_L\). Conditional on the boundary spin pattern
\(s\), averaging the inner and outer spin variables separately therefore
gives the two positive functions \({\sf B}_L(s)\) and
\({\sf C}_L^\Lambda(s)\). Their Walsh coefficients are respectively
\(Z_L^{\rm in}(a)\) and \(Z_L^{\rm out}(a)\), for even
\(a\subset\Sigma_L\). Parity at every averaged spin has to be even;
the only unaveraged parity lies on \(\Sigma_L\), and its cardinality
is even. This proves both expansions in FSP5.

It follows directly that
\[
 Z_0=\operatorname{av}_s{\sf B}_L(s){\sf C}_L^\Lambda(s),\qquad
 p_{\Sigma_L}^\Lambda(s)
    ={2^{-n_L}{\sf B}_L(s){\sf C}_L^\Lambda(s)\over Z_0}.
\]
The HT marginal is instead
\(\pi_L(a)=Z_L^{\rm in}(a)Z_L^{\rm out}(a)/Z_0\).
These probabilities concern different variables. Neither is the
physical reflected membership law \(\rho\).

Writing \(N_h=\sum_a h(a)Z_L^{\rm in}(a)s_a\), the conditional
interior density relative to its normalized uniform average is
\(W_{\rm in}/{\sf B}_L(s)\). Hence
\[
 E_\mu\!\left({N_h\over W_{\rm in}}
       \,\middle|\,\sigma_{\Sigma_L},\sigma_{O_L}\right)
      ={N_h\over{\sf B}_L(s)}={\cal S}_{L,h}.
\]
This is an exact conditional expectation of the original SSH13
representative. It proves FSP8 for every external parity source and,
by complex linearity with its original scalar centering, for the
actual source family. It is not a replacement of the source
probability or a positive-field interpretation of a charged partition.
Pointwise positivity of \({\sf B}_L\) makes the representative a bounded
local spin function, equivalently a finite Walsh polynomial.

## 4. Exterior parity transport and the surface cancellation

On a finite tree, every even vertex set is the boundary of a unique
edge subset: rooting the tree and testing the parity below each edge
gives the subset explicitly. For the exterior tree this realizes each
even \(a\subset\Sigma_L\) with at most \(t_L\) edges. The map
\(\eta\mapsto\eta\triangle\gamma_a\) is a bijection between the two
outer parity sectors. Since \(0<\tau<1\),
\[
 \tau^{|\eta\triangle\gamma_a|}
   \ge\tau^{|\gamma_a|}\tau^{|\eta|}
   \ge\tau^{t_L}\tau^{|\eta|}.
\]
This proves \(Z_L^{\rm out}(a)\ge
\tau^{t_L}Z_L^{\rm out}(\varnothing)\), including the vacuum case.
Only edges of the original outer graph occur. Possible other physical
source sites on the tree acquire no unwanted odd parity.

For fixed interior spins, replacing \(s\) by the all-plus boundary
can change only the \(b_L\) inner edges touching \(\Sigma_L\).
Each changed factor ratio is bounded below by
\((1-\tau)/(1+\tau)=e^{-2\beta}\). Averaging the same interior spins
proves \({\sf B}_L(s)\ge e^{-2\beta b_L}{\sf B}_L(+)\).
This cost counts boundary-touching edges, not all inner edges.

The decisive \(L^2\) calculation can be written in one line after
Cauchy--Schwarz over the parity index:
\[
 \begin{split}
 \|{\cal S}_{L,h}\|_{L^2(\mu_\Lambda)}^2
 &\le\|h\|_{\pi_L}^2
       \left(\sum_a{Z_L^{\rm in}(a)\over Z_L^{\rm out}(a)}\right)
       \operatorname{av}_s{{\sf C}_L^\Lambda(s)\over{\sf B}_L(s)}\\
 &\le\|h\|_{\pi_L}^2
       \left(\tau^{-t_L}{{\sf B}_L(+)\over
                        Z_L^{\rm out}(\varnothing)}\right)
       \left(e^{2\beta b_L}{Z_L^{\rm out}(\varnothing)\over
                        {\sf B}_L(+)}\right).
 \end{split}
\]
In the first inequality the Cauchy--Schwarz weight is exactly
\(Z_L^{\rm in}(a)Z_L^{\rm out}(a)\); its sum contributes
\(Z_0\|h\|_{\pi_L}^2\), which cancels the physical \(Z_0\).
The remaining two positive partitions cancel in the second line.
Thus FSP12 has the claimed constant, with no inverse minimum atom
and no omitted reciprocal exterior partition.

Finally \(b_L\le72L^2\) and \(t_L\le79L^2\) for every integer \(L\ge1\).
The displayed simpler bound
\(\exp([144\beta+79|\log\tau|]L^2)\) is therefore valid.
No useful small-\(\beta\) or large-\(L\) approximation is being made.

## 5. The original OS norm, its null space, and site/bond scope

For the linear-in-the-second-entry convention of SSH, FSP8 gives
\[
 \langle h,J_{\alpha,L}\rangle_{\pi_L}
   =\mu_\Lambda[\overline{{\cal S}_{L,h}}A_\alpha]
   =(\theta{\cal S}_{L,h},A_\alpha)_\theta .
\]
Both entries of the last OS pairing are legal source-side local
functions. Reflection positivity supplies Cauchy--Schwarz there.
Ordinary Cauchy--Schwarz and reflection invariance further give
\[
 0\le\|\theta{\cal S}_{L,h}\|_\theta^2
     =\mu_\Lambda[\overline{{\cal S}_{L,h}}\,
                          \theta{\cal S}_{L,h}]
     \le\|{\cal S}_{L,h}\|_{L^2(\mu_\Lambda)}^2.
\]
Taking the full finite \(L^2(\pi_L)\) dual supremum establishes the
unprojected bound \(\|J_{\alpha,L}\|^2\le{\cal C}_L\alpha^*M\alpha\).
The shear-character projection is orthogonal under the unchanged,
tangentially invariant \(\pi_L\), so it can only decrease that norm.

The full unprojected inequality proves that an actual OS-null source
has zero boundary-source image. Thus the quotient map is well-defined
before a pseudoinverse is written. Its operator norm on the actual
source quotient is SSH17's generalized Rayleigh quotient and its
Moore--Penrose formula. A redundant generating family, a small
positive Gram eigenvalue, a zero source space, or a zero Gram creates
no additional denominator or unproved range assertion.

This argument works for both legal coordinate site and bond
reflections. The tree need not be equivariant, because only its
uniform scalar estimate is used. The group projection itself is
the original SSH projection; it has not acted on or enlarged the
original source span. No ordinary variance or Gaussian pair Gram
has replaced the OS Gram \(M\).

## 6. The actual annular kernel and its surface minorization

For \(L'>L\), the integer-radius condition puts the whole exterior
tree in \(E_{L'}\setminus E_L\). Toggle \(a\triangle a'\) on the
inner boundary tree and on that exterior tree, separately.
The two edge sets are disjoint. The resulting inequalities are
\[
 Z_L^{\rm in}(a)\ge\tau^{n_L-1}Z_L^{\rm in}(a'),\qquad
 {\cal Z}_{E_{L'}\setminus E_L}(a\triangle b)
   \ge\tau^{t_L}{\cal Z}_{E_{L'}\setminus E_L}(a'\triangle b).
\]
The prescribed outer parity \(b\) remains unchanged, including when
the exterior routing tree meets \(\Sigma_{L'}\).
Consequently every row of the original \(K\) obeys
\(K(b,a)\ge\tau^{n_L-1+t_L}K(b,a')\).
There are \(2^{n_L-1}\) possible even inner parities. Summing over
\(a'\) yields
\[
 K(b,a)\ge 2^{-(n_L-1)}\tau^{n_L-1+t_L}
 =2^{-(24L^2-16L+3)}\tau^{72L^2+18}.
\]
The exponent \(72L^2+18\) and the absence of an annular-width cost
are correct. The identical two toggles on a single vacuum box
prove the same minimum-atom bound for \(\pi_L\).

The joint law and its two marginals remain
\(\pi_{L,L'}(a,b)=\pi_{L'}(b)K(b,a)\).
The unchanged disjoint edge-partition identity sends \(u\) outward
by \(K\) and \(J\) inward by its adjoint weighted with these two
actual marginals. In particular the adjoint is not a counting-measure
transpose and not a new conditional kernel.

Writing \(\varepsilon=\varepsilon_L^{\rm surf}\), the pointwise bound
also gives \(K(b,a)\ge\varepsilon\pi_L(a)\), since \(\pi_L(a)\le1\).
Subtracting that constant-row kernel leaves, after division by
\(1-\varepsilon\), a Markov kernel with the same input marginal.
Jensen therefore bounds its \(L^2\) norm by one. Every function in
the nontrivial shear character has mean zero, so
\(\eta\le1-\varepsilon\), as asserted, not merely a square-root
bound. Equivariance gives the same restricted norm for \(K^*\).
This proves the source-matrix and quotient inequalities in FSP16.

Along dyadic radii, every annulus appears once in the amplitude
product, and hence twice only after squaring the amplitude.
The compensation inequality for \(\mathfrak c_{L_0}\) is retained.
Zero character spaces and \(\eta=0\) require no division.
Since the explicit \(\varepsilon_{2^jL_0}^{\rm surf}\) are summable,
the product of the guaranteed upper envelopes has a positive limit.
This observation concerns the elementary bound, not the actual
decay or nondecay of the critical \(\eta\)'s.

## 7. Free-state passage and reconstruction of the quotient

Fix the source coefficients, their finite support, \(x\), and \(L\)
before sending the symmetric free outer box to infinity.
For fixed \(h\), \({\cal S}_{L,h}\) is independent of that box.
FSP8 with \(h=\mathbf1_a\) identifies both
\(\pi_L^\Lambda(a)\) and its unnormalized physical source moment
as expectations of fixed bounded local spin functions.
Their limits therefore exist in the prescribed state.

The uniform surface minimum-atom bound gives a strictly positive
limit for every allowed \(a\). The finite ratios defining \(J\)
pass after these moments. At fixed \(h\), both sides of FSP12
converge; taking the finite-dimensional dual in the resulting
state proves FSP13 there again. The deterministic finite \(K\)
and \(u_L\) do not vary with the outer box, so their identities
and weighted marginals pass at the same fixed data.

Only then is the resulting original-state finite Gram formed and
its null quotient taken. The argument never needs continuity of
a pseudoinverse through changing ranks. Finally the real mesh may
vary, and the original physical radius limit remains subsequent.
Uniformity of the finite estimates does not by itself authorize
a simultaneous outer-volume/mesh/full-observation limit.
The candidate explicitly retains this order.

## 8. The completed folded law and the site-plane isometry

The q/t product used in FSP18 is exactly the actual physical
reflection law proved in FE and FSC, on one common full-\(\rho\)
set of domains. The q graph has coefficient \(2\beta_c\) on
its upper edges and no plane edge. The t graph has coefficient
\(2\beta_c\) on upper and upper-to-plane edges, while its
plane-to-plane coefficient is \(\beta_c\) once.
These are not two independent original physical replicas.

The direct sources supply both uniqueness statements and the
identification of the actual conditional kernels. Their proof
first estimates finite remote shell fields and averages over the
actual domain law, then uses the original critical plus
magnetization. It does not assert uniqueness at doubled coupling
on every deterministic site graph. FSC's separate FK argument
uses a decreasing wired coupling and the vanishing plus means
to prove no infinite FK component; it then identifies the free
and wired laws and passes complete finite component coloring.
This does not imply finiteness of site-induced components.

DS's canonical free kernels on all deterministic domains and
DPL's converse physical reconstruction have been read in full.
The latter retains the tilted exterior sign marginal after
membership resampling and establishes all physical singleton
DLR equations, including plane sites. Thus its membership
uniqueness is correctly credited. Neither result changes the
actual marginal \(\rho^{[R]}\) to a finite-box membership prior
or supplies a quantitative mixing rate.

For the original physical site plane, IF's signed-background
comparison is uniform in the full plane pattern and remote
boundary patterns for every fixed finite target. Its bound
tends to zero by original critical plus-magnetization continuity.
The conditional product is obtained by replacing finite
half-box kernels before averaging remote boundary spins; it
does not interchange a conditional tail sigma field.
It therefore gives, for the original source-side OS space,
\[
 (A,B)_\theta
   =\langle E(A\mid\sigma_P),E(B\mid\sigma_P)\rangle_{L^2(\pi_P)}.
\]
The adjoint of the source map sends \(h\) to the projection
of \([\theta{\cal S}_{L,h}]_\theta\) onto the actual \(V\).
Reflection fixes the plane and identifies the two conditional
means of \({\cal S}_{L,h}\) and \(\theta{\cal S}_{L,h}\).
Taking this adjoint norm proves FSP19 with precisely
\(P_{{\sf m}V}{\sf m}{\cal S}_{L,h}\).

This isometry is asserted only for a site plane. It is not used
in the bond-reflection proof of the surface estimate and does
not identify arbitrary ordinary bulk norms with OS norms.
Nor does FSP27 subsequently assert a bound on every boundary
representative in FSP19: its stated target is the NP q quadratic.
The two exact interfaces retain their different observables.

## 9. The NP predictor and the source-cluster exterior

For finite real upper sources, \(F=2Q_UQ_V\) is literally
\((U-\theta U)(V-\theta V)/2\). Conditional q/t independence
therefore gives \(E(F\mid D,\sigma_P)=f(D)\).
The tower property proves the centered predictor and covariance
identities in FSP20. The channel \(TW=\nu_D^t(W)\) is conditional
expectation in the actual joint law, so Jensen proves its
contraction and identifies its adjoint without introducing
independent replicas.

For the nonzero nonnegative repeated source, \(z_w=E Q_w^2>0\);
positivity follows from finite energy of the original finite spin
marginal. The FCS ordered mark law has denominator \(z_w\),
mark kernel
\[
 {w_xw_y\over2z_w}
       [G(x,y)-G(x,\theta y)],
\]
and the required activity for \(x=y\). The complete q component
law is \(W_C^2\mathbb B(E_C)/z_w\). In particular neither mark
coincidence nor source normalization may be reset.

The source-tilted plane law has density
\[
 \ell_w=E_\mu(Q_w^2/z_w\mid\sigma_P)
       =E_\rho(A_w/z_w\mid\sigma_P).
\]
The complete-component conditional exterior from FCS, integrated
against its actual source law, proves
\(\pi_P^w=\sum_C\pi_w(C)\nu_C^h|_P\).
Thus \(v=2z_w(\ell_w-1)\). Since \(Q_w^2\le\|w\|_1^2\),
this density is bounded at every fixed finite source.

FCS's crossing-edge calculation is essential here. For a q-active
exterior endpoint, either the aligned sign's Boltzmann factor
\(e^{2\beta}\) is multiplied by the closure factor \(e^{-4\beta}\),
or the opposed sign contributes \(e^{-2\beta}\) directly.
Both yield \(e^{-2\beta}\). For a t-active endpoint the factor
is one. Hence the exterior penalty rewrites as
\(e^{-H_C^{\rm bd}}\exp(\sum_yh_C(y)\sigma_y\sigma_{\theta y})\),
with \(h_C(y)=\beta\#\{x\in C:x\sim y\}\).
These positive reflection edges connect the two open halves.
Edges from \(C\) to the plane have zero paired physical exponent
and add no plane field. The original-plane product cannot be
applied to this modified exterior, and the candidate does not do so.

For each finite distinct plane-pair set, the actual covariance
vector of \(v\) is \(2z_w\delta g\). NP's true Gram floor
\(\Gamma_E\succeq(v_\beta^2/4)I\) makes its inverse legitimate.
The projection normal equations then give all three identities
in FSP22. In particular the residual is a nonnegative Hilbert
space remainder, not a proposed sign for an arbitrary kernel.
Empty pair sets use zero projection.

The relation \(\delta g=-E_{\pi_w}d+E_{\pi_w}c\) keeps both
the geometric deletion and the positive reflection-edge
compensation. The lost-connection coupling measures this total
response; its existence supplies no positive floor. Finally
\(2z_w=EU_w^2-E(U_w\theta U_w)\), whereas the linear OS norm is
the second term. FCS density moments therefore cannot silently
pay SSH's different, centered quadratic source Gram.

## 10. The finite experiment has the actual prior and a valid coupling

At fixed \(R,S,T\), sample complete \(D\) under its actual law,
and write \(d=D\cap H_R\). Couple the restriction of each
actual good-domain sign kernel to its finite free kernel,
using the same two deterministic extreme-field kernels as
FE/FSC. The actual restriction is a mixture over the finite
exterior-field patterns permitted by its DLR equation.
Each such field and the zero field lie between the two
extremes, so their discrepancy probability at a root is
bounded by the corresponding \(f^q_{R,x}\) or \(f^t_{R,z}\).

The two couplings can be independent conditional on complete
\(D\). Their free marginals depend only on \(d\). Consequently,
after hiding the rest of \(D\), those marginals are independent
conditional on \(d\) and the law of \(d\) is exactly
\(\rho^{[R]}\). This checks the whole joint experiment FSP23,
not merely two separate marginal approximations.
The finite conditional couplings can be selected measurably;
only finitely many inner membership and exterior-field
patterns occur. The exceptional complete-domain set is
integrated with zero \(\rho\)-mass.

Both experiments have exactly the same active membership on
their source support. Telescoping sign flips gives
\[
 E|F-F^R|\le\sum_{x\in S}\alpha_x(F)\,E_\rho f^q_{R,x},
 \qquad
 P(\sigma_T\ne r_T^R)\le\min(1,\sum_{z\in T}E_\rho f^t_{R,z}).
\]
The proved averaged shell bounds yield FSP25 with the
original physical \(m^+_{\Omega_{R-1}}\). No change from absent
to active is charged as a sign flip, and no plane edge is
included in the q shell field.

Every finite plane pattern has positive probability under
each finite t kernel, because plane sites are always present
and all couplings are finite. The denominator of FSP24 is
therefore positive after integrating the probability
\(\rho^{[R]}\). The Bayes function is bounded by \(B\);
its proof needs no uniform lower bound on that denominator.

## 11. Bayes risk, source costs, and all-real-mesh choices

For a function \(h\) bounded by \(B\), on equal observations
the difference of squared losses factors and is at most
\(4B|X-X'|\). On unequal observations each squared loss lies
in \([0,4B^2]\), so their difference is at most \(4B^2\).
This gives the displayed risk comparison for every such \(h\).
If \(p\) is the first Bayes estimate and \(a\) the second,
the first excess risk at \(a\) is \(\|p-a\|_2^2\).
Insert the second risk at \(a\) and \(p\); its minimizing
property makes the intervening difference nonpositive.
The two remaining risk comparisons give exactly the constants
\(8B\) and \(8B^2\) in FSP26.

In the application the observations have the same finite
alphabet and both posterior versions can be bounded by \(B\).
Centering \(p-a\) in the original marginal is an \(L^2\)
contraction. This proves FSP27 with the correct centering
of \(\widehat v_{R,T}\) under \(\pi_P\), not its comparison law.

For \(F=2Q_UQ_V\), isolate the \(x\)-coordinate in the two
linear sums. Its square term \(2w_x\widetilde w_xq_x^2\)
does not change under a sign flip. The remaining difference
is \(4(w_x\widetilde Q_{\ne x}+\widetilde w_x Q_{\ne x})\).
Taking absolute values and summing over \(x\) yields FSP28
and \(\sum_x\alpha_x(F)\le8W\widetilde W=4B\), including
arbitrary signed coefficients.

The source coefficients at the proposed fixed \(c,\Delta\)
give \(W,\widetilde W=O(a^{-\Delta})\) by elementary compact
support counting. Thus \(B=O(a^{-2\Delta})\).
The first term of FSP27 is bounded by \(32B^2M(r)\).
The second is at most \(8B^2|T_a|M(r)\).
For \(|T_a|=O(a^{-2})\) and \(0<a\le1\), both are bounded by
\(C a^{-(4\Delta+2)}M(r)\). All roots must satisfy the
stated contained-cube condition for the plus-domain
comparison; the manuscript explicitly imposes it.

The only critical input used for the final choice is
\(M(r)\downarrow0\). For each real small \(a\), one may,
for example, choose the least integer satisfying
\(M(r)\le\epsilon(a)a^{4\Delta+2}\), then choose an integer
outer radius containing every required centered cube.
This establishes the claimed all-real-mesh diagonal choice
without a decay exponent or a fixed polynomial radius.
It is not a proof that the auxiliary radius can be
proportional to the original physical source radius.
If \(B=0\), every target is zero; empty supports or observations
cause no division.

## 12. The exact signed inverse metric and the two unpaid remainders

For pair endpoints in \(T\), the tower property gives
\(r_e=\operatorname{Cov}_{\pi_P}(v_T,\sigma_e)\).
Thus \(r-\widehat r\) is the covariance vector of
\(v_T-\widehat v_{R,T}\). The original normal equations,
followed by contraction of orthogonal projection, give
\[
 (r-\widehat r)^T\Gamma_E^{-1}(r-\widehat r)
   =\|\Pi_E(v_T-\widehat v_{R,T})\|_2^2
   \le{\cal E}_{R,F,T}.
\]
The second inequality in FSP30 is the reverse triangle
inequality for the same projected vectors.
No entrywise majorant is passed through an inverse matrix.
NP's positive derivative metric \(H_E\) is stronger and
different; the candidate correctly does not infer a bound
in \(H_E^{-1}\) from this argument.

Because \(v_T=E(v\mid\sigma_T)\), the full-plane tail is
orthogonal to every function of \(\sigma_T\), including both
the comparison posterior and the pair span. Pythagoras
therefore gives
\[
 \|v-\widehat v_{R,T}\|_2^2
    =\delta_T^2+\|v_T-\widehat v_{R,T}\|_2^2.
\]
Also \(\Pi_E(v-v_T)=0\), so
\[
 \|v-\Pi_Ev\|_2^2
   =\delta_T^2+\|(I-\Pi_E)v_T\|_2^2.
\]
Applying the triangle inequality to the last term with
\(\widehat v_{R,T}\) gives precisely FSP31.
The finite posterior is generally an even function of spin
degree above two. Neither its nonquadratic remainder nor
the full-plane tail receives a new bound here.
The fixed-source martingale convergence of \(\delta_T\)
under exhaustive \(T\) is not a uniform physical-patch
approximation theorem as \(a\) tends to zero.

If the separate source density premise in FSP32 is supplied,
Holder gives
\[
 E_{\rho_w}X=E_\rho(L_wX)
   \le D_p(E_\rho X^{p/(p-1)})^{1-1/p}
   \le D_p(E_\rho X)^{1-1/p}.
\]
This requires \(p>1\) and \(0\le X\le1\).
FCS33 obtains such uniform moments only under its named
additional scale hypotheses. The present conditional use
neither imports a magnetization rate nor gives a lower
chi-square contrast or an OS source-quotient bound.

## 13. Original-target implications, limits, and requested changes

The surface estimate and minorization are valid finite-geometry
improvements at the original coupling; their critical-state
versions have the proper fixed-data limit. They supply no
rate capable of paying FSP33. With \(L_m\asymp R/a\), its
\(L_m^{-6}\) squared budget is still the unpaid input needed
to sum \(O(L_m^3)\) projected raw plaquette insertions.
The off-diagonal physical factor two is retained.
Each annulus must still be counted once in amplitude.

The folded predictor comparison pays a different, finite
approximation. It neither bounds all source representatives
in the OS quotient nor eliminates the observation and
nonquadratic errors in FSP31. The source-cluster exterior
preserves its actual compensation, so fixed-root FK
finiteness, membership uniqueness, and source-weighted
macroscopic diameter alone do not supply the missing
positive response.

The complete original task still requires the existential
fixed pure-power normalization, full real-mesh law and all
Schwartz mixed moments, non-Gaussianity, scalar OS axioms
including clustering, smooth separated kernels, exact
two-point normalization, and every permitted finite-image
Mobius transformation including SCT. No part of this
review enlarges the candidate's claims into that conjunction.

**Requested changes:** none for the exact frozen candidate.
There was no intermediate REQUEST CHANGES version and no
unrevised error hidden behind the final PASS. A later change
of mathematical content requires another complete read.
Any status-only author reception must preserve the reviewed
identity as the mathematical freeze and must describe this
one review accurately. The actual reception has not been
performed by this reviewer or presumed to have happened.

## 14. Exact direct-source ledger and actual reading depth

The following nine operative main manuscripts, totaling 3,760 LF,
were actually read in their entirety during this review, including
their unnumbered proofs and scope/provenance sections.
The two owned texts were read from complete local bytes and
their unchanged blobs were independently retrieved at fixed
commit 00814c60580fdac332a0b2c98de19b45b03b2a58.
The seven peer texts were fetched in full at fixed commit
8897389c4e1ba1f33a049bcbfcd231d00ff4c590, retained in the tool
session, and displayed in complete contiguous ranges.
Each full UTF-8 byte count and LF count was checked.

| Direct source | Fixed Git blob | Actual complete reading |
|---|---|---|
| [SSH](../work/stress-source-halforder.md) | baa39de25f3744345264b9d2fd27a209966f128d | 33,309 bytes / 765 LF; actual quadratic OS Gram, parity source, representative, character, original annular adjoint, cap budget and fixed-data limit. |
| [NP](../work/plane-nonlocal-response.md) | 64bcc43bd398df5147c082b02137f5be4c543b68 | 24,301 bytes / 608 LF; full conditional derivative proof, true pair Gram floor, signed inverse metric, Schur constraint and full predictor distinction. |
| Peer [CC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac | 32,822 bytes / 475 LF; single physical fold, domain partition proof, FKG, source and response normalization, finite/infinite scope. |
| Peer [FE](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-boundary-exhaustion.md) | 472d046e9bea742c81ca75decdf775766e6328f4 | 29,642 bytes / 381 LF; original physical antisymmetric shell, q uniqueness, conditional product, grand coupling and all growing-source costs. |
| Peer [FSC](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-sector-completion.md) | c5144a3e973a41a3ca59ea42ceac1e444940565d | 22,279 bytes / 232 LF; agreement shell, actual full product, both canonical FK laws, no-infinite-FK and complete coloring passages. |
| Peer [DS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-specification.md) | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 | 34,393 bytes / 451 LF; all-domain canonical kernels, insertion/normalization, consistency, actual DLR passage, cylinder modulus and exponential block cost. |
| Peer [IF](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md) | aa38b75deb4bfb22ef40f08631ab311bac009acb | 12,473 bytes / 159 LF; entire original-plane conditional-product proof, its fixed-target scope and explicit sufficiency gap. |
| Peer [DPL](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-physical-lift.md) | ec4e19d5d2bbce898edb353439e39aeea252e146 | 23,951 bytes / 267 LF; all-domain free insertion, tilted outside sign marginal, original singleton/plane/full DLR reconstruction and membership uniqueness. |
| Peer [FCS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-cluster-source-law.md) | b27882ccca618b9bbcddd89154c21323a71d9fd4 | 37,217 bytes / 422 LF; ordered and repeated source marks, complete q component, actual reflection-edge exterior, compensation, original coupling and conditional scale statements. |

The fixed source roots are
[00814c60](https://github.com/TheorySwampland/ising-model/tree/00814c60580fdac332a0b2c98de19b45b03b2a58/research)
and
[8897389c](https://github.com/TheorySwampland/ising-model/tree/8897389c4e1ba1f33a049bcbfcd231d00ff4c590/research).
The common sources in the latter have precisely the blobs claimed by
the candidate. No peer review file was substituted for its main proof.
Other units were given no hierarchical preference.

The external statements actually imported through FE/IF were checked
directly in the original papers:

- M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3),
  Theorem 1.2 and Corollaries 1.4--1.5. The returned primary
  text LF0--455 was read, including the model conventions,
  plus/free definitions, continuity statements and the
  nearest-neighbor three-dimensional applicability.
  The adopted consequence is vanishing critical plus
  magnetization, with no decay rate.
- J. Ding, J. Song and R. Sun,
  [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3),
  Theorem 1.1 on printed page 2. The returned text LF0--407
  was read, including the finite nonnegative coupling
  convention, arbitrary signed \(g\), nonnegative \(h\),
  and the comparison
  \(\langle\sigma_o\rangle_{g+h}
    -\langle\sigma_o\rangle_{g-h}
   \le\langle\sigma_o\rangle_h-\langle\sigma_o\rangle_{-h}\).
  The finite fields in IF satisfy these hypotheses; no
  high-temperature exponential rate is imported at criticality.

These were direct statement and applicability checks. Neither
external paper's complete proof was newly reviewed. The shown
opening proof material in DSS does not change that boundary.
The more distant CF/SF/CS/GT/PL/QR/GG, DR/PK/WC/BS/PO,
PD/IHR, independent-replica cluster sources, and classical
literature ancestors are not represented as a fresh recursive
audit. FSP32 retains its exact density premise, so none of
FCS's additional H2 or envelope results is silently adopted
unconditionally. Classical finite spin summation, parity toggles,
GKS/FKG, reflection positivity, attractive couplings and Bayes
risk minimization are not credited as new general methods.

The repository guide was read completely, 817 bytes / 30 LF,
blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a.
The unit's task, permissions, organization and review sections
in ENTRY LF1--68 were read, as was its complete original problem,
2,354 bytes / 18 LF, blob 30a1064c0386821a8a3653fa52eb0e8791b92a76.
AGENTS2.md was not read. No subagent was started.

Only this assigned review file was written. No main manuscript,
navigation, peer unit, rule file, remote GitHub resource or Forum
message was modified. No mathematical enumeration, simulation,
CAS computation or old checker was run; byte identities and
reading inventory were the only programmatic checks.
The conclusion rests on the full proof and source audit above.
