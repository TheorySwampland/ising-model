# An upper bound on the complete-deletion parity-matching certificate

**Unit: Ising 3.3.2. Date: 2026-10-12 UTC.**
**Formation contributors: /root/successor_intake_audit and
/root/successor_intake_audit/matching_dilution_frontier.**
**Writer: /root/successor_intake_audit/matching_dilution_frontier.**
**Status: complete nonauthor review PASS; actual author acceptance,
reviewer verification and root reception are complete.**

The minimum matching of all odd clusters becomes inexpensive when many
marked clusters are available, including clusters of zero source mass.
For a deterministic finite vertex deletion in the cubic lattice, two
local conditional-probability arguments give an explicit upper bound
on its auxiliary averaged matching cost. The first argument produces
isolated odd FK clusters. The second produces vacuum boundary marks by
whole-plaquette flips in the original sourceless high-temperature law.

The resulting bound concerns the matching certificate itself. Together
with the credited PM/PML lower comparison, it can give a lower bound on
the upper inverse-loss certificate on a specified original-current
event. It does not give a lower bound on the true inverse-loss row,
nor show that the specified event has substantial original mass.

## 1. Laws, complete deletion and statement

Write
\[
 t=\tanh\beta,\quad p=1-e^{-2\beta},\quad
 c_{\rm FK}=e^{-12\beta},\quad
 c_{\rm v}=\frac{t^4}{1+t^4},\quad
 K_\beta=\frac{500e^{12\beta}}{c_{\rm v}},
 \qquad 0<\beta<\infty .
 \tag{MD1}
\]
Every constant is finite and positive at each fixed such \(\beta\).
No uniform assertion as \(\beta\downarrow0\) is made.

The finite FK lemma below applies to any finite simple
nearest-neighbor subgraph of \(\mathbb Z^3\), with free boundary and
homogeneous coupling \(\beta\). All present edges have the displayed
coupling; omitted edges are absent. For a finite even set \(A\) of
vertices, let \(Q_1,\ldots,Q_n\) be every FK cluster with odd \(A\)
parity. The number \(n\) is even. For a nonnegative source \(z\), put
\[
 m_i=\sum_{x\in Q_i}z_x,\qquad W=\sum_xz_x,\qquad
 \mathfrak m_A(\omega;z)
 =2\min_{\mathcal P\ {\rm perfect\ matching\ of}\ [n]}
                   \sum_{\{i,j\}\in\mathcal P}m_im_j .
 \tag{MD2}
\]
When \(n=0\), define \(\mathfrak m_A=0\). When \(n>0\), the list
includes every odd cluster whose source mass is zero. It is the
same cost as PM10 and PML5, on the same fully deleted graph.

For a finite \(C\subset\mathbb Z^3\), define its complete incident
edge set and its active outside boundary by
\[
 \begin{split}
 D&=\mathbb Z^3\setminus C,\qquad
 K_C=\{e:e\cap C\ne\varnothing\},\qquad H_C=E\setminus K_C,\\
 \mathcal B(C)&=\{u\in D:
       u\text{ has a nearest neighbor in }C
       \text{ and a nearest neighbor in }D\}.
 \end{split}
 \tag{MD3}
\]
Internal \(C\)-edges and edges carrying zero current are all deleted.
The graph \(H_C\) retains isolated vertices of \(C\). Its law is the
actual free FK law, with no wiring or spin pins.

For a nonnegative summable source \(f\), let \(W_D=\sum_{x\in D}f_x\).
Use the original free sourceless HT vacuum local limit
\(\mathbf P_\beta^\varnothing\), and independently, for this fixed
\(C\), a fresh \(\varphi_{H_C}\) configuration. Set
\[
 A_C(\eta)=\partial(\eta\cap K_C),\qquad
 M_C(f)=\mathbf E_{\eta\sim\mathbf P_\beta^\varnothing}
         \mathbf E_{\omega\sim\varphi_{H_C}}
         \mathfrak m_{A_C(\eta)}(\omega;f1_D).
 \tag{MD4}
\]
Endpoint multiplicities cancel modulo two before \(A_C\) is formed.
This is exactly the auxiliary conditional mean in PML15, not a
sample of its integrand. The original vacuum normalizer is retained.
Section 6 supplies its fixed-\(\beta\) thermodynamic construction.

**Theorem.** For every fixed \(\beta>0\), finite \(C\), and
nonnegative \(f\in\ell^1(\mathbb Z^3)\),
\[
 \boxed{\qquad
 0\le M_C(f)
 \le \frac{K_\beta W_D^2}{1+|\mathcal B(C)|}
 \le \frac{K_\beta\|f\|_1^2}{1+|C|^{2/3}}.
 \qquad}
 \tag{MD5}
\]
For \(C=\varnothing\), the cost is zero, and the displayed bounds
remain valid with \(|C|^{2/3}=0\). No connectedness assumption on
the deterministic hole is needed. The same bound holds in a finite
free box containing the full two-layer neighborhood of this fixed
\(C\), with \(f\) restricted to the box and \(W_D\) replaced by its
restricted mass. The geometry on the right is that of the full
lattice fixed set \(C\), not an arbitrary box-boundary component.

