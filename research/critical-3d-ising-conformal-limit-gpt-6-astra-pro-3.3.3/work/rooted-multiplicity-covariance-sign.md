# The rooted multiplicity/connection covariance has no universal sign

Written 2026-10-06. This note answers the finite-graph sign question left by [deterministic-window-augmentation-modulus.md](deterministic-window-augmentation-modulus.md). The covariance can be strictly negative. A complete five-cycle current calculation gives an exact rational example, and exact series reduction transfers the mechanism to finite induced nearest-neighbor subgraphs of \(\mathbb Z^3\) with one common positive coupling. Pendant source paths can place all three ports arbitrarily far from the roots and from each other without changing the covariance. The common coupling may be the actual cubic-lattice \(\beta_c\).

These finite free domains are thin cycles with attached paths. They do not approximate the infinite critical state by free boxes. The result refutes a general finite-graph nonnegative-covariance lemma, including one claimed uniformly over finite induced cubic domains at that coupling; it does not refute a sign statement restricted to the specified full infinite critical lattice.

## 1. The exact sign question

On a finite connected graph with positive finite couplings, use the complete current weights

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
\mu_A(n)=w(n)/Z_A.
\tag{1}
\]

Let \(u,w\) be distinct vertices, let \(P\) be an odd set of distinct ports disjoint from them, and put

\[
A_u=\{u\}\cup P,\quad Q_u=\mu_0\otimes\mu_{A_u},\quad
N=n_0+n_{A_u},\quad
K_u=|P\cap C_u(N)|,\quad
I_u=\mathbf1_{\{u\leftrightarrow w\text{ in }N\}}.
\]

The quantity at issue is

\[
\delta_u=\operatorname{Cov}_{Q_u}(K_u-1,I_u).
\tag{2}
\]

Every component of a current contains an even number of its sources, and \(\partial N=A_u\). Thus, when \(P=\{a,b,c\}\), the root component contains either one or three ports. With

\[
\mathcal C=\{u,a,b,c\text{ belong to one component of }N\},
\]

we have the deterministic identity

\[
K_u-1=2\mathbf1_{\mathcal C},\qquad
\delta_u=2\operatorname{Cov}_{Q_u}(\mathbf1_{\mathcal C},I_u).
\tag{3}
\]

Both events in (3) increase when support edges are added. That observation alone supplies no association inequality for this double-current law. The calculation below uses its exact normalized distribution.

## 2. Complete parity decomposition on one cycle

Take the five-cycle, in cyclic order,

\[
u-w-a-b-c-u,
\]

with \(P=\{a,b,c\}\). Write

\[
t_{uw}=x,\quad t_{wa}=y,\quad t_{ab}=z,\quad
t_{bc}=r,\quad t_{cu}=s,\qquad t_e=\tanh J_e\in(0,1).
\tag{4}
\]

Let \(\mathcal E\) denote the full cycle edge set, and define the two source joins

\[
H=\{uw,wa,bc\},\qquad H^{\mathrm c}=\{ab,cu\}.
\]

Both have boundary \(A_u=\{u,a,b,c\}\). The only even subgraphs of a cycle are \(\varnothing\) and \(\mathcal E\), so these are all the parity sectors of the two currents. Set

\[
\lambda=xyr,\qquad \nu=zs,\qquad
T=\prod_{e\in\mathcal E}t_e=\lambda\nu,\qquad
\mathscr D=(1+T)(\lambda+\nu).
\tag{5}
\]

For any edge, the sums of all even and all odd current counts are exactly

\[
\sum_{j\ge0}\frac{J_e^{2j}}{(2j)!}=\cosh J_e,
\qquad
\sum_{j\ge0}\frac{J_e^{2j+1}}{(2j+1)!}=\sinh J_e.
\tag{6}
\]

Consequently, with \(C_J=\prod_e\cosh J_e\),

\[
Z_0=C_J(1+T),\qquad Z_{A_u}=C_J(\lambda+\nu),
\qquad Z_0Z_{A_u}=C_J^2\mathscr D.
\tag{7}
\]

The complete joint sector law is therefore

| Vacuum parity | Source parity | Exact probability |
| --- | --- | --- |
| \(\varnothing\) | \(H\) | \(\lambda/\mathscr D\) |
| \(\varnothing\) | \(H^{\mathrm c}\) | \(\nu/\mathscr D\) |
| \(\mathcal E\) | \(H\) | \(T\lambda/\mathscr D\) |
| \(\mathcal E\) | \(H^{\mathrm c}\) | \(T\nu/\mathscr D\) |

