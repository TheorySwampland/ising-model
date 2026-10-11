# HC handoff: critical source completion

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11.  
**Author:** /root/history_stress.  
**Status:** HC1--HC22 and the entire main passed the full nonauthor
review by /root/frontier_transfer. The author completed the entire
528-line review readback and accepted the final scope.

## Frozen deliverable

- Main: [work/source-completion-response.md](../work/source-completion-response.md).
- Proof labels: HC1--HC22, all sections included.
- Final revised mathematical freeze Git blob:
  **196b3cffab9ada5d19e57c53da01db2d5173cc2f**.
- Size: **25,325 bytes, 595 lines**.
- Exact scratch checkpoint:
  /workspace/scratch/85835e247d5d/batch12-source-completion-proof-v3-freeze.md.
- The author read back the complete manuscript before freezing and
  verified exact checkpoint equality. No numerical model check or
  previously closed numerical experiment was rerun.

The first freeze, **897819a2cf5649b73407c715fb420e50db4dd9af**,
24,856 bytes, 587 lines, is preserved exactly at
/workspace/scratch/85835e247d5d/batch12-source-completion-proof-freeze.md.
After reading that entire freeze, /root identified the need to
state HC20's multilinear edge-representative restriction explicitly.
The second freeze, **fffa2a71c8c82d5e2be250bd9d556a972f224d12**,
25,132 bytes, 592 lines, adds this restriction and updates the
actual EX reading range; it is preserved at
/workspace/scratch/85835e247d5d/batch12-source-completion-proof-v2-freeze.md.
The complete two-hunk v1--v2 diff was read back by the author and
sent to the nonauthor reviewer.

After v2, the author noticed that Section 6's last paragraph
could conflate two different uniformities: the local parameter
RN derivative constants can be independent of \(B\), whereas
the retained completion tail \(q_{B,N}\) need not vanish uniformly
for moving sources. The reviewer independently verified this
distinction. The one-hunk v2--v3 main diff makes it explicit;
all HC1--HC22 displayed formulas and every other mathematical
paragraph are unchanged. The companion provenance was also
corrected to describe the reviewer's prior high-level task
brief accurately, without claiming a blind review.

The already independently reviewed HS mathematical freeze remains
b08be55edc29b20434f05d4d7bddc1b8bcefdd58. Its current status/provenance-only
main is 541a45753ca72db4e239b3e4250cdd1427b57f18. Neither version is
modified by this new result.

## What is now proved

For the original critical zero-field NN model on \(\mathbb Z^3\),
every fixed finite even parity source set \(B\) has a source law
whose occupied parity components are almost surely finite. The
actual EX rule therefore exhausts its residual sources after finitely
many queries, including every queried zero edge.

The proof supplies the explicit bound
\[
 G_B q_{B,6|Q_R|}
 \le \sum_{y\in B}\mu^+_{Q_{R-1},\beta_c}(\sigma_y)
 \longrightarrow0.
\]
Thus the exact EX22 terminal-history masses sum to one and EX24's
recorded polynomial identity has a legitimate countable completion
for a fixed multilinear edge-polynomial representative chosen
before observing the history.
The fresh deleted-state law EX25 also has a genuine untruncated
probability mixture. No signed spin insertion is replaced by a
positive spin law.

For a fixed finite set \(F\) of actual coupling parameters in a
compact positive set, HC21 gives a bounded local likelihood ratio.
HC22 controls the tails of the first two derivatives of all terminal
history masses uniformly in these parameters. The resulting
normalizer differentiation does not require a finite mean history
length.

No M0 assumption, strengthened two-point exponent, finite query
moment, macroscopic-source rate, raw-stress volume estimate, Ward
normalization or special conformal limit is claimed. The old HS21--25
quantitative conclusions keep their original premises.

## Complete proof-source inventory and actual reading

The remote baseline was
36dd5e1c01205d9a62dc71c9704ccd316e4aabaa and the owned baseline tree was
de848278a1a98f5dda24da0a2584a984185d0542. The exact current remote
repository guide was read in full from the scratch snapshot
batch12-remote-repository-guide.md, Git blob
0f0b092d419aeb62b1cccce22a8c66929b38e05a. ENTRY.md, input/problem.md and
input/README.md were all read in full at the beginning of this batch.
ENTRY is now being updated by the parent; its evolving navigation
is not used as a proof premise.

