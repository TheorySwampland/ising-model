# Independent review of the reachable CJN branch obstruction

Adopted in Ising 3.3.3, batch 45. Root read this full 106-LF review and full 71-LF author, reconstructed all branch hypotheses and both smoothing steps, and compared the complete exact prefix partition collections from the two implementations. The unchanged historical review below retains the first-split equation-number clarification. [Source identities and portable checkers](../input/cjn-source-manifest.json).

8 October 2026. This is a new nonauthor scratch review of audit-native's six-edge continuation. The author manuscript, all prior frozen reviews, and all repository files were left unchanged.

## RGB1. Object, source scope, and verdict

Reviewed every line of ../../audit-native/cjn-repair-probe/generated-branch-obstruction.md, 6,409 bytes / 71 LF, SHA256 b996723700a8ebaeb0d6b8f0113cbabbce9ec0c78bc22e33e76073deecaa9127, Git blob b2037dfd0f7e2bc8186107d9786d3cefdc93a15a. I also read the complete 48-line canonical checker and its 617-line integer output, and verified their identities against frozen.json.

The underlying source definitions are those in CJN, arXiv:2207.12247v2, §§2–3, especially printed pages 7–10, equations (38)–(56). Their full text and the rest of §§1–4 were directly read for my immediately preceding independent review, ../cjn-full-proof-review/review-full-proof-audit.md, SHA256 ce6e813a82ca99cbbdf6cdfd60cb1bfc80b2a1a235f52c1b472862c506ee8e47. That source reading is reused rather than represented as a second fresh full-paper audit. Exact primary PDF: 1,027,138 bytes, SHA256 f7be579837700c8c15c72b6e38f443bd15a1048389d6e054a193ffedd9f983a2; extraction: 84,836 bytes, SHA256 63adcc06704234e43d84f2d4cca78f4c7eb02eb440da66419cc22451aea6c39c. Version-pinned primary https://arxiv.org/pdf/2207.12247v2 was opened directly as tool source turn394view0. Published-version proof identity is not assumed.

Verdict: the six-edge certificate and its reachable-branch interpretation pass. It refutes the proposed rule that all different-color branches generated at nondistinguished vertices separately have the desired sign. It does not refute the unrestricted coefficient statement or final Ursell monotonicity theorem, and does not rule out a different selection, grouping, or representation.

One minor source-numbering clarification, with no mathematical effect: the very first split of an unrestricted object is the paper's (50); the later splits with an existing nonempty restriction list are instances of (55). The author's phrase assigning every split to (55) should be read with this initial (50) step.

## RGB2. Reconstructing every hypothesis

The distinct marks are A={0,1,2,3}; u=0 is marked and v=4 is unmarked. The underlying finite simple graph contains the six current-support edges

\[
a=12,\quad b=34,\quad c=31,\quad d=10,\quad e=02,\quad f=23
\]

and also the physical edge 04. Set current 1 on a through f and 0 on 04. Degrees at 0,1,2,3,4 are respectively 2,3,3,3,1, so the total source set is {1,2,3,4}=A symmetric-difference {0,4}. The distinguished physical edge is present in the underlying graph as required. Zero current on it is permitted by N_0^E, independently of whether its coupling is positive.

There are three edge colors. For p=1 or p=2 nonempty even source blocks, colors 1 through p−1 have those nondistinguished blocks as sources, color p has Q symmetric-difference {0,4}, and colors after p are sourceless. Colors p and p+1 must not connect 0 to 4. No other value of p is possible because A has four elements. The weights are +1 and −1 respectively.

The four successive restrictions are a different from c, then d, then e, then f. None involves a self-loop or direct edge 04. Their common vertices are respectively 1,1,2,2, all different from 0 and 4. Each pair is absent from the previous list. Taking the different-color branch does not change the graph, so these remain valid choices at every successive split.

## RGB3. Complete hand proof of the final count

At vertex 1, exactly one color may have odd degree, since 1 is a marked vertex distinct from both distinguished endpoints. Its three incident edges are a,c,d. If the colors of c,d differed, they and a would all be different by the two imposed constraints, producing three source colors at 1. Hence c,d have a common color Y, and a has a different color X.

The identical argument at vertex 2 shows that e,f have a common color Z, with Z different from X.

Suppose Y and Z differ. At vertex 3, incident edges c,f,b then have colors Y,Z,color(b). To have only one odd color, b must have color Y or Z. But b is the unique edge incident at unmarked v=4, which is a source of the distinguished color only. Thus b's color is p. If it is Y, the path 0–1–3–4 consisting of d,c,b is entirely color p. If it is Z, the path 0–2–3–4 consisting of e,f,b is entirely color p. Each violates the disconnection condition. Therefore Y=Z.

Now c,d,e,f form the monochromatic cycle 0–1–3–2–0, in a color Y different from X. Edge b has the distinguished color p and cannot have color Y, since that would join 0 to 4.

If a,b have the same color, that color is distinguished and has source set {1,2,3,4}. Its marked block must consequently be all of A, so p=1. All four marks then belong to Q, and a,b must have color 1. The cycle cannot have color 2, since its union with b would join 0 to 4 in colors 1 and 2. It must have color 3.

If a,b have different colors, the source set {1,2} carried by a must be the one nondistinguished nonempty block, so p=2 and a has color 1. The distinguished block determined by b's source set {3,4} is Q={0,3}. The cycle cannot be color 1 because of the imposed inequalities with a, cannot be color 2 because of b, and cannot be color 3 because the union of colors 2 and 3 would connect 0 to 4. This case is impossible.