These four probabilities sum to one. They integrate every nonnegative integer current count, including positive even counts. No current truncation is used.

Conditional on both parities, edge counts are independent. If either color is odd on an edge, the total support contains that edge surely. If both colors are even, the probability that the total edge is absent is \(\cosh^{-2}J_e\), and hence its probability of being present is

\[
1-\cosh^{-2}J_e=t_e^2.
\tag{8}
\]

When the vacuum parity is \(\mathcal E\), the full cycle is present and \(\mathcal C=I_u=1\). Its combined probability is \(T/(1+T)\).

When the vacuum parity is empty and the source parity is \(H\), the forced edges give the two components \(\{u,w,a\}\) and \(\{b,c\}\). Their possible joining edges are \(ab\) and \(cu\), independently present with probabilities \(z^2,s^2\). Thus

\[
\mathbb P(\mathcal C\mid\varnothing,H)=A:=z^2+s^2-z^2s^2,
\qquad I_u=1.
\tag{9}
\]

When the vacuum parity is empty and the source parity is \(H^{\mathrm c}\), contract the forced edges \(ab\) and \(cu\). The three remaining edges form a triangle between the components \(\{u,c\}\), \(\{a,b\}\), and \(\{w\}\). Let \(X,Y,R\) be the independent indicators for \(uw,wa,bc\), with probabilities \(x^2,y^2,r^2\). Then, exactly,

\[
\mathcal C=\{R=1\}\cup\{X=Y=1\},\qquad
I_u=\{X=1\}\cup\{Y=R=1\}.
\tag{10}
\]

It follows that

\[
\begin{aligned}
B&:=\mathbb P(\mathcal C\mid\varnothing,H^{\mathrm c})
=r^2+(1-r^2)x^2y^2,\\
q&:=\mathbb P(I_u=1\mid\varnothing,H^{\mathrm c})
=x^2+(1-x^2)y^2r^2,\\
B_I&:=\mathbb P(\mathcal C,I_u=1\mid\varnothing,H^{\mathrm c})
=r^2(x^2+y^2-2x^2y^2)+x^2y^2.
\end{aligned}
\tag{11}
\]

Here \(q\) is the conditional triangle probability, not the \(q_u\) used for the unconditional connection probability in the transport notes. In particular,

\[
B-B_I=r^2(1-x^2)(1-y^2)>0,\qquad
1-q=(1-x^2)(1-y^2r^2)>0.
\tag{12}
\]

## 3. An exact negative covariance

Denote the three unconditional event probabilities by \(p_C,p_I,p_{CI}\). The four normalized sectors give

\[
\begin{aligned}
p_C&=\frac{\lambda A+\nu B+T(\lambda+\nu)}{\mathscr D},\\
p_I&=\frac{\lambda+\nu q+T(\lambda+\nu)}{\mathscr D},\\
p_{CI}&=\frac{\lambda A+\nu B_I+T(\lambda+\nu)}{\mathscr D}.
\end{aligned}
\tag{13}
\]

There is a particularly short signed identity. The event \(I_u=0\) occurs only in the empty-vacuum, \(H^{\mathrm c}\)-source sector. Consequently,

\[
1-p_I=\frac{\nu}{\mathscr D}(1-q),\qquad
p_C-p_{CI}=\frac{\nu}{\mathscr D}(B-B_I),
\]

and hence

\[
\boxed{
\delta_u=
\frac{2\nu}{\mathscr D}
\left[(1-q)p_C-r^2(1-x^2)(1-y^2)\right].
}
\tag{14}
\]

For instance, take

\[
x=y=r=\frac12,\qquad z=s=\frac1{10}.
\tag{15}
\]

These parameters correspond to positive finite ferromagnetic couplings \(J_e=\operatorname{arctanh}t_e\). In this case,

\[
\lambda=\frac18,\quad \nu=\frac1{100},\quad
T=\frac1{800},\quad \mathscr D=\frac{21627}{160000},
\]

and

\[
A=\frac{199}{10000},\qquad B=q=\frac{19}{64},
\qquad B_I=\frac5{32}.
\]

