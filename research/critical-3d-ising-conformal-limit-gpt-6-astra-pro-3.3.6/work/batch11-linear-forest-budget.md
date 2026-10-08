# B11: a uniform linear-observation budget on every finite forest

Unit: Ising 3.3.6. Developer: linear-source contributor. Date: 2026-10-09, Asia/Shanghai. Independent review: pending. Earlier mathematical manuscripts are frozen.

The original nonnegative source on an arbitrary finite free Ising forest satisfies a uniform fourth-deficit bound. This includes arbitrary source weights, arbitrary finite nonnegative edge couplings, every finite observation set, and every allowed observation matrix. It supplies a proved class for the fixed weak linear logistic channel that is substantially broader than the previous path calibration or regular leaf-source calculations. It does not assume, or establish, the analogous inequality on the full critical cubic graph.

## 1. Physical normalization and theorem

Let \(\mathcal T=(V,E)\) be a finite forest, with free boundary, zero field, spins \(\sigma_i\in\{-1,1\}\), and finite ferromagnetic couplings \(J_e\ge0\). Edges with zero coupling may be omitted. On the remaining edges put \(t_e=\tanh J_e\in(0,1)\). Let \(w_i\ge0\), not all zero, and define

\[
X=\sum_iw_i\sigma_i,\qquad C=EX^2,\qquad
G_{ij}=E\sigma_i\sigma_j,\qquad F_i=EX\sigma_i=(Gw)_i.
\]

Use an independent original replica \(\tau\), with \(X'=\sum_iw_i\tau_i\), and retain the actual allocation \(q_i=\sigma_i\tau_i\). The original source functions and fourth deficit are

\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,
\]

\[
\delta=1-E(fg)=\frac{3C^2-EX^4}{2C^2},\qquad
K:=\delta C^2=-\frac12\kappa_4(X).
\tag{LF1}
\]

These are the reviewed [original allocation normalization](query-bridge.md), with no changed source law. Let \(c=G\circ G\), let \(p_i=F_i^2\), and put \(s=p/C\). All these are indexed by the full finite forest in the next display.

**Theorem.** The covariance matrix \(c\) is positive definite, and

\[
\boxed{\quad
K\le p^Tc^{-1}p\le2K,
\qquad
\delta\le s^Tc^{-1}s\le2\delta.
\quad}
\tag{LF2}
\]

Moreover \(c^{-1}p\) is entrywise nonnegative, with an explicit expression in Section 4.

If \(I\subset V\), \(u_i\ge0\), and

\[
M=D_u c_I D_u\preceq I,
\qquad A=\sum_{i\in I}u_i^2s_i^2,
\]

then

\[
\boxed{\delta\ge\frac12A.}
\tag{LF3}
\]

For any nonnegative linear statistic \(T=\sum_{i\in I}a_iq_i\), define the actual normalized logistic bit by

\[
P(Y=y\mid q)=\frac{1+y\tanh(\theta T(q))}{2},
\qquad b_\theta=E[d\tanh(\theta T)],\quad\theta\ge0.
\]

Then

\[
\boxed{\quad
0\le b_\theta^2\le
2\theta^2\delta\,\operatorname{Var}(T).
\quad}
\tag{LF4}
\]

In particular, if \(\operatorname{Var}(T)\le1\) and \(0\le\theta\le1/\sqrt2\), then the two original source functions have nonpositive covariance in each output posterior. The specific source-aligned statistic from [LD3](low-dimensional-allocation-observation.md) has variance at most one under its operator hypothesis. At the prescribed strength \(\theta=1/3\), the stronger quantitative statement is

\[
\boxed{\quad
b_{1/3}^2\le\frac29\delta,
\qquad
\operatorname{Cov}(f,g\mid Y=y)
=b_{1/3}^2-\delta\le-\frac79\delta.
\quad}
\tag{LF5}
\]

No claim of optimality of the factor \(2\), or of the allowed channel-strength range, is made.

## 2. The four-source identity on a tree

On a tree, choose an independent fair root spin and independent edge signs \(\xi_e\), with \(E\xi_e=t_e\). The product along the root path gives each spin. Therefore

