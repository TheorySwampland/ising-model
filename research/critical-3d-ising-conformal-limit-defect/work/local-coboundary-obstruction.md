# Fixed local observables and the displacement normalization

Research date: 2026-10-08. This note closes the finite-range, multiple-slice exception left by [the single-slice noise theorem](local-noise-obstruction.md). In the actual critical straight-twist state, **every fixed local lattice observable**, after subtraction of its mean, either fails tightness at the elementary displacement normalization or has vanishing fluctuations at every fixed smooth test. The classification is by exact longitudinal differences. It includes nonlinear observables and arbitrary fixed transverse or longitudinal support.

The conclusion concerns ordinary random-distribution limits under pure multiplication and deterministic additions. It does not address mesh-dependent observables or growing support, nonlocal operators, or contact-renormalized Schwinger functionals. It does not negate the original bulk spin-field target.

## Local function and exact difference

Let \(\mu\) be the canonical critical straight-twist state and \(T\) longitudinal translation by one lattice step. For a bounded local real function \(G\), write

\[
G_k=G\circ T^k,\qquad \delta G=G\circ T-G.
\tag{1}
\]

Every local spin function can, after a fixed translation, be written

\[
F_k=f(X_k,\ldots,X_{k+r}),
\qquad X_k=(\sigma_{(x,y,k)})_{(x,y)\in A}\in E:=\{-1,1\}^{A},
\tag{2}
\]

for a finite transverse set \(A\) and integer \(r\ge0\). Unused coordinates in this rectangular support may simply be ignored. A fixed function is called a **difference up to a constant** if it has a pointwise identity \(F=c+\delta G\) with a fixed local \(G\). This is an algebraic identity on all spin configurations, not an identity only in \(L^2(\mu)\).

For real Schwartz \(h\), define the mean-subtracted displacement smear

\[
\mathscr D_a^F(h)=a^{-1}\sum_{k\in\mathbb Z}h(ak)(F_k-\mu F).
\tag{3}
\]

The sums are absolutely convergent at each fixed mesh.

## Classification theorem

One of the following alternatives holds. The first two statements concern every nonzero real Schwartz test \(h\); the third also allows the zero test.

* **No difference representation.** If \(F\) is not a difference up to a constant, then for every nonzero real Schwartz \(h\), all \(M\ge0\), and sufficiently small \(a\),

  \[
  \sup_c\mu(|\mathscr D_a^F(h)-c|\le M)
  \le C_{F,h}(\sqrt a+Ma^{3/2}).
  \tag{4}
  \]

* **One difference.** If \(F=c_0+\delta G\), with \(G\) not a difference up to a constant, then

  \[
  \sup_c\mu(|\mathscr D_a^F(h)-c|\le M)
  \le C_{F,h}(1+M)\sqrt a.
  \tag{5}
  \]

* **Two differences.** If \(F=c_0+\delta^2H\) for a fixed local \(H\), then

  \[
  \boxed{\quad
  \mathbb E|\mathscr D_a^F(h)|^2
  \le C_{F,h}\,a\log(2/a)\longrightarrow0.
  \quad}
  \tag{6}
  \]

  These smears also converge to zero in every finite \(L^p\), and all finite mixed-test moments converge to those of zero. No common \(L^p\) rate is asserted.

The alternatives exhaust all local \(F\), including constants in the third case. In the first two cases the probability of every fixed bounded interval tends to zero uniformly in its center, so arbitrary deterministic centering cannot restore tightness. In the third case deterministic additions can produce only deterministic finite-test limits. Thus **no fixed local observable produces a nondegenerate ordinary displacement random field under (3)**. A vector-valued local observable is covered component by component.

## Finite-word lemma

For \(r\ge1\), form the directed graph with vertices \(E^r\) and one edge for each word \((x_0,\ldots,x_r)\in E^{r+1}\), going from its first \(r\) letters to its last \(r\) letters. Give that edge weight \(f(x_0,\ldots,x_r)\). For \(r=0\), use one vertex and one self-loop for each letter. The graph is finite and strongly connected; a constant word supplies a self-loop.

The following two statements are equivalent:

