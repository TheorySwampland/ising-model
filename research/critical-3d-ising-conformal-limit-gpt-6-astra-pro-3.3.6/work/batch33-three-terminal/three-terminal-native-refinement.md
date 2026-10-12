# Three-terminal native refinements and a sharp four-terminal obstruction

Unit **Ising 3.3.6**. Author: **/root**. Date: **2026-10-12 UTC**. Complete author candidate; no independent review has yet occurred. All mathematical derivations below are by hand. The original three-dimensional critical non-Gaussian conformal scaling-limit problem remains **OPEN**.

The retained vertices carry the original two-replica marginal, not a newly chosen overlap law. Eliminating an arbitrary finite decoration with at most three boundary vertices preserves a finite ferromagnetic pair-interaction Ising model. More strongly, the entire vector of retained even native kernels acquires a **completely positive covariance increment**, and every finite product moment increases. The proof uses the full membership-pinned FKG law from NQ, together with a one-vertex attachment cancellation. No affine three-terminal response formula is assumed.

The terminal threshold matters. On a finite nearest-neighbor four-leaf star, the actual covariance increment for two disjoint retained pairs is strictly negative after eliminating its center, although the full native covariance itself is zero. The eliminated four-terminal law is not assumed to stay in the pair-interaction Ising class. This is an obstruction to an unrestricted four-terminal extension, not negative native covariance in the original star or the critical cubic lattice.

## 1. Exact finite law and graph decomposition

Let \(G=(V,E)\) be finite, with finite \(J_e\ge0\), free boundary and zero field. Parallel pair strengths, if present in a representation, are added. Take two independent original samples \(\sigma,\sigma'\), put \(\eta_x=\sigma_x\sigma'_x\), and write
\[
K_S(\eta)=E[\sigma_S\mid\eta],\qquad S\subset V,\quad |S|\ {\rm even}.
\tag{TI1}
\]
Empty \(S\) gives \(K_\varnothing=1\), and repeated marks reduce by symmetric difference. The complete NQ source and paired report are retained in [the source ledger](source-ledger.md).

With normalized free partitions and \(A=\{\eta=+1\}\), the exact NQ identity is
\[
\rho(\eta)=\frac{2^{-|V|}Z_A(2J)Z_{V\setminus A}(2J)}{Z_V(J)^2},
\qquad
K_S(\eta)=G^{\rm f}_{A,2J}(S\cap A)
          G^{\rm f}_{V\setminus A,2J}(S\setminus A).
\tag{TI2}
\]
All allocations have positive probability. These native sectors retain every original induced edge at twice its original strength. Finite GKS gives \(0\le K_S\le1\). The NQ partition proof gives log-supermodularity of \(Z_A(2J)Z_{V\setminus A}(2J)\), so every posterior obtained by fixing any collection of individual memberships is FKG. This includes arbitrary complete retained membership configurations, rather than only all-plus pins. Complementing every remaining membership coordinate preserves this property.

Split \(V=W\sqcup I\). All original edges whose endpoints both lie in \(W\) belong to the retained graph \(G_0\). The other edges form a decoration on \(I\cup T\), where
\[
T=\{x\in W:\text{some positive-strength edge joins }x\text{ to }I\},
\qquad |T|\le3.
\tag{TI3}
\]
There are no further interactions. Isolated vertices and zero-strength edges cause no problem; zero-strength cross edges may be omitted in defining \(T\). In a preassigned two-piece representation, first move all edges between retained vertices into \(G_0\). This changes no Hamiltonian.

Write \(\xi=\eta|_W\), and let \(\bar\mu\) be the exact original spin marginal on \(W\). Define the coarse native kernel by its actual conditional expectation,
\[
\bar K_S(\xi)=E_{\bar\mu\otimes\bar\mu}[\sigma_S\mid\xi],
\qquad S\subset W,\ |S|\ {\rm even}.
\tag{TI4}
\]
The marginal of the original independent pair is exactly \(\bar\mu\otimes\bar\mu\). Therefore, before making any claim about the form of \(\bar\mu\),
\[
E_\rho[K_S\mid\xi]=\bar K_S(\xi),\qquad
E_\rho K_S=E_{\bar\rho}\bar K_S=g_S .
\tag{TI5}
\]

## 2. Elimination preserves a ferromagnetic Ising model at three terminals

