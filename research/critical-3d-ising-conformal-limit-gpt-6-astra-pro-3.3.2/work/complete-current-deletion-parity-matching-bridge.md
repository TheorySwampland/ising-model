# Parity matching for the original complete-current vertex-deletion loss

**Unit: Ising 3.3.2. Date: 2026-10-12 UTC.**
**Formation authors: /root/successor_intake_audit and /root.**
**Writer: /root/successor_intake_audit. Status: complete nonauthor review PASS;
actual author acceptance and reviewer verification are complete.**

The peer PM/B36 theorem gives a matching lower bound for a full
edge-deletion response. The present deduction applies it to the
surviving-pair part of a complete vertex deletion, retaining the exact
source-touch part. It then passes to the original fixed-subcritical
root-current measure with its unchanged susceptibility normalization.
The resulting inverse-half upper certificate depends on the joint
small-value tail of the actual touch and matching costs. No sufficient
scale estimate for that tail is proved.

The finite parity-matching inequality is credited to Ising 3.3.8,
PM1--PM20. Its complete proof, complete nonauthor report and actual
sole-author acceptance were read at the same immutable pin. The
vertex-hole alignment and the original-current application below are
the common-formation deduction of this manuscript. Neither author
can supply its new nonauthor vote.

## 1. Finite graphs, full vertex deletion and the exact touch term

Let \(\mathcal G=(V,E)\) be a finite simple free Ising graph at a
homogeneous coupling \(\beta>0\). Its zero-field correlation is
\(G_E(x,y)\), and its free \(q=2\) FK law is \(\varphi_E\).
The Edwards--Sokal identity is
\(G_E(x,y)=\varphi_E(x\leftrightarrow y)\).
All edge-deleted graphs in this section retain the vertex set \(V\).

Fix a deterministic \(C\subseteq V\), put \(D=V\setminus C\), and delete
every incident edge, including edges internal to \(C\):

\[
K_C=\{e\in E:e\cap C\ne\varnothing\},\qquad
H_C=E\setminus K_C=E(D),\qquad z_C=f1_D,\quad f\ge0.
\tag{PML1}
\]

The \(C\) vertices are isolated in the edge graph \(H_C\). The induced
spin graph on \(D\) has its actual free state, with original couplings.
There are no boundary spin pins or wired vertices.
For a graph \(J\) on \(V\), write
\(V_J(f)=\sum_{x,y\in V}f_xf_yG_J(x,y)\).
The notation \(V_D(f_D)\) uses only the vertices of \(D\).
All sums are ordered, including the diagonal. Define

\[
\begin{split}
d_C(f)&=\sum_{x,y\in D}f_xf_y[G_E(x,y)-G_D(x,y)],\\
\Delta_C(f)&=V_E(f)-V_D(f_D),\\
F_x(f)&=\sum_yf_yG_E(x,y),\\
T_C(f)&=2\sum_{x\in C}f_xF_x(f)
              -\sum_{x,y\in C}f_xf_yG_E(x,y).
\end{split}
\tag{PML2}
\]

These are precisely EFNR3 and EFNR22. Splitting the ordered pairs gives

\[
\Delta_C(f)=T_C(f)+d_C(f),\qquad
T_C(f)=\sum_{\{x,y\}\cap C\ne\varnothing}f_xf_yG_E(x,y)\ge0.
\tag{PML3}
\]

Here and below the displayed condition in a double sum concerns its
ordered pair, not an unordered-pair sum. GKS domain comparison gives
\(d_C(f)\ge0\), and \(\Delta_C(f)\le V_E(f)\).
In particular \(T_C\) is the entire source-touch term, not only the
removed diagonal. Empty \(C\), empty \(D\), and zero sources are allowed.

## 2. The credited finite matching theorem with its actual laws

For any fixed \(K\subseteq E\), write \(H=E\setminus K\) and
\(t=\tanh\beta\). Fix a nonnegative vertex source \(z\).
On the same graph \(H\), let

\[
S_z^H(\omega)=\sum_{Q\in\mathcal C_H(\omega)}
                    \left(\sum_{x\in Q}z_x\right)^2,\qquad
I_A^H=1_{\{|Q\cap A|\ {\rm even\ for\ every}\ Q\}},
\quad g_A^H=\varphi_HI_A^H.
\tag{PML4}
\]

