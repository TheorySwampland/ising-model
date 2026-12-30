# Exact native and bare component deletion under the original source average

**Ising 3.3.2. Formation and adoption date: 2026-10-12 UTC. Adopted after one complete independent review, the continuation author's explicit full-review acceptance, and root's complete reading. The [review and acceptance record](review-source-averaged-component-deletion-loss.md) preserves their exact bodies and binds the editorial changes. The original fixed-power non-Gaussian conformal-limit problem remains OPEN.**

The finite component-factorization mechanism was formed convergently by /root/geometry_bridge and /root/even_source_review/bare_union_obstruction before they received each other's derivation. The latter preserved the complete supporting proof. /root/deletion_author is the continuation author of this self-contained manuscript, its source and scope audit, and the explicit critical passage below; this is not a sole-discovery claim. /root supplied a tree check, the earlier union-moment identity pointer, and general factorization checks. All four roles are author-side contributions, not independent review votes. The [formation support](../input/component-deletion-factorization-formation.md) records the convergent derivation.

The result concerns the full variance lost by deleting the entire component of an original marked current. With the same nonnegative profile used for both original endpoint marks and both variance marks, the native odd component and the bare positive-count component each retain between two thirds and all of the already known source-plus-vacuum mean loss. Each has an exact formula with a nonnegative, single-four-source-current remainder. The common endpoint average is essential. The critical conclusion below is for the actual nearest-neighbor free state on \(\mathbb Z^3\), with compact or nonnegative summable sources, and retains complete components and genuine induced-hole covariances.

## 1. Finite model, marks, and every normalizer

Let \(H=(\mathcal V,\mathcal E)\) be a finite undirected graph without self-loops, with one finite coupling \(J_e\ge0\) per unordered edge, zero field and free boundary. For every even vertex set \(A\), write

\[
 \begin{split}
 \omega_H(n)&=\prod_{e\in\mathcal E}\frac{J_e^{n_e}}{n_e!},
 &z_H^A&=\sum_{\partial n=A}\omega_H(n),\\
 t_e&=\tanh J_e,
 &Z_H^A&=\sum_{\substack{\eta\subseteq\mathcal E\\\partial\eta=A}}
                         \prod_{e\in\eta}t_e .
 \end{split}
 \tag{ND1}
\]

Here \(n_e\) is a nonnegative integer and \(\partial n\) consists of the vertices with odd incident total count. Empty products and empty-graph vacuum partitions are one. A zero coupling forces its integer count to be zero and its parity edge to be absent; no positive-source law is defined at a zero partition. Independent summation of the even and odd counts gives

\[
 z_H^A=\left(\prod_{e\in\mathcal E}\cosh J_e\right)Z_H^A,
 \qquad
 G_H(A):=E_H\sigma_A=\frac{z_H^A}{z_H^\varnothing}
                       =\frac{Z_H^A}{Z_H^\varnothing}.
 \tag{ND2}
\]

A list of marked occurrences \(\mathbf x=(x_1,\ldots,x_{2k})\) has parity source
\(A(\mathbf x)=\triangle_{\ell=1}^{2k}\{x_\ell\}\).
Physical repetitions cancel in \(A(\mathbf x)\) and in the spin product, but the marked occurrences themselves are never removed.

Fix \(w:\mathcal V\to[0,\infty)\), not identically zero, and put

\[
 M_w=\sum_xw_x\sigma_x,\quad
 V=E_HM_w^2>0,\quad M_4=E_HM_w^4>0,\quad
 K=3V^2-M_4,\quad \delta=\frac{K}{2V^2}.
 \tag{ND3}
\]

Positivity of \(V\) also follows directly from \(V\ge\sum_xw_x^2\). For \(k=1,2\), the original ordered \(2k\)-mark experiment is

\[
 \begin{split}
 \pi_{H,w}^{(2k)}(\mathbf x)
   &=\frac{\left(\prod_{\ell=1}^{2k}w_{x_\ell}\right)
                 G_H(A(\mathbf x))}
           {E_HM_w^{2k}},\\
 \mathbb Q_{H,w}^{(2k)}(\mathbf x,n)
   &=\frac{\left(\prod_{\ell=1}^{2k}w_{x_\ell}\right)\omega_H(n)}
           {z_H^\varnothing E_HM_w^{2k}}\,
                     \mathbf1_{\{\partial n=A(\mathbf x)\}} .
 \end{split}
 \tag{ND4}
\]

Thus marks are first drawn with their actual correlation-weighted probability, and then one current is sampled from
\(\mathbb P_H^{A}(n)=\omega_H(n)/z_H^A\).
Zero-weight mark sectors are omitted. Formula ND4 explicitly cancels the source normalizer \(z_H^A\); it does not omit it. Its parity marginal replaces \((\omega,z^\varnothing)\) by \((t^\eta,Z^\varnothing)\). In particular the pair prior is

\[
 \pi_{H,w}^{(2)}(a,b)=\frac{w_aw_bG_H(a,b)}{V}.
 \tag{ND5}
\]

On this pair experiment use the same original first current \(n\), and sample an independent original vacuum current \(n^0\). Define