For \(s\in\{-1,1\}^T\), sum only over the decoration interior:
\[
F(s)=2^{-|I|}\sum_{\tau\in\{-1,1\}^I}
       \exp H_{\rm dec}(s,\tau)>0 .
\tag{TI6}
\]
The absence of fields gives \(F(-s)=F(s)\). If \(|T|=0\) or \(1\), \(F\) is constant in its existing boundary variables. For two terminals it has the unique form \(F(s)=C e^{L s_1s_2}\), with \(C>0\) and \(L\ge0\). Indeed the two-terminal free correlation is nonnegative, so \(F(+,+)\ge F(+,-)\), and \(L=\frac12\log[F(+,+)/F(+,-)]\). Strict positivity and finiteness of every \(F\) make \(L\) finite.

For three terminals, set
\[
w_0=F(+,+,+),\quad
w_1=F(-,+,+),\quad
w_2=F(+,-,+),\quad
w_3=F(+,+,-).
\]
Global reversal specifies the other four values. If \(\ell_i=\log w_i\), then, by substituting these four configurations,
\[
F(s)=\exp\{c+L_{12}s_1s_2+L_{13}s_1s_3+L_{23}s_2s_3\},
\tag{TI7}
\]
where
\[
\begin{split}
4c&=\ell_0+\ell_1+\ell_2+\ell_3,\\
4L_{12}&=\ell_0+\ell_3-\ell_1-\ell_2,\\
4L_{13}&=\ell_0+\ell_2-\ell_1-\ell_3,\\
4L_{23}&=\ell_0+\ell_1-\ell_2-\ell_3 .
\end{split}
\tag{TI8}
\]

Here all three \(L_{ij}\) are nonnegative. To prove this rather than assume a sign for an effective interaction, take the isolated finite decoration with all three terminal spins free, and condition its third terminal to \(+1\). The resulting finite spin measure is FKG: each original pair factor with \(J_e\ge0\) has the positive lattice property, products retain it, and fixing a coordinate retains it. The induced one-site factors after this pin are log-modular. The FKG theorem applied to the two increasing coordinate spins gives
\[
\operatorname{Cov}(\sigma_1,\sigma_2\mid\sigma_3=+1)\ge0
\quad\Longleftrightarrow\quad
w_0w_3\ge w_1w_2.
\tag{TI9}
\]
The equivalence is the exact two-by-two probability determinant; summation over interior spins has already produced the \(F\)'s. The other two pins give the other two inequalities. Equation TI8 thus gives \(L_{ij}\ge0\), all finite.

Multiplication of the retained original density by TI6 now proves that \(\bar\mu\) is precisely the finite free zero-field Ising law on \(W\), with each \(L_{ij}\) added to its original retained pair strength. Its native model uses **twice the resulting original strengths**. It does not use an effective native coupling obtained by doubling the decoration first and then eliminating it. No higher-order term exists for at most three zero-field boundary spins; the proof is the complete even expansion TI7.

## 3. A one-vertex attachment cancels from every retained moment

We first record an elementary finite cancellation. Suppose a free zero-field Ising graph on \(W_0\) is enlarged by arbitrary additional vertices and edges that meet \(W_0\) in at most one vertex \(t\). If the added portion meets no vertex, its partition is a constant factor. If it meets \(t\), its interior partition with \(\sigma_t=s\) has equal values for \(s=\pm1\), by simultaneously reversing every spin in that added portion. The added factor is again independent of the retained spin configuration. Hence
\[
\text{the entire original spin marginal on }W_0
\text{ is unchanged by such an attachment.}
\tag{TI10}
\]
This statement concerns the entire marginal, not only a terminal pair. It applies to disconnected added pieces as well, by the same simultaneous spin flip or by factorizing the detached components.

Now fix any complete retained overlap \(\xi\). If both colors occur in \(T\) and one color has at least two representatives, that color is unique since \(|T|\le3\); choose it as \(\varepsilon\). If \(T\) is nonempty and all its terminals have one color, choose that color. If each color occurs at most once, including \(T=\varnothing\), choose either color. In every case the number of boundary terminals of the opposite color is at most one, and in the last case both color sectors satisfy TI10.

Use the remaining coordinates
\[
z_x=\mathbf1_{\{\eta_x=\varepsilon\}},\qquad x\in I.
\tag{TI11}
\]
The exact conditional law \(q_\xi\) of \(z\) is strictly positive and log-supermodular, by TI2 and its membership-pinned FKG statement. If \(\varepsilon=-1\), this is the full coordinate-complement version of the same lattice law.

For \(S\subset W\), partition its fixed retained marks as \(S_\varepsilon\) and \(S_{-\varepsilon}\). If either cardinality is odd, one free sector moment vanishes, so \(K_S\) is identically zero on this whole fiber. Otherwise the opposite-color sector meets the decoration through at most one terminal. TI10 says its **entire retained spin marginal**, and hence its \(S_{-\varepsilon}\) moment, is independent of \(z\). This factor is nonnegative.

