# Bounded peer intake: conditional FK wiring and the physical FCS response gap

Unit **Ising 3.3.7**; intake **034**; 2026-10-12 UTC. Recorder: **/root/peer032**, at the current root's request.
This is an actual bounded source intake, not a new independent mathematical review, a peer priority judgment, or a proof of a positive macroscopic response.
The original critical three-dimensional nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. Immutable object and actual adoption boundary

The GitHub plugin actually resolved commit **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**, dated **2026-10-12T22:28:08Z**, with title “Ising 3.3.10 batch 37: bound actual obstacle loss by conditional FK wiring and cavity costs”.
Its parent is **b8cbfc36d31b0a551570f10b459fee0027ed3ecc**, and root tree **2707cd2c2a542aca8fa47fe57642cdf56ac595b7**.
The peer base is **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/**. The reader used its observed README paths, not a guessed main name.
README LF1–55 were actually read; the new batch-37 prefix is LF1–29. Its whole-file plugin blob is **1d47f3e98bc6f7b5fddd01ae7900fa578f6e4b73**; no whole-README read or whole-README byte/hash claim is made.

The complete report, main, review, selected verbatim review/acceptance records, necessary direct proofs and relevant own FCS text were actually read as listed below.
The current root received the intake conclusion and agreed that fixed-C auxiliary comparisons need not replace the original marked law. This does not assert that the current root directly read any peer source body.
The completed source-read and identity-check clock was **2026-10-12 22:53:37 UTC**. This is the source-intake checkpoint, not this newly written file's later readback/freeze time.
No mathematical program, enumeration, simulation, CAS, remote mutation, publication or Forum action was performed by this reader. Python via uv was used only for text, bytes, line counts, hashes and exact status reversals.

## 2. What the peer result proves, with its original law and costs

CWC means the peer main **work/conditional-wiring-cavity-bound.md**. Its base Ising law is the original zero-field unit-NN model on Z^3 at beta_c.
The source w is deterministic, nonnegative, nonzero and summable. Ordered pairs and repeated endpoints remain present:
\[
V_w(D)=\sum_{x,y\in D}w_xw_yG_D(x,y),\qquad
V_w=V_w(\mathbb Z^3)\in(0,\|w\|_1^2].
\]
Here G_D is the canonical induced free covariance, zero when an endpoint is absent. The unmodified full Gaussian source w_R(x)=exp(-|x|^2/(2R^2)) is allowed for every fixed real R>=1. No source-dependent replacement of V_w occurs.

For a fixed finite set K of original edges, let H=E\setminus K, retaining all vertices, and t=tanh(beta_c). Under the free q=2 FK law phi_H, I_A says that every H-open cluster has even A-parity.
CWC8 identifies the true density and vacuum restriction law:
\[
D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B},\quad
Z_K=\phi_HD_K\ge1,\quad
d\psi_K=(D_K/Z_K)d\phi_H,\quad
q_K(B)=t^{|B|}\phi_HI_{\partial B}/Z_K.
\]
The law psi_K is the actual H-edge marginal of the full FK law. The label q_K is an original vacuum-current odd-edge restriction, not the physical folded q sector or its source-marked component law.
Feasible B have even boundary in each deterministic H-component. Write d_K for the sum of t^{|B|} over precisely these feasible labels; it is not silently replaced by the sum over all labels.

A finite plaquette repair P(K) in the full cubic ambient graph satisfies |P(K)|<=12|K| and repairs every feasible label. Define Q_K={P(K) all open} and J_K={D_K=d_K}.
Then phi_H(Q_K)>=t^{|P(K)|}>0, Q_K is contained in J_K, and the density is constant on either event. CWC13 therefore gives psi_K(.|T)=phi_H(.|T) for T=Q_K or J_K.
Association of psi_K is justified because it is an actual full-FK coordinate marginal. No claim that an arbitrary increasing density tilt preserves association is used.
For S_H(z)=sum_{x,y}z_xz_y 1{x connected to y in H}, define
\[
C_K^P(z)=\phi_H(S_H(z)\mid Q_K)-\phi_HS_H(z),\quad
C_K^J(z)=\phi_H(S_H(z)\mid J_K)-\phi_HS_H(z),\quad
C_K^*(z)=\min(C_K^P(z),C_K^J(z)).
\]
The actual outside marginal increment lies in [0,C_K^*(z)], and each conditional increment lies in [0,||z||_1^2]. The minimum is pointwise, before averaging.
Q_K subset J_K does not order the two conditional laws or their increments. Local repair support does not localize the full source-cluster masses or pay a uniform conditional influence bound.
CWC17's rank formula retains the deterministic correction r_K=n_K-k_K-(c_H-1); J_K={r_K=0}. This rank identity is not a positive source-mass or response-amplitude estimate.

The stronger CWC18–19 statement is essential here. If z is supported in one deterministic H-component, then on J_K a full open path between its endpoints cannot create a new H connection.
Indeed its K-edge restriction B is feasible, by closing the path with a deterministic H path; the parities of its H edges and of B force the two endpoints into the same H-open cluster.
Full-FK association and the constant-density identity consequently imply
\[
0\le L_K(z):=G_E(z,z)-G_H(z,z)\le C_K^*(z).
\]
This is the full same-source loss, not only the H-marginal increment. Without the same-component hypothesis there is an additional nonnegative fragmentation term.

For the peer's ordinary external capacity obstacle O^u, the precise law is P(O^u intersect F=empty)=exp(-u cap_g(F)), with g=(-Delta)^(-1), rate one per directed NN edge, total rate six, and gamma=g(0).
Let theta(u) be the probability that the origin belongs to some infinite vacant component; no uniqueness is required. Let A_w(u)=E V_w((O^u)^c)/V_w.
For each finite obstacle chosen from O^u before a fresh FK draw, the covariance-weighted finite-cavity fee is at most 2[1-theta(u)]V_w and endpoint-removal fee at most 2[1-exp(-u/gamma)]V_w.
CWC proves theta(u)->1 as u decreases to zero, using ordinary interlacement percolation and the exact conversion g_disc=6g, hence native intensity u corresponds to standard intensity 6u. It supplies no rate or fractional-obstacle extension.
With finite obstacle cutoff N taken first at fixed w,u, its final bound is
\[
0\le\mathcal I_w(u)/V_w\le1-A_w(u)
\le\mathfrak W_w(u)+2[1-\theta(u)]+2[1-e^{-u/\gamma}],
\quad
\mathfrak W_w(u)=\liminf_N E\,C^*_{K_N}(w1_{O_N^c})/V_w .
\]
There is no N-monotonicity or limit of the conditional increments, no interchange of expectation and liminf, and no infinite all-open conditional law.
The fixed-source cutoff uses original plus magnetizations m_N and the uniform all-induced-domain estimate
\[
0\le V_w(D)-V_w(D\cap Q_N)
\le2\|w\|_1\sum_{x\notin Q_N}w_x+
4\|w\|_1\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0.
\]
This convergence is at fixed w, not a prescribed cutoff N(R) or a critical decay rate.

The direct predecessor ORM27 defines the nonnegative atomless integrated retained-endpoint loss measure by integrating its finite response before the free-volume limit. It proves
0<=1-A_w(u)-I_w(u)/V_w<=2u/gamma.
No pointwise limiting response density, absolute continuity, or positive retained-response mass is asserted.
Thus a positive loss liminf requires a positive conditional-budget liminf in CWC. The converse is not established. The ordinary obstacle error fees do not themselves provide a lower bound.

## 3. Exact own FCS physical-law matching

The reader actually re-read own **work/folded-cluster-source-law.md**, LF1–165 and 166–287, in this intake.
Its immutable content is **37,217 B /422 LF**, blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, SHA256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**.
This is the source previously read completely in earlier object-specific work; the present fresh range is stated separately and does not create another FCS review vote.

FCS1/LF9–16 uses the original physical mu and q_x=(sigma_x-sigma_theta(x))/2, r_x=(sigma_x+sigma_theta(x))/2. Its hidden conditional q/t sign graphs have upper coefficients 2beta_c and plane coefficients beta_c.
Those hidden graphs are not the baseline called nu_C^0 in FCS21.
FCS LF176 explicitly states: “Let \(\nu_C^0\) be the free spin law on \(\mathbb Z^3\setminus(C\cup\theta C)\) at the original coefficient. It is unique.”
The proof deletes finitely many original interactions, uses the bounded-local-tilt DLR bijection and original uniqueness, and integrates the isolated removed spins. It is a physical whole-graph law.

For a complete active q component C, FCS10–12/LF111–150 retains all original physical edges outside C union theta C at coefficient beta_c and adds precisely the reflection edges
\[
y\leftrightarrow\theta y,\qquad
h_C(y)=\beta_c\,\#\{x\in C:x\sim y\},\qquad y\in H\setminus C.
\]
The two removed physical edges from a q vertex to a plane vertex cancel in their exponent. There is no plane field or added h_C(i), and original plane bonds remain counted once.
FCS15–16/LF178–189 proves the actual complete-event exterior law
\[
\nu_C^h(d\sigma)=
\frac{\exp(\sum_yh_C(y)\sigma_y\sigma_{\theta y})}
     {\nu_C^0\exp(\sum_yh_C(y)\sigma_y\sigma_{\theta y})}
\,\nu_C^0(d\sigma),\qquad
\operatorname{Law}(\sigma_{\mathrm{outside}}\mid E_C)=\nu_C^h.
\]
This finite modification is unique; fixed-C free boxes converge to it. The rungs connect the open halves, so physical conditional-iid across the plane is not asserted for nu_C^h.

Take a nonzero nonnegative summable upper source w, with finite sources first as in FCS. Its source law retains the full marks and normalizer:
\[
Q_w=\sum_xw_xq_x,\quad z_w=\mu Q_w^2,\quad
W_C=\sum_{x\in C}w_x,\quad
\pi_w(C)=W_C^2\mathbb B(E_C)/z_w,\quad \sum_C\pi_w(C)=1 .
\]
Equivalently the membership tilt is A_w(D)rho(dD)/z_w, where here A_w(D)=E[Q_w^2|D], not the peer's obstacle ratio A_w(u).
Its mark kernel is w_xw_y[G(x,y)-G(x,theta y)]/(2z_w); repeated marks still require q activity.
No ordinary-current, independent-replica, hard-path or fixed-root law replaces this one. Conditioning only a selected path is a mixture over complete C with its actual selector likelihood.
FCS's order is fixed source and fixed finite C, outer physical free-volume passage, countable complete-C law, fixed-scale l1 restoration if needed, then varying mesh.

For W=T_l^2, T_l=sum_{i in P}l_i sigma_i with nonzero summable l>=0, put z_l=mu T_l^2 and v_w=Var_mu(U_w|full microscopic plane).
FCS20–22/LF232–261 gives
\[
B_W=-\operatorname{Cov}(v_w,W),\quad
d_W(C)=\mu W-\nu_C^0(W)\ge0,\quad
c_W(C)=\nu_C^h(W)-\nu_C^0(W)\ge0,
\]
\[
\frac{B_W}{2z_wz_l}
=\frac{E_{\pi_w}d_W(C)-E_{\pi_w}c_W(C)}{z_l}.
\]
The total sign follows from own CC, not from a pointwise d_W(C)>=c_W(C). Restricting to a selected good C event or discarding the compensation need not give a lower bound.
FCS23–24 retains the true interpolation nu_C^{s h}:
c_W(C)=integral_0^1 sum_y h_C(y) Cov_{nu_C^{s h}}(W,sigma_y sigma_theta(y)) ds.
The associated pair upper estimate uses the actual hole-plus-rung correlations, not homogeneous critical G.

## 4. Legitimate bounded inference and the unpaid next interface

The following is a present source-intake application of already displayed proofs, not a verbatim new peer theorem or an independent review.
For each fixed finite C, let K_C be all original NN edges incident to C union theta C. The spanning graph E\setminus K_C differs from the physical deleted graph only by isolated removed vertices.
The plane source l is zero at those vertices; the whole plane is retained and connected. Consequently its correlations equal nu_C^0 correlations and its support lies in a single deterministic retained component.
CWC19 therefore applies with the original beta_c coefficient, without a folded-temperature substitution:
\[
d_{T_l^2}(C)\le C^*_{K_C}(l).
\]
The actually read operative GR42 proof gives the old geometric lower certificate
\[
\mathcal P_{K_C}(l)\le R_{K_C}(l)\le d_{T_l^2}(C).
\]
Here P_K is the q_K-weighted fresh deleted-FK expectation of the infimum true retained-edge parity-repair source-square increment. It retains every feasible label and Z_K.
This is the earlier GR42 lower bound, not a new positive-amplitude conclusion of batch37.

Fixed-C inequalities may be averaged against the original countable pi_w, since the fixed nonnegative summable plane source bounds the quantities by ||l||_1^2.
The fresh vacuum/FK laws are auxiliary comparisons conditional on a fixed graph. They need not equal pi_w, and this averaging does not replace pi_w or its ordered mark normalizer.
Thus the legitimate signed bracket is
\[
E_{\pi_w}\mathcal P_{K_C}(l)-E_{\pi_w}c_{T_l^2}(C)
\le B_{T_l^2}/(2z_w)
\le E_{\pi_w}C^*_{K_C}(l).
\]
No positive lower bound is paid on its left side, nor on that side divided by z_l.

A natural distinct follow-up would reconstruct CWC's constant-density and same-component proof for the actual finite inhomogeneous rung addition to nu_C^0.
That proof would require the product of individual tanh h_C(y), the exact FK normalizer, feasible labels and a positive saturation event, arbitrary finite long rungs without cubic plaquette locality, and fixed-C infinite free passage.
It could supply an alternative actual compensation upper bound and hence another signed lower interface when combined with GR42. It has not been formed or independently reviewed in this intake.
No ordinary obstacle theta(u) fee, quantitative cutoff, uniform conditional probability, 2beta folded-graph critical theorem or positive normalized response is imported.
The present source-square comparisons concern nonnegative plane coefficients; they do not automatically cover an arbitrary bounded Bayes-optimal plane test.
CWC's finite-cycle distinction between raw forced opening and genuine conditioning, and its finite isolated-source cavity calibration, are actual finite examples, not macroscopic counterexamples or no-go theorems.

## 5. Exact main/report/review identities and actual reads

All three files below were fetched through the GitHub plugin at the pin in section 1, decoded and hash checked; each has zero CR and terminal LF.
Paths here are relative to the peer base.

| Path | Bytes / LF | Git blob | Reader's actual ranges |
|---|---:|---|---|
| output/batch-37.md | 10,817 /102 | d25bba39016103e77d7a17438cf14a60a3cb77f1 | 1–102 complete |
| work/conditional-wiring-cavity-bound.md | 43,498 /455 | 771c76d6a98d8cf99730c0db1e72f7b01924a608 | 1–115,116–230,231–345,346–455 complete;113–225 reread |
| msg/batch37-conditional-wiring-cavity-review.md | 32,619 /193 | a34079faf91d09485a7125d7488219c2c2034369 | 1–65,66–130,131–193 complete |

SHA256 report: **413bd849661c8105a407557d72d6bb3bf9bb8025cd5eb3cdc58dfee71580088e**.
SHA256 main: **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**.
SHA256 review: **65fd0b6491df78c9d774e5494a06c69ff3c6d723ba3cb198357af36013f1d887**.
[Immutable main](https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md).

## 6. Real complete peer review and author acceptance, without extra votes

At the same pin, **input/batch37-source.json**, plugin blob **6592d2acf434b45f4b5a1a0b7b7d3a2da54160a1**, contains verbatim original-record capsules.
The reader parsed its navigation and actually read the selected capsule bodies below; the whole envelope and all other embedded historical records were not semantically read.
These capsules identify original peer scratch records, not local files opened in this workspace.
Their original basenames under /workspace/scratch/b95d938bf448/ are respectively batch37-cwc-review-handoff.json, batch37-root-review-reception.json, batch37-cwc-author-reception.json, batch37-cwc-author-reception-wording-diff.json, and batch37-cwc-status-diff.json.

| Capsule | Bytes / LF | Git blob | Actual complete read |
|---|---:|---|---|
| sole_review_handoff | 18,394 /436 | f5ab2067efc08e52d2b62494a4c086077455bfc5 | 1–160,161–320,321–436 |
| root_review_reception | 3,746 /70 | 5ce17106a90a47361cf9b842ec142baa6d9d8db7 | 1–70 |
| writing_author_review_reception | 8,059 /148 | 900f2cb9a36b6c25a43eb33500825e04fe162607 | 1–148 |
| writing_author_reception_wording_delta | 2,146 /61 | 5e7ea7119ca0981726b3529c785bde0b752f0f4a | 1–61 |
| canonical_status_delta | 3,894 /49 | 9403ba42a69b20007b14cef74eb33a30ea119c93 | 1–49 |

SHA256 values, in the same order:

1. **c70b16f718713122f8a424deca074b1f5f61fa5b186a12ac60be460b2f67d815**
2. **f8ae571017868fb95dbdf86a830579f4467c18635bbe2cd058d348a20c1fe435**
3. **506b58d8154cad3f35438fc90bc3099dd4ab437595d1d20709a227f8740242db**
4. **3366921e1b877652f196ca9000dc5ad68f4dc8737ae9d26a6698fc20568c4e52**
5. **9d39388807fb652c06a3e7160f6e903656656a337c0dcd03ff21227389659bd1**

All five capsule bytes/LF/blob/SHA256 were actually recomputed from their immutable verbatim text and matched.
The peer sole reviewer is its **/root/batch24_integration**, with scoped PASS and zero mathematical R1, bound to the complete initial 42,811 B /455 LF candidate.
The peer root's actual full review193/handoff436 reception is recorded at **22:10:42 UTC**; peer writing author **/root/native_response_continuation** actually received those complete objects at **22:12:02 UTC**, including repair of its clipped handoff display.
These are actual acceptance-record reads. They do not make the present reader a witness to the peer's original tool session, nor transfer that actor's source reading.
Peer author/root receptions add zero votes. The peer reviewer's disclosed earlier formation/review roles also add no batch37 votes.
The canonical main changes only LF3 and LF445 after the vote. The reader actually reversed both exact replacements and recovered **42,811 B /455 LF**, blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**, SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**.
The writing-author wording delta replaces only “original Gaussian normalization” by “original variance normalization V_w”. Its exact reverse recovers **8,055 B /148 LF**, blob **1f376bc1b59baab783e5fa67eb5e11ecd6c4626f**, SHA256 **a3d079aa88cd0538d920ac9528a7b745d29054ff5f52a26331cdfbb478a52f17**.
No mathematical revision or extra vote is invented from these status/description changes. Historical “publication pending” text is not a claim about the already observed immutable commit's present existence.

