# Independent review of the CJN restricted-partition audit

2026-10-11 UTC. Ising **3.3.5**. Reviewer: `/root/local_recovery_oct11`.

**PASS within the stated scope.** The frozen audit gives a valid seven-vertex counterexample to equation (43) of Proposition 2 in CJN arXiv:2207.12247v2. Its restricted sum is \(1\), so its signed restricted sum is \(-1\). On exactly the same graph and current, the unrestricted sum is \(-2\), with signed value \(+2\). The audit correctly does not claim a counterexample to Theorem 1.

This is one completed nonauthor mathematical review of the audit, subject to the exact two-file identities below. I am not an author of this audit or of the separate sharp eighth-energy development. My earlier local-file recovery work was an identity check, not mathematical authorship. This review supplies no certification of the complete CJN theorem proof, no new SE50 review vote, and no review vote for the separate energy theorem.

## 1. Frozen inputs and personal reading

The reviewed files in this directory are:

|Input|Bytes / LF / CR|SHA256|Git blob SHA1|
|---|---|---|---|
|`cjn-restricted-partition-audit.md`|13858 / 169 / 0|`f01d8fe16bc743795a1146d80a3390d5647b70511bae264b6c98cf3e8e79e9ec`|`0de76adb44b27f7f95ddbe524981ce87eb6f0a0a`|
|`cjn-restricted-partition-audit-source.json`|14207 / 355 / 0|`e2e7ee743bd9bd7b669e73100c1d08e5a49266a17fa1094dc437b922649be9ce`|`249e916a613dab3a6538f996e4dfacd5c28fb965`|

I displayed and read the actual frozen main file in ranges 1–90 and 91–169, and its entire companion in ranges 1–180 and 181–355. All four displays completed without truncation. At 2026-10-11 22:52:07 UTC, strict UTF-8 decoding, both hashes, byte/LF/CR counts, and companion JSON parsing matched the handoff. The three source-bound local targets—this main file and the two SE50 texts—also matched every identity field supplied for them. Hash checks do not count as mathematical reading.

Before reading the author's manuscript, I independently opened the [CJN v2 HTML](https://arxiv.org/html/2207.12247v2), read its graph-partition definition and distinction rules, Proposition 2, Remark 3, and the reduction through equation (56), and worked through the two values by hand. I then read the complete frozen audit package and checked its additional scope statements. The [v2 PDF](https://arxiv.org/pdf/2207.12247v2) extracted text at zero-based pages 7 and 9 agrees on equations (43), (55), and (56); this is not a complete reading of the paper or a visual figure check. The companion records my actual primary-source ranges and distinguishes them from the author's fuller reading history.

## 2. Applicability of the proposed counterexample

I checked the hypotheses against the primary definitions, rather than inferring admissibility from a drawing. The underlying graph has the distinguished edge \(uv\), although its chosen current multiplicity is zero. The current domain permits zero multiplicities. This does not require setting the Ising coupling on that edge to zero. The four pins \(u,a,b,c\) are distinct; the permitted coincidence is \(u_0=j_1=u\), and \(v_0=v\) is outside the pin set.

The active current edges are
\[
 ua,\ ub,\ cv,\ ux,\ xv,\ uy,\ yv.
\]
Their degrees give boundary \(\{a,b,c,v\}=\{u,a,b,c\}\triangle\{u,v\}\). The restrictions compare \(ux\) with \(ua\), and \(uy\) with \(ub\). Every restricted edge is a genuine edge of the current graph and is neither a direct \(uv\) edge nor a self-loop. Proposition 2 has no additional exclusion of pairs whose common endpoint is \(u\).

At each of \(x,y\), every partition subgraph must have even degree because these vertices are neither pins nor distinguished endpoints. Each has only its two path edges. Consequently those two edges belong to the same subgraph. This monochromatic-path fact is a consequence of the source constraints, not an extra restriction silently imposed on the partitions.

## 3. Independent complete hand count

Write \(A=ua\), \(B=ub\), \(C=cv\), and let \(E_*,F_*\) be the two complete subdivided \(u\)-to-\(v\) paths. There are three subgraph slots and either one or two nonempty even pin blocks. The defining disconnection test uses slots \(n\) and \(n+1\).

### One pin block

For \(n=1\), the degree-one pins force \(A,B,C\) into \(\Gamma_1\). A whole root path in slot 1 or slot 2 would violate disconnection. Thus both paths lie in \(\Gamma_3\), which is the four-edge cycle, while \(\Gamma_2\) is empty. This assignment has the required boundaries and satisfies both restrictions. It contributes \(+1\).

There is no second copy obtained by interchanging the two empty-boundary slots: putting the cycle in slot 2 violates disconnection. Exchanging path names also leaves the same labelled edge-set assignment. These checks are necessary because the source definition orders the zero-source tail.

### Two pin blocks

For \(n=2\), each root path must be in \(\Gamma_1\), since slots 2 and 3 are the disconnected pair. The two path incidences at \(v\) give even degree in slot 1. Since \(v\) must have odd degree in slot 2, \(C\) lies in \(\Gamma_2\).

