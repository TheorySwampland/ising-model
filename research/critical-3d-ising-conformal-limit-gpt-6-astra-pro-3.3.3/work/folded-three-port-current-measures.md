# Three-port reflected defects under native current laws

Date: 2026-10-06. Derivation by peer_capacity_refresh, with independent checks of the component normalizers and central-domain recoloring from root. The internal connected-support switch in §4 was also independently confirmed by reflected_multipoint.

**Results:** the three-port reflected defect admits the exact source-current decomposition (9). Its folded record weights are obtained from ordinary independent double-current component laws by the factor \(\Xi_C\) in (3). This factor is both a normalized central-domain spin correlation and the reciprocal of an explicit current parity-compatibility probability. Moreover, \(\Xi_C\) has no bound uniform over records and volume, even in full three-dimensional nearest-neighbor boxes at any fixed finite \(J>0\): (24) gives growth exponential in the interface area.

The resulting measurable comparison (13) is a precise remaining averaging target. No sign of the full matching-reflection defect is proved or refuted here. No current or spin enumeration was performed.

## 1. Finite setup and the frozen input

Use a finite zero-field ferromagnet \(G\), with finite reflection-invariant couplings, a fixed-vertex separator \(H\), and strict halves \(V_+,V_-\). There are no edges between the strict halves. Put \(u\in V_+\), \(u'=\theta u\), and \(P=\{a,b,c\}\subset V_+\setminus\{u\}\), with distinct ports. A bond reflection with matching cross edges is put in this form by the exact mid-edge subdivision already proved in [dobrushin-folded-domain-source-weights.md](dobrushin-folded-domain-source-weights.md).

Write

\[
Z_A(F)=\sum_{\partial n=A}w_F(n),\qquad
g_A^F=\frac{Z_A(F)}{Z_0(F)},\qquad
\mu_A^F(n)=\frac{w_F(n)\mathbf 1_{\{\partial n=A\}}}{Z_A(F)}.
\]

The partition functions here are the current partition functions, equivalently the spin partition functions with normalized counting measure. No factors \(2^{|V|}\) are suppressed in comparisons between different vertex sets.

Normalized source laws are used only when their source partition functions are positive. This holds for the sources used below in connected finite nearest-neighbor boxes at \(J>0\). The unnormalized identities remain valid with zero couplings; any displayed quotient at a zero source partition function is replaced by its unnormalized identity.

For a single current let \(\widehat C\) be the component of \(u\) in \(n+\theta n\), and let \(\mathcal N=\{\widehat C\subset V_+\}\). For the independent double-current law

\[
\mathbf Q_A^F=\mu_A^F\otimes\mu_0^F,
\]

let \(\mathcal C\) denote the ordinary component of \(u\) in the sum of these two independent currents. These are different component constructions.

For a possible positive-half record \(C\), define

\[
E_C=G[V\setminus C],\qquad
\theta E_C=G[V\setminus\theta C],\qquad
D_C=G[V\setminus(C\cup\theta C)].
\tag{1}
\]

For \(A,B\subset C\), let

\[
\mathcal B_C(A,B)=
\sum_{\substack{\partial n_1=A,\ \partial n_2=B\\
\operatorname{supp}(n_1+n_2)\text{ connects all of }C}}
w_{G[C]}(n_1)w_{G[C]}(n_2),
\qquad
\mathcal B_C(A)=\mathcal B_C(A,\varnothing).
\tag{2}
\]

The frozen input proves the exact folded record weights by forcing all crossings of \(C\) and \(\theta C\) to have zero count. Its source-exact formula, including the common vacuum record law, was independently reviewed in [review-dobrushin-folded-domain-source-weights.md](review-dobrushin-folded-domain-source-weights.md). The relevant artifacts in the published batch 4917f7f63baff400de514b9d6f4afb640214d2d9 are:

| Input | Git blob | Actual use here |
| --- | --- | --- |
| dobrushin-folded-domain-source-weights.md | f6e4b2de0ac3551aa94bf2c78d86015f0beff567 | Complete finite folded identities and record factorization |
| review-dobrushin-folded-domain-source-weights.md | a5997a27b07099450f8bd9166bf529e9a05a770b | Checked parity localization of the record bracket |

## 2. A common factor relating folded and independent-current records

For a connected positive-weight record \(C\subset V_+\) containing \(u\), put

\[
\boxed{\displaystyle
\Xi_C=
\frac{Z_0(G)Z_0(D_C)}
{Z_0(E_C)Z_0(\theta E_C)}
=\frac{Z_0(G)Z_0(D_C)}{Z_0(E_C)^2}.
}
\tag{3}
\]

Reflection invariance gives the second equality. This factor depends on the domain and its couplings, but not on the source set placed inside \(C\).

**Proposition 1.** If an even source set \(A\) is contained in \(C\), then

\[
\boxed{\displaystyle
\mu_A^G(\mathcal N,\widehat C=C)
=\Xi_C\,\mathbf Q_A^G(\mathcal C=C).
}
\tag{4}
\]

For the left side, the exact folded record has the two inside restrictions with sources \(A,0\), and one vacuum restriction on \(D_C\). Its probability is

\[
\frac{\mathcal B_C(A)Z_0(D_C)}{Z_A(G)}.
\]

For the right side, the ordinary root component in two independent currents has no crossing counts through \(C\). Both exterior currents are vacuum because all sources are inside \(C\). Its probability before multiplication by \(\Xi_C\) is

\[
\frac{\mathcal B_C(A)Z_0(E_C)^2}{Z_A(G)Z_0(G)}.
\]

Their ratio is exactly (3). This proves (4) with every normalizer retained.

The condition \(A\subset C\) matters. For example, let \(A=\{u,a,b,c\}\) and \(C\cap P=\{p\}\), with \(\{q,r\}=P\setminus\{p\}\). The corresponding weights are

\[
\frac{\mathcal B_C(up)Z_{qr}(D_C)}{Z_A(G)}
\quad\text{and}\quad
\frac{\mathcal B_C(up)Z_{qr}(E_C)Z_0(E_C)}
{Z_A(G)Z_0(G)}.
\]

Consequently, when \(g_{qr}^{E_C}>0\),

\[
\mu_A^G(\mathcal N,\widehat C=C)
=\Xi_C\,\frac{g_{qr}^{D_C}}{g_{qr}^{E_C}}\,
\mathbf Q_A^G(\mathcal C=C).
\tag{5}
\]

If the exterior denominator vanishes, both displayed record weights vanish, and the unnormalized formulas apply. A positive pair-source record can still exist in that case, so the positive singleton budget below must not be divided by \(g_{qr}^{E_C}\).

Equation (4) gives a finite source measure identity. It is not a stochastic ordering of complete current configurations. The factor \(\Xi_C\) will be shown to be at least one, and it can be large.

## 3. The complete three-port decomposition

Put

\[
f_u=g_{\{u,a,b,c\}}^G,\qquad h_p=G_{qr}^G
\quad(\{q,r\}=P\setminus\{p\}),
\]

\[
\mathscr D(x;P)=\sum_{p\in P}G_{xp}^G h_p-g_{\{x\}\cup P}^G,
\qquad
\mathcal W=\mathscr D(u;P)-\mathscr D(u';P).
\tag{6}
\]

Folded switching gives the source-normalized differences

\[
G_{up}-G_{u'p}=G_{up}\mu_{up}^G(\mathcal N),
\qquad
f_u-f_{u'}=f_u\mu_{\{u,a,b,c\}}^G(\mathcal N).
\tag{7}
\]

In every pair-source law \(\mathbf Q_{up}^G\), the root component contains \(p\). Define \(\mathcal H_j=\{\mathcal C\subset V_+,\ |\mathcal C\cap P|=j\}\) under whichever source law appears in the expectation. Define four nonnegative quantities:

\[
\begin{aligned}
L_1&=\sum_{p\in P}G_{up}\,
\mathbb E_{\mathbf Q_{up}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\mathcal H_1}
\big(h_p-g_{qr}^{D_{\mathcal C}}\big)\right],\\
L_2&=\sum_{p\in P}G_{up}h_p\,
\mathbb E_{\mathbf Q_{up}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\mathcal H_2}\right],\\
M&=\sum_{p\in P}G_{up}h_p\,
\mathbb E_{\mathbf Q_{up}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\mathcal H_3}\right],\\
T&=f_u\,
\mathbb E_{\mathbf Q_{\{u,a,b,c\}}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\mathcal H_3}\right].
\end{aligned}
\tag{8}
\]