\[
G_{xy}=\prod_{e\in[x,y]}t_e,
\qquad
E\prod_{r=1}^4\sigma_{x_r}
=\prod_{e:\, k_e\ {m odd}}t_e,
\tag{LF6}
\]

where \(k_e\) is the number of the four formal source positions on one side of the edge. Formal positions are counted with multiplicity; repeated physical labels are allowed throughout.

Fix four positions in one tree component and put

\[
v_i=\prod_{r=1}^4G_{i x_r}.
\]

Choose a tree median \(o\): every component obtained by deleting \(o\) contains at most two of the four formal positions. Such a vertex exists by starting anywhere and walking into a component containing more than two positions until none remains; the walk cannot immediately backtrack or revisit a vertex, and the tree is finite. Root the tree at \(o\). The outer side of every oriented edge then contains \(k\le2\) positions, and the ratio of its outer to inner values is \(t_e^{4-2k}\le1\). The two-versus-two edges form the central path where this ratio is one; when there are no such edges, the central set is the single median vertex. Consequently,

\[
\sum_{i\in V}v_i-\sum_{ij\in E}\min(v_i,v_j)=v_o=\max_i v_i.
\tag{LF7}
\]

This is just finite tree cancellation: each nonroot vertex contributes the minimum on its incoming edge. It does not require a large-distance approximation.

For completeness, let \(P\) be the product of \(t_e\) over edges of the source hull whose split is one-versus-three, and let \(Q\) be the product of \(t_e^2\) over its two-versus-two central edges. The four-spin expectation in (LF6) is \(P\). The three pair products are \(P,PQ,PQ\), because one pairing stays on each side of the central path and the other two cross it twice. This includes degeneracies and repeated positions, with empty products equal to one. Hence

\[
-\frac12 U_4(x_1,x_2,x_3,x_4)=PQ=v_o.
\tag{LF8}
\]

The same equality follows when the source hull is a single vertex. If four positions occupy more than one forest component, their joint fourth cumulant is zero by independence. Accordingly all subsequent identities sum componentwise.

## 3. Exact fourth-deficit energy

For an edge \(e=ij\), delete that edge and write

\[
\alpha_e=\sum_{x\in V_{i|j}}w_xG_{ix},\qquad
\beta_e=\sum_{x\in V_{j|i}}w_xG_{jx}.
\]

The orientation \(i,j\) is arbitrary. Both quantities are nonnegative, and

\[
F_i=\alpha_e+t_e\beta_e,\qquad
F_j=t_e\alpha_e+\beta_e.
\tag{LF9}
\]

Define the nonnegative edge polynomial

\[
H_e=t_e^4(\alpha_e^4+\beta_e^4)
+4t_e^3(\alpha_e^3\beta_e+\alpha_e\beta_e^3)
+6t_e^2\alpha_e^2\beta_e^2.
\tag{LF10}
\]

For an ordered four-source tuple with \(k\) entries on the first side of \(e\), its coefficient in (LF10) is the product of within-side correlations times \(t_e^{\max(k,4-k)}\). The factors \(4\) and \(6\) count the possible ordered side allocations. By (LF9), this coefficient is exactly \(\min(v_i,v_j)\). Smearing (LF7)–(LF8) with all four original source weights therefore proves

\[
\boxed{K=\sum_iF_i^4-\sum_e H_e.}
\tag{LF11}
\]

Every ordered source tuple, including repeated labels, was retained. Although (LF11) is a signed vertex-minus-edge expression, its value is the original physical fourth deficit.

## 4. The overlap precision matrix and its positive source charge

Since \(c_{ij}=G_{ij}^2\), this covariance kernel is itself the tree path-product kernel with edge factors \(t_e^2\). Its inverse is

\[
(c^{-1})_{ii}=1+\sum_{j:\,ij\in E}\frac{t_{ij}^4}{1-t_{ij}^4},
\qquad
(c^{-1})_{ij}=-\frac{t_{ij}^2}{1-t_{ij}^4}\quad(ij\in E),
\tag{LF12}
\]

with other off-diagonal entries zero. One elementary proof constructs a centered Gaussian on a rooted tree by \(Z_o\sim N(0,1)\) and
\(Z_j=t_{ij}^2Z_i+\sqrt{1-t_{ij}^4}\,\varepsilon_j\), using independent standard Gaussian innovations. Its covariance is \(c\), and its precision quadratic form is