Thus the unique partition is

\[
p=1,\quad Q=A,\quad E_1=\{a,b\},\quad E_2=\varnothing,
\quad E_3=\{c,d,e,f\}.
\tag{RGB1}
\]

Its source sets, event, and all restrictions check directly, and its weight is +1. The restricted R is therefore +1, of the wrong sign at k=2. This proof uses neither search output nor numerical Ising correlations.

## RGB4. Reachability and exact cancellations

Starting from the unrestricted graph, choose the different-color part of (50) for a,c at vertex 1. In the resulting term use (55) successively for a,d at 1, for a,e at 2, and for a,f at 2. These are legitimate branches of the exact decomposition identities. The sign being unsuccessfully asserted for a branch is not used in deciding whether that branch is reachable.

The direct-color verification described below confirms the complete prefix table:

| Retained prefix length | p=1 partitions | p=2 partitions | Total partitions | R |
|---:|---:|---:|---:|---:|
| 0 | 3 | 15 | 18 | −12 |
| 1 | 2 | 7 | 9 | −5 |
| 2 | 1 | 2 | 3 | −1 |
| 3 | 1 | 1 | 2 | 0 |
| 4 | 1 | 0 | 1 | +1 |

The final cancellation can also be read by hand. Under the first two constraints, besides RGB1 there are exactly the following two negative-weight possibilities, with colors listed in edge order a,b,c,d,e,f:

\[
(2,2,1,1,2,1),\ Q=\{1,3\},
\qquad (2,2,1,1,1,2),\ Q=\{0,1\}.
\]

The third constraint removes the first; the fourth removes the second. Before the fourth split the sum is zero. The same-color a=f branch has R=−1, whereas its different-color complement has R=+1. The full identity remains valid because these cancel.

Thus the example does not turn the correct unrestricted R=−12 into a counterexample to unrestricted positivity. It disproves a claimed sign for an intermediate term in a permitted splitting path. This remains true even if all constraints are required to have been created locally by that path.

## RGB5. Processing a whole vertex first

After the first two constraints at vertex 1, parity already forces c,d to have the same color. Splitting on c,d thus has an empty different-color branch. Smoothing their same-color path 3–1–0 produces a labeled edge z=03 and transfers both old inequalities to the single condition a different from z. The remaining edges are a=12, b=34, z=03, e=02, f=23. Vertex 1 now has degree one and has been completely processed. The restricted coefficient is still −1.

Next, at vertex 2, take a different from e and a different from f, and then smooth their forced same-color path into a second labeled edge z'=03. The current graph is now a=12, b=34, z=03, z'=03, with constraints a different from z and z'. Its coefficient is +1. Both smoothings preserve parity, the source partition, the disconnection condition, and the weight; each smoothed vertex differs from u,v.

The two 03 copies are distinct labeled edges and must not be identified in the counting. The unique partition is a,b in color 1, empty color 2, and both 03 copies in color 3. In a p=2 candidate the 03 pair would have to be color 1 to avoid joining b in colors 2 and 3, contrary to the constraints with a. Hence the same wrong-sign term survives a policy that finishes the edges at vertex 1 before proceeding to vertex 2.

This checks the author's stronger discussion literally. It does not prove that every possible pair-selection policy must encounter such a term. It also does not establish that keeping further information or regrouping terms is sufficient to repair the proof.

## RGB6. Independent exact implementation and frozen source scope

The author checker enumerates even source-block partitions and all colors, tests source parity and disconnection, and computes integer weights. I inspected it in full. Its canonical block ordering is compatible with the primary's quotient convention; here k=2 leaves no permutation ambiguity for nondistinguished source blocks. I did not execute its output-writing code against the frozen author directory.

My check_generated_direct.py reuses only the definition nodes from the independently written direct-color model of the preceding review, after verifying its exact SHA256 46bee56e67209f6fe0b1e03295c70f6a702fbff407e0f3e6565687af1098e1ab. It does not import or execute that older file's output-writing statements. The model infers source blocks from parity instead of enumerating set partitions. The new script checks every prefix as well as the two smoothed graphs and writes only its own direct-generated-results.json.

| Native source | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| generated-branch-obstruction.md | 6,409 / 71 | b996723700a8ebaeb0d6b8f0113cbabbce9ec0c78bc22e33e76073deecaa9127 | b2037dfd0f7e2bc8186107d9786d3cefdc93a15a |
| check_reachable_certificate.py | 1,825 / 48 | a769293a478c7df4108df01ab21420412cd2d64399a27c9bb4cd8dce53b4e1e1 | c8f450793498d5733dd323d4913d07f7d4474e09 |
| reachable-certificate-results.json | 8,965 / 617 | 5cacd49004ac5105ad948d4a47def11ba13e81d80ab3bbcc7a4709dfa350f921 | 64becfba45e83c78aa4ef382e51910e2df26247f |

The exploratory random-search script and its discovery JSON are not mathematical inputs and were not needed to accept the certificate. Their bytes are covered by the unchanged author manifest check, without claiming a full audit of the search strategy.

## RGB7. Approved conclusion

The author result is valid as a limitation on a particular repair: simply restricting to locally generated constraints does not restore the termwise sign assertion. The previously approved seven-edge audit remains correct within its own earlier scope; this six-edge note supplies a new fact about a narrower reachable family.

The final theorem is not disproved. No conclusion about a change to the published text, an official correction, an original Ising amplitude, or an all-order posterior bound follows from this finite certificate. No communication was sent outside this research team.
