# Independent review of the CJN contraction and reachability supplement

2026-10-11 UTC. Research unit **Ising 3.3.5**. Reviewer: /root/local_recovery_oct11. Audit author: /root/relative_flow_oct11; root's construction checks and defect-identity input are author-side contributions.

**PASS.** The frozen supplement correctly identifies an unrestricted failure of CJN v2 equation (52), gives a negative restricted coefficient reached from an empty restriction list, counts the unrestricted comparison completely, tracks the stated restriction migration, and supplies the qualified exact defect identity CR19. This is one new nonauthor review of this supplement. It does not enlarge the earlier audit's vote or certify any monotonicity input, Theorem 1, the separate energy manuscript, or the original scaling-limit problem.

## 1. Exact inputs and personal reading

The reviewed pair in this directory is:

|File|Bytes / LF / CR|SHA256|Git blob SHA1|
|---|---|---|---|
|cjn-contraction-reachability-audit.md|24950 / 280 / 0|b1e9647f1418fddaa5bef5d92a477d1b45645a41ae5a455b4394f41110d2090d|d39dfe6bd0199309fcd6bbaa21f8806b12ec2297|
|cjn-contraction-reachability-audit-source.json|8999 / 153 / 0|6992591d3574f0871718f0202b2fe61c366962c7cbb4731c99811aaa7b6614e8|afaa256509a7b521ed25cd99dc8044e51cfddc33|

I read all actual main-file lines in ranges 1–100, 101–200, and 201–280, and all actual companion lines 1–153. The displays were not truncated. At 2026-10-11 23:11:53 UTC, strict UTF-8 decoding, byte/LF/CR counts, SHA256, and Git blob SHA1 matched the two handoff identities. The companion parsed as JSON; all three of its supplied local file-identity bindings matched. The earlier audit pair and my earlier review pair also retained their four previously delivered identities.

