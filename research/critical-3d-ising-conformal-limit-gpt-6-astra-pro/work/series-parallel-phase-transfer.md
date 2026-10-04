# Arbitrarily many phases on two-terminal series-parallel Ising networks

Research date: 2026-10-05. Starting remote main: `b92730d18d55ffd4b03a183ccee25a901d0653c6`. This is a bounded continuation of the O1/O2 Lee--Yang-response investigation. The old unit is read-only. All five complete original obligations remain open.

The [preceding four-phase proof](two-terminal-four-phase-response.md) proves the full-covariance response inequality on an arbitrary ferromagnetic graph when at most two phased sites are outside the tested terminals. This note exchanges that cardinality restriction for an explicit graph-decomposition restriction. On a two-terminal series-parallel network, every internal vertex may carry an arbitrary real phase. All terminal response ratios at real characteristic-function zeros are then controlled by the actual zero-field terminal correlation. A cactus corollary covers every terminal pair and every nonnegative source, of arbitrarily large finite support, at every ordered zero.

This is a theorem for the stated graph class, not for free cubic boxes or finite marginals of the full critical lattice. The cube already contains a K4 minor. Neither the unrestricted full-lattice modulus inequality nor a summable centered normalization flux has been proved. Numerical searches described at the end do not establish the unrestricted inequality. The general argument below uses only finite spin sums and elementary two-by-two linear algebra; it does not use DSS, CJN, a critical exponent, or a conjectural covariance inverse.

## 1. Exact transfer matrices

A two-terminal network has distinct labeled terminals x,y. It starts from positive finite-coupling edges and is built recursively by two operations. A series composition identifies only the right terminal of the first child with the left terminal of the second; all other vertices are disjoint. A parallel composition identifies corresponding terminal pairs and has disjoint interiors. Every edge belongs to exactly one child. Parallel edges are allowed and are ordinary additive Ising couplings. These conditions are part of the theorem, not optional bookkeeping conventions.

For a network H=(V,E) with K_e>0, put I=V minus {x,y} and define the unnormalized transfer matrix

\[
 M_H(\theta)_{s,t}
 =\sum_{\sigma_I}\exp\left(\sum_{uv\in E}K_{uv}\sigma_u\sigma_v
                         +i\sum_{v\in I}\theta_v\sigma_v\right),
 \quad \sigma_x=s,\quad\sigma_y=t.                         \tag{1}
\]

Terminal phases are excluded from (1). All interior phases are real, with no restriction on their size, sign, or number. Spin flip and conjugation give

\[
 M_H(\theta)=\begin{pmatrix}a&b\\\overline b&\overline a\end{pmatrix}.
 \tag{2}
\]

At zero phase, write a=A>0 and b=B>0. Zero-field spin flip gives the actual endpoint correlation and partition sum

\[
 g_H=G_H(x,y)=\frac{A-B}{A+B},\qquad Z_H=2(A+B).             \tag{3}
\]

For the networks considered below, A>B. This also follows by induction and does not have to be imported from GKS.

**Transfer theorem.** For every such network and every real interior phase vector,

\[
 \boxed{|a|>|b|,\qquad \frac{|b|}{|a|}\le\frac BA
          =\frac{1-g_H}{1+g_H}.}                           \tag{4}
\]

In particular a is nonzero. No normalized complex Gibbs probability or an inverse of a possibly vanishing characteristic function occurs in the proof.

## 2. The matrix proof for arbitrary network size

For a matrix of the form (2) with |a|>|b|, its determinant is |a|^2-|b|^2>0 and its two singular values are exactly |a|+|b| and |a|-|b|. Indeed MM* has equal diagonal entries |a|^2+|b|^2 and off-diagonal entry 2ab. Define

\[
 q(M)=\frac{|b|}{|a|},\qquad
 \gamma(M)=\frac{1-q(M)}{1+q(M)}
           =\frac{s_{\min}(M)}{s_{\max}(M)}.               \tag{5}
\]

Thus (4) is equivalent to gamma(M_H)>=g_H, together with positive determinant. Multiplication by a positive scalar and multiplication on either side by D(u)=diag(exp(iu),exp(-iu)) preserve q and gamma and retain the form (2).

For one edge, M=[[exp K,exp(-K)],[exp(-K),exp K]], so gamma(M)=tanh K=g_H. This starts the induction.