The two empty-vacuum sector probabilities are \(20000/21627\) and \(1600/21627\), and the full-vacuum probability is \(27/21627=1/801\). Substitution into (13) gives

\[
p_C=\frac{100}{2403},\qquad
p_I=\frac{2278}{2403},\qquad
p_{CI}=\frac{75}{2403}.
\]

Therefore

\[
\boxed{
\operatorname{Cov}_{Q_u}(\mathbf1_{\mathcal C},I_u)
=-\frac{47575}{5774409},\qquad
\delta_u=-\frac{95150}{5774409}<0.
}
\tag{16}
\]

The mechanism can also be seen without selecting numbers. Keep \(x,y,r\in(0,1)\) fixed and take \(z=s=\varepsilon\downarrow0\). Then \(\nu=\varepsilon^2\), \(\mathscr D\to\lambda>0\), and \(p_C=O(\varepsilon^2)\). Formula (14), which is exact for every positive \(\varepsilon\), shows that the covariance is negative for all sufficiently small \(\varepsilon\). The leading term is

\[
\delta_u
=-\frac{2r(1-x^2)(1-y^2)}{xy}\varepsilon^2
+O(\varepsilon^4).
\tag{17}
\]

Equation (16) is a finite exact counterexample; the asymptotic in (17) is explanatory and is not being substituted for complete source weights. The conditional support laws in each sector are product laws, but their mixture need not have nonnegative covariance for the two increasing events. This is the precise failure of the proposed association step.

## 4. The sign is positive on a simple tree

On any finite tree, the parity of a current with a prescribed admissible source set is uniquely determined: the parity on an edge equals the number of sources on either side of its deletion, modulo two. Thus the vacuum parity is empty, the source parity is fixed, and the total support under \(Q_u\) has independent edges. Source-odd edges are surely present, while source-even edges have the probabilities in (8).

Increasing functions of independent Bernoulli variables have nonnegative covariance. This can be proved by induction on the number of variables: condition on the last variable, apply the induction hypothesis to the conditional covariance, and note that both conditional means increase with that variable. This argument is valid here because the support law has just been shown to be a product measure. Therefore \(\delta_u\ge0\) on trees.

A strict positive example uses the path

\[
a-u-w-b-c,\qquad P=\{a,b,c\}.
\]

The edges \(au,bc\) are source-odd and forced. The edges \(uw,wb\) have independent support indicators \(X,Y\), with probabilities \(p=t_{uw}^2\), \(q=t_{wb}^2\). Here

\[
K_u-1=2XY,\qquad I_u=X,
\]

so

\[
\boxed{\delta_u=2pq(1-p)>0.}
\tag{18}
\]

Together, (16) and (18) prove that the covariance has no universal sign on finite zero-field ferromagnetic graphs, even when the roots are adjacent and all marked vertices are distinct.

## 5. Exact series reduction for two-current connectivity

The five-cycle itself is not a cubic-lattice subgraph, since that lattice is bipartite. The following exact series reduction transfers the example to a suitable even cycle and also permits homogeneous couplings.

Replace an edge between retained vertices by a path whose internal vertices have degree two and are not current sources in either color. Distinct replacement paths have disjoint interiors. Let its couplings be \(J_1,\ldots,J_\ell>0\), with \(t_i=\tanh J_i\), and define

\[
t_{\rm eff}=\prod_{i=1}^{\ell}t_i,\qquad
J_{\rm eff}=\operatorname{arctanh}t_{\rm eff}.
\tag{19}
\]

At every internal vertex, each color has even boundary. Thus that color's parity is constant along the whole path. The summed weight for path parity zero or one is, respectively,

\[
\prod_i\cosh J_i,\qquad \prod_i\sinh J_i
=\left(\prod_i\cosh J_i\right)t_{\rm eff}.
\]

For the compressed edge those weights are \(\cosh J_{\rm eff}\) and \(\cosh J_{\rm eff}\,t_{\rm eff}\). The common factor \(\prod_i\cosh J_i/\cosh J_{\rm eff}\) is independent of parity, so it cancels from each normalized source law. The full parity law on the retained graph is exactly the compressed current parity law, in both colors.

Conditional on the two path parities, if at least one is odd, every edge is present in the total support. If both are even, the edges are independent and the entire path is connected with probability

\[
\prod_i t_i^2=t_{\rm eff}^2.
\tag{20}
\]

