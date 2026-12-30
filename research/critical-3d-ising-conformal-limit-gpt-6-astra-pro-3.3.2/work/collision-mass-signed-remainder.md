# An exact signed remainder for self-source collision mass

Research batch 32, **Ising 3.3.2**, 2026-10-08. This derivation is by frontier_intake. The [complete non-author review](review-collision-mass-signed-remainder.md) is by occupied_proof_review; its earlier CPB authorship is disclosed there. The [source index](../input/batch32-source-index.json) binds the complete author text, exact canonical replacements and source-reading scopes. Root requested the second-moment problem and separately suggested an unproved source-exchange inequality; that inequality is not an input to this proof. The full fixed-lattice conformal-limit target remains open.

The actual four-source collision-conditioned law has a first source-mass moment bounded by four times the maximal source potential. This note identifies the exact signed remainder left at the second moment. Two positive terms retain the original fourth-defect factor and together cost at most twenty times the squared maximal potential. Consequently, a second-moment bound at that scale is equivalent, up to this explicit additive budget, to controlling the negative part of one stated double-vacuum deletion remainder.

The remainder is nonnegative on every finite forest, proved directly below. Its sign on the critical cubic graph is not proved. A small cyclic graph shows that the pathwise variance supermodularity used for forests fails, including for strictly positive source weights. Exact finite cyclic calibrations are recorded separately; they do not prove the missing averaged sign.

## 1. Original finite law and source convention

Let H be a finite graph with free boundary, zero field, and finite nonnegative pair couplings. Every induced subgraph uses the inherited couplings and the original source coefficients restricted to its vertices. Fix f >= 0, not identically zero, and write

\[
 X_f=\sum_{a\in H}f_a\sigma_a,\quad
 V=\langle X_f^2\rangle,\quad
 D=-\kappa_4(X_f),\quad
 F_z=\langle X_f\sigma_z\rangle,\quad
 q_z=-\kappa_4(X_f,X_f,X_f,\sigma_z),\quad
 F_*=\max_{z\in H}F_z,\quad W=\sum_a f_a.
 \tag{SM1}
\]

The ordinary four-point current identity gives q_z >= 0 and D=sum_z f_z q_z. It includes all repeated source occurrences. In particular D >= 2 sum_a f_a^4 > 0, because the all-equal four-point kernel is two and every other kernel is nonnegative. This is positivity at a fixed finite source; it is not a positive variance-normalized scaling-limit amplitude.

The original probability Q chooses four ordered physical marks a,b,c,d with density f_a f_b f_c f_d G_ab G_cd / V^2, then samples independent currents with source boundaries a triangle b and c triangle d. Zero-weight choices are omitted. Let E4 mean that all four physical marks belong to one component of the full positive-current union. With its actual component K,

\[
 \delta=Q(E4)=\frac{D}{2V^2},\qquad
 \widehat Q=Q(\,\cdot\mid E4),\qquad
 M_f(K)=\sum_{z\in K}f_z.
 \tag{SM2}
\]

Parity is taken by symmetric difference, but physical marks are retained when their parities cancel. A repeated mark is still required to lie in K. No endpoint law is retuned in this note.

Let T_z and T_zw be the unnormalized original four-source collision masses with z in K and with z,w in K, respectively. Thus

\[
 D\,E_{\widehat Q}M_f=2\sum_zf_zT_z,\qquad
 D\,E_{\widehat Q}M_f^2=2\sum_{z,w}f_zf_wT_{zw}.
 \tag{SM3}
\]

All sums in Sections 1--6 are finite and ordered where two hubs occur.

## 2. The retained clearing identities

Independently sample two sourceless currents in H. Let C_w be their complete component of the physical root w, including an isolated root, and put A=H\setminus C_w. The notation E_w^{00} refers to this law; it is not the collision-conditioned law or a spin conditional distribution.

Quantities F_z^A,q_z^A,T_z^A are computed in the free induced graph A with unchanged surviving coefficients. They are zero when z is deleted. The full-domain loss convention also covers a disappearing source. The peer [separator-clearing identity][SC], applied before any bound, states