The finite set \(A\) is even; any repeated spin labels have first
cancelled modulo two. The full source square belongs to the same
graph as the parity event. In a configuration with \(2k\) odd
\(A\)-clusters, retain all of them, including those of source mass zero.
If their masses are \(m_1,\ldots,m_{2k}\), set

\[
\mathfrak m_A^H(\omega;z)
=2\min_{\mathcal P\ {\rm perfect\ matching}}
       \sum_{\{i,j\}\in\mathcal P}m_im_j
=2\sum_{i=1}^k m_{(i)}m_{(2k+1-i)};
\tag{PML5}
\]

Here \(m_{(1)}\le\cdots\le m_{(2k)}\) are the sorted masses.
Set the cost to zero if \(k=0\). It is bounded by \(\|z\|_1^2\).

The exact insertion density and its normalizer are

\[
\begin{split}
\mathscr D_K&=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,\qquad
Z_K=\varphi_H\mathscr D_K
   =\sum_{B\subseteq K}t^{|B|}g_{\partial B}^H\ge1,\\
d\psi_K&=(\mathscr D_K/Z_K)d\varphi_H,\qquad
\mathsf q_K(B)=t^{|B|}g_{\partial B}^H/Z_K .
\end{split}
\tag{PML6}
\]

Here \(\psi_K\) is exactly the \(H\)-edge marginal of the original
\(\varphi_E\). In a finite graph let
\(\mathbf P_E^{\mathrm{HT},\varnothing}(\eta)\) be proportional to
\(t^{|\eta|}1_{\{\partial\eta=\varnothing\}}\).
Decomposing its partition sum by \(\eta\cap K\) shows

\[
\mathbf P_E^{\mathrm{HT},\varnothing}(\eta\cap K=B)
 =\mathsf q_K(B).
\tag{PML7}
\]

No rough estimate replaces \(Z_K\).
Terms with \(g_{\partial B}^H=0\) have zero coefficient.
One may draw an original vacuum HT configuration and a fresh
\(\varphi_H\) configuration independently. This is a product experiment,
not a claim about every named standard joint HT--FK construction.

The finite PM13--PM17 theorem is

\[
\begin{split}
\operatorname{Cov}_{\varphi_H}(S_z^H,I_A^H)
 &\ge g_A^H\,\varphi_H\mathfrak m_A^H(\cdot;z),\\
\mathcal M_K(z)
:=\sum_{B\subseteq K}\mathsf q_K(B)
               \varphi_H\mathfrak m_{\partial B}^H(\cdot;z)
 &\le R_K(z):=\psi_KS_z^H-\varphi_HS_z^H\\
 &\le L_K(z):=V_E(z)-\varphi_HS_z^H .
\end{split}
\tag{PML8}
\]

For clarity, its mechanism uses association only before conditioning.
For an increasing event \(I\) of positive probability, association
gives \(\varphi_H(\,\cdot\mid I)\succeq\varphi_H\).
In finite state space a monotone coupling exists: the neighbors of
a set \(T\) of lower configurations in the order-transport graph are
its upward closure, whose upper mass is at least the lower mass of
\(T\). Weighted Hall, equivalently a unit-capacity flow, constructs
the coupling. Every upper even-parity cluster contains an even number
of lower odd clusters. Pair those within it. The full source-square
increment contains twice all these pair products, plus nonnegative
terms, so it pays at least the global minimum in PML5.
Average and multiply by \(g_A^H\), then sum the exact positive
coefficients in PML6. This is the credited PM proof, not new priority.
For \(g_A=0\) both covariance and right side are zero; for \(g_A=1\)
the matching cost vanishes almost surely.

The last inequality in PML8 follows by clipping \(K\) from an original
FK sample. Both source squares still use nonnegative \(z\).
All quantities in PML8 are nonnegative.

## 3. Exact alignment with the surviving-pair loss

Apply PML8 once to \(K=K_C\) and the full masked source \(z=z_C\)
of PML1. Since the zero-source isolated vertices do not contribute,

