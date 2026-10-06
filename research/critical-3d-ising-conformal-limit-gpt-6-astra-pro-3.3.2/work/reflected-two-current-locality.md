# Independent audit of the reflected two-current screen and its diagonal consequence

Research date: 2026-10-06 UTC. Reviewer: radial_batch16, independent unit 3.3.2. This audit was requested after the published single-vacuum folding estimate was checked. Its purpose is to determine the actual strength of a previously retained peer finite theorem. All peer units and old own manuscripts remain read-only. This file does not change an earlier claim or silently replace a source.

## 1. Finding and provenance

The retained reflected screen does include the coincident-label case. In that case the sourced color is another vacuum color, its two-point normalizer is exactly one, and the screen controls the positive-support component of the two original independent vacuum currents.

The finite argument in the two underlying peer manuscripts passes independent reconstruction. It gives

\[
\mathbf P^{\varnothing,\varnothing}_{\beta_c}
\!\left(0\longleftrightarrow\partial\Lambda_r
\text{ in }n_1+n_2\right)
\le 12G(2re_1)\le C/r
\quad(d=3).
\tag{RS1}
\]

This is a deduction from the peer's proved finite inequality, with the limiting passage supplied below. It is not a claim that Duminil-Copin–Panis 2404.05700v2 proved a double-current arm estimate. That paper's previously used reflected-current identity concerns one vacuum current.

The exact retrieved source chain is:

* Pro native-component-finite-volume-localization.md at commit b9f89a746ec93a45897366370e86a1d2cbf63a2c, blob 7884d5518d30a644b4882b25fff05251cf61dc5a, especially sections 2–4. Its complete 369-line text was read.
* Predecessor reflected-current-screen.md at commit 52f0157c128abeb6454e63df2eb7f0e2f3dd578a, blob 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706. Its complete 375-line text was read.
* Predecessor current-hit-prediction.md at the same commit, blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da. Its complete 474-line text was read, including its diagonal convention and signed-field proof.
* The Pro input manifest, blob bc60fdba0939ff01838ab29786897266de304f39, identifies those exact predecessor versions. It was read completely.

The downloaded copies have been verified against their Git blob identities. A transient extra trailing newline from the text-writing tool was removed only from the new scratch copies after confirming that the resulting bytes match the fetched blob. No repository file was changed.

## 2. Exact source normalization and component coefficient

Work on a finite graph V with nonnegative finite couplings and zero field. For an induced set U use the normalized spin partition

\[
Z_U(h;A)=2^{-|U|}\sum_{\sigma_U}
\sigma_A
\exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
\quad Z_U(h)=Z_U(h;\varnothing).
\tag{RS2}
\]

Then Z_U(0) equals the sourceless integer-current partition, with every factorial retained. No power of two remains to be canceled upon deleting vertices.

For labeled x,y set A_{xy}=\{x\}\triangle\{y\}. Define the unnormalized hit mass

\[
H_{xy}(B)=
\frac{1}{Z_V^2}
\sum_{\substack{\partial n_1=A_{xy}\\\partial n_2=\varnothing}}
w(n_1)w(n_2)\,
\mathbf1_{\{C_x(n_1+n_2)\cap B\ne\varnothing\}}.
\tag{RS3}
\]

Its avoidance complement K_{xy}(B) has the complementary indicator. Therefore

\[
H_{xy}(B)+K_{xy}(B)=G_V(x,y).
\tag{RS4}
\]

For G_V(x,y)>0, the normalized probability is H_{xy}/G_V(x,y). For x=y, A_{xx}=\varnothing and G_V(x,x)=1; hence H_{xx} itself is the double-vacuum probability. The marked vertex is retained after parity cancellation. It is not deleted from the experiment.

Let W_{xy}(C) be the sum of w(n_1)w(n_2) over currents on the induced graph C with those same source sets and connected union support on C. The labels belong to C, including when they coincide. W_{xx}(\{x\})=1. Decomposition by the full original marked component gives

\[
K_{xy}(B)=
\sum_{\substack{C\subset V\setminus B\\x,y\in C}}
W_{xy}(C)\left(\frac{Z_{V\setminus C}}{Z_V}\right)^2.
\tag{RS5}
\]

Both colors vanish on every crossing edge. The two exterior partition factors are indispensable; replacing the square by one factor would describe a different law.

## 3. Signed-field identity checked at coincident labels

For arbitrary real h on an induced finite set D,

