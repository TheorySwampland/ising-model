# Annealed exterior source neutrality in a large mixed-current buffer

Research date: 2026-10-06. Inspected main: `adfe082d4cecef17f4d1b6b2e08324464f5623b5`. Original obligations investigated: O2/O3, through a quantitative approximation of the current geometry. No original CFT obligation is completed.

The previous [restricted-component disintegration](restricted-component-boundary-sources.md) identifies induced exterior sources and an exact total-variation obstruction to replacing them by a sourceless current. This note bounds that obstruction **on average** for deterministic large buffers in the actual critical model. A complete-component sandwich, with the correct three source normalizers, gives an error of order `N/(R-N)`, uniformly in the source scale, nonnegative source shape, and outer free volume. This does not assert a uniform bound after arbitrary rare conditioning or in a randomly perforated domain next to a native cluster.

The mechanisms reused here are explicitly credited: current-partition vertex log-supermodularity and complete-component factorization; the prior restricted source-mixture calculation; and the reflected-current screen and sliding infrared argument reconstructed in [native localization](native-component-finite-volume-localization.md). The additional result is the three-law comparison and its application to the **joint record/exterior law**. No literature-wide priority or independent mathematical certification is claimed.

[Source record](../input/sources/mixed-buffer-exterior-neutrality.json) | [Exact checker](../checks/check_mixed_buffer_neutrality.py) | [Self-review](review-mixed-buffer-neutrality.md)

## 1. Three finite current laws and two different components

Let H be a finite free, zero-field pair ferromagnet with finite couplings K_e >= 0, and let D be an induced vertex subset. A current has weight

\[
 w_U(n)=\prod_{e\in E(U)}\frac{K_e^{n_e}}{n_e!},\qquad
 Z_U(A)=\sum_{\partial n=A}w_U(n),\qquad Z_U=Z_U(\varnothing).
 \tag{1}
\]

Set Z_empty=1 and an infeasible source partition to zero. These are **current** partitions, equivalently `2^(-|U|)` times the spin partition. They are not the even-subgraph partitions without hyperbolic factors.

Fix a nonzero nonnegative source w supported in D. Put M_w=sum_x w_x sigma_x and V_U=E_U M_w^2, restricting w if necessary. In particular 0<V_D<=V_H. Define Q_HH, Q_DH, Q_DD as follows. Under Q_XY the ordered endpoints have probability `w_a w_b G_X(a,b)/V_X`; the first current is on X with sources a triangle b, and the second is independently sourceless on Y. Here `(X,Y)` is `(H,H)`, `(D,H)`, or `(D,D)`. Embed currents by zero outside their domains. All three use the unchanged source coefficients and original surviving couplings, but each endpoint law uses its own first-domain correlation and variance. Zero pair correlations are handled by the raw current formula. Repeated a=b are retained as marked vertices.

Let C be the component of a in the **full H-support** of the two currents. Its complete marked record is

\[
 r=(a,b,C,n|_{E(C)},m|_{E(C)}).
 \tag{2}
\]

It contains both marks. Later, under Q_DH, S will instead denote the component of a in `(n+m)|_D`. The distinction C versus S is essential. Since n itself joins distinct a,b inside D, both marks also belong to S. For repeated marks this is immediate.

## 2. An exact complete-record sandwich

For C subset D put

\[
 r_U(C)=Z_{U\setminus C}/Z_U.
\]

Ordinary spin GKS gives

\[
 r_H(C)\le r_D(C).
 \tag{3}
\]

For clarity, vertex insertion has ratio

\[
 Z_{U\cup\{v\}}/Z_U
 =E_U\cosh\!\left(\sum_{x\in U}K_{vx}\sigma_x\right).
 \tag{3a}
\]

Expanding the incident interactions expresses this as a cosh prefactor times a sum of nonnegative coefficients multiplying zero-field even spin moments. Enlarging U increases every old moment by GKS, adds nonnegative terms, and adds cosh factors at least one. The insertion ratio is therefore increasing. Iterating proves vertex-set log-supermodularity of Z, and applying it to D and H minus C proves (3). This is not a cumulant coupling-monotonicity claim.

For a legal complete record r wholly in D, let `b(r)=w_a w_b w_C(n_C)w_C(m_C)`. Every crossing count is zero. The exteriors are sourceless on their respective induced domains, so direct factorization gives

\[
 \begin{aligned}
 Q_{HH}(r)&=b(r)r_H(C)^2/V_H,\\
 Q_{DH}(r)&=b(r)r_D(C)r_H(C)/V_D,\\
 Q_{DD}(r)&=b(r)r_D(C)^2/V_D.
 \end{aligned}
 \tag{4}
\]

