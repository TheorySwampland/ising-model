# Independent review: finite FK pair response, edge tilt, and sufficient source-separation events

Reviewer: /root/batch44_author_recovery. This is one independent review of the new mathematical formation by /root/batch45_review_recovery, not an additional B47/B48 review and not part of the separate B49/exploratory absorption-obstruction vote. I did not form this note, supply its FK identities, or take part in its author-side argument. Root's request supplied the object and intended scope but no prior review conclusion.

## 1. Exact object, actual intake, and verdict

The sole reviewed candidate is Git blob b2c622d1e79aea99d9bba0de6cdd5711541802cc, 18158 bytes / 235 LF / 18073 characters, SHA256 1bbd173e11fd478773cef16de62bade938d1038e83d345d4372020b42f9c00da. I fetched and personally read its complete original serialization: characters [0,10000) at 2026-10-13 03:59:26 UTC and [10000,18073) at 03:59:30 UTC. This covers Sections 1–9, every displayed formula, the conditional diagnostics, all degeneracies, source statements, and the delivery boundary.

**Verdict: scoped PASS, 0 mathematical R1.** F1–F6, with their stated finite zero-field ferromagnetic assumptions and nonnegative observable source, are valid. F1/F3 are exact decompositions including their covariance remainder; F2/F5/F6 retain only a sufficient positive contribution. The arbitrary-pair and actual-edge formulas have different laws/factors, correctly distinguished in the note. C1–C2 receive no certification as established arbitrary-graph KS inequalities: their status remains conditional. The current identities R1/R2 are checked as a restatement, with no novelty or newly read earlier-batch-source claim.

No positive lower bound for the required source-separation mass under actual BFS histories is established. This vote does not pay the critical RI macro budget or the non-Gaussian conformal-limit goal, and does not itself adopt or publish a new batch.

Suggested review path: msg/finite-fk-pair-response-independent-review.md. Only an unreachable review blob is created.

## 2. Finite assumptions and conditional KS algebra

Throughout the checked finite theorem, H has finitely many vertices and genuine edges with distinct endpoints, all couplings are finite real numbers \(\kappa_e\ge0\), and the field is zero. The profile \(z\ge0\) is an observable weight, held fixed in each coupling derivative. A history may select this deterministic finite graph/profile; it does not authorize replacing a conditional spin/FK law by a fresh free law without its own interface.

Direct finite differentiation gives \(D_{uv}=\partial_{\kappa_{uv}}\langle U^2\rangle\) on an edge. The four-cumulant expansion has the two cross-pair contractions \(2F_aF_b\), including coincident source labels. Contracting the two stated endpoint terms over \(z_xz_y\theta_{ab}\) gives exactly \(2\sum_x z_xF_xM_\theta(x)\); both source endpoints contribute.

The full pointwise arbitrary-graph inequality is not proved or fully specified as an independent theorem in this checkpoint. I therefore check the algebra from its explicitly conditional symmetric-incidence C1, rather than silently supplying that missing theorem. With \(c_e=\kappa_e[M_\theta(u)+M_\theta(v)]\), C1 is \(T+\sum_Ac_eD_e+\sum_{A^c}c_eD_e\ge R\). Nonnegative \(D_e\), proved independently by F2, gives \(\sum_Ac_eD_e\le b_AT\). Consequently \((1+b_A)T\ge R-E_{\rm out}\) follows with the stated direction. The outside nonnegative term cannot be omitted on the right to strengthen the conclusion. Edges with \(\theta_e=0\) stay outside; if A is empty the max/division step is not invoked and the underlying zero-weight identity is trivial.

The row estimate follows by \(ab\le(a^2+b^2)/2\), followed by collecting incident weights at each vertex. Its factor \(d_{\theta,\max}/2\) is correct. Neither this finite bound nor C1 identifies a three-dimensional critical bubble or a translation-invariant susceptibility square. If this conditional route is later promoted to a theorem, its exact pointwise kernel, orientation and coefficients still require a separate proof.

## 3. Three-leaf star and endpoint convention

For the tree with source \(\sigma_a+\sigma_b\), independent bond variables give \(U^2=2+2\eta_{oa}\eta_{ob}\). Thus
\[
D_{ov}=0,\qquad D_{oa}=D_{ob}=2t(1-t^2).
\]
The displayed potentials \(F_o=2t,F_v=2t^2,F_a=F_b=1+t^2\) and kernel values \(M(o)=M(v)=t,M(a)=M(b)=t^3\) follow directly from tree distances. Substitution gives \(2Q=8t^3\), \(E_{\rm src}=4t^3(1+t^2)\), and the positive remainder \(4t^3(1-t^2)\).