The \(\varepsilon\)-sector contains a fixed retained vertex set and the interior vertices for which \(z_x=1\). Increasing \(z\) enlarges that induced native graph at fixed nonnegative strengths \(2J\). The domain GKS argument from NQ raises every fixed even free moment: introduce the additional vertices as isolated and then turn on the added nonnegative interactions. The sector factor for \(S_\varepsilon\) is therefore increasing, including cases in which it starts at zero because of component parity. Multiplying by the constant opposite-sector factor proves
\[
\boxed{\quad
z\longmapsto K_S(\xi,z)\text{ is nonnegative and increasing,
simultaneously for every even }S\subset W .
\quad}
\tag{TI12}
\]
If both terminal color counts are at most one, all these functions are constant. The orientation may depend on \(\xi\); no claim is made that the kernels are globally increasing in an unpinned allocation.

## 4. Complete positivity from a conditional FKG martingale

The following finite lemma distinguishes a completely positive matrix from a matrix that is merely PSD and entrywise nonnegative.

Let \(q\) be a strictly positive log-supermodular law on \(\{0,1\}^m\), and let \(f=(f_1,\ldots,f_n)\) be a finite vector of real increasing functions. Reveal its coordinates in any fixed order. At a prefix \(a=(z_1,\ldots,z_{j-1})\), put
\[
p_j(a)=q(z_j=1\mid a)\in(0,1),\qquad
d_{i,j}(a)=E_q[f_i\mid a,z_j=1]-E_q[f_i\mid a,z_j=0].
\tag{TI13}
\]
Every prefix-conditioned law is again positive and log-supermodular. Its FKG inequality applied to \(f_i\) and \(z_j\) gives
\[
p_j(a)(1-p_j(a))\,d_{i,j}(a)
=\operatorname{Cov}_q(f_i,z_j\mid a)\ge0.
\tag{TI14}
\]
Thus \(d_j(a)\) is componentwise nonnegative. The vector Doob increment has the exact form
\[
E[f\mid z_1,\ldots,z_j]-E[f\mid z_1,\ldots,z_{j-1}]
=(z_j-p_j(a))d_j(a).
\]
Distinct martingale increments are orthogonal entry by entry. Summing their covariances gives the finite representation
\[
\boxed{\quad
\operatorname{Cov}_q(f)
=\sum_{j=1}^m\sum_a
 q(a)\,p_j(a)(1-p_j(a))\,d_j(a)d_j(a)^{\mathsf T}.
\quad}
\tag{TI15}
\]
This is a finite sum of outer products of nonnegative vectors, with nonnegative coefficients: a completely positive matrix. No numerical decomposition, enumeration program, or infinite cone closure is involved. If \(m=0\), the sum and covariance both vanish. Additive constants or signs of the function values do not affect TI15; only increasing order was needed. The later product statement uses nonnegative values separately.

Apply TI15 to \(q_\xi\) and the functions TI12. For any finite even-source list \(S_1,\ldots,S_n\subset W\), it proves complete positivity of every conditional covariance matrix
\[
R(\xi)=
\big(\operatorname{Cov}_\rho(K_{S_i},K_{S_j}\mid\xi)\big)_{i,j}.
\tag{TI16}
\]
The finite average over \(\xi\) is completely positive as well. Using TI5 and total covariance gives the main comparison:
\[
\boxed{\quad
C_G^{\rm native}=C_{\bar G}^{\rm native}+R,\qquad
R=E_{\bar\rho}R(\xi)\text{ completely positive}.
\quad}
\tag{TI17}
\]
In particular every entry of \(R\) is nonnegative, and
\[
0\le R_{ij}\le\sqrt{R_{ii}R_{jj}} .
\tag{TI18}
\]
The matrix \(C_{\bar G}^{\rm native}\) is the covariance of the exact retained model from TI7, not the covariance under a product of separately chosen local native laws. TI17 does not assert that the baseline matrix is entrywise nonnegative on an arbitrary retained graph.

## 5. Products and nonnegative polynomials on the same native vector

On the fixed fiber, all \(K_{S_i}\) are nonnegative and increasing. Inductively the product of any preceding sublist is increasing and nonnegative. Applying FKG to that product and the next kernel yields
\[
E_\rho\!\left[\prod_{i=1}^n K_{S_i}\,\middle|\,\xi\right]
\ge \prod_{i=1}^n E_\rho[K_{S_i}\mid\xi]
=\prod_{i=1}^n\bar K_{S_i}(\xi).
\tag{TI19}
\]
Repeated sets, empty sources and the empty list are allowed; for the empty list both sides are one. Averaging gives
\[
E_\rho\prod_{i=1}^n K_{S_i}
\ge E_{\bar\rho}\prod_{i=1}^n\bar K_{S_i}.
\tag{TI20}
\]
A finite polynomial in this vector with nonnegative coefficients obeys the corresponding comparison by linearity. Linear terms have equality, from TI5. TI19 is not an assertion of association under the unconditional full law; averaging fibers with different retained means does not generally preserve their association.