I newly opened the primary [CJN v2 HTML](https://arxiv.org/html/2207.12247v2) and read the returned block containing the exact substitution (51), equality (52), and subsequent branching rules. The partition definitions and distinction rules were already personally read from the same immutable v2 during my preceding audit review. I use those actual reads, not the authors' reported full-paper reading as a substitute. There was no new full publisher-proof reading, figure reading, or proof of the absence of a correction.

## 2. The star construction independently refutes the displayed equality

For the star current, both distinguished roots have degree one and neither is a pin. Each therefore belongs only to the marked source boundary. Their two incident edges \(xu,xv\) must both be marked, making the forbidden marked path \(u-x-v\). Consequently there is no admissible partition, for any pin-block pattern. In particular, both the original unrestricted coefficient and the selected SAME sum are zero.

The proposed pair \(xu,xa_1\) meets at the nonroot \(x\), and the complete simple underlying graph contains the substituted edge \(ua_1\). Thus the substitution is exactly within the stated setting; the example does not rely on adding an unavailable physical edge. All unlisted current multiplicities, including that of \(uv\), are zero without requiring the couplings themselves to vanish.

After substitution the components \(\{u,a_1\}\) and the remaining star are disjoint, so root disconnection holds for every subgraph assignment. The root edges \(ua_1,xv\) must be marked. This marks exactly the pin block containing \(a_1\). Every other pin's unique spoke has its block's color.

The converse is valid for every even pin partition: an ordinary block gives an even number of spokes at \(x\), and a marked block of size \(2r\) gives \(2r-1\) remaining pin spokes plus \(xv\). No further color or parity constraint remains. All zero-source slots are empty, so their ordering introduces no multiplicity. The ordinary source slots are identified by their blocks under the source's distinction rule; they must not be counted a second time before applying the factorial weight.

The complete hand counts are therefore:

|Number of pins|One block|Two blocks|Three blocks|Weighted coefficient|
|---|---|---|---|---|
|2|1|0|0|\(1\)|
|4|1|3|0|\(1-3=-2\)|
|6|1|15|15|\(1-15+2\cdot15=16\)|

For six pins, the two-block pattern has a unique block of size two, giving fifteen choices. Three pair blocks are counted by choosing the partner of \(a_1\), then the partner of the first unpaired pin: five choices followed by three. The weight of a three-block partition is two. These counts require no cumulant-sign theorem or computational enumeration.

Every counted contracted partition expands to a partition with the prohibited marked root path. Thus equation (52) compares zero with the displayed nonzero value for each of \(k=1,2,3\). The contraction preserves boundary parity but loses relevant connectivity information. Both original and contracted unrestricted coefficients nevertheless have the desired alternating sign.

## 3. The generated restrictions are genuinely reachable

In the nine-labelled-edge current of CR11, \(z,t\) have even degree four, the pin leaves \(a,b,c\) have degree one, \(u\) has degree four, and \(v\) has degree three. The source boundary is exactly \(\{a,b,c,v\}\), as required when \(u\) is also a pin.

The first DIFFERENT choice compares \(A=za\) with \(E=zv\) at the nonroot \(z\). The second compares \(B=tb\) with \(F=tv\) at the nonroot \(t\). They are distinct pairs, neither involving a loop or a direct root edge. Both are permitted consecutive splits of the indicated empty-list history. No graph contraction or additional SAME condition is hidden in this reachability assertion.

At \(z\), even degree in each subgraph forces the two labelled \(uz\) copies to carry the colors of \(A,E\), one each, because those colors differ. There are two labelled assignments. The same holds at \(t\). Hence each root path has the color of \(E\) or \(F\), respectively.

For \(n=1\), \(A,B,C\) are marked in slot 1, while both complete root paths must be in slot 3. The two choices at each of \(z,t\) give four distinct admissible partitions, each of weight \(+1\). Slot 2 is empty; slot 3 contains the cycle, so it does not enter the forbidden union.

For \(n=2\), both paths must instead be in the ordinary slot 1. The restrictions put \(A,B\) in marked slot 2, and parity at \(v\) puts \(C\) there too. The ordinary graph is then just the cycle and has empty boundary, contrary to a nonempty two-pin block. There is no \(n=2\) partition. Thus the reachable coefficient is \(4\), with signed value \(-4\).

This proves failure for one permitted history that starts with no restrictions. It does not assert that every possible reduction history must fail.

## 4. Exhaustive independent check of the unrestricted value

I checked the full \(5-31\) count, including labelled copies, the union-of-colors connectivity condition, and the source block containing \(u\).

Let \(\alpha,\beta,\chi\) color \(A,B,C\), and \(r,s\) color \(E,F\). At \(z\), if \(\alpha=r\), the two parallel copies must have one common color, which can be any of the three. If \(\alpha\ne r\), they must split those two colors in two labelled orders. These are exhaustive: no color may have odd degree at \(z\). The same rule applies at \(t\).

Because \(a,b,c\) are leaves, a root connection in the forbidden two-color union occurs precisely when either \(E\) and at least one \(uz\) copy lie in that union, or \(F\) and at least one \(ut\) copy do. This checks paths in the actual union, including edges of different colors; merely checking monochromatic connections would not suffice here.

For \(n=1\), all three leaf colors equal one. Parity at \(v\) gives \(r=s\). If \(r=s=1\), both pairs of parallel copies must be entirely in slot 3, giving one assignment. If \(r=s=2\), the local split creates a forbidden root connection, giving zero. If \(r=s=3\), each parallel pair splits colors 1 and 3, giving four assignments. Thus \(N_1=1+0+4=5\). Slot 2 cannot replace slot 3 in the first case.

For \(n=2\), slots 1, 2, 3 are ordinary, marked, and zero-source. The leaf colors belong to \(\{1,2\}\). Parity at \(v\) permits exactly
\[
 \chi=2,\ r=s,\qquad\text{or}\qquad
 \chi=1,\ \{r,s\}=\{1,2\}.
\]
The full count is:

|Case|Remaining valid assignments|Count|
|---|---|---|
|\(\chi=2,r=s=1\)|\((\alpha,\beta)=(1,1),(1,2),(2,1)\), with multiplicities \(3\cdot3,3\cdot2,2\cdot3\)|21|
|\(\chi=2,r=s=2\)|Separation forces all parallel copies into slot 1, hence \(\alpha=\beta=2\), which leaves the ordinary block empty|0|
|\(\chi=2,r=s=3\)|The local rule forces a slot-3 parallel copy on a forbidden root path|0|
|\(\chi=1,r=1,s=2\)|Both \(ut\) copies are in slot 1 and \(\beta=2\); \(\alpha=1\) gives three common-color choices, \(\alpha=2\) gives two split choices|5|
|\(\chi=1,r=2,s=1\)|The actual empty-list graph has the reflection exchanging the two labelled branches|5|

In the first row, the respective pin-block pairs are \((\{a,b\},\{u,c\})\), \((\{u,a\},\{b,c\})\), and \((\{u,b\},\{a,c\})\). In the fourth row they are \((\{a,c\},\{u,b\})\) and \((\{u,c\},\{a,b\})\). I checked the parity at \(u\) in each: it is even in every slot when \(u\) is in the marked pin block, and odd in both source slots when \(u\) is in the ordinary pin block. The case with all three leaves marked has empty ordinary boundary and is correctly excluded.

These cases exhaust the parity possibilities. The reflected fifth row is legitimate because the restriction list is empty, unlike the fixed asymmetric list issue in the earlier audit. There is one ordinary source block and one zero-source slot, so neither adds an ordering factor. Therefore \(N_2=21+5+5=31\), and \(R=N_1-N_2=-26\). The signed unrestricted value is \(26\); no wrong-sign unrestricted coefficient is exhibited.

## 5. The exact migration sequence

I checked all five stages of the claimed \(4,2,2,1,1\) sequence rather than importing equation (52) as a general identity.

The choice \([p_1,A]\) selects one of the two labelled \(z\)-assignments. Its contraction gives \(ua\), while the remaining \(uz,zv\) edges form a forced monochromatic degree-two path. The restriction transfers to \(\{ua,zv\}\), and the two choices at \(t\) remain, so the coefficient is two. Contracting the degree-two path creates the labelled direct edge \(uv\) and preserves the two assignments. It is at this second contraction that a restricted direct root edge first appears.

The analogous selected branch \([q_1,B]\) fixes the remaining label choice at \(t\), leaving one assignment; its forced degree-two contraction preserves that assignment. The final graph has two distinct labelled \(uv\) edges in slot 3, \(ua,ub,cv\) in marked slot 1, and empty slot 2. Its weight is \(+1\).

There are no new \(n=2\) partitions at the intermediate stages: the two root paths, some already contracted to single edges, must still be ordinary, while their paired leaf edges and \(cv\) are marked. The ordinary boundary is empty. This directly checks the contracted graphs as well as the selected precontraction subsets.

The first contraction at either four-valent vertex is safe for this particular branch. If its root-path color enters the forbidden union, the complete path already connects the roots both before and after contraction. If that color is outside the union, removing the other paired incidence only detaches a branch ending at a pin leaf; it removes no root route in the union. The second contraction is safe because its center has degree two and no other incidences. Thus the stated counts do not rely on the invalid unrestricted contraction rule.

## 6. CR19 is an exact weighted identity with the stated qualifications

For the loopless setting with distinct substituted endpoints, contraction and expansion give a bijection of boundary-admissible SAME assignments. Expansion fixes the two original labels and their common color. It preserves the pin-block number and the distinction convention, including ordered zero-source slots.

Replacing every occurrence of either selected label in the restriction list by the new label preserves the restriction predicate exactly under the SAME condition. Excluding the pair \(\{e_1,e_2\}\) from the old list prevents a self-inequality after transfer. Repeated transferred copies of a predicate remain one condition and introduce no weight.

Any root path in the contracted forbidden union expands to a root walk in the original union. Hence an original admissible SAME partition contracts to an admissible partition. The converse can fail because expansion attaches the replaced edge to the center and its remaining incidences. Partition the contracted admissible set into good lifts and bad lifts. The good lifts are in a weight-preserving bijection with the original admissible SAME set. Therefore
\[
 R_{\rm same}=R_{\rm contracted}-D.
\]
Splitting the original admissible set into SAME and DIFFERENT parts gives the second line of CR19 with precisely the displayed minus sign. This proof needs no positivity of the signed defect and asserts none.

In the star, all contracted partitions are bad lifts, so \(D=R_{\rm contracted}\) and both original branches vanish. The signed quantity \(R_{\rm different}-D\) is then negative for each of the three displayed orders. Thus that tempting branchwise payment would not fix the induction. This is distinct from the reachable negative DIFFERENT example.

## 7. CR20 and the remaining mathematical boundary

With unrestricted admissible counts and exactly the source's ordering convention,
\[
 k=2:\ R=N_1-N_2,\qquad
 k=3:\ R=N_1-N_2+2N_3.
\]
The displayed inequalities CR20 are precisely the corresponding coefficient-sign conditions. They are correctly listed as unproved general targets, not consequences of these finite examples. A direct valid proof of the finite-model derivatives could bypass coefficientwise positivity, so CR20 is not asserted to be necessary for every approach to monotonicity.

No \(H4Mon\), \(H6Mon\), all-order sign theorem, repeated-pin extension, or full deletion comparison has been proved by this supplement. Those inputs retain the separate qualifications identified in the energy package. The examples expose specific statements and permitted histories in the v2 proof; they do not refute Theorem 1 or rule out a suitable different proof.

## 8. Final decision and source limits

No mathematical or source-scope revision of the frozen supplement is required. One complete independent PASS applies to CR1–CR3, the explicit empty-list history and migration counts, the qualified CR19 identity, and the correct unresolved status of CR20. It is a separate vote from my preceding restricted-partition audit review.

The author's reported earlier full primary reading and limited correction search remain attributed to the author. I verified the newly supplied source companion and relevant primary text, but did not turn those historical observations into my own fresh full-paper or publisher reading. No absence-of-correction claim is made. Metadata checks establish text identity and do not count as mathematical validation by software.

All mathematical cases, paths, parities, counts, and signs were checked by hand. This task writes only this new review and its companion in the authorized directory. It does not modify either audit pair, the earlier review pair, the energy manuscript, guides, other units, or Git references. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.
