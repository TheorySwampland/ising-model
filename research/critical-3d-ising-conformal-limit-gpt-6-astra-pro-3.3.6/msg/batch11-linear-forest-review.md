# Independent review of the finite-forest linear-observation budget

Unit: Ising 3.3.6. Batch 11. Reviewer: spatial branch, a nonparticipant in development of the forest theorem or its canonical probe. Review date: 2026-10-08 UTC.

**Verdict: PASS for the complete frozen manuscript, LF1–LF23 and Sections 1–9.** The precise hypotheses and the finite-forest restriction are essential. No mathematical revision is required.

## 1. Reviewed input, role and dependencies

The complete [linear-forest manuscript](../work/batch11-linear-forest-budget.md) was read at SHA256

    109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3

and every proof step was independently reconstructed. This is the revised freeze whose median sentence defines the median through the number of formal source positions in components after vertex deletion. The earlier freeze is not the reviewed input. The reviewer supplied neither the forest comparison nor the positive-charge or canonical-probe derivation.

The original allocation normalization and order properties were checked in [query-bridge.md](../work/query-bridge.md). The complete [B10 logistic manuscript](../work/batch10-logistic-source-covariance.md) was read; LC2 and LC23 are the dependencies used here. The complete [directional Laplace manuscript](../work/allocation-directional-laplace.md) was read, with DL7–DL10 independently reconstructed for their use in LF21. The normalization, tail integral, third coefficient and output identity in [low-dimensional-allocation-observation.md, LD2–LD12](../work/low-dimensional-allocation-observation.md) were also checked. These inputs are used with the actual original replica allocation, not an abstract source or an altered observation law.

The new forest calculation is elementary and self-contained. It uses no external thermodynamic theorem, critical exponent, regular-tree asymptotic, numerical scan, or unverified historical search result. The reviewer did not rerun earlier finite-path checks, whose conclusions are not premises of the new forest comparison.

## 2. Hypotheses and original normalization: LF1

The graph is a finite forest, its boundary is free, the field is zero, all edge couplings are finite and nonnegative, and the original source weights are nonnegative and not all zero. Zero-coupling edges may be removed without changing the spin law. Every retained edge then has $0<t_e=\tanh J_e<1$.

These assumptions give $C=EX^2\ge\sum_iw_i^2>0$. The two replicas are independent copies of the same original spin law. The source functions $m,d,f,g$ and $\delta=(3C^2-EX^4)/(2C^2)$ therefore have the stated original normalization. In particular the energy $K=\delta C^2=-\kappa_4(X)/2$ is unnormalized before componentwise addition. Mixing different source components does not require a separate normalization on each component.

## 3. Independent four-source reconstruction: LF6–LF11

Root each connected tree and represent its spins by an independent fair root sign and independent edge signs of means $t_e$. For any formal list of four labels, including repetitions, an edge sign occurs with parity equal to the number of labels on its outer side. This proves both correlation formulas in LF6.

For a quartet in one component, choose a vertex $o$ for which every component of the deleted-vertex graph contains at most two formal labels. Existence follows by walking toward a component with more than two labels: after crossing an edge into such a component, its reverse side contains fewer than two labels, so the walk cannot backtrack. A nonbacktracking walk in a finite tree terminates. Labels located at the current vertex are correctly excluded from its deleted-vertex components.

After rooting at $o$, every outer edge component has $k\le2$ labels. For $v_i=\prod_{r=1}^4G_{ix_r}$, the outer-to-inner ratio is $t_e^{4-2k}\le1$. Thus $v$ is nonincreasing away from $o$, and the minimum at each incoming edge is exactly its outer endpoint value. Summing these minima cancels every vertex contribution except $v_o$, proving LF7.

The edges with a two-versus-two split, when present, form a path: three such branches at one vertex would require at least six formal labels. Every edge along that path induces the same split of the four formal labels into two pairs. Let $P$ be the product of edge parameters on the one-versus-three edges, and $Q$ the product of their squares on the two-versus-two edges. The four-spin expectation is $P$. One pair product is $P$ and the other two are $PQ$, including the case $Q=1$. Hence the fourth cumulant is $P-(P+PQ+PQ)=-2PQ$. The rooted product $v_o$ has one parameter factor on each one-label outer edge and two on each two-label outer edge, so $v_o=PQ$. This independently proves LF8.