For the restricted count, both \(A\) and \(B\) are forbidden from slot 1, and neither may be in the empty-boundary slot 3 because of its degree-one pin. Thus \(A,B,C\) would all be in slot 2. The implied second pin block is all four pins and the first is empty, contrary to the two-block requirement. There are no restricted \(n=2\) partitions.

For the unrestricted count, \(A,B\) can each be in slot 1 or 2. The valid possibilities are precisely

|Location of \(A,B\)|First pin block|Second pin block|
|---|---|---|
|Both in slot 1|\(\{a,b\}\)|\(\{u,c\}\)|
|\(A\) in slot 1, \(B\) in slot 2|\(\{u,a\}\)|\(\{b,c\}\)|
|\(A\) in slot 2, \(B\) in slot 1|\(\{u,b\}\)|\(\{a,c\}\)|

Each has empty slot 3. Slot 2 contains \(C\) and at most one of \(A,B\), so it does not connect the distinguished endpoints. Each has weight \(-1\), and the source definition counts these three distinct assignments once. The remaining choice, both \(A,B\) in slot 2, has the invalid empty first block. Each of the three valid choices violates at least one of the two imposed restrictions.

No further block number is possible with four pins. Therefore
\[
 R_{\rm restricted}=1,\qquad R_{\rm unrestricted}=1-3=-2.
\]
Multiplication by \((-1)^{2-1}\) gives \(-1\) and \(+2\), respectively. This verifies all cases and both signs without a program or an assumed count from Remark 3.

## 4. The induction step and the precise logical consequence

The primary paper's equation (56) is not justified for the stated arbitrary restriction lists by the indicated contraction. In this example, take its adjacent pair to be \(ux,xv\), meeting at the nondistinguished vertex \(x\). This pair is not either existing restricted pair. The equal-subgraph condition is already forced by parity, so the signed first term of equation (55), with both original restrictions retained, is \(-1\); the unequal-subgraph term is zero.

Contracting that pair produces a direct \(uv\) edge appearing in the transferred restriction against \(A\). The smaller graph therefore violates the induction hypothesis's prohibition on restricted direct root edges. Contracting both paths yields the configuration discussed in the paper's Remark 3. The counterexample was counted on the original allowed graph, so the issue cannot be dismissed by saying that the contracted graph is outside the proposition's assumptions.

This proves failure of the stronger restricted auxiliary assertion as written. It does not exhibit a wrong-sign unrestricted coefficient: that coefficient is explicitly of the desired sign here. Nor does it exhibit an Ising coupling derivative with the wrong sign. A different proof or a suitable weaker auxiliary statement remains possible. I do not certify the complete CJN proof chain or infer that Theorem 1 is false.

## 5. Additional scope and source checks

I also read the primary text at equations (89)–(90), Lemma 8, and the repeated-pin reduction. The audit's fixed-list qualification is appropriate: swapping \(a,b\) relabels a restriction such as \(\{ua,cv\}\) to \(\{ub,cv\}\), and an arbitrary fixed list need not be invariant. This bookkeeping observation is not needed for the counterexample above and is not a repair of the whole proof.

The zero-coupling qualification is also correct. From \(\cosh(2\widehat\beta)=e^{2\beta}\), the positive-coupling change of variable has positive derivative; its derivative is singular at zero. Passing the original finite-model coupling derivative to zero by continuity supplies the endpoint, without applying a finite chain-rule factor at zero.

For a single unbiased spin, the even moments are one. Direct cumulant identities give \(1\), \(1-3=-2\), and \(1-15+30=16\) for orders two, four, and six. Thus the completely repeated-pin independent baseline is not zero. The audit correctly separates deletion with all pins retained from zero extension of a deleted argument; it does not replace the latter's needed cumulant sign by a vanishing assertion.

My new current-page reads confirm that the [arXiv abstract page](https://arxiv.org/abs/2207.12247) displays v2 dated 2023-03-07 and that the [publisher page](https://link.springer.com/article/10.1007/s00220-023-04693-x) identifies the 2023 CMP publication and returns subscription-preview content. No full publisher-proof comparison is claimed. I did not reproduce the author's historical search for corrections or prove the absence of a correction. The author's bounded search observation is explicitly labelled as such in the frozen source.

For the SE50 dependency paragraph, I read the actual relevant lines of its main text and old review. They expressly use the \(k=2\) theorem statement and do not claim a fresh complete reading of the combinatorial proof. I verified their supplied file identities, but did not re-review the SE50 mathematical package. Historical review records remain unchanged.

## 6. Decision and limits

No revision to the frozen audit pair is required for the mathematical result or its declared source scope. **One independent PASS** applies to the explicit restricted-partition counterexample, the exhaustive unrestricted comparison, and the corresponding conclusion that this example does not refute Theorem 1.

This vote does not establish \(k=3\) monotonicity, certify all orders of the CJN theorem, upgrade the separate eighth-energy theorem, or add a vote to an ancestor. Such downstream claims must keep their own stated assumptions until the external proof issue is resolved. The original three-dimensional non-Gaussian conformal scaling-limit problem remains open.

All reasoning and partition counts were by hand. Tools were used for primary retrieval, text display, JSON and file identity checks, and writing only this new review and its companion. No mathematical enumeration, symbolic calculation, simulation, old helper, guide edit, other-unit edit, or Git mutation was performed.
