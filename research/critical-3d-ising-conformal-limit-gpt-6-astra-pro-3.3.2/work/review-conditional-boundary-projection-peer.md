# Independent peer review of conditional boundary-projection continuity

2026-10-07 UTC. Unit Ising 3.3.2, research batch 25. Non-author peer review of [conditional-boundary-projection-continuity](conditional-boundary-projection-continuity.md). The complete final manuscript, including CP1–CP17, its source scope and its publication paragraph, was read. Every displayed derivation was independently reconstructed. The final proof passes at its stated conditional scope after the decoder-class repair documented below.

The reviewed final main file has **17,943 bytes**, SHA-256 **6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b**, Git blob **6502f046c222f34dda3718408c8605705b318bc5**. Its byte identity was recomputed locally. A direct comparison of sections 2–7 with the 16,818-byte scratch proof, SHA-256 881378902b18d8b03a3a766e4c6985e0bf4825909053d09fc94837dc886966b9, confirms exactly one mathematical-text change: the explicit bounded-continuous decoder class before CP7. The other paragraphs and formulas in those sections are unchanged. The revised title, source-locating prose and publication paragraph were also read.

This review does not establish CP14 or CP17 for the actual critical Ising boundary. It establishes the correctness of the criterion, its conditional implications, and the actual weak-score consequence of the cited posterior bound.

## 1. Independent source reading and its boundary

Both direct 3.3.3 sources were independently read in their complete published form, including adoption paragraphs, and all BL1–BL16 and PS1–PS15 deductions were reconstructed. Their complete UTF-8 identities match the final main file's source table at snapshot 047b2744f581ba861fe41424c559588792a20d72:

| Source | Bytes / lines | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| bounded-lipschitz-posterior-pruning.md | 14,411 / 207 | 2be60ad1f5bf5edbfd6737e88580278b368d453928e02a6bcf51adb588631305 | 62bc3cac670f491badd8eb0ee1c277a9f7852b0b |
| spectral-posterior-corollary.md | 10,673 / 141 | 131b217d0bd79b3b5180092f986765dfcfb1dad0fcc275be15a7de8493f63ed7 | 29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2 |

The shorter hashes in their adoption paragraphs identify explicitly distinguished earlier author objects. They do not conflict with the full published identities above. Historical review labels were not used instead of the independent derivations.

BL's ordered finite coupling remains valid after mixed common pins. It first couples the underlying spins in ferromagnetic order and then applies absolute source coefficients. Combined with the inherited normalized pin bound, this proves the nonlinear target's half-jump envelope. Its martingale deletion estimate, rank-one covariance budget and finite-net passage to the random posterior-law metric have the stated directions. In particular, the net is fixed before the random supremum and before the scale limit. The retained indicators need not be independent.

BL's polynomial statement concerns the posterior of a fixed polynomial target. Its bounded-Lipschitz truncation and positive-envelope higher moments do not identify the observation posterior with a bounded-degree spin polynomial.

For PS, the exact normal equation gives EXT_u=ET_u²=q. The complete deterministic, maskwise-linear and full-posterior classes satisfy q≤Q≤P≤S. Covariance Cauchy–Schwarz gives S≤κV, while A≤(1+κ)I gives q≥S/(1+κ). The two PS8 error bounds follow separately:
\[
P-q\le\kappa q,\qquad
P-q\le\frac{\kappa}{1+\kappa}S
     \le\frac{\kappa^2}{1+\kappa}V.
\]
No reversed bound on κq is required. Its critical norm comparison at an absolute test vector is legitimate without an entrywise-to-Loewner inference. The signed extension retains the absolute coefficient variance envelope.

The normalized pin input, CR and the SL/SO identities remain inherited from their previously audited chains. This review does not claim a new complete reading of the primary DSS proof or every historical source. The present full-reading claims concern the two exact BL/PS files, the initial CP draft and the complete final CP manuscript.

## 2. CP1–CP7: the exact posterior-energy criterion

Let m_n and m be as in CP1 and put M=||f||_infinity. Then |m_n|,|m|≤M. All energies are finite even though the probability spaces may vary with n.

For any fixed h in C_b, conditional expectation and Z_n-measurability give the exact square expansion
\[
E|m_n-h(Z_n)|^2
=E m_n^2-2E[f(A_n)h(Z_n)]+E h(Z_n)^2.
\]
The two terms involving bounded continuous functions pass by joint weak convergence. Bounded continuous functions are dense in L² of a Borel probability on a Polish space; clipped approximants suffice here. Taking the variational supremum therefore gives CP3, including its lower-semicontinuity direction.

Write a_* = limsup_n E m_n². For every such h the limiting expression is exactly
\[
\limsup_n E|m_n-h(Z_n)|^2
=a_*-e+\|h-m\|_{L^2(\operatorname{Law}Z)}^2.
\]
This proves CP5 and the necessity and sufficiency of CP6 for its declared approximation property. No interchange of a varying decoder with the weak limit is made.