The argument covers a source hull consisting of one vertex, repeated pairs of positions, and other degenerate hulls through formal multiplicity and empty products. If labels lie in more than one forest component, their joint cumulant vanishes by independence. The corresponding product $v_i$ vanishes at every vertex because at least one source correlation crosses components.

For an edge $ij$, write the two nonnegative source responses as $\alpha,\beta$. The tree path identity gives $F_i=\alpha+t\beta$ and $F_j=t\alpha+\beta$. A quartet with $k$ labels on the first side contributes to the two endpoint products with powers $t^{4-k}$ and $t^k$. The smaller is the power $t^{\max(k,4-k)}$, because $0<t<1$. Summing its nonnegative weights over the ordered side allocations gives exactly

\[
t^4(\alpha^4+\beta^4)
+4t^3(\alpha^3\beta+\alpha\beta^3)
+6t^2\alpha^2\beta^2=H_e.
\]

The binomial factors four and six count formal ordered labels, so repeated labels were not lost. Smearing the vertex-minus-edge cancellation proves

\[
K=\sum_iF_i^4-\sum_eH_e
\]

with the original full source, as asserted in LF11.

## 4. Positive precision matrix and source charge: LF12–LF14

The overlap covariance has path factors $t_e^2$. The Gaussian recursion with innovations of variance $1-t_e^4$ is invertible at every finite coupling. It has covariance exactly $c=G\circ G$. Its strictly positive quadratic form is the root square plus the sum of $(z_j-t_e^2z_i)^2/(1-t_e^4)$. Expanding gives the diagonal and neighboring off-diagonal entries in LF12, and no other off-diagonal entries. This proves both positive definiteness and the stated inverse.

For $p_i=F_i^2$, orient an incident edge away from $i$. Direct expansion gives

\[
\frac{t^4F_i^2-t^2F_j^2}{1-t^4}
=-\frac{2t^3}{1+t^2}\alpha\beta-t^2\beta^2.
\]

Also $F_i=w_i+\sum_jt_{ij}\beta_{ij}$. Therefore

\[
\begin{aligned}
w_iF_i+\sum_jt_{ij}d_{ij}\alpha_{ij}\beta_{ij}
&=F_i^2-\sum_j\{t_{ij}(1-d_{ij})\alpha_{ij}\beta_{ij}
                         +t_{ij}^2\beta_{ij}^2\}\\
&=(c^{-1}p)_i,
\end{aligned}
\]

because $1-d_{ij}=2t_{ij}^2/(1+t_{ij}^2)$. This proves LF13 exactly. Every term on its displayed original right side is nonnegative. In particular the positivity is special to $p=(Gw)^2$ with $w\ge0$; it is not an order-preserving property of $c^{-1}$ on arbitrary nonnegative vectors.

Multiplication by $p_i=F_i^2$ and summation yields LF14: each edge is counted at its two endpoints, producing $t_ed_e\alpha_e\beta_e(F_i^2+F_j^2)$. An isolated vertex gives $(c^{-1}p)_i=w_i^2=w_iF_i$. A component with no source has $F=p=0$ and contributes nothing. An internal vertex with zero source weight can have a positive edge-charge contribution, as the formula permits.

## 5. Exact difference and the uniform factor two: LF15–LF16, LF2

Expanding the quadratic form from LF12 gives the displayed energy $\mathcal E$. The local difference from the vertex-minus-edge formula was checked algebraically. For two endpoint source amplitudes $\alpha,\beta$,

\[
K_2=\alpha^4+\beta^4+
4t(\alpha^3\beta+\alpha\beta^3)+6t^2\alpha^2\beta^2,
\]

whereas

\[
\mathcal E_2=\alpha^4+\beta^4+
4t(\alpha^3\beta+\alpha\beta^3)
+\frac{2t^2(5+t^2)}{1+t^2}\alpha^2\beta^2.
\]

Their difference is $4t^2(1-t^2)\alpha^2\beta^2/(1+t^2)$. Summing the edge differences gives exactly

\[
\mathcal E-K=\mathcal Q
=4\sum_et_e^2d_e\alpha_e^2\beta_e^2\ge0.
\]

Combining this with the positive energy decomposition leaves

