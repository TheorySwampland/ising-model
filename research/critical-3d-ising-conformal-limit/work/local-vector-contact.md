# Contact obstruction for a fixed local vector

Written 2026-10-02. A fixed local even spin observable has a simple dichotomy at the dimension-two normalization in three dimensions. If any nonconstant translation orbit of its spin monomials has a nonzero total coefficient, every nonzero centered smooth smear has variance at least \(c/a\) and has no tight subsequence. If all those orbit coefficients vanish, the centered observable is a finite sum of local lattice differences; under the retained covariance power bound, its dimension-two smear tends to zero in \(L^2\).

This statement applies componentwise to a fixed local even polar vector. It is a result about raw centered observables with fixed support and fixed coefficients. It does not exclude a renormalized or mesh-dependent virial field, identify a stress tensor, or prove special-conformal invariance. The failure of tightness is proved through characteristic functions, rather than inferred from divergent variance alone.

## Statement

Work in the prescribed translation-invariant critical free state on \(\mathbb Z^3\). For a finite vertex set \(A\), write \(\sigma_A=\prod_{x\in A}\sigma_x\), with \(\sigma_\varnothing=1\). Let \(V\) be a fixed real local observable invariant under global spin reversal. Its unique multilinear expansion is

\[
V=\sum_{A\subseteq K}c_A\sigma_A,
\qquad c_A=0\quad\text{if }|A|\text{ is odd},
\tag{1}
\]

for one fixed finite \(K\). The coefficients do not depend on the mesh. Put \(V_x=\tau_xV\), where \(\tau_x\sigma_A=\sigma_{A+x}\), and center the observable by \(\overline V_x=V_x-\mathbb EV\).

For each nonempty translation orbit \(\mathcal O\) represented in (1), choose a representative \(A_\mathcal O\). There are unique finitely supported coefficients \(c_\mathcal O(z)\) such that

\[
V=c_\varnothing+
\sum_\mathcal O\sum_zc_\mathcal O(z)\sigma_{A_\mathcal O+z},
\qquad d_\mathcal O=\sum_zc_\mathcal O(z).
\tag{2}
\]

A finite nonempty set has no nonzero translation period, so this notation is unambiguous once its representative is chosen. The sum \(d_\mathcal O\) does not depend on that choice. Empty monomials are kept separate: a constant has no effect on variance.

For real \(f\in C_c^\infty(\mathbb R^3)\), define the centered dimension-two smear

\[
\mathcal V_a(f)=a\sum_{x\in\mathbb Z^3}f(ax)\overline V_x.
\tag{3}
\]

The sum is finite at each mesh. There are two alternatives.

* If \(d_\mathcal O\ne0\) for some nonempty orbit, then for every nonzero \(f\) there are constants \(c_f>0\) and \(a_f>0\) such that

    \[
    \operatorname{Var}\mathcal V_a(f)\ge c_fa^{-1}
    \qquad(0<a<a_f).
    \tag{4}
    \]

    More strongly, for each fixed \(t\ne0\) and all sufficiently small \(a\),

    \[
    \left|\mathbb E e^{it\mathcal V_a(f)}\right|
    \le\exp(-c_ft^2/a)\longrightarrow0.
    \tag{4a}
    \]

    Consequently the scalar laws have no tight subsequence as \(a\downarrow0\). These conclusions use only the finite-temperature Gibbs specification. They need neither a critical exponent nor the covariance assumption below.

* If every nonempty orbit has \(d_\mathcal O=0\), then \(\overline V\) is a finite sum of differences of fixed local even observables. Assume, for the quantitative vanishing conclusion, that

    \[
    G(x)=\mathbb E[\sigma_0\sigma_x]
    \le C(1+|x|_\infty)^{-2\Delta},
    \qquad \frac12<\Delta<1.
    \tag{H}
    \]

    With \(\gamma=4\Delta\),

    \[
    \operatorname{Var}\mathcal V_a(f)
    \le C_f
    \begin{cases}
    a^{\gamma-2},&2<\gamma<3,\\
    a\log(e/a),&\gamma=3,\\
    a,&3<\gamma<4.
    \end{cases}
    \tag{5}
    \]

    In particular \(\mathcal V_a(f)\to0\) in \(L^2\).

