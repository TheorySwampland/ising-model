# Original-defect control of native-hole source neutrality

Ising 3.3.1. Research date: 2026-10-06. Inspected remote baseline: `b6d21a724f0bf2c9db25dc9572aa3fd277228979`. Original obligation investigated: O3. No original obligation is completed.

The previous deterministic-buffer theorem cannot itself control a random hole adjacent to a native component. This note obtains a different bound, with the **original physical fourth defect** in place of a separation parameter. The source-averaged mixed experiment and its true surviving-source normalizer are essential. The conclusion is not a graph-uniform triangle estimate for an arbitrarily rooted sourceless mixed component, and it does not prove that the actual critical defect is positive or small.

The new deduction combines and rederives three inputs: the second unit's physical nonmeeting source transfer, the exact full-component comparison in this unit, and the induced-source exterior disintegration. These are equal-status proof sources, not independent certification of the result below. The scalar transfer identity and the same-domain two-visit inequality are explicitly credited. The useful new conclusion is a uniform original-defect total-variation budget on the **random perforated domain itself**, together with a source-averaged substitute for a two-visit estimate.

[Source record](../input/sources/defect-controlled-native-hole-neutrality.json) | [Self-review](review-defect-controlled-hole-neutrality.md) | [Exact checker](../checks/check_defect_controlled_hole_neutrality.py)

## 1. Original physical experiment and notation

Let H be a finite free zero-field Ising graph with arbitrary finite nonnegative pair couplings K_e. Set t_e=tanh K_e and s_e=sech K_e. All current partitions use the normalized convention

\[
Z_U(A)=\sum_{\partial n=A}w_U(n),\qquad
w_U(n)=\prod_{e\in E(U)}K_e^{n_e}/n_e!,\qquad Z_U=Z_U(\varnothing).
\tag{1}
\]

Infeasible source partitions are zero and are never used as denominators. Fix nonzero nonnegative sources w,v, and write

\[
M_w=\sum_xw_x\sigma_x,\quad M_v=\sum_xv_x\sigma_x,\quad
V_w=E M_w^2,\quad V_v=E M_v^2,\quad C_{wv}=E[M_wM_v],
\]
\[
\delta_{w,v}=\frac{V_wV_v+2C_{wv}^{\,2}-E[M_w^2M_v^2]}{2V_wV_v}.
\tag{2}
\]

Choose ordered marks (a,b) with mass w_aw_bG_H(a,b)/V_w and (c,d) with mass v_cv_dG_H(c,d)/V_v, independently, and draw the two corresponding independent sourced currents. Their physical meeting probability is exactly delta_(w,v), by finite fourth-Ursell switching, so 0<=delta_(w,v)<=1. For w=v this is the original normalized fourth defect delta_w. Repeated marks cancel from source parity but remain labelled vertices in every component event.

Retain from the first current its complete native odd-component record r_0=(a,b,S,xi): S is the component of a in its odd-edge graph and xi its internal odd edges. Denote this original record law by Q_w. In particular S always contains both first marks. Let

\[
D=H\setminus S,\quad V_D=E_D M_{v|D}^{\,2},\quad
\ell_v(S)=1-V_D/V_v.
\tag{3}
\]

GKS gives 0<=ell_v<=1. Conditional on r_0, the first current on D is sourceless, its counts on edges joining D to S are independent even Poisson counts with zero probability s_e, and the second sourced current keeps its original H-source law. These facts follow by factoring the parity constraint: crossing edges have even parity, while the unmarked exterior odd graph is unrestricted and even. Interior multiplicities cannot affect contact with the already connected S. Thus the conditional physical meeting probability rho_v(S) depends only on S, and

\[
E_{Q_w}\rho_v(S)=\delta_{w,v}.
\tag{4}
\]

If V_D=0, put every auxiliary output below at one common cemetery state, and set its errors and escape probabilities to zero. Here ell_v=rho_v=1. This convention accounts for the event that the hole removes all positive v-source sites.

## 2. Source transfer and the exact physical budget

