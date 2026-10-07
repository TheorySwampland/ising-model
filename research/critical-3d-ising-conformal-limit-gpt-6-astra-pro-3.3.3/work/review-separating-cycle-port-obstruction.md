# Independent review of the separating-plane cycle construction

Publication note: the complete frozen review below is reproduced unchanged after this note. Original identity: 14,360 bytes / 168 lines, SHA256 d4e3af573072635f2b61a585e15db285974756e826aa393186bc385499328e1f, Git blob 36783b4f59c6cc0fbef91c2e91db528e51d08be4. The adopted [proof](separating-cycle-port-obstruction.md) changes only publication status and provenance; the two independent check files are in [checks/separating-cycle](../checks/separating-cycle/).

2026-10-07. Ising 3.3.3. Frozen scratch review by the native-reflection investigator, who did not author the candidate. No peer, author, index, or repository file was edited.

The original 332-line object and the final 460-line v2 were both read in full, and the complete diff was checked. **No blocking mathematical defect remains in EP1–23.** V2 fixes the generic constant notation in §6, preserves the fixed source-amplitude dependence, credits the published peer cycle formulas, and correctly adds the high-branch-density construction. This acceptance is for the exact frozen v2 below, within its stated single-record and selected-radius scopes.

## 1. Exact objects and direct reading

Original author: audit-mixing/entropy-probe/separating-cycle-port-obstruction.md, 15,111 bytes / 332 lines, SHA256 817e0e0ed7295bcff3b748f61401074f0a6fe80457abb4491175afb6295281c1, Git blob 0fa47fbaea21df362b5cbb771381c6f1d3db4d0d.

Accepted v2: audit-mixing/entropy-probe/separating-cycle-port-obstruction-v2.md, 21,720 bytes / 460 lines, SHA256 b2fe379f22f8aa0e80eca0d45361db259d939d087a48650a2f68e2cccbb066b0, Git blob 2061891b10cf27910f714434e5f781c8faa9b433.

The author's separate source-audit-76bb137f.md was also read in full: 15,553 bytes / 279 lines, SHA256 2484b49200b0deba72c937c78221a6f6b37822018fe5a27a77ddd59f9f0da440, blob 3b10d88e37ce1af6ed0de810960e6b304ca8cbd3. Its acceptance labels were not substituted for the following source checks.

At commit 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a:

| Direct source | Git blob | Reading scope |
|---|---|---|
| Unit 3.3.1 component-likelihood-low-moment-budget.md | 3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555 | Entire 292-line author text |
| Unit 3.3.1 horizon-entropy-clearing-criterion.md | fdd4af53822352f0f48a36c21ba772cb2671ea10 | §§1–3 through HE22 and its ordered limit |
| Unit 2 msg/plane-vacuum-clearing.md | f858933975587f6cb144c791107958c9fa82beb7 | Exact support law (53)–(55), transfer (56)–(59) and complete-record passage, actual finite-energy atom proof (60) |

The susceptibility selector, original-state MMS/infrared estimates and earlier clearing identities retain their inherited, previously audited attribution. This review reconstructs their uses in HE10–22; it does not claim a new full primary audit or a new audit of HE §4.

The newly published Unit 3.3.1 connected-support-separator-obstruction.md at e539912cf0114839dc64fb69c521e57ed8b36bd0 was read in full: blob e2218f4c065c20de88f7dc87c649df3b79135197, 16,394 bytes / 393 lines, SHA256 b9305d39c3816a4b7a40c32e1f603388ca0202f8f8de2c209f9d89f414e12d89. CS5–9 already contain the connected-multigraph count and arbitrary-cycle formulas underlying EP5–6. This overlap must be credited. Its specific critical ten-cycle point-root witness uses a separate temperature certificate; this review does not audit that certificate. EP needs no such input because its construction works at every fixed positive finite coupling.

## 2. Full-current count and repeated roots