This is exactly the conditional total-support probability of the effective edge. The corresponding path indicators are conditionally independent for disjoint replacement paths. Since degree-two internal vertices have no other attachments, connectivity among retained vertices uses a replacement path precisely when that path is fully connected. It follows that **the entire connectivity partition of the retained marked vertices under \(\mu_0\otimes\mu_A\) is preserved by this reduction**. In particular, the joint law of \(K_u,I_u\) is preserved whenever all ports and roots are retained vertices.

This statement follows from the complete even and odd sums in (6), including the positive-even support kernel. Replacing the path solely by its source-parity law without checking (20) would not establish the required connectivity identity.

## 6. Uniform couplings on an induced cubic rectangle

Fix any \(t\in(0,1)\), and let every edge have coupling \(J=\operatorname{arctanh}t\). For an integer \(L\ge3\), take the induced subgraph of \(\mathbb Z^3\) with vertex set

\[
V_L=\{(0,j,0),(2,j,0):0\le j\le L\}
\cup\{(1,0,0),(1,L,0)\}.
\tag{21}
\]

It is the perimeter cycle of a rectangle of width two and height \(L\). Set

\[
u=(0,0,0),\quad w=(1,0,0),\quad
a=(2,0,0),\quad b=(2,L,0),\quad c=(0,L,0).
\tag{22}
\]

The omitted middle-column vertices prevent horizontal chords between the two long sides, which are at distance two. For \(L\ge3\), the two middle vertices at the short sides are also not adjacent. Thus the induced nearest-neighbor edges are exactly the cycle edges.

Compress the five arcs between the marked vertices. Their lengths, in the order of (4), are \(1,1,L,2,L\). By Section 5, the joint law of \(K_u,I_u\) is exactly the five-cycle law with

\[
x=y=t,\qquad r=t^2,\qquad z=s=t^L.
\tag{23}
\]

Now write

\[
\lambda=t^4,\qquad \nu=t^{2L},\qquad
\mathscr D=(\lambda+\nu)(1+\lambda\nu).
\]

In this specialization, \(A=2\nu-\nu^2\), \(B=2\lambda-\lambda^2\), and the numerator of \(p_C\) in (13) simplifies exactly to \(4\lambda\nu\). Also,

\[
1-q=(1-t^2)(1-t^6),\qquad
B-B_I=t^4(1-t^2)^2.
\]

Hence

\[
\boxed{
p_C=\frac{4\lambda\nu}{\mathscr D},\qquad
\delta_u=
\frac{2\nu(1-t^2)(1-t^6)}{\mathscr D}
\left[
\frac{4\lambda\nu}{\mathscr D}
-\frac{t^4}{1+t^2+t^4}
\right].
}
\tag{24}
\]

Because \(\mathscr D\ge\lambda\), we have \(p_C\le4\nu=4t^{2L}\). Thus the explicit sufficient condition

\[
\boxed{4t^{2L}<\frac{t^4}{1+t^2+t^4}}
\tag{25}
\]

implies \(\delta_u<0\). For every fixed \(t\in(0,1)\), some finite \(L\ge3\) satisfies (25).

For a concrete homogeneous example, \(t=1/2\) and \(L=4\) give

\[
p_C=\frac{1024}{69649},\qquad
\frac{t^4}{1+t^2+t^4}=\frac1{21},\qquad
\boxed{\delta_u=-\frac{13865760}{4850983201}<0.}
\tag{26}
\]

The existence statement applies in particular to \(t=\tanh\beta_c(\mathbb Z^3)\). It needs only that the actual critical coupling is positive and finite; no numerical approximation to \(\beta_c\) or critical exponent is used. The couplings on the finite graph then equal those of the actual cubic model. This is not a claim that the thin finite graph itself realizes the critical infinite-volume state.

## 7. Arbitrarily distant and mutually separated ports

Keep the rectangle and its adjacent roots fixed. Attach one pendant path to each of \(a,b,c\), using the positive \(z\) direction, with lengths \(m,2m,3m\), respectively. Let the actual ports be their endpoints

\[
P_m=\{a_m,b_m,c_m\},\quad
a_m=(2,0,m),\quad
b_m=(2,L,2m),\quad
c_m=(0,L,3m).
\tag{27}
\]