For series composition with shared vertex v, exact summation over its spin gives

\[
 M_H=M_1D(\theta_v)M_2.                                   \tag{6}
\]

The form (2) is closed under this multiplication, and determinants multiply and remain positive. For any invertible matrices U,V,

\[
 s_{\max}(UV)\le s_{\max}(U)s_{\max}(V),\qquad
 s_{\min}(UV)\ge s_{\min}(U)s_{\min}(V).
\]

The second inequality follows by applying ||Uw||>=s_min(U)||w|| first to w=Vz; the first is the operator norm inequality. Consequently

\[
 \gamma(M_H)\ge\gamma(M_1)\gamma(M_2)\ge g_1g_2.           \tag{7}
\]

At zero phase, multiplication of the two positive symmetric transfer matrices gives A=A1 A2+B1 B2 and B=A1 B2+B1 A2, so (3) gives exactly g_H=g1 g2. This proves (4) through a series step, with the actual zero-field correlation, not a separately chosen path bound.

For parallel composition, conditional independence of the DISJOINT interiors gives the entrywise product

\[
 M_H=M_1\odot M_2,\quad a=a_1a_2,\quad b=b_1b_2,
 \quad q(M_H)=q(M_1)q(M_2).                               \tag{8}
\]

The product q remains less than one. The inductive bounds give q(M_H)<=B1 B2/(A1 A2), which is B/A at zero phase. Equivalently,

\[
 g_H=\frac{g_1+g_2}{1+g_1g_2},\qquad
 \gamma(M_H)\ge\frac{g_1+g_2}{1+g_1g_2}.                   \tag{9}
\]

Equations (6)--(9) finish the finite recursive proof. They place no upper bound on the number of internal vertices or phases. Zero couplings and disconnected degeneracies may be treated by continuity for the polynomial inequality in Section 3, but the strict determinant and nonzero-derivative statements here are stated for the positive connected network.

## 3. Complete modulus and zero-response consequences

Add arbitrary real phases at the two terminals, and let F(theta) be the original ZERO-FIELD characteristic function, normalized by Z_H. Set A_theta=exp(i(theta_x+theta_y))a and B_theta=exp(i(theta_x-theta_y))b. Direct summation over the terminal spins yields

\[
 F=2\operatorname{Re}(A_\theta+B_\theta)/Z_H,\quad
 F_x=-2\operatorname{Im}(A_\theta+B_\theta)/Z_H,
\]
\[
 F_y=-2\operatorname{Im}(A_\theta-B_\theta)/Z_H,\quad
 F_{xy}=-2\operatorname{Re}(A_\theta-B_\theta)/Z_H.          \tag{10}
\]

It follows exactly that

\[
 F_xF_y-FF_{xy}=4(|a|^2-|b|^2)/Z_H^2>0,
\]
\[
 \mathcal J_{xy}:=(1+g_H^2)(F_xF_y-FF_{xy})
                 -g_H(F^2+F_x^2+F_y^2+F_{xy}^2)
 =\frac4{Z_H^2}\left[(1-g_H)^2|a|^2-(1+g_H)^2|b|^2\right]
 \ge0.                                                    \tag{11}
\]

The last sign is (4). In conditional-probability language, phi_++=a/A and phi_+-=b/B are the normalized characteristic functions of all internal spins under the two terminal pin patterns. Hence

\[
 \boxed{|\varphi_{++}(\theta_I)|\ge|\varphi_{+-}(\theta_I)|}
 \quad\hbox{for every real }\theta_I.                     \tag{12}
\]

This is the unrestricted-phase inequality previously sought, now proved on the stated graph class. It is not an inference from covariance Loewner order.

At any real zero F=0, the first identity in (11) implies Fx Fy>0; in particular neither derivative vanishes. The second identity becomes

\[
 (F_x-g_HF_y)(F_y-g_HF_x)\ge g_H F_{xy}^2\ge0,
 \qquad
 \boxed{g_H\le F_x/F_y\le g_H^{-1}.}                      \tag{13}
\]

To get the interval, divide by Fy^2 and use that (r-g)(1-gr)>=0 precisely on [g,1/g] for g>0. Thus this conclusion applies at later real zeros as well as the first one. It does not assert G^(-1)grad F>=0; the earlier later-zero tree obstruction to that different assertion remains valid.