\[
 D-E_w^{00}D_A=2T_w,\qquad
 T_z-E_w^{00}T_z^A=T_{zw},\qquad
 q_z-E_w^{00}q_z^A=2T_w^{[z]}.
 \tag{SM4}
\]

Here T_w^{[z]} is the unnormalized collision mass for the four source slots (f,f,f,delta_z). It is used only as an exact mixed-source expression, never divided by q_z or treated as the original conditioned law. Multilinearity gives sum_z f_z T_w^{[z]}=T_w.

For clarity, the factorization underlying SM4 is the following. A fixed connected collision component L has intrinsic nonnegative activity a(L) and exterior factor Z_{H\setminus L}^2/Z_H^2. A fixed complete vacuum record on C_w has its own intrinsic weight and the same type of squared exterior factor. Selecting the vacuum record first and then a disjoint collision component cancels the intermediate squared partition function. Selecting the collision component first gives the same product and counts precisely its avoidance of w. Subtracting gives the first and third identities; applying the same argument to components already required to contain z gives the second. The physical marked occurrences are retained in both selections. This is the SC identity, not insertion of an arbitrary additional event into a one-pair formula.

The [pair-current clearing identity and its singleton switching identity][HP] give

\[
 E_w^{00}(F_z-F_z^A)=F_wG_{zw}.
\]

Indeed H_ab({w})=G_aw G_bw and G_ab-E_w^{00}G_ab^A=H_ab({w}); summing the original a-source f_a proves the display. It includes z=w, deleted endpoints and G_ab=0.

Define the squared scalar variance loss

\[
 \Gamma_z(H)=E_z^{00}(V-V_{H\setminus C_z})^2.
\]

The exact self-source specialization of SC(7a) is

\[
 2T_z=4F_zq_z-6\Gamma_z(H),\qquad \Gamma_z(H)\ge0.
 \tag{SM5}
\]

The coefficient six is two times the three unordered source pairings. One way to check it is to expand D=3V^2-\langle X_f^4\rangle after the vacuum deletion. The pair loss has expectation F_z^2. In the four-source total current, the root component contains zero, two or four original occurrences; summing the four connection indicators counts these occurrences, including coincidences. Switching these indicators and expanding the fourth moment gives exactly the three squared variance-loss terms in SM5.

Contracting SM5 with f_z and using sum f q=D proves the previously obtained first-moment bound

\[
 E_{\widehat Q}M_f
 \le\frac{4\sum_zf_zF_zq_z}{D}\le4F_*.
 \tag{SM6}
\]

We record its derivation to keep the second-moment calculation self-contained; it is not claimed new.

## 3. Exact second-moment remainder

For each ordered pair z,w define

\[
 \begin{split}
 A_{zw}&=F_zq_z-E_w^{00}(F_z^Aq_z^A),\\
 B_{zw}&=\Gamma_z(H)-E_w^{00}\Gamma_z(A),\\
 C_{zw}&=E_w^{00}\big[(F_z-F_z^A)(q_z-q_z^A)\big].
 \end{split}
 \tag{SM7}
\]

When z is missing from A, Gamma_z(A)=0. Otherwise it uses a fresh pair of sourceless currents in the actual induced graph A. In particular the second term of B does not resample in H.

Subtract SM5 in A from SM5 in H and apply SM4. This gives

\[
 2T_{zw}=4A_{zw}-6B_{zw}.
 \tag{SM8}
\]

No sign of B has been used. The elementary product-loss identity, followed by SM4 and the pair-current loss, gives

\[
 A_{zw}
 =2F_zT_w^{[z]}+q_zF_wG_{zw}-C_{zw}.
 \tag{SM9}
\]

For example, on z=w the mixed collision necessarily contains its fourth physical mark z, so 2T_z^{[z]}=q_z. Since F_z^A=q_z^A=0, SM9 reduces to A_zz=F_zq_z, as required. Hub/source coincidences are handled by the same occurrence convention, with no deleted diagonal term.

