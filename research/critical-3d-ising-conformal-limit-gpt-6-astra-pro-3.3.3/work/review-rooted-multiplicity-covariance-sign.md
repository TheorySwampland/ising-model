# Independent review of the rooted multiplicity/connection covariance sign

Date: 2026-10-06. **Verdict: accepted as stated.** The negative five-cycle example, the positive tree example, the full-current series reduction, and the homogeneous finite cubic-domain extension are correct. The pendant-path construction preserves the negative covariance while sending every port far from the roots and from the other ports. The author accurately limits the resulting counterexample to finite induced domains; it does not decide the sign in the full infinite critical lattice.

The exact reviewed object is [rooted-multiplicity-covariance-sign.md](rooted-multiplicity-covariance-sign.md):

| Property | Frozen value |
| --- | --- |
| Bytes | 19501 |
| SHA256 | 9bdbc0d015c1d689f4b6131f84435ac1fc17a732a0f2885dc2181e5f47fd4dc4 |
| Git blob | 4c63894bf09e4c38114749f711de448606c56404 |

I read the complete frozen text, Sections 1–9. Before reading that final text, I independently checked the four current-parity sectors, the triangle events, both negative rational examples by hand, series connectivity, and the induced-domain geometry. I also independently checked the strict positive path example. No current or spin enumeration, executable checker, or repetition of the author's scalar Fraction calculation was performed for this review. The author file and all preceding frozen files were left unchanged.

## 1. The observable and the source sectors have the required parity

The law is the ordered independent-current law

\[
Q_u=\mu_0\otimes\mu_{\{u,a,b,c\}},
\]

with distinct \(u,w,a,b,c\). The total current therefore has sources \(\{u,a,b,c\}\), even though the observation vertex \(w\) is not one of its sources. Every total-current component contains an even number of these four sources. The \(u\)-component contains one or three ports, giving

\[
K_u-1=2\mathbf1_{\mathcal C},
\qquad
\mathcal C=\{u,a,b,c\text{ belong to one total-current component}\}.
\]

Thus the relevant covariance is exactly

\[
\delta_u=2\left[Q_u(\mathcal C\cap\{u\leftrightarrow w\})
-Q_u(\mathcal C)Q_u(u\leftrightarrow w)\right].
\tag{R1}
\]

This fixes the factor two and identifies \(w\)'s role. The two events in (R1) are increasing in the support. An association inequality for their particular probability law still needs proof; increasingness alone does not provide it.

For the cycle \(u-w-a-b-c-u\), the source parity subgraphs are

\[
H=\{uw,wa,bc\},\qquad H^{\mathrm c}=\{ab,cu\}.
\]

Checking the vertex degrees modulo two gives \(\partial H=\partial H^{\mathrm c}=\{u,a,b,c\}\): the two incident \(H\)-edges at \(w\) cancel. The difference of two parity solutions is an even subgraph, and a cycle has only its empty and full even subgraphs. Hence these are all source sectors, while the vacuum has only empty and full parity. There is no omitted current-parity sector.

## 2. Complete weights and conditional support probabilities

Use the author's edge parameters \(x,y,z,r,s\), and put

\[
\lambda=xyr,\qquad \nu=zs,\qquad T=\lambda\nu,
\qquad \mathscr D=(1+T)(\lambda+\nu).
\]

Summing all counts of one prescribed parity on one edge gives \(\cosh J_e\) or \(\sinh J_e\). It follows that

\[
Z_0Z_{A_u}
=\left(\prod_e\cosh J_e\right)^2\mathscr D.
\]

The four sector probabilities are therefore \(\lambda/\mathscr D\), \(\nu/\mathscr D\), \(T\lambda/\mathscr D\), and \(T\nu/\mathscr D\), in the order stated in the author table. They sum to one because their numerators sum to \((1+T)(\lambda+\nu)\).

Conditional on the two complete parity patterns, counts at distinct edges are independent. A source-odd or vacuum-odd edge is present surely. If both counts are even, the probability that both are zero is

\[
\frac1{\cosh J_e}\frac1{\cosh J_e}
=\cosh^{-2}J_e,
\]

so the union edge is present with probability \(\tanh^2J_e=t_e^2\). This uses the positive-even counts as well as zero. Substituting \(\tanh J_e\), or using only the parity support, would give a different probability law and would not prove the claimed example.

When the vacuum parity is full, every cycle edge is present, so both events in (R1) occur. Its combined probability is \(T/(1+T)\). Under empty vacuum and source parity \(H\), the edge \(uw\) is forced; the four-source connection occurs if either \(ab\) or \(cu\) is present. Hence

\[
A=z^2+s^2-z^2s^2,\qquad
Q_u(I_u=1\mid\varnothing,H)=1.
\]