Consequently

\[
 \boxed{\frac{V_H}{V_D}Q_{HH}(r)\le Q_{DH}(r)\le Q_{DD}(r)
 \quad(C\subseteq D).}
 \tag{5}
\]

The countably many current records have absolutely summable probabilities; no current cutoff is required. All zero couplings and isolated marked vertices are included.

Write

\[
 e_H=Q_{HH}(C\not\subseteq D),\quad
 e_M=Q_{DH}(C\not\subseteq D),\quad
 \ell=1-V_D/V_H\in[0,1).
\]

Summing (5) on inside records yields

\[
 \boxed{\ell\le e_H,\qquad
 0\le e_M\le\frac{e_H-\ell}{1-\ell}\le e_H.}
 \tag{6}
\]

With `TV(P,Q)=sup_A |P(A)-Q(A)|`, all positive mass of Q_DH minus Q_DD lies outside D. Thus

\[
 \boxed{\|Q_{DH}-Q_{DD}\|_{\rm TV}=e_M,\qquad
 \|Q_{HH}-Q_{DD}\|_{\rm TV}=e_H,\qquad
 \|Q_{HH}-Q_{DH}\|_{\rm TV}\le e_H.}
 \tag{7}
\]

These statements concern the complete marked-component records, not the full pair of currents on all of H. The last inequality is not asserted to be an equality. For k independent component records the first equality becomes `1-(1-e_M)^k`; no adaptive successive-deletion conclusion is inferred.

A useful monotonicity is also exact. If D subset H subset H' and the source is in D, applying the same complete-record factorization to H and H' gives

\[
 1-e_{H'}(D)\le\frac{V_H}{V_{H'}}[1-e_H(D)],
 \quad\text{hence}\quad e_H(D)\le e_{H'}(D).
 \tag{8}
\]

Only this exit event is being ordered. There is no assertion of stochastic monotonicity of arbitrary current events, current supports, or restricted joint visits.

## 3. Source-averaged restricted exterior: preserve the observed record

Now work under Q_DH and expose the record `R=(a,b,S)` of the restricted component S. This record keeps both ordered marks and the entire restricted vertex set; it does **not** keep the crossing counts or individual internal current counts. Put

\[
 O=H\setminus D,\qquad U=D\setminus S,\qquad T=H\setminus S,
 \qquad F=E(S,O).
\]

On the event defining R, both currents are zero on S-to-U edges. The H-current m may have nonzero counts g on F. Write A(g) subset S and B(g) subset O for their odd-incidence sets. Define the finite connected internal coefficient

\[
 J_S^{ab}(A)=\sum_{\substack{\partial n_S=a\triangle b,\ \partial m_S=A\\
                        \operatorname{supp}(n_S+m_S)\text{ connected on }S}}
                   w_S(n_S)w_S(m_S).
 \tag{9}
\]

The unchanged source-averaged version of the previous disintegration is

\[
 Q_{DH}(R,\ m|_F=g)
 =\frac{w_aw_b}{V_D Z_D Z_H}
       w_F(g)J_S^{ab}(A(g))Z_UZ_T(B(g)).
 \tag{10}
\]

Indeed n_S has its original two sources, n_U is sourceless, m_S has sources A(g), and m_T has sources B(g). Every omitted crossing edge between S and U has zero count and weight one. Summing these independent pieces proves (10). Thus the earlier sourceless-first calculation extends with its proper `V_D` source normalizer; no endpoint distribution is silently changed.

For R of positive probability put