The induced-domain correlation in \(L_1\) is defined because its other two ports are in \(D_{\mathcal C}\). GKS gives \(h_p\ge g_{qr}^{D_{\mathcal C}}\).

**Proposition 2.** The exact reflected defect is

\[
\boxed{\mathcal W=L_1+L_2+M-T.}
\tag{9}
\]

To verify this directly, first multiply each folded pair record by its spectator \(h_p\). By (4), that contribution is \(G_{up}h_p\Xi_C\mathbf Q_{up}^G(\mathcal C=C)\). The full four-source folded record is nonzero only if \(|P\cap C|\) is odd. When \(P\cap C=\{p\}\), its unconditioned spin weight is \(\mathcal B_C(up)Z_{qr}(D_C)/Z_0(G)\). Subtracting it from the pair record leaves exactly the \(L_1\) summand. A two-port record has zero four-source weight and contributes to \(L_2\). When all three ports lie in \(C\), (4) converts its subtracted weight to the \(T\) summand; its three positive pair terms form \(M\). Empty-port records contribute zero.

The even two-port contribution \(L_2\) is part of the identity and has not been discarded. Also,

\[
0\le T=f_u\,\mu_{\{u,a,b,c\}}^G
(\mathcal N,\ P\subset\widehat C)
\le f_u-f_{u'}\le f_u.
\tag{10}
\]

Thus \(T\) is a genuine source-weighted mass. A vacuum probability of a large folded component is not its normalization.

### A routing event for the positive domain gaps

For a recorded \(C\) and a spectator pair \(q,r\), draw independently

\[
\eta\sim\mu_{qr}^G,\qquad \zeta\sim\mu_0^{D_C},
\]

and let \(\mathcal F_{qr}^{D_C}\) be the event that \((\eta+\zeta)|_{E(D_C)}\) contains a subcurrent with sources \(\{q,r\}\). The event is declared false when either endpoint is outside \(D_C\). When both endpoints are in \(D_C\), it is the ordinary connection event \(q\leftrightarrow r\) inside that restricted total. Localized switching yields

\[
\mathsf r_{qr}(C):=
(\mu_{qr}^G\otimes\mu_0^{D_C})(\mathcal F_{qr}^{D_C})
=\frac{g_{qr}^{D_C}}{G_{qr}^G}
\qquad(q,r\in D_C).
\tag{11}
\]

Indeed, switching a \(qr\) subcurrent inside \(D_C\) transforms the restricted input sum into sectors \(0\) on \(G\) and \(qr\) on \(D_C\), where the event is automatic. The ratio of the unnormalized masses is

\[
\frac{Z_0(G)Z_{qr}(D_C)}{Z_{qr}(G)Z_0(D_C)}.
\]

This also proves (11) when \(Z_{qr}(D_C)=0\): the unnormalized switched sum is zero, with no need to introduce a normalized source law on that disconnected domain.

Drawing this pair after \(C\) is recorded defines a finite probability kernel; it does not posit a common independent spectator current for all possible domains simultaneously. Equation (8) now gives

\[
L_1+L_2+M
=\sum_{p\in P}G_{up}h_p
\mathbb E_{\mathbf Q_{up}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\{\mathcal C\subset V_+\}}
\big(1-\mathsf r_{qr}(\mathcal C)\big)\right].
\tag{12}
\]