\[
z_o^2+\sum_{i\to j}\frac{(z_j-t_{ij}^2z_i)^2}{1-t_{ij}^4}.
\]

The transformation from independent innovations is invertible because \(t_e<1\). Expansion gives (LF12), proving positive definiteness as well. This Gaussian is only a finite matrix calculation; it does not replace the physical Ising source.

Let

\[
\mathcal E=p^Tc^{-1}p,\qquad
d_e=\frac{1-t_e^2}{1+t_e^2}>0.
\]

A useful extra source property is

\[
\boxed{\quad
(c^{-1}p)_i=w_iF_i+
\sum_{j:\,ij\in E}t_{ij}d_{ij}\alpha_{ij}\beta_{ij}\ge0.
\quad}
\tag{LF13}
\]

To check it, orient each incident edge away from \(i\), so \(F_i=\alpha+t\beta\) and \(F_j=t\alpha+\beta\). Its contribution to the nontrivial part of (LF12) is

\[
\frac{t^4F_i^2-t^2F_j^2}{1-t^4}
=-\frac{2t^3}{1+t^2}\alpha\beta-t^2\beta^2.
\]

Also \(F_i=w_i+\sum_{j}t_{ij}\beta_{ij}\). Substituting this identity in the right side of (LF13) gives the same expression, since \(1-d_e=2t_e^2/(1+t_e^2)\). Multiplying (LF13) by \(F_i^2\) and summing gives a positive decomposition:

\[
\boxed{\quad
\mathcal E=\sum_iw_iF_i^3+
\sum_{e=ij}t_ed_e\alpha_e\beta_e(F_i^2+F_j^2).
\quad}
\tag{LF14}
\]

This positivity uses \(w\ge0\). It is not an assertion that arbitrary squared vectors have a nonnegative image under \(c^{-1}\).

## 5. Exact difference and the factor-two bound

Expansion of (LF12) gives

\[
\mathcal E=\sum_iF_i^4-\sum_{e=ij}
\frac{2t_e^2F_i^2F_j^2-t_e^4(F_i^4+F_j^4)}{1-t_e^4}.
\]

Subtract (LF11), and insert (LF9). The resulting two-variable polynomial identity is

\[
\boxed{\quad
\mathcal E-K=\mathcal Q,
\qquad
\mathcal Q=4\sum_e t_e^2d_e\alpha_e^2\beta_e^2\ge0.
\quad}
\tag{LF15}
\]

Here is an explicit way to verify the edge identity. For a single edge, its physical fourth-deficit polynomial in source weights \(\alpha,\beta\) is

\[
K_2=\alpha^4+\beta^4+4t(\alpha^3\beta+\alpha\beta^3)+6t^2\alpha^2\beta^2.
\]

The precision expression for the two entries \(F_i^2,F_j^2\) is

\[
\mathcal E_2
=\frac{F_i^4+F_j^4-2t^2F_i^2F_j^2}{1-t^4}
=\alpha^4+\beta^4+4t(\alpha^3\beta+\alpha\beta^3)
+\frac{2t^2(5+t^2)}{1+t^2}\alpha^2\beta^2.
\]

Thus \(\mathcal E_2-K_2=4t^2d\alpha^2\beta^2\), precisely the edge difference in (LF15).

The difference is at most half the energy. Indeed (LF14)–(LF15) give the exact positive remainder

\[
\begin{aligned}
\mathcal E-2\mathcal Q
={}&\sum_iw_iF_i^3\\
&+\sum_e t_ed_e\alpha_e\beta_e
\big[(1+t_e^2)(\alpha_e^2+\beta_e^2)-4t_e\alpha_e\beta_e\big].
\end{aligned}
\tag{LF16}
\]

For each edge the last bracket equals

\[
(1+t_e^2)(\alpha_e-\beta_e)^2
+2(1-t_e)^2\alpha_e\beta_e\ge0.
\]

Thus \(0\le\mathcal Q\le\mathcal E/2\), and (LF15) proves \(\mathcal E/2\le K\le\mathcal E\), namely (LF2). No limit, asymptotic tree calculation, or numerical calibration enters this proof.

