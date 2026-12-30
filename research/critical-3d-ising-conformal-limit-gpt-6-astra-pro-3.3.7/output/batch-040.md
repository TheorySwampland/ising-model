# Batch 040 — A field-driven wired boundary rate

Unit **Ising 3.3.7**. Scientific report dated **2026-10-13 UTC**.
Mathematical contributors: **/root**, **/root/peer032**, and **/root/audit033**.
One complete new independent noncontributor review: **/root/audit_response**, **scoped PASS**, no required mathematical or source revision.
All three authors have actually read and accepted that review. Their individual records are given in Section 9.
The original three-dimensional critical nearest-neighbor non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. General theorem, physical law and scope — FWB1–3

The complete mathematical object is [A field-driven wired boundary rate on the original critical lattice](../work/field-driven-wired-boundary-rate.md), nine sections, FWB1–44 and all unnumbered proofs. Its principal theorem is the following implication for the original physical Ising model:
\[
 M(u)\le C_m u^e\quad(0<u\le u_0),\qquad 0<e<1
 \quad\Longrightarrow\quad
 a_R\le C R^{-e/(1-e)}
 \quad\text{for every real }R\ge1.
\]
Here
\[
 \Omega_R=[-R,R]^3\cap\mathbb Z^3,\qquad
 M_R^+(u)=\langle\sigma_0\rangle_{\Omega_R,\beta_c,u}^{+},
 \qquad a_R=M_R^+(0),\qquad
 M(u)=\langle\sigma_0\rangle_{\beta_c,u}^{\mathrm f}.
\]
The field \(u\) is the coefficient of \(\sum_x\sigma_x\) in the exponential weight. A physical-field convention \(h\) would have \(u=\beta_c h\). Each unordered nearest-neighbor edge is counted once with coefficient \(\beta_c\). The actual plus-boundary field absorbed inside a finite box is
\[
 b_x=\beta_c\deg_{\Omega_R^c}(x),
\]
including every outside neighbor at edges and corners. The conclusion concerns the finite plus magnetization \(a_R\); no free-state FK arm event replaces it.

The general theorem uses only the displayed positive-field magnetization bound in addition to the original finite Ising identities, ferromagnetic inequalities and free exhaustion. It needs neither a subcritical susceptibility power nor temperature interpolation. H2 and a Gaussian hypothesis are absent from its premises.

The main new interfaces within the identified objects are the finite same-graph comparison in Section 4 and the direct field-only induction in Section 6. Panis's backbone mass bound and the original unit's magnetic comparison-length method retain their source priority. The H2 application in Section 7 improves this unit's RWB037 rate, while the original unit already has a stronger conditional rate. This report does not claim the repository's best boundary exponent or a repository-wide novelty search.

## 2. Finite current conventions and the retained kernel — FWB4–8

Fix a finite physical graph \(G=(V,E)\), nonnegative edge coefficients \(J\), a uniform \(u>0\), and one ghost \(g\) with fixed spin \(\sigma_g=1\). Include \(g\) in current source parity. The physical spin partition function is \(2^{|V|}Z^\varnothing\), and
\[
 m_{G,u}(x)=\frac{Z^{\{x,g\}}}{Z^\varnothing}.
\]
Equal source labels cancel by symmetric difference. These conventions fix the vacuum denominator and prevent an extra factor of \(2\) or \(1/2\).

Use a fixed exploration ordering with all physical edges before ghost edges. A backbone stops at its first visit to its specified endpoint, but may revisit other physical vertices. Its explored set records the odd traversed edges and earlier even edges. Summing the corresponding current counts gives the usual exact product of \(\tanh\), \(\cosh\), and a residual-to-original vacuum partition ratio. All finite source constraints and prefactors are paid before any estimate.