\[
 C_{\rm nat}=C_a(\{e:n_e\ {\rm odd}\}),\quad
 C_{\rm bare}=C_a(\{e:n_e>0\}),\quad
 C_{\rm union}=C_a(\{e:n_e+n_e^0>0\}).
 \tag{ND6}
\]

Every root belongs to its component even when isolated. If \(a=b\), the first current is vacuum but the root and both occurrences remain. If \(a\ne b\) and the source sector has positive weight, both marks belong to each component in ND6: otherwise summing degree parity over the finite component of \(a\) would leave exactly one odd source. The coupling gives
\(C_{\rm nat}\subseteq C_{\rm bare}\subseteq C_{\rm union}\).

For a deterministic \(C\subseteq\mathcal V\), let \(H\setminus C\) mean the genuine induced free graph on \(D=\mathcal V\setminus C\), retaining every original remaining coupling and coefficient. The full deletion loss is

\[
 \Delta_H(C;w)
    =V-V_{H[D]}(w_D)
    =\sum_{i,j\in\mathcal V}w_iw_j
       \left[G_H(i,j)-\mathbf1_{\{i,j\in D\}}G_{H[D]}(i,j)\right].
 \tag{ND7}
\]

Both sums are ordered, including all diagonal terms. The bracket is entrywise nonnegative by GKS domain comparison. Consequently

\[
 0\le\Delta_H(C;w)\le V,\qquad
 C\subseteq C'\Longrightarrow \Delta_H(C;w)\le\Delta_H(C';w).
 \tag{ND8}
\]

The bracket need not be positive semidefinite. No projection or matrix order is used. This is the full loss, including the deletion of every pair with a mark in \(C\), and not the exterior-only covariance change.

Write \(B_{\rm nat}=E\Delta_H(C_{\rm nat};w)\), and define \(B_{\rm bare},B_{\rm union}\) with the corresponding components in the same original experiment.

## 2. The finite theorem

In the single-current four-mark law \(\mathbb Q_{H,w}^{(4)}\), set

\[
 \begin{split}
 R_{\rm nat}
  &=M_4\,\mathbb Q_{H,w}^{(4)}
       \{x_1,x_2,x_3,x_4\hbox{ lie in one odd-edge component}\},\\
 R_{\rm bare}
  &=M_4\,\mathbb Q_{H,w}^{(4)}
       \{x_1,x_2,x_3,x_4\hbox{ lie in one positive-count component}\}.
 \end{split}
 \tag{ND9}
\]

The event counts occurrences at their physical vertices. For example, four occurrences at one vertex satisfy the event even when that vertex is isolated. Neither probability is conditioned on the displayed connection event. No independent vacuum is present in ND9.

**Theorem 1 (finite original source average).** Under precisely the assumptions in Section 1,

\[
 \boxed{\quad
 B_{\rm nat}=\frac{K+R_{\rm nat}}{3V},\qquad
 B_{\rm bare}=\frac{K+R_{\rm bare}}{3V}.
 \quad}
 \tag{ND10}
\]

Together with the earlier EFNR23/NW19 union identity, these imply

\[
 \boxed{\quad
 \frac23\delta V\le B_{\rm nat}\le B_{\rm bare}
       \le B_{\rm union}=\delta V,\qquad
 0\le R_{\rm nat}\le R_{\rm bare}\le\frac K2 .
 \quad}
 \tag{ND11}
\]

These conclusions allow disconnected graphs, zero couplings, sparse sources and repeated labels. They do not assert a fixed-endpoint comparison. No lower bound on \(\delta\) independent of the graph or source follows.

### Component factorization in each representation

The calculation can be written once with a representation index \(\rho\). For \(\rho={\rm bare}\), let \(\mathcal Z^A=z^A\), let configurations be integer currents, let their weight be \(\omega\), and let connectivity use positive counts. For \(\rho={\rm nat}\), let \(\mathcal Z^A=Z^A\), configurations be parity edge sets, weights be \(t^\eta\), and connectivity use occupied parity edges. Both have the correlation ratio ND2.

For a connected vertex set \(C\) containing the two marked vertices, define the internal connected activity

\[
 c_{\rho,C}^{ab}
 =\sum_{\substack{q\ {\rm on}\ H[C]\\
                  \partial q=\{a\}\triangle\{b\}\\
                  {\rm support}_\rho(q)\ {\rm connects\ all\ of}\ C}}
                  {\rm wt}_\rho(q).
 \tag{ND12}
\]

The singleton with \(a=b\) is connected by convention. An inadmissible connected activity is zero. If the entire root component is exactly \(C\), its cut edges are absent in the parity representation, and have count zero in the integer representation. The outside configuration has empty boundary. Hence, with \(D=\mathcal V\setminus C\),

\[
 G_H(a,b)\,\mathbb P_{H,\rho}^{ab}(C_a=C)
       =\frac{c_{\rho,C}^{ab}\mathcal Z_{H[D]}^\varnothing}
                    {\mathcal Z_H^\varnothing}.
 \tag{ND13}
\]

