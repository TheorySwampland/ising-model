# Reflected random domains with off-plane sources: an exact positive formula and a record obstruction

Date: 2026-10-06. **Result:** the antisymmetric two-pin state has the source-exact positive expansion (11) below. Its coefficients are connected-source weight ratios, not conditional spin moments. A three-arm tree gives a strict counterexample to the proposed pointwise weighted bound inside this expansion, at any finite positive coupling when the arms are long enough. This is a counterexample to that record-by-record proof strategy, not to the full matching-reflection inequality.

No Ising-graph enumeration, new numerical coupling input, or infinite-volume current assumption is used. Earlier frozen files remain unchanged.

## 1. Primary-source scope and the question it leaves

The primary source is Aizenman, [*Geometric analysis of Ising models, part III*, arXiv:2509.02850v3, HTML](https://arxiv.org/html/2509.02850v3), with the [complete 53-page PDF](https://arxiv.org/pdf/2509.02850v3). Appendices D, E, and F were read completely, including the supporting mixed-boundary expansion in §7.4. The precise pins are:

| Location | Hypothesis or operation relevant here |
| --- | --- |
| Appendix D, printed pp. 41–44; Definition D.1 and (D.2)–(D.4) | A reflection-fixed vertex set separates the strict halves; symmetric couplings permit folded switching. |
| Lemma D.3, (D.5)–(D.8) | Source exchange is conditional on the selected folded component reaching the fixed set. |
| Appendix E, printed p. 44; (E.1)–(E.2) | The resulting two-point reflection comparison. |
| Appendix F, printed pp. 45–49; Theorem F.1 | Reflection-symmetric nearest-neighbor domain; Dobrushin signs off the plane and plus boundary on the plane. |
| Theorem F.2, printed p. 47; proof pp. 48–49, (F.5)–(F.10) | The random-domain magnetization identity is stated for a target \(x\) on the reflection plane. |

In (F.6), the remaining plus condition is on the domain's inherited boundary in the plane, not a pinning of every interior plane spin. The target-plane restriction guarantees that the inserted source remains in the central random domain. It cannot simply be deleted when replacing the singleton by an off-plane odd product.

The finite argument below proves the representation needed for the present two-pin problem directly. It does not import the Dobrushin geometry or a thermodynamic conclusion into the different two-pin setup.

## 2. Finite reflected graph and exact subdivision of matching edges

Let \(G=(V,E)\) be a finite zero-field ferromagnet with a reflection \(\theta\), reflection-invariant couplings \(J_e\ge0\), and

\[
V=V_+\sqcup H\sqcup V_-,
\qquad \theta V_+=V_-,
\qquad \theta x=x\quad(x\in H).
\tag{1}
\]

Assume no edge joins \(V_+\) directly to \(V_-\). Edges may join a strict half to \(H\), and edges inside \(H\) are allowed. Thus \(H\) separates the two strict halves. This separator formulation is the one used by the folding proof.

A matching mirror whose plane cuts a bridge can be put in this form without changing its original-spin marginal. Replace the bridge \(xy\), with \(\theta x=y\), by an auxiliary spin \(\zeta\in H\) and two equal couplings \(L\), where

\[
\tanh^2 L=\tanh J_{xy}.
\]

Then, with normalized summation over the auxiliary spin,

\[
\frac12\sum_{\zeta=\pm1}
\exp\!\left(L\zeta(\sigma_x+\sigma_y)\right)
=e^{J_{xy}}\exp(J_{xy}\sigma_x\sigma_y).
\tag{2}
\]

The constant \(e^{J_{xy}}\) cancels from all original-spin correlations. Subdividing every cut matching edge therefore supplies (1). The new vertices are ordinary unpinned spins; in particular, this operation does not introduce a plus boundary on \(H\).

Fix \(u\in V_+\), write \(u'=\theta u\), and let the distinct ports in an odd set \(P\subset V_+\setminus\{u\}\) be unconstrained. Every spin except the two pins is free. Write \(\langle\cdot\rangle_{+-}\) for conditioning \(\sigma_u=+1,\sigma_{u'}=-1\). Unsubscripted spin moments refer to the full zero-field graph before conditioning.

For current weights \(w_G(n)=\prod_eJ_e^{n_e}/n_e!\), put

\[
Z_A(G)=\sum_{\partial n=A}w_G(n),
\qquad
g_A^G=\frac{Z_A(G)}{Z_0(G)}.
\tag{3}
\]

Write \(G_{xy}=g_{\{x,y\}}^G\) for two-point correlations at distinct vertices. All identities first concern finite graphs with finite couplings. Zero couplings can be retained by restricting attention to records of positive weight.

## 3. The folded switching identities with their normalizers

For a current \(n\), let \(\widehat n=n+\theta n\), and let