## 6. Observation matrices and the fixed weak channel

Extend an admissible \(u\) by zero outside \(I\), and write \(D=D_u\) on the full forest. The condition \(DcD\preceq I\) implies

\[
c^{1/2}D^2c^{1/2}\preceq I,
\qquad D^2\preceq c^{-1}.
\tag{LF17}
\]

For example apply the equality of the operator norms of \(D c^{1/2}\) and its adjoint, then conjugate by \(c^{-1/2}\). Consequently

\[
A=C^{-2}p^TD^2p\le C^{-2}\mathcal E\le2\delta,
\]

which proves (LF3). The matrix condition can be checked solely on \(I\); its zero extension does not add a hypothesis on unobserved vertices.

For a general nonnegative \(a\), extended by zero, replica independence gives

\[
\operatorname{Var}(T)=a^Tca,\qquad E(dT)=a^Ts.
\]

The positive-definite Cauchy–Schwarz inequality and (LF2) imply

\[
(E(dT))^2\le(a^Tca)(s^Tc^{-1}s)
\le2\delta\,\operatorname{Var}(T).
\tag{LF18}
\]

The reviewed logistic upper bound [LC23](batch10-logistic-source-covariance.md) applies to every nonnegative linear statistic, with its corresponding \(E(dT)\):

\[
0\le b_\theta\le\theta E(dT).
\tag{LF19}
\]

To specify exactly what is used, allocation association makes \(B(r)=E[d\mathbf1_{\{T>r\}}]\ge0\), because both factors are increasing and \(Ed=0\). Global flip symmetry and integration of an odd function give

\[
b_\theta=2\theta\int_0^\infty\operatorname{sech}^2(\theta r)B(r)\,dr
\le2\theta\int_0^\infty B(r)\,dr
=\theta E(dT).
\]

All quantities are bounded on the finite forest. Combining (LF18)–(LF19) proves (LF4).

For the aligned statistic \(a_i=u_i^2s_i/\sqrt A\), put \(v_i=u_is_i/\sqrt A\). Then \(\|v\|_2=1\), \(a=D_uv\), and \(\operatorname{Var}(T)=v^TMv\le1\). The parity-only identity [LC2](batch10-logistic-source-covariance.md) gives

\[
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta
\le (2\theta^2-1)\delta.
\tag{LF20}
\]

This proves (LF5). The argument never asserts a posterior lattice condition. It establishes the covariance for the actual original source pair despite that condition being unavailable for general scalar observations.

## 7. An explicit nonnegative probe captures a fraction of the entire deficit

The positive charge in (LF13) supplies a canonical linear statistic, using the full finite forest:

\[
a_*:=\frac{c^{-1}p}{\sqrt{\mathcal E}}\ge0,
\qquad T_*:=a_*^Tq.
\]

It has variance one, and

\[
E(dT_*)=\frac{\sqrt{\mathcal E}}{C}.
\]

Cauchy–Schwarz shows that this statistic maximizes \(E(dT)\) over all real linear statistics of variance at most one. The maximum remains attained when the coefficients must be nonnegative, precisely because (LF13) proved that sign. Thus the linear-response optimum lies between \(\sqrt\delta\) and \(\sqrt{2\delta}\).

To convert this optimum into a bounded observation, the third coefficient can be bounded without an auxiliary diagonal weight matrix. Let any \(a\ge0\) satisfy \(a^Tca=1\), set \(T=a^Tq\), and put \(\ell=E(dT)\). The reviewed first-root inequality [DL9](allocation-directional-laplace.md), including repeated indices, gives

\[
E(X\sigma_i\sigma_j\sigma_k)
\le F_iG_{jk}+F_jG_{ik}+F_kG_{ij}.
\]

Square this nonnegative bound and sum with \(a_i a_j a_k/C\). For the finite positive-semidefinite matrix \(B=G^{1/2}D_aG^{1/2}\) and unit vector \(e=G^{1/2}w/\sqrt C\), the resulting explicit expression is

\[
0\le E(dT^3)
\le3\operatorname{Tr}(B^2)e^TBe+6e^TB^3e
\le9\ell.
\tag{LF21}
\]