For a singleton record the failure probability is its domain gap. For a two-port or three-port record, at least one spectator endpoint is outside the central domain, so that failure probability is one.

The full reflection inequality is therefore equivalent to the measurable, fully normalized comparison

\[
\boxed{\displaystyle
f_u\mathbb E_{\mathbf Q_{\{u,a,b,c\}}^G}
[\Xi_{\mathcal C}\mathbf 1_{\mathcal H_3}]
\ \stackrel{?}{\le}\
\sum_{p\in P}G_{up}h_p
\mathbb E_{\mathbf Q_{up}^G}\!\left[
\Xi_{\mathcal C}\mathbf 1_{\{\mathcal C\subset V_+\}}
(1-\mathsf r_{qr}(\mathcal C))\right].
}
\tag{13}
\]

Every quantity is a source-current expectation or a specified conditional current event. Establishing an injection or another comparison between these finite measures remains necessary.

## 4. A single normalized law for the all-three-port records

If \(T>0\), define a probability measure on the three-port records by

\[
\pi_3(C)=
\frac{\Xi_C\mathbf Q_{\{u,a,b,c\}}^G(\mathcal C=C)}
{\mathbb E_{\mathbf Q_{\{u,a,b,c\}}^G}
[\Xi_{\mathcal C}\mathbf 1_{\mathcal H_3}]}
\mathbf 1_{\{C\subset V_+,\ P\subset C\}}.
\tag{14}
\]