\[
\mathcal E-2\mathcal Q
=\sum_iw_iF_i^3+
\sum_et_ed_e\alpha_e\beta_e
 \big[(1+t_e^2)(\alpha_e^2+\beta_e^2)-4t_e\alpha_e\beta_e\big].
\]

Each bracket is

\[
(1+t_e^2)(\alpha_e-\beta_e)^2+
2(1-t_e)^2\alpha_e\beta_e\ge0.
\]

Thus $\mathcal Q\le\mathcal E/2$, and $\mathcal E/2\le K\le\mathcal E$. Division by $C^2$ proves both inequalities in LF2. The calculation is uniform over the number and shape of branches, arbitrary finite positive couplings and arbitrary nonnegative source weights. The proof does not depend on a lower bound for $t_e$ or a bound away from one.

Since $p\ne0$ and $c^{-1}$ is positive definite, $\mathcal E>0$. This also justifies every use of $\sqrt{\mathcal E}$ in the canonical statistic. Multiple components give block diagonal $c$ and additive $K,\mathcal E,\mathcal Q$ before the one common division by $C^2$.

## 6. Arbitrary observation windows and matrix budget: LF17–LF18, LF3

Extend the strengths by zero outside their observation window. Then the full matrix $DcD$ is the observed block together with zeros, so its operator bound adds no restriction on unobserved sites. If $DcD\preceq I$, the operator norm of $Dc^{1/2}$ is at most one; its adjoint has the same norm. Consequently $c^{1/2}D^2c^{1/2}\preceq I$, and conjugation by $c^{-1/2}$ gives $D^2\preceq c^{-1}$.

It follows that

\[
A=C^{-2}p^TD^2p\le C^{-2}\mathcal E\le2\delta.
\]

This proves LF3 for every admissible window, including an empty window, all-zero strengths, or a window in a component with no source. In these cases $A=0$ poses no problem for the budget.

For any real linear coefficient vector, replica independence gives $\operatorname{Var}(a^Tq)=a^Tca$ and $E[d(a^Tq)]=a^Ts$. The positive-definite Cauchy–Schwarz inequality then yields

\[
(E[dT])^2\le(a^Tca)(s^Tc^{-1}s)
 \le2\delta\,\operatorname{Var}(T).
\]

This proves LF18. Nonnegative coefficients are needed in the later logistic comparison, not in this matrix Cauchy–Schwarz step.

The aligned formula involving $1/\sqrt A$ is understood with $A>0$, exactly as in its cited LD2–LD3 definition. When $A=0$ the energy inequality remains valid and a zero statistic is an available trivial channel; no undefined aligned quotient is used.

## 7. Every stated nonnegative linear logistic channel: LF4–LF5, LF19–LF20

For $a\ge0$, both $T=a^Tq$ and the original $d$ are increasing in the allocation. Association and $Ed=0$ therefore give $B(r)=E[d\,\mathbf1_{\{T>r\}}]\ge0$. The joint flip symmetry $(d,T)\mapsto(-d,-T)$ proves the tail identity

\[
b_\theta=2\theta\int_0^\infty
\operatorname{sech}^2(\theta r)B(r)\,dr,
\qquad
E[dT]=2\int_0^\infty B(r)\,dr.
\]

All variables have finite support, so the integrals are finite. Atoms of $T$ do not affect these Lebesgue integrals. Hence $0\le b_\theta\le\theta E[dT]$ for every $\theta\ge0$. No pointwise sign of $dT$ is assumed.

Combining this with LF18 proves LF4. If $\operatorname{Var}(T)\le1$, it gives $b_\theta^2\le2\theta^2\delta$. For the normalized bit, parity gives a balanced base output, $E[m\mid Y=y]=1$, $E[d\mid Y=y]=yb_\theta$, and $E[fg\mid Y=y]=Efg=1-\delta$. Thus the conditional covariance is exactly $b_\theta^2-\delta$, proving LF20 and its sign for $0\le\theta\le1/\sqrt2$.

For an aligned statistic with $A>0$, its vector $v_i=u_is_i/\sqrt A$ has norm one and $a=D_uv$, so $\operatorname{Var}(T)=v^TMv\le1$. At $\theta=1/3$ this gives LF5 with the precise constants $2/9$ and $-7/9$. Nothing here asserts the FKG lattice condition of the scalar-observation posterior, and the stronger arbitrary odd-observation claim remains outside the theorem.