\[
 R_R(B)=\sum_{g:B(g)=B}w_F(g)J_S^{ab}(A(g)),\qquad
 \lambda_R(B)=\frac{R_R(B)Z_T(B)}{\sum_{B'}R_R(B')Z_T(B')}.
 \tag{11}
\]

These nonnegative weights sum to one. Only finitely many source sets B occur, all on omitted vertices adjacent to S, and all feasible B have even cardinality. Conditional on R,

\[
 \boxed{\mathcal L(n|_U,m|_T\mid R)
   =P_U^\varnothing\otimes\sum_B\lambda_R(B)P_T^B.}
 \tag{12}
\]

Terms with zero source partition are omitted. The first exterior current remains independent after the crossing counts are integrated out.

Define the comparison law by preserving the **actual marginal of R**, then, conditionally on R, sampling independent sourceless free currents on U and T. Denote the actual joint law of `(R,n|_U,m|_T)` by P, this comparison law by P^0, and its error by E_DH=TV(P,P^0). This construction concerns those recorded variables; it does not declare a global sourceless current after replacing an exterior while holding incompatible crossing counts fixed.

Different current source sectors have disjoint supports. Hence the empty sector in (12) is exactly lambda_R(empty) times the proposed free exterior law. Integrating the conditional total variations against the common record marginal gives the exact identity

\[
 \boxed{E_{DH}=E_R[1-\lambda_R(\varnothing)]
 =Q_{DH}\big(\partial(m|_{H\setminus S})\ne\varnothing\big).}
 \tag{13}
\]

A nonempty B(g) forces a positive crossing edge from S to O. As S is connected to a within D, the full component C then exits D. Combining with (6),

\[
 \boxed{E_{DH}\le e_M\le\frac{e_H-\ell}{1-\ell}\le e_H.}
 \tag{14}
\]

The comparison is annealed, not uniform over conditioned records. For epsilon>0 it also gives

\[
 Q_{DH}\left(\operatorname{TV}(\mathcal L(n_U,m_T\mid R),
                      P_U^0\otimes P_T^0)>\epsilon\right)
 \le E_{DH}/\epsilon.
 \tag{15}
\]

For any measurable exterior observable taking values in [0,1], with arbitrary dependence on R, the difference of its expectations under P and P^0 is at most E_DH. For observables bounded in absolute value by one the bound is 2E_DH. This does not control unbounded observables without additional moment estimates.

## 4. The existing rare-history counterexample remains intact

Use the previous four-cycle H=0-1-2-3-0 with all edge tangents t=3/5, take D={0,1}, and use the source w=1_{0}. Thus a=b=0, V_D=V_H=1, and the two currents are sourceless with a retained mark. For the restricted record S=D,

\[
 Q_{DH}(S=D)=153/353,\qquad 1-\lambda_R(\varnothing)=9/34.
 \tag{16}
\]

The other possible restricted record is S={0}. It has only one edge to O and no nonempty feasible exterior source set. Consequently the **averaged** error is

\[
 \boxed{E_{DH}=\frac{153}{353}\frac9{34}=\frac{81}{706}.}
 \tag{17}
\]

This is also the probability that the H-current has full-cycle odd parity. Exact enumeration gives `e_M=121/353` and `e_H=70209/124609`, consistently with (14). These finite formulas are a calibration of the new averaging statement; the conditional counterexample itself belongs to the prior note. They do not identify this finite free graph with a marginal of the full critical lattice.

If H=D, the error is zero. If H minus D has at most one vertex, it is also zero because no nonempty even source set is feasible. Nevertheless the full component may attach through positive even crossing counts. Thus (14)'s source-sector certificate need not capture every exit.

## 5. Actual critical-lattice buffer bound

Let mu be the prescribed nearest-neighbor unit-coupling critical free Ising state on Z^3. Set Lambda_N={|x|_infinity<=N}, D_R={|x|_infinity<R}, with integers R>=2N>=2, and let w>=0, w not identically zero, be supported in Lambda_N. The claim is

\[
 \boxed{\sup_{H\supseteq D_R} E_{D_R,H,w}
 \le\rho_{N,R}:=\min\{1,A N/(R-N)\},\qquad A=324000K^2.}
 \tag{18}
\]

The supremum can be taken over all finite induced outer graphs with free boundary and the original beta_c couplings. Every mixed experiment in (18) uses its genuine source law `w_a w_b G_{D_R}(a,b)/V_{D_R}`. It is not the infinite-state source-pair law with that same denominator substituted by hand. The full-component comparisons (5)-(7) explain its relation to the original full-domain experiment.

### 5.1 The reflected bound applies to the full augmented component

The finite reflected-current inequality reconstructed in `native-component-finite-volume-localization.md`, equations (10)-(14), is

\[
 H_{ab}(B)\le2G(a,\vartheta b).
 \tag{19}
\]

Here H_ab is the **unnormalized full marked component hitting mass** of a sourced current and a sourceless current on the same graph, and B is a reflected separator. The proof uses the squared boundary partition weight, coefficientwise GKS for boundary polynomials, signed-field switching followed by a positive squared exterior partition, and Cauchy--Schwarz. The earlier native application subsequently used odd-component inclusion. That inclusion is unnecessary for the full augmented component used here.

In one common even torus, reflect across each face of D_R together with its distant companion fixed plane. The union bound in (19), before any infinite-volume limit, gives the same estimate directly for the full Q_HH component. Passing to the critical state as justified below and applying MMS gives

\[
 e_\infty^{HH}(D_R)\le\frac{12W^2g(2(R-N))}{V_\infty},
 \quad W=\sum_xw_x,\quad g(s)=G(se_1).
 \tag{20}
\]

This explicitly reuses the full-current content of the existing screen, rather than inferring an augmented escape upper bound from the smaller odd-component probability.

By ADC, arXiv:1912.07973v4, Proposition 5.1 and Theorem 5.6, in this dimension and at beta_c there is K>=1 such that `chi_s<=K(s/r)^2 chi_r` for s>=r>=1. The positive-source Cauchy--Schwarz argument with the spin sum on Lambda_(2N), and MMS shell counting, yield

\[
 V_\infty\ge\frac{W^2\chi_N}{2000K N^3},\qquad
 g(s)\le\frac{27K\chi_N}{sN^2}\quad(s\ge N).
 \tag{21}
\]

For the first inequality, covariance with that spin sum is at least W chi_N, whereas its variance is at most `(4N+1)^3 chi_(4N)<=2000K N^3 chi_N`. For the second, the cube of radius floor(s/3) supplies `chi_s>=s^3g(s)/27`, after which the sliding bound applies. Substitution of s=2(R-N) into (20) proves `e_infinity^{HH}(D_R)<=rho_(N,R)`. This computation uses no critical exponent, plus-boundary magnetization rate, or bubble lower bound. K is left symbolic; A is not a practical numerical buffer certificate.

### 5.2 Local current limits and finite outer-volume uniformity

At fixed finite sources and finite edge set F, for prescribed nonnegative integer counts k,l on F the exact current cylinder formula is

\[
 \begin{aligned}
 &Q_{HH}(a,b,n|_F=k,m|_F=l)\\
 &=\frac{w_aw_b}{V_H}
   \left(\prod_{e\in F}\frac{K_e^{k_e+l_e}}{k_e!l_e!}\right)
 E_H\left[\sigma_{a\triangle b\triangle\partial k}
                    e^{-\sum_{e\in F}K_e\sigma_e}\right]
 E_H\left[\sigma_{\partial l}
                    e^{-\sum_{e\in F}K_e\sigma_e}\right].
 \end{aligned}
 \tag{22}
\]

Removing F from each current partition and converting the remaining partitions to spin tilts proves (22). Repeated marks cancel only in the parity insertion, not in the endpoint record. The two expectations are nonnegative partition ratios. In absolute value each is bounded by exp(sum_F K_e), giving summable factorial tails uniformly in outer volume; V_H stays bounded below by sum_x w_x^2>0.

ADS critical uniqueness identifies the local spin limits of both common tori and free outer boxes with mu. Formula (22) consequently identifies their common current-cylinder limit, including support events obtained by summing counts. The event that the marked full component exits D_R is a finite-edge event, witnessed by a first hit of a face using edges in Lambda_R. Thus (20) is a valid local passage. Taking R to infinity at fixed source shows the full marked component is finite almost surely; this was not presupposed to pass the exit event.

For any finite induced H containing D_R, extend H through free boxes. Equation (8) makes its exit probability at most the limiting one in (20). Equation (14) now proves (18). All outer-volume limits were taken with N,R,w fixed. The subsequent uniformity is supplied by (21), not by interchanging limits.

### 5.3 The exact infinite exterior law also has the bound

One may also let the second current live directly on the full infinite lattice, selected by free exhaustion, while the first stays on D_R. For fixed D_R the source marks and restricted vertex records R range over a finite set. For each R the crossing edges F=E(S,Z^3 minus D_R) form a fixed finite set, so all the possible B are contained in a fixed finite boundary. In (11) divide numerator and denominator by Z_T. The resulting weights depend on the outer graph only through the zero-field source correlations `G_(H minus S)(B)`. These converge through the free exhaustion of the graph with the finite S removed, by ordinary finite-spin free-state convergence. The coefficients R_R(B) are finite and fixed: their defining current sums are bounded by finite internal partition functions times exp(sum_F K_e).

For every nonzero limiting weight, the selected free current law on Z^3 minus S with sources B exists by the same finite-edge spin-tilt formula and factorial bound. If a source correlation is zero its mixture weight is zero and no division is required. Passing (12) on all cylinders therefore constructs the actual conditional law as that finite source mixture. The comparison law uses its selected **sourceless** free exterior at each R. No uniqueness assertion for all Gibbs states on random domains is used.

Different B still specify disjoint source-parity events on the infinite graph: each vertex has finitely many incident edges, and its current parity is local. Applying this disjoint-sector identity again, rather than assuming continuity of total variation under weak convergence, gives

\[
 \boxed{E_{D_R,\infty,w}
 =E_R[1-\lambda_R(\varnothing)]\le\rho_{N,R}.}
 \tag{23}
\]

Equivalently the finite sums for this error converge from the outer free boxes. Thus, with integer L>=2,

\[
 \boxed{\lim_{L\to\infty}\sup_{N\ge1}
 \sup_{\substack{w\ge0,\ w\ne0\\\operatorname{supp}w\subseteq\Lambda_N}}
 E_{D_{LN},\infty,w}=0,\qquad
 E_{D_{LN},\infty,w}\le\min\{1,A/(L-1)\}.}
 \tag{24}
\]

This is a uniform actual-critical-model averaged source-neutrality theorem for a deterministic outer buffer. It does not assert that the entire exterior current configuration is independent of the record; even the comparison law lives on a record-dependent deleted graph.

### 5.4 Relation to the original infinite full-component experiment

The finite record comparisons also extend to the original infinite Q_HH law and the mixed Q_(D_R,infinity) law. To check tightness of complete records rather than assume it, first note that every component of the infinite sourceless current is finite almost surely: adding an independent sourceless current places it inside the full component considered above with a one-site repeated source, and (20) makes that larger component finite. Apply this at countably many vertices. The finite-domain first current under Q_(D_R,infinity) joins only finitely many such finite components, so its full marked component is finite as well.

Each complete finite record is a cylinder requiring specified internal counts and zero crossing counts. Its probability therefore converges through free outer boxes by (22) and its mixed analogue. Both limiting record laws have total mass one on the countable space of finite count-resolved records; pointwise convergence on that space gives total-variation convergence by the elementary discrete Scheffe argument. Thus the inequalities in (7), not a general inference from weak convergence, pass to give

\[
 \boxed{\|Q_{\infty\infty,w}-Q_{D_R\infty,w}\|_{\rm TV}
 \le e_\infty^{HH}(D_R)\le\rho_{N,R}.}
 \tag{25}
\]

The two experiments in (25) still have their respective, correctly normalized endpoint laws. This relates the mixed buffered experiment back to the original source-averaged full augmented component. It is not a TV statement about the entire pair of currents on the infinite lattice, and it is not an identification of augmented-component meeting with the physical two-sourced-current fourth defect.

## 6. What this settles, and the remaining original obstruction

The previous finite source-sector counterexample is compatible with (24): a fixed local domain can have a positive conditional or mean error, while a large buffer suppresses that mean for sources separated from its exterior. Equations (13)-(24) retain those induced sources exactly and only then estimate their total mass. This supplies a controlled outer-exterior replacement for bounded observables and a rigorous most-histories estimate (15).

The sought mixed-current triangle inequality on an arbitrary induced domain remains unproved. In particular the application to a random perforated domain `D=H minus S_native` has an omitted set adjacent to the queried native boundary. Such a domain does not satisfy the separated deterministic-buffer geometry in (18). The present estimate cannot be inserted there as a small error. It also does not justify complete-current source subadditivity for a restricted component without accounting for its exterior source sectors.

An exploratory attempt at raw mixed full-visit comparisons and a restricted triangle bound produced no proof or counterexample. No numerical nonviolation count is part of the evidence for this note. The proven sandwich uses only complete records contained in D and does not certify those stronger eventwise comparisons.

No lower bound on the native meeting probability, no positive critical fourth defect, no fixed pure-power normalization, no full scaling-law uniqueness, and no special conformal covariance follows. The next use of these estimates must retain an independently justified positive contact mechanism in the interior, rather than identify vanishing exterior error with such a mechanism.

## 7. Evidence and maintenance boundary

The checker uses independent spin sums for every induced source partition and exact three-class current sums with weights `1, cosh(K)-1, sinh(K)`. Its component records aggregate counts within those exact classes; the count-resolved general formula (4) is proved algebraically. It checks all three normalized record laws, the sharpened escape budget, exact conditional source mixtures, joint total variation to the record-preserving surrogate, and the rare-history and one-omitted-vertex guards. General critical estimates rest on the analytic proof and identified primary inputs, not finite enumeration.

Review is mathematical self-review and exact finite regression, not independent-agent or proof-assistant certification. The repository-wide consistency checker requires a full checkout. No partial inventory is substituted for that check, and no claim is made that the central registry/status/catalogue were regenerated. Publication status, actual branch checks and output hashes are recorded separately in the delivered manifest.
