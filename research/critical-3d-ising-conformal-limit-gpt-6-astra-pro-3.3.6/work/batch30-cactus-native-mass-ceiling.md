# A uniform cactus covariance ceiling and vanishing native Gaussian retention

Unit **Ising 3.3.6**. Author and developer: **/root**. Date: **2026-10-12 UTC**. Complete new author manuscript pending a separate complete nonauthor review. The original critical three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

This manuscript concerns free Ising states on cactus subgraphs, then the actual ordinary two-replica domain of the prescribed cubic model. A cactus means a graph whose finite simple cycles have no common edge; equivalently each finite connected block is a bridge or a simple cycle. In the countable version used below, every finite subgraph has this property. A subgraph need not be induced unless explicitly stated. Edges in the lattice application are actual nearest-neighbor edges, with no long effective edge silently replacing a path.

## 1. Finite theorem and constants

Let \(T=(S,E_T)\) be a finite undirected simple cactus, with zero external field, free boundary and finite strengths
\[
 0\le J_e\le J_*<\infty,\qquad
 t_*=\tanh J_*,\qquad \rho_*=\tanh(2J_*)
                         =\frac{2t_*}{1+t_*^2}.
 \tag{CB1}
\]
Write \(G_T(x,y)=\langle s_xs_y\rangle_{T,J}^{\mathrm f}\) and let \(d_T\) count the number of original edges in a shortest path. For distinct components set \(d_T=\infty\). Then
\[
 \boxed{0\le G_T(x,y)\le \rho_*^{d_T(x,y)}.}
 \tag{CB2}
\]
The conventions are \(\rho_*^\infty=0\), and \(0^0=1\) on the diagonal.

If \(T\) is a nearest-neighbor subgraph of \(\mathbb Z^d\), then for every finite real source \(f\) on its vertices,
\[
 \boxed{\quad
 \left\langle\left(\sum_{x\in S}f_xs_x\right)^2
                    \right\rangle_{T,J}^{\mathrm f}
 \le e^{4dJ_*}\sum_{x\in S}f_x^2 .
 \quad}
 \tag{CB3}
\]
The constant is independent of the number, lengths and placement of the cycles, the number of articulation points, and the size of the graph. The expectation is the free state on \(T\); it is not the marginal of an Ising state on a larger graph containing \(T\).

The same quadratic estimate holds for the specified free exhaustion state on any countable nearest-neighbor cactus, for summable real \(f\). No uniqueness of all Gibbs states on that graph is asserted or needed.

## 2. Exact one-block calculation

On one edge, the correlation is \(\tanh J_e\). On a simple cycle, fix distinct endpoints \(x,y\) and denote their two edge arcs by \(P,Q\). Put
\[
 p=\prod_{e\in P}\tanh J_e,\qquad
 q=\prod_{e\in Q}\tanh J_e .
\]
The high-temperature expansion has exactly two even edge subsets, the empty set and the whole cycle. The subsets with boundary \(\{x,y\}\) are exactly the two arcs. The common spin-count and \(\prod_e\cosh J_e\) factors therefore cancel after using the original partition:
\[
 G_{\mathrm{cycle}}(x,y)=\frac{p+q}{1+pq}.
 \tag{CB4}
\]
This elementary identity is also the original-coupling correlation in GC; no doubled-temperature covariance or formal endpoint measure is substituted.

Let \(\ell=\min\{|P|,|Q|\}\). Both arc lengths are at least \(\ell\), so \(0\le p,q\le t_*^\ell\). The map \((p,q)\mapsto(p+q)/(1+pq)\) increases in either argument on \([0,1]^2\): its first derivative is \((1-q^2)/(1+pq)^2\). Define \(\phi(u)=2u/(1+u^2)\). For \(u,v\in[0,1]\),
\[
 \phi(u)\phi(v)-\phi(uv)
 =\frac{2uv(1-u^2)(1-v^2)}
       {(1+u^2)(1+v^2)(1+u^2v^2)}
 \ge0 .
 \tag{CB5}
\]
Induction gives \(\phi(t_*^\ell)\le\phi(t_*)^\ell=\rho_*^\ell\). Thus
\[
 G_{\mathrm{cycle}}(x,y)
 \le\phi(t_*^\ell)\le\rho_*^\ell .
 \tag{CB6}
\]
For a bridge, \(\tanh J_e\le t_*\le\rho_*\), proving the same bound with \(\ell=1\). These calculations include zero strengths by direct substitution. There is no assumption that different cycles have the same strengths.