Set
\[
 \begin{split}
 \mathfrak C_f&=\sum_{z,w}f_zf_wC_{zw},\qquad
 \mathfrak B_f=\sum_{z,w}f_zf_wB_{zw},\\
 \mathfrak R_f&=4\mathfrak C_f+6\mathfrak B_f,\\
 \mathsf P_f&=
 8\sum_{z,w}f_zf_wF_zT_w^{[z]}
 +4\sum_{z,w}f_zf_wq_zF_wG_{zw}.
 \end{split}
\]
Then the exact original-law identity is
\[
 \boxed{\quad D\,E_{\widehat Q}M_f^2=\mathsf P_f-\mathfrak R_f.\quad}
 \tag{SM10}
\]

Both terms defining P_f are nonnegative. They can be bounded without losing D:
\[
 \begin{split}
 8\sum_{z,w}f_zf_wF_zT_w^{[z]}
 &\le8F_*\sum_wf_wT_w
   =4F_*D\,E_{\widehat Q}M_f,\\
 4\sum_{z,w}f_zf_wq_zF_wG_{zw}
 &\le4F_*\sum_zf_zq_zF_z
   \le4F_*^2D.
 \end{split}
\]
Consequently,
\[
 0\le\mathsf P_f
 \le4F_*D\,E_{\widehat Q}M_f+4F_*^2D
 \le20F_*^2D.
 \tag{SM11}
\]

The first line is where all four source slots and both hub weights being the same f matter. Summing the shifted fourth source returns T_w before any normalization. The proof does not replace the original collision law by a sourced-pair-plus-vacuum law.

Writing R_f^- = max(-R_f,0), SM10--SM11 give the useful two-sided budget
\[
 \boxed{\quad
 \frac{\mathfrak R_f^-}{D}
 \le E_{\widehat Q}M_f^2
 \le20F_*^2+\frac{\mathfrak R_f^-}{D}.
 \quad}
 \tag{SM12}
\]
The left inequality follows from P_f >= 0. Thus a family has a uniform bound E M_f^2 / F_*^2 exactly when it has a uniform bound R_f^- /(D F_*^2), up to the additive constant twenty.

In particular, the explicitly sufficient hypothesis
\[
 \mathfrak R_f\ge-KF_*^2D
 \quad\Longrightarrow\quad
 E_{\widehat Q}M_f^2\le(20+K)F_*^2
 \tag{SM13}
\]
does not require that C or B be nonnegative separately. It has not been established for the critical cubic family. A statement of SM13 is an interface, not a proof of its premise.

## 4. What the averaged B term measures

There is a common-law expression for B which avoids comparing two unrelated current draws. Draw the original double-vacuum currents once and retain their complete component partition Pi. For a component S write
L_S=V-V_{H\setminus S}, m_S=sum_{z in S}f_z. For disjoint components S,T put
J_{ST}=V-V_{H\setminus S}-V_{H\setminus T}+V_{H\setminus(S union T)}.

Conditional on the complete record of C_w, the unrevealed currents on its complement are exactly fresh sourceless currents there. Hence, on the same original draw,
\[
 B_{zw}=E^{00}\!\left[
 {\bf1}_{\{C_z=C_w\}}L_{C_z}^2+
 {\bf1}_{\{C_z\ne C_w\}}
 \big\{L_{C_z}^2-(L_{C_z}-J_{C_zC_w})^2\big\}
 \right].
 \tag{SM14}
\]
All free variances in this formula belong to deterministic induced graphs specified by the revealed sets.

The off-diagonal part of B_zw need not be symmetric before its expectation. After summing the symmetric weights f_z f_w, exchange the ordered components S,T. Since L_{S union T}=L_S+L_T-J_ST, this yields exactly
\[
 \boxed{\quad
 \mathfrak B_f=E^{00}\!\left[
 \sum_{S\in\Pi}m_S^2L_S^2+
 \sum_{\substack{S,T\in\Pi\\S\ne T}}m_Sm_TJ_{ST}L_{S\cup T}
 \right].
 \quad}
 \tag{SM15}
\]
The second sum is ordered. There is no extra factor two. Every variance loss L is nonnegative by GKS, but J_ST has no sign supplied by GKS. Positivity of the full weighted expectation, or cancellation with C_f, remains a legitimate possible route.