The initial draft's sentence before CP7 said “for any h_j converging to m in L²(Law Z)” without explicitly retaining the bounded-continuous class. That unrestricted statement is false. For a concrete check, take deterministic Z_n=1/n→Z=0, f≡0 and hence m_n=m=0. Let every h_j be the measurable indicator of the complement of {0}. Then
\[
\|h_j-m\|_{L^2(\operatorname{Law}Z)}=0,\qquad
E|m_n-h_j(Z_n)|^2=1.
\]
CP6 holds but the unrestricted CP7 does not.

The final text repairs exactly this point by requiring h_j∈C_b and clipping to [−M,M]. For each fixed j the square-expansion limit is then valid, and the L² approximation of m gives CP7. Clipping is permitted by the density argument and cannot increase the L² distance to m. This is a necessary scope precision in the decoder statement, not a change to CP5 or to the energy criterion.

CP6 is correctly described as sufficient for the later conditional-independence passage, rather than necessary for conditional independence itself. Extra information about A that has no relation to D can disappear without preventing A and D from being conditionally independent given the declared limit.

## 3. CP8: why one side is enough

Fix f in the stated bounded continuous multiplicative class and bounded continuous g,h on the D and Z spaces. Finite conditional independence and Z_n-measurability imply
\[
E[f(A_n)g(D_n)h(Z_n)]
=E[m_n g(D_n)h(Z_n)].
\]
This follows by conditioning on F_n; it does not require g(D_n) itself to be F_n-measurable.

Replacing m_n by the repaired fixed decoder h_j(Z_n) costs at most
\[
\|g\|_\infty\|h\|_\infty
 \big(E|m_n-h_j(Z_n)|^2\big)^{1/2}.
\]
At a fixed j the replacement is a bounded continuous function of the joint coordinates, so weak convergence applies. CP7 then removes its error. Letting j increase gives
\[
E[f(A)g(D)h(Z)]
=E[E(f(A)\mid Z)\,g(D)h(Z)].
\]
The class of f for which this identity holds is stable under the bounded monotone-class extension, using linearity and bounded convergence for conditional expectation. The stated multiplicative class generates the Borel sigma-field of A. The continuous tests in D and Z can likewise be extended on their Polish spaces. Thus the identity is exactly the required conditional-independence criterion.

No approximation of the D-side conditional projection is hidden in this proof. The one-sided formulation CP8 is valid.

## 4. CP9–CP11: pruning transports, but does not prove, the criterion

For nested sigma-fields the three successive differences of conditional projections are orthogonal in L². This gives CP10 exactly, without a convergence assumption. Applying the identity to nested sparse records also gives
\[
E(P_{\mathcal B_n}U)^2-E(P_{\mathcal T_n}U)^2
=\|P_{\mathcal B_n}U-P_{\mathcal T_n}U\|_2^2.
\]
BL bounds this particular term by the original mask's deletion probability budget and the stated absolute source envelope. It follows that the two posterior energies have the same limit-upper behavior whenever that budget tends to zero.

The equivalence of CP6 for the original and retained sparse record presupposes the common declared coordinates and their stated joint convergence. Within that construction it follows directly. For BL's fixed compact declared target, bounded continuous test functions can be uniformly approximated by Lipschitz functions. This extends the transfer beyond one chosen Lipschitz test.

BL's discrepancy tending to zero also forces the two coordinates of any joint limiting posterior-measure pair to agree. This uses continuity of the fixed compact weak metric. Agreement does not imply that their common random posterior is measurable with respect to the limiting boundary coordinate Z.

The two other terms in CP10 remain outside BL's conclusion. Independent mask variables may be added to the complete separating-boundary sigma-field without changing its spin posterior or spoiling finite domain Markov independence. That construction makes the record inclusions legitimate; it does not identify the sparse record with the complete boundary. The text correctly retains both full-boundary recovery and retained-record sufficiency as separate missing estimates.

## 5. CP12: fixed Gaussian smoothing supplies genuine continuity

At fixed finite k and ε>0, define p_n,a_n by the density convolution in the main text. For each y, bounded continuity of the integrands and joint weak convergence give pointwise convergence. The Gaussian kernel and its first derivatives are uniformly bounded over all translations, so both families are equicontinuous on each compact y set. A finite-net argument upgrades pointwise convergence to local uniform convergence.

The limiting p is positive at every y: a strictly positive Gaussian density is integrated against a probability measure. On each compact set it has a positive lower bound. Thus the energy integrands a_n²/p_n converge locally uniformly after increasing n. Globally,
\[
|a_n|\le Mp_n,\qquad
a_n^2/p_n\le M^2p_n.
\]
The laws of Z_n^{(k)}+εη are tight by weak convergence and fixed Gaussian convolution. Their tails therefore control the omitted energy uniformly. This proves CP12 with the denominator kept throughout.

In particular, the argument does not assume a positive lower bound for p_n on the whole Euclidean space. It relies essentially on a fixed positive smoothing scale and a fixed finite dimension before the lattice-index limit.