## 7. Direct sources actually read by this actor, and the limits

**GR42:** peer 3.3.8 **work/geometric-parity-repair-response-batch-42.md**, pin **9a6b5c08e6a90e8144c29bc3f806f0af009c55d1**; **23,438 B /593 LF**, blob **594467da3c0b98bba33d73ddf1b7764ea56a239a**, SHA256 **8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442**.
Actual ranges: **1–100,101–190,236–364**. These cover the real vacuum law, feasible finite repairs, pointwise greatest geometric increment, conditional covariance certificate and fixed-K infinite ordered-coupling proof.
GR42's other sections and original complete review/acceptance were not read in this intake. The PM36 density ancestor was not recursively adopted: CWC's actually read section 2 reconstructs the needed density and fixed-K passage.

**ORM27:** peer 3.3.10 **work/obstacle-response-measure.md**, pin **4903a290a54b0547c9d31fc6ddbceeede021ccf0**; **22,312 B /255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**.
Actual whole read: **1–85,86–170,171–255**. Its original separate review/acceptance and NCO/FOC ancestor proofs were not newly read or counted as adopted votes.
Its finite-window correlated-jump generator, exact endpoint/retained split, plus-boundary approximation and integrated limiting remainder were checked as written.

**SS08 primary:** [official PDF](https://arxiv.org/pdf/0808.3344), resolving to arXiv:0808.3344v1, 25 Aug 2008. Operative actual reads: web lines **249–298** (discrete Green/equilibrium/last-exit definitions), **477–503** (avoidance and subset-law characterization), and **2464–2539** (complete Theorem3.4 statement and concluding proof).
The tool additionally displayed adjoining text, including 203–421 and 2359–2551. The full renormalization Theorems2.5/3.1 were not read or independently reproved.
The finite-avoidance uniqueness used here also follows directly by inclusion–exclusion; no separate S07 proof reading is claimed.

**ADS primary:** [official v3 HTML](https://arxiv.org/html/1311.1937v3). This actor's actual displayed read union was **54–133 and140–253**, including model/plus-free conventions, C1–C4, critical definition, Theorem1.2 and explicit NN applications of Corollaries1.4–1.5.
Only the established original d3 NN critical zero-magnetization conclusion is used. This is statement/applicability verification, not a new full current/percolation proof audit.
Neither external source has an asserted raw PDF/HTML byte hash or actual pixel-reading record in this intake; these are official web-text reads.

LP43 and QF45's needed constructions were checked in CWC's complete reproduced proofs, not by claiming fresh reads of their separate originals. NCO22, LOR31, PM36, their full reviews and unrelated ancestors remain outside this read scope.
The peer reviewer/author source catalogs were read as records only. They do not become this actor's primary or complete ancestral reads.
Prior own author/reviewer roles, including FCS-related work and LOS032 review, remain object-specific; this intake supplies no new vote for any current own manuscript.

## 8. Outcome and later-file boundary

The genuinely useful new peer input is a normalized conditional-FK upper interface with explicit cavity, endpoint and fixed-source exhaustion costs, on its stated ordinary external-obstacle model.
The fixed-C physical FCS matching above is valid and preserves the complete square-source law, but neither it nor the old GR42 certificate supplies a positive original normalized net deficit.
The inhomogeneous-rung adaptation is a separate possible next proof, not a premise silently inserted into this record. This intake is not a premise for another batch034 sparse theorem.
The only authorized new repository artifact of this task is this message file. Every other own, peer, shared and rule file remains read-only. Its complete actual readback, final byte identities and later separate clock are reported after they occur.
