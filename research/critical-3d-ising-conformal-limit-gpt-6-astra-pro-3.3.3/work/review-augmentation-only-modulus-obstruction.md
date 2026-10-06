# Independent review of the augmentation-only modulus obstruction

Date: 2026-10-06. **Verdict: accepted as stated.** Both augmentation gains can tend to zero while the negative normalized rooted covariance has a strictly positive limiting magnitude. The exact source normalizers, the reverse-root conditioning, the two-terminal replacement, and the two finite-domain realizations are correct. The construction with fixed full root correlation and fixed actual root-edge coupling rules out the proposed modulus with those parameters held fixed. The homogeneous cubic-domain construction has a separate role and is correctly distinguished from the full infinite critical state.

The exact reviewed object is [augmentation-only-modulus-obstruction.md](augmentation-only-modulus-obstruction.md):

| Property | Frozen value |
| --- | --- |
| Bytes | 20545 |
| SHA256 | 9c0b46cfad55e8e528ee22a814bff2b34f9a217566c5e1dd785b15fb657af0ce |
| Git blob | 563ca6fea6a3210c27046f6663061fc871c09d9d |

I read the complete frozen text, Sections 1–8. The algebra below was checked by hand, including both gain factorizations and the continuous limits after source factors are cancelled. No current or spin enumeration, scalar computation, executable checker, or other mathematical program was run for this review. The author note and all earlier frozen notes, reviews, and indices were not modified.

## 1. The augmentation means use the opposite root's unconditioned probability

Let \(P=\{a,b,c\}\), \(Q_x=\mu_0\otimes\mu_{A_x}\), \(A_x=\{x\}\cup P\), and let \(\mathcal C_x\) be the all-four-source connection event. Source parity gives

\[
K_x-1=2\mathbf1_{\mathcal C_x}.
\]

Write \(p_x=Q_x(\mathcal C_x)\), \(j_x=Q_x(\mathcal C_x,\ u\leftrightarrow w)\), and \(q_x=Q_x(u\leftrightarrow w)\). Then

\[
U=\frac{j_u}{q_u},\qquad V=\frac{j_w}{q_w}
\]

are the conditional all-source connection probabilities in the two different source experiments.

The finite switch in [exact-singleton-product-transport.md](exact-singleton-product-transport.md) identifies the augmented total law \(\mu_{A_w}\otimes\mu_{\{u,w\}}\) with the total law of \(Q_u\) conditioned on \(u\leftrightarrow w\). On this event both roots belong to the same component, so its multiplicity is the augmented \(K_w\). Therefore

\[
\begin{aligned}
\alpha_u&=2(U-p_w),&
\alpha_w&=2(V-p_u),\\
\frac{\delta_u}{q_u}&=2(U-p_u),&
\frac{\delta_w}{q_w}&=2(V-p_w).
\end{aligned}
\tag{R1}
\]

The cross-root subscripts in the first line are essential. The frozen author note has them in the correct positions. All observables in this switch depend only on the total current, so its exchange of current colors is valid.

Summing the second line and using the first yields the established identity

\[
\frac{\delta_u}{q_u}+\frac{\delta_w}{q_w}
=\alpha_u+\alpha_w.
\]

It does not constrain the sign of either normalized covariance separately.

## 2. Independent check of the two cycle source laws

On the cycle \(u-w-a-b-c-u\), use edge parameters \(x,y,z,r,s\) in that order. Let \(T=xyrzs\) and \(C_J=\prod_e\cosh J_e\). The complete current parity sums are

\[
\begin{aligned}
Z_0&=C_J(1+T),\\
Z_{A_u}&=C_J(xyr+zs),\\
Z_{A_w}&=C_J(yr+xzs),\\
Z_{\{u,w\}}&=C_J(x+yrzs).
\end{aligned}
\tag{R2}
\]

For the vacuum current, the only parity subgraphs are the empty and full cycles. For \(A_u\), the two joins are \(\{uw,wa,bc\}\) and \(\{ab,cu\}\). For \(A_w\), they are \(\{wa,bc\}\) and \(\{uw,ab,cu\}\). Checking their boundaries gives precisely the source sets claimed in (R2). Hence