Under empty vacuum and source parity \(H^{\mathrm c}\), the forced pairs are \(\{u,c\}\) and \(\{a,b\}\). Let \(X,Y,R\) be the indicators of the remaining \(uw,wa,bc\) edges. The contracted graph is a triangle, and the exact event identities are

\[
\mathcal C=R\ \text{or}\ (X\text{ and }Y),
\qquad
I_u=X\ \text{or}\ (Y\text{ and }R).
\]

The variables are independent with success probabilities \(x^2,y^2,r^2\). Directly taking the probabilities of these Boolean events gives

\[
\begin{aligned}
B&=r^2+(1-r^2)x^2y^2,\\
q&=x^2+(1-x^2)y^2r^2,\\
B_I&=r^2(x^2+y^2-2x^2y^2)+x^2y^2.
\end{aligned}
\]

For the joint probability, one can split on \(R\). If \(R=1\), the required event is \(X\) or \(Y\). If \(R=0\), it is \(X\) and \(Y\). This gives exactly the displayed \(B_I\), including its coefficient two. In particular,

\[
B-B_I=r^2(1-x^2)(1-y^2)>0.
\tag{R2}
\]

The \(q\) here is a conditional probability inside one sector. The frozen author text explicitly distinguishes it from the unconditional current connection probability \(q_u\).

## 3. Independent signed algebra and rational checks

Let \(p_C,p_I,p_{CI}\) be the unconditional probabilities. Summing the four sector contributions gives the author's Eq. (13), with the common denominator \(\mathscr D\). Two of the differences can be computed without expanding all numerators:

\[
1-p_I=\frac{\nu}{\mathscr D}(1-q),
\qquad
p_C-p_{CI}=\frac{\nu}{\mathscr D}(B-B_I).
\]

Substituting them in (R1) yields

\[
\boxed{
\delta_u
=\frac{2\nu}{\mathscr D}
\left[(1-q)p_C-r^2(1-x^2)(1-y^2)\right].
}
\tag{R3}
\]

This independently verifies the full sign formula and all its normalizers.

For \(x=y=r=1/2\) and \(z=s=1/10\), I obtained by hand

\[
\begin{gathered}
\lambda=\frac18,\quad \nu=\frac1{100},\quad
T=\frac1{800},\quad
\mathscr D=\frac{21627}{160000},\\
A=\frac{199}{10000},\quad
B=q=\frac{19}{64},\quad B_I=\frac5{32}.
\end{gathered}
\]

The resulting probabilities are

\[
p_C=\frac{100}{2403},\qquad
p_I=\frac{2278}{2403},\qquad
p_{CI}=\frac{75}{2403}.
\]

The numerator of their covariance, over the common denominator \(2403^2=5774409\), is

\[
75\cdot2403-100\cdot2278=-47575.
\]

Therefore

\[
\delta_u=-\frac{95150}{5774409}<0,
\]

as claimed. As a separate normalization check using cycle high-temperature sums, this same example has

\[
G_{uw}=\frac{134}{267},\qquad
f_u=\frac{36}{267},\qquad
f_w=\frac{68}{267}.
\]

The switching probability \(G_{uw}f_w/f_u\) is \(2278/2403=p_I\), agreeing with the direct sector calculation.

For \(z=s=\varepsilon\), the exact denominator tends to \(\lambda=xyr>0\), and \(p_C=O(\varepsilon^2)\). Equation (R3) then gives

\[
\delta_u
=-\frac{2r(1-x^2)(1-y^2)}{xy}\varepsilon^2
+O(\varepsilon^4).
\]

The negative coefficient is strict for every fixed \(x,y,r\in(0,1)\). This asymptotic establishes a whole small-\(\varepsilon\) regime; the exact rational example already establishes the sign without a limiting argument.

The failure is an association failure in the mixture of the four parity sectors. Product support within each conditional sector does not imply association of their mixture.

## 4. The tree comparison and its strict positive example

On a finite tree, deleting an edge separates the graph into two components. Summing source parities over either component forces the edge parity to equal the number of sources there modulo two. Thus each color has a unique parity pattern, with no cycle-sector mixture.

Under \(\mu_0\otimes\mu_{A_u}\), the source-odd edges are forced, and the other total-support edges are independent Bernoulli variables with probabilities \(t_e^2\). Both \(K_u-1\) and \(I_u\) increase in these variables. Association follows by the elementary product-measure induction given in the author note: conditional covariances are nonnegative by induction, while the two conditional means increase with the last Bernoulli variable. This proves \(\delta_u\ge0\) on trees without assuming an FKG property for general current laws.

For the path \(a-u-w-b-c\), the source-odd edges are exactly \(au,bc\). If \(X,Y\) are the independent support indicators of \(uw,wb\), with probabilities \(p,q\), then

