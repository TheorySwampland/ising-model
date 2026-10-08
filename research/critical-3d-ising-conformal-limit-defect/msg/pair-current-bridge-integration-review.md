# Transfer audit of the current and finite-cube proof

Research date: 2026-10-08. **PASS.** This audit compares the complete frozen sources with [Ordinary-leg current bridge count and cooling transport](../work/pair-current-bridge-response.md), including all 37 tagged equations, every proof paragraph, all scope qualifications, the destination links, the single charged-leg pointer, and the source/review transfer metadata. No correction to the frozen packet is required.

The reviewer authored the current component and independently reviewed the separate finite-cube proof. This is a source-to-canonical transfer audit, not a new nonparticipating proof review. The two earlier nonparticipating proof reviews retain their own roles and source freezes. The bulk-bridge lead's development contributions to both components are preserved explicitly.

## Frozen artifact

The following complete file hashes were checked against the supplied frozen packet.

| Artifact | SHA-256 |
| --- | --- |
| [Canonical manuscript](../work/pair-current-bridge-response.md) | `410e3aad2d0c13bf56f33a86a0dfb67cf8c56dfe7a436b802c8bcafbc82ecd8d` |
| [Current source](pair-current-bridge-response.md) | `6d9c94384ede7f6ceb781190af68db11b437a2abeaa340234b42e805ccc8a924` |
| [Cube source](pair-cut-response-nonmonotonicity.md) | `603382d02f452e3287393b4d6dafb92521e840a10e32acb3ac4c3a9f5ac3c754` |
| [Current proof review](pair-current-bridge-response-review.md) | `3b60f2f1838cebe3a40fb36eadb69817bfad5a4e6797826545da5ca3e2a3643a` |
| [Cube proof review](pair-cut-response-nonmonotonicity-review.md) | `a64ce9a515ceb5a67967f00c3847dff3233fc5a437bc7e02c2223f8169047723` |
| [Charged-leg pointer destination](../work/parity-charged-leg-response.md) | `cd4da5d9e0636101df51f99ffd3a2a46518d05a24a9c2fe9d1c74db494e9d333` |

The preserved preimages were also read or compared directly. Their hashes are: current source `c3bc40b34629cc857c27553d88faf7ff37f93677dc2d5eac5a61cbd041efdfb8`; cube source `b4a51e3a4da3283c39e6d1f29f9bd005d9bb2548eed90f8bdb6cfb5ad6e59ffd`; current review `4499c9a19b51a3421782560ba92b0aa0937db710d26d46363eee6fac19331a3e`; cube review `1c30a77d05cf75ce8178e23652ce5845a6e9fed3b1b3a970bc93629462307f05`; charged-leg manuscript `ad1a03c5e6c63323c1791c46914069fe0a33edc2042c75987116c6a0c7e1a64e`.

## Complete proof correspondence

The current component retains all 24 source tags as CB1--CB18 and CB15a--CB15f. The finite-cube component retains all 13 source tags as CU1--CU13. All tags are unique. The reviewer read the complete canonical text, including the opening summary and both provenance sections, and compared both complete source bodies through their author-provenance statements.

After accounting only for the component title, heading depth, equation namespace, and destination-relative links, both scientific bodies and their author-provenance paragraphs agree exactly. A separate text comparison checked every inline and display mathematical span while removing only the prefix from equation tags: all 166 current spans and all 85 cube spans are identical. This separate check protects mathematical superscripts and numerical arguments from an overbroad reference substitution. In particular, the two factors in \(L_J=L_J^{(1)}L_J^{(2)}\) retain their original superscripts.

The current transfer preserves the mod-two source convention, all source/probe coincidence cases, removal of the whole physical support edge, the positive even vacuum multiplicities, and the complete current normalizers. It also preserves the tangent-coordinate coefficient, the original pair weights without a correlation reweighting, the credited fixed-source critical current input, the finite-cooling density, the complete internal-record total-variation proof, the actual infinite-current expectation, and the critical outer-box errors \(CR^2/L\) and \(CR^5/L\). The fixed-scale order, absence of a uniform cooled tail claim, credited integral, and unresolved endpoint lower bound are unchanged.

The cube transfer preserves the induced graph and four fixed source leaves, the source-excluding complete cut, the fixed punctured-cube constants, the exact star denominator, the strict tangent derivative sign, and the full three-leg extension. It retains the distinction between a finite test of coefficient-one cooling transport and the original infinite critical state with its prescribed thick collar. Neither component is promoted into a polynomial critical-endpoint lower theorem.

The canonical opening accurately summarizes those retained conclusions and introduces no additional mathematical premise or result. Its namespace paragraph correctly separates the two local notations.

## Reference and link check

Internal equation references are consistently namespaced CB or CU. The explicitly external reference to the pair reflected screen remains equation (6), and the reference to the ordinary-leg sum in the charged-leg theorem remains equation (14). The IHR references remain unchanged. These external references were checked separately from the namespace comparison.

Destination-relative links resolve to the same underlying dependencies. In particular, links from the new canonical location to the charged-leg theorem, thermal barrier, collision-component theorem, and Gaussian spin-moment input now use sibling work paths. The cube's critical-coupling calibration correctly uses the message path from the canonical location. The read-only peer current-law link retains its original target and section. Source backlinks select the correct current or finite-cube component in the consolidated manuscript. Proof-review and transfer-review links retain distinct destinations and distinct review roles.

## Exact pointer and metadata scope

Comparison of the charged-leg manuscript with its preserved preimage gives exactly one insertion: one paragraph, followed by its separating blank line, immediately after the existing endpoint question in its scope section. There is no deletion, replacement, equation change, or other pointer change in that file. The paragraph links to the new canonical manuscript, states the actual current interpretation and \(CR^5/L\) approximation, and limits the finite cooling counterexample to its stated scope. The preceding statement that the original endpoint question remains open is retained.

For each source, the preimage comparison changes only the final review-status footer. The entire scientific body and its development-provenance text remain unchanged. The new footer records the completed nonparticipating proof review, canonical destination, equation namespace, and the present transfer audit's authorship qualification.

Both proof reviews retain their complete preimages as exact byte prefixes. Their only additions are the final canonical-transfer metadata sections: 940 bytes in the current review and 937 bytes in the cube review. Those additions record the final source and canonical hashes, preserve the original proof-review hashes as historical freezes, and correctly describe this audit as a transfer review by the current author and prior independent cube reviewer. No earlier review finding or provenance statement was rewritten.

## Audit boundary

This is a complete correspondence and scoped-diff audit of the frozen packet. It does not rerun the earlier mathematical verifiers, reprove the accepted current-law or reflected-screen inputs, or claim a new nonparticipating proof review. The checks used full saved-file reading and direct textual comparisons, including a temporary in-memory comparison of mathematical spans and append-only byte prefixes.

Only this new audit file was written. No frozen source, canonical manuscript, pointer, earlier review, shared navigation, or commit was changed by the reviewer.