The [full pure-power Riesz-limit hypothesis](source-bond-defect.md#separated-scaling-hypothesis) supplies (H) through the already proved locally uniform two-point convergence away from the diagonal. Indeed, take \(a=|x|_\infty^{-1}\); the rescaled displacement lies in a fixed compact set away from zero. The dichotomy itself does not establish that hypothesis.

## Covariance of a local even observable

Under (H), any two fixed local even spin observables \(F,H\) satisfy

\[
\left|\operatorname{Cov}(\tau_xF,\tau_yH)\right|
\le C_{F,H}(1+|x-y|_\infty)^{-\gamma}.
\tag{6}
\]

Here is the current argument for the required improvement from \(G\) to \(G^2\). First work on a finite zero-field ferromagnetic graph. For disjoint even source sets \(A,B\), use \(Z_S\) for the current partition sum with sources \(S\), and \(Z=Z_\varnothing\). Switching gives

\[
Z_AZ_B
=\sum_{\substack{\partial n_1=A\cup B\\\partial n_2=\varnothing}}
w(n_1)w(n_2)
\mathbf1\{\text{every union component contains an even number of }A\text{-sources}\}.
\tag{7}
\]

Every union component has an even total number of \(A\cup B\)-sources. Thus a component with an odd number of \(A\)-sources also has an odd number of \(B\)-sources and contains some \(u\in A,v\in B\). Subtracting (7) from \(Z_{A\cup B}Z\), applying a union bound, and switching the pair \(u,v\) yields

\[
0\le\operatorname{Cov}(\sigma_A,\sigma_B)
\le\sum_{u\in A,\,v\in B}
G_{uv}\,g_{(A\setminus\{u\})\cup(B\setminus\{v\})}.
\tag{8}
\]

The lower bound is GKS. After the pair switch, a current has sources \(u,v\), so the connection event used in the union bound is automatic. This accounts for the product on the right of (8).

The two remaining source groups in each term of (8) both have odd cardinality. Every pairing in the ordinary Ising pairing upper bound therefore contains another pair crossing between these groups. All other two-point factors are at most one. When \(A\) and \(B\) lie in translates of fixed finite sets separated by distance \(r\), (H) bounds both displayed cross factors by \(C(1+r)^{-2\Delta}\). The finite pairing count gives

\[
\operatorname{Cov}(\sigma_A,\sigma_B)
\le C_{A,B}(1+r)^{-4\Delta}.
\tag{9}
\]

For bounded separation, bounded spins give the same estimate after increasing the constant. Expanding both local observables in their finite multilinear bases and taking absolute values proves (6). Constant monomials have zero covariance. The finite-graph identities pass through free-box exhaustion; the two-point upper bound is used for the resulting critical-state correlations. This argument requires no signed covariance inequality for arbitrary functions beyond the final finite triangle inequality.

## Zero orbit sum

Suppose every \(d_\mathcal O\) vanishes. For each orbit,

\[
\sum_zc_\mathcal O(z)\tau_z\sigma_{A_\mathcal O}
=\sum_zc_\mathcal O(z)(\tau_z-I)\sigma_{A_\mathcal O}.
\tag{10}
\]

Choose a finite nearest-neighbor lattice path from \(0\) to each of the finitely many \(z\)'s. Telescoping \(\tau_z-I\) along that path writes it as a sum of operators \(\pm(\tau_{e_\mu}-I)\tau_w\). Hence there are fixed local even observables \(B_1,B_2,B_3\) such that

\[
V-c_\varnothing=\sum_{\mu=1}^3(\tau_{e_\mu}-I)B_\mu.
\tag{11}
\]

Translation invariance gives \(\mathbb EV=c_\varnothing\). Thus (11) is exactly a decomposition of \(\overline V\). Conversely, every finite sum of such local differences has zero coefficient sum in each nonempty translation orbit, since its two translated monomials belong to the same orbit. This proves the algebraic equivalence, modulo the constant monomial.

Discrete summation by parts in the finite sum (3) gives

\[
\mathcal V_a(f)
=a^2\sum_{x,\mu}h_{\mu,a}(ax)
\left[(\tau_xB_\mu)-\mathbb EB_\mu\right],
\qquad
h_{\mu,a}(z)=\frac{f(z-ae_\mu)-f(z)}a.
\tag{12}
\]

The subtraction of \(\mathbb EB_\mu\) changes nothing: the corresponding discrete difference of \(f\) sums to zero. For \(0<a\le1\), the functions \(h_{\mu,a}\) are uniformly bounded and supported in one fixed compact set. Applying (6), and choosing \(R\) so that this compact set lies in \([-R,R]^3\), gives

\[
\begin{aligned}
\operatorname{Var}\mathcal V_a(f)
&\le C_fa^4
\sum_{|x|_\infty,|y|_\infty\le R/a}
(1+|x-y|_\infty)^{-\gamma}\\
&\le C_fa\sum_{|z|_\infty\le2R/a}
(1+|z|_\infty)^{-\gamma}.
\end{aligned}
\tag{13}
\]

The elementary three-dimensional shell sum is \(O(a^{\gamma-3})\), \(O(\log(e/a))\), or \(O(1)\), according as \(\gamma<3\), \(\gamma=3\), or \(\gamma>3\). Equation (13) proves (5), including its borderline logarithm.

## Nonzero orbit sum

Now suppose some nonempty orbit has \(d_\mathcal O\ne0\). Centering only changes a constant, so compute the nonconstant multilinear coefficients of the uncentered sum \(a\sum_xf(ax)V_x\). The coefficient of \(\sigma_{A_\mathcal O+y}\) is exactly

\[
k_{\mathcal O,a}(y)
=a\sum_zc_\mathcal O(z)f(a(y-z))
=a d_\mathcal O f(ay)+O_f(a^2).
\tag{14}
\]

The error is uniform in \(y\). It follows directly from the bounded first derivative of \(f\) and the finite support of \(c_\mathcal O\). In particular, every zero-sum orbit has \(k_{\mathcal O,a}(y)=O_f(a^2)\), uniformly.

Choose a nonempty orbit \(\mathcal O_*\) of maximal cardinality among those with nonzero orbit sum, and put

\[
A_*=A_{\mathcal O_*},\qquad q=|A_*|,\qquad d_*=d_{\mathcal O_*}\ne0.
\tag{15}
\]

Every orbit of degree greater than \(q\) has zero sum, even if its individual coefficients in (1) do not vanish. Equation (14) therefore makes every higher-degree coefficient of the smeared polynomial \(O_f(a^2)\). This point is needed when exterior spins are fixed: higher-degree monomials can then reduce to degree \(q\).

Since \(f\ne0\), choose a bounded open physical cube \(U\) and \(\varepsilon>0\) such that \(|f|\ge\varepsilon\) on \(U\). No sign condition on \(f\) is used. Choose a fixed finite lattice cube \(Q\) containing \(A_*\), and an integer spacing \(L\) large enough that the blocks

\[
Q_y=y+Q,\qquad y\in L\mathbb Z^3,
\]

have no nearest-neighbor edges between them and that no monomial support appearing in any translate of (1) can intersect two different blocks. This is possible because all these supports have one fixed finite diameter. Retain the anchors with \(ay\in U\); their number \(m_a\) satisfies

\[
c_Ua^{-3}\le m_a\le C_Ua^{-3}
\tag{16}
\]

for all sufficiently small \(a\).

Condition on every spin outside the union of these finitely many blocks. Every monomial intersects at most one block, so the centered smear has the form

\[
\mathcal V_a(f)=C(\sigma_{\mathrm{out}})
+\sum_yP_{a,y}(\sigma_{Q_y};\sigma_{\mathrm{out}}).
\tag{17}
\]

The conditional polynomial in block \(Q_y\) retains a large coefficient for the monomial \(\sigma_{A_*+y}\). Its original coefficient is \(a d_*f(ay)+O_f(a^2)\). Any additional contribution after exterior conditioning must come from a strictly higher-degree monomial: a degree-\(q\) monomial with intersection exactly \(A_*+y\) has no remaining exterior vertex and is already the original monomial. Lower-degree monomials cannot contribute.

There are only boundedly many translated monomial supports containing \(A_*+y\), independently of \(a\) and \(y\). Every relevant higher-degree coefficient is \(O_f(a^2)\) by maximality in (15), and the exterior spin factors have absolute value one. Thus, uniformly in every exterior configuration, the coefficient \(\widehat c_{a,y}\) of \(\sigma_{A_*+y}\) in \(P_{a,y}\) satisfies

\[
\widehat c_{a,y}=a d_*f(ay)+O_f(a^2),
\qquad |\widehat c_{a,y}|\ge c_*a
\tag{18}
\]

for all sufficiently small \(a\). The nonemptiness of \(A_*\) ensures this is a nonconstant block monomial.

## Conditional variance

The nearest-neighbor Gibbs specification makes the retained blocks conditionally independent, because there is no interaction edge between them. Let \(M_Q\) be the number of internal and outgoing nearest-neighbor bonds of a block. At \(\beta_c<\infty\), each conditional block measure has density relative to the uniform measure \(\nu_Q\) bounded below by

\[
\frac{d\mu_{Q_y}^{\sigma_{\mathrm{out}}}}{d\nu_Q}
\ge e^{-2\beta_cM_Q}=:p_*>0.
\tag{19}
\]

Indeed, the block-dependent Hamiltonian lies between \(-\beta_cM_Q\) and \(\beta_cM_Q\), for every exterior assignment. For every block polynomial \(P\), this lower density bound gives

\[
\operatorname{Var}_{\mu_{Q_y}^{\sigma_{\mathrm{out}}}}P
=\inf_{c\in\mathbb R}\mathbb E_\mu(P-c)^2
\ge p_*\operatorname{Var}_{\nu_Q}P.
\tag{20}
\]

The nonconstant multilinear spin monomials are orthonormal under \(\nu_Q\). Equations (18)–(20) therefore imply

\[
\operatorname{Var}(P_{a,y}\mid\sigma_{\mathrm{out}})
\ge p_*|\widehat c_{a,y}|^2
\ge ca^2.
\tag{21}
\]

Conditional independence, (16), and total variance now prove

\[
\boxed{
\operatorname{Var}\mathcal V_a(f)
\ge\mathbb E\operatorname{Var}(\mathcal V_a(f)\mid\sigma_{\mathrm{out}})
\ge m_a ca^2
\ge c_fa^{-1}.
}
\tag{22}
\]

The same block decomposition proves (4a). Equation (14) bounds every nonconstant monomial coefficient of the smeared polynomial by \(O_f(a)\), including the orbits with nonzero sum. Only boundedly many translated monomial supports intersect a fixed block. Hence each \(P_{a,y}\) has range at most \(C_fa\), uniformly in the exterior configuration and the block. Centering the full smear changes only the constant phase in (17).

Fix \(t\ne0\). Let \(P'_{a,y}\) be a conditionally independent copy of the block contribution, given the exterior. For sufficiently small \(a\), \(|t(P_{a,y}-P'_{a,y})|\le1\). The inequality \(1-\cos u\ge u^2/4\) on this interval and (21) give

