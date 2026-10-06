# Root review of quadratic annular source comparison

Written 2026-10-06. This is a complete root review of [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md). The root read the entire frozen author file and independently reconstructed the component-record gains, coloured switches, ordered-chain normalization, selected-scale sums, and infinite-volume argument. The root also supplied checks during the derivation; this collaboration is disclosed and is not counted as an additional external certification.

| Reviewed author object | Frozen value |
| --- | --- |
| Bytes / lines | 22695 / 522 |
| SHA256 | 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c |
| Git blob | 69250e88477e475c0659aa22615b92fb5910a8e0 |

**Verdict: accepted as stated; no author revision required.** The annular contribution to the actual critical exterior source comparison is bounded by the inverse number of selected regular scales. Its separate outer-current escape term retains a potentially growing source prefactor. The proof supplies no rate for that tail when the inner and outer radii grow together, and no first-order conformal estimate.

No mathematical checker, enumeration, or truncated-current experiment was executed. Local computation was limited to reading and recording byte-level identifiers. The initial two sections below were independently derived before the full author draft; the remaining sections complete the final-file audit.

## 1. Conventions and the bounded exterior insertion

On a finite connected graph with positive ferromagnetic couplings, put

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
\mu_A=Z_A^{-1}w(n)\mathbf1_{\{\partial n=A\}},
\quad G_{ab}=Z_{ab}/Z_0.
\]

The connected component always refers to positive support of the complete integer sum. In particular an edge of positive even multiplicity is present. Sources at a shared vertex are combined separately in each current; their overlap is not deleted from either source normalizer.

Fix vertices \(a,b,p,v\), and first fix an arbitrary deterministic current \(m\). Define

\[
D(m)=
E_{\mu_{ab}}\mathbf1_{\{b\leftrightarrow v\text{ in }n+m\}}
-E_{\mu_0}\mathbf1_{\{b\leftrightarrow v\text{ in }n+m\}}.
\tag{R1}
\]

**The conditional sign is nonnegative.** To see it without a general association assertion, explore the complete component record \(S\) of \(v\) under the second expectation. If \(b\notin S\) and \(a\notin S\), changing the source set of the random color from zero to \(ab\) changes its record weight by

\[
r_{ab}(S)=\frac{G_{ab}(G\setminus S)}{G_{ab}(G)}\le1.
\tag{R2}
\]

All crossing counts in the random color are zero, and the deterministic color has no crossing edge on a permitted record. The internal partition is unchanged, and (R2) retains the full outside source partition. If \(a\in S\) while \(b\notin S\), that record has zero weight under \(\mu_{ab}\), since its sourced color connects \(a,b\). Set \(r_{ab}(S)=0\) for this case. Summing the weights of all records missing \(b\) proves \(D(m)\ge0\).

This argument also explains why the auxiliary target \(\{a,b\}\) may be used: it equals the target \(b\) under the sourced color, but can be larger under a vacuum color. The possible vacuum component containing \(a\) must not be omitted; it is exactly the case where the ratio in (R2) is zero.

Now take \(m\sim\mu_{bp}\). For any \(0\le F(m)\le1\),

\[
0\le J(F):=E_{\mu_{bp}}[F(m)D(m)]\le J(1).
\tag{R3}
\]

The fact that \(F\) can depend on the individual \(bp\) color follows from the pointwise sign (R1). No total-current measurability of \(F\) is needed in (R3).

The sharp bound on \(J(1)\) has an equally explicit record proof. Under \(\mu_0\otimes\mu_{bp}\), a component record \(S\) missing \(b\) also misses \(p\), because the \(bp\) color joins them. Its weight relative to the same vacuum double-current record is

\[
\frac{G_{bp}(G\setminus S)}{G_{bp}(G)}\le1.
\]

Multiply this domination by the nonnegative factor \(1-r_{ab}(S)\) from (R2), and sum all records missing \(b\). It gives

\[
\begin{aligned}
J(1)
&\le Q^{0,0}(b\not\leftrightarrow v)
-Q^{ab,0}(b\not\leftrightarrow v)\\
&=Q^{ab,0}(b\leftrightarrow v)
-Q^{0,0}(b\leftrightarrow v)\\
&=\frac{G_{av}G_{bv}}{G_{ab}}-G_{bv}^{\,2}.
\end{aligned}
\tag{R4}
\]