## 5. A short forest calibration with proof

On a finite forest, no cumulant monotonicity theorem is needed. For four marked occurrences in one tree component, let T(a,b,c,d) be their minimal subtree and let k_e count how many occurrences lie on one side of its edge e. Independent tree bond variables give
\[
 Q_4(a,b,c,d)
 =2\prod_{e\in T(a,b,c,d)}(\tanh J_e)^{\min(k_e,4-k_e)}.
 \tag{SM16}
\]
If the marked locations lie in different independent tree components, the joint cumulant is zero. The empty product is one, so all-equal marks give two. For a quick derivation, the raw four-spin moment has exponent k_e modulo two. Among the three pair products, one has precisely these exponents and cancels that raw moment; the other two agree and have the exponents in SM16. The same argument permits coincident marks and a zero-length central segment.

Deleting vertices from a forest either leaves all four marked sites connected, preserving their unique paths and the displayed kernel, or separates/removes some marks and makes the relevant term zero. Therefore q_z^A <= q_z on every induced A, with original nonnegative f and the zero convention. GKS similarly gives F_z^A <= F_z. Thus every C_zw >= 0.

There is also a positive path expansion for the scalar variance:
\[
 V_U=\sum_{a,b}f_af_b
 \left(\prod_{e\in[a,b]} \tanh J_e\right)
 {\bf1}_{\{[a,b]\subset U\}}.
\]
The path includes both endpoints and includes the singleton path when a=b; pairs in different forest components contribute zero. It follows, for disjoint S,T, that
\[
 J_{ST}=\sum_{a,b}f_af_b
 \left(\prod_{e\in[a,b]}\tanh J_e\right)
 {\bf1}_{\{[a,b]\cap S\ne\varnothing,\ [a,b]\cap T\ne\varnothing\}}
 \ge0.
 \tag{SM17}
\]
SM14 or SM15 now gives B_zw >= 0 and B_f >= 0. Therefore
\[
 \boxed{\quad
 \mathfrak R_f\ge0,\qquad
 E_{\widehat Q}M_f^2\le20F_*^2
 \quad\hbox{on every finite forest.}\quad}
 \tag{SM18}
\]

This is a calibration of the same-source contraction. It does not replace the actual cubic current graph by a spanning tree. It is compatible with the peer's fixed-six-mark tree obstruction to cancelling TH into only its bubble and bond-response terms: SM10 retains a different, source-smeared pair of positive terms.

## 6. A cyclic pathwise obstruction, with its exact scope

Take vertices a,b,z,w and edges ab,az,zb,aw,wb, all with tanh J=1/2. Start with f_a=f_b=1 and f_z=f_w=0. Integrating the two length-two paths gives
\[
 G_{ab}^{H}=11/14,\qquad
 G_{ab}^{H\setminus z}=G_{ab}^{H\setminus w}=2/3,\qquad
 G_{ab}^{H\setminus\{z,w\}}=1/2,
\]
and therefore
\[
 V=25/7,\quad V_{-z}=V_{-w}=10/3,\quad V_{-z-w}=3,\quad
 J_{\{z\},\{w\}}=-2/21.
 \tag{SM19}
\]
For example, G_ab^H = tanh(atanh(1/2)+2 atanh(1/4)). Removing z after w loses 1/3 of the variance, whereas removing z first loses only 5/21. This disproves the deterministic variance-supermodularity step for general graphs.

The obstruction is not caused solely by zero hub weights. If f_z=f_w=epsilon while the other two weights remain one, direct substitution gives
J_{z,w}=(-2+8 epsilon+24 epsilon^2)/21, which is negative for 0 <= epsilon < 1/6, including strictly positive sources.

