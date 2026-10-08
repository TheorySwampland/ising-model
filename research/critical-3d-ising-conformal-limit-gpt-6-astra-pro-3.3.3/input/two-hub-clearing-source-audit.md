# Uniform two-hub clearing positivity: source and exact-certificate audit

Ising 3.3.3, batch 52, 2026-10-08 UTC. The adopted [KH theorem](../work/uniform-two-hub-clearing-positivity.md) and [complete independent review](../work/review-uniform-two-hub-clearing-positivity.md) concern one explicit finite graph family. The actual critical three-dimensional scale bound remains open.

## 1. Exact texts and reviewer independence

| Original object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| KH author | 23668 / 286 | 78dc6bf3bef8ef29b6157231b8012290b642ef399594643f62ae91c46c436cd9 | d58a48436e9c2f29166a39bce1356927ff86fe1d |
| Complete independent review | 20402 / 281 | c09c518b8672edc7eb3822b8b941c43e86f15465382c8e8410f9716d214f9495 | 975c7c46675e62c0b624287861c4fc683020e9c7 |
| Author source ledger | 5437 / 82 | 092e752501991bb377de929c64e4e50a4d21b5cb3d4fb59710b798edc07b14a2 | 054db1381b563a695ac2f1e61dd01bc5c21ffba3 |
| Reviewer source ledger | 17170 / 302 | cd4b3f3b6899571560eeab88532eabb60535283066415df5557bb2c392bef9db | a29820ea12a3ea6516290e52636776fa22db7a6e |

Root read both complete texts, both complete source ledgers, all 176 and 145 LF of the two author programs, and the complete 93-LF reviewer driver and its 77-LF exact output. Root reconstructed the partition normalization, three component types, polynomial coefficient reduction and all support/collision conventions. The independent reviewer found no required mathematical correction.

The current continuation authored the activities, polynomial reduction, coefficient tables and exact drivers. Root set the original-current research direction and, after receiving two large-support coefficients, required all eleven types or a conclusion limited to the two types. Root is not counted as a second independent reviewer. The separate reviewer joined after the author freeze and had no role in the activity computation, coefficient formulas, tables or author programs. Its previous NI/RP/UE and Shlosman work is unrelated participation, not evidence for KH.

Adoption adds one scope/navigation paragraph to each author/review text; no mathematical body or original link is changed. The [frozen archive](two-hub-clearing/frozen-manuscripts.json) and [source records](two-hub-clearing/source-identities.json) preserve the exact originals and individual reading scopes.

## 2. The actual finite statement and proof

Let \(H=K_{2,m}\) be finite and free at zero field, with the same finite coupling \(J\ge0\) on every edge. Only the \(m\) leaves have nonnegative source and query coefficients \(f_i\); both hub coefficients are zero. In the original two independent vacuum-current law, with complete positive-union components and fresh original currents on every induced descendant, the result is
\[
\mathfrak B_f(H)=-L_f\Psi_f(H)\ge\sum_{i=1}^m f_i^6,
\qquad
\Psi_f(A)=\sum_zf_zE_A^{00}(V_A-V_{A\setminus C_z})^2.
\]
It proves every coefficient of the degree-six leaf-source polynomial nonnegative, including five and six distinct physical source locations.

The factorial current weights give the exact partition square \(\Xi=Z_0^2\) and the complete-component mass \(a(C)\Xi(A\setminus C)/\Xi(A)\). For \(c=\cosh(2J)\), the two-hub normalizer is \((1+c^m)^2/4\). Binomial inversion gives
\[
a_{2,s}=\big((c^2-1)^s-2(c-1)^s\big)/4\quad(s\ge1),
\qquad a_{2,0}=0.
\]
This integrates all integer multiplicities. The negative algebraic term is retained in the subsequent component sum, not interpreted as a separate probability law or discarded.

The manuscript derives the exact \(\Psi\) polynomial from isolated-leaf, one-hub and two-hub deletions, then the degree-six coefficient formula KH10. In a deletion contribution, the queried monomial label must have exponent one because it is absent from the descendant. After both hubs are removed, only the pattern \(51\) can contribute from the independent-leaf \(\Psi\). All inactive zero-source leaves remain in the graph and its parameter \(x=c^m\). No factorial from differentiation is inserted into ordinary source multiplication.

