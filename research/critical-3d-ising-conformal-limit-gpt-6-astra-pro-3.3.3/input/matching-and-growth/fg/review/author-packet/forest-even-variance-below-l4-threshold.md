# A linear even-allocation bound for arbitrary forest sources below an explicit norm threshold

Ising 3.3.3; author foundation_audit; 2026-10-08 UTC. The graph and source in this note retain their original free Ising law throughout. The conclusion is a degree-and-coupling dependent linear bound for every nonnegative source, without a radial or leaf-source restriction. It is restricted to finite forests with a strict norm gap. It does not prove the corresponding statement for the critical cubic graph, for all forests and couplings with a universal constant, or for sparse observation with a factor \(t^2 A\).

## 1. Statement and constants

Let \(\mathcal T=(\mathcal V,\mathcal E)\) be a finite forest, with zero field, free boundary, maximum degree at most the integer \(\Delta\ge0\), and finite nonnegative couplings. Suppose

\[
 g_e=\tanh J_e\le g<1,\qquad
 b=\max\{1,\Delta-1\},\qquad g b^{3/4}<1.
\tag{FG1}
\]

Let \(w\ge0\) be any nonzero vertex array. For two independent original Ising replicas, set

\[
 X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
 V=EX^2,\quad q_x=\sigma_x\tau_x,
\]
\[
 m=E\left[\frac{X^2+Y^2}{2V}\middle|q\right],\qquad
 K=3V^2-EX^4,\qquad \delta=\frac{K}{2V^2}.
\tag{FG2}
\]

All vertex weights, repeated source labels and zero-source vertices are retained. Write

\[
 C_p=\frac{1}{(1-gb^{1/p})(1-gb^{1-1/p})},\quad p=2,4,
\]
\[
 \gamma(g)=\max_{0\le x\le g}x(1-x)
 =\begin{cases}g(1-g),&0\le g\le1/2,\\1/4,&1/2\le g<1,\end{cases}
 \qquad L(\Delta,g)=2\Delta\gamma(g)C_2^2 C_4^4.
\tag{FG3}
\]

The claim is

\[
 \boxed{\quad \operatorname{Var}(m)\le L(\Delta,g)\,\delta.\quad}
\tag{FG4}
\]

The constant is finite under (FG1), is uniform in the forest size, topology, nonuniform couplings and source array, and is not claimed sharp. An edgeless graph, or a graph with all couplings zero, has \(m=1\); thus the zero values supplied by \(\Delta=0\) or \(g=0\) are correct. For \(\Delta=1\) or \(2\), \(b=1\), and every fixed upper coupling \(g<1\) is allowed. This includes only the already understood edge/block regime when \(\Delta=1\); no new sharp block constant is claimed.

## 2. An auxiliary single-replica cluster law, with a direct moment comparison

For vertices in one tree let

\[
 G_{xy}=\prod_{e\in P_{xy}}g_e,\qquad F=Gw.
\tag{FG5}
\]

The empty path has product one, and vertices in distinct components have correlation zero. The original same-source prior is still

\[
 \pi(x,y)=w_xw_yG_{xy}/V.
\tag{FG6}
\]

The proof will use undivided correlation sums, so zero correlations require no conditional convention.

The earlier tree-source theorem T3–T15 proves that the allocation edge signs \(\eta_e=q_xq_y\) are independent with mean \(g_e^2\), and that, given \(q\), a remaining spin edge has correlation

\[
 Z_e=\frac{2g_e}{1+g_e^2}\,\mathbf1_{\{\eta_e=1\}}.
\]

Thus the independent variables \(Z_e\) satisfy

\[
 EZ_e=g_e,\qquad EZ_e^2=\frac{2g_e^2}{1+g_e^2}\le g_e.
\tag{FG7}
\]

The last inequality is \(2g_e\le1+g_e^2\); it also holds at zero. Conditional spin components have independent fair signs, and any connected pair has equal allocation signs. Consequently the two conditional square moments coincide and

\[
 M:=Vm=\sum_{x,y\text{ in one tree}}w_xw_y
                   \prod_{e\in P_{xy}}Z_e.
\tag{FG8}
\]

Now, separately, let \((B_e)\) be independent Bernoulli variables of means \(g_e\). Give each of their connected components \(D\) an independent fair spin sign. This is the original single-replica free Ising law on a forest: a spin edge has correlation \(g_e\), and the root sign and edge increments have the usual independent tree construction. Define

\[
 R_v=\sum_xw_x\mathbf1_{\{v\leftrightarrow x\}},\qquad
 Q=\sum_D\left(\sum_{x\in D}w_x\right)^2
   =\sum_{x,y\text{ in one tree}}w_xw_y\prod_{e\in P_{xy}}B_e.
\tag{FG9}
\]

In particular \(EQ=V\) and \(ER_v=F_v\). On a forest this is the single-replica free FK law, with independent bond probabilities \(g_e\).

Expand the squares of (FG8) and (FG9) before dividing by \(V^2\). For each pair of paths, an edge used once contributes \(g_e\) to either expectation. An edge used twice contributes \(EZ_e^2\) in the first and \(EB_e^2=g_e\) in the second. All source coefficients are nonnegative. By (FG7), termwise comparison and equality of the means give