The double-vacuum event with sole occupied edge ab has C_z={z}, C_w={w}, and positive exact probability
\[
 P^{00}(\operatorname{supp}(n_1+n_2)=\{ab\})
 =\frac{(1/4)(3/4)^4}{(1+2(1/2)^3+(1/2)^4)^2}
 =9/196.
\]
At epsilon=0, its off-diagonal integrand in SM14 is
\[
 (5/21)^2-(1/3)^2=-8/147<0.
 \tag{SM20}
\]
The event probability follows by taking both current parity subgraphs empty; conditioned on this, union occupations are independent Bernoulli variables of parameter tanh(J)^2.

This is a negative contribution on a possible original vacuum record. It does not show that B_zw, B_f, C_f, or R_f has negative expectation. At epsilon=0 the two hub weights also remove this particular term from the fully f-weighted sum. For positive epsilon, that term survives, but other roots and records remain. The exact calibrations below in fact give positive B_f and R_f for the tested versions of this graph. No critical-lattice or asymptotic conditional-law counterexample is asserted.

There is a second unresolved shortcut: q_z^A <= q_z on arbitrary graphs would follow from the raw fourth-Ursell coupling monotonicity input discussed in the repository's CJN audits. Those audits identify a false auxiliary assertion in the inspected proof without refuting the theorem itself. This note neither restores that proof input nor assumes its conclusion. The forest proof above is independent.

## 7. Conditional critical consequence and order of limits

For the prescribed critical free state on Z^3, take a fixed nonzero nonnegative smooth compact profile f with a positive core and f_R(x)=f(x/R). Let chi_R be the centered box susceptibility in the existing source convention. The retained [potential comparison][SE] and the peer [positive-core occupation estimate][OC] give
\[
 \sup_z(G_{\rm crit}f_R)_z\le C_f\chi_R,\qquad
 E_{\widehat Q_R}M_{f_R}\ge c_f\chi_R.
 \tag{SM21}
\]
The lower bound follows by multiplying the core occupation bound by a positive lower bound of f on that core. The finite-box upper potential is bounded by the critical potential through GKS. These are previously proved inputs; no power-law exponent or positive Binder amplitude is assumed.

Fix R, hence the finite source support and all coefficients, before exhausting by free outer boxes H. The original complete-current support law under the endpoint mixture and E4 has the fixed-R limit proved in [CPB29][CPB]. The source normalization has D_H -> D_R > 0. Since 0 <= M_f <= W_R, both its first and second moments pass by bounded convergence of the actual component law. This is not an interchange of R and the outer limit.

A sufficient form of the outstanding remainder estimate, requiring no separate limit for the two signed summands, is
\[
 \limsup_{H\uparrow\mathbb Z^3}
 \frac{(\mathfrak R_{f_R,H})^-}{D_{f_R,H}\chi_R^2}\le K_f
 \quad\hbox{for all sufficiently large }R,
 \tag{SM22}
\]
with K_f independent of R. SM12 and the uniform potential bound would then give E_{\widehat Q_R}M_{f_R}^2 <= (20 C_f^2+K_f) chi_R^2. Conversely, the same actual second-moment bound implies SM22, up to its constant, by the left inequality in SM12 and the same fixed-R passage. Thus SM22 locates the missing estimate in the original units.

Under that unproved premise, Paley--Zygmund and SM21 would imply
\[
 \widehat Q_R\!\left(M_{f_R}\ge \tfrac12c_f\chi_R\right)
 \ge\frac{c_f^2}{4(20C_f^2+K_f)}>0.
 \tag{SM23}
\]
More generally, if an actual nonnegative observable Y_R on the same conditional record satisfies Y_R <= a_f M_{f_R} and E Y_R >= b_f chi_R, then the same premise implies
\[
 \widehat Q_R\!\left(Y_R\ge\tfrac12 b_f\chi_R\right)
 \ge\frac{b_f^2}{4a_f^2(20C_f^2+K_f)}.
 \tag{SM24}
\]
This would apply to a positive-core occupied-branch count or weighted count once its previously established mean bound and deterministic domination are inserted. It does not apply to an unbounded source-excluding observer by assertion.