## 3. Articulation factorization and graph distance

For completeness the only gluing fact needed here is rederived. Suppose a graph is the union of pieces meeting at just one vertex \(v\), with no other edge between them. At fixed \(s_v=+1\) or \(-1\), a piece has the same partition function, by its global spin flip. Consequently attaching the other pieces does not change its free marginal, and the pieces are conditionally independent given \(s_v\).

If \(x\) and \(y\) are in different pieces, global symmetry and the fair root sign give
\[
 E(s_x\mid s_v)=s_v\,G_{T_x}(x,v),\qquad
 E(s_y\mid s_v)=s_v\,G_{T_y}(v,y),
\]
and therefore
\[
 G_T(x,y)=G_{T_x}(x,v)G_{T_y}(v,y).
 \tag{CB7}
\]
All factors are correlations in the original free pieces, including their original normalizers. Iterating along the unique block–vertex incidence-tree route between \(x,y\) yields
\[
 G_T(x,y)=\prod_{b\text{ on that route}}G_b(v_b^-,v_b^+).
 \tag{CB8}
\]
This is the elementary original-spin factorization also retained by BG. No claim about the full even-even native coefficient property is required for CB8.

A shortest path must follow that block route. An excursion into another block and back revisits its articulation vertex and cannot shorten a path. Within each cycle the shortest of the two arcs has length \(\ell_b\), and a bridge has length one. Hence
\[
 d_T(x,y)=\sum_b\ell_b.
 \tag{CB9}
\]
CB6–CB9 prove CB2. Distinct components are independent, and their individual zero-field spin means vanish, so their correlation is zero. The diagonal is one.

## 4. Lattice quadratic bound and free exhaustion

For an actual nearest-neighbor embedding, \(d_T(x,y)\ge |x-y|_1\). With \(f\) extended by zero off \(S\), CB2 and nonnegativity imply
\[
 \left\langle\left(\sum f_xs_x\right)^2\right\rangle_T
 \le\sum_{x,y\in\mathbb Z^d}|f_xf_y|\rho_*^{|x-y|_1}
 \le\left(\sum_{z\in\mathbb Z^d}\rho_*^{|z|_1}\right)
                                      \sum_xf_x^2 .
 \tag{CB10}
\]
The last inequality follows from \(2|f_xf_y|\le f_x^2+f_y^2\), followed by summing the translation-invariant kernel; it applies to signed \(f\) without any entrywise matrix-order inference. Since \(J_*<\infty\),
\[
 \sum_{z\in\mathbb Z^d}\rho_*^{|z|_1}
 =\left(\frac{1+\rho_*}{1-\rho_*}\right)^d
 =e^{4dJ_*}<\infty .
 \tag{CB11}
\]
This proves CB3, also at \(J_*=0\).

For a countable cactus \(T\subseteq\mathbb Z^d\), exhaust by finite induced pieces of \(T\). Each piece remains a cactus. The zero-field free correlations and even moments have consistent limits by finite ferromagnetic GKS; odd moments vanish by symmetry. Every finite-source quadratic form obeys the same CB3 before passing to the limit. For summable real \(f\), its omitted spin sum is uniformly bounded by the deterministic \(\ell^1\) tail. Thus the quadratic forms converge, and CB3 follows with the full source. Alternatively the summable kernel in CB10 directly dominates the finite-source forms. This is the specified free state, with no choice of an infinite-volume partition function.

## 5. Full Gaussian variance in the actual critical cubic state

Now keep exactly the original infinite critical nearest-neighbor free state \(\mu_c\), at unit physical couplings times \(\beta_c\), and set for every real \(R\ge1\)
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 N_R=\sum_xw_R(x)^2,\quad
 C_R=E_{\mu_c}\left(\sum_xw_R(x)\sigma_x\right)^2,\quad
 \chi_{\lfloor R\rfloor}=\sum_{|z|_\infty\le R}G_c(z).
 \tag{CB12}