\[
 \boxed{\quad \operatorname{Var}(M)\le\operatorname{Var}(Q).\quad}
\tag{FG10}
\]

Repeated marks are included in these expansions; they produce empty paths and cause no exception. The calculation also covers zero couplings and disconnected forests without dividing by \(g_e\).

This auxiliary \(Q/V\) is **not** the density \(\rho(q,\Omega)\) of FI1–FI12. That earlier density observes the original allocation and an FK graph at coupling \(2J\) on its agreement graph. The law in (FG9) is a separate single-replica bond law at the original coupling. Equation (FG10) is a second-moment comparison of explicit nonnegative tree polynomials, not a claim that the record in (FG9) refines the original allocation, and not a backwards information transfer from FI.

## 3. Exact root-cluster second moments

Let

\[
 H_v=E R_v^2.
\]

For an oriented cut edge \(a\to z\), let \(a_{z|a}\) be the original source potential at \(z\) in the component on the \(z\) side after that edge is removed. Thus

\[
 a_{z|a}=\sum_{x\text{ on the }z\text{ side}}w_xG_{zx},\qquad
 0\le a_{z|a}\le F_z.
\tag{FG11}
\]

Root the entire tree at \(v\). On a rooted subtree, its root-cluster source mass satisfies

\[
 R=w_{\rm root}+\sum_j B_jR_j,
\]

with independent branch pairs \((B_j,R_j)\). If \(a_j=ER_j\), its variance therefore satisfies the exact recursion

\[
 \operatorname{Var}(R)
 =\sum_j\left[g_j\operatorname{Var}(R_j)
                  +g_j(1-g_j)a_j^2\right].
\tag{FG12}
\]

Iterating this finite recursion, with \(p_v(z)\) the parent of \(z\ne v\) when rooted at \(v\), gives

\[
 H_v=F_v^2+\sum_{z\ne v}G_{vz}
          (1-g_{zp_v(z)})a_{z|p_v(z)}^2
 \le F_v^2+\sum_{z\ne v}G_{vz}F_z^2
 =(G F^{\,2})_v.
\tag{FG13}
\]

Here \(F^{\,2}\) is pointwise squaring. The sum is over the component of \(v\). There is one summand per nonroot vertex, with the whole root-to-vertex connection probability included; it is not a sum with a missing path factor or with a substituted conditional source law.

## 4. Uniform tree correlation norms

Root each nonsingleton component at a leaf, and root each singleton at itself. Every vertex then has at most \(b=\max(1,\Delta-1)\) children, including the chosen root. On counting-measure \(\ell^p(\mathcal V)\), let

\[
 (Uf)(z)=g_{zp(z)}f(p(z))\quad(z\text{ not a root}),
 \qquad (Uf)(\text{root})=0.
\]

Hölder's inequality and the child bound give

\[
 \|U\|_{p\to p}\le gb^{1/p},\qquad
 \|U^{\mathsf T}\|_{p\to p}\le gb^{1-1/p}.
\tag{FG14}
\]

Let \(D_0\) be diagonal, with value one at each root and \(1-g_{zp(z)}^2\) at a nonroot vertex. The exact covariance factorization is

\[
 G=(I-U)^{-1}D_0(I-U^{\mathsf T})^{-1}.
\tag{FG15}
\]

For example, it follows by writing \(\sigma_z=g_{zp(z)}\sigma_{p(z)}+\varepsilon_z\). The root spin and the innovations \(\varepsilon_z\) are pairwise uncorrelated, with variances given by \(D_0\): conditional on all earlier spins in an ancestor-first ordering, each innovation has mean zero and variance \(1-g_{zp(z)}^2\). The triangular recursion gives (FG15). Equivalently its entries follow by telescoping along the common ancestor path. This is a covariance identity for the original finite tree spins, not a Gaussian replacement.

The matrices \(U\) and \(U^{\mathsf T}\) are nilpotent. Bound their finite inverse sums by the geometric series using (FG14). For \(p=2,4\), (FG1) makes both ratios less than one, so

\[
 \|G\|_{p\to p}\le C_p.
\tag{FG16}
\]

Combining (FG13), positivity and (FG16),

\[
 \|H\|_2\le C_2\|F^2\|_2
       = C_2\|F\|_4^2
       \le C_2 C_4^2\|w\|_4^2.
\tag{FG17}
\]

The strict norm gap is used here. The displayed argument supplies no uniform bound when \(gb^{3/4}\) reaches one, even though a particular family may still satisfy a linear defect estimate there.

## 5. Product-bond variance and the original fourth defect

For independent bond coordinates, variance tensorization gives

\[
 \operatorname{Var}(Q)
 \le\sum_{e=ab}g_e(1-g_e)
       E\bigl[(Q(B^{e=1})-Q(B^{e=0}))^2\bigr].
\tag{FG18}
\]