Let
\[
 K_{G,J,u}^{S}(0,x)
 =\sum_{\substack{\gamma:0\to x\ \mathrm{first\ hit}\\
                   \gamma\ \mathrm{physical},\,\gamma\subset S}}
       \rho_{G,J,u}(\gamma),
 \qquad K^S(0,0)=1,
\]
and let \(K_{G,J,u}\) allow all physical first-hit paths in this same \(G\). Thus \(K_G^S\le K_G\) is only a path-subset inequality under one fixed finite law. No monotonicity of \(K\) in physical volume is asserted.

To represent a nonnegative extra field \(b\), add a separately labeled edge of coefficient \(b_x\) parallel to the old \(u\)-edge, both ending at the same ghost. Put the old ghost edge before the added one. Binomial convolution of the two edge-current counts gives precisely the physical field \(u+b\).

For any fixed legal prefix whose explored set contains no added ghost edge, increasing the added fields decreases its weight. Indeed, interpolate the added coefficients as \(t b_x\). The prefactors of the fixed prefix do not depend on \(t\); differentiating its log vacuum ratio gives
\[
 \sum_x b_x\bigl(
     \langle\sigma_x\rangle_{\mathrm{residual},t}
    -\langle\sigma_x\rangle_{\mathrm{full},t}
 \bigr)\le0.
\]
GKS gives the sign because the residual graph only deletes nonnegative couplings or fields. Prove this first where the path weight is positive and extend zero coefficients by finite-volume continuity. This is the precise deletion property used below, with the original positive field retained.