## 4. What can be composed as a module, and a cactus corollary

The proof of Section 2 does not require a child network itself to be series-parallel. It only requires the child to have form (2), positive determinant at the chosen phases, and the bound (4) calibrated to its OWN zero-phase A,B. Any independently established child bound can therefore be substituted. In particular, the preceding four-phase theorem supplies such a module on an arbitrary finite connected pair ferromagnet with at most two phased interior sites. The bound follows from its nonnegative J identity. If a were zero, that bound would force b=0, contradicting the fixed-support edge/walk lower bound for the pinned amplitude; thus a is nonzero and |b|/|a|<=B/A<1. This establishes the required strict determinant as well. This optional module corollary uses those inherited inputs; the edge-based theorem of Sections 1--3 is self-contained.

A one-terminal attachment contributes diag(u,conjugate(u)) to the vertex at which it is attached. Provided u is nonzero, this is a scalar |u| times a diagonal phase and so is harmless in (6). At zero phase its factor is a positive scalar; it does not alter the endpoint correlation. Nonvanishing must be justified, not presumed.

For cactus graphs it has a direct finite proof. A cactus is a connected graph in which every block is an edge or a simple cycle; distinct blocks meet at at most one vertex. Prune a leaf block away from the path of blocks connecting the chosen terminals. An edge or a cycle, after its already pruned one-terminal factors have been absorbed as vertex phases and positive scalars, is a two-terminal series-parallel network. Closing its second terminal with a phase gives

\[
 u=a e^{i\eta}+b e^{-i\eta},\qquad
 |u|\ge |a|-|b|>0.                                      \tag{14}
\]

A cycle can be cut at the attachment vertex and any other cycle vertex into two internally disjoint paths, which is the required parallel representation before closing. Additional one-terminal factors at that vertex merely multiply u by a nonzero factor. The conjugate terminal value follows by spin flip. This proves recursively that every removed branch is a permitted one-terminal attachment.

The remaining chain of blocks is a series composition. Each cycle block on the chain is the parallel union of its two paths between the entry and exit vertices. Therefore (4), (12), and (13) hold for EVERY distinct terminal pair on every finite positive-coupling cactus, with arbitrary phases on every site.

For a single vertex, F=cos(theta) gives the statements directly. For at least two vertices, at any real zero, applying (13) to all pairs shows all phase derivatives are nonzero and have one common sign. Thus for every nonzero nonnegative source w, every real zero of r -> F(rw) is simple: its radial derivative is a nonzero sum of same-sign derivatives. Every ordered positive zero, whenever labeled, has the full covariance response-ratio bound on all pairs, including sites outside the source. The ordinary weighted Lee--Yang product guarantees the positive zeros exist; the new ratio and simplicity arguments do not need a first-zero cavity-phase restriction.

This extends the predecessor's first-zero cactus comparison to all phases and later zeros. It still does not prove the inverse-covariance cone at later zeros, and it concerns the cactus's actual law, not a cactus cut out of a larger interacting lattice.

## 5. Two precise boundaries of the method

**Adding a phase is not a monotone step.** Even on the four-site path 0-1-2-3 with tanh K=1/2, theta_0=theta_3=0 and (cos theta_1,sin theta_1)=(4/5,3/5), one has

\[
 g=1/8,\qquad \mathcal J_{03}(\theta_2=0)=81/2560.
\]

Adding the small negative phase (cos theta_2,sin theta_2)=(99/101,-20/101) gives instead

\[
 \mathcal J_{03}=712809/26114560<81/2560.                  \tag{15}
\]

Both are nonnegative, consistently with the theorem. Equation (15) refutes an attempted proof that just adds independent nonnegative phase gains. The matrix proof tracks phase cancellations and uses singular-value inequalities, rather than adding lower bounds from different phase sites.

**The cube is outside the topology hypothesis.** On the cube {0,1}^3 the four connected branch sets

\[
 \{000\},\quad \{001,011\},\quad \{010,110\},\quad
 \{100,101,111\}                                         \tag{16}
\]