The two outside edges in the symmetric kernel contribute \(4\kappa t^2(1+t^2)(1-t^2)\). Its ratio to the remainder is \(\kappa(1+t^2)/t\ge1\), since \(\kappa=\operatorname{arctanh}t\ge t\). Choosing only the leaf endpoint on each outside edge instead gives \(4\kappa t^4(1-t^2)\), requiring \(1\le\kappa t\). Small positive \(\kappa\) violates this. This correctly refutes that single-terminal arbitrary-graph interpretation; it is not a refutation of a torus theorem with different assumptions or incidence conventions. No critical-bubble claim is needed.

## 4. Complete FK covariance identity and its positive part

I reconstructed the finite representation from
\[
e^{\kappa_e\sigma_u\sigma_v}
=e^{\kappa_e}\big[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\big],
\qquad p_e=1-e^{-2\kappa_e}.
\]
Expanding over bonds and summing signs yields the free \(q=2\) weight with all isolated vertices counted; conditional cluster signs are independent and uniform. Thus the coupling convention is correct, including nonuniform couplings.

Given a bond configuration, write \(U=\sum_CZ_C\eta_C\), \(S=\sum_CZ_C^2\), and \(I=\mathbf1_{\{u\leftrightarrow v\}}\). Then
\[
\mathbb E(U^2\mid\omega)=S,\qquad
\mathbb E(\sigma_u\sigma_v\mid\omega)=I.
\]
If \(I=1\), the conditional product expectation is S. If \(I=0\), only the two ordered cross terms using \(C_u,C_v\) survive independent sign averaging. Therefore
\[
\mathbb E(U^2\sigma_u\sigma_v\mid\omega)
=SI+2Z_{C_u}Z_{C_v}(1-I).
\]
Subtracting \(\phi(S)\phi(I)\) proves exactly F1, including its covariance remainder. This uses no adjacency of u,v.

For nonnegative z, merging cluster masses A,B increases S by \(2AB\ge0\), and I is increasing. For the finite FK measure, component count is supermodular and the positive product weights cancel in the lattice-condition ratio, so the q=2 measure satisfies FKG. Hence \(\operatorname{Cov}_\phi(S,I)\ge0\) and F2 follows. Zero edge parameters follow by deleting those deterministic closed edges or continuity. The same exact F1 is algebraically valid for signed z, but S need not then be increasing and F2 is not justified. The note correctly separates these statements.