For a connected spanning total current on \(v\) vertices with \(M\) labelled parallel edge copies, the incidence map over \(\mathbb F_2\) has rank \(v-1\). Any prescribed even first-current boundary has exactly \(2^{M-v+1}\) allocations. If the total boundary is \(a\triangle b\), prescribing the same first boundary forces the second to be empty.

Each integer split has exactly \(\prod_e\binom{m_e}{n_{1,e}}\) labelled realizations. Multiplication by \(\prod_e\beta^{m_e}/m_e!\) recovers its original factorial weight. Hence the prefactor \(2^{1-v}\) and doubled occupation parameter in EP5 are exact. This is not an unrestricted induced-graph covariance.

Summing strictly positive even occupations gives \(2A\), and odd occupations gives \(2B\). A fixed occupied simple graph therefore carries the factor \(2^{e-v+1}\): one on a tree and two on a simple cycle. Connectivity of a spanning cycle allows either all edges or exactly one omitted edge. Classifying those omitted edges relative to the two arcs gives

\[
 W_d=A^{n-1}\big[(d+2A)r^{n-d}+(n-d+2A)r^d\big].
\tag{RE1}
\]

At \(d=0\), the paths give \(nA^{n-1}\), and the full cycle gives \(2A^n+2B^n\). No marked diagonal sector is omitted. The root's possible position is counted later in the ordered plane sum, not as an extra factor in \(W_0\).

Pair the two arcs after multiplying numerator and denominator by \(t^n\). This gives EP7 exactly. Positive geometric summation yields

\[
 R_n\le 1+A^{-1}\frac{t}{(1-t)^2}+\frac{2t}{1-t}
       =\frac{(1+t)^2}{t(1-t)}.
\tag{RE2}
\]

Since \(nt^n\to0\), the finite sums converge to the same expression. There is no use of a numerical critical coupling.

## 3. Complete source sums and original lattice geometry

Every tree edge attached to the cycle is a bridge and is occupied in a connected spanning record. Its parity is fixed by the marks on its cut branch. Its two-current weight is \(A\) for even branch parity and \(B\) for odd branch parity. Thus the factorization holds at each endpoint pair before taking source sums.

For the original two stems the complete activities are

\[
 A_{uv}=W_*UV,\quad A_{up}=W_*UR_n,\quad
 A_{vp}=W_*VR_n,\quad A_p=W_*nR_n.
\tag{RE3}
\]

Any fixed nonzero nonnegative profiles are allowed; \(U,V\) cancel exactly, leaving \(n/R_n\). Keeping the original covariance normalizers in the likelihood comparison cannot change this ratio: they cancel algebraically to the activity inequality.

For \(k=\lfloor R^{1/4}\rfloor\ge3\), the perimeter in the plane is induced. Opposite square sides are separated by at least three, and the two normal axis stems have no extra edge to a cycle vertex. The full patch meets the support in precisely the cycle. Its removal separates every positive-stem source vertex from every negative-stem source vertex.

The fixed shapes \(\psi(x\mp3e_1)\) restrict nontrivially to their stems because \(\psi(0)>0\). They vanish on the plane and opposite stem. Their original ambient source weights remain fixed as \(R\) changes. Consequently this is an actual smooth macroscopic source comparison, beyond the peer's fixed point-root witness.

The source-mixture current normalizer cancels exactly as in (53)–(55). The entire collar is zero, and the exterior is double vacuum. For each fixed finite support,
\(Z_H\le e^{\beta|E_{\rm inc}(S)|}Z_{H\setminus S}\)
holds by integrating its spins against the normalized uniform reference measure. It gives a strictly positive lower bound on the exterior ratio uniform in containing boxes. Positive original normalizers and the closed-record passage give positive atom mass in the infinite free state. This is not uniform in \(R\).

## 4. Horizon and volume order

On the actual selected integer radii, HE10–14 give
\(\chi_R\ge cR^{3/2}\), \(h_R\ge cR^{-3/2}\) and \(\delta_R\ge ch_R\). Thus

\[
 a_R\le CR^{-1/2},\qquad
 T_R\le CR^{1/224},\qquad n_R\le CR^{1/4},
\tag{RE4}
\]