\]
The letter \(N_R\) denotes a deterministic squared-source norm, not a side length or a current. All Gaussian tails and the original critical covariance \(G_c(z)\) are retained. Translation invariance and nonnegative correlations, with absolute summability of the source, give
\[
 C_R=\sum_zG_c(z)\sum_xw_R(x)w_R(x+z).
 \tag{CB13}
\]
For \(|z|_\infty\le R\), restrict \(x\) to \(|x|_\infty\le R\). Then \(|x|_2^2\le3R^2\) and \(|x+z|_2^2\le12R^2\); each product in this part of the sum is at least \(e^{-15/2}\). There are \((2\lfloor R\rfloor+1)^3\ge R^3\) such sites. On the other hand the elementary decreasing Gaussian sum gives
\[
 N_R=\left(\sum_{n\in\mathbb Z}e^{-n^2/R^2}\right)^3
 \le(1+\sqrt\pi R)^3\le(1+\sqrt\pi)^3R^3 .
\]
Consequently, with one explicit \(c_G>0\),
\[
 \boxed{\quad
 \frac{C_R}{N_R}\ge c_G\chi_{\lfloor R\rfloor},
 \qquad c_G=\frac{e^{-15/2}}{(1+\sqrt\pi)^3}.
 \quad}
 \tag{CB14}
\]
The constants are deliberately not optimized. This estimate holds for every real \(R\ge1\), without a Riemann-sum limit or a guessed critical exponent.

The accepted own SL5 proposition supplies
\(\limsup_{n\to\infty}\chi_n/n^{3/2}>0\), possibly infinite. Since \(\chi_n\) is nondecreasing, it follows that \(\chi_n\to\infty\). Only that divergence is used here. In particular CB14 yields
\[
 C_R/N_R\longrightarrow\infty
 \qquad\text{as all real }R\to\infty .
 \tag{CB15}
\]
No all-scale \(R^{3/2}\) lower bound, finite-limsup premise or Hardy absorption is inferred from SL5.

For any deterministic finite or countable free cactus \(T_R\subseteq\mathbb Z^3\), with original strengths at most \(\beta_c\), CB3 and CB14 now give
\[
 \frac{\left\langle(\sum_{x\in T_R}w_R(x)s_x)^2
                                     \right\rangle_{T_R,\beta_c}^{\mathrm f}}
      {C_R}
 \le \frac{e^{12\beta_c}}{c_G\chi_{\lfloor R\rfloor}}
 \longrightarrow0 .
 \tag{CB16}
\]
The estimate is uniform over arbitrary \(R\)-dependent choices of the cactus and its spatial size. This numerator is an isolated free-core variance, not the original full-lattice marginal variance on its vertices.

## 6. Actual native retained mass: a stronger pointwise ceiling