By (4), this is also the law of \(\widehat C\) under \(\mu_{\{u,a,b,c\}}^G\), conditioned on \(\mathcal N\) and all three ports being in \(\widehat C\). It is not the vacuum record law.

For every such record, set \(r_p(C)=\mathcal B_C(up)/\mathcal B_C(uabc)\). All these denominators are positive on connected positive-coupling records. The pair and four-source record normalizers give

\[
\boxed{\displaystyle
\mathcal W=L_1+L_2+
T\left(\mathbb E_{\pi_3}\!\left[\sum_{p\in P}h_pr_p(C)\right]-1\right).
}
\tag{15}
\]

If \(T=0\), no positive three-port record contributes to \(M\) either, and (9) reduces to \(L_1+L_2\).

There is a legal internal switching interpretation of \(r_p\). Let \(\mathcal K_C\) be the event that the support of two currents on \(G[C]\) connects all vertices of \(C\). On this event \(q,r\) are connected, so the usual \(qr\) switch preserves \(\mathcal K_C\) and gives

\[
\mathcal B_C(uabc,0)=\mathcal B_C(up,qr).
\]

Consequently

\[
\boxed{\displaystyle
r_p(C)=
\frac{1}{g_{qr}^{G[C]}}\,
\frac{(\mu_{up}^{G[C]}\otimes\mu_0^{G[C]})(\mathcal K_C)}
{(\mu_{up}^{G[C]}\otimes\mu_{qr}^{G[C]})(\mathcal K_C)}.
}
\tag{16}
\]

The connectivity event is the same, but its two source laws differ. No replacement by an ordinary conditional Ising moment is involved.

For the three-arm tree in the frozen manuscript, this formula gives \(r_p=t^{2m}\); the ratio of the two connectivity probabilities in (16) is \(t^{4m}\). The all-three-port bracket is strictly negative when \(t^{2m}<1/3\), even with its true spectators bounded by one. Thus a pointwise lower bound on \(\sum_p h_pr_p\) remains unavailable.

Switching \(qr\) between one internal current and a newly added full-graph spectator changes the union of the original two internal currents. It can change the old root record \(C\), its central complement, and \(\Xi_C\). Such a switch cannot retain \(\mathcal K_C\) or the old weight factor without an additional argument. Formula (16) identifies exactly the internal switch that is valid and the missing comparison between its two measures.

## 5. The factor \(\Xi_C\) as a central-domain spin correlation

For a spin configuration on \(D_C\), define

\[
\Phi_C(\sigma_{D_C})=
2^{-|C|}\sum_{\sigma_C}
\exp\!\left(
\sum_{\{x,y\}\subset C}J_{xy}\sigma_x\sigma_y+
\sum_{\substack{x\in C\\y\in D_C}}J_{xy}\sigma_x\sigma_y
\right),
\tag{17}
\]

where sums are over graph edges. Define \(\Phi_{\theta C}\) in the same way. There are no \(C\)-to-\(\theta C\) edges, so direct spin summation gives

\[
\begin{aligned}
Z_0(G)&=Z_0(D_C)\langle\Phi_C\Phi_{\theta C}\rangle_{D_C},\\
Z_0(\theta E_C)&=Z_0(D_C)\langle\Phi_C\rangle_{D_C},\\
Z_0(E_C)&=Z_0(D_C)\langle\Phi_{\theta C}\rangle_{D_C}.
\end{aligned}
\]

Thus

