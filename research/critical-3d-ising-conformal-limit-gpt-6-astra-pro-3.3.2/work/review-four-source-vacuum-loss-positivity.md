# Complete reconstruction review of the four-source averaged-loss extension

Date: 2026-10-08 UTC. Reviewer: frontier_intake. Verdict: PASS for FS1--FS8 and the entire exact raw addendum identified below. No mathematical or wording correction is required. A later canonical text, if prepared, requires its own full reread and exact comparison.

## 1. Exact text, roles and reading scope

The addendum was obtained by read-only fetch of its actual immutable blob:

- Title: Four-source extension of averaged vacuum-loss positivity.
- Author: occupied_proof_review.
- Git blob: f6e9ae2f5f541756266f59288ce090820b2d0f86.
- 7,137 ASCII bytes / 106 LF.
- SHA-256: f33da36f9e1e1c378b29358a0cd7bcb665000d1fcf595e9b19b727a519558218.

I completely read all 106 LF, including FS1--FS8, all eleven displayed blocks, the source-loss conventions, missing-mark argument, numerical calibration and limitations. Byte count, LF count, SHA-256 and Git blob identity were independently recomputed.

I did not author this four-source argument, its P3-to-P4 clearing identity, coefficient absorption or 5/8 bound. I previously supplied a two-source weighted-Gamma calibration used in the background of TS and proposed the still-unproved quantitative Gamma-increment candidate. I also authored the older SM decomposition. Those input contributions are disclosed and are not relabeled as independent reviewing. The present record is an independent complete reconstruction of the new frozen FS deduction, with its already disclosed finite-input overlap.

The exact TS input is the full raw manuscript at blob 6bbff4ef5ffc0e92adb4eb940265a9377515e767, 18,368 bytes / 238 LF, SHA-256 731a726afdfe4bbab51d7b1568fe8d8a6e022a57dbd608ccd208ae09387a4c9f. I freshly read that entire text and completed a separate reconstruction review of TS1--TS16 before evaluating FS. Its role disclosure is retained here. The FS author is also the TS author; neither author's prior review of older material independently reviews these new contributions.

No future canonical edit, remote publication or report is certified by the present raw-text review.

## 2. Definitions and the three-source polynomial

All quantities have the finite free zero-field ferromagnetic meaning specified in TS2 and TS5. Gamma_z is the expectation of the squared original scalar variance loss when the complete z-root component of two independent original sourceless currents is removed. Every induced graph inherits the couplings and exactly the surviving source coefficients. Missing roots and covariance endpoints contribute zero. Psi is the source-weighted sum of these Gamma terms, and B averages its actual domain decrease with the original f_w weight.

For h=alpha delta_a+beta delta_b+gamma delta_c, TS13 writes each source-rooted Gamma as a polynomial with nonnegative coefficients in the source coefficients and three pair correlations, minus twice the squared product of the two other source coefficients times p_abc. Multiplication by the root coefficient gives the three negative terms
-2 alpha beta^2 gamma^2 p_abc,
-2 beta alpha^2 gamma^2 p_abc,
-2 gamma alpha^2 beta^2 p_abc.
Their sum is exactly
-2 alpha beta gamma(alpha beta+alpha gamma+beta gamma)p_abc.
This proves the coefficient c(h) in FS2, including when one coefficient is zero.

All terms remaining in P_H(h) have nonnegative coefficients because A_0, s and the other terms in TS13 have nonnegative polynomial coefficients. This is an algebraic fact on a fixed finite source; no Gamma domain monotonicity has been assumed.

If A retains all three marked locations, GKS compares every pair correlation in A to its value in H. This proves FS3 in that case. If a marked location is absent, set its source coefficient to zero before evaluating the polynomial. Add the absent marked vertex formally as an isolated zero-source spin if a three-label formula is desired. This changes no retained variance or weighted Gamma. Its pair correlations with all surviving distinct labels are zero. The remaining polynomial is at most P_H(h) by coefficient monotonicity and GKS, and its negative term is zero. The manuscript's convention p_abc(A)=0 gives exactly c(h)p_abc(A)=0 as well.

This handles deletion of one, two or all three marked locations, not merely deletion of the separately selected root. Source restriction and the zero endpoint convention are essential, and both are explicit in the manuscript.