Take two independent actual \(\mu_c\) replicas and their ordinary disagreement set \(D=\{x:\sigma_x\ne\sigma'_x\}\), with law \(\rho_0\). There is no sourced current, endpoint bias, stopping tilt or additional conditioning in this law. The complete GS conditional-state construction gives
\[
 F_\infty(D)=
 \left\langle\left(\sum_{x\in D}w_R(x)s_x\right)^2
                       \right\rangle_{D,2\beta_c}^{\mathrm f},
 \qquad E_{\rho_0}F_\infty=C_R/2 .
 \tag{CB17}
\]
The free state on the possibly infinite random domain is exactly the one identified in GS2 and GS7–11; neither finiteness of \(D\) nor uniqueness on arbitrary \(D\) is assumed.

Let \(T_R\) be any measurable possibly random nearest-neighbor cactus subgraph of \(\mathbb Z^3\). It may be finite or countable, and may depend on \(D\) and on additional data from the original experiment. For each realized \(D,T_R\), form the subgraph \(T_R[D]\), retaining the vertices in \(D\) and precisely those edges of \(T_R\) with both endpoints in \(D\). Define
\[
 F_{T_R}(D)=
 \left\langle\left(\sum_{x\in D\cap V(T_R)}w_R(x)s_x\right)^2
                  \right\rangle_{T_R[D],\,2\beta_c}^{\mathrm f}.
 \tag{CB18}
\]
For random countable graphs this denotes the measurable increasing free-exhaustion limit for the nonnegative source. Every finite piece is a cactus. CB3 at \(J_*=2\beta_c\), and then the uniform full-source passage, prove the pathwise estimate
\[
 \boxed{\quad
 0\le F_{T_R}(D)\le e^{24\beta_c}
       \sum_{x\in D\cap V(T_R)}w_R(x)^2
 \le e^{24\beta_c}N_R .
 \quad}
 \tag{CB19}
\]
It is uniform over all realized graph choices and requires no independence between the graph choice and \(D\).

Because \(T_R[D]\) is a subgraph of the full induced \(D\), finite GKS and the same free-exhaustion limits give \(F_{T_R}(D)\le F_\infty(D)\). This uses nonnegative source weights. The ordinary marginal of \(D\) is unchanged when the graph choice is appended, so CB14, CB17 and CB19 yield
\[
 0\le\frac{E F_{T_R}}{C_R}
 \le\frac{e^{24\beta_c}}{c_G\chi_{\lfloor R\rfloor}}
 \longrightarrow0,
\]
\[
 \boxed{\quad
 \frac{E(F_\infty-F_{T_R})}{C_R}\longrightarrow\frac12,
 \qquad
 \frac{E(F_\infty-F_{T_R})}{E F_\infty}\longrightarrow1 .
 \quad}
 \tag{CB20}
\]
These limits are uniform over all the stated graph-selection rules along every real \(R\to\infty\). The pointwise CB19 remains true under other laws of \(D,T_R\); the exact \(C_R/2\) identity and the loss conclusions use the ordinary two-replica law just specified.

If a retained vertex set \(S_R\) has a cactus as its full induced lattice graph, CB18 is precisely the native free variance on \(D\cap S_R\). If only a selected edge subgraph of \(S_R\) is a cactus, CB18 deletes the other edges too. It must not be relabeled as the true induced-domain variance on \(D\cap S_R\).

## 7. What the ceiling excludes and what it leaves open

The arbitrary-exterior lower baseline proved for suitable cacti is consistent with CB19: the original free-core baseline in CB16 itself carries a vanishing fraction of \(C_R\). Enlarging the lengths or number of cycles while keeping the retained graph a cactus cannot provide a fixed positive fraction of the full native Gaussian variance. The ceiling is pathwise, so randomizing a single such graph does not change this conclusion.

More generally, for nonnegative coefficients \(a_h\) and any finite or countable family of admissible cactus variances, Tonelli and CB19 give
\[
 E\sum_h a_hF_{T_{R,h}}
 \le e^{24\beta_c}N_R\,E\sum_h a_h .
 \tag{CB21}
\]
To make this particular nonnegative sum at least \(cC_R\), its expected total coefficient mass must be at least
\(c\,C_R/(e^{24\beta_c}N_R)\), and thus must diverge. This is a cost statement about the displayed sum; it does not bound cross-kernels or exclude other uses of local cactus identities.

The result does not bound the covariance in the original full lattice after merely looking at spins in a cactus-shaped subset. It does not disprove any all-graph exterior comparison, and it supplies no upper bound for native free variances on graphs with overlapping cycles. Those are the graph classes needed for a possible retained-mass route that avoids this particular obstruction. No positive Binder floor, pure-power scaling exponent, full-mesh uniqueness, non-Gaussian field or full OS/conformal theorem follows.

## 8. Sources, authorship and review boundary

The source ledger and manifest preserve the exact own BG, GC, GS and SL manuscripts and their complete paired reviews at the published B29 commit. The finite one-cycle identity, spin-flip articulation factorization and inequality CB5 are explicitly proved above, so no unsigned manuscript, complete-cycle endpoint sign or unproved two-vertex gluing assertion is a premise. BG and GC retain credit for their earlier exact interfaces and methods. The only non-elementary actual-critical contracts used here are the GS full conditional-sector identification with CB17, and the accepted SL5 consequence \(\chi_n\to\infty\). Their primary ancestors retain their existing source qualifications; no fresh independent re-proof of those ancestors is claimed.

Root developed all new CB1–21 arguments, including the lattice summability constant, full-Gaussian comparison and pointwise native retention ceiling. A separate nonauthor must read and assess this entire frozen manuscript and its declared source scope before adoption. Any reviewer's upstream authorship or previous reviews are recorded separately and do not substitute for that new complete review.

All mathematics in this manuscript was derived analytically. No mathematical program, symbolic checker, numerical scan, configuration-enumeration program, simulation or Actions job was used. Python, if used, is confined to uv run file, byte and JSON metadata. No other unit or previous frozen file is changed; AGENTS2 is not read.