For integer currents each cut edge has count zero and weight one, so no cut-edge \(\cosh\) factor appears. For parity currents the cut parity edge is absent and has weight one. The two factorizations use their own complete partitions; a \(\cosh\) factor from the integer representation is not imported into the parity calculation.

The hole variance satisfies the exact identity

\[
 \mathcal Z_{H[D]}^\varnothing V_{H[D]}(w_D)
       =\sum_{i,j\in D}w_iw_j
                \mathcal Z_{H[D]}^{\{i\}\triangle\{j\}}.
 \tag{ND14}
\]

Insert ND13 in the actual pair average and then use ND14. This cancels the exterior vacuum partition:

\[
 \begin{split}
 V\,E_{\mathbb Q^{(2)}}V_{H\setminus C_\rho}(w)
   =\frac1{\mathcal Z_H^\varnothing}
      \sum_{a,b}w_aw_b
       \sum_{C\ni a,b}c_{\rho,C}^{ab}
       \sum_{i,j\notin C}w_iw_j
            \mathcal Z_{H\setminus C}^{\{i\}\triangle\{j\}} .
 \end{split}
 \tag{ND15}
\]

Joining the inside \(ab\)-configuration to the outside \(ij\)-configuration, with an empty cut, gives one configuration of boundary
\(\{a\}\triangle\{b\}\triangle\{i\}\triangle\{j\}\).
The first two marks occupy the component \(C\), and the last two occupy one different component. When \(i\ne j\), they must belong to the same component by the degree-parity argument; when \(i=j\), their common marked component is retained by definition. Additional components with no marks are unrestricted.

Conversely, a four-mark configuration in which \(a,b\) share a component and \(i,j\) share a different component has a unique \(C\), namely the component of \(a\), and restricts to exactly one term of ND15. This is a weight-preserving bijection. There are no allocation multiplicities or factorial corrections: inside, outside and cut edges are disjoint.

### Symmetry of the three pairings, including repeated vertices

Number the four ordered mark slots \(1,2,3,4\). For either representation, every component contains an even number of marked occurrences. Indeed the parity of that number equals the sum of the prescribed vertex source parities in the component, which is zero because no occupied edge leaves it. Repeated marks contribute with their multiplicity to this parity calculation.

Therefore four marked occurrences either lie in one component or occupy two components with two occurrences in each. In the latter case exactly one of the three formal pairings
\((12\mid34),(13\mid24),(14\mid23)\)
matches those two components. Occurrences at one physical vertex cannot be split between different components, so this assertion also covers every repeated-label pattern.

Let \(E_{12|34}\) be the event that the first two slots occupy one component and the last two occupy another. ND15 and its bijection give

\[
 V\,E_{\mathbb Q^{(2)}}V_{H\setminus C_\rho}(w)
          =M_4\,\mathbb Q_{\rho}^{(4)}(E_{12|34}).
 \tag{ND16}
\]

The product \(w_{x_1}w_{x_2}w_{x_3}w_{x_4}\), the parity source, and the configuration weight are unchanged by relabeling the four slots. Summing over all ordered quadruples therefore gives the same mass to each of the three pairing events. Their disjoint union is the complement of the all-four-connected event in ND9. Thus

\[
 3V\,E_{\mathbb Q^{(2)}}V_{H\setminus C_\rho}(w)
             =M_4-R_\rho .
 \tag{ND17}
\]

Subtracting from \(3V^2\) proves ND10. This exact exterior cancellation followed by slot symmetry is the new finite calculation. It would not be valid after fixing the first endpoint pair or using a different profile for the two variance marks.

### The credited union identity and comparison

For clarity, the already published identity can be recovered from the finite complete-component field formula of EFNR14 and NW3. Let \(L_H(tw)=E_He^{tM_w}\). With the original pair-sourced current and independent vacuum,

\[
 \operatorname{Cov}_{H,tw}(\sigma_a,\sigma_b)
   =G_H(a,b)\,
      E_H^{ab,\varnothing}
       \left[\left(\frac{L_{H\setminus C_{\rm union}}(tw)}
                         {L_H(tw)}\right)^2\right].
 \tag{ND18}
\]

All fields in the numerator are restricted to the actual induced complement. At \(t=0\), the first derivatives vanish by spin flip and the second derivative of the squared ratio is \(-2\Delta_H(C_{\rm union};w)\). The second derivative of the covariance is the repeated-label fourth cumulant
\(\kappa_{4,H}(\sigma_a,\sigma_b,M_w,M_w)\).
Consequently

\[
 G_H(a,b)E_H^{ab,\varnothing}\Delta_H(C_{\rm union};w)
       =-\frac12\kappa_{4,H}(\sigma_a,\sigma_b,M_w,M_w).
 \tag{ND19}
\]

Multiplying by \(w_aw_b/V\) and summing proves
\(B_{\rm union}=K/(2V)=\delta V\), exactly EFNR23/NW19. This is an adopted old identity, not a new theorem of this manuscript. Finite analyticity justifies the derivatives; no infinite partition function is differentiated.

