# Integer-current plaquette attachment on an actual NS prefix

2026-10-11 UTC. Ising 3.3.4. Author: audit_scale. This is a finite-graph local theorem and a finite-source-law interface, prepared for independent review. Root selected the interface to examine, identified scope requirements and approved the minimal protected-core version; root is a formation contributor, not an independent reviewer. No independent mathematical PASS is claimed here. The original fixed-power, full-scale non-Gaussian conformal-limit problem remains open.

The single-parity attachment and capacity-thinning mechanisms are credited to plain-3's native-spreading-response, equations (3), (10)–(16). The exact parity/count disintegration is older: peer 3.3.2 full-current-boundary-source, CP5–11, and this unit's NS9–11 / CP7–8. What is added here is their explicit lift to the actual two-colour integer-current P and proper Q at the same legal NS prefix, using the true full support, a measurable protected reference core, and all integer padding. This is not a macrocapacity-probability theorem.

## 1. Original laws and the conditional experiment

Let G be a finite connected simple graph with free boundary, zero field and a common coupling J in (0,infinity), and put t=tanh J. Squares below are four-edge simple cycles; they can in particular be actual cubic plaquettes at the fixed J=beta_c. For an even feasible source A, use the full integer current
\[
 \mu_A^H(n)=\frac{\mathbf1_{\{\partial n=A\}}}{Z_A^{\rm cur}(H)}
                  \prod_{e\in E(H)}\frac{J^{n_e}}{n_e!}.
 \tag{DPL1}
\]
No multiplicity cutoff is made.