| Owned source | Exact blob used | Actual read and use |
| --- | --- | --- |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | Complete 18 lines; full target and model |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | Complete 23 lines; conventions and task scope |
| work/source-exterior-response.md | 47926f3cab0b801b346a5d53af03e1f469566a99 | Complete 670 lines earlier in batch; HC reread 1--180 and 186--538; actual rule, EX13--15 multilinear record, EX22--25 |
| work/current-fusion-response.md | bd902462ce68d91e63f4829f3084a753d159d99c | Complete 768 lines; finite cylinder construction in Section 6 |
| work/deletion-stability-response.md | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Lines 1--540 continuously, including the complete operative finite FK/ES construction; those finite identities are rederived in HC |
| work/history-stress-response.md | reviewed math b08be55edc29b20434f05d4d7bddc1b8bcefdd58; status-only main 541a45753ca72db4e239b3e4250cdd1427b57f18 | Author's complete 784-line mathematical version and later status/provenance changes; used to identify which old conditional conclusions remain unchanged, not to supply HC's FK completion proof |
| input/batch02-source.json | 82959a6e6030eb9e6ef2d8143dad6f9343eba095 | Lines 28--56 only, ADS entry as source-discovery metadata |
| work/series-decoration.md | be3dce2f1442ee4f6cfee069f8ab645d820a5343 | Lines 560--590 only, source ledger as metadata; no decoration theorem adopted |

The sole imported critical theorem is \(m^+(\beta_c)=0\) for the
original NN model on \(\mathbb Z^3\), from:

**Michael Aizenman, Hugo Duminil-Copin, Vladas Sidoravicius**,
*Random Currents and Continuity of Ising Model's Spontaneous
Magnetization*, exact [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
29 June 2014; *Communications in Mathematical Physics* 334 (2015),
719, [DOI 10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y).
The [arXiv metadata](https://arxiv.org/abs/1311.1937) was also opened
directly to verify the version history, authors, journal and DOI.

Actual primary mathematical reading: Section 1.1's full model,
C1--C4 and free/plus definitions; Theorem 1.2; the complete Section
1.4 including Corollaries 1.4--1.5 and the original unit NN
application; complete Sections 2.2--2.3; complete Sections 3.1--3.3;
and complete Appendix A. The finite switching proof's end and
Appendix B.1's statement were also read. This does not assert a
full read of the whole paper, and the unread Appendix B proof is
not a premise. The HTML was opened directly at the requisite
sections; a theorem title or search snippet was not the source
of the adopted scope.

The older author-hosted
[PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), dated
20 February 2014, was first inspected for setup and statements,
then superseded for operative proof checking by the exact v3 HTML.
The arXiv v3 PDF call returned a DisabledError; this failed access
was not counted as a completed read. No whole-paper PDF claim is
made. No later search crawl date is treated as the preprint date.

No other unit supplied a mathematical premise. No GR or FT theorem
is a premise of HC1--HC22.

## Contribution roles and independence

/root/history_stress independently proposed and derived this route
after completing HS and the nonauthor review of GR: finite FK and
uniform parity-subgraph coupling, the bounded fixed-source toggle,
critical finite-cluster transfer, complete EX termination, the
source-conditioned FK refinement of its tail, and the finite local
parameter corollary. These derivations and this manuscript are the
author's work in this batch; no priority over classical graphical
representations is asserted.

/root authorized a separate manuscript and requested explicit
coverage of the finite joint law, exact critical input, toggle
density, complete zero-query rule and limit order. The parent
reported independently considering the same route and independently
checking the critical theorem. The parent supplied no new HC
derivation step before the first freeze. After that freeze, the
parent read the entire manuscript and handoff and identified the
HC20 scope issue. The author accepted this substantive integration
correction: repeated edge powers must be reduced by
\(\tau_e^2=1\), and the multilinear representative fixed before
recording. For a single-edge graph with \(B=\partial e\), directly
recording the unreduced polynomial \(z_e^2\) would instead give
\(\coth^2\beta\ne1\). This exact counterexample and the resulting
correction are part of the provenance. The parent's integration
check is not counted as an additional full independent review.

/root/frontier_transfer was assigned full independent review only
after the author's derivation. The parent's review assignment did
include the high-level candidate route through the vacuum
even-subgraph/FK law, critical zero magnetization and a finite
toggle. The reviewer did not open the author's evolving HC
manuscript or supply HC derivation steps, and received its full
proof only after the first freeze. This is a full nonauthor
review, not a claim of blindness to the route. HC20's correction
is attributed to /root, and Section 6's constant/tail distinction
to the author's post-freeze self-check; the reviewer independently
verified their resolutions. The reviewer owns only
work/source-completion-response-review.md. The main proof and
handoff remain author-owned.

## Review targets, failed extensions, and limit discipline

The full review should check every section and source scope,
especially the exact cycle-space cardinality with isolated
vertices; the \(p/(2-p)=\tanh\beta\) marginal; HC7--HC9's finite
source normalization; all-wired domination and the precise plus
box \(Q_{R-1}\); finite-cylinder limit order; the density being
applied before a toggle rather than between disjoint source
supports; zero edges in HC17--HC18; and the parameter derivative
sum in HC22.

The following tempting extensions are not proved or used:

- An infinite-volume uniform cycle-space selection or conditioning
  directly on the infinite event \(A_B\).
- A finite mean of \(|C_B|\) or \(|K_H|\) from their almost-sure
  finiteness.
- A decay exponent for plus-boundary magnetization from its
  convergence to zero.
- Uniform fixed-source toggle constants \(t^{\pm2|S_B|}\) when
  the required path set grows with source separation. The distinct
  local parameter constants in HC22 can be independent of \(B\)
  for fixed \(F,\mathcal K\), but the bound still contains the
  unpaid moving-source tail \(q_{B_a,N(a)}\).
- Uniform RN derivative constants for a coupling set growing as
  the raw stress support.
- A spin law for the signed insertion \(\sigma_B\).
- Direct substitution of the scalar parity record into unreduced
  powers of the same edge; the preceding single-edge example
  disproves that extension, and v2 fixes the operative scope.

The finite source set and finite cylinder are fixed before the
free-box limit. Only then does the radius or query cutoff tend
to infinity. Every later mesh limit needs its own quantitative
estimate. These are explicit limitations, not numerical failures
or an unreported abandoned computation.

## Completed independent review and author readback

The complete review is
[work/source-completion-response-review.md](../work/source-completion-response-review.md),
Git blob **7c6897d202802f909522d6277ca68d5ac8c9422b**,
**27,776 bytes, 528 lines**. Its verdict is PASS for the precise
mathematical freeze 196b3cffab9ada5d19e57c53da01db2d5173cc2f.
The reviewer read the complete v2 main, all v1--v2 and v2--v3
changes, both relevant handoffs and the operative proofs listed
in the review. Every paragraph and formula of v3 is thereby
covered; the reviewer does not claim a separate full v1 read.

The author then read all 528 review lines, including every
reconstructed joint law, boundary comparison, local limit,
toggle, zero-query argument, record restriction and derivative
envelope. All conclusions and limitations were accepted.
The final main changes only its status paragraph after that
readback; Sections 0--7 remain byte-for-byte the reviewed
mathematics and source audit. Neither this readback nor the
parent's integration check is another independent review vote.

## Bibliographic-only check after the proof freeze

The publisher's
[article page](https://link.springer.com/article/10.1007/s00220-014-2093-y)
was opened to verify the exact page range and publication dates:
volume 334, pages 719--742, issue date March 2015; first online
publication 3 July 2014. This confirms the main's volume citation.
A direct DOI open had failed before the publisher URL succeeded.
Only metadata and the abstract were read there; the mathematical
input remains the already checked arXiv v3 proof.

A bibliography search also surfaced two possible later reading
targets, neither opened or used as a theorem in HC:
[The Uniform Even Subgraph and Its Connection to Phase Transitions
of Graphical Representations of the Ising Model](https://link.springer.com/article/10.1007/s00220-025-05297-3)
and [Sparse reconstruction in spin systems II: Ising and other
factor of IID measures](https://link.springer.com/article/10.1007/s00440-025-01395-4).
These are discovery leads only; their hypotheses and proofs have
not been checked by this author and no result is imported from them.
