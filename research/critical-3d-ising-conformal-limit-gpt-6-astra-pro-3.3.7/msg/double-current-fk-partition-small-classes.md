# DPS044: pre-review author handoff

Unit: Ising 3.3.7. Object: work/double-current-fk-partition-small-classes.md. Author candidate v1, pending a new complete independent review and subsequent actual author response. Authors and mathematical formation contributors: root / Lacia and audit_response. This handoff records formation already performed; it records no future verdict, acceptance or publication.

## 1. Authorized object and completed formation

Root authorized exactly the new work and msg paths with this basename. Both paths were checked absent before writing; the separate clock after that check was 2026-10-13 03:43:13 UTC. No other file was changed for this object. The mathematics was done by hand. Text reads, file creation and byte/hash accounting were the only local computations; no mathematical program, CAS, enumeration, numerical sampling or test was run.

The initial direction was to distinguish full edge-support order, already obstructed on theta graphs in DFO, from stochastic order of the complete vertex partition. Audit_response first supplied the exact principal-downset formula, a direct three-vertex upper-set verification, and the nonuniform cycle/cactus support coupling. Root authorized a focused finite-graph manuscript.

Before any formal freeze, root then supplied two formation-stage clarifications and extensions, both incorporated after independent hand-checking. First, every simple graph on at most three vertices is a cactus, so the three-point proof is a direct consistency check inside that class rather than an independently larger graph class. Second, the theta embedding in every noncactus graph, the unused path-length restriction in DFO, and a finite positive-coupling perturbation give the converse universal-support characterization. These were author formation steps, not review revisions.

## 2. Complete scientific scope

All graphs are finite and simple, with free boundary, zero field and finite ferromagnetic edge couplings. Couplings may be inhomogeneous and may vanish. Both laws use exactly the same \(J_e\): two independent vacuum currents versus FK with cluster weight \(2\) and \(p_e=1-e^{-2J_e}\). The convention for zero currents is \(0^0=1\); isolated vertices belong to the vertex partition.

For any deterministic vertex partition \(\pi\), let \(s_\pi\) be the sum of its crossing couplings and \(R_\pi=\prod_i Z_0(S_i)/Z_0(G)\). The main manuscript proves the exact probabilities
\[
\mathsf D_J(\Pi\preceq\pi)=R_\pi^2,\qquad
\phi_J(\Pi\preceq\pi)=e^{-s_\pi}R_\pi,\qquad
R_\pi\ge e^{-s_\pi}.
\]
This is a principal-downset comparison on every finite graph. A separate abstract three-point partition-law example proves why these comparisons alone do not imply full stochastic order. That example is explicitly not asserted to arise from Ising.

For at most three vertices, the actual top-partition probability difference has an explicit nonnegative polynomial decomposition. Together with the actual two-point probabilities and the principal-downset formulas, it checks every upper set. A finite mass-allocation argument supplies a monotone coupling of the five possible partitions. This is a special case of the later cactus support theorem; its role is to make the missing upper-set information explicit.

For one cycle, the two actual support laws have the same probability of a nonempty cut set. Their conditional cut laws are Bernoulli cut sets with parameters \(1-x_e\) and \(1-x_e^2\), respectively, conditioned to be nonempty. The proof uses two independent Bernoulli-\((1-x_e)\) cut sets under a named product reference law, conditions their union to be nonempty, and chooses the first nonempty set for FK. The union is the double-current cut set. The displayed normalized distribution calculation proves the correct marginal and inclusion; it does not replace a conditional law by an unconditioned product law.

The cactus even-subgraph law factors independently over its edge-disjoint cycles. Bridges have empty parity and Bernoulli support parameters \(x_e^2\) and \(x_e\). Independent assembly of the explicit cycle and bridge couplings proves actual full-support inclusion on every finite cactus, including disconnected graphs, articulation vertices, zero couplings and isolated vertices.

Conversely, two distinct simple cycles sharing an edge yield a theta subgraph by an excursion outside the first cycle. Its three path lengths may include one length-one path. The parity and Bernoulli calculations depend only on the three path products \(u,v,w\in(0,1)\). For the increasing event that at least two specified theta paths are entirely open, the exact double-current minus FK probability is
\[
\frac{2uvw(1-u)(1-v)(1-w)}{(1+uv+uw+vw)^2}>0.
\]
With outside couplings zero this is an exact finite subgraph counterexample. Positivity persists when all outside couplings are changed to sufficiently small positive values, by the explicit finite rational probability formulas. Thus a finite simple graph has full-support domination for every finite nonnegative assignment if and only if it is a cactus; equivalently, the same characterization holds when the universal quantifier is restricted to finite strictly positive assignments.

The converse does not say that every noncactus graph fails at every coupling assignment, or at homogeneous positive coupling on the full graph. The general partition-order question remains unresolved here. No infinite-volume coupling, critical \(\mathbb Z^3\) comparison, nonvacuum source transfer, original physical-plane response bound, or Gaussian exclusion follows. The original fixed-normalization, all-real-mesh non-Gaussian conformal-limit target remains OPEN.

## 3. Primary sources: actual read scope and limits

Frederik Ravn Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, official PDF https://arxiv.org/pdf/2006.15897v2, is credited for the classical support representations and surrounding comparison context. Audit_response actually read the returned PDF text LF0–451 during the complete DFO review, including introductory formulas (2)–(4), the displayed uniform-even-subgraph argument and the theta discussion. The necessary-source reading checkpoint before saving that review was 2026-10-13 03:16:08 UTC. This is not a claim of reading the entire paper, obtaining local original PDF bytes, or viewing any image pixels.