## 3. The original complete-component clearing identity

For exactly four positive source locations, fix w and let the other three marks be T_w. Under one actual original double-vacuum draw, the event that T_w lies in one component is partitioned into two disjoint cases:

1. Its component contains w, which is exactly the event that all four marked locations belong to one component, of probability p_4.
2. Its component avoids C_w. Conditional on the complete C_w record, the untouched complement carries the original fresh independent sourceless pair. Its three-point connection probability is p_hat_w(H\setminus C_w).

If some but not all of the three marks have been deleted, the latter probability is zero. If all three belonged to C_w, the original event lies in the first case. Thus there is no missing overlap or source-removal term. Taking the true conditional expectation proves
E_w p_hat_w(H\setminus C_w)=p_hat_w(H)-p_4,
exactly FS4.

The argument relies on ordinary complete-current component factorization. It never inserts a new event into a two-point switching identity, assumes arbitrary double-current positive association, or replaces an unrevealed dependent configuration by an independent full-graph one.

Because w is always removed, f and h_w=f-f_w delta_w restrict identically to H\setminus C_w. Apply FS3 to that actual induced set, average, use FS4, and then FS2. The result is
E_w Psi_{H\setminus C_w}(f)
<=P_H(h_w)-c(h_w)[p_hat_w(H)-p_4]
=Psi_H(h_w)+c(h_w)p_4.
This verifies FS5 with its correct inequality direction and unchanged source coefficients.

## 4. Diagonal lower contribution and exact coefficient absorption

Insert FS5 into the definition of B. The fixed-graph source comparison TS7 applies without a support-size restriction and gives
B_f>=S-R p_4,
where S=sum_w f_w^2 Gamma_w^H(f) and R=sum_w f_w c(h_w).

For four positive coefficients, f_w times the product of the other three is e_4 for every w. Each pair product appears in exactly two of the sums over pairs avoiding w. Hence
R=2 e_4 sum_w sum_{i<j; i,j!=w} f_i f_j=4e_2e_4.
This checks the complete factor in FS6.

Let p_2=sum_w f_w^2. Cauchy gives (sum_w f_w)^2<=4p_2, and the left side is p_2+2e_2. Therefore e_2<=3p_2/2. Applying arithmetic-geometric mean to the four nonnegative numbers f_w^2 gives
e_4=(product_w f_w^2)^{1/2}<=(p_2/4)^2=p_2^2/16.
Combining these yields R<=3p_2^3/8. Arbitrarily unequal positive weights are allowed; equality cases of the elementary coefficient bounds are not needed.

The event p_4 is used only because these four marked vertices exhaust the complete support of f. On that event C_w contains every source vertex for each w, so the remaining variance is exactly zero. Each realized squared loss is then V_H(f)^2. Consequently
Gamma_w^H(f)>=V_H(f)^2 p_4,
and summing with f_w^2 gives
S>=p_2 V_H(f)^2 p_4.
Nonnegative off-diagonal correlations imply V_H(f)>=p_2. Thus S>=p_2^3 p_4, including the case p_4=0.

It follows in the required direction that
B_f>=S-Rp_4
>=S-(3/8)p_2^3p_4
>=(5/8)S.
The last inequality uses an upper bound on what is subtracted, furnished by p_2^3p_4<=S. It does not reverse the relation.

Finally every root-w variance loss is at least f_w^2 by the same nonnegative loss kernel used in TS6. Hence Gamma_w>=f_w^4 and S>=sum_w f_w^6>0. This proves FS1 for exactly four positive source locations. TS1 supplies the stronger factor one for support size at most three, so the claimed at-most-four theorem is complete.

The proof is valid for arbitrary finite ambient graphs with finite nonnegative couplings, including disconnected interaction graphs and zero couplings. It uses no inverse correlation, no positive lower value of p_4, and no conditional division by p_4. No optimality of the constant 5/8 is claimed.

## 5. Independent exact verification of the stated finite calibrations

The raw manuscript identifies the uniform-source diamond explicitly and refers to three previously fixed four-vertex calibrations. I requested the exact identities of the other two from the author instead of assuming which fixtures were meant. The author supplied:

- Diamond edges ab,ac,cb,ad,db, each tangent 1/2, f=(10,10,1,1).
- Four-cycle edges ab,bc,cd,da, each tangent 1/2, f=(1,2,3,4).

I independently implemented a separate exact rational verifier, without reusing the author's SM-driver extension. For each of the 16 induced domains it enumerates all finite spin configurations with integer edge weight 2+sigma_u sigma_v, giving 81 spin configurations per fixture over the whole domain family. It separately enumerates each original vacuum current's even parity subgraphs and all unforced even-union edge supports. Conditional even/even occupancy is exactly 1/4. This analytically sums the unbounded current counts; there is no count cutoff or floating approximation.

All normalized current probability sums equal one. Direct squared-loss averaging determines every Gamma in each induced domain and hence every Psi. B is then computed from its defining expectation over the actual full-graph root components and the already calculated remainder Psi values, not from the claimed FS inequality. The program also directly computes S and p_4 and checks every inequality in FS6--FS8.

The complete values match the author's declarations:

| Fixture | Full current cases / all induced-domain cases | B | S | p_4 | R |
| --- | --- | --- | --- | --- | --- |
| Diamond, f=(1,1,1,1) | 68 / 114 | 1038855/686 | 277275/686 | 29/98 | 24 |
| Diamond, f=(10,10,1,1) | 68 / 114 | 21817822056/343 | 9776861034/343 | 29/98 | 56400 |
| Four-cycle, f=(1,2,3,4) | 19 / 50 | 1086021722/4913 | 386924370/4913 | 46/289 | 3360 |

For example, the uniform diamond gives S-Rp_4=272403/686, while (5/8)S=1386375/5488. The program verifies B>=S-Rp_4 and S>=p_2 V^2p_4>=p_2^3p_4 in all three cases, and independently checks B>=(5/8)S.

These finite checks corroborate the stated calibration only. They do not prove the general theorem, establish domain monotonicity, supply a negative example or estimate a critical scaling limit. The analytic argument in Sections 2--4 is the proof.

The complete reviewer code and output are frozen separately:

- Code: 3,933 bytes / 72 LF; SHA-256 d2fcf542dd80391b73480c63e98fe865d98ef1f8a483cba2ec1d8170243c29f9; expected Git blob e8270f586b290733e83a99758b7dc2bad718a258.
- Output: 1,889 bytes / 92 LF; SHA-256 f39321f2fb5269dddf75259c301f6f19f49ce3a71583ae57d13b169a77662cdb; expected Git blob a78db6a70e9afe40f2f2c71f9c1a24c78252d36a.

These identify the exact complete executed strings; they do not assert that the separate reviewer artifacts have already been stored remotely. Only the three reported fixtures were checked, with no broader exploratory search.

## 6. Source, scope and preservation boundaries

The sole additional mathematical input beyond the original finite law and GKS is the freshly reconstructed TS manuscript identified in Section 1. In particular FS uses TS7, TS13 and the exact fresh complement law already reconstructed there. Its P3-to-P4 identity is proved in the addendum itself and independently checked above. The primary papers behind historical finite-current facts are not represented as freshly reaudited here. No clock comparison, general fourth-cumulant coupling monotonicity, stochastic domination of current components, conformal assumption or unproved quantitative increment is a premise.

The support-size condition is indispensable to the written absorption step: on p_4 the component contains the entire source only when those four marked vertices exhaust that support. For a larger source, remaining coefficients can contribute nonzero remainder variance, so FS8 cannot be copied unchanged. The author states this limitation correctly and does not extend the theorem to a smooth compact critical profile whose support grows with R.

The conclusion gives an actual averaged B sign, with the original vacuum law throughout. It does not assert positivity for each common-partition integrand or for individual Gamma domain differences. Physical marks in a separate four-source collision sampling experiment may repeat; the theorem's support size refers to deterministic positive coefficient locations and is not the number of distinct marks in one random tuple.

From FS1, a negative finite B example would require at least five positive source locations. This is a necessary condition only, not existence of such an example. The original critical B negative-part budget, native energy lower bound, positive Binder amplitude and non-Gaussian conformal-limit problem remain open.