\[
q_u=
\frac{(x+yrzs)(yr+xzs)}{(1+T)(xyr+zs)},
\qquad
q_w=
\frac{(x+yrzs)(xyr+zs)}{(1+T)(yr+xzs)}.
\]

This verifies the conditioning normalizers before taking any limit.

Conditional on the two parity patterns, total-support edges are independent: an odd edge in either color is forced, while a two-even-color edge is present with probability \(t_e^2\). This is the complete support kernel established in [rooted-multiplicity-covariance-sign.md](rooted-multiplicity-covariance-sign.md), including all positive even counts.

For \(Q_u\), the all-source probability before simplification has numerator

\[
\lambda(z^2+s^2-z^2s^2)
+\nu\bigl[r^2+(1-r^2)x^2y^2\bigr]
+T(\lambda+\nu),
\qquad
\lambda=xyr,\quad \nu=zs.
\]

The last term is the full-vacuum sector. Cancelling the two cross terms using \(T=\lambda\nu\) leaves

\[
xyr(z^2+s^2)+zs(r^2+x^2y^2).
\]

Thus the simplified numerator in author Eq. (9) still includes the full-vacuum contribution; it has not been dropped.

The event \(\mathcal C_u\) without \(u\leftrightarrow w\) is possible only in the empty-vacuum, \(\{ab,cu\}\)-source sector. Its conditional probability is \(r^2(1-x^2)(1-y^2)\). This proves the displayed subtraction for \(j_u\).

To check the entire reverse-root calculation independently, reverse the cycle while exchanging the roots. In the canonical edge order the parameter substitution is

\[
(x,y,z,r,s)\longmapsto(x,s,r,z,y).
\tag{R3}
\]

Applying (R3) to the \(p_u,j_u\) formulas gives exactly

\[
\begin{aligned}
p_w&=
\frac{xzs(r^2+y^2)+yr(z^2+x^2s^2)}
{(1+T)(yr+xzs)},\\
j_w&=p_w-
\frac{yr\,z^2(1-x^2)(1-s^2)}
{(1+T)(yr+xzs)}.
\end{aligned}
\]

This verifies both the reverse source denominator and its missing-connection event. In particular, the \(yr\) prefactor in \(j_w\) is different from the \(zs\) prefactor in \(j_u\), as required.

## 3. Balanced source sectors and both exact gain factorizations

Set \(x=r=t\), \(y=h\), \(z=s=\sqrt h\), with \(0<t,h<1\). Write \(a=t^2\) and \(D=1+ah^2\). From (R2),

\[
f_u=\frac{(1+a)h}{D},\qquad
f_w=\frac{2th}{D},\qquad
g=\frac{t(1+h^2)}D.
\]

Consequently

\[
q_u=\frac{2a(1+h^2)}{(1+a)D},
\qquad
q_w=\frac{(1+a)(1+h^2)}{2D}.
\tag{R4}
\]

The source weights vanish linearly in \(h\), but their ratios remain nondegenerate: the two \(Q_u\) source sectors have weight ratio \(a:1\), whereas the two \(Q_w\) source sectors have weight ratio \(1:1\). Treating either conditioned source law as a negligible perturbation of the other would lose this distinction.

Substituting the finite formulas from Section 2 gives

\[
\begin{aligned}
p_u&=\frac{a(1+h)^2}{(1+a)D},&
p_w&=\frac{(1+h)(a+h)}{2D},\\
U&=\frac{a+2h+(2-a)h^2}{2(1+h^2)},&
V&=\frac{a+2ah+(2-a)h^2}{(1+a)(1+h^2)}.
\end{aligned}
\tag{R5}
\]

For example, subtracting the missing-connection event from \(p_u\) produces the numerator

\[
\frac{a}{(1+a)D}
\bigl[(1+h)^2-(1-a)(1-h^2)\bigr]
=\frac{a[a+2h+(2-a)h^2]}{(1+a)D},
\]