\[
\mathcal N=\{u\not\leftrightarrow H\text{ in }\widehat n\}.
\]

At a fixed folded total \(\widehat n=m\) on which \(u\leftrightarrow H\), the total weight of the sector \(\partial n=A\) equals that of \(\partial n=A\triangle\{u,u'\}\). This is the source exchange in Appendix D. For completeness, select an \(m\)-supported path from \(u\) to its first visit to \(H\). On the positive-half edges, view \(n\) and the reflected restriction of \(n\) from the negative half as two colors of the fixed multigraph. Swap colors along that path. At its interior vertices the individual parities do not change; the physical source toggles at \(u,u'\); at its endpoint in \(H\), the two parity changes cancel. The fixed-plane current is unchanged.

The binomial decomposition of the factorial weights makes this a weight-preserving involution of the labeled multigraph decompositions. It preserves \(m\) and every function of \(m\). On edges lying in \(H\), the full doubled convention is \(m_e=2n_e\); those counts are held fixed, rather than treated as a second independently recolored current.

A current with sources \(\{u,u'\}\) must connect across \(H\). A current with sources \(\{u'\}\cup P\) also has an ordinary path from \(u'\) to at least one port, since its \(u'\)-component contains an even number of total sources. It therefore crosses \(H\). Applying the source exchange on the complementary folded-hit event gives

\[
\begin{aligned}
Z_0(G)-Z_{\{u,u'\}}(G)
&=\sum_{\partial n=\varnothing}w_G(n)\mathbf1_{\mathcal N},\\
Z_{\{u\}\cup P}(G)-Z_{\{u'\}\cup P}(G)
&=\sum_{\partial n=\{u\}\cup P}w_G(n)\mathbf1_{\mathcal N}.
\end{aligned}
\tag{4}
\]

These are finite single-current identities, not two-independent-current stochastic comparisons.

Zero-field spin-flip symmetry separately gives

\[
\mathbb P(\sigma_u=+1,\sigma_{u'}=-1)
=\frac{1-G_{uu'}}4
\]

and, for odd \(P\),

\[
\langle\sigma_P\rangle_{+-}
=\frac{g_{\{u\}\cup P}-g_{\{u'\}\cup P}}{1-G_{uu'}}.
\tag{5}
\]

At finite couplings the denominator is positive. Combining (4)–(5), with

\[
\mathcal Z_{\mathcal N}
=Z_0(G)-Z_{\{u,u'\}}(G),
\]

gives the normalized positive expression

\[
\boxed{
\langle\sigma_P\rangle_{+-}
=\frac{1}{\mathcal Z_{\mathcal N}}
\sum_{\partial n=\{u\}\cup P}w_G(n)\mathbf1_{\mathcal N}.
}
\tag{6}
\]

The location of every port in \(V_+\) is used when the opposite-source sector is shown to force a plane hit.

## 4. Exact decomposition by the boundary folded component

On \(\mathcal N\), let \(C\) be the vertex set of the \(u\)-component of \(\widehat n\). It is a connected subset of \(V_+\), contains \(u\), and is disjoint from its reflected copy \(\theta C\). Define the central complement

\[
D_C=G\big[V\setminus(C\cup\theta C)\big].
\tag{7}
\]

This central domain includes \(H\).

For a vertex set \(A\subset C\), define the **connected-source weight**

\[
\mathcal B_C(A)
=\sum_{\substack{\partial n_1=A,\ \partial n_2=\varnothing\\
\operatorname{supp}(n_1+n_2)\text{ connects all vertices of }C}}
w_{G[C]}(n_1)w_{G[C]}(n_2).
\tag{8}
\]

It is zero for odd \(A\). For a positive-weight connected record \(C\), \(\mathcal B_C(\varnothing)>0\). A singleton \(C\) uses the usual trivial-connectivity convention.

The event that \(C\) is exactly the folded root component forces every crossing edge of both \(C\) and \(\theta C\) to have zero count. Indeed, a crossing folded count is zero only when its two nonnegative summands are zero. Inside \(C\), the two folded colors are the restriction of \(n\) to \(C\) and the reflection of its restriction to \(\theta C\), with identical couplings. The requirement that their union connect all of \(C\) is precisely the condition in (8).

Let \(S=P\cap C\). In the numerator of (6), the two inside source sets are \(\{u\}\cup S\) and \(\varnothing\), while the outside source set is \(P\setminus S\). In its denominator both inside and outside source sets are empty. Weight factorization therefore gives the exact record sums

\[
\begin{aligned}
\mathcal Z_{\mathcal N}
&=\sum_C\mathcal B_C(\varnothing)Z_0(D_C),\\
\sum_{\partial n=\{u\}\cup P}w_G(n)\mathbf1_{\mathcal N}
&=\sum_C\mathcal B_C(\{u\}\cup S)Z_{P\setminus S}(D_C).
\end{aligned}
\tag{9}
\]

There is no independent-current normalization hidden in these sums. The first line simply reconstructs the full single current from its two reflected restrictions and its central restriction.

Define a probability measure independent of \(P\), and a source-dependent weight ratio, by

\[
\rho_u(C)=
\frac{\mathcal B_C(\varnothing)Z_0(D_C)}
{\mathcal Z_{\mathcal N}},
\qquad
R_C(A)=\frac{\mathcal B_C(A)}{\mathcal B_C(\varnothing)}.
\tag{10}
\]

The first is the law of the folded root component under the vacuum current conditioned on \(\mathcal N\). The second is a **connected-source weight ratio**. It is nonnegative, but it need not be at most one.

Combining (6) and (9) proves

\[
\boxed{
\langle\sigma_P\rangle_{+-}
=\mathbb E_{\rho_u}\!\left[
R_C(\{u\}\cup(P\cap C))\,
g_{P\setminus C}^{D_C}
\right].
}
\tag{11}
\]

Only records with \(|P\cap C|\) odd contribute, because the numerator in (8) otherwise has an odd source set. In particular, for one port,

\[
\boxed{
\langle\sigma_p\rangle_{+-}
=\mathbb E_{\rho_u}\!\left[
\mathbf1_{\{p\in C\}}R_C(\{u,p\})
\right].
}
\tag{12}
\]

Both formulas use exactly the same measure \(\rho_u\). They are simultaneous finite source identities, not separate choices of a random-domain law for different observables.

## 5. The full matching target in this common measure

Set \(h_p=g_{P\setminus\{p\}}^G\), with these spectator correlations taken in the original unconditioned graph. Equation (5), applied to \(P\) and each singleton, identifies the full matching target with

\[
\langle\sigma_P\rangle_{+-}
\stackrel{?}{\le}
\sum_{p\in P}h_p\langle\sigma_p\rangle_{+-}.
\]

This is also the two-pin restatement in [matching-reflection-induction-residual.md, Eq. (12)](matching-reflection-induction-residual.md). Consequently its remaining signed quantity is exactly

\[
\boxed{
\mathbb E_{\rho_u}\!\left[
\sum_{p\in P\cap C}h_pR_C(\{u,p\})
-R_C(\{u\}\cup(P\cap C))g_{P\setminus C}^{D_C}
\right].
}
\tag{13}
\]

The original unconditioned reflected pairing difference is \(1-G_{uu'}\) times (13). Thus (13) is the precisely normalized averaging problem left by this random-domain route.

One tempting sufficient estimate would bound the bracket separately on every record \(C\). An even more structured version would assert, for every odd \(S\subset C\setminus\{u\}\),

\[
R_C(\{u\}\cup S)
\stackrel{?}{\le}
\sum_{p\in S}R_C(\{u,p\})g_{S\setminus\{p\}}^{G[C]}.
\tag{14?}
\]

GKS would then compare the products of the inside and outside even correlations with \(h_p\). But (14?) is not the new exact positive-field singleton–product theorem: its \(R_C\) factors come from a connectivity-conditioned two-current weight, not an ordinary Ising spin law. The next section disproves both (14?) and the pointwise form of (13).

## 6. An exact tree-arm counterweight at every finite positive coupling

Let \(C\) be a tree consisting of three disjoint length-\(m\) arms meeting only at their common endpoint \(u\). Let \(a,b,c\) be the three other endpoints, and put \(P=\{a,b,c\}\). All \(3m\) edges inside \(C\) have the same finite coupling \(J>0\). Write

\[
s=\sinh J,\qquad c_0=\cosh J,\qquad t=\tanh J\in(0,1).
\]

On a tree, the source set uniquely determines the parity of each edge in each current. In \(\mathcal B_C(\varnothing)\), both current counts on every edge are even. Connected union support requires every tree edge to be present, so the exact edge weight is

\[
c_0^2-1=s^2.
\]

For a first-current odd edge and a second-current even edge, the union is automatically present and the exact weight is \(s c_0\). No current counts are truncated in these formulas.

For sources \(\{u,a,b,c\}\), the first current is odd on every arm edge. For sources \(\{u,p\}\), it is odd on the \(m\) edges to \(p\) and even on the other \(2m\) edges. Therefore

\[
\begin{aligned}
\mathcal B_C(\varnothing)&=(s^2)^{3m},\\
\mathcal B_C(\{u,a,b,c\})&=(s c_0)^{3m},\\
\mathcal B_C(\{u,p\})&=(s c_0)^m(s^2)^{2m},
\end{aligned}
\]

and hence

\[
\boxed{
R_C(\{u,a,b,c\})=t^{-3m},
\qquad
R_C(\{u,p\})=t^{-m}.
}
\tag{15}
\]

Already \(R_C(\{u,p\})>1\), confirming that this factor cannot be called a conditional spin moment.

For the internal proposed inequality (14?), the ordinary tree correlation between the two other arm endpoints is \(t^{2m}\). Its right side is \(3t^m\), while the left side is \(t^{-3m}\); it fails when \(t^{4m}<1/3\).

More strongly, (13) fails pointwise even when its true full-graph spectators are retained. All ports lie in \(C\), so \(g_{P\setminus C}^{D_C}=1\). Since \(0\le h_p\le1\), its bracket obeys

\[
\sum_{p\in P}h_pR_C(\{u,p\})
-R_C(\{u\}\cup P)
\le 3t^{-m}-t^{-3m}<0
\quad\text{whenever }t^{2m}<\frac13.
\tag{16}
\]

Every finite \(J>0\) admits such an integer \(m\).

### This is an admissible record in the actual lattice geometry

For the nearest-neighbor cubic lattice with bond reflection \(\theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\), take \(u=(1,0,0)\) and the three arms in the \(+e_1,+e_2,+e_3\) directions. Their induced graph is precisely the tree above, and all its vertices lie in the strict positive half. Include it and its reflection in a sufficiently large symmetric finite box, and subdivide the matching edges through the plane as in (2).

The folded record \(C\) has positive vacuum-current probability. For example, assign count two to every edge of \(C\), count zero to every edge of \(\theta C\), and count zero elsewhere. This has empty source set, its folded root component is exactly \(C\), and its weight is positive. The records appearing in the numerator also have positive weight: count one along the three arms produces precisely the four sources \(u,a,b,c\).

The internal tree couplings are unchanged by the matching-edge subdivision. Thus this record calculation applies at the actual finite positive critical coupling \(J=\beta_c\) by taking \(m\) sufficiently large; no numerical value of \(\beta_c\) is needed. The three ports are all distance \(m\) from \(u\). This is a finite-record statement inside the native nearest-neighbor model, not an assertion about the sign of the complete critical expectation (13).

## 7. Why the plane-source representation does not supply the missing averaging

The central domain in Theorem F.2 is obtained by deleting the folded components attached to the off-plane boundary. In the present two-pin geometry those are \(C\) and \(\theta C\), so the analogous central domain is \(D_C\). There is no plus-pinned plane boundary here.

For a source on \(H\), membership in this central domain is automatic. The exterior source constraints then remain those of the denominator, so their common weights can be used unchanged when taking the interior spin expectation. This is exactly the factorization step used in (F.9)–(F.10).

For the present odd \(P\subset V_+\), the situation is different in a precise way. If every port lies in the central domain, then \(P\cap C=\varnothing\), and the inside source set in (8) is the odd singleton \(\{u\}\). Its weight is zero. Every nonzero term of (11) therefore has at least one port in the deleted positive boundary component \(C\). Those sources change its weight from \(\mathcal B_C(\varnothing)\) to \(\mathcal B_C(\{u\}\cup(P\cap C))\); their effect is exactly \(R_C\).

This also agrees with the elementary symmetry of the two-pin state: reflection followed by global spin flip preserves its law and negates every odd product of spins on \(H\). All such plane moments are zero. Moving the ports to newly introduced mid-edge spins changes the observable. In fact, for an auxiliary bridge spin,

\[
\mathbb E[\zeta\mid\sigma_x,\sigma_{\theta x}]
=\frac{\tanh(2L)}2(\sigma_x+\sigma_{\theta x}),
\tag{17}
\]

which is a symmetric sum, not the original off-plane spin.

Thus the geometric cut-edge issue can be repaired exactly, but it does not repair the source-placement issue. The positive-field theorem cannot be applied to the \(R_C\) factor as though it were an Ising correlation. Equations (15)–(16) show that no uniform pointwise repair with the existing full-graph spectator moments is possible.

## 8. What remains open after this reduction

Equation (11) supplies a common nonnegative measure and exact finite source weights for the off-plane odd response. Equation (13) identifies the full matching inequality with one explicit average in that measure. The tree calculation proves that its integrand need not be nonnegative, even on positive-probability, widely separated source records in the actual lattice geometry.

It remains possible that the measure \(\rho_u\) provides enough compensation after averaging. The counterweight does not refute that possibility, the full matching-reflection inequality, or an eventual critical response bound. It establishes that the plane-source random-domain identity cannot close the off-plane problem by simply substituting an odd product and applying an ordinary Ising inequality separately on each recorded domain.

No macroscopic derivative, special-conformal cancellation, or continuum conclusion is claimed from this finite representation.