All FS1--FS8 mathematics and all raw text scope statements pass. No change is requested. Any later navigation, author-role or preservation-history edits must be separately bound to the final canonical text. This reviewer has performed no remote write, repository-file modification or Forum action; all previously frozen author manuscripts remain unchanged.

## 7. Complete canonical reread and exact final binding

This section completes the canonical verification that was pending in the exact frozen raw review above. The preceding raw review remains 13,357 ASCII bytes / 130 LF, SHA-256 92758b43416d907f44b294294ae5f09a2f20be6fa6a8f66338b9fdfb594c862c, expected Git blob 59557004ec842a734c3a7620d93e1419ae720954. Its earlier preservation and pending-canonical statements are retained as history, not silently rewritten. This continuation is the same reviewer's final binding, not an additional independent review.

I fetched and completely reread the actual canonical addendum through all 106 LF, including every missing-source case, the complete-component clearing proof, all coefficient and absorption steps, numerical calibration and limitations. Its exact identity is:

- Intended unit path: work/four-source-vacuum-loss-positivity.md.
- Actual canonical Git blob: 29edcb721dd56c7cc49b24813e23b0ddffeda91b.
- 7,763 ASCII bytes / 106 LF.
- SHA-256: c55904c3001f62c43d2d084a5c2b56a57cfedde247a7fd178bc0a29fddaeeb4a.

The exact separately fetched binding record is actual Git blob f94c1c993e70a01184d47faa47f5317cbb118acb, 2,927 ASCII bytes / 35 LF, SHA-256 4886b8bc1430ae482e4e8a21195ec0ea02448bfd6026523e530a9ffd6ed0b640. I independently recomputed the raw, canonical and binding byte/LF counts, SHA-256 digests and Git blob identities, with exact agreement.

I verified the record's two listed replacements against the actual full strings. Each raw paragraph occurs once. Applying both forward gives the entire actual canonical text exactly; applying their inverses in reverse order reconstructs all 7,137 raw bytes. Independently extracted displayed mathematics gives eleven equal blocks in the same order, and all eight FS tags agree exactly. The raw proof and every calibration number therefore remain byte-identical.

The first replacement updates the opening role and navigation paragraph to identify batch 36, the separate TS manuscript, this review, the coordinating investigator's preparation checks and the source index. The second replaces the draft-stage final paragraph by the precise preservation history and links to review/check records. Both concern provenance and navigation. Neither changes an assumption, proof step, conclusion or limitation.

I also completely reread and bound the actual TS canonical input at a973466be5c1a5f9b630e32ee61c5f008e05a079, 18,965 bytes / 238 LF, SHA-256 e3b97a3b419d9466b9216f5ca6377661d22bb52a264c2c45525facc7783f1a77, in the separate TS review. Its three editorial changes leave all 22 displayed blocks and 16 numbered tags unchanged. In particular TS7, TS13, the source-restriction conventions and the exact complement law used here retain exactly the mathematics already reconstructed above. This is an actual verified canonical input, not an assumed forthcoming version.

The final FS manuscript correctly states that the four marked vertices must exhaust the deterministic positive source support in the absorption step. Its physical marks may repeat in a different collision sampling experiment; that fact does not enlarge this finite support-size theorem. The factor 5/8, all zero-correlation and p_4=0 cases, and the necessary five-source condition for a hypothetical negative B remain as reviewed. No general domain monotonicity, critical growing-support estimate or native prediction lower bound has been added.

My earlier two-source calibration, quantitative increment proposal and authorship of SM remain disclosed. I did not contribute the FS P3-to-P4 clearing or its coefficient absorption. The complete separate exact calibration program and output in Section 5 remain frozen and unchanged; their finite purpose and scope are not promoted by canonical navigation links. No additional numerical test was needed for unchanged mathematics.

Final verdict: PASS for the entire actual canonical addendum, FS1--FS8 and its stated scope. No mathematical, wording or preservation-history correction is required. The general B negative-part budget and the original critical non-Gaussian conformal-limit problem remain open.

At this final-review freeze, all my remote actions for this review were read-only. I made no repository-file, tree, commit, reference or Forum modification. The coordinating investigator had already created the actual canonical and binding blobs. Any subsequent separately authorized storage of the final review or independent check strings is an artifact-preservation step to be recorded by its actual result; it is not assumed to have happened in this text.