## 6. CP13–CP14: the limit order is an exact equivalence

Adjoin independent Gaussian noise to F_n. Its conditional expectation of f(A_n) remains m_n, and the noisy coarsening is measurable in the enlarged sigma-field. The residual in CP13 is therefore nonnegative and equals the difference of the two posterior energies.

Let e_{k,ε} be the limiting noisy posterior energy from CP12. Then
\[
\limsup_n R_{n,k,\varepsilon}(f)=a_*-e_{k,\varepsilon}.
\]
For fixed k, data processing through Z^{(k)} gives
\[
e_{k,\varepsilon}
\le E|E[f(A)\mid Z^{(k)}]|^2.
\]
Conversely, as ε decreases to zero the pair (A,Z^{(k)}+εη) converges jointly to (A,Z^{(k)}). Applying the already proved CP3 yields the matching lower bound. Hence e_{k,ε} has the stated zero-noise limit.

The finite coordinate sigma-fields increase to the declared sigma-field of Z. Martingale convergence of conditional expectations in L² makes their posterior energies tend to e. Consequently the iterated residual in CP14 is exactly a_*−e. Its vanishing is equivalent to CP6 under the stated compatible-coordinate assumptions.

This reconstruction justifies the displayed order n first, then ε, then k. It does not permit diagonal choices ε_n or k_n before a new uniform estimate is supplied. It also confirms that adding independent noise does not enlarge BL's control from the middle pruning term to the retained-record-to-noisy-coordinate residual.

## 7. CP15: the actual noisy-score bound and its limitations

PS supplies a centered positive spin-linear X and the original reveal score T_u with EXT_u=ET_u²=q. For Y=T_u+εη,
\[
EXY=q,\qquad EY^2=q+\varepsilon^2.
\]
The optimized scalar linear trial has energy q²/(q+ε²). The full conditional mean given Y is at least as good as that trial.

With independent noise added to the original record, the full X-posterior remains M_B. Its nested-projection residual is therefore
\[
E|M_B-E[X\mid Y]|^2
=P-E|E[X\mid Y]|^2
\le P-q+\frac{q\varepsilon^2}{q+\varepsilon^2}.
\]
PS13 and qε²/(q+ε²)≤ε² prove CP15, with the zero-score convention valid. No equality of nonlinear posteriors in the Bernoulli and Gaussian experiments is used.

At fixed positive α, the bound retains the nonvanishing error α²Var(X)/(1+α). If α tends to zero, the bound improves, but PS simultaneously gives P≤αVar(X). For a variance-normalized target the sparse posterior's information then vanishes. This cannot approximate a nontrivial complete-boundary projection by itself.

BL's analogous weak-strength collapse for its declared compact target follows from the same finite-net argument used for its posterior discrepancy, now applying the empty-record posterior budget. A positive spin-linear score estimate is not a CP6 theorem for a generating nonlinear target class. All these restrictions are explicitly retained.

## 8. CP16 and CP17: diagnostic and actual missing quantity

For the Gaussian diagnostic,
\[
E[\sin(X+U)\mid X]=e^{-1/2}\sin X,
\]
and
\[
E(e^{-1/2}\sin X)^2
=e^{-1}\frac{1-e^{-2}}2.
\]
The limiting coordinate Z=0 has zero sine conditional mean. Thus the energy gap is strictly positive exactly as in CP16, although conditional independence holds at every finite n given σ(Z_n)=σ(X).

Taking original and retained records to be identical makes their pruning discrepancy zero, yet does not eliminate the disappearing coordinate. This correctly diagnoses the insufficiency of posterior-law preservation alone. It is not an Ising counterexample.

For fixed ε>0, the observation a_nX+εη loses its correlation with X as n grows, so its sine posterior energy tends to zero. The residual tends to the same constant. A different order with ε/a_n→0 retains X. This verifies that the order in CP14 is substantive.

In CP17 the noisy coordinate must be measurable from the retained record and independent noise, as stated. With that construction, the energy difference is a nonnegative nested-projection residual. BL's B-to-T estimate does not control this T-to-noisy-coordinate residual. The main text neither asserts CP17 nor derives it by relabeling the retained record.

## 9. Final assessment

The final CP1–CP17 proof is correct with the incorporated bounded-continuous decoder repair. Both complete direct sources were independently reconstructed, the final main byte identity was verified, and the claimed section 2–7 preservation was checked by a direct diff. No further mathematical repair was found.

The contribution is a precise conditional-projection criterion, its one-sided conditional-independence implication, an exact decomposition of the still-missing approximation errors, fixed finite-noise posterior continuity and an actual but weak-strength score bound. It does not establish the required actual Ising approximation in CP14 or CP17. No positive original fourth amplitude, boundary Markov property of an actual scaling limit, Green-type covariance classification, fixed-power normalization, full-field uniqueness or complete conformal/OS statement follows from this note alone.
