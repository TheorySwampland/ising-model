# The local overlap budget and the positive-charge inverse bubble

Research date: 2026-10-08. The sparse-block theorem in [allocation-collective-lower.md](allocation-collective-lower.md) uses a global sum of squared pivot correlations. Replacing that hypothesis by a small sum in each pivot row is a substantive additional theorem. This note proves an exact reduction: over arbitrary finite zero-field Ising ferromagnets, the existence of any positive coefficient for that replacement is equivalent, up to constants, to a universal positive-charge inverse-bubble lower bound.

No such positive universal coefficient is proved or disproved here. An actual finite-model hierarchy supplies a ceiling on any proposed row coefficient. Neither the reduction nor that ceiling is a counterexample for the fixed critical nearest-neighbor cubic model.

## Statement

Let \(\mu\) be a finite free zero-field Ising ferromagnet with finite nonnegative couplings, and let \(M=\sum_iw_i\sigma_i\), \(w_i\ge0\). Set

\[
\kappa(M)=-\kappa_4(M)/2,\qquad
G_{ij}=\mu(\sigma_i\sigma_j),\qquad
F_i=\mu(M\sigma_i),\qquad f_i=F_i^2,\qquad C_{ij}=G_{ij}^2.
\tag{1}
\]

Full support makes \(G\), and hence its Schur square \(C\), positive definite. Define

\[
Q_+(f,C)=\max_{x\ge0}\{2f^{\mathsf T}x-x^{\mathsf T}Cx\}
=\sup_{\substack{x\ge0\\x\ne0}}
\frac{(f^{\mathsf T}x)^2}{x^{\mathsf T}Cx},
\tag{2}
\]

with value zero when \(f=0\). This uses nonnegative charges; it need not equal \(f^{\mathsf T}C^{-1}f\), whose optimizer can have negative coordinates.

Fix \(\delta>0\). Consider the following two assertions, each quantified over **every** such finite model and nonnegative source:

* \(\mathsf R_\delta(c)\): for every nonempty pivot set \(B\) disjoint from the support of \(w\),
  \[
  \max_{u\in B}\sum_{v\in B\setminus\{u\}}G_{uv}^2\le\delta
  \quad\Longrightarrow\quad
  -\kappa_4(M)\ge c\sum_{z\in B}F_z^4.
  \tag{3}
  \]
* \(\mathsf I(\alpha)\): on the full finite vertex set,
  \[
  \kappa(M)\ge\alpha Q_+(f,C).
  \tag{4}
  \]

**Reduction theorem.** For positive constants,

\[
\boxed{\mathsf R_\delta(c)\Longrightarrow\mathsf I(c\delta/2),
\qquad
\mathsf I(\alpha)\Longrightarrow
\mathsf R_\delta\!\left(\frac{2\alpha}{1+\delta}\right).}
\tag{5}
\]

In particular, for any one fixed \(\delta>0\), the existence of a positive coefficient in (3) is equivalent to the existence of a positive universal coefficient in (4). The constants in the two implications need not coincide.

## Variational identity

For every symmetric positive-definite entrywise nonnegative \(C\) with positive diagonal, and \(f\ge0\),

\[
\boxed{\sup_{b>0}\sum_i\frac{b_if_i^2}{(Cb)_i}=Q_+(f,C).}
\tag{6}
\]

For the upper bound, put \(D_b=\operatorname{diag}((Cb)_i/b_i)\). The weighted Laplacian identity gives

\[
x^{\mathsf T}(D_b-C)x
=\frac12\sum_{i,j}C_{ij}
\left(\sqrt{\frac{b_j}{b_i}}x_i-\sqrt{\frac{b_i}{b_j}}x_j\right)^2\ge0.
\tag{7}
\]

The maximizer of \(2f^{\mathsf T}x-x^{\mathsf T}D_bx\) is \(D_b^{-1}f\ge0\). Comparing the two quadratic forms therefore proves
\(\sum_i b_if_i^2/(Cb)_i\le Q_+(f,C)\).

Conversely let \(x_*\ge0\) be the unique maximizer in (2). Its optimality conditions are

\[
(Cx_*)_i=f_i\quad(x_{*,i}>0),\qquad
(Cx_*)_i\ge f_i\quad(x_{*,i}=0).
\tag{8}
\]