## 8. Canonical nonnegative probe and its bounded-bit signal: LF21–LF22

The positive charge proves $a_*=c^{-1}p/\sqrt{\mathcal E}\ge0$. Direct matrix multiplication gives

\[
a_*^Tca_*=1,\qquad E[dT_*]=\sqrt{\mathcal E}/C.
\]

For any real linear statistic of variance at most one, Cauchy–Schwarz bounds its response by $\sqrt{s^Tc^{-1}s}=\sqrt{\mathcal E}/C$. The displayed $a_*$ attains that value. Its nonnegative coefficients make this the same optimum in the restricted nonnegative class.

For the third coefficient, the first-root four-spin inequality, summed against $w$, gives

\[
0\le E[X\sigma_i\sigma_j\sigma_k]
\le F_iG_{jk}+F_jG_{ik}+F_kG_{ij}.
\]

This includes repeated indices; for coincident formal labels a cancelling repeated pair supplies the trivial admissible pairing, and the remaining pairing terms are nonnegative. Replica independence then identifies $E[dq_iq_jq_k]$ with the square of the left side divided by $C$. Squaring the upper side is legitimate because both sides are nonnegative.

For $a\ge0$ with $a^Tca=1$, sum over all ordered triples. The three squared terms each equal
$\operatorname{Tr}(B^2)e^TBe$, and the six cross terms each equal $e^TB^3e$, where
$B=G^{1/2}D_aG^{1/2}\succeq0$ and $e=G^{1/2}w/\sqrt C$ has norm one. These are exact matrix identities, not an inference about coefficients from an inequality between exponential functions.

Now $\operatorname{Tr}(B^2)=1$, so $\|B\|_{\rm op}\le1$ and $e^TB^3e\le e^TBe=\ell$. The third moment is nonnegative by its replica-square expansion. This proves

\[
0\le E[dT^3]\le3\operatorname{Tr}(B^2)e^TBe+6e^TB^3e
\le9\ell,
\]

including repeated observation and source positions.

Multiplying $\operatorname{sech}^2x\ge1-x^2$ by the nonnegative tail $B(r)$ gives
$b_\theta\ge\theta\ell-\theta^3E[dT^3]/3
\ge\theta(1-3\theta^2)\ell$. At $\theta=1/3$, the upper and lower bounds are
$2\ell/9\le b_{1/3}\le\ell/3$. Both sides are nonnegative, so squaring and substituting $\ell^2=\mathcal E/C^2$ proves every comparison in LF22:

\[
\frac4{81}\delta\le
\frac4{81}\frac{\mathcal E}{C^2}\le b_{*,1/3}^2
\le\frac19\frac{\mathcal E}{C^2}\le\frac29\delta.
\]

The canonical probe uses the full forest and depends on its actual source and couplings. Its normalization is separate from the aligned probe for a specified diagonal strength vector. The manuscript retains this distinction correctly.

## 9. Scope, LF23 and final disposition

The claimed class includes arbitrary internal or boundary source locations, repeated labels in all moment expansions, isolated source vertices, zero-source vertices, zero-source components, unequal finite couplings, and observation windows smaller than the source graph. Zero coupling is covered by removal of its independent edge. Infinite coupling is outside the stated finite-coupling hypothesis and would invalidate an inverse with denominator $1-t_e^4$.

The tree quartet identity and sparse precision matrix are indispensable in the proof. A graph with cycles does not have these identities in general. Deleting edges to form a spanning forest changes $G,F,C,K,c$ simultaneously, and ordinary two-point monotonicity supplies no comparison for their inverse-matrix ratio. LF23 is therefore correctly proved only on forests and stated as an unresolved candidate when cycles are present.

The result provides a complete finite-model source budget and a legal bounded observation capturing a fixed fraction of its deficit. It supplies no lower bound for the full critical cubic deficit, no control of the cycle correction, and no conformal scaling limit. The scope paragraphs accurately preserve those limits.

All LF1–LF23 assertions pass with their explicit hypotheses and the inherited $A>0$ condition whenever the aligned quotient is used. No numerical verification was needed after the exact local polynomials, precision identity, source charge, coefficient expansion and parity/tail formulas were independently checked. The complete frozen manuscript is approved for adoption within its stated finite-forest scope.