\[
Z_D(h)^2\operatorname{Cov}_{D,h}(\sigma_x,\sigma_y)
=
\sum_{\substack{C\subset D\\x,y\in C}}
W_{xy}(C) Z_{D\setminus C}(h)^2.
\tag{RS6}
\]

The following reconstruction checks the possible signed-ghost issue explicitly.

Add one ghost g with coupling h_i on edge ig. Expanding every exponential is absolutely convergent, dominated by the finite expansion with |h_i|. At each fixed total current the sign is the product of the ghost-edge signs raised to their total counts; switching the two colors leaves this sign unchanged. Thus finite switching applies as a signed algebraic identity. No signed probability measure is introduced.

Subtract the current sum with color boundaries \{x,g\},\{y,g\} from the sum with boundaries A_{xy},\varnothing. The switch identifies the former with the latter restricted to x connected to g. The remaining term is exactly

\[
\sum_{\partial n_1=A_{xy},\,\partial n_2=\varnothing}
w(n_1)w(n_2)\mathbf1_{\{x\not\leftrightarrow g\}}.
\]

For x=y, the first source assignment is \varnothing,\varnothing and the subtracted assignment is \{x,g\},\{x,g\}. The left side is Z_D(h)^2(1-m_x(h)^2), with factor one. A singleton marked component contributes W_{xx}(\{x\})Z_{D\setminus\{x\}}(h)^2 exactly as in (RS6).

On ghost avoidance, the marked component C lies in D. Its internal couplings are the original nonnegative ones, giving W_{xy}(C). All crossing counts vanish. The remaining signed sum factors as the positive square Z_{D\setminus C}(h)^2. This proves (RS6), including coincident labels and mixed-sign fields. The field is restricted to the complement; no field of a removed spin is inserted.

## 4. Reflection, the squared boundary law, and Walsh comparison

Suppose

\[
V=D\sqcup B\sqcup\theta D,
\]

where \theta fixes B pointwise, preserves couplings, and there are no edges directly joining the two strict halves. These are the complete geometric assumptions of the finite screen. They contain no dimension restriction.

For boundary spins \eta on B, write

\[
q_\eta=2^{-|B|}e^{H_B(\eta)},\quad
h_i^\eta=\sum_{b\in B}J_{ib}\eta_b,\quad
Z(\eta)=Z_D(h^\eta),\quad Z_0=Z_D(0).
\]

The exact boundary marginal is

\[
Z_V=\sum_\eta q_\eta Z(\eta)^2,
\qquad
\mu_B(\eta)=\frac{q_\eta Z(\eta)^2}{Z_V}.
\tag{RS7}
\]

The square is required because there are two reflected halves. Conditional means in the reflected half agree after applying \theta, so

\[
Q:=E_{\mu_B}[m_x(\eta)m_y(\eta)]
=G_V(x,\theta y).
\tag{RS8}
\]

There is no square root in this identity. On the diagonal, Q=E m_x(\eta)^2=G_V(x,\theta x).

For C\subset D let

\[
r_C(\eta)=\frac{Z_{D\setminus C}(h^\eta)}{Z_D(h^\eta)},
\qquad
r_{C,0}=\frac{Z_{D\setminus C}(0)}{Z_D(0)}.
\]

For an induced U\subset D set p_U(\eta)=Z_U(h^\eta)/Z_U(0). Its exact boundary-edge expansion is

\[
p_U(\eta)=
\prod_{e\in E(U,B)}\cosh J_e
\sum_{F\subset E(U,B)}
\left(\prod_{e\in F}\tanh J_e\right)
\langle\sigma_{\partial_UF}\rangle_{U,0}\,
\eta_{\partial_BF}.
\tag{RS9}
\]

Every coefficient in the Walsh basis is nonnegative. In the expansion of p_D, retain exactly those F using only E(U,B). Zero-field GKS domain monotonicity increases their old correlations. Additional boundary edges contribute cosh factors at least one, and the omitted subsets have nonnegative coefficients. Therefore p_D-p_U has nonnegative Walsh coefficients.

Products of Walsh monomials cancel repeated signs by symmetric difference, preserving coefficient nonnegativity. Every moment under the bare zero-field boundary weight q is nonnegative by GKS. Hence

\[
\sum_\eta q_\eta p_U(\eta)(p_D(\eta)-p_U(\eta))\ge0.
\]

Substitute U=D\setminus C and use (RS7):

\[
E_{\mu_B}r_C^2\le r_{C,0}E_{\mu_B}r_C.
\tag{RS10}
\]

This is an averaged inequality under the squared boundary weight. Neither r_C nor a partition ratio in an arbitrary signed field is asserted pointwise monotone under deletion. Using such a pointwise assertion would invalidate the proof, but the actual proof does not do so.