The original coupling ND6 and monotonicity ND8 imply
\(B_{\rm nat}\le B_{\rm bare}\le B_{\rm union}\).
Since \(R_\rho\ge0\), ND10 gives the lower bound in ND11. Coupling a four-source current to its own parity gives \(R_{\rm nat}\le R_{\rm bare}\); alternatively this follows by subtracting the two equalities in ND10. Substituting the upper bound for \(B_{\rm bare}\) into ND10 gives \(R_{\rm bare}\le K/2\). No separate connection estimate for this remainder was assumed.

As a simple exact boundary check, on an edgeless graph
\(V=\sum_xw_x^2\), \(K=2\sum_xw_x^4\),
\(R_{\rm nat}=R_{\rm bare}=\sum_xw_x^4\), and all three components are their marked singleton. ND10 and ND11 give
\(B_{\rm nat}=B_{\rm bare}=B_{\rm union}=\sum_xw_x^4/V\).
This verifies the repeated-source sector that would be lost by deleting coincident marks.

## 3. Critical local current laws before complete-component limits

We now fix the genuine nearest-neighbor model on \(\mathbb Z^3\), with every coupling \(\beta_c>0\), zero field, and its prescribed infinite free state \(\mu_c\). We adopt the following precise already paid inputs from P331:

1. Free cubes and common even tori have the same local critical spin limit \(\mu_c\), using critical uniqueness at the scope stated in P331 Section 3.
2. Its reflected-current screen (14) bounds the unnormalized hit mass of an actual **positive sourced-plus-vacuum** component by \(2G_H(x,\theta y)\) on a finite reflection-symmetric graph.
3. Its stated MMS and infrared/sliding inputs imply that the critical reflected correlations tend to zero when the reflecting face recedes; in its notation \(g(r)=G_c(0,re_1)\to0\), and its (17)--(21) provide the explicit compact-source bounds.

The signed-field/Walsh reconstruction in P331 (10)--(14) was read in full. Its deeper primary inputs retain P331's adoption boundary; this manuscript does not claim a new complete review of those papers. Neither an unadopted positive-component localization draft nor an unproved critical one-arm assertion is an input.

Here is a direct construction of the required full integer-count cylinders. Fix any finite even source set \(A\) and a finite edge set \(F\). If \(\mathbf m=(m_e:e\in F)\) is a specified finite count vector, current expansion and deletion of the edges \(F\) give

\[
 \mathbb P_H^A(n_F=\mathbf m)
 =\frac{\prod_{e\in F}J_e^{m_e}/m_e!}{G_H(A)}
 E_H\left[\sigma_{A\triangle\partial\mathbf m}
                  \exp\left(-\sum_{e\in F}J_e\sigma_{e_-}\sigma_{e_+}\right)\right].
 \tag{ND20}
\]

Every spin in the expectation belongs to a fixed finite set. In particular the formula includes positive even counts, and applies to \(A=\varnothing\). Its right side is nonnegative because it equals the original current probability, although it is expressed by a spin expectation with a sign.

Choose a fixed finite parity edge set \(P\) with \(\partial P=A\), for example the symmetric difference of paths joining a pairing of the vertices of \(A\). Put \(t=\tanh\beta_c\) and \(\alpha=t^{|P|}>0\); for \(A=\varnothing\), take \(P=\varnothing,\alpha=1\). Toggling \(P\) bijects even parity graphs and graphs with boundary \(A\), and changes their weight by a factor between \(\alpha\) and \(\alpha^{-1}\). Thus \(G_H(A)\ge\alpha\) once the finite graph contains \(P\). This lower bound also holds in the critical spin limit.

The absolute value of the expectation in ND20 is at most \(\exp(\sum_{e\in F}J_e)\). Its probabilities are therefore dominated uniformly by

\[
 \alpha^{-1}\exp\left(\sum_{e\in F}J_e\right)
                  \prod_{e\in F}\frac{J_e^{m_e}}{m_e!},
 \tag{ND21}
\]

a summable function of the count vector. Local spin convergence, followed by dominated summation, proves total variation convergence of each finite count vector. The limiting cylinders are consistent, define a probability measure on the countable product of edge-count spaces, and have local source parity \(A\). The same calculation identifies the torus and free-cube limits. Independent current products also converge on every finite vector in total variation.

This construction alone is local. The next section proves the component finiteness needed before any nonlocal observable is passed to the limit.

## 4. Critical complete-component finiteness, including four sources

### The positive pair component is screened

Fix marks \(a,b\) in a cube \(\Lambda_N\), keeping \(N,a,b\) fixed. Let
\(D_L=\{x:|x|_\infty<L\}\), \(L\ge2N\).
Work first on the common even tori used in P331 Section 3. If the positive component of \(a\) in a sourced current plus an independent vacuum exits \(D_L\), it hits one of its six face planes. Apply P331 (14) to each plane in that same torus. The second fixed plane of each torus reflection remains part of the argument. After the local count limit ND20 and P331's MMS comparison,

\[
 \mathbb P_c^{ab,\varnothing}
      (C_a(n+n^0)\not\subset D_L)
 \le
 \min\left\{1,\frac{12\,g(2(L-N))}{G_c(a,b)}\right\}.
 \tag{ND22}
\]