\[
K_u-1=2XY,\qquad I_u=X.
\]

Consequently

\[
\delta_u=2\left[E(XY)-E(XY)E(X)\right]
=2pq(1-p)>0.
\]

This verifies the positive sign example. Together with the cycle example, it excludes either universal sign on all finite ferromagnetic graphs.

## 5. Series reduction preserves the required connectivity law

The series statement needs more than preservation of spin correlations or current parity. I independently verified both its normalized parity law and its conditional support kernel.

Replace an edge by an internally disjoint path with source-free internal vertices of degree two. Every current color has equal parity on the two incident edges at such a vertex, so its parity is constant along the path. For couplings \(J_1,\ldots,J_\ell\), the two path-parity weights are

\[
C=\prod_i\cosh J_i,\qquad
C\prod_i\tanh J_i.
\]

Let \(t_{\rm eff}=\prod_i\tanh J_i\) and \(J_{\rm eff}=\operatorname{arctanh}t_{\rm eff}\). These weights equal the corresponding effective-edge parity weights multiplied by the same factor \(C/\cosh J_{\rm eff}\). The factor cancels in every normalized law with sources at retained vertices. Thus the joint distribution of the two colors' effective parities is the compressed graph's distribution, with the same independence between the colors.

Given those parities, if at least one color is odd on a replacement path, every edge of the path is present. If both colors are even, its individual total-support edges are conditionally independent and have probabilities \(t_i^2\). Therefore

\[
P(\text{the whole replacement path is connected}\mid0,0)
=\prod_i t_i^2=t_{\rm eff}^2.
\tag{R4}
\]

This is exactly the support kernel for an effective edge with both colors even. Conditional on the graph's parity patterns, different replacement paths have independent such indicators because their interiors and edge sets are disjoint.

An incomplete path may connect a retained endpoint to some internal vertices, but it cannot create a connection to another retained vertex: the internal vertices have no other attachments. Connectivity between retained vertices is therefore determined precisely by which replacement paths are fully connected. The entire retained-vertex connectivity partition has the compressed graph's law. In particular, the joint law of \(K_u,I_u\) is preserved.

The author states this connectivity conclusion and does not claim a deterministic bijection of full integer-count configurations. The source-free, degree-two, and disjoint-interior conditions are all retained. Those conditions hold for the rectangle arcs used next.

## 6. The homogeneous rectangle is an induced nearest-neighbor domain

For \(L\ge3\), the vertex set

\[
V_L=\{(0,j,0),(2,j,0):0\le j\le L\}
\cup\{(1,0,0),(1,L,0)\}
\]

has exactly the edges of a rectangle perimeter. The two long sides have horizontal distance two, and no interior middle-column vertex is retained. The two middle vertices at the short sides have vertical distance \(L\ge3\). All nearest-neighbor pairs in this vertex set are therefore consecutive perimeter vertices. This verifies the induced-subgraph assertion, not merely the existence of an embedded cycle after selected edges are deleted.

With

\[
u=(0,0,0),\ w=(1,0,0),\
a=(2,0,0),\ b=(2,L,0),\ c=(0,L,0),
\]

the five arcs have lengths \(1,1,L,2,L\). Uniform coupling \(J\), with \(t=\tanh J\), gives the effective parameters

\[
x=y=t,\qquad r=t^2,\qquad z=s=t^L.
\]

Thus \(\lambda=t^4\), \(\nu=t^{2L}\), and \(\mathscr D=(\lambda+\nu)(1+\lambda\nu)\). The source-sector formulas simplify to

\[
A=2\nu-\nu^2,\qquad B=2\lambda-\lambda^2,
\]

so the numerator of \(p_C\) is

\[
\lambda A+\nu B+\lambda\nu(\lambda+\nu)=4\lambda\nu.
\]

Moreover,

\[
1-q=(1-t^2)(1-t^6),\qquad
B-B_I=t^4(1-t^2)^2.
\]

Dividing the second expression by the first cancels one \(1-t^2\) and uses \(1-t^6=(1-t^2)(1+t^2+t^4)\). Equation (R3) becomes exactly

\[
\boxed{
\delta_u
=\frac{2\nu(1-t^2)(1-t^6)}{\mathscr D}
\left[\frac{4\lambda\nu}{\mathscr D}
-\frac{t^4}{1+t^2+t^4}\right].
}
\tag{R5}
\]

All factors outside the bracket are positive. Since \(\mathscr D\ge\lambda\), the condition

\[
4t^{2L}<\frac{t^4}{1+t^2+t^4}
\]

is sufficient for a negative sign. For each fixed \(0<t<1\), its left side tends to zero and its right side is positive, so a finite integer \(L\ge3\) exists. This is uniform-coupling existence at each finite positive \(J\); it does not use an approximation to a special coupling.