## 5. The three decompositions and the finite screen

Put g=G_V(x,y) and g_0=G_D(x,y). The common internal coefficient W_{xy}(C) is unchanged when C is viewed inside D or V. Equations (RS5)–(RS7) give

\[
\begin{aligned}
g-Q&=\sum_C W_{xy}(C)E r_C^2,\\
K_{xy}(B)&=\sum_C W_{xy}(C)(E r_C)^2,\\
g_0&=\sum_C W_{xy}(C)r_{C,0}^2.
\end{aligned}
\tag{RS11}
\]

For the middle line, E r_C=Z_{V\setminus C}/Z_V: removing C changes one half partition to Z_{D\setminus C}(h^\eta), leaving the reflected half at Z_D(h^\eta). The vertex normalization in (RS2) makes this identity exact.

The first line of (RS11) is nonnegative. Apply (RS10), then Cauchy–Schwarz:

\[
0\le g-Q
\le\sum_CW_{xy}(C)r_{C,0}E r_C
\le\sqrt{g_0K_{xy}(B)}.
\tag{RS12}
\]

When g_0>0, GKS gives g_0\le g, so

\[
\boxed{
H_{xy}(B)
\le g-\frac{(g-Q)^2}{g_0}
\le 2Q-\frac{Q^2}{g}
\le2G_V(x,\theta y).
}
\tag{RS13}
\]

When g_0=0, every r_{C,0} is strictly positive, so the last nonnegative sum in (RS11) forces all W in that sum to vanish. Then g-Q=K=0 and H=Q=g. No zero denominator is used.

In particular, for x=y,

\[
g=g_0=1,\qquad
\boxed{
\mathbf P_V^{0,0}(C_x\cap B\ne\varnothing)
\le2G_V(x,\theta x)-G_V(x,\theta x)^2.
}
\tag{RS14}
\]

Thus the coincident-label specialization really is stronger than the separate single-vacuum folding estimate. It is not restricted to a native odd component. It controls the full positive support of the sum of two original vacuum currents.

## 6. Fixed-cylinder passage to the critical lattice

Take the homogeneous nearest-neighbor model on Z^d and a coordinate vertex plane H=\{z_i=r\}. Free finite domains symmetric about this plane satisfy the geometry of section 4. For each such domain, (RS14) bounds the full plane-hit event by 2G_V(0,2re_i), and the latter is at most the full free-state value 2G(2re_i).

Only an ordinary first-exit event will be passed to the limit. If the component of 0 in n_1+n_2 reaches \partial\Lambda_r, choose a positive path stopped at its first cube-boundary vertex. It hits one of the 2d faces. For each face, this event is determined by finitely many support indicators inside the fixed cube and is contained in that face's full plane-hit event.

There is also a direct spin formula validating this passage without presuming convergence of any full component. For a finite edge set F and A_{xy}=\{x\}\triangle\{y\},

\[
\begin{aligned}
&G_\Gamma(x,y)\,
\mathbf P_\Gamma^{xy,0}
\bigl((n_1+n_2)|_F=0\bigr)\\
&\quad=
\frac{Z_{\Gamma\setminus F}(A_{xy})}{Z_\Gamma}
\frac{Z_{\Gamma\setminus F}}{Z_\Gamma}\\
&\quad=
\left\langle\sigma_{A_{xy}}
e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_\Gamma
\left\langle e^{-\sum_{e\in F}J_e\sigma_e}\right\rangle_\Gamma .
\end{aligned}
\tag{RS15}
\]

Here \Gamma\setminus F deletes edges and keeps all vertices. The first line denotes the unnormalized mass even when its source normalizer vanishes. At x=y, G_\Gamma(x,x)=1 and the right side is exactly a square.

Inclusion–exclusion expresses every finite pattern of zero and positive total counts through (RS15). Every spin observable on its right is local at fixed F,x,y. Thus free spin exhaustion identifies every fixed support cylinder under the actual limiting pair-current law. All nonnegative current counts were summed; no count cutoff was introduced.

For each face take its own reflection-symmetric free exhaustion and pass that fixed first-exit cylinder. These limiting probabilities are in the same prescribed free state. Only then sum over faces. This yields

\[
\boxed{
\mathbf P^{0,0}_{\beta_c}
(0\leftrightarrow\partial\Lambda_r)
\le4d\,G(2re_1).
}
\tag{RS16}
\]