For completeness, expand a function of the finitely many independent Bernoulli coordinates into its orthogonal product components. Its variance is the sum of the squared nonconstant components. The right side of (FG18) counts each such component once for every coordinate in its support, hence at least once. Coordinates of probability zero are deterministic and can be omitted. This proves the needed tensorization without changing any bond law.

Cutting a tree edge leaves two independent bond systems. If \(R_{a|b}\) and \(R_{b|a}\) are their endpoint-cluster source masses, opening the edge merges just those two components and

\[
 Q(B^{e=1})-Q(B^{e=0})=2R_{a|b}R_{b|a}.
\tag{FG19}
\]

Write \(H_{a|b}=ER_{a|b}^2\). Under the natural restriction of the independent bond configuration, nonnegative weights give \(R_{a|b}\le R_a\), hence \(H_{a|b}\le H_a\). Independence of the two halves, (FG18)–(FG19), and \(2H_aH_b\le H_a^2+H_b^2\) now yield

\[
 \begin{aligned}
 \operatorname{Var}(Q)
 &\le4\sum_{e=ab}g_e(1-g_e)H_{a|b}H_{b|a}\\
 &\le2\gamma(g)\sum_{e=ab}(H_a^2+H_b^2)
 \le2\Delta\gamma(g)\|H\|_2^2\\
 &\le L(\Delta,g)\sum_xw_x^4.
 \end{aligned}
\tag{FG20}
\]

The old same-source forest transfer proof, equation (16), gives the positive cavity identity

\[
 K=2\sum_xw_xF_x^3
   +2\sum_{e=ab}g_e(1-g_e^2)
       (a_{a|b}^3a_{b|a}+a_{a|b}a_{b|a}^3).
\tag{FG21}
\]

This input is credited to unit 3.3.1; it is not a new cavity identity. Its derivation expands the original finite cavity fields in the real source field \(hw\), then sums the cubic response over both edge orientations. Every term is nonnegative and \(F_x\ge w_x\). Therefore

\[
 K\ge2\sum_xw_x^4,\qquad
 \frac{\sum_xw_x^4}{V^2}\le\delta.
\tag{FG22}
\]

Finally (FG10), (FG20) and (FG22) give

\[
 \operatorname{Var}(m)
 \le\frac{\operatorname{Var}(Q)}{V^2}
 \le L(\Delta,g)\frac{\sum_xw_x^4}{V^2}
 \le L(\Delta,g)\delta,
\]

which proves (FG4). In particular the same original \(V\) occurs in every comparison.

## 6. Scope, attribution and validation

This proof uses the whole nonnegative source and its unchanged original two-point normalization. It does not apply Jensen to individual source paths. For independent positive-source components, the exact identities \(m=\sum_c(V_c/V)m_c\) and \(\delta=\sum_c(V_c/V)^2\delta_c\) give the same squared component weights for variance and defect. This tensorization is already established in peer 3.3.6 CH1–CH6; the global proof above is consistent with it and does not claim it anew.

The inherited color identity \(\operatorname{Var}(f)=\delta+2\operatorname{Var}(m)\) gives the corollary \(\operatorname{Var}(f)\le[1+2L(\Delta,g)]\delta\) at the same scope. Further noise generated from the allocation can only decrease its even variance, but this supplies no vanishing observation-strength factor and no \(t^2A\) budget. A common degree/coupling norm gap along a sequence makes (FG4) scale-uniform as \(\delta\to0\); the constant is allowed to diverge when that gap closes.

The earlier tree-source theorem contains the exact arbitrary-tree, arbitrary-weight recurrences and original path law. Its threshold companion gives sharper regular leaf-source information, including bounded ratios at its threshold and complete limiting constants. The present bounded read did not find the nonradial uniform norm-gap estimate (FG4) in those texts. This is a scope comparison of the listed sources, not an exhaustive literature or repository priority claim. The existing FD estimate \(2(\sqrt\delta-\delta)\) remains valid for all finite forests and couplings; (FG4) has a stronger rate under an additional fixed norm gap. None of these results permits deleting lattice edges and restoring the original critical cubic law or normalizer afterward.

The source ledger records full versus partial reads and exact object identities. In particular FI and its complete review are used to distinguish the paired observed FK density from the separate single-replica comparison variable here, rather than as a premise licensing an information inequality for the latter. CH1–CH6 are attribution inputs only. The direct peer tree paths and the old positive cavity formula are the mathematical ancestors.

foundation_audit developed (FG10), (FG13), the norm argument and their combination before sending the candidate to root. root requested explicit boundary and normalization checks and a separate complete review, but supplied no derivation of this norm-gap proof. transport_review's earlier author-side contribution to the separate FSR edge-source constant does not concern the present proof; any review of this new manuscript must disclose that history without counting it as a development check of this result. The present author freeze is not an independent-review vote.

One fixed nonuniform forest with a branch, a disconnected component, a zero edge, zero source entries and all repeated marks is checked exactly in the adjacent author checker. It compares direct original spin/replica moments, the allocation polynomial and independent bond moments, and verifies the finite identities and variance inequalities used above. This is a targeted finite check, not a graph scan or evidence replacing the uniform proof. No claim about the original non-Gaussian conformal scaling limit is established.