\[
\varphi_{H_C}S_{z_C}^{H_C}=V_D(f_D),\qquad
L_{K_C}(z_C)=V_E(f1_D)-V_D(f_D)=d_C(f).
\tag{PML9}
\]

Define the deterministic, auxiliary-averaged matching cost and
the actual outside response for this hole by

\[
M_C(f):=\mathcal M_{K_C}(z_C),\qquad
\mathcal R_C(f):=R_{K_C}(z_C).
\tag{PML10}
\]

They are functions of \(C\), not additional random samples in the
pointwise assertion. PML3, PML8 and PML9 give the finite theorem

\[
\boxed{\quad
0\le M_C(f)\le\mathcal R_C(f)\le d_C(f),\qquad
T_C(f)+M_C(f)\le\Delta_C(f)\le V_E(f).
\quad}
\tag{PML11}
\]

In particular the matching cost is added to the exact touch term,
without double counting it. This does not require a comparison
between an edge-current exploration and a vertex component.
The inequality holds for each deterministic vertex set.

There are useful consistency identities for the unmasked source:

\[
R_{K_C}(f)=\mathcal R_C(f),\qquad
L_{K_C}(f)=\Delta_C(f)-\sum_{x\in C}f_x^2,\qquad
\mathcal M_{K_C}(f)=M_C(f).
\tag{PML12}
\]

For the first two identities, every \(C\) vertex is an isolated
singleton under both laws on \(H_C\), so
\(S_f^{H_C}=S_{z_C}^{H_C}+\sum_{x\in C}f_x^2\).
The same deterministic term cancels from the response.
For the third identity, a parity set \(A=\partial B\) with \(g_A^{H_C}>0\)
cannot contain an isolated \(C\) vertex. All of its odd clusters
therefore lie in \(D\), where the two sources agree.
Zero-probability terms in PML6 have zero weight.
Equivalently, for an actual vacuum \(\eta\), every edge incident to
any \(x\in C\) lies in \(K_C\); its total vacuum parity at \(x\) is even,
so \(\partial(\eta\cap K_C)\cap C=\varnothing\).
This last observation verifies the genuine-vacuum interpretation
but is not needed for the masked-source proof of PML11.

PML12 explains the diagonal correction if one uses unmasked edge loss.
It does not identify edge loss with the full vertex loss.
No restoration telescope on a larger graph with a fixed smaller
target is used.

## 4. Fixed holes in the actual infinite free state

Now fix the original nearest-neighbor lattice \(\mathbb Z^3\), a
coupling \(\beta>0\), a finite \(C\), and a fixed nonnegative summable
source \(f\). This section needs no susceptibility assumption.
All infinite spin and FK laws are their actual free exhaustion limits
at this same \(\beta\). In particular the lower spin law is on the
genuine induced graph \(D=\mathbb Z^3\setminus C\).

First restrict \(f\) to a finite set \(S\). Take increasing free boxes
that contain \(C\), all its neighbors, \(S\), and the finite edge set
\(K_C\). On those boxes \(K_C\) is exactly the complete incident set
used in the infinite graph. Original and \(K_C\)-deleted free FK
laws admit separate increasing couplings along this exhaustion.
A limiting connection has a finite path witness. Thus the partition
of the fixed finite set consisting of \(S\) and all endpoints of
\(K_C\) stabilizes almost surely.

Every finite-support source square, parity indicator and matching
cost used above is a bounded function of that partition.
The matching list includes all odd clusters of the finite marked set,
including any with zero source mass; its source masses are determined
by which vertices of \(S\) belong to those clusters.
Bounded convergence passes their expectations and covariances.
There are only finitely many \(B\subseteq K_C\), and \(Z_{K_C}\ge1\),
so their exact normalizer and coefficients pass too.
There is no division by a limiting zero \(g_A\).

For the upper response, couple the original full FK laws in increasing
boxes and then restrict their configurations to \(H_C\).
Restricted connections have the same finite-witness convergence.
Their limiting law is the actual marginal of the original infinite
free FK law. Passing the finite density first on cylinder events
identifies it with \((\mathscr D_{K_C}/Z_{K_C})\varphi_{H_C}\);
equality of probability laws gives the identity on bounded measurable
observables. Thus both sides of the response are identified, not
only its lower law. No exact infinite-cluster conditioning is used.