## 6. Several decorations and exact successive marginals

Let \(V=W\sqcup I_1\sqcup\cdots\sqcup I_m\), with no positive-strength edges between different \(I_j\)'s, and with each \(I_j\) attached to the retained set through \(T_j\subset W\), \(|T_j|\le3\). Put every original edge with both endpoints in \(W\) into the retained graph first. Each eliminated decoration adds only finite nonnegative pair strengths within \(T_j\), and all those vertices remain retained. No added edge enters a still uneliminated interior.

At every elimination step, the current graph is again a finite free zero-field ferromagnetic Ising model. Its original spin law is the actual marginal of the initial original law on the vertices not yet removed. The two replicas remain independent after marginalization. Consequently, if \(\eta^{(j)}\) is the overlap on those vertices, the current native kernel is exactly
\[
K_S^{(j)}=E[\sigma_S\mid\eta^{(j)}],
\qquad S\subset W,
\tag{TI21}
\]
where all conditional expectations are taken on the same original pair probability space. The sigma-algebras are genuinely nested. Applying TI17 at each step and summing gives
\[
C_{\rm full}^{\rm native}-C_{\rm final}^{\rm native}
=\sum_{j=1}^m R_j ,
\qquad R_j\text{ completely positive}.
\tag{TI22}
\]
Equation TI20 composes in the same direction. The exact final spin marginal, final native-vector law and total covariance difference are independent of the chosen elimination order, though the individual summands need not be.

All marked vertices must remain in \(W\). The claim does not transfer arbitrary monomials involving eliminated spins into unchanged spin monomials on the retained graph. It also makes no signed-polynomial comparison. The graph model may have effective non-nearest-neighbor edges or strengths above a preassigned bound after compression; those facts must be accounted for in any later geometric or critical-mass application.

## 7. Four terminals: negative covariance increment on a finite star

The restriction to three terminals has a concrete actual-law boundary. Consider the finite star with center \(0\), leaves \(1,2,3,4\), no other edges, and the same finite original strength \(J>0\) on each edge. This graph embeds as a nearest-neighbor subgraph of \(\mathbb Z^3\), for example with leaves \(\pm e_1,\pm e_2\). This finite graph is not the full infinite critical model.

Retain all four leaves and eliminate the center. Write
\[
h=\tanh J,\qquad u=\tanh(2J),\qquad
p=\frac{1+h^2}{2}\in(1/2,1).
\tag{TI23}
\]
In the original tree spin law, the center spin is uniform and the four variables \(\sigma_0\sigma_i\) are independent with mean \(h\), as follows directly by changing variables in the finite Hamiltonian. In two independent replicas, \(\eta_0\) is uniform and independent of
\[
\zeta_i=\eta_0\eta_i,\qquad
q(\zeta_i=+1)=p ,
\]
and these four \(\zeta_i\)'s are independent. This is the original overlap law, not a new Bernoulli surrogate.

For \(S=\{1,2\}\) and \(T=\{3,4\}\), the full native kernels are
\[
K_S=u^2\mathbf1_{\{\zeta_1=\zeta_2=+1\}},\qquad
K_T=u^2\mathbf1_{\{\zeta_3=\zeta_4=+1\}}.
\tag{TI24}
\]
They depend on disjoint independent edge-overlap variables, hence
\[
\operatorname{Cov}_\rho(K_S,K_T)=0.
\tag{TI25}
\]

Fix the retained overlap \(\xi=(+,+,-,-)\). The two center colors have equal positive conditional probability: either choice has two equal and two unequal edge overlaps. The conditional vector \((K_S,K_T)\) is therefore \((u^2,0)\) or \((0,u^2)\), each with probability one half. Thus
\[
\operatorname{Cov}_\rho(K_S,K_T\mid\xi)
=-u^4/4<0 .
\tag{TI26}
\]
For instance \(J=\frac12\operatorname{arctanh}(1/2)\) is finite and positive, gives \(u=1/2\), and makes TI26 exactly \(-1/64\). Every involved retained configuration has positive original probability.