so \(a_Rn_R=O(R^{-1/4})\) and \(T_Ra_Rn_R=O(R^{-55/224})\), as in EP13. Given the support, its independent clocks avoid it with probability \(e^{-T_Ra_Rn_R}\to1\). The probability of the support itself cannot be omitted.

For the imported clearing window, \(T^2\delta^{1/3}\) becomes \(\delta^{55/168}\), while \(T^4(1+T)^4\delta^{1/21}\) is at most a constant times \(\delta^{1/42}\). These are the HE22 powers. Its fixed-\(L\) enlargement and ordered exhaustion are retained. First exhaust genuine free boxes at fixed \(R,L,T_R\); only afterward take the selected \(R\) limit. No rate uniform in growing outer volume or choice \(L(R)\) is used.

## 5. Entire collar and actual entropy mass

Set \(e=8R+n_R\). The simple support is unicyclic, with exactly \(e\) vertices, \(e\) internal edges and \(4e\) crossing edges. Its sourceless partition sum is
\(Z_S=\cosh(\beta)^e(1+t^{n_R})\).
Restricting each crossing occupation to be even is a positive subseries of \(Z_H\). Therefore EP14 has the correct direction:

\[
 \frac{Z_{H\setminus S}^2}{Z_H^2}
 \le \frac{\cosh(\beta)^{-10e}}{(1+t^{n_R})^2}.
\tag{RE5}
\]