\[
\boxed{\displaystyle
\Xi_C=
\frac{\langle\Phi_C\Phi_{\theta C}\rangle_{D_C}}
{\langle\Phi_C\rangle_{D_C}\langle\Phi_{\theta C}\rangle_{D_C}}
=1+
\frac{\operatorname{Cov}_{D_C}(\Phi_C,\Phi_{\theta C})}
{\langle\Phi_C\rangle_{D_C}\langle\Phi_{\theta C}\rangle_{D_C}}.
}
\tag{18}
\]

The expectations are in the ordinary free zero-field Ising law on the central domain. Expanding the edge factors and summing over \(C\) shows that \(\Phi_C\) is an even spin polynomial with nonnegative Fourier coefficients. The same holds for \(\Phi_{\theta C}\). GKS applied coefficient by coefficient therefore gives nonnegative covariance in (18), hence \(\Xi_C\ge1\).

This use of GKS does not require either function to be increasing in the coordinatewise spin order. A positive even function is not in general an increasing observable, so an unqualified FKG argument would not justify the sign.

## 6. The reciprocal factor is a precise parity-compatibility probability

There is also an independent current interpretation of (3). Fix \(C\), and sample

\[
n\sim\mu_0^G,\qquad m\sim\mu_0^{D_C}
\]

independently, extending the second current by zero outside \(D_C\). Put \(M=n+m\). Let \(I_C\) consist of every edge incident to at least one vertex of \(C\), including edges internal to \(C\). There are no \(C\)-to-\(\theta C\) edges. Define

\[
T_C=\partial(n|_{I_C})\cap D_C.
\]

Equivalently, \(v\in T_C\) when the sum of \(n_{xv}\) over \(x\in C\) is odd. Because the complete first current has no sources, \(T_C\) has even cardinality. Also \(T_C\) depends only on \(M\) outside \(D_C\).

Let

\[
\mathscr E_C=
\left\{\text{every connected component of }
\operatorname{supp}(M|_{E(D_C)})
\text{ contains an even number of vertices of }T_C\right\}.
\tag{19}
\]

Isolated vertices of \(D_C\) are included as components. This event is equivalent to the existence of a subcurrent supported on \(M|_{E(D_C)}\) with source set \(T_C\).

**Proposition 3.** With the independent vacuum laws just specified,

\[
\boxed{\displaystyle
(\mu_0^G\otimes\mu_0^{D_C})(\mathscr E_C)
=\frac{Z_0(E_C)Z_0(\theta E_C)}{Z_0(G)Z_0(D_C)}
=\Xi_C^{-1}.
}
\tag{20}
\]

**Proof.** Fix the total labeled multigraph \(M\). Outside \(D_C\), every strand belongs to the large-graph color in the input. The set \(T_C\) is therefore fixed by \(M\).

On \(\mathscr E_C\), choose a subgraph of the labeled \(D_C\) multigraph with source set \(T_C\), deterministically from \(M\). Move every strand on \(I_C\) from the large-graph color to the second color, and interchange colors along the chosen \(T_C\) subgraph inside \(D_C\).

At a vertex of \(C\), the second color receives the whole original incident current, whose degree is even; the first becomes zero. At a vertex of \(D_C\), moving the \(C\)-incident strands toggles both color boundaries exactly on \(T_C\), and the internal subgraph switch cancels those toggles. Vertices of \(\theta C\) are unchanged. Both output currents are therefore vacuum.

The first output is supported on \(E_C=G\setminus C\); the second is supported on \(\theta E_C=G\setminus\theta C\). Conversely, for any such pair of vacuum output currents, its second restriction to \(D_C\) has boundary \(T_C\). Hence \(\mathscr E_C\) is automatic in the output sectors. The same subgraph chosen from the fixed total reverses the map.

All interior labeled colorings have the same factorial prefactor at fixed total, while edges exclusive to one domain have their entire fixed multiplicity in that allowed color. The bijection therefore proves the unnormalized equality

\[
\sum_{\substack{\partial n=0\text{ on }G\\
\partial m=0\text{ on }D_C}}
w_G(n)w_{D_C}(m)\mathbf 1_{\mathscr E_C}
=Z_0(E_C)Z_0(\theta E_C).
\]

Division by \(Z_0(G)Z_0(D_C)\) gives (20). \(\square\)