The event in question is a finite-edge event: a path exiting \(D_L\) has a first face hit using only edges in \(\Lambda_L\). Thus its passage from the torus uses only ND20 and presumes no component tightness. For repeated \(a=b\), the source is empty and \(G_c(a,a)=1\); this gives the same screen for the root component of two independent vacuum currents.

The right side tends to zero as \(L\to\infty\). Therefore the positive sourced-plus-vacuum root component is finite almost surely. Its native and bare subcomponents are finite as well. At fixed \(a,b\) this proves precisely the finiteness needed for the pair deletion experiment.

### A separate finite-source argument for the four-mark remainder

Retaining \(R_\rho\) as an actual infinite-volume four-source connection weight requires more than convergence of the pair deletion means. We give that additional argument explicitly.

Let \(A\) be any fixed finite even source set and choose \(P,\alpha\) as above. Conditional on a current's parity, all its edge counts are independent, with the original even or odd factorial law on each edge. Toggling \(P\) changes no parity or conditional count law outside \(P\). Its weight ratio and the actual source normalizer imply that, for every nonnegative function \(F\) of the counts outside \(P\),

\[
 E_H^A F(n_{\mathcal E\setminus P})
       \le\frac{\alpha^{-1}}{G_H(A)}
                 E_H^\varnothing F(n_{\mathcal E\setminus P})
       \le\alpha^{-2}E_H^\varnothing F(n_{\mathcal E\setminus P}).
 \tag{ND23}
\]

To verify the first inequality, write a source parity graph as \(\eta=\zeta\triangle P\), with \(\partial\zeta=\varnothing\). Then its unnormalized weight is at most \(\alpha^{-1}t^\zeta\), its outside conditional-count expectation equals that of \(\zeta\), and division by \(Z_H^A=G_H(A)Z_H^\varnothing\) gives exactly ND23. All counts on \(P\) have been integrated out; no bounded density between incompatible full source-parity laws is asserted.

The same inequality holds after adjoining an independent vacuum current. Let \(K_P\) be the finite set of endpoints of edges in \(P\), let \(v\) be fixed, and take \(D_L\) to contain \(K_P\cup\{v\}\). Replace all edges of \(P\) by deterministically open edges. This can only increase a positive-current component. Under a double-vacuum comparison, any component that exits after adding these edges contains a double-vacuum component rooted at one of \(K_P\cup\{v\}\) which itself exits: along an exiting path use the last vertex incident to \(P\), or \(v\) if the path never uses \(P\). ND23 therefore gives, first in finite graphs and then on its finite exit event,

\[
 \mathbb P_c^{A,\varnothing}
      (C_v(n^A+n^0)\not\subset D_L)
 \le\alpha^{-2}
       \sum_{x\in K_P\cup\{v\}}
          \mathbb P_c^{\varnothing,\varnothing}
              (C_x(n^1+n^2)\not\subset D_L).
 \tag{ND24}
\]

Each term tends to zero by ND22 with repeated source \(x=x\). Thus every fixed-root component under \(\mathbb P_c^{A,\varnothing}\) is finite almost surely. Countability gives the assertion simultaneously for all vertices. Removing the second current also proves finiteness of every positive component of the single \(A\)-source current, hence of all its odd components.

This applies to all repeated-label four-mark source sets \(A(\mathbf x)\), including \(A=\varnothing\). The constant \(\alpha^{-2}\) may be large and depends on the fixed source paths. It is used only at fixed marks. No source-uniform growing four-mark localization rate follows from this argument.

### Laws of the whole marked components

Let \(H_m\) be free cubes increasing to \(\mathbb Z^3\). For fixed marks and a prescribed finite component vertex set \(C\), the event that \(C\) is the **entire** component is a finite-edge event: its internal support is connected, and every incident cut edge is absent in the relevant support. Integer count-zero cuts and parity-even cuts are kept distinct. Local finiteness of the lattice makes the determining edge set finite. ND20 proves convergence of the probability of every such event.

The limiting law has total mass one on the countable set of finite components by ND22--24. Pointwise convergence of all atoms on a countable space, with limiting total mass one, implies total variation convergence: choose a finite collection of atoms carrying all but an arbitrarily small limiting mass and pass the finite sum first. Thus the laws of the entire component vertex sets converge in total variation.

The same proof retains the marks, all internal odd edges, or all internal integer counts in any prescribed finite collection of marked components. Such complete records still form a countable space; each atom is a finite-count event including its cut conditions. In particular it gives joint convergence of \((C_{\rm nat},C_{\rm bare},C_{\rm union})\) in the original coupled pair experiment. For a four-source current it gives joint convergence of the components containing all four occurrences. Therefore the all-four-connected events in ND9 converge in their actual original four-mark laws. They are not identified merely from the scalar value of ND10.

## 5. Genuine induced-hole variances and summable source passage

For a fixed finite \(C\subset\mathbb Z^3\), let
\(G_c^{\,\mathbb Z^3\setminus C}\)
be the free two-point limit on the actual induced hole graph. It exists by ordinary GKS exhaustion. No uniqueness theorem for every hole graph is needed: the free limit is the defined one.