The bounded fixed source coefficients have geometric sums \(U,V\le C_{\beta,\psi}r^{4R}\), without an extra factor \(R\). Moreover
\(W_0/B^{n_R}=n_Rt^{n_R}/A+2t^{n_R}+2\)
is bounded by a generic \(C'_\beta\). Thus \(A_{uv}\le C_{\beta,\psi}B^e\), and
\(B^e\cosh(\beta)^{-10e}=[t(1-t^2)^4]^e\).
The original \(C_R\ge cR^{9/2}\) proves EP15.

The original ratio \(V_p/C_R\le C_LR^{-2}\), together with (RE3), gives
\(L_{uv}\le C_{L,\psi}R^{-2}r^{8R}/(n_RR_{n_R})\).
Its positive logarithm is \(O_{L,\psi}(R)\). The identity
\(E_{Q_p}[L\log_+L;S]=Q_{uv}(S)\log_+L(S)\)
proves EP16 directly. It uses no entropy comparison of parity-singular full currents.

For \(q\ge1\), the exact density identity \(Q_pL^q=Q_{uv}L^{q-1}\) gives the factors

\[
 R^{-2q-5/2}n_R^{1-q}
 [t^{2-q}(1-t^2)^4]^{8R}
 [t(1-t^2)^4]^{n_R}.
\tag{RE6}
\]

This is EP17, including its endpoint \(q_{\rm lo}>2\), where the first exponential base equals one. The remaining factors still tend to zero. These bounds concern the displayed one support per radius; no sum over all cyclic, branched or other records follows. Hence they do not contradict HE5 or an averaged comparison with a controlled error.

## 6. Independent exact checks

The separate check_cycle_and_geometry.py imports none of the author's code. It sums every zero/positive-even/odd edge class with the exact allocation factor for cycle lengths 4–8 and rational \(t=1/7,2/5,7/8\). All 570 ordered kernel entries agree exactly with (RE1), including the repeated roots, and the row formula and bound hold exactly.

It constructs the actual lattice vertex sets and determines all edges by six-neighbor lookup. At \(R=81,100,256\), both the original support and the v2 every-third-site-leaf variant have the claimed vertex, edge, plane-contact, branch and collar counts. The output is check_cycle_and_geometry.json. These finite checks support the general proofs; they are not premises or occupation cutoffs.

## 7. Full v2 difference review: source boundary and dense comb

The complete 177-line source-audit-e539.md was directly read, SHA256 57b8a955650a22015bccebe245fa48d83e41847f3cfdf98bc82af558552ccb3b. Its claims of full peer/source review belong to its author. This reviewer additionally opened the exact LB and CC sources as follows:

- Unit 3.3.1 low-branching-support-budget.md, blob 8450dac03f86b39b0cc15fcb72c76109187a8665: definitions LB1–4, and §4 through the full proof and ordered passage of LB15–22. The complete spanning-tree counting proof and its numerical critical-temperature input were not freshly re-audited here.
- Unit 3.3.1 contact-count-entropy-reduction.md, blob 8379eadfc3330b215ed8f063ff2614a8b74eef64: §§1–4/C1–11, including the exact count subdensity, Jensen, the cutoff proof and the distinction from an actual Ising counterexample. Its subsequent full reflected theorem is not needed for EP and was not newly audited here.

These direct scopes confirm the specific uses in v2: LB counts degree at least three in the induced graph, chooses a fixed threshold strictly below \(1/12\), and gives asymptotically full probability to its complementary high-density class. CC only weakens the sufficient entropy premise after count projection; it does not establish that premise. EP's construction does not use the proof of LB's numerical threshold existence, only the stated threshold and the exact membership comparison.

For the comb set, put \(j_R=\lfloor(4R-1)/3\rfloor\). Each added vertex \((\pm3j,1,0)\) has exactly one neighbor in the set: its parent on the axis. Neighboring parents in this added family are three apart. The closest leaf is three away in the normal direction from the cycle, so there are no extra leaf-to-cycle edges. The upper cutoff ensures every parent is an internal stem vertex. The graph remains unicyclic and induced.

Its two axis tips have degree one; its new leaves have degree one; its \(2j_R\) attachment parents have degree three; the cycle/axis junction has degree four. All other degrees are two. Therefore

\[
 e=|S|=8R+2j_R+n_R,\qquad B(S)=2j_R+1,\qquad
 \frac{B(S)}{|S|-1}\longrightarrow\frac14.
\tag{RE7}
\]

This exceeds every threshold permitted by LB17 for sufficiently large \(R\). It proves membership in the remaining class, not typicality or a positive mass for this particular comb.

The two off-plane pieces are arbitrary rooted trees meeting the cycle only at its base. The bridge parity proof remains valid at every leaf and every axial source location. Defining \(U,V\) with their actual tree distances and summing all their original smooth coefficients gives (RE3) without any dropped leaf source. Hence EP20 retains the exact ratio \(n_R/R_{n_R}\).

At each depth in either tree there are at most two vertices, and the maximal depth is at most \(4R\). Thus its full weighted source sum is at most a fixed constant times \(r^{4R}\); the author's weaker \(r^{4R+1}\) simply changes a fixed constant. With \(m=8R+2j_R\), one has
\(A^m r^{8R}B^{n_R}\le B^{m+n_R}\).
The whole support still has \(4e\) crossing edges and internal partition function \(\cosh(\beta)^e(1+t^{n_R})\). This proves EP21–22 by precisely the same positive subseries, with no new normalizer or change in source law.

For the moment estimate use the valid weaker bound \(L\le C_LR^{-2}r^m/(n_RR_{n_R})\). Multiplying the actual atom bound by \(L^{q-1}\) gives

\[
 C_{q,L}R^{-2q-5/2}n_R^{1-q}
 [t^{2-q}(1-t^2)^4]^m
 [t(1-t^2)^4]^{n_R}.
\tag{RE8}
\]

This is exactly EP23. The plane contact and its \(R^{-55/224}\) horizon estimate are unchanged. The comb stays exponentially rare in the original law despite belonging to the high-density remainder, so it is fully consistent with LB21a and gives no contradiction to CC.

The exact diff introduces no other mathematical change. The original author's frozen v1 and v2 were not edited during this review. The accepted new scope is an unbounded recordwise port ratio at fixed coupling with full smooth macroscopic sources, including high-branch-density records whose contact is small at the specified horizon. The common allocation and cycle formulas retain their concurrent peer attribution. No full posterior comparison, average count-entropy bound, positive fourth amplitude, or original conformal-limit conclusion is certified.