and division by \(q_u\) in (R4) gives \(U\). The same calculation for \(j_w\) gives \(a+2ah+(2-a)h^2\), rather than the numerator of \(U\). Thus the distinction between the two conditional experiments is retained.

I independently expanded both gain differences in (R1). After putting \(2(U-p_w)\) over the denominator \((1+h^2)D\), its numerator is

\[
\begin{aligned}
&(a+2h+(2-a)h^2)(1+ah^2)
-(1+h)(a+h)(1+h^2)\\
&\quad=(1-a)h+(1-a)^2h^2-(1-a)h^3-(1-a)^2h^4\\
&\quad=(1-a)h(1-h^2)[1+(1-a)h].
\end{aligned}
\tag{R6}
\]

For \(2(V-p_u)\), keep the overall factor \(2\) and common denominator \((1+a)(1+h^2)D\). The remaining numerator is

\[
\begin{aligned}
&(a+2ah+(2-a)h^2)(1+ah^2)
-a(1+h)^2(1+h^2)\\
&\quad=(1-a)(2-a)h^2-2a(1-a)h^3+a(1-a)h^4\\
&\quad=(1-a)h^2[(2-a)-2ah+ah^2].
\end{aligned}
\tag{R7}
\]

Equations (R6)–(R7) prove the two factorizations in author Eq. (14). The second bracket equals \(2(1-a)+a(1-h)^2>0\). Both gains are therefore positive for every displayed positive parameter and tend to zero with orders \(h\) and \(h^2\), respectively.

The limits of (R5) give

\[
p_u,V\longrightarrow\frac{a}{1+a},
\qquad
p_w,U\longrightarrow\frac a2.
\]

Using (R1),

\[
\frac{\delta_u}{q_u}
\longrightarrow-\frac{a(1-a)}{1+a},
\qquad
\Omega_w-\Omega_u
\longrightarrow-\frac{a(1-a)}{1+a}.
\tag{R8}
\]

The probabilities in (R4) tend to \(2a/(1+a)\) and \((1+a)/2\), so no rare connection denominator is producing this negative limit. The raw covariance tends to

\[
-\frac{2a^2(1-a)}{(1+a)^2}<0.
\]

At \(t=1/2\), these are \(\delta_u/q_u\to-3/20\) and \(\delta_u\to-3/50\). Substitution into (R6)–(R7) also gives exactly the two rational gain formulas in author Eq. (19).

This is a family of normalized current laws at every \(h>0\). No normalized current law is assigned to the limiting graph with vanishing source partitions.

## 4. General source limits remain valid when the effective root edge varies

The fixed-\(g\) construction varies \(x\) while holding \(r\) fixed. It therefore requires more than the preceding diagonal calculation \(x=r=t\). The following independent regularization checks the needed continuity.

Keep \(y=h\), \(z=s=\sqrt h\), and let \(x,r\in(0,1)\). Put

\[
D=1+xrh^2,\qquad d_u=1+xr,\qquad d_w=x+r.
\]

The source correlations are \(f_u=hd_u/D\) and \(f_w=hd_w/D\). Cancelling the common positive factor \(h\) in the exact source formulas gives

\[
\begin{aligned}
p_u&=\frac{(r+xh)^2}{d_uD},\\
p_w&=\frac{(r+xh)(xr+h)}{d_wD},\\
q_u&=\frac{(x+rh^2)d_w}{d_uD},\\
q_w&=\frac{(x+rh^2)d_u}{d_wD},\\
j_u&=
\frac{x^2r^2+2xrh+[x^2+r^2(1-x^2)]h^2}{d_uD},\\
j_w&=
\frac{xr^2+2x^2rh+[x+r(1-x^2)]h^2}{d_wD}.
\end{aligned}
\tag{R9}
\]

Every denominator is bounded away from zero when \(x,r\) stay in a compact subset of \((0,1)\) and \(h\) is sufficiently small. Division by \(q_u,q_w\) is also regular there. It follows directly that

\[
p_u,V\longrightarrow\frac{r^2}{1+xr},
\qquad
p_w,U\longrightarrow\frac{xr^2}{x+r},
\tag{R10}
\]