Next let finite supports increase to all of \(\mathbb Z^3\).
If \(\delta_S=\sum_{x\notin S}f_x\) and \(W=\|f\|_1\), then for every
cluster partition

\[
|S_f-S_{f1_S}|\le2W\delta_S,\qquad
|\mathfrak m_A(\cdot;f)-\mathfrak m_A(\cdot;f1_S)|
 \le2W\delta_S.
\tag{PML13}
\]

For the second estimate retain the same complete odd-cluster list.
For each fixed matching its cost is
\(2\sum_{\{i,j\}}m_im_j\). Increasing its masses by a total at most
\(\delta_S\) changes that cost by at most \(2W\delta_S\):
use \(m_im_j-m_i'm_j'
=(m_i-m_i')m_j+m_i'(m_j-m_j')\), sum over disjoint pairs,
and bound every mass by \(W\).
Taking minima over the same finite set of matchings preserves the
uniform difference bound. The zero-list case is immediate.
This argument does not delete any zero-mass odd cluster.

Consequently source truncation errors vanish uniformly over the
finite box laws as well as in the infinite laws.
This proves convergence also for the actual sequence of full
restricted sources \(f|_{\Lambda_n}\), rather than just an iterated
formal limit. Ordinary correlation sums converge by the summable
majorant \(f_xf_y\). It follows that, for each fixed \(C\),

\[
(d_C^{(n)},T_C^{(n)},\Delta_C^{(n)},M_C^{(n)},\mathcal R_C^{(n)})
\longrightarrow
(d_C,T_C,\Delta_C,M_C,\mathcal R_C)
\tag{PML14}
\]

at the fixed \(\beta,f\), and PML3 and PML9--PML12 hold in the
actual infinite free laws. Superscript \(n\) here means the original
finite box with \(f|_{\Lambda_n}\); it is not a changed-temperature law.
Infinite FK clusters, if present, have finite source mass at most
\(W\); their absence was not assumed.

The auxiliary vacuum law also has an actual meaning in this limit.
For every finite edge set \(F\), PML7 determines the limiting
probability of each vacuum pattern on \(F\). All its defining parity
correlations have just passed by finite partitions, with \(F\)
in place of \(K_C\). Finite marginal consistency survives the finite
sum over extensions. These consistent laws define the original free
HT vacuum local limit \(\mathbf P_\beta^{\mathrm{HT},\varnothing}\).
Local finite degree passes the even parity at each vertex.
Thus the infinite matching cost has the exact representation

\[
M_C(f)=
\mathbf E_{\eta\sim\mathbf P_\beta^{\mathrm{HT},\varnothing}}
\mathbf E_{\omega\sim\varphi_{H_C}}
\mathfrak m_{\partial(\eta\cap K_C)}^{H_C}(\omega;f1_D),
\tag{PML15}
\]

with the two samples independent for fixed \(C\).
There is no requirement that the vacuum configuration have finite
components or a finite completed history. The finite proof and its
limit apply at each \(\beta>0\); no step in this passage is specific
to \(\beta_c\), which was the infinite application written in PM.

## 5. Original subcritical current law and complete row passage

Fix real \(R\ge1\) and \(s>0\) satisfying the original admissibility
condition. Retain all original definitions

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\mathrm f}\left(\sum_xw_R(x)\sigma_x\right)^2,
\quad
\lambda_R=C_R/W_R,\quad
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\tag{PML16}
\]

The variance \(C_R\) is critical; every loss, auxiliary law and current
below uses the displayed subcritical \(\beta\).
It is finite and at least one. At this fixed \(\beta\), sharpness gives
\(\chi_\beta=\sum_yG_\beta(0,y)<\infty\).
These source and sharpness conventions are the unchanged EFNR/LNR
inputs, not a new claimed susceptibility exponent.

For each endpoint \(y\), use two independent original zero-field
factorial currents with sources \(\varnothing,\{0\}\triangle\{y\}\),
each with its actual source normalizer. Let \(C=C_0^{12}\) be the
complete positive union component of the physical root.
Positive even counts are retained. At \(y=0\), the physical root
remains although the parity source is empty.
Define the original finite measure on \((y,C)\) by

\[
\nu(A)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}1_A(y,C),
\qquad
D_\chi=\nu(1)=\frac{\chi_\beta}{\lambda_R}.
\tag{PML17}
\]