I also independently obtained the homogeneous \(t=1/2,L=4\) example by hand:

\[
p_C=\frac{1024}{69649},\qquad
p_I=\frac{66625}{69649},\qquad
p_{CI}=\frac{880}{69649}.
\]

Hence

\[
\delta_u
=2\frac{880\cdot69649-1024\cdot66625}{69649^2}
=-\frac{13865760}{4850983201}.
\]

The threshold in (R5) is \(1/21\), as recorded in the author note. This check is consistent with the analytic sufficient condition.

## 7. Pendant paths retain the negative value with all port separations large

Attach paths in the positive third-coordinate direction at \(a,b,c\), of lengths \(m,2m,3m\), and use their endpoints as ports:

\[
a_m=(2,0,m),\qquad
b_m=(2,L,2m),\qquad
c_m=(0,L,3m).
\]

The three supporting columns have pairwise horizontal \(\ell^1\) distances at least two. Consequently no nearest-neighbor edge joins different arms. A vertex at height one is adjacent to exactly its own foot among the plane vertices, and a higher arm vertex is adjacent to no plane vertex. Each arm has only its consecutive vertical edges. Thus taking the induced graph adds exactly the three intended pendant paths, without extra chords or shortcuts.

The third coordinates of the endpoints differ pairwise by at least \(m\), and each is at least \(m\) above either root. The required root-port and port-port distances are therefore at least \(m\), in particular in the ambient \(\ell^\infty\) metric. There are no coincident marks.

For a vacuum current, deleting a pendant edge leaves no source on the detached tip side, so its parity is even. For the current with sources \(\{u,a_m,b_m,c_m\}\), that side contains exactly one source, so its parity is odd. Each arm is therefore fully connected in the total current, and its endpoint has the same component as its foot.

The normalization is also exact. Summing the arm counts gives products of \(\cosh J\) in the vacuum color and products of \(\sinh J\) in the sourced color. At each foot the odd arm parity leaves odd source parity in the cycle restriction of the second current. The cycle restrictions therefore have source sets \(\varnothing\) and \(\{u,a,b,c\}\), respectively. The arm factors are independent of every cycle sector and cancel in the normalized current laws.

The resulting cycle two-current law is exactly the preceding one for every choice of the three arm lengths. Arms cannot connect distinct feet, so \(I_u\) is unchanged. Replacing each endpoint port by its foot preserves \(K_u\) configuration by configuration under this factorization. Hence \(\delta_u\) is the same strictly negative number for every \(m\).

This establishes the author's finite-domain statement with a common coupling and all requested large separations. Since the construction works for every finite positive \(J\), it works at \(J=\beta_c(\mathbb Z^3)\) without knowing its numerical value. That parameter choice does not change the geometry of the domain.

## 8. The scope of the counterexample is stated correctly

The five-cycle is not itself a cubic subgraph. The series proof and the induced rectangle resolve that bipartiteness issue explicitly. The subsequent pendant extension proves more than a heterogeneous graph example: a proposed inequality uniform over finite induced cubic domains, with homogeneous coupling and separated ports, would also be false.

The construction does not exhaust \(\mathbb Z^3\) through free boxes. With the rectangle fixed and the arms growing, only a cycle with three rays is approached. Inserting the missing lattice vertices and edges changes the current law. The covariance under study has no established monotonicity in those added edges. It is therefore invalid to transfer the negative sign to the full infinite critical law merely because the finite couplings equal \(\beta_c\).

The previously proved critical nonroot bound and deterministic-window modulus concern that specified full critical law. The counterexample does not invalidate those results, the exact singleton-product transport theorem, or its nonnegative augmentation remainder.

In particular, the exact relations

\[
\frac{\delta_u}{q_u}
=\Omega_w-\Omega_u+\alpha_u,\qquad
\frac{\delta_u}{q_u}+\frac{\delta_w}{q_w}
=\alpha_u+\alpha_w
\]

are compatible with a negative \(\delta_u\). The sum identity does not impose a sign on each summand. The new result excludes using general finite-current association to promote the sum cancellation to separate bounds. An estimate specific to the full critical geometry remains a separate possibility.

## 9. Review conclusion

All source sets, complete count normalizers, conditional support probabilities, covariance factors, series hypotheses, and induced-domain geometric claims in the frozen author note have been independently checked. The exact rational signs agree with hand calculations. No amendment of the author text is required.

The result gives a definite obstruction to a general nonnegative-covariance lemma, including its homogeneous finite cubic-domain version. Its final statement accurately preserves the open distinction between such finite domains and the full infinite critical state. It supplies no conformal-limit or individual critical covariance estimate beyond that obstruction.