which verifies author Eq. (26), including the reverse-source conditional limit.

As a further check, the difference of these limiting probabilities is

\[
\frac{r^2}{1+xr}-\frac{xr^2}{x+r}
=\frac{r^3(1-x^2)}{(1+xr)(x+r)}>0.
\]

Thus both gains tend to zero in this general regularized family, while

\[
\left(-\frac{\delta_u}{q_u}\right)_+
\longrightarrow
\frac{2r^3(1-x^2)}{(1+xr)(x+r)}.
\]

At \(x=r=g_*\), this is the constant in author Eq. (27). This argument uses the explicit positive-\(h\) rational expressions after cancellation; it does not assume continuity of a normalized source law through a zero source partition.

## 5. The two-terminal network reduction preserves all required observables

Let a finite network \(H\) meet the rest of the graph only at retained vertices \(u,w\), with no internal retained marks or sources. Fix one color's outside current. Its inside sources must be either \(\varnothing\) or \(\{u,w\}\): internal source parity is even and the total number of inside sources is even.

The two complete inside sums are

\[
Z_0(H),\qquad Z_{\{u,w\}}(H)=t_HZ_0(H),
\qquad t_H=G_H(u,w).
\]

For a single effective edge of parameter \(t_H\), the corresponding weights are \(\cosh J_{\rm eff}\) and \(t_H\cosh J_{\rm eff}\). The common multiplicative factor

\[
\frac{Z_0(H)}{\cosh J_{\rm eff}}
\]

does not depend on the inside sector or on the retained global source set. It therefore cancels in every normalized current law and in every retained source-partition ratio. This proves preservation of all retained spin correlations, including \(g,f_u,f_w\).

For two colors, one must also check the conditional terminal connection kernel. If at least one inside sector has sources \(\{u,w\}\), its current connects the two terminals. If both sectors are vacuum, the finite switching identity is

\[
\sum_{\partial n_1=\partial n_2=\varnothing}
w(n_1)w(n_2)\mathbf1_{\{u\leftrightarrow w\}}
=Z_{\{u,w\}}(H)^2.
\]

The indicator is certain in the switched pair-source sector. Dividing by \(Z_0(H)^2\) gives

\[
Q_H^{0,0}(u\leftrightarrow w)=t_H^2.
\tag{R11}
\]

This is exactly the two-even-color support probability of the effective edge. Conditional factorization for disjoint replacement networks follows from their two-terminal attachment condition. A component inside such a network cannot connect to the rest through a third vertex. Hence its only effect on retained connectivity is whether \(u,w\) are joined.

These facts preserve the whole retained-mark connectivity partition under each two-current law with sources at retained vertices. They apply to \(Q_u,Q_w,\widetilde Q_w,\widetilde Q_u\), including source overlap at the roots. Thus the construction preserves \(K_x,I_x\), their joint probabilities, the augmented multiplicities, both \(\alpha\)'s, both \(\delta\)'s, and their connection normalizers.

This does not assert preservation of the individual current count on a chosen physical edge inside \(H\). The proposed modulus uses its coupling as a fixed parameter; that coupling is fixed separately in the next construction. The probabilistic observables being transferred depend only on retained connectivity.

## 6. The fixed-root-parameter counterexample has the stated quantifiers

Fix \(0<t_0<g_*<1\). With \(r=g_*\), the complementary cycle path has parameter \(R(h)=g_*h^2\). Solving

\[
\frac{x+R(h)}{1+xR(h)}=g_*
\]

gives

\[
x(h)=\frac{g_*(1-h^2)}{1-g_*^2h^2}.
\]

For \(h>0\), this is less than \(g_*\) and tends to \(g_*\). For example, the explicit condition

\[
0<h^2<
\frac{g_*-t_0}{g_*(1-t_0g_*)}
\]

ensures \(t_0<x(h)<g_*<1\). Thus the range needed in the author construction is nonempty.

The parallel path parameter

\[
\tau(h)=\frac{x(h)-t_0}{1-t_0x(h)}
\]