No endpoint factor \(w_R(y)\) is inserted. This is not the peer
critical source-pair/history probability measure.
An original zero-correlation term, if relevant on a degenerate finite
graph, is zero without a zero-normalizer conditional law.

We recall the exact component input from EFNR18--20 and its complete
review. At fixed \(\beta,y\), a positive fixed path gives
\(G_{\Lambda_n,\beta}(0,y)\ge g_y>0\) in all sufficiently large boxes.
Finite one-visit switching yields

\[
G_{\Lambda_n,\beta}(0,y)
 P_{\Lambda_n}(z\in C_0^{12})
 =G_{\Lambda_n,\beta}(0,z)G_{\Lambda_n,\beta}(z,y).
\tag{PML18}
\]

Summing \(z\) gives \(E_{\Lambda_n}|C|\le\chi_\beta/g_y\).
A rooted nearest-neighbor component that exits a cube of radius
\(m\ge1\) has at least \(m\) vertices; its exit probability is at most
\(\chi_\beta/(g_y m)\), uniformly in the containing box.
The limiting local current process supplied in EFNR has the same
bound on components in fixed inner cubes, then on their increasing
union. Hence its complete root component is finite almost surely.
Its finite zero cut and source parity put \(y\) in that component.

For each fixed finite \(C\), being the complete component is a
finite-coordinate event: the internal positive union connects \(C\)
and both currents have zero count on every incident cut edge.
The local current count convergence in total variation therefore
passes its probability. Only finitely many component sets lie in
a fixed inner cube, and the uniform exit bound controls the
complement in both finite and limiting laws. This is EFNR's total
variation convergence on complete finite component vertex sets.
It is not total variation of the entire infinite current and not
critical component finiteness.

For any such fixed \(C\), PML14 gives convergence of the new matching
cost along with the original full, touch and surviving losses.
Every quantity \(T_C,M_C,T_C+M_C,\Delta_C\) is nonnegative and at most
\(V_{\beta}(w_R)\le C_R\), also on finite containing boxes.
Restrict first to finitely many component sets of arbitrarily high
probability, use pointwise convergence there, then control the
complement by \(C_R\). This passes each new component expectation.
Finally \(C_RG_\beta(0,y)\) is summable, so all original endpoint
rows pass. No moment of \(|C|\) averaged over \(y\), nor a bound on
that moment uniform as \(\beta\uparrow\beta_c\), is required.

Given a component drawn under the original \(\nu\), PML15 can thus be
used with an independently drawn original vacuum \(\eta\), followed
by a fresh \(\varphi_{H_C}\) configuration independent of \(\eta\)
conditional on \(C\). Finite vertex subsets form a countable space,
so these assignments are probability kernels without a selection
ambiguity. The resulting joint object is a finite measure of mass
\(D_\chi\). In particular,

\[
\frac1{C_R}\nu\!\left(
 T_C(w_R)+
 E_{\eta}E_{\omega\mid C}
 \mathfrak m_{\partial(\eta\cap K_C)}^{H_C}(\omega;w_R1_{C^c})
\right)
\le \nu\!\left(\frac{\Delta_{\beta,C}(w_R)}{C_R}\right)
\le D_\chi .
\tag{PML19}
\]

The auxiliary samples do not generate \(C\), and their addition
does not change its original law or normalizer.
There is no conditional wiring of an original FK sample.
All limits so far were taken at fixed \(R,s\), hence fixed \(\beta\).
The conclusion holds for every admissible real \(R\); a later
parameter family is evaluated only after these passages.

## 6. Explicit Gaussian touch bounds and an inverse-half certificate

