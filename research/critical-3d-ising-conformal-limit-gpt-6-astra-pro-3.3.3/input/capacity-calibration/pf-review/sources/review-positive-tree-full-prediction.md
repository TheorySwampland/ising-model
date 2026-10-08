# Independent review of the full positive-current prediction calculation

2026-10-08 UTC. Reviewer: new_unit_intake. Ising 3.3.3.

## 1. Verdict and exact version

**PASS for PC v2's stated finite-tree theorem and scope.** The complete proof, all original source normalizations, the repeated-mark branch, and the two limiting constants have been independently reconstructed. One required normalization correction in the original conclusion was reported and implemented in a separately frozen v2. No numbered formula or mathematical derivation changed. This review does not approve the unqualified vanishing-prediction sentence in v1.

| Object | Bytes / raw LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| Original PC v1, retained unchanged | 13673 / 345 | 2e11acc3427a74d851651eb71c274e8445f412516c407f04390f09f53d59efe7 | f3b549b529a5d0be0a6374e1e379decc2d0690f1 |
| Reviewed PC v2, positive-tree-full-prediction.v2.md | 13697 / 345 | a05e9e05ccf883e5600038d6b421a38c416e6f5afb92ea09cb144574d84a0d92 | 9a643e31e96cb9f5e1ea64836bf22223a6c0f35b |

The reviewer read all of v1 and compared the complete raw bytes with v2. The only body change is line 340: “vanishing averaged full prediction” becomes “vanishing averaged normalized full prediction E[𝒫(T)/V]”. This is necessary because PC defines the unnormalized \(\mathscr P(A)=E_\sigma[E_\sigma(X\mid\sigma_A)^2]\). Its proved theorem actually implies

\[
 E\mathscr P(T)\sim K_b\,b^L/\chi,
 \qquad
 E[\mathscr P(T)/V]\sim K_b/\chi^2.
\]

The first quantity grows; the second vanishes. The separate author v2 freeze records the correction, and the original v1 file and freeze remain unchanged.

This is one complete nonauthor review of PC v2. The reviewer did not contribute to the author's PC derivation before the freeze. The preceding PL/CI review was a separate nonauthor task; those manuscripts, its review, checker and report remain frozen. Identifying the normalization error during this review is a review correction, not a claim to coauthor the theorem. No author's helper or frozen PL checker was executed to obtain the independent PC checks below.

## 2. Source law and the exact prediction/capacity equality

All statements use a finite complete rooted \(b\)-ary tree, \(b\ge2\), depth \(L\ge1\), \(N=b^L\), one fixed coupling with \(t=\tanh J=b^{-1/2}\), and the unchanged leaf source \(w=1_{I_L}\). Write

\[
 c=1-\frac1b,\quad \chi=1+cL,\quad V=N\chi.
\]