The exploration and last-edge identities originate in [Aizenman–Fernández, Section 4](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf). Their original ordering puts ghost edges first; the present ghost-last ordering follows [Panis, Sections 3.1–3.3, v1](https://arxiv.org/html/2608.24868v1). The explicit proof uses only the legal first-hit cuts described here.

## 3. Restricted last-edge estimate and the endpoint issue — FWB9–11

Fix \(0\in S\subseteq V\) and a physical edge \(f=xy\) with \(x\in S\), \(y\notin S\). Group source-\(\{0,y\}\) backbones whose first exit from \(S\) is this edge. Their prefix can have visited \(x\) previously. Identifying the segment ending at its last visit to \(x\) with a first-hit \(K(0,x)\) path would therefore be unjustified.

The proof instead works with the underlying current event. On the first-exit-by-\(f\) event, \(n_f\) is odd. Set the entire current count on \(f\) to zero. The resulting source set is
\[
 \{0,y\}\triangle\{x,y\}=\{0\}\triangle\{x\}.
\]
Until the first visit to \(x\), neither \(x\) nor \(y\) has been visited; changing the count on \(f\) cannot alter that portion of the exploration. It remains physical and within \(S\). Thus the transformed event is contained in the first-hit event defining \(K_G^S(0,x)\).

Summing the removed odd count gives \(\sinh J_f\). Write it as \(\tanh J_f\cosh J_f\), add back arbitrary even counts, and then drop the even restriction. Throughout this operation the denominator stays the original \(Z_G^\varnothing\). This gives
\[
 \sum_{\alpha:\,\mathrm{first\ exit}\ f}
       \rho_{G,J,u}(\alpha)
 \le \tanh J_f\,K_{G,J,u}^{S}(0,x).
\]
If \(x=0\), the transformed source set is empty. Drop the remaining event and use
\(\cosh J_f\,Z_{G\setminus\{f\}}^\varnothing\le Z_G^\varnothing\), together with \(K^S(0,0)=1\). If \(J_f=0\), the left side vanishes.

This is a restricted form of AF Proposition 4.6's odd/even argument. Revisited vertices and loops are absorbed in the residual current sum; no termwise replacement of a last-hit prefix by a first-hit path is made.

## 4. A finite plus/free comparison at the same positive field — FWB12–17

Suppose \(b\ge0\) vanishes on \(S\ni0\). Define the flux in the original finite free graph at the original uniform field \(u\):
\[
 \Psi_{G,J,u}(S)=
 \sum_{\substack{x\in S,\ y\notin S\\xy\in E}}
     J_{xy}K_{G,J,u}^{S}(0,x).
\]
The finite comparison is
\[
 0\le m_{G,u+b}(0)-m_{G,u}(0)
 \le
 \Psi_{G,J,u}(S)
 \max_{y\in\partial_G^{\mathrm{ext}}S}m_{G,u+b}(y).
\]
An empty crossing set gives zero. The physical coefficient is \(J_{xy}\), becoming \(\beta_c\) on the original lattice.

To prove it, expand \(m_{G,u+b}(0)\) by source-\(\{0,g\}\) backbones and split them according to whether their final ghost edge is old or added. For the old class, no added edge occurs in the explored set: physical steps inspect only physical edges, and the final old edge precedes the added one. The deletion estimate of Section 2 bounds this entire class by \(m_{G,u}(0)\).

Every backbone of the added class must leave \(S\), since \(b\) vanishes there. Cut just after its first physical exit \(xy\). The outside vertex \(y\) is being reached for the first time, so this prefix \(\alpha:0\to y\) is a legitimate first-hit backbone. The explored source constraints leave residual source \(\{y,g\}\). Exact factorization gives the prefix weight times the residual magnetization.

All ghost fields remain in that residual graph. Restoring its deleted physical edges and applying GKS bounds the suffix sum by the original finite \(m_{G,u+b}(y)\). No plus boundary is installed along the erased edges. Next delete the added fields from the legal prefix, group it by its last exit edge, and apply Section 3. Finally \(\tanh J_{xy}\le J_{xy}\) yields the displayed flux.

The parallel-ghost comparison and the plus/free mechanism have their source in [van Engelenburg–Garban–Panis–Severo, v1, Lemmas 5.8 and 5.10](https://arxiv.org/html/2510.23423v1). The present comparison retains the positive field in a same-graph \(K^S\) prefix. It does not use their high-dimensional one-arm estimates or their temperature-interpolation step.

## 5. Backbone total mass and the immediate-ghost subfamily — FWB18–23

For any finite subgraph of the original three-dimensional lattice with physical coefficients \(0\le J_{xy}\le\beta_c\),
\[
 \sum_y K_{G,J,u}(0,y)
 \le\frac{64\,m_{G,u}(0)}{\tanh u}
 \le\frac{128\,M(u)}{u},
 \qquad 0<u\le1,
\]
where the final comparison concerns the original critical graph and its free exhaustion. This is the dimension-independent backbone-mass mechanism of [Panis, Proposition 3.9 (3.21)](https://arxiv.org/html/2608.24868v1), specialized to \(d=3\). No high-dimensional magnetization bound is imported.

For completeness, the main manuscript proves the estimate with a conservative subfamily. Take every physical first-hit path \(\gamma:0\to y\) and append the immediate ghost edge \(yg\). These are distinct members of the full magnetization expansion, so their summed weight is at most \(m_{G,u}(0)\). Equality with the entire expansion is neither needed nor claimed.

After exploring \(\gamma\), let \(R_y\) be only the still-present physical edges incident to \(y\), and write \(H_1\) for the residual graph. Remove \(R_y\) and \(yg\) to get \(H_2\); then \(y\) is an isolated zero-field fair spin. The exact immediate-ghost weight is
\[
 \rho_{H_1}(yg)
 =\tanh u
    \left(\prod_{f\in R_y}\cosh J_f\right)\cosh u\,
    \frac{Z_{H_2}^\varnothing}{Z_{H_1}^\varnothing}.
\]
The spin partition ratio satisfies
\[
 \frac{Z_{H_1}^\varnothing}{Z_{H_2}^\varnothing}
 \le e^{\sum_{f\in R_y}J_f}\cosh u.
\]
Consequently
\[
 \rho_{H_1}(yg)\ge
 \tanh u\prod_{f\in R_y}e^{-J_f}\cosh J_f
 \ge2^{-6}\tanh u.
\]
There are at most six still-present physical incident edges. Already erased edges contribute no extra \(\cosh\). Summing the subfamily, including the empty path at \(y=0\), proves the first bound. The elementary \(\tanh u\ge u/2\) for \(0<u\le1\), followed by finite-free comparison with \(M(u)\), gives the second. All exhaustion comparisons are at fixed \(u>0\).

Panis's Remark 4.2 warns that the relevant general volume monotonicity of \(K\) is unavailable. This argument only compares the physical magnetization in volume; the kernels in Sections 4 and 6 stay on their one original finite graph.

## 6. Shell averaging, noncircular constants and every real radius — FWB24–33

Fix an even \(n=2m\), set \(G=\Omega_n\), and keep this \(G\) and field \(u\) throughout the shell choice. For \(j=0,\ldots,m-1\), use \(S_j=\Omega_j\). A fixed inner endpoint \(x\) can contribute to the outgoing cube boundary only at \(j=|x|_\infty\), and then to at most six edges. Positivity and the same-graph subset inequality give
\[
 \sum_{j=0}^{m-1}\Psi_{\Omega_n,\beta_c,u}(\Omega_j)
 \le6\beta_c\sum_xK_{\Omega_n,\beta_c,u}(0,x)
 \le768\beta_c\,\frac{M(u)}u.
\]
Therefore some \(j\le m-1\) satisfies
\[
 \Psi_{\Omega_n,\beta_c,u}(\Omega_j)
 \le \frac{1536\beta_c}{n}\,\frac{M(u)}u.
\]
This is a deterministic favorable shell for one specified finite graph. The original unit's prior magnetic-mass proof controls an expectation under one common random-radius distribution uniformly over deleted physical-edge graphs. That stronger quantifier is not needed here and is not silently replaced.

Set
\[
 p=\frac e{1-e},\qquad r=\frac1{1-e},\qquad
 er=p,\qquad u_*=\min(u_0,1),\qquad\theta=2^{-p-2}.
\]
Choose constants in this order:
\[
 K\ge\max\{2C_m,\ 2^p u_*^{-e}\},\qquad
 A\ge1\text{ with }1536\beta_c C_mA^{e-1}\le\theta.
\]
Let \(N_0\) be the least dyadic integer at least \((A/u_*)^{1/r}\), and put \(u_n=An^{-r}\) on dyadic scales. Since
\[
 N_0\le2(A/u_*)^{1/r},\qquad
 N_0^p\le2^p A^eu_*^{-e}\le KA^e,
\]
every dyadic \(n\le N_0\) is a valid base:
\[
 M_n^+(u_n)\le1\le KA^en^{-p}.
\]
The small-field hypothesis is used only for dyadic \(n\ge2N_0\). At those scales the shell estimate and \(r(1-e)=1\) give a shell \(S_n\subseteq\Omega_{n/2-1}\) with flux at most \(\theta\).

For an outside neighbor \(y\) of \(S_n\), the one-layer margin ensures
\(y+\Omega_{n/2}\subseteq\Omega_n\). Domain comparison for plus boundaries, followed by monotonicity in the field and \(u_n\le u_{n/2}\), yields
\[
 \langle\sigma_y\rangle_{\Omega_n,\beta_c,u_n}^{+}
 \le M_{n/2}^+(u_n)
 \le M_{n/2}^+(u_{n/2}).
\]
The finite comparison then becomes
\[
 M_n^+(u_n)
 \le M(u_n)+\theta M_{n/2}^+(u_{n/2}).
\]
Induction gives
\[
 M_n^+(u_n)
 \le\bigl(C_m+\theta2^pK\bigr)A^en^{-p}
 \le\frac34KA^en^{-p}.
\]
The choices of \(K,A,N_0\) are not circular, and the finitely many large-field base scales have already been paid. No restriction \(p<1\) is required in this general theorem.

Finally, for every real \(R\ge1\), choose the largest dyadic \(n\le R\), so \(R<2n\). Plus-box monotonicity and field monotonicity give
\[
 a_R\le a_n\le M_n^+(u_n)
 \le KA^en^{-p}\le2^pKA^eR^{-p}.
\]
This completes the stated all-real-radius implication.

## 7. H2 application and the stronger existing conditional result — FWB34–39

Original H2 fixes one normalization constant \(c\) and one exponent \(\Delta\) and asks for the stated covariance limit for all positive real meshes and all real Schwartz probe pairs. It is not assumed only along a sequence. [BS010](../work/boundary-screening.md), specifically BS7–8/BS16, derives from it the all-direction lattice envelope
\[
 G(x)\le C(1+|x|)^{-2\Delta}.
\]
Under that envelope, [CWR021](../work/conditional-wired-boundary-rate.md) already proves, in the strict window \(9/14<\Delta<3/4\),
\[
 M(u)\le C_\Delta u^{e_\Delta},
 \qquad e_\Delta=\frac{14\Delta-9}{18\Delta-9}.
\]
The field-only theorem therefore yields
\[
 a_R\le C_\Delta R^{-p_\Delta},
 \qquad p_\Delta=\frac{14\Delta-9}{4\Delta},
 \qquad R\ge1.
\]
Neither endpoint of the strict window is covered by this application, and it does not establish that the actual exponent belongs to that window.

The comparison with existing proved interfaces is explicit:

| Object | Required inputs used there | Boundary power in this window |
| --- | --- | --- |
| Own [RWB037](../work/renormalized-wired-boundary-rate.md) | Magnetic field power and a subcritical susceptibility power | \((14\Delta-9)/(2(3-2\Delta))\) |
| FWB040 | Magnetic field power alone | \((14\Delta-9)/(4\Delta)\) |
| Original unit [boundary-magnetization-bound.md](../../critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md) | The envelope, sharper local-susceptibility information and temperature/field interpolation | \((14\Delta-9)/(5-4\Delta)\) |

The new power divided by the own037 power is \((3-2\Delta)/(2\Delta)>1\). But the original unit's denominator \(5-4\Delta\) is smaller than \(4\Delta\) throughout this strict window, so its rate is stronger. It also proves the endpoint upper bound \(R^{-3/4}(\log R)^2\) at \(\Delta=3/4\), which FWB040 does not claim.

The prior proof was read as a complete mathematical object. Its local-susceptibility step retains the unsimplified [Duminil-Copin–Panis, Theorem 1.3 proof, equation (1.19), v2](https://arxiv.org/html/2404.05700v2): writing \(p_0=2\Delta\) and \(X=\chi_n\), one obtains
\[
 n^3\lesssim X^2+nX^{1+(2-p_0)/(3-p_0)}.
\]
The envelope absorbs the first term at the required scales and yields
\[
 \chi_n\gtrsim n^{2(3-p_0)/(5-2p_0)},\qquad
 \nu_\Delta^*=\frac{5-4\Delta}{4\Delta}.
\]
Together with the prior temperature/field argument this supplies its stronger conditional boundary exponent. This is not a theorem under an arbitrary magnetic bound alone.

The original unit's complete [magnetic-mass-bound.md](../../critical-3d-ising-conformal-limit/work/magnetic-mass-bound.md) already obtains the baseline \(O(M(u)/u)\) magnetic comparison length from Panis's mass bound and a common random shell. Both prior texts were fixed at public commit [ecc41f912480a80a4c0854db777fcfdfccc799b3](https://github.com/TheorySwampland/ising-model/tree/ecc41f912480a80a4c0854db777fcfdfccc799b3/research/critical-3d-ising-conformal-limit/work). Their respective blobs are c44fe1735b63f28e6693ce17f4bf76cee4900906 and 90f9073d0b1fc2120bb4194af3d61e743d6074bb. Their embedded review and selected historical records are not promoted into a new independent040 review. The bounded comparison is to these identified complete objects; filename inventories and empty searches cannot prove absence of all other precedents.

## 8. Boundary costs, pressure feedback and unpaid original goals — FWB40–44

Within the strict H2 window,
\[
 0<p_\Delta<\frac12<\Delta.
\]
If an already established approximation error is bounded by \(A_a a_{R(a)}\), with \(A_a\le Ca^{-\Delta}\), FWB040 pays the sufficient condition
\[
 R(a)\ge a^{-b},\qquad b>\frac{\Delta}{p_\Delta}>1.
\]
It does not pay a fixed macroscopic buffer \(R(a)\asymp a^{-1}\). Failure of this upper-bound certificate is not a lower bound on the actual approximation error.

The original finite GHS estimate retains the nonzero initial plus mean:
\[
 M(u)\le a_R+CuR^{3-2\Delta}.
\]
Optimizing with \(a_R\lesssim R^{-p_\Delta}\) gives only the field exponent
\[
 \frac{p_\Delta}{3-2\Delta+p_\Delta}
 =\frac{e_\Delta}
        {(3-2\Delta)(1-e_\Delta)+e_\Delta}
 <e_\Delta.
\]
Thus the boundary estimate does not bootstrap its input magnetic exponent. The strict inequality follows from \(3-2\Delta>1\).

For the pressure route to exclude a Gaussian scaling field, the missing magnetic exponent is
\[
 q_*=\frac{\Delta}{3-\Delta}.
\]
Its gap above the available CWR exponent is
\[
 q_*-e_\Delta
 =\frac{(3-4\Delta)(9-8\Delta)}
        {(3-\Delta)(18\Delta-9)}>0.
\]
With the currently available \(e_\Delta\), the relevant mesh power
\((3-\Delta)e_\Delta-\Delta\) is negative and the resulting pressure bound diverges as the mesh tends to zero. If the stronger \(M(u)\lesssim u^{q_*}\) were separately proved, the fixed-large-Laplace-parameter pressure/Portmanteau argument would contradict a nondegenerate Gaussian candidate without requiring exponential uniform integrability. That stronger input is not supplied by this batch.

Accordingly this batch does not establish H2, pure-power amplitude stabilization, all-mesh covariance or law uniqueness, non-Gaussianity, the full Osterwalder–Schrader package, or full Möbius/special-conformal covariance. These remain separate obligations in the original problem. The new conclusion is the field-only boundary interface and its precisely limited applications.

## 9. Sources, complete review, author acceptance and deliverables

The [main manuscript](../work/field-driven-wired-boundary-rate.md) contains every proof. The [handoff](../msg/field-driven-wired-boundary-rate.md) records the actual actor-by-actor source intervals, fixed identities, original-unit comparison and preserved pre-review prefix. The [complete new review](../work/review-field-driven-wired-boundary-rate.md) independently evaluates all nine sections and every proof. Source attribution is part of the scientific statement:

| Primary source | Adopted content and limits |
| --- | --- |
| [AF, author PDF, Section 4](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) | Current exploration, first-hit convention, path weights, and Proposition4.6 odd/even last-edge method. No high-dimensional conclusion is used. |
| [Panis, arXiv:2608.24868v1](https://arxiv.org/html/2608.24868v1) | Source/field conventions, ghost-last order, general finite expansion and the dimension-independent Proposition3.9 mass mechanism. The high-dimensional scaling theorem is not a premise. |
| [EGPS, arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1) | Parallel-ghost field comparison and finite plus/free mechanism, Lemmas5.8/5.10. Its high-dimensional estimates and temperature interpolation are not adopted here. |
| [DCP, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) | Definition1.1 and Theorems1.2–1.3, especially the full proof of1.3 and (1.19), to check the stronger existing conditional rate. Not a premise of the general FWB theorem. |

Author audit033 actually read AF extracted text653–1179, including the complete operative754–1071; Panis official HTML0–170 and continuous415–741; EGPS1393–1609; DCP0–158. The exact uses, clipped-output repairs and own BS/CWR/RWB dependencies are in handoff §§4–6. No PDF pixels were inspected in this batch. Root and peer032 have separate actual-source records; their readings are not attributed to audit033.

The new reviewer audit_response actually read final main1–170/171–330/331–483 and pre1–92, with metadata, then the necessary primary and own/prior sources. Its source record includes AF756–1071, Panis0–161 and415–659, EGPS121–160 and1387–1581, DCP78–141, BS1–235, CWR1–275, all390 lines of RWB, and all411/384 lines of the identified original boundary/mass texts. These are text readings, not pixel checks. Its original-unit reading includes embedded review text but does not claim the underlying historical review sessions or a fresh full-ledger audit.

The saved review consists of12 sections,129 LF and20,151 B. After actual whole readback1–110/111–129 and three-object metadata, the reviewer took a separate clock at **2026-10-13 02:00:56 UTC**. Its verdict is **scoped PASS** for the entire fixed mathematical object, with no mandatory mathematics/source revision and no R1. There is exactly one new independent noncontributor review; the three authors' agreement is not three additional votes.

Actual subsequent author decisions are:

| Actor | Completed reading and identity check | Separate UTC clock | Decision |
| --- | --- | --- | --- |
| root | Whole review1–70/71–129; main/pre/review metadata and original92-line prefix. Prior full main483/pre92 read completed01:42:53. | 2026-10-13 02:02:31 | Unreserved acceptance of the full scoped PASS and limitations. |
| peer032 | Whole main1–165/166–330/331–483, pre92, review1–75/76–129; three identities and original prefix. | 2026-10-13 02:02:41 | Unreserved acceptance; no changes. |
| audit033 | Whole review1–75/76–129; main/pre/review metadata. Prior final main/pre author readbacks completed01:30:02/01:35:01. | 2026-10-13 02:07:11 | Unreserved acceptance; no changes. |

Only handoff §8, lines93–104, was then appended. Audit033 actually read all twelve appended lines, checked the final handoff plus unchanged main/review and the exact original92-line prefix, and separately took clock **2026-10-13 02:08:15 UTC**. This records the completed append and does not pre-record another actor's later append verification or a remote publication.

Subsequently peer032 reported its actual whole reading of appended lines93–104 and metadata/prefix verification, followed by separate clock **02:09:01 UTC**. Reviewer audit_response independently reported the same bounded append reading and main/review/final-handoff/prefix check, followed by separate clock **02:09:03 UTC**. Both found the recorded acceptance consistent with the unchanged reviewed object; neither action creates another review vote or a revision round.

The frozen scientific objects at that check are:

| Object | Bytes / LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| Main | 32,475 /483 | 0b6c6c79e199d51769bec112379c81b24c247b98 | 8163f9ef74b0836a4602fcec71c9805b3b9b36bd0f3fa93242165dfb84ade70b |
| Complete review | 20,151 /129 | a5fdccfecda3a063455accf45064bf2a9faa2a9e | 4eac0e360d8b6c60e03b4f3df6fadba8a3e3adc471f67b47ceeb1ed3079fdef0 |
| Final handoff | 21,183 /104 | 2779f0d31312da36db8c6ebdc4c7b5f72142ac51 | 997087f8fb431d81934a2f42d93453e908e06aa742260b7f272679f6d70462aa |
| Preserved pre-review prefix | 18,358 /92 | 03e618dc5c5f61c5dd6939ba37f4fa87c431b578 | a19f35f657d322f7c9fce8b427c9b9cc648cfacceb9add8e284f8dbce3983b85 |

All four byte objects have zero CR and a final LF. This report's own final identity is to be computed after its actual saved-file readback, so it does not contain a self-referential hash. All mathematics was done by hand; text/byte/hash checks are not mathematical tests or simulations. Only this unit's designated040 paths were written. Other units were read-only.

No future commit or forum post is claimed here. Remote publication and its readback belong to the actual subsequent publication record. The original problem remains open, and the available field-only interface can be used only with its stated magnetic input.