\[
\begin{aligned}
\left|\mathbb E[e^{itP_{a,y}}\mid\sigma_{\mathrm{out}}]\right|^2
&=\mathbb E[\cos(t(P_{a,y}-P'_{a,y}))\mid\sigma_{\mathrm{out}}]\\
&\le1-\frac{t^2}{2}\operatorname{Var}(P_{a,y}\mid\sigma_{\mathrm{out}})
\le1-ct^2a^2.
\end{aligned}
\tag{22a}
\]

Taking square roots, multiplying the conditional characteristic functions in (17), and using (16) yields

\[
\left|\mathbb E[e^{it\mathcal V_a(f)}\mid\sigma_{\mathrm{out}}]\right|
\le e^{-ct^2a^2m_a}
\le e^{-c_ft^2/a}.
\tag{22b}
\]

The constants have absorbed the factor from the square root. Averaging the uniform bound proves (4a). A tight mesh subsequence would have a weakly convergent further subsequence, whose characteristic function would equal zero at every \(t\ne0\) and one at zero. This contradicts continuity at zero of a probability characteristic function. Thus the nonzero-orbit alternative has no tight subsequence, independently of any moment-convergence assumption.

This proof directly uses the infinite critical state's finite-set DLR specification. Equivalently, one can perform it in finite free boxes containing the finite support of (3) and the chosen blocks, with the same constants, and then exhaust at fixed \(a\). The upper-variance argument also takes the critical state before the mesh limit. No outer boundary is placed at a fixed physical distance from the probes, and no interchange of the thermodynamic and mesh limits is needed.

## Consequence and limitation

Under (H), a fixed local even observable has no nonzero dimension-two scaling limit of its raw centered smears: either (4a) excludes every tight scalar subsequence for a nonzero test, or (5) makes every centered smooth smear vanish. The latter alternative proves \(L^2\) convergence for every fixed test, without asserting a separate distribution-space tightness theorem. For a fixed local even polar vector, apply this assertion to each component. The proof uses the actual Gibbs specification for the divergent alternative and the exact current inequality for the vanishing alternative; cubic-vector symmetry is not an extra assumption needed by either estimate.

The conclusion is deliberately narrower than exclusion of a continuum virial operator. It does not treat observables with coefficients or support varying with \(a\), subtraction or projection of microscopic noise, nonlocal transfer-operator potentials, or contact-renormalized composite insertions. These operations can change the orbit coefficients or the variance being estimated. The raw dimension-two contact obstruction therefore cannot be used to infer a local stress improvement or to cancel the source-bond Ward dipole. The original conformal question remains open.

## Review

A complete independent written review passed the original proof and then reread the amended note in full. Checks covered the source-switching event, the second cross-pair, centering and empty monomials, translation-orbit grouping, the higher-degree \(O(a^2)\) correction after exterior conditioning, block packing and conditional independence, finite-energy comparison with the uniform spin basis, all three shell rates, and the full-lattice scope of (H). The characteristic-function strengthening was checked through the uniform \(O(a)\) block range, the cosine bound, the product estimate, and the contradiction to tightness without moment assumptions. The fixed-observable scope and the distinction from renormalized composite insertions remain explicit.