\[
\begin{aligned}
&f(x_0,\ldots,x_r)=c+g(x_1,\ldots,x_r)-g(x_0,\ldots,x_{r-1});\\
&\text{every closed directed walk has weight }c\text{ times its length}.
\end{aligned}
\tag{7}
\]

The first statement telescopes on a closed walk. Conversely subtract \(c\) from every edge weight. Choose a root vertex and define \(g(v)\) as the weight of a path from the root to \(v\). This is well-defined: append the same return path to two such paths, and apply the zero-weight closed-walk property. Every edge then has weight \(g(\text{head})-g(\text{tail})\). For \(r=0\), (7) just says that every letter has the same value.

If (7) fails, there exist two words of the same length, with the same first and last \(r\) letters, whose sums of \(f\) over their fully contained windows differ. Here is an explicit construction. Take the root to be a constant-word vertex, and let \(c\) be the weight of its self-loop. Some closed walk \(C\) has weight different from \(c|C|\); otherwise (7) would hold. Connect the root to the start of \(C\) by \(P\) and return by \(Q\). Compare the two root-to-root walks

\[
PCQ\quad\text{and}\quad L^{|C|}PQ,
\tag{8}
\]

where \(L\) is the root self-loop. Their lengths are equal and their weights differ by \(\operatorname{weight}(C)-c|C|\ne0\). Their word realizations have the same end buffers. Adding identical root self-loops at both ends, if needed, makes these buffers disjoint without changing the weight difference.

Conversely, a difference up to a constant has identical total weight on two equal-length words with common end buffers. This also rules out a representation with a larger finite memory: any periodic configuration telescopes under such a representation, so its cycle averages must satisfy (7), and the graph construction already gives a potential with memory reduced by one.

Applying this lemma to \(F\) gives either the first alternative or \(F=c_0+\delta G\) with one fewer slice. Applying it to \(G\) gives either the second alternative or \(G=c_1+\delta H\), hence \(F=c_0+\delta^2H\). Constants and the zero-memory case are immediate. This proves exhaustiveness without a limit or an approximation.

## Noise from a word replacement

The finite-word lemma supplies two spin-block assignments \(\xi^0,\xi^1\) of a fixed length \(L\), with common first and last \(r\) slice letters, such that

\[
d:=\sum_{j=0}^{L-r-1}
\bigl[f(\xi^1_j,\ldots,\xi^1_{j+r})
-f(\xi^0_j,\ldots,\xi^0_{j+r})\bigr]\ne0.
\tag{9}
\]

For this section the Gibbs state may be any state of nearest-neighbor Ising with uniformly bounded couplings \(|\kappa_e|\le K\). Stationarity and criticality are unnecessary.

For a nonzero real Schwartz test \(h\), select an interval on which its sign is constant and \(|h|\ge h_0>0\). Place length-\(L\) blocks with starting sites in one arithmetic progression of spacing \(L+2r+2\), retaining those whose rescaled starts belong to this interval. Their number \(N_a\) is comparable to \(a^{-1}\).

Condition on all spins outside the finite union of these blocks, each with transverse cross-section \(A\). Different blocks share no interaction edge, so their conditional spin laws are independent. No window defining one \(F_k\) meets two selected blocks. Therefore the weighted sum decomposes into an exterior-measurable term and one contribution from each independent block.

Changing a selected block between the two assignments in (9) leaves every window crossing either end of the block unchanged: all such windows see the common end buffer. Only the fully contained windows contribute to the difference. If the block starts at \(b\), its contribution to

\[
T_a^F(h)=a^{1-\Delta}\sum_kh(ak)F_k
\]

changes by the deterministic amount

\[
a^{1-\Delta}
\sum_{j=0}^{L-r-1}h(a(b+j))
\bigl[f(\xi^1_j,\ldots,\xi^1_{j+r})
-f(\xi^0_j,\ldots,\xi^0_{j+r})\bigr]
=a^{1-\Delta}[d\,h(ab)+O(a)].
\tag{10}
\]