lies in \((0,1)\): positivity follows from \(x(h)>t_0\), and the upper bound is equivalent to \(x(h)<1\). A three-edge path with individual parameters \(\tau(h)^{1/3}\) realizes this product with positive finite couplings and fresh internal vertices.

Its parallel combination with the actual edge \(uw\), whose parameter is exactly \(t_0\), has effective parameter

\[
\frac{t_0+\tau(h)}{1+t_0\tau(h)}=x(h).
\]

The graph is simple before this mathematical reduction: the direct edge and the three-edge detour have disjoint interiors. The network meets the remaining cycle only at \(u,w\), so Section 5 applies. Its full root correlation is exactly \(g_*\) for every positive parameter, while the selected physical root edge keeps coupling \(\operatorname{arctanh}t_0\).

Since \(x(h)\to g_*\) and \(r=g_*\), (R9)–(R10) give

\[
\alpha_u,\alpha_w\longrightarrow0,\qquad
\left(-\frac{\delta_u}{q_u}\right)_+
\longrightarrow
\frac{g_*^2(1-g_*^2)}{1+g_*^2}>0.
\tag{R12}
\]

The gains are nonnegative by the proved exact transport theorem. They approach zero through positive values for sufficiently small \(h\): \(x(h)=g_*+O(h^2)\), and the smooth regularized formulas retain the leading positive term \(\alpha_u=(1-g_*^2)h+O(h^2)\).

All three parameters \((g_*,t_0,k=3)\) in the proposed function \(F_{g_*,t_0,3}\) are fixed. Therefore any bound whose right side tends to zero with \(\alpha_u+\alpha_w\), or jointly with \((\alpha_u,\alpha_w)\), contradicts (R12). Allowing a coefficient depending on those root parameters cannot make it diverge along this family. This verifies the stated obstruction to linear, square-root, and arbitrary vanishing moduli.

The same limit controls \(\Omega_w-\Omega_u\), so its absolute difference cannot have such a modulus either. Pendant source paths do not change any retained connectivity probability or retained spin ratio. Their complete weights factor in both colors, and their source-carrying color is odd along each path. They therefore preserve the counterexample and the fixed root parameters while moving the actual ports farther away.

## 7. The homogeneous induced cubic construction is a separate valid realization

For fixed \(J>0\), let \(t=\tanh J\). The perimeter of the integer rectangle \([0,L+1]\times[0,L]\) at height zero is induced for \(L\ge3\). Opposite sides are separated by at least three lattice steps, and no interior vertex is retained. Thus its nearest-neighbor edges are exactly the perimeter edges.

With marks as in author Eq. (28), the arc lengths in cyclic order are

\[
1,\quad 2L,\quad L,\quad1,\quad L.
\]

In particular, the arc from \(w=(1,0,0)\) to \(a=(L+1,L,0)\) has \(L\) bottom edges and \(L\) right-side edges, while \(b,c\) are adjacent along the top side. The full-current series result proved in the sign note and independently checked in [its review](review-rooted-multiplicity-covariance-sign.md) therefore gives

\[
x=r=t,\qquad y=t^{2L},\qquad z=s=t^L.
\]

This is exactly the balanced family with \(h=t^{2L}\downarrow0\).

The pendant paths at \(a,b,c\) have respective directions and lengths \(+z,L\), \(-z,2L\), and \(+z,3L\). The only horizontally adjacent columns are those at \(b,c\). Their added vertices have opposite signs of the third coordinate, so they share no nonzero height and create no horizontal rungs. At height zero, their intended edge \(bc\) is already a perimeter edge. A height-one or height-minus-one vertex can meet the plane only at its own foot. The \(a\)-column has horizontal distance at least \(L\) from either other column. Thus the induced graph has precisely the perimeter and the three intended arms.

The endpoint heights are \(L,-2L,3L\). Their absolute heights and pairwise height differences show that all root-port and port-port distances are at least \(L\). Every retained edge has the same coupling \(J\), all ports are distinct, and the roots remain adjacent and fixed.