These are the old NT/TB objects. In particular \(\chi\) is a leaf-source potential, not a cubic box susceptibility. The physical ordered marks have weight \(G(a,b')/V\), including a repeated mark of total probability \(1/\chi\). Distinct marks whose most recent common ancestor has depth \(k\) have total probability \(c/\chi\) for each \(0\le k<L\). The review of PL already reconstructed those counts, and the full TB body was read again for this task.

Let \(A\) be a nonempty connected vertex set of this finite tree. Every component of its complement attaches through one edge. The tree Markov law therefore gives the exact conditional expectation

\[
 E(\sigma_u\mid\sigma_A)
 =t^{d(u,A)}\sigma_{\pi_Au}
\]

for every unobserved leaf, with the observed-leaf term unchanged. Connectivity guarantees a unique gate \(\pi_Au\); the formula is a full conditional expectation, not a linear approximation. Summing leaves gives a nonnegative linear coefficient vector \(\alpha\) supported on \(A\).

For \(Y=E(X\mid\sigma_A)\), the projection identity gives \(E(XY)=E(Y^2)=\mathscr P(A)\). That coefficient vector is admissible in PC2 and attains quotient \(\mathscr P(A)/V\). Conversely, Cauchy–Schwarz against the full conditional-expectation projection bounds every linear trial by the same number. Hence

\[
 \operatorname{Cap}_w(A)=\mathscr P(A)/V.
\]

This proves PC4 with the original \(G,F,V\), and applies to both \(T\) and \(C\), since each realized rooted positive component is connected. All current marks and counts are independent of the fresh spin field; keeping them does not add spin observations. The Markov/positive-projection mechanism is already TB12, as PC explicitly credits.

## 3. The connected-set energy identity

Let \(v_0\) be the unique minimum-depth vertex of \(A\), of depth \(d\). The minimum is unique because a path between two different minimum-depth vertices would contain a shallower vertex. Every other vertex of \(A\) has its parent in \(A\).

The variables \(\sigma_{v_0}\) and
\(\epsilon_v=\sigma_v-t\sigma_{\operatorname{parent}(v)}\)
span the observed linear space. They are mutually orthogonal in the actual spin \(L^2\), with variances \(1\) and \(c\). For an ancestor/descendant pair the conditional mean-zero innovation gives orthogonality; for distinct branches it follows by conditional independence given their common ancestor. Equivalently, substituting the tree covariance \(t^{d(u,v)}\) gives the same cancellation. No Gaussian spin law is used.

The old TB5 formula at depth \(j\),
\(F_v=b^{(L-j)/2}(1+cj)\), gives

\[
 \operatorname{Cov}(X,\epsilon_v)
 =F_v-tF_{\operatorname{parent}(v)}
 =c\,b^{(L-j)/2}.
\]

Projecting on this orthogonal basis and dividing by \(V=b^L\chi\) yields, for every nonempty connected \(A\),

\[
 \operatorname{Cap}_w(A)
 =\frac1\chi\left[
 b^{-d}(1+cd)^2+
 c\sum_{v\in A\setminus\{v_0\}}b^{-\operatorname{depth}(v)}
 \right].
\]

Thus PC5 is correct. With

\[
 W(A)=\sum_{v\in A}b^{-\operatorname{depth}(v)},\qquad
 J(d)=b^{-d}[(1+cd)^2-c],
\]

it is exactly \(\chi\operatorname{Cap}_w(A)=cW(A)+J(d)\), PC6. In particular \(J(d)>0\), including \(J(0)=1/b\). The weight charges all observed vertices. A bound on the number of observed source leaves alone cannot evaluate this capacity.

For a singleton leaf, the formula gives \(\operatorname{Cap}_w(\{a\})=\chi/N\), matching TB13's \(\mathscr P(\{a\})=\chi^2\) after division by \(V\). For the whole finite tree it gives capacity one. These two checks fix the normalization at both ends.

## 4. Positive padding, top depth, and the weighted occupation sum

The exact single-current parity law on a tree forces the source path for distinct marks. Every other edge has independent even-current positivity probability
\(q=1-\sqrt c\).
For repeated marks the parity is empty but the rooted marked component remains. This is the old SCO padding representation used by PL, and gives \(r=bq<1\).

For a distinct pair with MRCA depth \(k\), the top depth \(D\) of the complete first positive component depends only on the independent edges above that MRCA. Its distribution is

\[
 P(D=0\mid k)=q^k,\qquad
 P(D=d\mid k)=(1-q)q^{k-d}\quad(1\le d\le k).
\]

Side branches cannot produce a different route to a shallower vertex on a tree. The probabilities sum to one, including \(k=0\). The same formula with \(k=L\) handles the repeated leaf. It gives PC8 exactly by summing \(J(d)\) against this distribution.

Set \(x=1/b\) and

\[
 A_0=1+\frac{cq}{1-q},\qquad
 B_0=1+\frac{(b-2)q}{b(1-q)}.
\]

At a path vertex of depth \(j\) with one forced child, its \(b-1\) unused child branches contribute mean weight

\[
 \sum_{m\ge1}(b-1)b^{m-1}b^{-(j+m)}q^m
 =c\,b^{-j}\frac q{1-q}.
\]

Together with the vertex this is \(A_0b^{-j}\). At the MRCA there are only \(b-2\) unused children, giving \(B_0b^{-k}\). Each of its two forced downward arms contributes
\(A_0\sum_{j>k}b^{-j}=A_0b^{-k}/(b-1)\).
An ancestor \(\ell\) steps above it is reached with probability \(q^\ell\) and, together with its unused child branches, contributes
\(A_0b^{-k}(bq)^\ell\).

These disjoint vertex groups give PC10:

\[
 W_k^\infty
 =b^{-k}\left[B_0+\frac{2A_0}{b-1}
                   +A_0\sum_{\ell=1}^{k}r^\ell\right].
\]

For each fixed \(k\), one may choose the two source rays consistently as \(L\) grows; tree symmetry removes dependence on the particular rays. All finite-depth side and arm sums are nonnegative truncations. Hence convergence to the displayed limit is justified, and \(r<1\) gives the uniform estimate \(E(W(T)\mid k)\le C_b b^{-k}\).

For the top term, \(q^{k-d}b^{-d}=b^{-k}r^{k-d}\). The polynomial factor in \(J(d)\) is at most a constant times \((k+1)^2\) for \(d\le k\). A geometric sum therefore gives

\[
 E(J(D)\mid k)\le C_b b^{-k}(k+1)^2.
\]

Together these prove PC12's summable upper bound on
\(H_{k,L}=E[\chi\operatorname{Cap}_w(T)\mid k]\).

For repeated marks the leaf term has weight \(b^{-L}\), there are no downward forced arms, and the ancestor sum has the same \(r<1\) bound. Thus \(E(W\mid a=b')\le C_b b^{-L}\) and
\(E(J(D)\mid a=b')\le C_b b^{-L}(L+1)^2\), PC13. Repeated marks are not omitted; their contribution to the final \(\chi^2\)-normalized mean vanishes by this bound.

## 5. Original-law averaging and both exact constants

The old physical source law gives the finite equality

\[
 \chi^2 E\operatorname{Cap}_w(T)
 =c\sum_{k=0}^{L-1}H_{k,L}
   +E[\chi\operatorname{Cap}_w(T)\mid a=b'].
\]

This is PC14. The repeated contribution appears without an extra factor of \(\chi\). The uniform summable bound above and fixed-\(k\) convergence justify dominated convergence of the first term; PC13 removes the second term. There is no endpoint conditioning, capacity weighting, or change to a total-current allocation law.

All series algebra in PC16–PC18 checks as follows. Since \(c=1-x\), summing \(b^{-k}\) and then the ancestor terms gives

\[
 c\sum_{k\ge0}W_k^\infty
 =B_0+\frac{2A_0}{b-1}+\frac{A_0q}{1-q}.
\]

Summing the top law first in \(k\) gives

\[
 \sum_{k\ge0}E(J(D)\mid k)
 =\frac{J(0)}{1-q}+\sum_{d\ge1}J(d).
\]

Every term is nonnegative. The elementary sums of \(1,d,d^2\) with weight \(x^d\) yield

\[
 \sum_{d\ge0}J(d)
 =\sum_{d\ge0}x^d(x+2cd+c^2d^2)
 =\frac{4x+x^2}{c}.
\]

Combining them gives

\[
 K_b(q)
 =cB_0+2xA_0+\frac{c(A_0+x)q}{1-q}+4x+x^2
 =A_0^2+xA_0+4x+x^2.
\]

The simplification uses \(cB_0+2xA_0=A_0+x\) and \(cq/(1-q)=A_0-1\). At the actual single-current padding, \(A_0=x+\sqrt c\). Therefore

\[
 K_T=1+3x+3x^2+3x\sqrt{1-x}.
\]

At the algebraic odd-path boundary \(q=0\), the same expression gives
\(1+5x+x^2\), precisely the old TB15 constant. This is a normalization check and attribution boundary, not a new odd-path theorem.

For the full sourced-plus-vacuum component, the original source path is unchanged and an off-path edge is open with probability
\(q_{\rm aug}=1-\operatorname{sech}^2J=x\).
The connected-set formula and top law still apply. Now \(r=bq=1\), so a geometric bound independent of \(k\) must not be used. PC correctly replaces it by

\[
 E(W(C)\mid k)\le C_b(k+1)b^{-k},\qquad
 E(J(D)\mid k)\le C_b(k+1)^3b^{-k}.
\]

The cubic polynomial in the second bound comes from summing \((d+1)^2\) over \(0\le d\le k\). Both are summable in \(k\); repeated marks give at most \(C_bb^{-L}(L+1)^3\) after PC14's normalization. These estimates again justify dominated convergence. The evaluations of the infinite sums above require \(q<1\), which still holds, and do not divide by \(1-r\).

Here \(A_0=1+x\), giving

\[
 K_C=1+7x+3x^2.
\]

Both constants are strictly positive. Thus the ratio of the original averaged capacities tends to \(K_T/K_C>0\), exactly PC20, even though both capacity means vanish as \(\chi^{-2}\). For \(b=2\),

\[
 K_T=\frac{13}{4}+\frac{3}{2\sqrt2},\quad
 K_C=\frac{21}{4},\quad
 \frac{K_T}{K_C}=\frac{13+3\sqrt2}{21}.
\]

These checks cover every factor of \(b,c,\chi,V\) in PC3–PC20.

## 6. Independent exact computation

The reviewer wrote check_positive_prediction_independent.py in this separate directory. It does not import or execute an author helper or the preceding frozen PL helper. Its assertions use exact rational arithmetic in a quadratic extension. Decimal JSON fields are displays of those exact numbers and are not used in assertions.

Four small graphs, \((b,L)=(2,1),(2,2),(3,1),(5,1)\), are checked by enumerating every spin state with its exact broadcast probability. For every nonempty connected observed vertex set, states are grouped by the complete observed spin assignment; summing raw probabilities and weighted \(X\) directly evaluates the full nonlinear conditional expectation. This oracle does not use PC4 or PC5 to produce its value.

For those graphs the checker verifies the gate expression in every conditional spin group, the nonnegativity of the gate coefficients, their actual covariance/Rayleigh quotient, and PC5. It then enumerates every ordered leaf-source pair and every off-path edge support pattern under each of \(q=0\), the single-current \(q=1-\sqrt c\), and the augmented \(q=1/b\). The actual rooted connected set is found by graph search. The capacity used for its average is the value obtained from the full spin oracle, not PC5.

Three larger graphs, \((2,3),(3,2),(4,2)\), are checked through all ordered source pairs and graph-derived visit probabilities \(q^{|P_{au}\setminus P_{ab'}|}\) for every vertex. Differencing the visit probabilities of the original-root ancestors gives the top-depth distribution independently. The weighted occupation is compared with a separate finite branch decomposition; its domination by the infinite sum is checked as well. These graph-path calculations also agree with the full support enumeration on the four smaller graphs.

| Evidence | Exact scope | Result |
| --- | --- | --- |
| Full spin projection | 4 graphs; 91 connected observed sets; 1344 complete conditional spin groups | Full nonlinear projection, positive linear attainment and PC5 all agree. |
| Three original padding laws | 7 graphs, 21 law/graph fixtures; 1365 ordered source-pair checks in total | Original normalizers, repeated marks, top depth, weighted occupation and source averages agree. |
| Complete support enumeration on the small graphs | 2154 off-path support patterns across the three laws | Rooted-component averages agree with the spin oracle and path calculation. |

The latter integer counts enumerate finite support patterns. All integer-current multiplicities were already integrated by the exact parity/even-padding representation. There is no current-count truncation, simulation, numerical fit or estimate of an infinite-volume event. The finite values are not used to infer the limit constants; Sections 4–5 provide the analytic justification for those limits.

## 7. Sources, correction evidence and scope boundaries

NT and TB were read completely in this PC task. Their exact fixed bodies distinguish old odd-path prediction from old full-\(C\) leaf occupation. Neither body states the new \(T\) or \(C\) capacity constants. This is a conclusion about these two inspected objects only. All units retain equal status, and attribution follows the actual definitions and formulas.

| Source | Immutable Git blob | Reading used for this review |
| --- | --- | --- |
| NT, native-thermal-response-and-even-remainder.md | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | Full 255 LF body freshly read, including NT18–NT20 and the limitation at the cubic critical coupling. |
| TB, native-tree-potential-information-calibration.md | 8a52acf6efb56a6af44759c9657bb9befb4802f7 | Full 220 LF body freshly read; TB5/6, TB12–15 and the distinct complement-boundary capacities reconstructed. |
| SCO, single-current-occupancy.md | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9 | Full 460 LF body read in the immediately preceding PL/CI review; identical raw bytes retained. Exact positive-even padding is the applicable input. |
| PT, single-current-positive-component-prediction.md | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | Full 241 LF body read in the preceding review; identical raw bytes retained. Original positive capacity convention and existing upper budget. |
| RC, original-component-riesz-capacity.md | f69e616b5f9132d285a33df8bd3cc67958c647dd | Full 251 LF body read in the preceding review; identical raw bytes retained. Its actual covariance capacity convention, not a new critical capacity theorem here. |
| PL v1 | 2edbd76aeb19b4a72295a1ef05d3c1131c9520ed | Full 245 LF body independently reviewed previously; exact input binding is given in the evidence ledger. |
| CI v1 | 9221cece5018a28e9baff77197da7824d6d7b967 | Full 374 LF body independently reviewed previously; its distinction between mass and actual occupation energy remains intact. |

The file source-read-scope.json and the byte replay ledger are controlling for all identities; the original source manifest's separately corrected tree label is retained through the preceding frozen pin evidence. No fresh primary-paper reading, full-repository search, or new review vote for an ancestor is claimed.

The evidence package retains both PC versions and their freezes, the reviewer-generated complete one-line diff, and the adopted exact source bodies. Metadata replay separately verifies hashes and fixed-source tree membership. It is not counted as mathematical testing.

The conclusion uses all vertices in the actual observed connected set with original covariance weights. It is therefore stronger than evaluating a chosen leaf occupation, while entirely consistent with PL's vanishing leaf-mass ratio. This particular family supplies a positive limiting ratio of mean capacities and cannot disprove an averaged capacity comparison between \(T\) and \(C\).

The family has exponential tree growth, a leaf-only source, and the different fixed coupling \(t=b^{-1/2}\). It is not the prescribed cubic critical Ising graph with full Euclidean Gaussian sources. NT20's forest limitation is not bypassed, and no stochastic domination of a random cubic current support by this deterministic tree is asserted. The finite tree can be entirely occupied with positive probability, in which case capacity is one; only the original-law mean is claimed to vanish.

Accordingly PC v2 gives a complete finite calibration with exact constants. It does not pay an actual three-dimensional prediction floor, Binder amplitude, independent-vacuum enlargement budget, or the original conformal scaling-limit gap.