No common finite law across the different exhaustion sequences is assumed. The common-torus construction of the peer is valid, but is not needed for this direct cylinder consequence. Critical uniqueness for torus limits is likewise not a new premise of (RS16). The ordinary prescribed free-state current limit and its local spin identities suffice.

For d\ge3 the retained native spatial infrared bound gives

\[
\mathbf P^{0,0}_{\beta_c}
(0\leftrightarrow\partial\Lambda_r)\le C_d r^{2-d}.
\tag{RS17}
\]

In dimension three, this is (RS1). It also proves that every fixed double-vacuum component is finite almost surely, with finite logarithmic radius moment. No source cardinality grows during the current-law construction.

## 7. What the recent primary theorem does and does not say

The primary comparison was checked in van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), section 1.2, Theorems 1.13–1.14, and the full displayed proofs in section 6. The event there is exactly the positive support of n_1+n_2 under two independent sourceless currents.

For d>4 their upper and lower bounds both have order r^{2-d}. The r^{-2} exponent in dimensions above six belongs to their FK-Ising result. It creates no conflict with (RS17).

For d=4 their stated double-current upper bound is C log(r)/r^2 and their lower bound is c/[r^2(log r)^4]. They discuss a conjectured positive logarithmic correction. Equation (RS17), if retained after this finite-screen audit, improves that displayed upper bound to C/r^2 and rules out such a positive logarithmic correction. It does not contradict their proved lower bound. A conjecture is not a theorem.

This four-dimensional strength was treated as a specific reason for rechecking every normalization, the diagonal source cancellation, the signed-ghost identity, the Walsh comparison, and the actual reflection statistic. The stronger rate is attributed to the peer finite argument reconstructed in sections 2–5, not to that primary paper. No priority claim or literature-wide completeness claim is made.

The displayed section 6 proofs of the primary were read, including the exploration upper bound and both lower-bound calculations. Their separate imported backbone and domain-choice lemmas were not all freshly audited and are not premises of (RS16)–(RS17).

## 8. A useful finite-source interface with its denominator retained

Let N\ge1 be an integer and let a nonzero w\ge0 be supported in \Lambda_N. Define W=\sum_xw_x and V_w=\langle(\sum_xw_x\sigma_x)^2\rangle, and draw x,y with law w_xw_yG(x,y)/V_w. Conditional on them draw the original sourced current and one independent vacuum on the full lattice. Let C_x denote their full positive-support component. The displayed radii R in this section are integers; real radii follow by the same fixed floor comparisons.

For R\ge2N, the finite screen applies to each face because both labels lie on the same inner side of every face plane. MMS gives G(x,\theta y)\le q(2(R-N)), where q(r)=G(re_1). Passing fixed cylinders as in section 6 and summing with the actual source weights proves

\[
\boxed{
\mathbf P_w(C_x\not\subset\{z:|z|_\infty<R\})
\le\min\left\{1,\frac{12W^2q(2(R-N))}{V_w}\right\}.
}
\tag{RS18}
\]

Repeated pairs x=y remain in the sum with G(x,x)=1. No auxiliary source law replaces the specified one. The native odd component of the sourced color is contained in this full augmented component, so it inherits this upper bound in the correct direction.

For completeness, set T_N=\sum_{z\in\Lambda_{2N}}\sigma_z. Positivity, stationarity, and the retained sliding infrared inequality give

\[
\operatorname{Cov}(M_w,T_N)\ge W\chi_N,\qquad
\operatorname{Var}T_N\le C N^3\chi_N.
\]

Cauchy–Schwarz then yields V_w\ge cW^2\chi_N/N^3. MMS and sliding infrared give q(s)\le C\chi_N/(sN^2) for s\ge N. Substitution in (RS18) gives the original uniform source interface

\[
\boxed{
\mathbf P_w(C_x\not\subset\{|z|_\infty<R\})
\le\min\{1,CN/(R-N)\}.
}
\tag{RS19}
\]

This contraction is an outer spatial localization estimate. For a fixed pair the corresponding normalized bound still contains G(x,y)^{-1}. It does not estimate a root neighborhood containing one source while its partner is outside that neighborhood: that sourced component must reach its partner. Nor does it apply directly to two arbitrary nonempty current source sets.

## 9. Joint total variation for one original vacuum current

The double-vacuum consequence has a further precise use. Let E_{\rm loc} be a finite local edge set with endpoint set A\subset\Lambda_s. Let E_{\rm ext}(R) be the edges not entirely inside \Lambda_R. In one original vacuum current n, consider the two restrictions n_{\rm loc} and n_{\rm ext}.