are disjoint, and every pair has an edge between them. They give an explicit K4 minor. For completeness, a graph generated by the two-terminal series/parallel rules has a tree decomposition of width at most two that includes a bag containing its two terminals. Inductively an edge has its endpoint bag; for a series step attach the two child decompositions to the bag {x,v,y}; for a parallel step attach their terminal bags to {x,y}. All edges are covered and the bags containing a fixed vertex remain connected. Deleting edges/vertices or contracting a connected edge does not increase width: delete labels, or replace the two contracted labels by one in every bag. The latter's bags are connected because some bag contains both endpoints. A K4 cannot have width two, since the four connected subtrees of bags for its vertices are pairwise intersecting, and connected subtrees of a tree have the Helly property. Here is the short Helly argument: root the bag tree and choose, among the four subtrees, the one whose closest-to-root vertex v is deepest. For any other subtree, a path from an intersection with the chosen subtree to that other subtree's highest vertex passes through v, so that other subtree contains v. Thus all four labels occur in one bag. This contradicts bag size at most three.

Consequently a cubic box containing the cube is not an edge-built two-terminal series-parallel network for any terminal choice. This is an obstruction to APPLYING this proof, not a counterexample to (12) on cubic boxes. Nor can independent-interior formulas be used on overlapping subnetworks: the shared spins would be summed more than once, changing both the phase factors and the zero-field normalization.

There is also an algebraic obstacle to replacing the series/parallel steps by an arbitrary positive sum, as would arise in a proposed deletion/contraction proof. Take

\[
 M_1=\begin{pmatrix}5&3\\3&5\end{pmatrix},\quad
 M_2=\begin{pmatrix}3+4i&3\\3&3-4i\end{pmatrix},\quad
 Z_1=Z_2=\begin{pmatrix}5&3\\3&5\end{pmatrix}.
 \tag{17}
\]

Each M_j has |a|=5, |b|=3 and obeys (4) with g_j=1/4 and its displayed zero-phase comparator Z_j. Their sum still has positive determinant 80-36=44, but its squared amplitude ratio is 36/80=9/20, greater than the zero-phase sum's ratio squared 36/100=9/25. Thus it violates (4) calibrated against Z1+Z2. The associated normalized J is -45/1024. This is an exact algebraic counterexample to closure of the calibrated transfer condition under positive addition. It is NOT asserted that this pair and its zero-phase data are simultaneous deletion/contraction branches of a single physical Ising model. Establishing additional compatibility of such branches would be a substantive extra lemma, not a consequence of the matrix bound alone.

## 6. Research verdict and verification

The arbitrary-support modulus inequality has been proved here with an explicit topological hypothesis and without a phase-count restriction. The unrestricted claim on the actual critical three-dimensional lattice remains undecided. The theorem does not control the geometric source w_x(t)=psi(e^(-t)x) in that lattice, select a critical exponent, prove regular variation, make the centered zero-velocity flux summable, or prove a unique pure-power full limit. A large number of allowed phases on another graph class is not a replacement for any of these quantifiers.

Exploratory double-precision minimizations on positive-coupling graphs (including cubes and graphs with hidden spins) did not produce a robust negative normalized modulus difference. Joint coupling/phase searches on five and six sites likewise returned only roundoff-sized negative values. These computations are not a proof, a verified all-graph check, or an Ising counterexample. No numerical search outcome is used as a premise above. An attempted decomposition into separately positive homogeneous-degree matrices failed: its quartic block can have a negative eigenvalue while the total phase polynomial stays nonnegative. This is why that proposed route is not retained as a proof.

The accompanying checker uses integer complex transfer matrices, exact rational phase coordinates, and independently enumerated finite spin weights. It verifies series and parallel counting, the actual zero-phase correlations, the modulus bounds, exact terminal zeros, a family of growing ladders beyond feasible full spin enumeration, cactus all-pair cases, compositions of K4 modules certified by the previous theorem, and the concrete phase-decrease, positive-sum and cube-minor guards. Large-network recursion tests exercise implementations of the general written proof; they do not certify the unrestricted lattice conjecture. The archived preceding four-phase checker is rerun unchanged. No independent-agent, proof-assistant or literature-priority certification is asserted.

The next valid original-problem advance must go beyond this topology reduction: a comparison on genuinely multi-terminal lattice blocks, an unrestricted normalized modulus theorem, or a direct native estimate for centered scale flux. Further series/parallel constant optimization alone is not an O1/O2 success condition.