For \(0\ne w\in\ell^1(\mathbb Z^3)\), \(w\ge0\), put

\[
 \begin{split}
 V_c(w)&=\sum_{i,j}w_iw_jG_c(i,j),\\
 \Delta_c(C;w)
    &=V_c(w)-
       \sum_{i,j\notin C}w_iw_j
                          G_c^{\,\mathbb Z^3\setminus C}(i,j).
 \end{split}
 \tag{ND25}
\]

All ordered sums converge absolutely, since every correlation is at most one and \(\sum_iw_i<\infty\). Domain comparison gives
\(0\le\Delta_c(C;w)\le V_c(w)\).
For fixed \(C\), original and hole free correlations converge pointwise under \(H_m\). The summable majorant \(w_iw_j\) gives

\[
 V_{H_m}(w|_{H_m})\longrightarrow V_c(w),\qquad
 \Delta_{H_m}(C;w|_{H_m})\longrightarrow\Delta_c(C;w).
 \tag{ND26}
\]

At fixed source, every finite-volume loss is bounded by \(V_c(w)\). Combine ND26 on a finite collection of component sets with the total variation convergence in Section 4; bound the complementary probability by this common constant. This proves convergence of the actual loss expectation for every fixed pair of marks. It is a bounded finite-set argument, not an exchange of a local current limit with a nonlocal hole observable.

The full source mixture is equally explicit. At fixed \(w\), all second and fourth spin moments converge because \(|M_w|\le\|w\|_1\), and each can also be expanded into its absolutely convergent ordered mark sum. Their positive normalizers converge. The pair and four-mark priors in ND4 converge in total variation on their countable tuple spaces. For a finite source cutoff \(S\), conditioning that all marks lie in \(S\) gives exactly the original source \(w1_S\) experiment on the **same** graph, with probabilities

\[
 \pi^{(2)}_{H,w}\{a,b\in S\}
       =\frac{V_H(w1_S)}{V_H(w)},\qquad
 \pi^{(4)}_{H,w}\{\mathbf x\in S^4\}
       =\frac{E_HM_{w1_S}^4}{E_HM_w^4}.
 \tag{ND27}
\]

Source restriction in ND27 deletes no edge. These exact ratios tend to one as \(S\uparrow\mathbb Z^3\), first at fixed infinite source or uniformly over sufficiently large outer cubes for that fixed source. For a quantitative elementary domination, writing \(W=\|w\|_1\), \(h=w-w1_S\), the nonnegative coefficient expansions give

\[
 \begin{split}
 0&\le V_H(w)-V_H(w1_S)\le2W\|h\|_1,\\
 0&\le E_HM_w^4-E_HM_{w1_S}^4\le4W^3\|h\|_1,\\
 0&\le\Delta_H(C;w)-\Delta_H(C;w1_S)
                              \le2W\|h\|_1 .
 \end{split}
 \tag{ND28}
\]

The same bounds hold in the infinite original and hole free limits. For the last inequality use the entrywise loss kernel in ND7, which lies between zero and one. Thus source-tail restoration also controls the loss functional itself, in addition to the mark prior.

For each fixed cutoff there are finitely many source tuples, so Section 4 gives their full marked-component convergence. Then ND27--28 restore the countable source with an arbitrarily small error. This completes the pair expectation passage and the separate four-mark connection passage. In particular the infinite \(R_{\rm nat},R_{\rm bare}\) are genuinely
\(E_cM_w^4\) times the original infinite four-mark connection probabilities, not formal remainders defined only by rearranging a mean-loss identity.

**Theorem 2 (actual critical state, fixed summable source).** For the prescribed critical nearest-neighbor free state on \(\mathbb Z^3\), and every fixed \(0\ne w\in\ell^1\), \(w\ge0\), use its actual pair and four-mark priors, the infinite currents constructed above, and the full induced-hole variance ND25. All marked components needed here are finite almost surely. The complete marked-component laws and their deletion means are limits of their genuine free-cube counterparts. Equations ND10 and ND11 hold exactly with the corresponding infinite-state quantities.

**Proof.** Sections 3--4 identify the original local count laws and prove finiteness before whole-component convergence. ND25--28 pass the actual losses and both source priors. The second and fourth spin moments converge at the fixed source, hence \(V,M_4,K\) converge, and \(V>0\). Pass the finite identities ND10, ND19 and inequalities ND11. The separate four-source argument identifies the resulting remainders with ND9. \(\square\)

The same fixed-source conclusion holds for \(0<\beta<\beta_c\). One may use the existing EFNR18--20 subcritical component proof in place of the critical screen: its one-visit identity bounds the expected pair-union component size by \(\chi(\beta)/G_\beta(a,b)<\infty\). For repeated sources it bounds a double-vacuum component, so ND23--24 give the four-source extension at this fixed \(\beta\). The local count and source-tail arguments remain unchanged. Constants are not asserted uniform as \(\beta\uparrow\beta_c\).