The bounded post-DFO partition screen also actually read Hansen–Jiang–Klausen, https://arxiv.org/html/2506.10765v2, the returned §2 representation text LF136–178 and Appendix B.2 proof LF612–625. Its double-current / XOR construction gives a conditional agreement-domain law at \(2J\); it is not adopted as a same-\(J\) partition-domination theorem. It is context rather than a premise of DPS1–26.

No result from a secondary search snippet is a mathematical premise. This bounded screen is not an exhaustive priority search, and the authors make no claim of global novelty. All finite representation and normalization calculations used in the main theorem are supplied there rather than being left to a source citation.

## 4. Own DFO antecedent and role boundary

The frozen DFO main is work/double-current-fk-support-obstruction.md, 8,709 bytes / 116 LF, blob 5d91c7ea7391ae48fb69445b58cf8659984307c7. Audit_response actually read its complete main and 40 LF pre-handoff and served as its noncontributor reviewer. Its review, work/review-double-current-fk-support-obstruction.md, is 12,395 bytes / 98 LF, blob 8dc47cce17dbe77c94579af92e67ed78615475b6; its complete saved review readback and metadata were followed by the separate clock 2026-10-13 03:20:04 UTC.

The actual accepted DFO handoff is 6,640 bytes / 52 LF, blob e636bb9ec37c0a05b9626a202008735a1afef640. Audit_response actually read the new LF41–52, checked final/main/review identities and the exact original 40 LF prefix, then took the separate clock 2026-10-13 03:23:10 UTC. This was acceptance-scope confirmation, not a new vote. Those frozen DFO files were not edited for DPS.

DFO's theta formulas are credited as antecedent. Here the length-one-path extension, the containing-graph event, and the all-positive perturbation are independently paid in the full proof. Audit_response is a contributor to DPS and therefore cannot provide its independent review. The old DFO review is not extended to this object.

## 5. Formation credit and review boundary

Root is a contributor for the partition-order direction and its scope, the containment of the three-vertex class in cactus graphs, and the noncactus converse with positive-coupling perturbation. Audit_response is a contributor for the principal-downset proof, all-three-point-upper-set proof, explicit nonuniform cycle/cactus coupling, and complete hand verification and writing of the resulting theorem.

Neither contributor supplies an independent DPS vote. Root intends to assign a new full-object noncontributor review; this handoff does not assert that the intended reviewer has read, approved or accepted anything. Audit_response did not inspect or participate in the separate forming batch 045. The earlier general-vacuum exploratory work and the old DFO reviewer role are disclosed source relationships, not a claim of blind review here.

## 6. Actual author readback and main identity

After incorporating all formation-stage changes, audit_response actually read the entire final main in ranges LF1–170 and LF171–310, covering all eight sections, DPS1–26 and every unnumbered argument. The following metadata were then computed from the actual complete UTF-8 bytes; a separate subsequent clock was 2026-10-13 03:53:24 UTC.

- Main bytes: 24,097; LF: 310; CR: 0; other control characters: none; terminal LF: present.
- Main Git blob: 50101c1def2e854c969f840544d00a5bbdedcaba.
- Main SHA-256: 40d19c53330fa8b5a02690970aea96d589464d68c0ca244a44d9528c43533ccf.

This handoff is being saved after that completed main readback. Formal delivery of the two-file freeze will follow actual full reading of this saved handoff, rechecking both complete identities, and another separate clock. No self-referential final handoff identity, future independent verdict, author acceptance or publication has been pre-recorded.

## 7. Actual author reception of the complete DPS044 review

Audit_response actually read peer032's complete saved work/review-double-current-fk-partition-small-classes.md, all eleven sections / 148 LF, in ranges LF1–80 and LF81–148. This was followed by recomputation of the complete main, original 69-LF handoff and review identities, and then the separate clock **2026-10-13 04:06:39 UTC**. The review is 22,429 bytes / 148 LF, blob 746f83ea3ab599cad321ec6c0945cb9576b9cb52, SHA-256 be074b7f83ea02fd4ebb1a83768bc56a98c369008a768fbc4625498d1cdb6006. All three identities matched their formally delivered versions.

Having completed that reading, audit_response **ACCEPTS without reservation** the complete scoped PASS, with zero mandatory mathematical or source changes and no revision round. Acceptance covers DPS1–26 and every unnumbered argument: exact support normalizers and cut ratios, the insufficiency of principal downsets, all three-point upper sets, the conditional first-nonempty-cut coupling, independent cactus assembly, the length-one theta extension, and the fixed-event positive-coupling perturbation with its correct universal quantifier.

The accepted limitations remain unchanged: three-point graphs are contained in the cactus class; the necessity theorem supplies a bad assignment on each noncactus graph and does not assert failure at every or homogeneous assignment; general partition domination, infinite-volume/source-conditioned comparisons and the original three-dimensional non-Gaussian conformal limit remain unresolved. Classical source credit, each actor's actual reading scope and the nonblind antecedent roles in the review are accepted as recorded.

This is the contributor's actual response to the one new complete noncontributor review, not a second vote and not an extension of the old DFO vote. The frozen main and the review are unchanged. This appendix alone is appended after the exact original 69 LF; no root reception, report or publication is recorded in advance.

## 8. Root's subsequently completed author reception

Root reported actually reading the complete review in LF1–80 and LF81–148 and the author's acceptance LF70–79, then checking the complete main/review/final-handoff identities and the exact original 69-LF prefix. The separate subsequent clock was **2026-10-13 04:09:54 UTC**. Root, as a formation contributor, **ACCEPTS without reservation** all DPS1–26, the unnumbered arguments and the stated source/role boundaries, with zero revisions and zero additional independent votes. This paragraph records that received, already-completed author action; it preserves the exact preceding 79 LF and does not record a future report reception or publication.