Edges lying in the reflection plane belong to \(D_C\) and participate normally in this switch between two independent currents. This is different from the folded single-current construction, where a plane-edge folded count equals twice its original count. The two operations do not share that count restriction.

Failure of \(\mathscr E_C\) means that some central-total component receives odd flux from \(C\). The source-free parity of the whole total implies that the same component receives odd flux from \(\theta C\). Thus it produces a connection from \(C\) to \(\theta C\) through \(D_C\). The converse need not hold: positive even crossing counts can connect both sides while \(T_C\) remains empty.

In particular, (20) concerns parity compatibility, not ordinary absence of a crossing. It also gives the exact relation

\[
\Xi_C-1=
\frac{(\mu_0^G\otimes\mu_0^{D_C})(\mathscr E_C^c)}
{(\mu_0^G\otimes\mu_0^{D_C})(\mathscr E_C)}.
\tag{21}
\]

The denominator is part of the quantity needing control.

## 7. No uniform bound on \(\Xi_C\), even in full critical cubic boxes

The preceding factors cannot be replaced by a universal constant over admissible records. This can be proved inside full nearest-neighbor boxes, without a thin-domain reduction.

Start with an original bond-reflected graph \(\Lambda=\Lambda_+\sqcup\Lambda_-\), whose cross edges are matching edges. Let \(C=\Lambda_+\) be the entire positive half, and subdivide every cross edge as before. The central domain \(D_C\) consists only of the new mid-edge spins, with no edges among them.

Let \(\mathcal I\) be the original set of cross edges. Integrating the pendant mid-edge spins in each one-sided domain, and the degree-two mid-edge spins in the full graph, gives

\[
\boxed{\displaystyle
\Xi_C=
\frac{Z_0(\Lambda)}
{Z_0(\Lambda_+)Z_0(\Lambda_-)
\prod_{e\in\mathcal I}\cosh J_e}.
}
\tag{22}
\]

All partition functions on the right are in the original, unsubdivided graph. To check the constants, for each cross edge \(\cosh^2 L=e^{J_e}\cosh J_e\); its full-graph factor \(e^{J_e}\) cancels the same factor from the two one-sided partition functions.

Equation (22) has a particularly simple current meaning. In a vacuum current on the original graph, impose even count on every cross edge. Each half then has an empty source set, and the cross-edge count sum contributes \(\prod_{e\in\mathcal I}\cosh J_e\). Therefore

\[
\Xi_C^{-1}=
\mu_0^\Lambda(n_e\text{ is even for every }e\in\mathcal I).
\tag{23}
\]

This agrees with (19): every central vertex is isolated, so compatibility requires even incident flux at each of them.

Now let

\[
\Lambda_L=
\{1-L,\ldots,L\}\times\{-L,\ldots,L\}^2
\]

with reflection \(\theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\), and give every original nearest-neighbor edge the same finite \(J>0\). The positive half \(C_L\) is the set with \(x_1\ge1\). Choose \(N_L=L(2L+1)\) disjoint nearest-neighbor pairs of interface vertices on its \(x_1=1\) face, pairing along the second coordinate in each third-coordinate row.

Temporarily keep all matching cross-edge couplings equal to \(J\), retain only the selected internal interface edges and their reflected partners, and set every other internal-half coupling to zero. This graph consists of \(N_L\) disjoint four-edge plaquettes straddling the interface, other isolated matching bridges, and isolated vertices.

During this interpolation \(C_L\) may be disconnected. Formula (22) is used as a well-defined partition-function ratio at those intermediate couplings; the connected-record assertion is made only at the final uniform coupling assignment.

For one plaquette, writing \(t=\tanh J\),

\[
Z_0(\square)=\cosh^4 J+\sinh^4 J.
\]

Its two half-edge partition functions and its two cross-edge cosine factors have product \(\cosh^4 J\). Thus its contribution to (22) is \(1+t^4\). Each isolated matching bridge contributes one, as does each isolated vertex. At this intermediate coupling assignment,

\[
\Xi_{C_L}=(1+t^4)^{N_L}.
\]

Finally restore every internal-half coupling and its reflected partner from zero to \(J\). For an internal edge \(e\subset C_L\), increasing the paired couplings together gives

