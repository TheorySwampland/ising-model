# Coordinating audit: the CJN auxiliary coefficient and a reachable wrong-sign branch

2026-10-08 UTC. Ising 3.3.3, batch 45. This is the coordinator's reconstruction of the two frozen source audits and their complete nonauthor reviews. It records an auxiliary proof obstruction, not a counterexample to the final coupling-monotonicity theorem. The original critical three-dimensional scaling-limit problem remains open.

## CC1. Exact objects and reading boundaries

The audited primary is Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, 7 March 2023. Its [version-pinned PDF](https://arxiv.org/pdf/2207.12247v2) has 1,027,138 bytes and SHA256 f7be579837700c8c15c72b6e38f443bd15a1048389d6e054a193ffedd9f983a2. The complete 22-page text is the object under review; the published journal proof was not obtained. The [publisher page](https://doi.org/10.1007/s00220-023-04693-x) supplies publication metadata, not proof identity.

Root read the complete author CA manuscript (181 LF), complete nonauthor review RJC (163 LF), complete reachable-branch author CB (71 LF), and its complete nonauthor review RGB (106 LF). Root independently reconstructed the source parity, allowed edge restrictions, event, weights, smoothing, and the two six-edge branch cancellations. Root's primary reading comprises the initial §§1–2 HTML and the complete remaining extracted text through §4 and references. The native author and old-unit reviewer separately inspected the primary PDF figures; root does not claim a fresh visual inspection of Figures 2, 9 and 10.

The old-unit investigator did not participate in either new counterexample derivation and supplied both complete nonauthor reviews. Root's coordinating discussion and rederivation are additional checks, not a substitute for those reviews or an invented further independent author. All exact frozen identities and adoption edits are in the [manifest](../input/cjn-source-manifest.json) and [original-text archive](../input/cjn/frozen-manuscripts.json).

## CC2. The actual coefficient definition is retained

For four distinct marks \(A=\{0,1,2,3\}\), distinguished edge \(uv=04\), and \(k=2\), there are three edge colours and either \(p=1\) or \(p=2\) nonempty even source blocks. Colour \(p\) has sources \(Q\mathbin\triangle\{0,4\}\); earlier colours have the other source blocks; later colours are sourceless. The event forbids a path from 0 to 4 in the union of colours \(p,p+1\). The weight is \((-1)^{p-1}(p-1)!\), hence \(+1\) or \(-1\).

The parameter p counts nonempty source blocks, not nonempty edge sets. In particular a vacuum colour may be empty, exactly as in the primary's displayed (44). At \(k=2\) there is at most one nondistinguished source block, so there is no permutation multiplicity to debate. The proof and both implementations retain every labelled physical edge copy, the full disconnection event, and every source block.

The underlying physical graph contains edge 04. A zero current on it is explicitly allowed by \(m\in\mathbb N_0^E\), whether or not its coupling is positive. The reviewer also proves an extension with current two on that edge, so the obstruction is not contingent on omitting positive current there.

## CC3. Seven-edge admissible counterexample to the stronger assertion

Use current one on
\[
a=01,\ b=02,\ c=43,\ d=05,\ e=54,\ f=06,\ g=64
\]
and current zero on 04. The marks are A as above, with unmarked 4,5,6. The total source set is \(\{1,2,3,4\}=A\triangle\{0,4\}\). Impose different-colour restrictions \(a\ne d\) and \(b\ne f\). None mentions a loop or a direct 04 edge, so the stated hypotheses of Proposition 2(43) are satisfied.

Parity at the unmarked degree-two vertices forces d,e to have one colour and f,g one colour. Each path joins 0 to 4 and therefore can use neither distinguished colour p nor the following vacuum colour. Since only one other colour exists, the two paths have that same colour. Edge c must have colour p.

For p=1, all three leaves a,b,c have colour 1, both paths have colour 3, and colour 2 is empty. This is legal and has weight +1. For p=2, both paths would have colour 1. The two restrictions then exclude a,b from colour 1 and c already has colour 2. Colour 1 would have no sources, contradicting the nonempty nondistinguished source block. Thus the restricted sum is exactly +1, and the required signed value \((-1)^{k-1}R\) is \(-1\).

Without the two restrictions the exact sum is -2, with the correct sign. Consequently this certificate disproves the stronger arbitrary-restriction statement only. Smoothing d,e at 5 creates an edge 04 that inherits the restriction with a. That object falls outside the very hypothesis invoked in the induction preceding (56). Smoothing both paths recovers the forbidden-edge example already noted in the primary's Remark 3.

The independent review's nine-edge extension adds two labelled current copies of 04. Disconnection forces both new copies into the same sole other colour. Their parity contribution is even. The preceding count and +1 value are unchanged. This is a reviewer contribution, separately rederived here; it is not retroactively attributed to the original seven-edge author.

## CC4. A six-edge counterexample inside a reachable family

The second certificate addresses the narrower possible repair mentioned in the earlier audit. Take
\[
a=12,\ b=34,\ c=31,\ d=10,\ e=02,\ f=23,
\]
again with physical edge 04 carrying current zero. The total source set is the required \(\{1,2,3,4\}\). Starting from the unrestricted coefficient, choose the different-colour branch successively for
\[
(a,c),\ (a,d),\ (a,e),\ (a,f).
\]
The common vertices are 1,1,2,2; none is distinguished. The first split is (50), and the later splits with a nonempty restriction list are (55). Choosing these branches does not change the graph, so every next pair remains an admissible choice.

At marked vertex 1, parity and the first two restrictions force c,d to share a colour Y different from a's colour X. At vertex 2, e,f similarly share a colour Z different from X. If Y differs from Z, parity at 3 forces b to have colour Y or Z. Edge b's colour is p because 4 is its unmarked leaf endpoint. Either choice gives a monochromatic 0–4 path, which is forbidden. Thus Y=Z, and c,d,e,f form one monochromatic cycle.

If a,b share a colour, p=1, they have colour 1, and the cycle has colour 3; colour 2 is empty. If their colours differ, p=2, a has colour 1 and b colour 2. The cycle can use neither 1 by the restrictions, nor 2 or 3 by disconnection. This second possibility is empty. The unique partition therefore has weight +1.

Both exact counting methods give the complete table:
\[
\begin{array}{c|rrrrr}
\text{restriction-prefix length}&0&1&2&3&4\\ \hline
R&-12&-5&-1&0&+1\\
\text{partition count}&18&9&3&2&1
\end{array}
\]
After the first two restrictions, besides the positive partition there are two negative partitions, with colours in order a,b,c,d,e,f:
\[
(2,2,1,1,2,1),\qquad(2,2,1,1,1,2).
\]
The third restriction removes the first and the fourth removes the second. Immediately before the last split, its same-colour part has value -1 and its different-colour part +1. Their sum is zero; the exact decomposition identity remains true. It is the separate sign claim for the two parts that fails.

Finishing a vertex first does not automatically avoid this example. After the first two restrictions, c,d are already forced to agree. Smooth their path to a labelled 03 edge and inherit the restriction with a; vertex 1 is now finished. Perform the corresponding reductions at 2. One obtains a,b and two labelled 03 edges, with a constrained to differ from both; the same unique +1 partition survives. This proves failure for that legitimate vertex-completion path. It does not prove failure of every conceivable pair-selection rule, grouping of branches, or alternative representation.

## CC5. What can and cannot be repaired by these observations

The separate assertion equating two restricted H-family branches in (90) also fails: on a=01,b=02,c=43 with a different from c, the two indicated sums are 0 and -1. The local H-family sign argument can keep the branches separately and send each to an appropriate K-family coefficient. Equality of their values is unnecessary. Root reconstructed that limited repair; it does not fix Proposition 2(43).

The source's repeated-label identity is valid:
\[
\kappa(x,x,j_3,\ldots,j_{2k})
=-\sum_{I\subseteq\{3,\ldots,2k\}}
\kappa(x,j_I)\kappa(x,j_{I^c}),\quad k\ge2.
\]
It follows by differentiating \(\partial_x^2\log Z=1-(\partial_x\log Z)^2\), counting formal labels before evaluating coincidences. Product differentiation transfers monotonicity once its distinct-label input is supplied. At order two the repeated covariance is 1 with zero coupling derivative. For endpoint subdivision, prove the positive-coupling case and use finite-volume continuity at zero rather than multiplying a singular inverse-parameter derivative. Neither step supplies the missing distinct-label coefficient proof.

At independent coupling, a mixed cumulant involving distinct independent groups vanishes, whereas repeated one-site cumulants need not; \(\kappa_4(\sigma,\sigma,\sigma,\sigma)=-2\). The repeated-label recurrence gives the correct baseline. This local wording correction is not a counterexample to the final theorem.

If all signed cumulant coupling derivatives are assumed, the exact product derivative yields the conditional recursion CA13 in the author audit. That assumption alone does not imply that \(W_B-S_B\) increases under every coupling increase: already at six labels its expansion contains \(-u_6\), whose derivative has the opposite sign to the other terms. No general domain Wick-deficit comparison, unequal-copy mixed Wick bound, labelled rooted upper inequality, or full posterior estimate is adopted from that assertion here.

## CC6. Reproducibility, source limits, and adoption decision

The author checkers enumerate source-block partitions and edge colours. The reviewer independently infers source blocks from parity and tests the same full event. Root read all four short scripts, the seven/nine-edge direct output, the author special-graph output, and the displayed prefix summaries; the longer six-edge partition reports were fully read by the complete nonauthor reviewer. Root also compares the complete parsed partition collections and exact rational/integer values when executing the adopted copies. Root does not convert a parsed equality check into a claim of line-by-line human reading of every JSON partition.

The portable adopted scripts differ from their frozen originals only in local path/output names and the associated source hash used to import the unchanged direct-colour definitions. The manifest gives those exact replacements. The proof is the finite hand count above and in the full manuscripts; finite enumeration is a reproducibility certificate.

The native source audit's search found no official correction in its stated search scope. Root directly reopened the version-pinned arXiv text and publisher metadata; root does not assert that no correction exists or that the journal body equals the retrieved v2. No primary PDF or full primary extraction is redistributed in this unit; only their identities, source links, and our own proof audits are archived.

Adoption decision: accept the two auxiliary counterexamples, the narrower reachable-branch obstruction, the special-family local repair, and their stated limitations. Keep the final all-order monotonicity proof unverified by this audit. The independently proved fourth-order clock comparison has a different finite proof; this audit does not invalidate it. Existing own SQ, FO, scalar Herglotz, EG and GLM conclusions do not use the rejected auxiliary statement. Positive original critical amplitude, CP17, fixed-power full-field convergence, and full special conformal covariance remain open.