The graph consists of \(V_L\) and all vertices on these three vertical paths, with the induced nearest-neighbor edges. The three columns have pairwise horizontal \(\ell^1\) distance at least two, so no edges join them. A vertex at positive height has no nearest neighbor in the plane other than its own foot when its height is one. Thus the graph is still an induced cubic subgraph, now a unicyclic graph with three pendant paths.

Every port is at distance at least \(m\) from both roots, and distinct ports are at distance at least \(m\) from each other. All edges keep the same coupling \(J\).

Under \(Q_u=\mu_0\otimes\mu_{\{u,a_m,b_m,c_m\}}\), each pendant path has even vacuum parity and odd sourced-current parity along its entire length. One can see this by deleting any of its edges: the detached tip side contains no vacuum sources and exactly one source of the other color. Thus every pendant path is surely connected in the total current, and its port belongs to the same component as its foot.

The complete weights on these paths factor from the cycle weights. In the vacuum color each path contributes the product of its \(\cosh J\) factors. In the sourced color it contributes the product of its \(\sinh J\) factors, leaving exactly the cycle source set \(\{u,a,b,c\}\). These factors are independent of the cycle parity sector and cancel in the normalized laws. Therefore the cycle two-current distribution and the joint law of \(K_u,I_u\), with each endpoint port identified with its foot, are independent of the three path lengths.

We have proved the following finite-domain statement.

> For every fixed \(J\in(0,\infty)\), there exists an integer \(L\ge3\) and a sequence of finite induced nearest-neighbor subgraphs of \(\mathbb Z^3\), all with coupling \(J\), with fixed adjacent roots \(u,w\) and three distinct ports whose distances from the roots and from each other tend to infinity, such that \(\delta_u\) is the same strictly negative number for every member of the sequence.

In particular, this statement holds with \(J=\beta_c(\mathbb Z^3)\). It uses no repeated labels, zero couplings on retained edges, fields, or limiting infinite-coupling contraction.

## 8. Consequence for the actual critical transport question

The preceding counterexamples rule out a general proof of \(\delta_u\ge0\) based only on positive couplings, distinct odd ports, local roots, or large port separations. They also show why the product-support argument on trees cannot be applied to the parity mixture on a graph with a cycle.

They do not settle the sign of \(\delta_u\) in the specified full critical state on \(\mathbb Z^3\). The domains in Section 7 exhaust only a thin cycle with three rays, not cubic boxes. Adding the missing lattice edges changes both the source laws and the covariance; no monotonicity in those edges has been established for this quantity. The critical nonroot decay input used in the window note is a statement about the full critical lattice and cannot be assumed uniformly for these thin domains.

In that actual state, the window note still gives

\[
\frac{\delta_u}{q_u}=\Omega_w-\Omega_u+\alpha_u,\qquad
\frac{\delta_u}{q_u}+\frac{\delta_w}{q_w}
=\alpha_u+\alpha_w=o(1),\qquad g^2\le q_u\le1.
\tag{28}
\]

The new finite-graph result supplies no estimate of the negative part of either normalized covariance in (28). Therefore it does not turn that sum cancellation into an individual bound or a rate for \(\Omega_w-\Omega_u\). A theorem restricted to the full critical lattice, or an estimate of the negative parts using its additional spatial inputs, would still be needed for that route. No conclusion about the original non-Gaussian conformal-limit problem follows from this counterexample.

## 9. Verification scope and provenance

All source normalizations and connectivity formulas above are derived from the complete current sums, not from a finite-count approximation. The general negative result uses only the exact parity sectors, their conditionally independent support kernels, and the series/pendant reductions. No numerical graph search was performed.

As an initial targeted diagnostic, the already frozen [exact transport fixture](../output/exact-singleton-product-transport-checks.json) was read without rerunning its current enumeration. Its stored values of \(\Omega_u\), the conditional augmented mean, and \(q_u\) give a positive \(\delta_u\) for that earlier choice of five-cycle couplings. This observation was not used as the proof of the positive sign in this note; (18) is an independent exact tree proof.

One short scalar computation with Python's exact `Fraction` arithmetic evaluated (13)–(16) and the homogeneous specialization (24)–(26). It performed no current or spin enumeration. The rational values in those equations were also independently checked by hand by the reflected-multipoint agent, who additionally checked the four parity sectors, the triangle event identities, series connectivity, and the induced-domain construction. The final text is frozen separately for a full independent review. Earlier frozen notes, indices, checkers, and reports have not been modified.