In every relevant source law, the color containing the port endpoints has odd parity throughout the pendant paths, while the other color has even parity. Therefore each endpoint is surely joined to its foot in the total current. The arm sums are products of \(\sinh J\) or \(\cosh J\), independent of the cycle sector, so they cancel from the normalized retained laws. This proves preservation of all quantities used in (R1).

This realization keeps the actual edge parameter \(t\) fixed and has \(G_{uw}\to t\). It does not keep \(G_{uw}\) exactly fixed. Conversely, Section 6 keeps both root parameters exactly fixed using nonuniform auxiliary couplings. The author correctly states these as two separate realizations, rather than combining their properties into an unproved stronger construction.

Both constructions work at every finite positive \(J\) where that parameter is used, so choosing \(J=\beta_c(\mathbb Z^3)\) in the homogeneous one needs no numerical value or critical exponent. Its graph is still a thin finite domain, not the full critical Gibbs state.

## 8. The explicit failure of the bulk two-point input is correct

The two paths on a zero-field cycle give the pair correlation as the sum of their path-weight products divided by \(1+T\). For the balanced family this yields

\[
G_{ua}=\frac{2th}{1+t^2h^2},\qquad
G_{wa}=\frac{(1+t^2)h}{1+t^2h^2}.
\]

Consequently

\[
\frac{G_{wa}}{G_{ua}}
=\frac{1+t^2}{2t}
=1+\frac{(1-t)^2}{2t}>1.
\tag{R13}
\]

There is no \(L\)-dependent error in this difference.

I separately checked the other two path sums:

\[
\begin{aligned}
G_{wb}&=\frac{\sqrt h\,(t^2+h)}{1+t^2h^2},&
G_{ub}&=\frac{t\sqrt h\,(1+h)}{1+t^2h^2},\\
G_{wc}&=\frac{t\sqrt h\,(1+h)}{1+t^2h^2},&
G_{uc}&=\frac{\sqrt h\,(1+t^2h)}{1+t^2h^2}.
\end{aligned}
\]

They give precisely the two ratios in author Eq. (32), both tending to \(t<1\). Summing the spins along a free pendant path multiplies a root-to-endpoint correlation by the product of its edge \(\tanh\) parameters times the root-to-foot correlation. The same multiplier occurs for both roots and cancels from each ratio. Thus these fixed discrepancies persist for the actual distant endpoint ports.

The fixed-\(g\) realization has the same type of discrepancy. In the regularized general family of Section 4,

\[
\frac{G_{wa}}{G_{ua}}=\frac{1+xr}{x+r}
\longrightarrow\frac{1+g_*^2}{2g_*}>1.
\]

The two-terminal replacement preserves these retained spin correlations. Hence fixing the two root parameters does not restore the missing spatial ratio input.

The actual full critical nearest-neighbor estimate in [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md) gives a relative root-shift ratio tending to one for each remote port. The displayed finite-domain families fail that hypothesis. They therefore do not disprove a bound that uses both the augmentation gains and those additional relative two-point errors.

Adding the missing lattice vertices and edges would change the source-conditioned laws and the covariance. No monotonicity has been proved that would preserve the counterexample under that addition. The author's distinction between finite induced domains and the specified full infinite critical state is therefore necessary and correct.

## 9. Review conclusion and provenance

The supporting workspace sources are the exact singleton-product transport theorem, the complete cycle parity formulas in the sign note, and the deterministic-window identity for the normalized covariance sum. I rederived the two source orientations and the new polynomial formulas above, and the two-terminal claim has its full source-sector and terminal-support proof here. No unverified association principle, zero-partition current law, or numerical extrapolation is used.

The new conclusion is stronger than the existence of a negative covariance: both nonnegative augmentation means can vanish while its negative normalized part remains bounded away from zero, even after both specified root parameters are fixed. The homogeneous induced cubic-domain realization and its explicit two-point ratio failure have also been checked.

All source normalizers, exact factorizations, fixed-parameter quantifiers, network attachment assumptions, and geometric claims agree with the frozen author text. No amendment is required. The result rules out augmentation-only vanishing moduli in the stated finite-graph generality while preserving the separate question that includes actual full-lattice spatial information.