\[
\frac{d}{dJ_e}\log\Xi_{C_L}
=2\left(G_e^\Lambda-G_e^{\Lambda_+}\right)\ge0.
\]

The derivative uses (22), reflection invariance, and GKS domain monotonicity. The cross-edge cosine factors do not change. The inequality is valid throughout the interpolation, including its continuous extension from zero couplings.

Consequently the final full uniform box satisfies

\[
\boxed{\displaystyle
\Xi_{C_L}\ge(1+\tanh^4 J)^{L(2L+1)}.
}
\tag{24}
\]

Its positive half is connected. It is an admissible positive-probability folded vacuum record: assign count two to a spanning tree of \(C_L\), and zero elsewhere. With all four marked vertices inside \(C_L\), the corresponding source record also has positive weight, by adding source-pair paths inside \(C_L\). Thus (24) applies to records that are relevant to the all-three-port term.

Every \(\Lambda_L\) here is a full three-dimensional box. Taking \(J=\beta_c\) requires only \(0<\beta_c<\infty\), with no numerical input. The lower bound grows exponentially in the interface area.

This disproves a uniform pointwise bound on \(\Xi_C\), including in the actual critical full-box family. It does not disprove an averaged estimate or uniform integrability under a source-component law. The native probability of such a large record may compensate for its large factor; retaining their product is essential.

## 8. What is now measurable, and what still needs a proof

Equations (9) and (13) keep every contribution in a source-normalized current law. The only subtracted mass is \(T\), supported on native root components containing all three ports and weighted by \(\Xi_C\). The positive terms are singleton-record central-domain routing failures, two-port records, and the pair-source weights of the all-three-port records.

The new factor has two explicit geometric interpretations: the normalized covariance (18) in the central free Ising domain, and the parity-compatibility probability (20) in two specified vacuum currents on different domains. The full-box estimate (24) shows why it cannot be omitted even when the original model and temperature are fixed.

The ordinary source-target comparisons already established do not yield (13): they do not order complete-connectivity probabilities under the two laws in (16), and they do not control the change in \(C\), \(D_C\), and \(\Xi_C\) when an external spectator source is switched. A proof of the remaining averaging must account for those changes, or directly compare the finite measures in (13).

For actual critical bulk geometry, a concrete target is a joint bound on \(\Xi_{\mathcal C}\) and the source-root multiport event, together with the routing-failure budgets on the right of (13). Separate bounds on vacuum probabilities, or on the unweighted native component probability, are insufficient without further information about the factor.

All proofs in this note are finite. A uniform finite-box proof of the spin inequality \(\mathcal W\ge0\) would pass to a fixed-mark free-state limit through bounded spin moments. Passing the event formulas themselves requires additional control. Even if an already-established native source-current root component is almost surely finite at criticality, that fact alone does not justify dominated convergence for the volume-dependent, unbounded factors \(\Xi_{\mathcal C}\). Pointwise finite-record identities do not settle possible loss of weighted mass across growing records. No infinite folded-current component theorem or arbitrary multiple-current finiteness statement is assumed here.

## 9. Primary reading and verification scope

The folded source operation is the one audited against [Aizenman, arXiv:2509.02850v3](https://arxiv.org/html/2509.02850v3), Appendix D, especially Lemma D.3. Its complete relevant reading is recorded in the frozen review.

For the switches used here, I opened [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1, Definition 3.2 and Lemma 3.3, including the paragraph on different graph domains; and [Duminil-Copin–Lis–Qian, *Conformal invariance of double random currents II*, dated 23 November 2021](https://www.unige.ch/~duminil/publi/2021XORII.pdf), §2.1, Lemma 2.2, the labeled multigraph switching principle. The exact domain normalizers in (11) and (20) were derived above directly. No infinite-volume assertion or four-dimensional conclusion from those sources is imported.

The GKS derivative and domain comparison used in (18) and (24) are also stated in [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), §2.1, Propositions 2.2–2.3, whose hypotheses and statements were checked.

The proofs use complete factorial current sums, one exact plaquette partition function, and a monotone interpolation. They use no finite-graph search, enumeration, numerical critical coupling, or checker replay. Earlier frozen notes and indexes remain unchanged. These are finite research deductions with specified scope, without a claim of literature priority.