The error is uniform over selected starts and exterior configurations, because the number of internal windows is fixed and \(h'\) is bounded. The individual atom values can depend on the exterior; their difference in (10) does not. For all small enough \(a\), these differences have one sign and absolute value at least \(|d|h_0a^{1-\Delta}/2\).

Each fixed spin-block assignment has conditional probability at least

\[
\varepsilon=2^{-|A|L}e^{-2Kb_{A,L}}>0,
\tag{11}
\]

where \(b_{A,L}\) is the finite number of edges incident to the block. Apply the fair-coin decomposition and unequal-weight antichain estimate proved in [local-noise-obstruction.md](local-noise-obstruction.md). They allow the two atom locations to depend on the conditioned exterior and require only their uniform masses and common signed value gap. This proves

\[
\boxed{\quad
\sup_c\mu(|T_a^F(h)-c|\le M)
\le C_{F,h,K}(\sqrt a+Ma^{\Delta-1/2}).
\quad}
\tag{12}
\]

The estimate is also uniform over a family of tests with bounded first derivative and with the same fixed-sign lower bound on one common interval. Subtracting a deterministic mean only shifts the center. Equation (12) with \(\Delta=2\) proves (4).

## One exact difference

Suppose \(F=c_0+\delta G\). Longitudinal stationarity gives \(\mu F=c_0\). Reindex the absolutely convergent weighted sum:

\[
\mathscr D_a^F(h)
=\sum_k q_a(ak)G_k,
\qquad q_a(x)=\frac{h(x-a)-h(x)}a.
\tag{13}
\]

For nonzero Schwartz \(h\), \(h'\) is not identically zero. Moreover \(q_a\to-h'\) in the Schwartz topology, with uniformly bounded first derivative. Thus there is a common interval where \(q_a\) has one sign and is bounded away from zero for all sufficiently small \(a\).

If \(G\) is not a difference up to a constant, apply the uniform version of (12) with exponent \(\Delta=1\) and test \(q_a\). Equation (13) gives exactly (5). This argument does not require a Gaussian limit for the local process \(G_k\), nor an unproved uniform CLT for moving tests.

## Two exact differences

Suppose \(F=c_0+\delta^2H\). Stationarity again gives \(\mu F=c_0\), and exact reindexing gives

\[
\mathscr D_a^F(h)=\sum_k w_{a,k}H_k,
\qquad
w_{a,k}=a^{-1}[h(a(k-2))-2h(a(k-1))+h(ak)].
\tag{14}
\]

The coefficient sum is exactly zero. The integral formula for the second difference and the elementary Schwartz sampling bounds give

\[
\sum_k w_{a,k}=0,\qquad
\|w_a\|_1\le C_h,\qquad
\|w_a\|_2^2\le C_h a.
\tag{15}
\]

For example \(w_{a,k}=a\int_0^1\int_0^1h''(ak-a(s+t))\,ds\,dt\); all translated sampling estimates are uniform for \(s,t\in[0,1]\), \(a\le1\).

The established [critical local-probe comparison](critical-modulus.md) applies to the finite Walsh expansion of the fixed observable \(H\). After enlarging its constant to cover overlapping supports, it gives

\[
|\operatorname{Cov}_\mu(H_k,H_\ell)|
\le\frac{C_H}{1+|k-\ell|}.
\tag{16}
\]

Every coupling in the straight-twist state has absolute value \(\beta_c\), so this uses precisely the already proved signed-state theorem. It is not an assertion about arbitrary pinned-boundary magnetic fields.

Put \(N=\lceil a^{-1}\rceil\). For \(|n|\le N\), Cauchy–Schwarz gives \(\sum_k|w_{a,k}w_{a,k+n}|\le\|w_a\|_2^2\). For \(|n|>N\), use \((1+|n|)^{-1}\le a\) and \(\sum_{k,\ell}|w_{a,k}w_{a,\ell}|=\|w_a\|_1^2\). Therefore

\[
\begin{aligned}
\operatorname{Var}_\mu(\mathscr D_a^F(h))
&\le C_H\left[
\|w_a\|_2^2\sum_{|n|\le N}\frac1{1+|n|}
+a\|w_a\|_1^2\right]\\
&\le C_{F,h}a\log(2/a).
\end{aligned}
\tag{17}
\]

Its mean is zero by stationarity and (15), proving (6). Also \(|\mathscr D_a^F(h)|\le\|H\|_\infty\|w_a\|_1\le C\) deterministically. Interpolating this uniform bound with (6) proves convergence to zero in every finite \(L^p\). Hölder then gives the finite mixed-test moment statement. Only finite-test convergence is claimed in this alternative; a distribution-space tightness theorem is unnecessary for ruling out a nondegenerate random-distribution limit.

## Meaning for the defect route

There is a useful general version of the same classification. For a nonconstant local \(F\), iterating the finite-word lemma terminates after finitely many steps at

\[
F-\mu F=\delta^mH,
\qquad H\text{ is not a difference up to a constant},
\tag{18}
\]

with \(m\ge0\) and \(H\) chosen centered. Each potential has one fewer slice; reaching a constant potential would make \(F\) constant. The order is intrinsic. Constants in a difference representation are fixed by periodic configurations, and two local potentials with the same difference differ by a local shift-invariant function, which must be constant. The periodic-word test also excludes changing this conclusion by enlarging the finite memory or transverse support.

For an arbitrary real power \(\Delta\), put

\[
T_{a,\Delta}^F(h)=a^{1-\Delta}\sum_kh(ak)(F_k-\mu F).
\]

Its exact moved test is \(q_{a,m}=a^{-m}\delta_-^m h\), where \(\delta_-h(x)=h(x-a)-h(x)\). It converges in Schwartz space to \((-1)^mh^{(m)}\), which is nonzero whenever \(h\ne0\). The block-noise bound therefore gives

\[
\sup_c\mu(|T_{a,\Delta}^F(h)-c|\le M)
\le C\bigl(\sqrt a+Ma^{\Delta-m-1/2}\bigr).
\tag{19}
\]

Writing \(w_{a,m,k}=a^{1-\Delta}\delta_-^m h(ak)\), the covariance proof uses the exact coefficient norms

\[
\|w_{a,m}\|_1\le Ca^{m-\Delta},\qquad
\|w_{a,m}\|_2^2\le Ca^{2m+1-2\Delta},
\]

and gives

\[
\boxed{\quad
\operatorname{Var}(T_{a,\Delta}^F(h))
\le Ca^{2m+1-2\Delta}\log(2/a).
\quad}
\tag{20}
\]

For \(m=0\), \(H\) is centered; for \(m\ge1\), the coefficient sum also vanishes exactly. Consequently a nondegenerate pure-power random-field limit of a fixed local observable is possible only at the half-integer value \(\Delta=m+1/2\): above it there is non-tightness, and below it all centered fixed-test evaluations tend to zero in \(L^2\). **No existence, tightness, or Gaussianity assertion is made at that half-integer endpoint.** General below-threshold \(L^p\) convergence is not claimed; at displacement dimension \(2\), the stronger bounded-coefficient argument in the third alternative does give all finite \(L^p\) convergence.

## Scope of the obstruction

For any proposed ordinary random-distribution limit, evaluation at a fixed compactly supported smooth test must be tight. Equations (4)–(5) forbid this in the first two alternatives, even after any deterministic distribution-valued centering. In the last alternative, all centered finite-test laws tend to zero, so any random-distribution limit could only be deterministic.

The preceding single-slice theorem and fixed linear-filter theorem are therefore part of a broader local classification. An arbitrary fixed nonlinear combination of spins in a finite neighborhood cannot evade the displacement obstruction merely by spanning more slices. The only local cancellation that avoids the proved noise at this normalization is strong enough to remove the limiting fluctuations as well.

This leaves open a displacement object defined through contact-renormalized correlations or source functionals, a mesh-dependent operator, or genuinely nonlocal dressing. These possibilities require a specified construction and their own estimates. The theorem does not apply to the three-dimensional smearing and smaller scaling dimension of the original bulk spin field, and it supplies no negation of that target.

## Review

Independent [algebra review](../msg/local-coboundary-algebra-review.md) and [noise review](../msg/local-coboundary-noise-review.md) passed the finite-word dichotomy, common-buffer construction, finite-block conditioning, moving-test argument, and the twice-difference variance bound. The algebra review also checked the general-order extension (18)–(20), its intrinsic order, and the absence of an endpoint existence claim. The proof uses the previously audited finite-energy extraction and fixed-local-probe critical covariance bound; their earlier checks were not rerun.