Take \(b=x_*+\varepsilon\mathbf1\) and send \(\varepsilon\downarrow0\). Each active summand in (6) tends to \(x_{*,i}f_i\), and each inactive summand tends to zero. If an inactive denominator also tends to zero, (8) forces \(f_i=0\), so that summand is identically zero. Since \(x_*^{\mathsf T}Cx_*=f^{\mathsf T}x_*\), the limiting sum equals \(Q_+\). This proves (6).

## Pendant-spin construction

Fix an arbitrary finite base model and source \(M\) as in (1), and any vector \(b>0\). Define

\[
r_i=\frac{\delta}{(Cb)_i}>0,\qquad a_i=\frac{b_i}{r_i}>0.
\tag{9}
\]

For a large integer \(L\), append \(L_i=\lfloor La_i\rfloor\) new spins \(\tau_{i,k}\) to vertex \(i\), each by one pendant edge. Give each such edge finite positive coupling \(J_i\) satisfying

\[
t_i:=\tanh J_i=L^{-1/4}\sqrt{r_i}.
\tag{10}
\]

Take \(L\) large enough that \(0<t_i<1\) and every \(L_i\ge1\). There are no other new edges. Summing each pendant spin contributes \(2\cosh J_i\), independent of its parent spin. Consequently the marginal of every original spin is **exactly** its original law; in particular \(M\) and \(\kappa(M)\) are unchanged. Use all pendant spins as the pivot set \(B_L\), which is disjoint from the original source support.

Conditional independence of the pendant spins gives

\[
\mu(M\tau_{i,k})=t_iF_i,\qquad
\mu(\tau_{i,k}\tau_{j,\ell})=t_it_jG_{ij}
\quad\text{for distinct pendant vertices}.
\tag{11}
\]

The latter also holds for two distinct leaves with the same parent, using \(G_{ii}=1\). Thus the off-diagonal squared-correlation row of a leaf at \(i\) is exactly

\[
t_i^2\sum_jL_jt_j^2 C_{ij}-t_i^4
=\frac{r_i}{L}\sum_jL_jr_jC_{ij}-\frac{r_i^2}{L}
\le r_i(Cb)_i-\frac{r_i^2}{L}<\delta.
\tag{12}
\]

The subtraction removes that leaf's self-pair; the actual diagonal of its correlation matrix is one. The floors ensure the row condition at every sufficiently large finite \(L\), rather than only after taking a limit. Meanwhile

\[
\sum_{z\in B_L}\mu(M\tau_z)^4
=\frac1L\sum_iL_ir_i^2f_i^2
\longrightarrow
\delta\sum_i\frac{b_if_i^2}{(Cb)_i}.
\tag{13}
\]

Apply (3) to each finite decorated model and then let \(L\to\infty\). Its left side stays exactly \(2\kappa(M)\), so (13), followed by the supremum in (6), gives
\(\kappa(M)\ge(c\delta/2)Q_+(f,C)\).
This proves the first implication in (5). No nonlinear observable has been represented as a new Ising spin: every observation is a literal pendant spin with the explicit law (10)–(11).

## Converse

Let \(B\) satisfy (3), and let \(C_B\) and \(f_B\) be the corresponding restrictions. Each row of \(C_B\) sums to at most \(1+\delta\), including its diagonal. Since \(C_B\) is symmetric and entrywise nonnegative,
\(\|C_B\|_{\mathrm{op}}\le1+\delta\).
The nonnegative trial charge \(x=f_B/(1+\delta)\) in (2) yields

\[
Q_+(f,C)\ge Q_+(f_B,C_B)
\ge\frac{\|f_B\|_2^2}{1+\delta}.
\tag{14}
\]

The first inequality extends the trial charge by zero off \(B\). Combining (14) with (4) proves the second implication in (5).

## Finite-model coefficient ceiling

The neighboring [cooled critical block hierarchy](../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md), with its [independent review](../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy-review.md), was read without modification at repository version `b09e80554acd1b2277dddc88ca5b2b8853df6fc6`. It constructs actual finite vertex-transitive ferromagnets with uniform sources whose inverse-bubble ratio approaches \(1/3\). Its optimizer is a positive constant vector, so this already implies \(\alpha\le1/3\) for (4), and \(c\le2/(3\delta)\) for (3).

Keeping the row bubble in that construction gives a sharper ceiling:

\[
\boxed{\mathsf R_\delta(c)\quad\Longrightarrow\quad
c\le\frac{2}{1+3\delta}.}
\tag{15}
\]

Here is the additional argument, using only the neighboring note's established finite enlargement and cooling expansions. For a transitive base on \(m\) vertices with unit uniform source \(M=\sum_i\sigma_i\), write

\[
B=\sum_jG_{ij}^2,\qquad V=\mu(M^2),\qquad
R=\frac{\kappa m^3B}{V^4},\qquad
\sum_iF_i^4=\frac{V^4}{m^3}.
\tag{16}
\]

The symbol \(B\) in this subsection is the scalar row bubble, including the diagonal. The neighboring construction has one-step limits, for each fixed finite base and cooling parameter \(A\),

\[
R_{\mathrm{new}}\longrightarrow a_AR+b_A,\qquad
B_{\mathrm{new}}\longrightarrow B\left(1+\frac{q_A^2}{R}\right).
\tag{17}
\]

For \(\epsilon=A^{-2}\downarrow0\), its controlled expansions give
\(a_A=1-3\epsilon+O(\epsilon^2)\),
\(b_A=\epsilon+O(\epsilon^2)\), and
\(q_A^2=\epsilon+O(\epsilon^2)\).
Start the ideal recursion at the one-spin values \(R=B=1\), and take \(\lfloor t/\epsilon\rfloor\) steps, with fixed finite \(t\). The affine recursion keeps \(R\) in a compact positive interval. The uniform one-step errors on this interval are \(O(\epsilon^2)\); hence the discrete recursions converge to

\[
\dot R=1-3R,\qquad \frac{d}{dt}\log B=\frac1R,
\qquad
R(t)=\frac{1+2e^{-3t}}3,\quad
B(t)=\frac{e^{3t}+2}3.
\tag{18}
\]

Consequently \(\kappa/\sum_iF_i^4=R/B\to e^{-3t}\).
For each fixed \(A\), the chosen depth is finite. Successively choosing sufficiently large finite enlargement sizes realizes both coordinates of that finite recursion to any prescribed accuracy, because (17) holds with the entire current finite base fixed. Those choices are made before taking the diagonal limit \(A\to\infty\); no infinite base or uniform finite-size rate in a growing base is assumed.

Choose \(0<\delta'<\delta\) and \(t=\tfrac13\log(1+3\delta')\). The resulting actual finite graphs can have \(B-1<\delta\), while \(\kappa/\sum_iF_i^4\) approaches \(1/(1+3\delta')\). To enforce source-pivot disjointness, attach one extra pendant source spin to each original vertex, using a common finite coupling with \(\tanh J=\theta\), and retain the original vertices as pivots. Their marginal and row bubble stay unchanged. The new source is the sum of the pendant spins; its covariance with pivot \(i\) is \(\theta F_i\), and its second and fourth moments tend to the original source moments as \(\theta\uparrow1\). This is convergence of finite-spin expectations on each already chosen finite graph.

Applying (3), then taking these limits and finally \(\delta'\uparrow\delta\), gives (15). Thus coefficient \(2\), although correct for one pivot, cannot simply accompany a nonzero local row budget. The ceiling does not disprove every positive coefficient. The decorated and hierarchical graphs have varying degree and couplings; none is substituted for the critical cubic model.

## Consequence and review

Under the standard cluster-coloring representation by two sourceless currents, switching identifies \(G_{uv}^2\) with their union-connectivity probability. The local row budget is therefore the expected number of additional observed vertices in the cluster of one pivot. That interpretation by itself supplies neither implication (3) nor a positive lower bound in (4). The pendant construction shows exactly what a universal positive row theorem would additionally establish, even when pivots must remain outside the source support.

The equivalence (5) and ceiling (15) are finite-model results. The universal positive-charge lower bound remains unresolved here. The scope of [the sparse-block theorem](allocation-collective-lower.md) is unchanged; it does not acquire a density of pivots controlled only by the local squared-correlation row.

Focused independent review passed the actual written construction, exact floor-rounded row cap, variational identity, converse, cooling-limit extension, source-disjoint calibration, constants, and universal quantifiers. The review clarified the unit uniform-source normalization in (16); that clarification is incorporated. No numerical check is used as proof.