Even the **averaged** covariance increment is strictly negative. Set \(a=p^4+(1-p)^4\). If all four retained overlap signs agree, their total probability is \(a\); the conditional center-agreement probability is \(p^4/a\), and both native kernels equal \(u^2\) on that center event and zero otherwise. Their weighted contribution to the mean conditional covariance is
\[
u^4\,\frac{p^4(1-p)^4}{a}.
\]
If the two signs in \(S\) agree and those in \(T\) agree with the opposite value, the total probability is \(2p^2(1-p)^2\), and TI26 applies. In every other retained configuration at least one of the two native pair kernels is identically zero. These three explicit cases exhaust the nonzero conditional covariance contributions. Therefore
\[
\begin{split}
E_{\bar\rho}\operatorname{Cov}_\rho(K_S,K_T\mid\xi)
&=u^4\left(\frac{p^4(1-p)^4}{a}
                   -\frac12p^2(1-p)^2\right)\\
&=-\,\frac{u^4p^2(1-p)^2(2p-1)^2}{2[p^4+(1-p)^4]}<0 .
\end{split}
\tag{TI27}
\]
The second equality uses
\(p^4+(1-p)^4-2p^2(1-p)^2=(2p-1)^2\).
It is a hand identity, not a numerical scan.

Define the coarse kernels here only by the actual retained conditional expectation TI4. The tower identity TI5 and TI25 give
\[
\operatorname{Cov}_{\bar\rho}(\bar K_S,\bar K_T)
=\frac{u^4p^2(1-p)^2(2p-1)^2}{2[p^4+(1-p)^4]}>0 .
\tag{TI28}
\]
Thus the unrestricted four-terminal analogue of the entrywise comparison TI17 fails under the actual original law. Its unconditional covariance matrix difference is still PSD by total covariance; the negative off-diagonal entry is entirely compatible with that fact.

We have not asserted that this four-terminal marginal can be represented using only nonnegative pair interactions. A general even boundary log weight on four spins can contain a four-spin term. The example disproves a boundary-size-only extension to four terminals, including its fiberwise and averaged nonnegative-entry conclusions; it does not disprove a narrower four-terminal theorem with additional effective-law or structural hypotheses.

## 8. What this pays and what remains unpaid

Equations TI7–22 give a finite three-terminal closure: exact original ferromagnetic marginal, simultaneous monotonicity on every retained-overlap fiber, a finite nonnegative Gram representation of the full even-vector covariance increment, and all finite product comparisons. The one-vertex cancellation and the common orientation are essential. With four terminals split two and two, the two colors can both affect retained moments and produce the opposing responses in TI26.

The finite positivity statement can transmit any independently proved retained baseline covariance sign or lower bound:
\[
\operatorname{Cov}_{\bar\rho}(\bar K_S,\bar K_T)\ge b
\quad\Longrightarrow\quad
\operatorname{Cov}_{\rho}(K_S,K_T)\ge b
\qquad (|T_{\rm boundary}|\le3).
\tag{TI29}
\]
It supplies no baseline sign on every retained graph. The terminal notation in this display refers to the decoration boundary; the two marked even sets are arbitrary subsets of the retained vertices.

This manuscript does not prove unrestricted disjoint native covariance positivity, association of the unconditioned native vector, a comparison for arbitrary four-terminal decorations, a uniform critical covariance or response amount, or a sufficiently large retained fraction of the original Gaussian source. Effective edge lengths and strengths are not silently placed into the nearest-neighbor bounded-strength hypotheses of the earlier cycle-rank cost. There is no infinite-state or infinite-decoration passage here. Fixed exponent, pure-power normalization, unique all-real-mesh limiting field, a non-Gaussian floor and the full prescribed OS/Möbius package remain open.

## 9. Source and authorship limits

NQ's complete fixed original law, its full finite partition-supermodularity proof and all membership-pinned FKG consequences are the mathematical source. Its even-moment domain monotonicity is used exactly at fixed ferromagnetic strengths. The complete paired NQ report is retained and was previously read by root at the same exact bytes. Root had earlier coauthored NQ; that authorship and the old source review contribute zero independent votes to this new candidate.

The preceding two-terminal line motivated this investigation, but no unpublished vector theorem, affine interpolation, primary-paper excerpt or peer PASS is used as a proof premise. The three-terminal log-weight proof, the conditional FKG martingale Gram formula, their application and the exact four-terminal star obstruction were derived here by root. The identities are proved analytically, including all finite or zero-interaction endpoints used above.

The companion source ledger separates fresh fixed-commit retrieval and current operative rereading from earlier complete source readings. No fresh reading of NQ's deeper ancestors or of their primary papers is claimed. A complete new nonauthor review of the entire TI1–29 manuscript, not an approval of this summary, remains required before adoption.