For the full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), every fixed real \(R\ge1\) is an allowed summable source, with its complete original normalizer. Compact smooth lattice sources and nonnegative Schwartz profiles at each fixed scale are also included whenever their lattice restriction is nonzero. The scale \(R\) may subsequently vary in the resulting exact identities. This does not exchange component exhaustion with a growing source scale. A simultaneous approximation by free boxes would need its own uniform component and hole-loss budgets. HF107 already supplies quantitative source tails and native parity localization at its stated scope; its upper-coupling schedule is not imported as a positive-union hole-loss theorem here.

## 6. What the bridge proves, and what the source average excludes

At any of the finite or fixed-source infinite settings above,

\[
 \frac23\delta
   \le E\frac{\Delta(C_{\rm nat};w)}{V}
   \le E\frac{\Delta(C_{\rm bare};w)}{V}
   \le E\frac{\Delta(C_{\rm union};w)}{V}
   =\delta.
 \tag{ND29}
\]

Thus a positive lower bound for either original native or bare normalized **mean full deletion loss** is equivalent, up to these constants, to a positive Binder-deficit bound under the same profile and model. Establishing such a lower bound remains the original analytic problem. The theorem also makes vanishing of either mean equivalent to vanishing of \(\delta\). In the latter case Markov's inequality gives vanishing loss in probability in each stated original pair experiment. It gives no rate without a rate for that mean, and no control of inverse moments near zero.

Every nonzero fixed source still has a positive unnormalized deficit. Indeed the pair sectors \(a=b=x\) have mass \(w_x^2/V\), their component contains \(x\), and \(\Delta\ge w_x^2\). The old union identity therefore gives
\(K\ge2\sum_xw_x^4>0\).
This is compatible with \(\delta\to0\) on a growing source: the bound is not a scale-independent normalized floor.

The fixed-endpoint sparse comb in the [separate tree calculation](../input/fixed-pair-tree-deletion-comparison-formation.md), formed by /root/even_source_review/bare_union_obstruction, has an unbounded ratio of union to bare expected losses. It uses actual full integer currents on finite induced nearest-neighbor trees, fixed positive coupling, and a sparse nonnegative variance profile. The selected pair has a very small mass in the original profile-weighted source law. That example excludes a fixed-pair replacement for ND29 and does not refute ND29. It is not an exhaustion of the full critical lattice, nor an actual full-Gaussian critical counterexample. The same note separately proves a Gaussian-profile comparison on its restricted tree family.

## 7. An explicit change of measure for the original inverse-loss row

The LNR row is rooted at \(0\) and weighted by susceptibility. It is not the pair law ND5. The exact distinction can be retained without losing all useful information.

Fix \(0<\beta<\beta_c\), a nonnegative summable \(w\) with \(w_0>0\), and assume \(w_y>0\) whenever \(G_\beta(0,y)>0\). Let \(V=E_\beta M_w^2\), \(K=3V^2-E_\beta M_w^4>0\), and let \(C_*>0\), \(\lambda_*>0\) be stated deterministic normalizations. In the original pair-plus-vacuum law \(Q=\mathbb Q_{\beta,w}^{(2)}\otimes\mathbb P_\beta^\varnothing\), put
\(r(C)=\Delta_\beta(C;w)/C_*\).
The normalized susceptibility law \(\nu_0\) fixes the first mark at \(0\), samples \(y\) with probability \(G_\beta(0,y)/\chi(\beta)\), and then samples those same original currents. Its density on the common marked-current space is

\[
 p(a,b,n,n^0):=\frac{d\nu_0}{dQ}
       =\mathbf1_{\{a=0\}}\frac{V}{\chi(\beta)w_0w_b}.
 \tag{ND30}
\]

Its \(Q\)-expectation is exactly one. In particular

\[
 \mathcal J
 :=\frac1{\lambda_*}\sum_yG_\beta(0,y)
          E_\beta^{0y,\varnothing}r(C_0)^{-1/2}
  =\frac{V}{\lambda_*w_0}
        E_Q\left[\frac{\mathbf1_{\{a=0\}}}{w_b\sqrt{r(C_a)}}\right].
 \tag{ND31}
\]

The factor \(1/w_b\) is unbounded for the full Gaussian source, so it cannot be silently discarded or treated as a uniform comparison constant. Finite support would fail absolute continuity for omitted positive-correlation endpoints; that case would require a separate row-tail term and is not asserted in ND30.

There is an honest lower consequence. For any \(r>0\), Hölder gives

\[
 E_Qp^{2/3}
   =E_Q\left[(p/\sqrt r)^{2/3}r^{1/3}\right]
   \le (E_Q[p/\sqrt r])^{2/3}(E_Qr)^{1/3}.
 \tag{ND32}
\]

Under the current law, \(r>0\) because the positive-weight root lies in the deleted component. On the rooted row it is at least \(w_0^2/C_*\), so the row is finite at fixed subcritical parameters. The earlier union identity gives \(E_Qr=K/(2VC_*)\), while ND30 gives

\[
 E_Qp^{2/3}
    =w_0^{1/3}V^{-1/3}\chi(\beta)^{-2/3}
                   \sum_yw_y^{1/3}G_\beta(0,y).
 \tag{ND33}
\]