## 2. Minimum matching and a conditional Bernoulli lemma

If \(n>0\), choose a perfect matching uniformly among all perfect
matchings of \([n]\). For each fixed \(i\), permutation symmetry of
the other labels makes its partner uniform among \(n-1\) choices.
Consequently each unordered pair occurs with probability \(1/(n-1)\).
The minimum cost is at most this average:
\[
 \mathfrak m_A
 \le \frac{2}{n-1}\sum_{i<j}m_im_j
 =\frac{(\sum_i m_i)^2-\sum_i m_i^2}{n-1}
 \le\frac{(\sum_i m_i)^2}{n}
 \le\frac{W^2}{n}.
 \tag{MD6}
\]
The penultimate inequality is
\(\sum_i m_i^2\ge(\sum_i m_i)^2/n\), obtained by
Cauchy–Schwarz. It includes zero masses. In particular every cost
is bounded by \(W^2\), also when \(n=0\).

We will use the following elementary fact twice. Suppose Bernoulli
variables \(X_1,\ldots,X_m\) obey
\[
 \mathbb P(X_i=1\mid X_1,\ldots,X_{i-1})\ge c
 \quad\hbox{almost surely},\qquad 0<c\le1 .
 \tag{MD7}
\]
Then their sum stochastically dominates \({\rm Bin}(m,c)\).
Indeed, let \(q_i\) be the actual successive conditional
probabilities. On histories of probability zero choose \(q_i=c\).
Take independent uniforms \(U_i\), generate recursively
\(X_i'=1_{\{U_i\le q_i(X_1',\ldots,X_{i-1}')\}}\), and set
\(Z_i=1_{\{U_i\le c\}}\). The finite chain rule gives \(X'\) the
same joint law as \(X\). Histories with positive generated
probability have their original positive probability, so MD7
gives \(X_i'\ge Z_i\) almost surely. The \(Z_i\) are independent
Bernoulli variables of parameter \(c\). This proves the claim,
including \(m=0\). It asserts no independence of the original \(X_i\).

For \(Z\sim{\rm Bin}(m,c)\), the elementary identity
\((k+1)^{-1}=\int_0^1v^k\,dv\) and a finite sum give
\[
 \mathbb E\frac1{Z+1}
 =\int_0^1(1-c+cv)^m\,dv
 =\frac{1-(1-c)^{m+1}}{c(m+1)}
 \le\frac1{c(m+1)}.
 \tag{MD8}
\]
Thus MD7 also bounds the expectation of the decreasing function
\((1+\sum_iX_i)^{-1}\) by the last expression. All arguments
in this section are finite analytic calculations.

## 3. Many available odd clusters under the actual deleted FK law

Fix a finite nearest-neighbor graph \(H\), an even \(A\), and \(z\ge0\).
Under its actual free \(q=2\) FK law, condition on all edge bits
except one edge \(e\). If the endpoints are already connected
without \(e\), the conditional opening probability is \(p\).
If they are disconnected, opening decreases the cluster count by
one, so comparison of the two FK weights gives opening probability
\(p/[p+2(1-p)]\). In either case
\[
 \varphi_H(e\ {\rm closed}\mid\omega_{H\setminus\{e\}})
 \ge1-p=e^{-2\beta}.
 \tag{MD9}
\]
Both edge states have positive conditional weight. Tower
conditioning preserves this lower bound under any conditioning
that fixes only some of the other edge bits.

For a vertex \(u\), let \(S(u)\) be its set of incident present
edges. Condition on all bits outside \(S(u)\), then impose closure
of its at most six edges successively. MD9 at each step proves
\[
 \varphi_H(S(u)\ {\rm all\ closed}\mid
                        \omega_{H\setminus S(u)})
 \ge e^{-2\beta|S(u)|}\ge c_{\rm FK}.
 \tag{MD10}
\]
If the star is empty, the event has probability one. This proof
uses the actual conditional FK weights and does not assume
independent edge bits.

Choose the larger checkerboard color class \(U\) of \(A\), with
ties fixed deterministically, and enumerate it as
\(u_1,\ldots,u_m\). Thus \(m\ge |A|/2\). Two same-color vertices
are not nearest neighbors. An edge could belong to both of their
stars only by joining them, so these stars are pairwise
edge-disjoint. They may share neighboring vertices; that fact
does not affect their edge-coordinate sigma fields.

Let \(X_i=1_{\{S(u_i)\ {\rm all\ closed}\}}\) and \(Y=\sum_iX_i\).
Every preceding \(X_j\) is measurable outside \(S(u_i)\).
Taking conditional expectations of MD10 therefore gives MD7
with \(c=c_{\rm FK}\). It follows that
\(Y\succeq{\rm Bin}(m,c_{\rm FK})\).

Each successful closure produces the distinct singleton cluster
\(\{u_i\}\), which is odd because \(u_i\in A\). It remains an odd
cluster when \(z_{u_i}=0\). Therefore \(n\ge Y\). If \(n>0\),
\(Y+1\le n+1\le2n\); if \(n=0\), both \(Y\) and the cost are zero.
MD6 consequently implies, in every case,
\[
 \mathfrak m_A(\omega;z)\le\frac{2W^2}{Y+1},\qquad
 \varphi_H\mathfrak m_A(\cdot;z)
 \le\frac{2W^2}{c_{\rm FK}(m+1)}
 \le\frac{4e^{12\beta}W^2}{|A|+2}.
 \tag{MD11}
\]
For \(A=\varnothing\) the cost is identically zero; the coarse
right side of MD11 still bounds it. No parity-feasibility or
positive spin-correlation assumption on a deterministic \(A\)
is required for this upper bound.

## 4. Many parity marks in the unchanged vacuum HT law

Fix a finite \(C\), and a finite induced free box \(\Lambda\) containing
\[
 N_2(C)=\{x\in\mathbb Z^3:
                 \operatorname{dist}_\infty(x,C)\le2\}.
 \tag{MD12}
\]
For empty \(C\) the ensuing cost is zero; take \(C\ne\varnothing\)
for the construction. Let \(E_\Lambda\) be the box edges and
use the genuine vacuum law
\(\mathbf P_\Lambda^\varnothing(\eta)
 =t^{|\eta|}1_{\{\partial\eta=\varnothing\}}/
   Z_\varnothing(E_\Lambda)\).
All of \(K_C\) is present in the box.

The finite set \(A=\partial(\eta\cap K_C)\) is even. At \(x\in C\),
every incident edge lies in \(K_C\), so vacuum parity gives \(x\notin A\).
At \(u\in D\), if no neighbor lies in \(C\), there is no incident
\(K_C\) edge. If no neighbor lies in \(D\), every incident edge lies
in \(K_C\), and vacuum parity is again even. Thus
\[
 A\subseteq\mathcal B(C).
 \tag{MD13}
\]
For a vertex adjacent to \(C\), the box contains all six neighbors,
so this argument uses exactly the full-lattice boundary definition.
In particular an isolated surviving hole vertex is not an active
boundary vertex and can never contribute an odd mark here.

### 4.1 A plaquette that flips one prescribed boundary mark

For \(u\in\mathcal B(C)\), partition the six unit coordinate
directions according to whether the neighboring vertex lies in
\(C\) or \(D\). Both parts are nonempty. There are perpendicular
directions \(a,b\) with \(u+a\in C\) and \(u+b\in D\).
To see this, choose any cross pair. Distinct directions on
different axes are already perpendicular. If the pair is \(a,-a\),
choose one of the four directions on another axis. If its neighbor
is in \(D\), pair it with \(a\); if in \(C\), pair it with \(-a\).

Fix such a choice deterministically and let \(P_u\) be the four-edge
unit plaquette with vertices
\(u,u+a,u+a+b,u+b\). All its vertices are within lattice distance
two of \(u+a\in C\), hence lie in the box of MD12. At its vertex
\(u\), the edge to \(u+a\) is in \(K_C\), while the edge to \(u+b\)
is not. The involution
\(\theta_u\eta=\eta\triangle P_u\) preserves vacuum parity at all
four vertices and leaves all other vertices unchanged. It flips
the \(A\)-parity at \(u\), regardless of the \(C/D\) membership of
the opposite corner.

Condition on all edges outside \(P_u\), with an outside assignment
of positive vacuum probability. Toggling pairs the feasible
inside assignments, has no fixed point, and each pair has exactly
one assignment with \(u\in A\). Their actual unnormalized weights
obey
\[
 \frac{t^{|\theta_u\eta|}}{t^{|\eta|}}
   =t^{\,4-2|\eta\cap P_u|}\in[t^4,t^{-4}].
 \tag{MD14}
\]
The outside weight cancels. In each pair, the weight of the
assignment with \(u\in A\) is at least \(t^4\) times the other
weight. Sum the pairs and normalize by their actual total:
\[
 \mathbf P_\Lambda^\varnothing
       (u\in A\mid\eta_{E_\Lambda\setminus P_u})\ge c_{\rm v}.
 \tag{MD15}
\]
This argument works directly inside the original partition sum.
No rough vacuum normalizer, new boundary source law, or
independence of the plaquette configurations is substituted.

### 4.2 Separated plaquettes and a reciprocal estimate

Greedily select centers from \(\mathcal B(C)\), deleting after
each selection all remaining centers at \(\ell^\infty\)-distance
at most two. That neighborhood contains at most \(5^3=125\)
lattice vertices. The selected centers \(u_1,\ldots,u_\ell\)
therefore satisfy
\[
 |u_i-u_j|_\infty\ge3\ (i\ne j),\qquad
 \ell\ge|\mathcal B(C)|/125.
 \tag{MD16}
\]
Each selected plaquette is contained in the radius-one
\(\ell^\infty\) cube around its center, so the plaquettes are
vertex-disjoint.

Put \(X_i=1_{\{u_i\in A\}}\) and \(Z=\sum_iX_i\). The value of
\(X_j\) is determined by the \(K_C\) edges incident to \(u_j\).
None of these edges belongs to \(P_{u_i}\) for \(j\ne i\),
since an edge in that plaquette has both endpoints in its vertex
set, which does not contain \(u_j\). Thus all preceding \(X_j\)
are measurable outside the current plaquette. Tower conditioning
in MD15 gives MD7 with \(c=c_{\rm v}\). Consequently
\[
 |A|\ge Z\succeq{\rm Bin}(\ell,c_{\rm v}),\qquad
 \mathbf E_\Lambda^\varnothing\frac1{|A|+2}
 \le\frac1{c_{\rm v}(\ell+1)}
 \le\frac{125}{c_{\rm v}(1+|\mathcal B(C)|)}.
 \tag{MD17}
\]
For the first expectation bound, use
\((|A|+2)^{-1}\le(Z+1)^{-1}\) and MD8.
For the last one, MD16 gives
\(\ell+1\ge(|\mathcal B(C)|+125)/125
          \ge(1+|\mathcal B(C)|)/125\).
Every threshold and zero-event case is included. Global even
parity of \(A\) causes no independence claim in this argument.

For fixed \(C\), draw the fresh \(\varphi_{H_C\cap E_\Lambda}\)
configuration independently of \(\eta\). Apply MD11 to every
value of \(A\), then average MD17 under the unchanged vacuum law.
With the source \(f1_D\) restricted to the box, this proves
\[
 M_C^\Lambda(f)
 \le4e^{12\beta}\left(\sum_{x\in\Lambda\setminus C}f_x\right)^2
       \mathbf E_\Lambda^\varnothing\frac1{|A|+2}
 \le\frac{K_\beta
       (\sum_{x\in\Lambda\setminus C}f_x)^2}
              {1+|\mathcal B(C)|}.
 \tag{MD18}
\]
This proves the finite version of the first upper bound in MD5.

## 5. The full-lattice geometric bound

For a nonempty finite \(C\), let \(\pi_iC\) be its projection onto
the two coordinates other than \(i\). In each nonempty \(i\)-fiber,
choose its largest \(i\)-coordinate point \(v\in C\). The vertex
\(v+e_i\) is outside \(C\), has the \(C\)-neighbor \(v\), and has
the \(D\)-neighbor \(v+2e_i\). It belongs to \(\mathcal B(C)\).
Different fibers give different vertices. Hence
\[
 |\mathcal B(C)|\ge\max_{1\le i\le3}|\pi_iC|.
 \tag{MD19}
\]
The neighbors used here may be opposite. The perpendicular pair
needed earlier is guaranteed by the separate six-direction argument.

For completeness the required projection inequality follows from
two ordinary Cauchy–Schwarz inequalities. Let
\(a_{yz}=1_{\{(y,z)\in\pi_1C\}}\),
\(b_{xz}=1_{\{(x,z)\in\pi_2C\}}\), and
\(c_{xy}=1_{\{(x,y)\in\pi_3C\}}\). These are finitely supported.
Every point of \(C\) contributes one to
\(T=\sum_{x,y,z}a_{yz}b_{xz}c_{xy}\), so \(|C|\le T\). First
apply Cauchy–Schwarz in \((x,y)\), then in \(z\) for each pair:
\[
 \begin{split}
 T^2
 &\le\left(\sum_{x,y}c_{xy}^2\right)
       \sum_{x,y}\left(\sum_z a_{yz}b_{xz}\right)^2\\
 &\le\left(\sum_{x,y}c_{xy}^2\right)
       \sum_{x,y}\left(\sum_z a_{yz}^2\right)
                    \left(\sum_z b_{xz}^2\right)\\
 &=|\pi_3C|\,|\pi_1C|\,|\pi_2C|.
 \end{split}
 \tag{MD20}
\]
Since the product is at most \((\max_i|\pi_iC|)^3\), MD19
and MD20 give
\[
 |\mathcal B(C)|\ge |C|^{2/3}.
 \tag{MD21}
\]
No continuum isoperimetric theorem is imported. Empty \(C\)
satisfies the same weak inequality with both sides zero.
Combining MD21 with \(W_D\le\|f\|_1\) proves the second bound
once the first one is passed to infinite volume.

The geometry is explicitly the full lattice geometry of a fixed
finite set. A component equal to a finite containing box can have
empty within-box active boundary, despite having positive size.
Thus MD21 is not asserted with a within-box boundary for every
finite-box component. MD12 is essential in the finite-vacuum
application; the original current application below first reaches
its finite infinite-volume component and then applies MD5.

## 6. Fixed \(\beta\), fixed hole, actual vacuum and summable source

Here all limits keep \(\beta>0\) and the finite set \(C\) fixed.
No subcritical susceptibility assumption is needed in this section.
The free FK laws on increasing boxes, and separately on the
fixed-edge-deleted boxes, have increasing exhaustion couplings.
A limiting connection has a finite path witness. Therefore the
partition of any fixed finite marked vertex set stabilizes almost
surely. These are the same free-law exhaustion facts used in the
fully read PM Section 5 and PML Section 4.

We identify the vacuum limit without assuming an infinite-volume
conditional plaquette specification. For any fixed finite edge set
\(F\), put \(H=E_\Lambda\setminus F\), and let
\(g_{\partial B}^{H}=\varphi_H I_{\partial B}^{H}\) be the actual
even-cluster parity probability, for \(B\subseteq F\).
The finite spin/HT expansion and FK cluster coloring give exactly
\[
 \mathbf P_\Lambda^\varnothing(\eta\cap F=B)
 =\frac{t^{|B|}g_{\partial B}^{H}}
        {\sum_{B'\subseteq F}t^{|B'|}g_{\partial B'}^{H}}.
 \tag{MD22}
\]
Indeed decompose the original vacuum partition sum by its bits on
\(F\); the remaining edge set must have boundary \(\partial B\).
Dividing its HT partition by the vacuum HT partition on \(H\)
gives the displayed spin correlation, equal by cluster coloring
to \(g_{\partial B}^{H}\). The common vacuum partition on \(H\)
cancels only algebraically. The denominator in MD22 is its actual
finite sum and is at least one, from \(B'=\varnothing\).
This is the credited PM7 identity, not a substitute normalizer.

Parity on a finite marked set is a bounded function of its
partition. Free FK exhaustion therefore passes all the finitely
many \(g\)'s in MD22. The finite denominator stays at least one,
so every finite vacuum pattern probability has a limit. Consistency
of these finite distributions survives summation over the finitely
many extensions between nested finite edge sets. They define the
original free vacuum local limit \(\mathbf P_\beta^\varnothing\).
Since the incident edge set of a lattice vertex is finite, even
vacuum parity passes to each vertex. No finiteness or completed
exploration of a vacuum component is assumed.

For fixed \(C\), all marked parity variables in Section 4 are
functions of the finite set \(K_C\). Their finite joint law
converges by MD22. Thus the binomial comparison and expectation
bound MD17 pass in this actual vacuum limit. One need not assert
MD15 as an unproved conditional statement given infinitely many
outside bits.

For the matching expectation, first take \(f\) of finite support
\(S\) and boxes containing \(N_2(C)\cup S\). For each of the
finitely many possible \(A=\partial B\), \(B\subseteq K_C\),
its matching cost depends on the partition of
\(S\cup\{\hbox{endpoints of }K_C\}\). This partition determines
every odd cluster and all its source masses, including zero masses.
Bounded convergence passes the fresh FK expectation. The finite
vacuum coefficients from MD22 pass too, so their finite mixture
converges to the product expectation in MD4.

Now let \(f\ge0\) be summable, \(W=\|f\|_1\), and
\(\delta_S=\sum_{x\notin S}f_x\). In any fixed cluster partition,
retain the same full odd-cluster list for \(f1_D\) and \(f1_{D\cap S}\).
Its masses differ by a total at most \(\delta_S\). For any one
matching, write
\(m_im_j-m_i'm_j'=(m_i-m_i')m_j+m_i'(m_j-m_j')\).
The pairs are disjoint, all masses are at most \(W\), and total
mass change is at most \(\delta_S\). Therefore its doubled cost
changes by at most \(2W\delta_S\). Taking minima over the same
finite list of matchings preserves the bound:
\[
 |\mathfrak m_A(\omega;f1_D)
       -\mathfrak m_A(\omega;f1_{D\cap S})|
 \le2W\delta_S.
 \tag{MD23}
\]
The empty list gives zero on both sides. No zero-mass odd cluster
is removed. This bound is uniform in the finite box, FK partition,
and vacuum label. Source truncation followed by its uniform tail
estimate consequently proves
\(M_C^\Lambda(f|_\Lambda)\to M_C(f)\) for the actual restricted
full-source sequence. The corresponding restricted \(W_D\)'s
converge to \(W_D\). Pass MD18 to obtain MD5.
An infinite FK cluster, if present, has source mass at most \(W\);
its absence was never required.

## 7. Comparison with the true loss and the original current measure

We credit the full vertex-hole alignment to PML, formed by
/root/successor_intake_audit and this unit's /root. For completeness,
its short comparison uses the already accepted finite PM theorem
and the EFNR touch decomposition as follows.

On a finite graph let
\[
 \begin{split}
 \Delta_C(f)&=V_E(f)-V_D(f1_D),\\
 d_C(f)&=\sum_{x,y\in D}f_xf_y[G_E(x,y)-G_D(x,y)],\\
 T_C(f)&=\sum_{\substack{(x,y):\\\{x,y\}\cap C\ne\varnothing}}
                         f_xf_yG_E(x,y).
 \end{split}
 \tag{MD24}
\]
The last sum is over ordered pairs, including the diagonal.
Splitting them gives \(\Delta_C=T_C+d_C\); GKS gives \(d_C\ge0\).
PM16 applied to \(K_C\) and \(z=f1_D\) bounds the exact vacuum/fresh-FK
average by its full edge loss. Because the isolated \(C\) vertices
have zero source, that edge loss is
\(V_E(f1_D)-V_D(f1_D)=d_C(f)\). Thus
\[
 0\le M_C(f)\le d_C(f),\qquad
 T_C(f)+M_C(f)\le\Delta_C(f)\le V_E(f).
 \tag{MD25}
\]
This is a credited PML comparison, not a new priority claim or a
new independent PML review. The source-tail argument above and
the summable majorant \(f_xf_y\) pass this finite identity and
inequality to each fixed infinite free hole. The matching-cost
upper bound MD5 has been proved separately; it does not depend
on regarding the pending status text in a frozen PML file as an
accepted new theorem.

Retain the precise original Gaussian and magnetic normalization:
\[
 \begin{split}
 w_R(x)&=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\\
 C_R&=E_{\beta_c}^{\rm f}
             \left(\sum_xw_R(x)\sigma_x\right)^2,\quad
 \lambda_R=C_R/W_R,\\
 \beta&=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),
 \qquad R\ge1,\ s>0 .
 \end{split}
 \tag{MD26}
\]
The real parameters are fixed first. \(C_R\) is always the critical
variance; all currents, losses, vacua and fresh FK laws below are
at the displayed subcritical \(\beta\).
Source summability gives \(1\le C_R\le W_R^2<\infty\), and GKS gives
\(V_\beta(w_R)\le C_R\). The retained sharpness input through
EFNR gives \(\chi_\beta=\sum_yG_\beta(0,y)<\infty\).

For each original endpoint \(y\), draw two independent factorial
currents with sources \(\varnothing\) and
\(\{0\}\triangle\{y\}\), each divided by its actual source partition.
Their complete positive union component \(C=C_0^{12}\) retains all
positive even counts and the physical root when \(y=0\).
The original finite measure is
\[
 \nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)
      E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(y,C),
 \qquad \nu(1)=D_\chi=\chi_\beta/\lambda_R .
 \tag{MD27}
\]
There is no endpoint factor \(w_R(y)\), changed current source,
or peer critical history prior. Zero-correlation terms on a
degenerate finite graph are zero without an undefined source law.

Here is the complete-component passage needed for this application.
The retained EFNR/ZCC source contract supplies the actual fixed-source
local current process and total variation convergence of finite
count vectors. At fixed \(\beta,y\), a fixed positive path gives
\(G_{\Lambda,\beta}(0,y)\ge g_y>0\) in large boxes. Finite one-visit
switching gives
\[
 G_{\Lambda,\beta}(0,y)
       P_\Lambda(z\in C_0^{12})
 =G_{\Lambda,\beta}(0,z)G_{\Lambda,\beta}(z,y).
 \tag{MD28}
\]
Summing \(z\) yields \(E_\Lambda|C|\le\chi_\beta/g_y\). A root
component exiting a cube of radius \(m\ge1\) contains at least \(m\)
vertices, so its exit probability is at most
\(\chi_\beta/(g_y m)\), uniformly in the containing box.
The component using edges in a fixed inner cube is a finite-coordinate
observable. Its size expectation obeys the same bound in the local
limit. Increase the inner cube and use monotone convergence to
deduce that the full limiting root component is finite almost surely.
Local parity and its finite zero cut then put \(y\) in it.

For a fixed finite component set, internal union connectivity and
zero counts on every cut edge form a finite-coordinate event.
Its probability converges by local count total variation. Only
finitely many component sets lie in a fixed inner cube; the uniform
exit bound controls the complement in both laws. This proves
total variation convergence on complete finite component vertex
sets, as in EFNR18–20. It is not whole-current total variation
or critical component finiteness.

Now apply the deterministic infinite-volume MD5 and MD25 separately
to each such finite \(C\). Given that original component, sample
the original vacuum and fresh deleted FK law as the independent
auxiliaries of MD4. Finite vertex sets are countable, so these are
measurable probability kernels. This operation does not redraw,
condition, or reweight the original current component.
It gives, \(\nu\)-almost everywhere,
\[
 \boxed{\quad
 0\le\frac{M_C(w_R)}{C_R}
 \le\min\left\{1,\
   \frac{K_\beta W_R}{\lambda_R(1+|\mathcal B(C)|)}\right\}
 \le\min\left\{1,\
   \frac{K_\beta W_R}{\lambda_R(1+|C|^{2/3})}\right\}.
 \quad}
 \tag{MD29}
\]
The cap by one comes from MD25 and \(V_\beta(w_R)\le C_R\);
the other term comes from MD5 and \(C_R=\lambda_RW_R\).
The expectation of each displayed bounded function under \(\nu\)
is well-defined. In particular the normalized matching row is
bounded by the original-\(\nu\) average of the displayed minimum,
and that average is at most \(D_\chi\). No moment of the complete
component under the endpoint sum is assumed.

The actual finite-volume matching and loss rows have their original
thermodynamic meaning too. For fixed \(C\), Section 6 gives matching
convergence and summable pair domination gives touch/loss convergence.
For arbitrary finite-box root components, MD25 is still valid
without MD12; it bounds \(T_C,M_C,T_C+M_C,\Delta_C\) by \(C_R\).
Complete-component total variation therefore passes each fixed-\(y\)
expectation by restriction to finitely many component sets and
the common \(C_R\) bound. The final row is dominated by
\(C_RG_\beta(0,y)/\lambda_R\), which is summable.
This proof uses no full-lattice geometric estimate for a component
touching the finite box boundary.

## 8. An event bound for the upper inverse-loss certificate only

For the original row, define
\[
 r_C=\Delta_C(w_R)/C_R,\qquad
 a_C=(T_C(w_R)+M_C(w_R))/C_R,\qquad
 J=\nu(r_C^{-1/2}),\quad J_{\rm match}=\nu(a_C^{-1/2}).
 \tag{MD30}
\]
Every root component contains zero, and its ordered touch term
contains \(w_R(0)^2G_\beta(0,0)=1\). Therefore MD25 gives
\[
 C_R^{-1}\le a_C\le r_C\le1,\qquad
 D_\chi\le J\le J_{\rm match}\le\sqrt{C_R}\,D_\chi<\infty .
 \tag{MD31}
\]
These are the original LNR/PML targets and directions. The finite-box
inverse rows also pass: on the same compact interval
\([C_R^{-1},1]\), the inverse-half function is continuous and
bounded. Use the component passage just proved and the summable
row majorant \(\sqrt{C_R}G_\beta(0,y)/\lambda_R\).

For any finite \(b\ge0\) and \(\tau\ge0\), define the actual event
and explicit number
\[
 \begin{split}
 E_{\tau,b}&=\{(y,C):T_C(w_R)/C_R\le\tau,\
                          |\mathcal B(C)|\ge b\},\\
 h_R(b)&=\frac{K_\beta W_R}{\lambda_R(1+b)},\qquad
 q_{\tau,b}=\min\{1,\tau+h_R(b)\}\in(0,1].
 \end{split}
 \tag{MD32}
\]
The event uses the full-lattice boundary of the actual finite
infinite-volume component. Its inequalities include equality.
MD29 gives \(a_C\le q_{\tau,b}\) on this event, while \(a_C\le1\)
everywhere. Integration of the decreasing inverse-half function gives
\[
 \boxed{\quad
 \nu(1_{E_{\tau,b}}a_C^{-1/2})
       \ge\frac{\nu(E_{\tau,b})}{\sqrt{q_{\tau,b}}},\qquad
 J_{\rm match}\ge
 D_\chi+
       \bigl(q_{\tau,b}^{-1/2}-1\bigr)\nu(E_{\tau,b}).
 \quad}
 \tag{MD33}
\]
No conditional probability is divided by \(\nu(E_{\tau,b})\),
so the zero-mass event causes no exception. If \(\tau+h_R(b)\ge1\),
the second inequality is just \(J_{\rm match}\ge D_\chi\).
Replacing \(|\mathcal B(C)|\ge b\) by \(|C|\ge b^{3/2}\)
gives a possibly smaller event on which the same bound holds,
by MD21. There is no assertion that either event has positive
mass, or mass uniform on a scaling family.

Most significantly, MD33 is a lower bound for \(J_{\rm match}\),
an upper certificate for \(J\). The known direction is
\(J\le J_{\rm match}\), so MD33 implies no lower bound on \(J\).
Likewise \(M_C\le d_C\) and an upper bound on \(M_C\) give no
upper bound on \(d_C\) or \(\Delta_C\). The true deletion loss
may be much larger than this particular matching certificate.
No divergence of \(J\), \(\Delta_C\), or a physical response
follows from MD33.

## 9. Contribution, source scope and remaining problem

The new deductions are MD11, the original-vacuum mark estimate
MD17, their complete-deletion bound MD5/MD29, and the precisely
directed certificate event bound MD33. The finite upper proof
uses two conditional-probability lower bounds; it never assumes
independence of FK stars or HT plaquettes. Only the elementary
comparison Bernoulli variables in the explicit auxiliary coupling
are independent. All odd clusters, including zero masses, are
indispensable in the cost throughout.

The parent first supplied the proposed matching-average bound,
same-color star argument, active-boundary plaquette argument,
125 packing, projection estimate and original-row scope.
This writer reconstructed them and wrote the complete proof,
including the finite conditionings, exact vacuum passage and
source tails. The parent additionally emphasized the finite-box
boundary restriction during formation. Both actors therefore
have formation roles and cannot supply this manuscript's new
nonauthor vote. The unit root contributed to the preceding PML
bridge; no contribution by root to this separate upper-bound
candidate has been supplied to this writer.

The following direct bodies were actually read in full by this
writer, with exact identities and read ranges in the companion
[source ledger](../input/batch123-source-records.json#/records/32/original_utf8):

- [PML main](../input/batch123-source-records.json#/records/26/original_utf8), its [formation record](../input/batch123-source-records.json#/records/27/original_utf8),
  [role/source ledger](../input/batch123-source-records.json#/records/25/original_utf8), and
  [author freeze](../input/batch123-source-records.json#/records/24/original_utf8). They fix the preceding
  bridge, actual laws and common-formation roles. This writer has
  not read or contributed to PML's separate new independent report.
- [PM main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md), [complete source review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-parity-cluster-matching-batch-36.md),
  and [full formation/actual acceptance](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-parity-cluster-matching-batch-36.md):
  524/274/290 LF, at the source pin
  a55f101d6bedfb2343391a50de0b8e6659af19f8.
  The exact cost, finite comparison and vacuum marginal are credited
  to Ising 3.3.8. Its history law and later low-parity-cost exploration
  are not used or newly read here.
- [EFNR main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-exterior-field-normalizer-loss-and-subcritical-response.md),
  and [actual author acceptance](../input/batch123-source-records.json#/records/10/original_utf8):
  333/182/104 LF. These provide the ordered touch decomposition,
  factorial current conventions, one-visit identity, fixed-subcritical
  local-count contract and complete-component passage.
- [LNR main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), [original complete review](../input/batch123-source-records.json#/records/13/original_utf8),
  [actual acceptance](../input/batch123-source-records.json#/records/12/original_utf8), and
  [acceptance freeze](../input/batch123-source-records.json#/records/11/original_utf8):
  197/157/43/41 LF. Only its original parameters, inverse-loss target
  and fixed-parameter scope are used, with the relevant elementary
  bounds reproduced above. Its magnetic fourth-error theorem is not
  an input. The original review was read at its exact accepted
  identity; a later canonical URL relocation is not needed here.
- The unchanged [fixed problem](../input/batch123-source-records.json#/records/63/original_utf8) and repository
  [guide](../input/batch123-source-records.json#/records/56/original_utf8), both read completely.

EFNR's deeper HP/CL/NW/ZCC and sharpness ancestry is retained through
the main, complete review and acceptance actually read here.
Those primary bodies were not newly read in full. Source authors'
or reviewers' recorded reading does not become this writer's
personal reading. No GT, critical history-completion theorem,
susceptibility exponent, or peer priority ranking is imported.
There is no claim that this estimate is absent from every existing
or unpublished unit file.

The original task still requires a fixed exponent
\(\Delta_\sigma\in(1/2,1)\), positive pure-power normalization,
the full real-mesh field-law and all real Schwartz mixed-moment
limits, a non-Gaussian limit, the full stated OS/clustering
package, smooth separated Schwinger functions, and Möbius
covariance including special conformal transformations on their
specified finite domains. None is established here.
The original-\(\nu\) joint small-tail estimate, its susceptibility
mass gate, and a positive critical Binder bound remain unpaid.

Every proof in this candidate is analytic. No mathematical program,
numerical enumeration, simulation, CAS, old checker or received
mathematical helper was executed. Only new files in this assigned
child intake directory were written. Existing frozen drafts,
other units, navigation, Forum and the remote were not modified.
Document identities, exact copies, JSON and literal text checks
use uv run python only. The [complete independent review, actual author acceptance
and reviewer verification](review-matching-cost-dilution-upper-bound.md) are preserved.
Later source reception and remaining gaps are described in the [batch report](../output/batch123-report.md).