To identify the intended laws, let \(w\) be a nonzero nonnegative source, \(X=\sum_z w_z\sigma_z\), \(V=E_GX^2\), \(\delta=-\kappa_4(X)/(2V^2)\), \(c=3-2\delta\), and \(\pi_{ab}=w_aw_bG_G(a,b)/V\). P is this unit's original law mu with generating pair (a,b)~pi and independent currents of sources (a triangle b,empty), augmented by an independent target pair (x,y)~pi. Proper Q has initial marks and currents
\[
 Q_0(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
                         {cV^2},
 \qquad (n_1,n_2)\sim
 \mu_{a\triangle b\triangle x\triangle y}^G\otimes\mu_\varnothing^G .
 \tag{DPL2}
\]
All four physical marks are retained, including coincidences. Zero-prior atoms are omitted. This Q is not the older two-independently-sourced-current law called Q_w or Q_f in NS14/CP16.

Run the original pre-fixed vertex/incident-edge policy with nominal initial sources (a triangle b,empty) under both laws. The common stop T is nominal extinction or the decision to stop before the next answer whose edge deletion would separate x and y. Fix an actually legal marked prefix omega at depth k<=T; its queried edges F and parity answers are fixed. H=G-F retains every vertex. Prefix legality includes every earlier policy choice and stop decision. At such a positive-mass prefix the unread currents are independent, with sources
\[
 (A_1,A_2)=
 \begin{cases}
 (S_1,S_2),&P,\\
 (S_1\triangle x\triangle y,S_2),&Q.
 \end{cases}
 \tag{DPL3}
\]
This is the N/JPA cylinder contract, not a new choice of exploration.

Choose finitely many vertex-disjoint squares P_i=(u_i,v_i,q_i,p_i,u_i), all contained in H, after omega is fixed and before any unread cell data are inspected. The orientations and a root r in V(G) are fixed at this stage. Write C for their edge union. The conditional record R used below consists of omega, all first-colour counts on E(G)\C, and all second-colour counts on E(G). Thus it retains every queried integer count in each colour; it also reveals more than the NS prefix. Only positive-mass records are conditioned upon. This is a conditional experiment under P separately and under Q separately, not an assertion that their R records have the same distribution.

The extra recorded counts on F do not alter DPL3: their factorial factors separate once their already recorded parities are fixed. Conditional on R, the first-colour boundary required on every square is fixed. Since the squares are vertex-disjoint, a feasible square has precisely two complementary parity patterns, and different squares have no remaining common source constraint.

## 2. Exact full-count cell kernel

For each colour and edge, the conditional count laws given its parity are
\[
 K_{J,0}(n)=\frac{\mathbf1_{\{n\ {\rm even}\}}J^n}{n!\cosh J},
 \qquad
 K_{J,1}(n)=\frac{\mathbf1_{\{n\ {\rm odd}\}}J^n}{n!\sinh J}.
 \tag{DPL4}
\]
Indeed their unnormalized sums are cosh J and sinh J. Conditional on a feasible full parity configuration, these kernels factor over edges. Consequently, given R, first select one of each square's two parity patterns with weight t to its number of odd edges, independently over squares, and then independently sample every first-colour cell count with DPL4. This is the complete original conditional integer law, with its correct normalizer.

Suppose each square admits a parity pattern with both crossing edges u_i p_i and v_i q_i absent. That pattern, if it exists, is unique: complementary patterns cannot both have these two entries zero. Call the combined reference eta_0. Require eta_0(u_i v_i)=1, and put d_i=eta_0(p_i q_i) in {0,1}. If I_i records toggling all four parities away from eta_0, then
\[
 \mathbb P(I_i=1\mid R)=p_i
   =\frac{t^{2-2d_i}}{1+t^{2-2d_i}}
   \in\left\{\frac{t^2}{1+t^2},\frac12\right\},
 \qquad (I_i)_i\text{ are conditionally independent}.
 \tag{DPL5}
\]
The ratio comes from (3-d_i)-(1+d_i)=2-2d_i odd edges. All even multiplicities have been summed, not set to zero.

This also defines one source-preserving block heat-bath kernel on full integer configurations: keep all four physical marks and all recorded data, resample the selected first-colour cell orbit and its magnitudes according to DPL4–5. On arbitrary feasible orbits use the corresponding two pattern weights even if the canonical crossing-zero pattern does not exist. The formula depends only on the input cell boundary, J and the retained data; toggles preserve the boundary at every vertex. Hence this single algorithm preserves each sourced-current law and, within a fixed legal prefix, preserves P and proper Q separately. It fixes all queried counts and answers, so that prefix and any stop decision already made there remain unchanged. A subsequent NS history, its later stop and any future score may change.

Cell independence here requires the displayed conditioning and pre-specified family. A family selected using its sampled internal parity or magnitude can impose an extra constraint and invalidate DPL5. An extension to a selection rule invariant under every allowed filling of its selected cells would require checking that invariance; no arbitrary adaptive selector is included. Extra conditioning on attachment, collision, a future answer or a later success event also need not preserve independence. Edge-disjointness alone is not used in place of vertex-disjointness for this outside-data proof.

## 3. A protected full-support reference

Form a graph Gamma_0 on all original vertices from: (i) every edge with positive second-colour count, (ii) every edge outside C with positive first-colour count, and (iii) the reference odd edges eta_0 inside C. Inside C this is a minimal reference support, not a claim that a random even count is zero. Let K_0 be the Gamma_0 component of r, including an isolated r. Define the good-record event A by existence of the above reference and all three requirements:
\[
 u_i,v_i\in K_0,\qquad p_i,q_i\notin K_0,\qquad
 \Gamma_0[K_0]-\{u_i v_i:\text{all }i\}
       \text{ is connected on every vertex of }K_0.
 \tag{DPL6}
\]
All of A is R-measurable. The last condition deletes an anchor even if second-colour support would retain it, so it is a deliberately strong sufficient guard. In particular no condition that exterior first-colour components be sourceless is required.

This guard is nonempty in an actual finite cubic free box at any fixed J>0. Take u=(0,0,0), v=(1,0,0), p=(0,1,0), q=(1,1,0), and mark (a,b,x,y)=(u,v,p,q) with positive source weights and root r=a=u. At the empty prefix, condition first-colour counts outside this square to zero. Give the second colour count two on the three-edge path u--(0,0,1)--(1,0,1)--v and zero elsewhere; its boundary is empty. Under P the canonical square has only anchor uv odd; under Q it has uv and pq odd. Both exterior records have positive probability. In either case K_0 consists of u,v and the two upper vertices and survives anchor deletion along the displayed second-colour path; p,q lie outside. This certifies finite local feasibility with four distinct marks. It gives no scale-uniform mass, macroscopic separation, or occupation lower bound.

Let T_i be the union of the Gamma_0 components containing p_i and q_i, including isolated vertices, and let
\[
 B=K_0\cup\bigcup_iT_i .
 \tag{DPL7}
\]
Repeated exterior components are included only once. Let K be the r component of the actual full support supp(n_1+n_2), on the original graph G, after the exact conditional experiment. Queried positive support remains included.

On A, for every filling in that experiment,
\[
 K_0\subseteq K\subseteq B.
 \tag{DPL8}
\]
Moreover each reference exterior component C_0 incident to any selected square I_i=1 is entirely in K. To prove this, first ignore positive even cell counts and use just the fixed background plus sampled odd edges. The surviving reference core is connected by DPL6. A selected square adds both crossings, each directly to this core. If its opposite edge is absent in the reference, the two exterior endpoint components are attached. If selected opposite edges are deleted from an exterior component C_0, every resulting piece contains an endpoint of a deleted edge: a piece with none would already have been disconnected in the originally connected C_0. Every such endpoint has its selected crossing to the core. If no opposite edge is deleted, C_0 remains intact and an incident selected crossing attaches it. This argument permits many squares to share the same exterior component. Retained second-colour edges and positive even counts only add support to this minimal graph. No edge that can vary has an endpoint outside B, and the fixed graph has no edge from B to another Gamma_0 component. This proves the upper inclusion as well.

The integer padding gives a small strengthening of the single-parity inclusion constant. A first-colour even count is positive with probability e_J=1-sech J. For a reference exterior component C_0, select any incident crossing of square i. On I_i=1 all of C_0 is attached. On I_i=0 and a positive count on that crossing, C_0 is also attached: if another selected square deletes an opposite edge of C_0, the preceding piece argument already attaches every piece; otherwise C_0 is unchanged and that positive crossing attaches it. Thus every vertex z of B satisfies
\[
 \mathbb P(z\in K\mid R)\ge
 p_\dagger:=1-\frac{\operatorname{sech}J}{1+t^2}
 =\frac{t^2}{1+t^2}
     +\frac{1-\operatorname{sech}J}{1+t^2}>0 .
 \tag{DPL9}
\]
For core vertices the probability is one. For exterior vertices DPL9 follows from p_i+(1-p_i)e_J and DPL4–5. It does not assert independent component inclusion. Dropping the padding contribution gives the inherited constant p_*=t^2/(1+t^2).

## 4. Conditional capacity and its exact scope

Let G_* be any fixed symmetric positive semidefinite kernel with G_*(z,z)=1 and G_*(z,z')>=0; it can be the unchanged finite-volume covariance or the full critical covariance restricted to this finite graph. For a finite set D put
\[
 \operatorname{cap}_{G_*}(D)=
 \left[\min_{\nu\ge0,\ \operatorname{supp}\nu\subset D,\ \sum\nu=1}
                       \nu G_*\nu\right]^{-1},
 \qquad \operatorname{cap}_{G_*}(\varnothing)=0 .
 \tag{DPL10}
\]
The minimum is positive for nonempty finite D, since nonnegative entries and diagonal one give nu G_* nu>=sum nu_z^2. For any deterministic observation set U, the genuine integer-current conditional law obeys, on A,
\[
 \mathbb E[\operatorname{cap}_{G_*}(K\cap U)\mid R]
       \ge p_\dagger\,\operatorname{cap}_{G_*}(B\cap U).
 \tag{DPL11}
\]
If \(\operatorname{cap}_{G_*}(B\cap U)>0\), also
\[
 \mathbb P\left(\operatorname{cap}_{G_*}(K\cap U)
        \ge \frac{p_\dagger}{2}\operatorname{cap}_{G_*}(B\cap U)
                 \ \middle|\ R\right)
       \ge\frac{p_\dagger}{2-p_\dagger}.
 \tag{DPL12}
\]
These constants are independent of the number of cells and of the sizes of their exterior components.

For completeness, this is the credited capacity-thinning proof with the actual K. For an equilibrium probability charge nu on B cap U, set q_z=P(z in K|R)>=p_dagger and m_z=nu_z 1_{z in K}/q_z. Its expected mass is one, and P(z,z' in K|R)<=min(q_z,q_z') gives E(mG_*m|R)<=p_dagger^{-1}nu G_*nu. Pointwise mass(m)^2<=cap(K cap U) mG_*m, so Cauchy–Schwarz proves DPL11. DPL8 puts cap(K cap U)/cap(B cap U) in [0,1]; its mean is at least p_dagger. Bounding its mean by p_dagger/2 below the threshold and by one above gives DPL12. Empty B cap U is handled by DPL11 alone.

Averaging DPL11 over the positive-mass R records at the fixed prefix, under either original law Lambda=P or Lambda=Q, yields the finite statement
\[
 E_\Lambda[\mathbf1_A\operatorname{cap}_{G_*}(B\cap U)\mid\omega]
 \le p_\dagger^{-1}
 E_\Lambda[\mathbf1_A\operatorname{cap}_{G_*}(K\cap U)\mid\omega].
 \tag{DPL13}
\]
A is not generally predictable in the NS filtration: it uses unread outside counts and the second colour. DPL13 is not a compensator for future scores. It supplies no bound on a sum over prefixes, no positive probability of A with macrocapacity B, and no inverse-image load bound for a plaquette family chosen after looking inside cells. Under P with r=a, K is precisely the original full union component of a and contains b. Under Q the same r-component is well defined, but it need not contain all four physical marks. The measures or root observables have not been identified across P and Q.

## 5. Why holding cell padding fixed is a different experiment

Write a cell count as n_e=2m_e+eta_e. If m_e is held fixed, the weight ratio for changing eta_e from zero to one is J/(2m_e+1), not t. This can destroy any uniform cycle-toggle ratio. On one square take first-colour counts
\[
 (n_1(uv),n_1(vq),n_1(qp),n_1(pu))=(1,0,2m,0),
 \qquad n_2\equiv0 .
 \tag{DPL14}
\]
The first source is {u,v}, every atom has positive probability at every fixed finite J>0, and p,q are outside the full root component {u,v}. The fixed-padding toggle changes these counts to (0,1,2m+1,1), preserves both source boundaries, and attaches the exterior component. Its exact sourced-current probability ratio is
\[
 \frac{J^{2m+3}/(2m+1)!}{J^{2m+1}/(2m)!}
       =\frac{J^2}{2m+1}\longrightarrow0 .
 \tag{DPL15}
\]
Thus even an actual attachment does not have a padding-uniform t^2 change-of-measure cost. This is a finite physical current example, not an asymptotic critical counterexample. It does not satisfy or test the protected-core condition, and does not contradict DPL5, which marginalizes or legitimately resamples cell magnitudes. The queried and outside integer data in DPL1–13 are always retained exactly.

## 6. Attribution, deduplication and remaining work

Plain-3 supplies the exterior-component deletion argument, its strong surviving-core alternative, and the capacity-thinning lemma. Peer 3.3.2 already proves exact count disintegration and disjoint-cycle orbits for arbitrary feasible sources. Own NS14/CP16 already retain complete padding; NB/PC already exploit parity-conditioned reserve layers and plaquette rarity. The finite result here is their same-prefix full-support composition DPL3–13, with an explicit source-universal integer heat-bath and the padding contribution in DPL9; these older mechanisms are not claimed anew.

The source ledger gives exact fresh reading ranges. The deduplication is confined to those inputs and three named local keyword/selected-section checks; it is not a repository-wide proof of novelty. Plain-3 has no independent review file for its spreading note in the fixed work directory inspected here. Its arguments used above were therefore reconstructed directly, rather than accepted from a status label. No old review is counted as a new vote on this manuscript.

Only finite graphs and positive-mass finite conditional records are proved here. No infinite complete outside-current record is conditioned on, and no growing-cell, critical-volume or source-scale interchange is asserted. The free-box critical specialization J=beta_c is literal at each finite box. A useful continuation would require an actual original-law lower bound for eligible protected fibres with order-source-scale capacity, or a different paid selection mechanism. Neither follows from these conditional constants. The new plain-3 scalar amplitude alternatives and the earlier same-H bad-sequence intersection remain unresolved by this note.

No mathematical program, enumeration, current simulation or numerical critical value was used. No received helper was executed. Repository paths, trees, commits, refs, other units and all frozen originals remain untouched; this candidate is stored only as new immutable blobs for later review.