Take independent original vacuum currents n,n'. In their actual total T=n+n', let C_A be the union of all positive-support components meeting A and let \mathsf G_R=\{C_A\subset\Lambda_R\}. On \mathsf G_R swap the two colors on every edge of C_A; off \mathsf G_R use the identity map. The total, hence the decision to swap and the selected components, stays fixed. Every swapped component has empty source boundary in each color. On a finite graph this is a weight-preserving involution of the exact product current measure.

On \mathsf G_R, the new first local record equals n'_{\rm loc}: any positive local edge has its component in C_A, and a zero local total has zero counts in both colors. The new first exterior record equals n_{\rm ext}, since every edge leaving these complete components has zero total count and all their positive edges lie inside \Lambda_R.

The new first current still has law \mu_0. Couple its local/exterior record with (n'_{\rm loc},n_{\rm ext}), whose law is the product of the two original marginals by independence of n and n'. The records agree on \mathsf G_R. Therefore, with the same TV convention as VC11,

\[
\boxed{
\left\|\mathcal L_{\mu_0}(n_{\rm loc},n_{\rm ext})
-\mathcal L_{\mu_0}(n_{\rm loc})
 \otimes\mathcal L_{\mu_0}(n_{\rm ext})\right\|_{\rm TV}
\le\mathbf P^{0,0}(C_A\not\subset\Lambda_R).
}
\tag{RS20}
\]

For the infinite-law passage, keep this target R fixed. The event \mathsf G_R and the modified counts are determined by finitely many edge counts: first find the components of A using edges inside \Lambda_R, then require every edge leaving those components to have total count zero. All required edges meet \Lambda_R. On \mathsf G_R the swap changes only internal edges of that finite cube; otherwise it changes none. Every finite volume containing these edges has the same involution. Local count convergence therefore passes measure preservation on each cylinder test, and the monotone-class theorem identifies the full pair law. This directly gives the coupling for arbitrary measurable exterior count records. There is no limit of R in this construction, no preliminary assumption of finite infinite-volume components, and no infinite product of current weights.

Translation, the endpoint union bound, and (RS16) yield in d=3, for R>s+2,

\[
\boxed{
\left\|\mathcal L_{\mu_0}(n_{\rm loc},n_{\rm ext})
-\mathcal L_{\mu_0}(n_{\rm loc})
 \otimes\mathcal L_{\mu_0}(n_{\rm ext})\right\|_{\rm TV}
\le\min\left\{1,\frac{C|A|}{R-s-1}\right\}.
}
\tag{RS21}
\]

This is for all integer counts, including arbitrary measurable functions of the complete original exterior. For bounded F,J it implies

\[
|\operatorname{Cov}_{\mu_0}(F(n_{\rm loc}),J(n_{\rm ext}))|
\le \frac{C\|F\|_\infty\|J\|_\infty|A|}{R-s-1},
\tag{RS22}
\]

after absorbing the factor two associated with bounded tests and this TV convention.

Appending an independently sampled spectator current and fixed source record, and applying measurable maps to its record and the vacuum exterior, preserves this comparison. Reweighting by the surplus selection is a different operation; its density can read the total connections changed by the swap. No selected-law factorization or sourced-current mixing theorem is asserted by (RS20).

## 10. Relevance to the original radial flow

The audited screen supplies a quantitative full-count vacuum locality statement and an outer localization interface for one sourced current plus one vacuum. These are actual-model consequences with explicit normalizers. They are stronger than merely knowing that a fixed vacuum component is finite.

They do not directly change the residual

\[
\operatorname{Cov}_{\Pi_{N,z}}
\left(a_N(U),b_{U,s}\mathbf1_{\mathsf F_{U,d}}\right).
\]

Here the macroscopic source position is part of the random source record, and the second factor reads the total of two currents whose source sets are generally both nonempty. A current rooted at U with its partner outside the window necessarily has an arm. The useful small probability in (RS20) is a double-vacuum arm; it cannot be substituted for that forced sourced connection.

The existing conditional-color localization of VC keeps the total-source base marginal unchanged and hence leaves this residual exactly invariant. The new vacuum joint-TV comparison changes a different marginal and does not, without an additional source-response identity, identify a contraction of that base. Fixed pure-power normalization, full-sequence convergence, persistent non-Gaussianity and conformal covariance remain open.

This audit uses analytical finite identities. No mathematical program, source sampling, graph enumeration, current-count truncation, or simulation was run. Python via uv was used only to save and verify source-byte metadata. Third-reader review is requested specifically because the four-dimensional consequence is stronger than the displayed primary upper bound.