Indeed \(\operatorname{Tr}(B^2)=a^Tca=1\), \(B\succeq0\) implies \(\|B\|_{\mathrm{op}}\le1\), and \(e^TBe=\ell\). This is the same coefficientwise mechanism as DL/LD, with its first source coefficient retained instead of replaced by a larger bound. The three square terms produce the first term in (LF21), and the six cross terms produce the second, so no analytic-series coefficient comparison is being inferred from a pointwise exponential inequality.

The tail identity from Section 6 and \(\operatorname{sech}^2x\ge1-x^2\) now give
\(b_\theta\ge\theta\ell-\theta^3E(dT^3)/3\ge\theta(1-3\theta^2)\ell\).
Apply this to \(T_*\), and combine with (LF19) and (LF2). Its fixed \(\theta=1/3\) observation satisfies

\[
\boxed{\quad
\frac4{81}\delta
\le\frac4{81}\frac{\mathcal E}{C^2}
\le b_{*,1/3}^2
\le\frac19\frac{\mathcal E}{C^2}
\le\frac29\delta.
\quad}
\tag{LF22}
\]

It has exactly constant observed common mode \(E(m\mid Y)=1\), by parity, and captures a fixed fraction of the original fourth deficit through the squared odd output mean. The explicit probe depends on the forest and the original source; it is not being identified with the diagonal-weight aligned probe for an arbitrary given \(u\). Both probes retain their own normalizations, and (LF3)–(LF5) already cover the latter.

## 8. Scope and the next graph-dependent quantity

The proof concerns every finite free forest, including nonregular trees, unequal couplings and sources on arbitrary internal and boundary vertices. Multiple components cause no difficulty: \(K\), \(\mathcal E\), and \(\mathcal Q\) add before dividing by the single full-source denominator \(C^2\). An isolated source spin is included, and components carrying no source contribute zero. No assumption about a moment threshold, a thermodynamic phase, or a uniform source was used.

This is also a source-specific result. The nonnegative charge in (LF13), the positive remainder in (LF16), and the physical identification (LF11) use the original nonnegative linear Ising source. They do not extend the stronger assertion for arbitrary odd bounded observations: the already proved finite-path \(\operatorname{sign}d\) counterexample remains intact.

The critical cubic graph contains cycles. It has neither the tree four-point identity (LF8) nor the sparse precision formula (LF12). Restricting to a spanning tree changes its spin law, correlations, source variance, deficit and observation normalization. Monotonicity of two-point functions under adding edges does not compare the ratio in (LF2). Therefore no transfer from this forest theorem to the prescribed full critical model is asserted.

The exact forest cancellation suggests a concrete next quantity: control the loss of the inequality

\[
(F^2)^T(G\circ G)^{-1}(F^2)
\le -\kappa_4(X)
\tag{LF23}
\]

when cycles are present, or a corresponding localized version suited to the actual observation window. Equation (LF23) is proved here only on forests. No sign for a general cycle correction, and no sufficient bound for the critical cubic correction, has been established.

## 9. Provenance and verification boundary

The independent-edge tree representation, four-source cancellation, precision identity, positive charge, exact difference, the bound (LF2), and the resulting canonical nonnegative probe were derived in this batch. The predecessor's regular-tree moment-threshold formulas are not proof inputs. The one-variable logistic tail bounds, third-coefficient mechanism and the output covariance identity are inherited, explicitly identified inputs from B10 and DL/LD; their short derivations with the source coefficient retained are included to keep the application self-contained.

The coordinator suggested considering a genuinely universal forest-source comparison after the full-graph route remained unresolved. No formula or proof of (LF2) was supplied in that suggestion. The development update describing (LF11)–(LF16) was subsequently sent to the coordinator. These interactions are development provenance and do not count as independent review.

No external literature theorem beyond the unit's already reviewed allocation inputs is newly adopted. A bounded literature search located standard four-point bounds and a historical Aizenman–Graham reference, but did not supply the inequality proved here; one attempted historical primary PDF retrieval was blocked. No search snippet is a proof premise, and no historical novelty claim is made.

Independent full review of LF1–LF23 and the forest scope is pending. No computational check or review label is substituted for the explicit proof above.