Without SM22, the finite bound requiring no further hypothesis, still under the collision-conditioned law, is only
\[
 E_{\widehat Q}M_f^2\le W\,E_{\widehat Q}M_f\le4WF_*,
 \qquad
 Q(E4\cap\{Y\ge s\})=\frac{D}{2V^2}\,
       \widehat Q(Y\ge s).
 \tag{SM25}
\]
For compact f_R, this gives order R^3 chi_R instead of chi_R^2. Even the hypothetical positive conditional quantile in SM23--24 keeps the unknown factor D/(2V^2) in the original unconditioned law. It would not by itself prove a positive Binder amplitude, a native odd-branch capacity bound, or the non-Gaussian conformal scaling limit.

## 8. Exact finite calibrations and source scope

The [exact rational driver](../checks/collision-remainder-exact.js) evaluates seven fixed finite fixtures using BigInt rational arithmetic. For each induced graph it separately computes spin moments and the complete double-vacuum component distribution. A single-current parity subgraph has probability proportional to the product of tanh J on its odd-current edges, with every vertex of the parity subgraph having even degree. Given two parity subgraphs, every edge odd in either is occupied, while edges even in both have independent union-occupation probability tanh(J)^2. This integrates all current multiplicities exactly; there is no count cutoff, floating-point tolerance, sampling, or asymptotic inference.

The fixtures are a triangle, a diamond with a direct terminal edge at two source choices, a four-cycle with unequal sources, two diamond cases with zero hub sources, and a four-cycle with two opposite source sites. The spin/deletion expression for SC and the full SM10 decomposition match exactly on all induced graphs and fixtures. Both weighted C_f and B_f are positive in these seven cases. Selected normalized second moments are 3027/2107, 1324372/1010025, and 117736367/100042725 times F_*^2 for the triangle, uniform-source diamond, and diamond with sources (10,10,1,1), respectively. The [complete rational output](../checks/collision-remainder-exact-output.json), including the hub matrix in the last three checks, accompanies the driver. The displayed general derivations do not depend on this finite list.

The principal retained sources are SC, HP, CPB29, SE29 and OC, with exact commit/path/blob/byte/SHA identities and actual reading scope in the [source index](../input/batch32-source-index.json). SC(4)--(7a), HP(15b),(18), the CPB fixed-source support passage, the SE potential comparison, and OC's core lower bound were reconstructed in the present or immediately preceding completed work. The new identities SM7--15 and the short forest argument were derived here. Neither the current Hessian inequality nor the older TH six-point sign is needed for them.

For comparison and error avoidance, the complete selected TH, its tree obstruction, cluster-gluing note, hub upper note, and the CJN reassessments were read. The previously read native-prediction note was revisited only in its two-hub comparison sections during this task; no collision law was replaced by its one-pair law. This is a bounded scope comparison, not a claim of exhaustive literature novelty or a review of every other unit.

Preparation and exact rational execution used pure JavaScript while the shell backend was offline. The transient stores were subsequently cleared. The complete frozen author manuscript, driver, output and source ledger were recovered from collaboration messages and checked against their recorded byte identities. Under a later explicit, limited storage assignment, the author created only the two immutable raw-manuscript and raw-ledger blobs; root handles canonical objects and publication. The source index preserves the raw historical storage and draft-number wording without treating it as the current publication state. Existing frozen batch29 and batch30 manuscripts were not changed. The actual critical remainder estimate SM22 remains open.

[SC]: https://github.com/TheorySwampland/ising-model/blob/96a3713d1d218cd7ff91208f6275fdaed3a4d859/research/critical-3d-ising-conformal-limit-defect/work/current-separator-clearing.md
[HP]: https://github.com/TheorySwampland/ising-model/blob/96a3713d1d218cd7ff91208f6275fdaed3a4d859/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md
[CPB]: https://github.com/TheorySwampland/ising-model/blob/3697a11d80889fd7528b783d0475c0cf00db55ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-conditioned-branch-mass.md
[SE]: https://github.com/TheorySwampland/ising-model/blob/3697a11d80889fd7528b783d0475c0cf00db55ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-native-energy-geometric-obstruction.md
[OC]: https://github.com/TheorySwampland/ising-model/blob/995e3259167d8cbda3e8b6b28ae0d73178d0737a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-collision-occupation-budget.md