The last sum is finite since \(w\) is bounded and \(\chi(\beta)<\infty\). Combining ND31--33 yields

\[
 \boxed{\quad
 \mathcal J\ge
   \frac1{\lambda_*}\sqrt{\frac{2C_*w_0}{K}}\,
       \left(\sum_yw_y^{1/3}G_\beta(0,y)\right)^{3/2}.
 \quad}
 \tag{ND34}
\]

For the exact LNR quantities \(w=w_R\), \(w_0=1\),
\(C_*=C_R\), \(\lambda_*=\lambda_R=C_R/W_R\),
\(\beta=\beta_R(s)\), and \(\epsilon_R(s)=K_{\beta,R}/(2C_R^2)\), this becomes

\[
 \mathcal J_R(s)\ge
 \frac{\left(\sum_y w_R(y)^{1/3}G_{\beta_R(s)}(0,y)\right)^{3/2}}
             {\lambda_R\sqrt{\epsilon_R(s)C_R}}.
 \tag{ND35}
\]

This is a generic Hölder lower requirement using the old union mean and an explicit change of measure. It is not counted as a new native-to-LNR transfer or as the missing inverse-loss upper estimate. A mean loss does not bound an inverse loss from above: variables with a fixed positive mean can put progressively smaller positive values on a set of positive probability, making their inverse square-root means diverge. That elementary fact is a scope explanation, not an Ising counterexample. Any usable LNR upper estimate still needs control of its own small-loss sector and endpoint weights.

## 8. Bounded deduplication and direct sources

The following mathematical bodies were read in full for this continuation. This is a bounded comparison, not a repository-wide or literature-wide priority assertion. The separate metadata file records exact local and retrieved identities and roles.

| Source | Exact relationship to this manuscript |
| --- | --- |
| [EFNR](https://github.com/TheorySwampland/ising-model/blob/e4236609a078861347aefa98b074bdb254950c81/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), especially EFNR3--4, 14, 18--24 | Full versus exterior loss, original full-current component identity, repeated-root source convention, fixed-subcritical complete-component passage, and the old exact union loss. |
| [P335 NW](https://github.com/TheorySwampland/ising-model/blob/b883edded72866a889c6f40cf63433a7aad4c704/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md), NW18--19 | Prior source-averaged union covariance/deletion identity. The infinite section keeps its explicitly finite-exhaustion scope. ND19's union formula is credited here. |
| [P331 localization](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), (3)--(7), (10)--(23) | Earlier exact parity-component factorization and deterministic deletion-variance/hit comparison; the actual positive pair-current reflected hit screen (14), common-torus passage, critical uniqueness, MMS and infrared/sliding inputs. The present finite mean identity is not a new claim for P331's deterministic-hole inequality. |
| [P32 native pairing](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md), (3), (8), and its critical passage | Earlier \(2\delta/3\) direct-intersection comparison for two independent sourced native components, with a four-source allocation remainder. Its observable and two-current allocation measure differ from the one-component induced-hole mean and single-current remainder in ND9--17. Its external no-infinite-path input is not needed for the direct P331-based proof above. |
| [BA](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/averaged-vacuum-loss-calibration.md), BA2, BA10 and Section 7 | A sixth-degree source polynomial built from double-vacuum squared losses and a deletion generator, with bounded exact finite calculations. It is a different quantity from the quadratic source-homogeneous mean \(B_{\rm nat}\) or \(B_{\rm bare}\). Its nonnegativity problem is not resolved by ND10. |
| [FB](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/forest-native-projection-binder-identity.md), FB2--3, FB9 | Exact hard spin-prediction identities on deterministic finite forests. Hard prediction is a different observable from full induced-hole variance, and the present proof allows arbitrary finite cyclic graphs. |
| [HF107](https://github.com/TheorySwampland/ising-model/blob/389f475becfdae45a11832189797d917a81ed517/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-upper-coupling-free-box-window.md), HF7--16 and HF18--20 | Prior parity inside-record comparison, exact source-tail normalization, full Gaussian/Schwartz tails and spin-moment passage at its stated schedules. Fixed-source ND25--28 need only summability; no new HF schedule is claimed. |
| [LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), LNR4--7 and LNR13--14 | The actual root-susceptibility inverse-loss row, its critical normalization at subcritical coupling, and its previously paid lower requirements. ND30--35 expose the exact measure change and do not supply its upper premise. |

The exact finite identities ND10 and their arbitrary-graph induced-hole remainder are the bounded new claim supported by the convergent formation record. Sections 3--5 supply a complete current and hole passage from the named adopted critical inputs, including the separate four-source event obligation. None of these statements proves a positive critical loss floor, a fixed normalization power, full scaling-law uniqueness, non-Gaussianity, or the OS/Möbius/SCT target. No numerical current cutoff, graph search, simulation, formal checker or primary-paper proof assistant was used. File operations in this continuation serve source recovery, drafting and identity bookkeeping.

This body is an author candidate. A finite-support check or source-reading message received during its preparation is not a complete independent review of this whole body, and no author acceptance is asserted before such a review is received and read.