I additionally checked the primary representation interface in [Grimmett, arXiv:0901.1625v2](https://arxiv.org/pdf/0901.1625): the actual retrieved text L0–505 was personally read, particularly Section 2 L44–128, completed by 2026-10-13 04:01:00 UTC. It provides a finite nonuniform nonnegative-coupling model, cluster coloring, and the stated FKG interface. Its Potts parameter is \(J=2\kappa\); with zero field the isolated ghost contributes only a cancelling constant. I do not claim a complete 527-line reading or a screenshot reading.

## 5. Exact tilt, bridge reduction, and degeneracies

Fix an actual edge e and delete only that edge, retaining its endpoints and all other vertices/couplings. For \(L=\sigma_u\sigma_v\), \(L^2=1\), put \(m=\langle X\rangle_-\), \(n=\langle XL\rangle_-\), \(g=\langle L\rangle_-\), and \(t=\tanh\kappa_e\). The three tilted quantities are
\[
\langle X\rangle_H=\frac{m+tn}{1+tg},\quad
\langle L\rangle_H=\frac{g+t}{1+tg},\quad
\langle XL\rangle_H=\frac{n+tm}{1+tg}.
\]
Their covariance numerator is \((1-t^2)(n-mg)\). Thus F3 has precisely \(a_e=(1-t^2)/(1+tg)^2\), multiplying BOTH terms of F1 on H-minus. No partition-ratio factor or factor of 2 is missing.

For a bridge, u and v lie in different graph components after deletion. Their correlation g and connection indicator I vanish, the two FK laws factor, and their expected source-cluster masses are \(A_e,B_e\) by the coloring two-point identity. F4 is consequently \(2(1-t^2)A_eB_e\), irrespective of cycles inside either side or further disconnected components. The relations \(F_u=A_e+tB_e\), \(F_v=tA_e+B_e\) follow by conditioning through the bridge. Their product has same-side terms, so it cannot replace \(A_eB_e\) in a positive lower bound. The star has all source on one side and gives zero again.

All stated degeneracies check out: u=v has L=I=1 and D=0; an empty source gives zero; one nonzero source makes U-squared and S constant and the disconnected-cluster product zero. Disconnected H is permitted. If u,v are in distinct graph components, F1 factorizes to \(D_H(u,v)=2F_uF_v\), a pair response or derivative of an added zero-strength edge, not a nonzero existing correlation. For \(\kappa_e=0\), t=0 and \(a_e=1\). The single-edge example gives \(2ab(1-t^2)\) directly and from F3/F4. No zero source normalization is used.

## 6. Quantitative events, direct pair use, and sufficiency only

Since \(0\le g\le1\) and \(0\le t<1\),
\[
a_e\ge\frac{1-t^2}{(1+t)^2}
=\frac{1-t}{1+t}=e^{-2\kappa_e}.
\]
On the event with distinct clusters and masses at least the fixed nonnegative thresholds m,n, their product is at least mn. Discarding the nonnegative covariance remainder in F3 proves F5 with its factor \(2e^{-2\kappa_e}\). Multiplication by nonnegative edge weights and \(\kappa_e\le\kappa_*\) gives F6 with exactly \(2e^{-2\kappa_*}\). Thresholds may be selected from a frozen deterministic history; the displayed constants are not arbitrary random functions of the fresh FK configuration.

For a pair in the original base graph, F2 instead uses the fresh law \(\phi_H\), with no edge deletion and no exponential factor. Substituting this into a separately proved pair-budget inequality requires all of its constants and hypotheses. The note preserves this distinction correctly.

These event terms give sufficient conditions, not a characterization of the total response: F1/F3 also have a covariance remainder that could contribute even when the retained mass event does not pay. The fresh law on an assigned finite graph has not been identified with an arbitrary history-conditioned original law. Nor does FKG permit multiplication of marginal mass probabilities in an event that also includes decreasing disconnection. No scale-uniform estimate, joint history mass, or actual BFS positive budget is proved by F5/F6.

## 7. Current restatement R1/R2: switching and repeated labels

I independently checked the finite combinatorial switching step, without counting it as new formation. Expand finite Ising correlations with current weights and use symmetric-difference source sets. Let \(A=x\triangle y\triangle u\triangle v\). The four-spin expectation times \(Z_\emptyset^2\) is the sum over currents of sources A and empty. Switching the u-v source pair converts the product of the two two-point partition functions into the portion of that same sum on \(u\leftrightarrow v\). Subtraction therefore gives the displayed unnormalized covariance sum on \(u\not\leftrightarrow v\).

For four distinct labels on this event, the even number of source vertices in every connected component forces exactly one of x,y into u's component and the other into v's component. The two channels are disjoint. Switching the appropriate connected pair preserves the total multigraph, hence the disconnection event, and gives the two source assignments in the note. Summing \(z_xz_y\) and exchanging x,y in the second term gives precisely the factor 2 in R1.

This also handles coincidences: if x=y and u differs from v, source parity forces u and v to connect, so the contribution is zero. If x=u,y=v, only the empty/empty source channel can contribute on disconnection; the crossed channel is forced to connect u,v. The reverse coincidence selects the other channel. The remaining single-label coincidences use the same component parity rule. For u=v the disconnection event is empty and D=0. Thus there is no duplicate counting of surviving channels. If a source partition function vanishes, the unnormalized definition gives zero without conditioning on an impossible current law.

For \(F_uF_v>0\), the two source-label distributions each sum to one, and their independent mixture of the corresponding current probabilities is exactly the normalized sum in R1. This proves R2. If either F is zero, its nonnegative weighted source terms vanish and one uses R1 rather than a normalized probability. The source-biased double-current law is distinct from fresh FK disconnection and from RI avoidance. R2 itself gives no lower bound.

## 8. Source provenance, full scope, and completion

The author attributes partial KS and Björnberg readings and earlier B45/B46 current interfaces. I have read those attributions in the full candidate but have not independently repeated the stated historical reads, verified their tool timestamps, or newly read those complete papers/batch artifacts. In particular I do not inherit the author's primary-source coverage or certify a missing arbitrary-graph KS extension. My only fresh primary retrieval for this review is the precisely stated Grimmett range above; the finite algebra, tilt, sign expansions and current switching were independently reconstructed here.

This is a complete review of the submitted 235 LF, including Sections 1–4 and 8–9 as scoped diagnostics/provenance/restatement, not a fragmentary F1–F6 vote. No mathematical R1 was found. The required finite nonnegative-source assumptions, fresh-law distinction, exact covariance remainder, incidence limitation, degeneracies and original OPEN status are preserved. The absence of an explicit proved pointwise KS theorem is an acknowledged unproved premise, not a theorem this PASS supplies.

All independent reconstruction and scope checking were completed by 2026-10-13 04:04:03 UTC before this review string was created. Postcreation GitHub retrieval, actual complete self-read, exact hash and final no-edit status will be reported separately when performed. No future reception or publication is prefilled. No candidate, main, NAV, other unit or Forum is modified.