When V_D>0, introduce a mixed auxiliary law M_S. Choose (c,d) with mass v_cv_dG_D(c,d)/V_D, then draw n_D with sources c triangle d on D and an independent sourceless m_H on H. Use full support to define the marked component K. Let e(S) be its probability to hit S. Independently add even first-current counts on each D-to-S edge, with zero probability s_e, and let e_cross(S) be the contact probability after adding them. Clearly e<=e_cross.

On **physical nonmeeting**, both second marks lie in D and are joined there. Switch their sources from the second current into the first D-current along a deterministically selected path in their union inside D. Distinguishing link copies makes this a weight-preserving involution at fixed total current. The crossing counts and the nonmeeting event are unchanged. The original conditional normalization is V_v Z_D Z_H; the switched normalization is V_D Z_D Z_H. Thus

\[
1-\rho_v(S)=\frac{V_D}{V_v}(1-e_{\rm cross}(S)),
\qquad
\boxed{\rho_v(S)=\ell_v(S)+(1-\ell_v(S))e_{\rm cross}(S).}
\tag{5}
\]

The empty switch covers c=d. No statement is made that the switched law is the original physical law on meeting configurations. Equation (5) is the source-transfer identity from the second unit's `msg/native-boundary-interaction.md`, equation (6), extended here to two different nonnegative sources and unequal couplings by the same raw-weight calculation.

Averaging gives a single exact budget rather than two independent error bounds:

\[
\boxed{\delta_{w,v}=E\ell_v+E[(1-\ell_v)e_{\rm cross}].}
\tag{6}
\]

In particular e<=e_cross<=rho_v because rho_v-e_cross=ell_v(1-e_cross)>=0. Therefore

\[
\boxed{E\ell_v\le\delta_{w,v},\qquad E e\le\delta_{w,v},\qquad
E[(1-\ell_v)e]\le\delta_{w,v}-E\ell_v.}
\tag{7}
\]

Dropping the extra even crossing counts would generally turn (5) into a false equality. The checker retains an exact negative control; on its one-edge same-source example, the averaged missing term is 1/32.

## 3. Whole mixed-component records versus a fresh deleted-domain pair

Let A_S be the source-averaged augmented law of one sourced and one sourceless current, **both on D**, with the same restricted coefficients v and its correct normalizer V_D. Its full component record includes c,d,K and the two internal integer currents. Embed all records in the original graph H.

For a legal record R wholly in D, let I_v(R) be its common internal raw weight, including v_cv_d. Complete-component factorization gives

\[
M_S(R)=\frac{I_v(R)Z_{D\setminus K}Z_{H\setminus K}}{V_D Z_D Z_H},\qquad
A_S(R)=\frac{I_v(R)Z_{D\setminus K}^2}{V_D Z_D^2}.
\tag{8}
\]

The current partition Z_U is log-supermodular on vertex sets. Indeed its vertex insertion ratio is a product of cosh factors times a sum of nonnegative even-correlation terms. GKS increases the old correlations when the domain is enlarged, and the newly available terms are nonnegative. Multiplication of insertion ratios proves, for K subset D subset H,

\[
\frac{Z_{H\setminus K}}{Z_H}\le\frac{Z_{D\setminus K}}{Z_D}.
\tag{9}
\]

Consequently M_S(R)<=A_S(R) on every inside record. The positive part of M_S-A_S lies exactly on escaping records. Thus

\[
\boxed{\|M_S-A_S\|_{\rm TV}=e(S).}
\tag{10}
\]

Total variation means sup over events. In particular (10) includes retained source marks and internal counts, not merely a cluster size. This is the full-component comparison proved in `mixed-buffer-exterior-neutrality.md`; it is a finite domain identity and requires no buffer geometry.

For the joint experiments that first sample r_0 from the same original Q_w and then sample either M_S or A_S, integration of their conditional total variations gives the new random-hole estimate

\[
\boxed{\|Q_w M_S-Q_w A_S\|_{\rm TV}=E_{Q_w}e(S)\le\delta_{w,v}.}
\tag{11}
\]

This has coefficient one, retains the adjacent random hole, and requires no power law or distance from its boundary. It compares the switched-source mixed experiment to a fresh same-domain augmented pair. It does NOT compare a fresh H/H augmented component to the deleted-domain law; the latter comparison would reinstate the still-unproved augmented/native collision problem.