Both last probabilities are complete-current switching identities. The expression is nonnegative by GKS. A weaker upper bound obtained by dropping the negative square is also valid.

The unweighted inequality in (R4) is already contained in Aizenman–Duminil-Copin, Proposition A.3, equation (A.13), after relabeling. The primary text and its proof, equations (A.12)–(A.18), were reopened and read at [arXiv:1912.07973v4, Appendix A.2](https://arxiv.org/html/1912.07973v4#A1.SS2). Some displayed intermediate labels in that proof are not aligned with its initial vertices; the record derivation above uses a single consistent set of vertices and does not rely on those labels. The bounded-color insertion in (R3) needs the additional conditional sign, and is kept distinct from simply quoting the unweighted proposition.

## 2. Exterior-preserving colored switching

Let \(E_{\mathrm{out}}\) be a specified edge set and put

\[
Q=\mu_{xp}\otimes\mu_0,
\qquad Q'=\mu_{xz}\otimes\mu_{zp},
\qquad a_{x,p}(z)=\frac{Z_{xz}Z_{zp}}{Z_{xp}Z_0}
=\frac{G_{xz}G_{zp}}{G_{xp}}.
\]

For the fixed total current \(N\), define \(\mathcal G(N)\) as existence of a subcurrent \(k\le N\) with

\[
\partial k=\{z,p\},\qquad k=N\text{ on }E_{\mathrm{out}}.
\tag{R5}
\]

For an exterior function \(0\le F\le1\) of the indicated individual color, and a nonnegative total-current function \(H(N)\), the exact finite identity is

\[
E_Q[\mathbf1_{\{x\leftrightarrow z\}}H(N)F(n_1)\mathbf1_{\mathcal G}]
=a_{x,p}(z)E_{Q'}[H(N)F(n_2)\mathbf1_{\mathcal G}].
\tag{R6}
\]

Here \(F(n_1)\) means evaluation on \(n_1|_{E_{\mathrm{out}}}\), and analogously for the second color on the right. The event \(\mathcal G\) itself already forces \(x\leftrightarrow z\) under \(Q\), by component parity; the indicator in (R6) makes the unrestricted switching comparison explicit.

To prove (R6), label all strands of the fixed total \(N\). Choose a strand subset realizing (R5), using only \(N\) and a deterministic ordering of its labels. Toggle the colors of all those strands. Their boundary changes the two sources from \((xp,0)\) to \((xz,zp)\). On every exterior edge all strands toggle, so the old first-color exterior counts are precisely the new second-color exterior counts. Inside the graph the same involution preserves \(N\), \(H\), and \(\mathcal G\). Counting all labeled allocations with their factorial factors gives (R6); the full ratio of source partitions is \(a_{x,p}(z)\).

The unrestricted total-current switching lemma gives the identical mass for the two omitted pieces:

\[
E_Q[\mathbf1_{\{x\leftrightarrow z\}}H(N)\mathbf1_{\mathcal G^c}]
=a_{x,p}(z)E_{Q'}[H(N)\mathbf1_{\mathcal G^c}].
\]

Each omitted piece with its additional \(F\) lies between zero and this common value. Therefore

\[
\left|
E_Q[\mathbf1_{\{x\leftrightarrow z\}}H(N)F(n_1)]
-a_{x,p}(z)E_{Q'}[H(N)F(n_2)]
\right|
\le a_{x,p}(z)E_{Q'}[H(N)\mathbf1_{\mathcal G^c}].
\tag{R7}
\]

Only one copy of the omitted mass is required. This bound does not treat the original colored \(F\) as a function of \(N\).

Under \(Q'\), let \(C_x\) be the source component in the \(xz\) color alone. If it carries no positive count on an edge of \(E_{\mathrm{out}}\), a witness for (R5) is the entire \(zp\) color plus all components of the \(xz\) color that carry a positive count on an observed edge. Every added component is sourceless. This is a subcurrent of \(N\), has boundary \(zp\), and equals \(N\) on every exterior edge. Consequently the failure in (R7) is bounded by the escape of this one finite-source component. Other components of the two colors are allowed to intersect. An observed edge with zero count requires no addition; this is the precise meaning of touching an observed edge in this construction.

The intended infinite-volume use should pass the resulting finite inequalities for cylinder exterior tests and fixed marker coefficients through free-box exhaustion before extending to all exterior tests. A fixed component-exit event is measurable in a finite box up to its first exit. There is no need to perform one formal switch of infinitely many labeled strands or assign a product of weights to it.

## 3. The ordered double insertion and every normalization

Use the author's marker sets \(\mathcal A_k\) and put

\[
a_x(z)=\frac{G_{xz}G_{zp}}{G_{xp}},\qquad
A_x(k)=\sum_{z\in\mathcal A_k}a_x(z),\qquad
U_k=A_x(k)^{-1}\sum_{z\in\mathcal A_k}I_z,
\quad I_z=\mathbf1_{\{x\leftrightarrow z\}}.
\]

For \(k<l\), the first use of (R7) transfers the exterior observable to the \(zp\) color and preserves \(I_{z'}\) as a function of the total current. Under the split law the \(xz\) color forces \(x\leftrightarrow z\), so this indicator becomes \(z\leftrightarrow z'\). Apply (R3) to replace the other color by a vacuum while retaining the whole \(zp\) color and its exterior observable. The second use of (R7), now for the pair \((z,p)\) and marker \(z'\), transfers the exterior observable to \(\mu_{z'p}\). These steps give

\[
\begin{aligned}
Q_x[I_z I_{z'}F]
={}&a_x(z)a_{z,p}(z')\mu_{z'p}(F)
+a_x(z)J(F)+\varepsilon_1+a_x(z)\varepsilon_2,\\
a_x(z)a_{z,p}(z')
={}&\frac{G_{xz}G_{zz'}G_{z'p}}{G_{xp}}.
\end{aligned}
\tag{R8}
\]

Here

\[
|\varepsilon_1|
\le a_x(z)Q^{xz,zp}(z\leftrightarrow z',\mathcal G_z^c)
\le a_x(z)\rho_M(N),
\quad
|\varepsilon_2|\le a_{z,p}(z')\rho_M(N).
\tag{R9}
\]

All pairs in these escape probabilities have their two sources in \(\Lambda_M\). The one-source-pair current used in the second switch is \(\mu_{zz'}\), so it is covered by exactly the same \(\rho_M(N)\). There is no independent third current in the comparison of the two-hit event.

At \(F=1\), both switching remainders vanish by the unrestricted switching lemma. The positive excess \(a_x(z)J(1)\) remains. This distinction is necessary for the exact chain-mass identity.

With \(U=L^{-1}\sum_kU_k\), define the chain measure \(\mathcal C_x\), its mass \(c_x\), the same-scale mass \(d_x\), and the ordered positive excess \(\eta_x\) as in the author. Directly expanding the square gives

\[
Q_x U^2=c_x+d_x+\eta_x.
\tag{R10}
\]

For a bounded exterior observable, summing the first error in (R9) produces

\[
\frac{2\rho_M(N)}{L^2}
\sum_{k<l}\frac{|\mathcal A_l|}{A_x(l)}
\le B_x\rho_M(N),\qquad
B_x=\max_l\frac{|\mathcal A_l|}{A_x(l)}.
\]

Summing the second produces \(c_x\rho_M(N)\). Both the same-scale contribution and \(J(F)\) are nonnegative and bounded by their masses at \(F=1\). Therefore

\[
|Q_x[U^2F]-\mathcal C_x(F)|
\le d_x+\eta_x+(B_x+c_x)\rho_M(N).
\tag{R11}
\]

This verifies the author's equation (27) including its coefficient. Absorbing \(B_x\) into a constant independent of \(M\) would not be justified.

## 4. Regular scales, the same-scale bound, and summability

The root reopened and read [Panis v1, Definition 5.2, Theorem 5.3, and Lemma 5.4](https://arxiv.org/html/2406.15243v1#S5), together with [ADC v4, Remark 6.5 and Proposition 6.6](https://arxiv.org/html/1912.07973v4#S6.SS2). The proof uses Panis's numbering: P3 is susceptibility growth, while P4 is a factor-two fall of the two-point function sufficiently far beyond a regular radius. The retained scales are indexed by their order in the selected list. No estimate in the review assumes that every intermediate dyadic scale is regular.

Put \(g_k=G_{0,R_ke_1}\). Since \(x\in\Lambda_n\), \(R_k\ge m\ge2dn\), and the retained radii are sufficiently separated, P1 puts the vectors \(z-x\), \(z'-x\), and \(z'-z\) in their appropriate regular annuli. In particular

\[
G_{xz}\asymp g_k,
\qquad G_{xz'}\asymp G_{zz'}\asymp g_l
\quad(k<l).
\]

The definition of \(\mathcal A_l\) gives the one-sided comparison
\(G_{z'p}/G_{xp}\ge c\), and therefore

\[
A_x(l)\ge c\sum_{z'\in\mathcal A_l}G_{xz'}.
\tag{R12}
\]

Only this lower comparison is used; the far point \(p\) is not assumed regular.

Combining (R4) and (R12), with the negative square in (R4) dropped for an upper estimate, gives

\[
\begin{aligned}
\frac{\sum_{z,z'}a_x(z)J(1)}{A_x(k)A_x(l)}
&\le \frac1{A_x(k)A_x(l)}
\sum_{z,z'}a_x(z)\frac{G_{xz'}G_{zz'}}{G_{xz}}\\
&\le C\frac{g_l}{g_k}.
\end{aligned}
\tag{R13}
\]

P4 at each retained lower radius, with the fixed separation larger than its constant, gives \(g_{k+1}\le g_k/2\). Hence

\[
\sum_{k<l}\frac{g_l}{g_k}
\le\sum_{k<l}2^{-(l-k)}\le L,
\qquad \eta_x\le C/L.
\tag{R14}
\]

This includes the adjacent indices \(l=k+1\). Sparse gaps between the original dyadic exponents do not enter the exponent on the right of (R14).

### 4.1 An explicit admissible sector

The same-scale estimate needs \(|\mathcal A_k|\ge cR_k^d\), not merely nonemptiness. This is the content used from ADC Remark 6.5. A direct version with conservative constants verifies it here. By a lattice symmetry assume \(p_1=|p|_\infty>0\). For a radius \(R\), take integer \(z\) with

\[
\frac{3R}{2}\le z_1\le2R,
\qquad |z_j|\le\frac{R}{4d}\quad(j>1).
\tag{R15}
\]

For every \(y\in\Lambda_{R/d}\),

\[
z_1-y_1\ge\frac{3R}{2}-\frac Rd
>\sum_{j>1}|z_j-y_j|.
\]

Also \(p_1-z_1\ge0\) under the assumed outer separation. The MMS cone inequality, proved by successive reflections in the footnote to ADC (6.17), therefore gives \(G_{p-y}\le G_{p-z}\). Thus the sector (R15) lies in \(\mathcal A_p(R)\), and it contains at least \(cR^d\) vertices, with integer rounding absorbed into the constant. This checks the admissible-cardinality input without needing the far point to belong to a regular scale.

### 4.2 The diagonal includes repeated markers

The finite two-chain inequality ADC (A.11), ordering \(z,z'\) so that \(G_{zp}\le G_{z'p}\), bounds the two-hit probability by

\[
C G_{zz'}a_x(z').
\]

This remains a valid upper bound at \(z=z'\), with \(G_{zz}=1\); the repeated-marker contribution is not removed. For fixed \(z'\), sum over \(z\) using \(\sum_zG_{zz'}\le\chi_{4R_k}\). P3 bounds \(\chi_{R_k}\) by a constant times the mass in the annulus from \(R_k\) to \(2R_k\). P1 controls that annulus and the remaining annulus out to \(4R_k\). As a result

\[
\chi_{4R_k}\le C R_k^d g_k,
\qquad
A_x(k)\ge cR_k^dg_k,
\]

where the second bound uses (R12) and (R15). Summing the other marker now gives \(Q_xU_k^2\le C\), and consequently \(d_x\le C/L\). This independently verifies the entire same-scale budget, rather than applying a separated-marker estimate to it.

### 4.3 Variance and a positive chain mass

For the ordered chain term, the ratio to \(a_x(z)a_x(z')\) is

\[
\frac{G_{xp}}{G_{zp}}\frac{G_{zz'}}{G_{xz'}}
\le1+C\frac{R_k}{R_l}.
\tag{R16}
\]

The first factor has the required upper bound from the inner marker's admissibility; the second follows from P2 at the outer radius. Since \(|p|\) exceeds \(2dM\), the smaller additional error \(R_k/|p|\) is absorbed by \(R_k/R_l\). Summing (R16), (R13), and the diagonal proves

\[
Q_x(U-1)^2\le C/L,
\qquad Q_xU=1.
\tag{R17}
\]

Thus the variance estimate also has a complete derivation from the finite two-hit bounds used here. From (R10),

\[
|c_x-1|\le Q_x(U-1)^2+d_x+\eta_x\le C/L.
\tag{R18}
\]

For sufficiently large \(L\), \(c_x\ge1/2\); the normalized second mixture is therefore a probability measure. For bounded smaller \(L\), the final comparison follows from \(\mathrm{TV}\le1\) after increasing the constant multiplying \(1/L\). The theorem does not divide by the zero chain mass when \(L=1\).

## 5. The quadratic correction and both root normalizations

For \(V=2U-U^2\),

\[
\mu_{xp}(F)-Q_x[VF]
=Q_x[(U-1)^2F].
\tag{R19}
\]

This is an exact signed identity. Since \(0\le F\le1\), its error is at most the variance (R17). The proof never claims \(V\ge0\).

The first-marker mixture \(\Pi_x^{(1)}\) has mass one. Let \(\Pi_x^{(2)}=\mathcal C_x/c_x\). Combining the single-switch bound, (R11), (R18), and (R19) gives exactly

\[
\left|\mu_{xp}(F)-[2\Pi_x^{(1)}(F)-\Pi_x^{(2)}(F)]\right|
\le2\{Q_x(U-1)^2+d_x+\eta_x\}
+(2+B_x+c_x)\rho_M(N).
\tag{R20}
\]

The unit mass of the signed approximation follows from the coefficients \(2,-1\), but positivity is not required. The \(C/L\) error has been obtained before taking an absolute value of a first-order fluctuation.

The mixture comparison also keeps every source normalizer. Put \(h=|x-x'|/m\) and \(S_x(k)=\sum_zG_{xz}G_{zp}\). P2 gives \(G_{x'z}/G_{xz}=1+O(h)\), and thus \(S_{x'}(k)/S_x(k)=1+O(h)\). This immediately compares the first-marker weights.

For a chain index \(i=(k,z;l,z')\), the raw weight is

\[
W_x(i)=\frac2{L^2}
\frac{G_{xp}G_{xz}G_{zz'}G_{z'p}}
{S_x(k)S_x(l)}.
\]

Write \(r=G_{x'p}/G_{xp}\). Then

\[
W_{x'}(i)=r\,q_iW_x(i),\qquad q_i=1+O(h)
\]

uniformly over the common chain index set. Summing shows \(c_{x'}=r c_x E_{W_x/c_x}q\). Therefore the normalized density is

\[
\frac{W_{x'}(i)/c_{x'}}{W_x(i)/c_x}
=\frac{q_i}{E_{W_x/c_x}q}=1+O(h).
\tag{R21}
\]

The far-source factor cancels exactly, without an estimate of \(r-1\). The constituent exterior laws \(\mu_{z'p}\) are the same at both roots, so total variation contracts under this mixture map. For \(h\) outside a fixed small range the theorem is again covered by the trivial bound. These observations prove the author's equation (41) with the stated quantifiers.

Finally, (R12) and the location of every near root and marker in \(\Lambda_M\) give

\[
B_x\le C/g_*(M),\qquad
g_*(M)=\min_{a\ne b\in\Lambda_M}G_{ab}>0.
\tag{R22}
\]

Equations (R20)–(R22), at the two roots, yield the accepted bound

\[
\boxed{
\mathrm{TV}(\mu_{xp}|_{\mathcal E_N},\mu_{x'p}|_{\mathcal E_N})
\le C\left[\frac{|x-x'|}{m}+\frac1L+
\frac{\rho_M(N)}{g_*(M)}\right].}
\tag{R23}
\]

## 6. Free-box exhaustion and the full exterior sigma-algebra

The author's order of limits is adequate and avoids an unnecessary infinite-current switching assertion. Fix all sources, radii, and the finite marker sets chosen from the infinite-volume correlations. In a sufficiently large free box, use that box's own correlations in every normalizer. The marker sets remain fixed. All such normalizers converge to positive limits as the box grows.

The finite proof gives (R20) before any infinite-volume limit. Its needed same-scale and variance upper bounds are finite sums of finite two-point-function coefficients, after the two-hit estimates have been applied. Those coefficients converge. P1–P4 need only be used on the limiting critical functions in these upper bounds. This supplies upper limits for the finite variances, \(d_x\), and \(\eta_x\). Exact finite first moments equal one, so Jensen's lower bound on the second moment also holds throughout. The limiting chain mass is consequently bounded below as in (R18).

For an exterior cylinder function, all remaining expectations in (R20) are single-current cylinder expectations. A source-component exit from \(\Lambda_N\) has a first path to \(\Lambda_N^c\) within \(\Lambda_{N+1}\), and hence is itself a finite-coordinate event. There are only finitely many pairs in \(\Lambda_M\), so the maximum of these escape probabilities converges as well. The mixtures contain finitely many fixed markers. These facts pass the finite inequality to the prescribed critical infinite-volume free state.

This reasoning does not require convergence of the nonlocal two-current marker-hit events themselves. It therefore also avoids assuming finiteness of arbitrary three-current unions. The whole exterior includes all edges not entirely contained in \(\Lambda_N\), including crossing edges. All finite-cylinder comparisons have the same constant. Conditional expectations under the finite measure \(\mu_{xp}+\mu_{x'p}\), along increasing finite exterior coordinate sets, approximate any bounded exterior test in \(L^1\). Thus the uniform comparison passes to the full exterior sigma-algebra in (R23).

## 7. The remaining tail and the scope of the gain

For each fixed pair \(a,b\in\Lambda_M\), Panis Proposition 2.5 couples the single current to critical FK conditioned on \(a\leftrightarrow b\). It implies

\[
\mu_{ab}(C_a\not\subset\Lambda_N)
\le\phi_{\beta_c}(a\leftrightarrow\Lambda_N^c\mid a\leftrightarrow b)
\le\frac{\phi_{\beta_c}(\Lambda_M\leftrightarrow\Lambda_N^c)}{G_{ab}}.
\tag{R24}
\]

This is a stochastic domination estimate. A current crossing probability is not set equal to the conditional FK crossing probability. At fixed \(M\), critical absence of an infinite FK cluster makes the last numerator tend to zero. The bound used by the theorem remains the sharper current tail \(\rho_M(N)\). Replacing it by (R24) would give an overall divisor \(g_*(M)^2\), with both factors retained.

The cited regular-scale theorem requires a relation such as \(M/2\ge m^\gamma\), \(\gamma>2\), to obtain \(L\ge c_\gamma\log(M/m)\). A fixed large ratio \(M/m\) alone does not provide arbitrarily many regular scales. Selecting the further fixed multiplicative separation loses only a constant factor. This verifies the author's intermediate-scale statement

\[
\mathrm{TV}\le C_\gamma
\left[|x-x'|/m+1/\log(M/m)+\rho_M(N)/g_*(M)\right].
\]

The exact quadratic correction, its retained-colour positive excess, and the normalization in (R21) improve one real term of the source-comparison argument. The result does not give a bound on \(\rho_M(N)\) with specified decay when \(M\) grows with \(N\). Nor does the inverse logarithmic scale count control a difference divided by the mesh. The original requirements O1–O5, including conformal covariance of a non-Gaussian scaling limit, remain unresolved.

All author sections were read, the frozen identifiers were checked after the read, and no revision was required. The earlier published proof and review files were not changed.