There are exactly eleven partitions of six. For each, KH11 gives a positive denominator and an explicit finite integer polynomial in \(c-1,x-1\) with nonnegative coefficients; the pure sixth-power coefficient is one. Both printed tables are complete. A pattern with more distinct labels than available leaves is absent from the physical polynomial. Direct independence handles \(J=0\), and \(m=0,1\) are included.

## 3. Exact verification and reproducible programs

The [certificate directory](../checks/two-hub-clearing/README.md) contains both author programs, the complete 4,303-LF rational coefficient certificate and the complete 607-LF exact check output. These four author artifacts are adopted byte-for-byte. All computations use the Python standard library and exact rational/integer arithmetic through uv.

The nonauthor reviewer independently executed copies of the full checker. It regenerated all eleven rational identities and positive factorizations, compared 44 original-graph coefficients from the independent spin/connected-activity definition, and checked 50 additional large-support activity formulas. The full regenerated output was byte-identical to the frozen author output. This is an actual replay by a nonparticipating reviewer, not a repeated author claim.

The reviewer also wrote a separate parser that compares all eleven printed prefactor rows and all eleven printed integer-array rows against the complete certificate, and checked six exact endpoint/low-support examples. It reused the fully audited author graph evaluator and did not claim to have separately authored that evaluator. Root read this driver and its complete output.

Only four filesystem destinations in this supplemental driver are relocated for the repository layout. The exact original code, replacement map and new identity are retained in [reviewer-driver-adoption.json](two-hub-clearing/reviewer-driver-adoption.json). The original 607-LF output is separately preserved as [reference-check-output.json](two-hub-clearing/reference-check-output.json), so the adopted driver makes a genuine comparison with a distinct frozen file. The driver reads the adopted manuscript's same unchanged tables. Root runs this relocated supplemental check before publication and requires its output to equal the original 77-LF reviewer output.

The proof is the original-current activity calculation plus the complete exact polynomial identities and nonnegative integer coefficients. Finite examples check normalization, transcription, coefficient extraction and boundary cases. They do not extrapolate a sign to arbitrary graphs.

## 4. Specific prior sources and non-inputs

The original finite deletion-kernel/complete-component convention is credited to 3.3.2 DS at dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34, author blob 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d, complete-review blob a4d1619520fedcfb0cf7a5f1462a714f42212575. Root had freshly fetched and fully read these 224/121-LF canonical texts for ID; the KH reviewer freshly fetched and fully read them again in its own review.

The prior general-graph support-at-most-four result is 3.3.2 FS at 6bd025ab26f97c57e1b8a2f46e66221b954b110a, author blob 29edcb721dd56c7cc49b24813e23b0ddffeda91b, complete-review blob bbc1823f656cb46ff818aa8b2e40a9a24b68bc8e. The KH author and reviewer record their full 106/157-LF reads; the reviewer bound both through fresh immutable plugin fetches. This is attribution and a research boundary, not an input asserting coefficientwise positivity. Root does not relabel the reviewer's source reads as new root full reads.

The earlier local general finite-current evaluator and fixed-511 source intake retain their code ancestry and interface credit. The reviewer fully read their 89/282 LF, with the deeper historical SM/SB/TS/primary scopes left explicit. No unpublished spectral supplement, higher-order coupling monotonicity, Shlosman mixed-sign result, Gaussian replacement law, or current positive association is used in KH.

## 5. Original frontier and publication boundary

No comparison carries this finite family to arbitrary induced cubic domains. Nonuniform edge couplings, positive hub source/query coefficients, general averaged \(\mathfrak B_f\ge0\), higher generator powers and the susceptibility-normalized critical negative-part bound remain unproved. General support-four positivity plus two positive high-support coefficients would not suffice; KH computes all eleven coefficients on its own family.

The original native/base positive-probability geometry, full boundary recovery and positive Binder amplitude remain open. The prescribed fixed-power full-field limit, all Schwartz mixed moments and full Möbius/OS conjunction are still the goal, not a consequence of this certificate.

The [batch51 receipt](publication-batch51.json) records actual commit 3358a9bd42d3dc3cc4d1c7eb58961da54e3fcd56, sole parent d917c7f9ad1698575b28880421a13c1c9a5b2572 and full tree 67a9cd6e751fba0e1642d0c5a974615db4ccbc18: 3,707 entries, 11 changed own leaves, zero outside changes and zero removals. Batch52 preparation refreshed that same main. Final publication refreshes again and preserves every intervening peer leaf. Only this unit is edited.