## 4. The exterior source sectors themselves obey the same budget

Inside M_S, expose only R_1=(c,d,T), where T is the marked component using edges of (n_D+m_H)|_D. Here T is contained in D even if the full K escapes. The external first current is sourceless on D minus T. The external second current lives on H minus T and has sources B contained in S, induced by crossing counts from T to S.

For precision, with crossing current g on E(T,S), let A(g) be its odd incidences in T and B(g) its odd incidences in S. Define J_T^{cd}(A) as the sum of connected internal pairs with first boundary c triangle d and second boundary A. Set

\[
R_{S,R_1}(B)=\sum_{g:B(g)=B}w(g)J_T^{cd}(A(g)),\qquad
\lambda_{S,R_1}(B)=\frac{R_{S,R_1}(B)Z_{H\setminus T}(B)}{\sum_{B'}R_{S,R_1}(B')Z_{H\setminus T}(B')}.
\tag{12}
\]

All coefficients are nonnegative and every nonzero B has even cardinality. Raw finite-current factorization, including forced-zero T-to-(D minus T) edges, proves

\[
\mathcal L(n|_{D\setminus T},m|_{H\setminus T}\mid S,R_1)
=P_{D\setminus T}^{\varnothing}\otimes\sum_B\lambda_{S,R_1}(B)P_{H\setminus T}^{B}.
\tag{13}
\]

This is the sourced version of `restricted-component-boundary-sources.md`, reconstructed here rather than assuming a sourceless exterior. The marks and their v-weights cancel only after conditioning on the correct record.

Define the comparison experiment by keeping the **actual joint law of r_0 and R_1**, but drawing two independent sourceless exterior currents on their indicated domains. Denote by epsilon(S) the total variation between the actual and comparison joint laws of R_1 and the two exterior currents, conditional on S. Distinct source boundaries have disjoint supports, and the empty sector in (13) is exactly its true sourceless law. Hence

\[
\varepsilon(S)=E_{M_S}[1-\lambda_{S,R_1}(\varnothing)].
\tag{14}
\]

A nonempty B requires an odd positive crossing from T to S, so it already certifies escape of the full marked K. Therefore

\[
\boxed{\varepsilon(S)\le e(S),\qquad
\|\mathcal P_{\rm actual}-\mathcal P_{\rm neutral}\|_{\rm TV}
=E\varepsilon(S)\le\delta_{w,v}.}
\tag{15}
\]

The comparison exterior still lives on record-dependent domains and is not independent of the record. It is also different from the same-domain full-record experiment A_S in Section 3. Equation (15) allows any bounded measurable exterior statistic, including one chosen as a function of both observed records, with expectation error at most delta_(w,v) when its range is [0,1]. The same bound holds after any measurable bounded-observation or stopped-revelation protocol applied to those outputs. It is a data-processing statement, not permission to sample a different hidden model adaptively.

Under the actual two-stage law, for every tau>0,

\[
P(1-\lambda_{S,R_1}(\varnothing)>\tau)\le\delta_{w,v}/\tau.
\tag{16}
\]

Rare records can still have order-one conditional errors. Unbounded observables need their own integrability argument; total variation alone does not control their expectations.

## 5. Additional forms useful for the original route

### Surviving-source weighting

If bar_ell=E ell_v<1, bias the first native record by (1-ell_v)/(1-bar_ell). The mixed/free full-record TV and the exterior source-neutrality error under this law are each at most

\[
\boxed{\frac{\delta_{w,v}-\bar\ell}{1-\bar\ell}.}
\tag{17}
\]

This follows from (7) and (14). The bias is explicit; it must not be omitted when a calculation naturally samples the surviving source variance.

### A common positive envelope

If v_x<=c w_x for every x, the entrywise nonnegative fourth Ursell deficit gives

\[
\boxed{\delta_{w,v}\le c^2\frac{V_w}{V_v}\delta_w.}
\tag{18}
\]

Indeed contract -u4 with w,w,v,v and use v<=cw before normalizing. The variance ratio is material: (18) does not license an arbitrary single-site root at scale-independent cost.

### Source-averaged two-visit substitute

Given S, choose any nonnegative h_S supported in D with sum h_S<=1, independently of the auxiliary currents conditional on the first native record. Let F_D(x)=sum_y v_yG_D(y,x) and let T be the restricted component in Section 4. Standard same-domain augmented visits give

\[
E_{A_S}\left(\sum_xh_x1_{\{x\in K\}}\right)^2
\le B(S):=\frac2{V_D}\sum_{x,y\in D}h_xh_yG_D(x,y)F_D(x)F_D(y).
\tag{19}
\]

Set B=0 on the cemetery branch. The first inequality uses the classical one-/two-visit bound in its same-domain form (ADC Proposition A.3), including diagonal labels. Since T is contained in the full mixed K and the squared normalized mass lies in [0,1], (10) gives

\[
\boxed{E_{Q_w}\left[E_{M_S}\left(\sum_xh_x1_{\{x\in T\}}\right)^2-B(S)\right]_+
\le\delta_{w,v}.}
\tag{20}
\]

Thus one may use the same-domain spatial two-visit kernel for this source-averaged bounded observable with an original-defect additive budget. Removing the source average or the l1 bound on h requires additional estimates. This is not the unproved pointwise sourceless mixed triangle inequality.

For k conditionally independent copies on the **same first hole**, (10)'s one-sided inside domination gives a full-record product TV of 1-(1-e(S))^k. Its mean is at most k delta_(w,v). Nothing here resamples the first hole or successively changes the graph; neither does k of order 1/delta yield a vanishing bound.

## 6. Passage to the prescribed critical state

Fix finite nonnegative w,v on Z^3 at beta_c before taking free outer boxes. The previously proved native localization theorem makes the first marked odd component finite almost surely and gives total-variation convergence of its complete finite record. It also bounds the full H/H marked augmented escape, via the reflected-current screen. The primary inputs behind that screen are critical uniqueness and the d>2 sliding infrared theorem, not a four-dimensional scaling theorem.

For any **fixed finite hole S**, the mixed law on (Z^3 minus S)/Z^3 is the selected free-current law with its own source coefficients v|D and variance V_D. Its full marked component is finite as well. One direct justification avoids a uniqueness assertion on all perforated-domain Gibbs states. At any feasible fixed pair c,d in D, condition the first current in the full critical H/H pair on zero counts on the finitely many edges incident to S. The conditional first current is exactly the selected D-current; the second H-current is unchanged. This finite-edge event has positive limiting probability. In finite outer boxes, its probability is

\[
\frac{Z_{H\setminus E_S}}{Z_H}\frac{G_{H\setminus E_S}(c,d)}{G_H(c,d)}
\ge e^{-\sum_{e\in E_S}K_e}\prod_{e\in\pi}t_e>0,
\tag{21}
\]

where pi is any fixed positive-coupling D-path from c to d; for c=d use the empty path. The disconnected infeasible pairs have zero source weight and are omitted. The spin partition ratio lower bound follows from its finite spin tilt. Conditional local convergence then identifies the selected punctured current. Conditioning a finite full component law on this positive-probability event retains finiteness. Conditioning both currents gives the same conclusion for A_S. To pass complete-record convergence, one may append the finitely many incident-edge counts to the full record; local current spin-tilt formulas and factorial tails identify that countable-space limit. Discrete Scheffe, rather than weak convergence alone, gives its total variation convergence.

The extra even crossing edges in e_cross(S) form a fixed finite set. Given a bare complete K avoiding S, they avoid contact with probability product_(e:K-to-S) s_e. Thus e_cross(S) passes using complete-record convergence. The selected G_D covariance and V_D pass by free exhaustion of the fixed punctured graph. Equation (5) can therefore either be passed directly or recovered from its inside-record factorization.

For the exterior identity (13), the second restricted T is almost surely finite. At fixed S,R_1, all possible B lie in the finite S. After division by Z_(H minus T), the weights in (12) depend on the outer graph only through finite-source correlations on the graph with T removed; they converge in the selected free state. Source parity is local even on the infinite locally finite graph, so the disjoint-sector TV identity (14) is proved anew there. It is not inferred from lower semicontinuity or continuity of TV under weak convergence.

Finally integrate over the first countable native record law. All probabilities and errors used in (5)-(18) are bounded by one, so its TV convergence and fixed-record convergence justify the passage. The original finite-spin mixed fourth moments converge at fixed w,v. Consequently (6), (11), (15), and (17)-(20) hold in the specified infinite critical free state, with free-exhaustion covariances on each finite-hole complement. No arbitrary random-domain Gibbs uniqueness is required.

These statements can now be applied separately to any growing finite-source sequence w_N,v_N. Every N has the same coefficient-one error budget delta_(w_N,v_N); no outer-volume limit is exchanged with N. In particular,

\[
\boxed{\delta_{w_N}\longrightarrow0\quad\Longrightarrow\quad
\|Q_{w_N}M_{S_N}-Q_{w_N}A_{S_N}\|_{\rm TV}\longrightarrow0,
\quad \|\mathcal P_{\rm actual,N}-\mathcal P_{\rm neutral,N}\|_{\rm TV}\longrightarrow0}
\tag{22}
\]

for v_N=w_N, including holes adjacent to the query boundary. The same implication holds for v_N<=c w_N with uniformly bounded V_(w_N)/V_(v_N), by (18). Neither delta_N->0 nor its negation has been proved for the actual source sequence by this note.

For fixed nonzero nonnegative smooth f,g supported in the unit cube, with g<=c f, the variance ratio required here is uniform without a power law. Indeed, for w_N=f(x/N) and v_N=g(x/N), the positive-source Cauchy--Schwarz estimate and the sliding infrared bound in the pinned localization proof give

\[
V_{v_N}\ge\frac{(\sum_xv_{N,x})^2\chi_N}{2000K N^3}\ge c_gN^3\chi_N,
\qquad V_{w_N}\le\|f\|_\infty(\sum_xw_{N,x})\chi_{2N}\le C_fN^3\chi_N
\tag{23}
\]

for all sufficiently large N. Thus every such fixed subsource has both random-hole errors at most C_(f,g) delta_(w_N). These are actual critical-lattice comparisons, with the value of delta_(w_N) left unevaluated. Concentrating v_N at a few sites does not satisfy the same variance-ratio conclusion.

## 7. Verification and research assessment

The checker independently sums finite spins for the mixed fourth defect, enumerates the original two sourced currents to obtain the physical meeting probability conditional on every native record, and enumerates the auxiliary D/H and D/D current laws. Three edge classes have weights 1, cosh K-1 and sinh K, summing every integer current multiplicity exactly. Rational Pythagorean tangents make all arithmetic exact. Conditional source transfer, inside-record domination, full-record TV, the complete-component acceptance factor, the exterior source-mixture TV, and the source-averaged two-visit substitute are checked separately. Aggregating current counts into the three exact classes suffices for these finite oracles; the count-resolved general identity is justified by the written factorization.

The eight models cover 106653 original physical current-pair states, 1353 exterior-state comparisons and 55 native holes. They include hidden source-free vertices, two different sources, repeated marks, complete source deletion, zero couplings, a cyclic graph with a tail, and a zero cross-defect experiment with disjoint source components. Omitting the independent even crossings fails the source-transfer identity by an explicit positive rational amount. Every check was repeated with byte-identical output. Review is self-review with independent finite oracles, not an independent-agent or proof-assistant certificate.

This changes the earlier random-hole limitation in a specific way. A separation-only estimate remains unavailable for arbitrary perforated domains, but the original **source-weighted** perforated experiment now has an error bounded by its physical defect. A hypothetical vanishing-defect branch therefore cannot retain order-one induced-source error in this experiment. On the other hand, its arbitrary-root version, an original H/H augmented query, unbounded local masses, and growing successive-deletion protocols are not covered. A positive native meeting estimate still needs independent spatial information. Equations (20) and (22) are tools for testing such information, not a positive signal themselves.

The full original target remains unchanged: fixed pure-power normalization, full field convergence, non-Gaussianity and complete conformal covariance have not been constructed. The two peer Pro units are read-only equal-status sources. Only new Ising 3.3.1 files are in this batch. A complete checkout is still unavailable through the local Git transport, so the full repository consistency checker and regeneration of central registry views are not claimed. Its validation rules have not been weakened.