Write \(F_x=\sum_zw_R(z)G_\beta(x,z)\).
The following is the already credited elementary touch mechanism
in EG12--13, with the touch term retained explicitly.
For \(A_C=\sum_{x\in C}w_R(x)F_x\), entrywise nonnegativity gives
\(V_E(w_R1_C)\le A_C\), and hence \(T_C=2A_C-V_E(w_R1_C)\ge A_C\).
Translation invariance, inversion symmetry and the absolutely
convergent Gaussian sum yield

\[
F_x=w_R(x)\sum_zG_\beta(0,z)w_R(z)
                       \cosh(x\cdot z/R^2)\ge w_R(x)F_0.
\tag{PML20}
\]

Thus \(T_C\ge F_0\sum_{x\in C}w_R(x)^2\).
If \(0\in C\), the touch sum also contains every ordered pair having
one endpoint exactly zero. Their total is \(2F_0-1\).
All remaining touch terms are nonnegative. Consequently,

\[
T_C\ge
\max\left\{2F_0-1,\ F_0\sum_{x\in C}w_R(x)^2\right\}\ge1
\quad(0\in C).
\tag{PML21}
\]

The maximum, not the sum of these overlapping bounds, is legitimate.
There is no new cardinality function or unreviewed GT input.
No projection inequality or positive-semidefinite deletion kernel
is used.

Define the original full normalized loss and the new deterministic
matching-plus-touch certificate by

\[
r_C=\frac{\Delta_{\beta,C}(w_R)}{C_R},\qquad
a_C=\frac{T_C(w_R)+M_C(w_R)}{C_R},\qquad
b_R=\frac{2F_0-1}{C_R}.
\tag{PML22}
\]

For every component in the original row, PML11 and PML21 give
\(0<C_R^{-1}\le b_R\le a_C\le r_C\le1\).
In particular \(b_R\le1\); this also follows by applying the touch
decomposition to the deterministic hole \(\{0\}\).
The inverse-half function is decreasing, so

\[
\boxed{\quad
D_\chi\le\mathcal J_R(s):=\nu(r_C^{-1/2})
\le\mathcal J_R^{\mathrm{match}}(s):=\nu(a_C^{-1/2})
\le\nu((T_C/C_R)^{-1/2})
\le D_\chi\sqrt{\frac{C_R}{2F_0-1}}<\infty .
\quad}
\tag{PML23}
\]

This improves the touch-only upper certificate pointwise by adding
a nonnegative, genuinely deleted-law quantity. No uniform improvement
or strict positive matching cost is asserted.
For completeness, its finite-box version converges to the displayed
row: on every original root component,
\(a_C^{(n)},r_C^{(n)}\in[C_R^{-1},1]\); PML14 and complete-component
total variation pass their continuous inverse-half functions at
fixed \(y\). The summable row majorant is
\(\sqrt{C_R}G_\beta(0,y)/\lambda_R\).
This also checks that the inverse certificate has the original
thermodynamic meaning, rather than just being an unrelated abstract
finite measure.

Let the actual joint small-value tail be

\[
\mathcal H_R(\eta)=
\nu\{T_C(w_R)+M_C(w_R)\le\eta C_R\},\qquad 0<\eta\le1.
\tag{PML24}
\]

Pointwise \(a_C\le r_C\) gives
\(\nu(r_C\le\eta)\le\mathcal H_R(\eta)\).
The scalar identity
\(x^{-1/2}=1+\tfrac12\int_x^1\eta^{-3/2}\,d\eta\)
and nonnegative Tonelli therefore give

\[
\begin{split}
\mathcal J_R(s)
 &=D_\chi+\frac12\int_{b_R}^1
        \eta^{-3/2}\nu(r_C\le\eta)\,d\eta\\
 &\le\mathcal J_R^{\mathrm{match}}(s)
 =D_\chi+\frac12\int_{b_R}^1
        \eta^{-3/2}\mathcal H_R(\eta)\,d\eta .
\end{split}
\tag{PML25}
\]

Equality atoms at any threshold do not alter a Lebesgue integral;
no deletion of an equality sector is used. The tail is the joint
cost under the original measure, not a product of two marginals.
If \(b_R=1\), both integrals are zero and the assertions remain valid.

## 7. What is not inferred

The quantity \(M_C\) is the conditional auxiliary expectation in PML15.
PML11 does not assert
\(\Delta_C\ge T_C+\mathfrak m_A(\omega)\) for each auxiliary sample.
Replacing that conditional expectation by a random realization in a
pointwise loss comparison would be a new, unsupported assertion.

Neither PM nor this manuscript bounds \(\mathcal H_R\) at the scale
needed in PML25. Positive mean matching mass alone would not do so:
the inverse-half map is convex, and Jensen supplies a lower bound
from a mean, not the required upper bound. A large small-cost sector
can coexist with a positive contribution from another sector.
No independence between \(T_C\) and \(M_C\) under \(\nu\) is assumed.

The response \(\mathcal R_C\) is a zero-field FK outside-law response.
It is not the field-dependent covariance row \(S_{\rm loc}(u)\) and
does not furnish an upper estimate for that row or its integral.
The lower mass constraint \(\mathcal J_R\ge D_\chi\) is unchanged.
No susceptibility exponent or unconditional divergence of
\((\beta_c-\beta)\chi_\beta\) is deduced.

The new statement is PML11 at the exact vertex-hole target, its
fixed-parameter passage and PML19/PML23/PML25 at the original current
measure. It supplies no positive critical Binder floor, fixed pure
power normalization, unique full-real-mesh field, non-Gaussian law,
separated smooth kernels, OS/clustering package or conformal covariance.
The original problem remains open.

## 8. Direct sources and actual formation boundary

The freshly pinned direct sources below are all at commit
a55f101d6bedfb2343391a50de0b8e6659af19f8.

- [PM main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md),
  [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-parity-cluster-matching-batch-36.md),
  and [actual formation/acceptance](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-parity-cluster-matching-batch-36.md):
  complete personal reads of 524/274/290 LF in the preceding frozen
  receiving audit. Main blob 4e3f9737daefded8f2596191bc3c884f931dbda1.
  PM is the credited finite matching theorem; this manuscript is not
  a second independent PM review. Its accepted source limitations remain.
- [FH34 main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/full-fk-cluster-response-batch-34.md):
  complete 544-LF read in that intake; particularly FH3--6 distinguish
  the full loss, clipping, actual outside response and exact density.
  Its full review/acceptance were not freshly read by this writer.
  FH path and history-tail results are not inputs used here.
- [EFNR main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md)
  and [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-exterior-field-normalizer-loss-and-subcritical-response.md):
  main333 retained from the complete intake read; review182 newly
  read completely for this formation. These supply the original
  induced hole, touch decomposition, actual source law, local-count
  construction and fixed-subcritical complete-component passage.
  The HP/CL/NW/ZCC and sharpness primary ancestry is retained through
  these full direct sources, not newly wholly read here.
- [LNR main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md)
  and [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-log-normalizer-inverse-deletion-loss.md):
  main197 retained whole; review157 newly read whole. They fix the
  original parameters, susceptibility measure and inverse-half target.
  No fourth-error or magnetic upper theorem from LNR is applied here.
- [EG current main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-confinement-and-original-inverse-loss-bound.md):
  this exact 436-LF canonical body was newly read completely;
  EG12--13 credit the elementary touch and Gaussian mechanism
  reproduced in Section6. Its author-v2, complete independent review
  and actual acceptance had been personally received in full earlier.
  No unreviewed later GT/cardinality candidate is used.

The separate formation ledger records exact bytes, LF, Git blobs,
SHA256, retained versus new reads and the two authors' convergent
contributions. This writer first sent the masked-source \(L=d\),
\(T+M\), and original-tail interface before receiving root's parallel
derivation; root supplied its independently formed same alignment
and the vacuum-parity consistency observation.
Those events make both actors formation contributors.
Neither root's reception nor this writer's self-reading is a
nonauthor review. The peer's critical HC/history measure is not an
input to this bridge, and no new whole HC or SP/MH reading is claimed.

Only this new intake directory was written. No mathematical program,
model enumeration, simulation, CAS, old checker, Forum action,
remote mutation or other-unit edit was performed.
Document hashes, exact copying, JSON and literal text checks use
uv run python only. The [complete independent review, actual author acceptance
and reviewer verification](review-complete-current-deletion-parity-matching-bridge.md) are preserved.
