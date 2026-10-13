# Supplemental independent review: linear critical susceptibility and variance-scale fresh leading mass

Reviewer: /root/batch44_author_recovery. This is the independently checked extension of my geometry review to a second, newly formed object. It is not automatic coverage by the earlier ticket and does not create a second independent vote for natural batch B51. The original 200-LF proof plus this 118-LF addendum have now each been completely checked by the same one independent reviewer. I participated in neither formation.

## 1. Exact objects, reading, and joint verdict

Base candidate: 4d6940956d47ea2f268d013ed212f0f681ff8cd0, 11883 B / 200 LF, SHA256 7cbbf9ed3a0b907af431449117cb71924645e44fb7472866ad4c8ca6d1fb3fd4. My complete base review is blob 59103b5e44352723cefaaa8c32848bdc6a1bbf09, 13870 B / 130 LF, SHA256 547e729e0528975b0e9021f98c2f6784dc6854e9d2bc563b029ce1a36118eb87. Its full postcreation self-read completed 2026-10-13 04:10:52 UTC; that review and its candidate remain unchanged.

New addendum: ceadd048ba99cc054510062b102eef4d54467f93, 8482 B / 118 LF / 8482 characters, SHA256 98e81286098778a841c5f86f4e8ebec63ab5420e46ffa45313179d0e9f878d6b. I fetched and personally read the entire original addendum, Sections A1–A8 and every numbered/unnumbered statement, at 2026-10-13 04:11:04 UTC. It was not judged on the basis of root's or the author's result summary.

**Supplementary verdict: scoped PASS; 0 mathematical R1.** Together the two review documents provide one complete independent review of the two specified B51 objects. The new lower bound \(\chi_R\ge aR/(12t)\), scale conversion, and probability of a \(k_\theta V_R\) pre-increment pair-leading statistic are justified in their stated scope. The source-separation/thermal and within-increment graph-change gaps remain unpaid.

Suggested supplemental path: msg/linear-critical-susceptibility-fresh-ri-review-addendum.md. This is an unreachable review blob only; no main, NAV or candidate changes are claimed.

## 2. Primary interface independently retrieved

I independently retrieved [Duminil-Copin–Tassion, arXiv:1502.03050](https://arxiv.org/pdf/1502.03050). The returned header identifies v3, 21 January 2018; the manuscript title page is dated 23 January 2018. My actual text reading includes L0–86, the Ising setup/phi/critical consequence at L565–717, and the entire operative L1446–1608 covering Lemma 2.7, its proof and iteration. These ranges came from combined open/find output; targeted open supplied the otherwise missing L1466–1468. Reading completed by 2026-10-13 04:11:35 UTC. This is my own bounded retrieval, not inherited author coverage.

The lemma uses \(\tanh(\beta J_{xy})\), the free finite-S correlation, and the outside plus-state correlation. The Ising section also explicitly gives the critical finite-S condition \(\phi_{\beta_c}(S)\ge1\). I do not claim a whole-paper reading or independent reconstruction of the complete backbone representation/sharpness theorem. Those precisely checked statements serve as named inputs; no arbitrary-graph KS extension is involved.

## 3. A3: finite-box contraction and shell mass

For a fixed box \(J_n\), the nearest-neighbor interface gives the coefficient
\[
\phi_n=t\sum_{\substack{x\in J_n,\ y\notin J_n\\x\sim y}}G_{J_n}(0,x).
\]
If \(q=\phi_n<1\), then every exit y has \(|y|_\infty\le n+1\). For any target with norm at least \(r>n+1\), translation invariance and the triangle inequality therefore bound the outside two-point factor by \(M(r-(n+1))\). Taking the supremum gives exactly the displayed recurrence. Iteration supplies a geometric bound in the number of steps of length \(n+1\); the finitely many final radii are controlled by \(M\le1\). Thus correlations are exponentially summable in three dimensions, contradicting the stated critical non-summability input. If q were zero, the recurrence already gives a finite-range tail, with the same contradiction.

This argument does not multiply or rearrange an infinite susceptibility. Its plus-state use is supported by the named critical interface; alternatively the independently checked critical finite-S phi statement supplies \(\phi_n\ge1\) directly. This latter route does not need a new proof here of plus/free equality. The passage from \(G_{J_n}\) to the manuscript's original free critical G uses ordinary GKS monotone-volume comparison.

Each crossing edge has its interior endpoint in \(J_n\setminus J_{n-1}\), and at most six such edges can share that endpoint. Consequently
\[
1\le\phi_n
\le6t\sum_{x\in J_n\setminus J_{n-1}}G(0,x),
\]
which is precisely A3. The coefficient six is safe; using the actual smaller maximum boundary degree is unnecessary. The nearest-neighbor/translational assumptions are used here and are not transferred to a random updated domain.

## 4. A4–A5: all-real Gaussian bound and inequality direction

For all real \(R\ge2\), the original complete Gaussian is at least \(a=e^{-3/2}\) throughout \(J_{\lfloor R\rfloor}\). The n=1 through floor(R) shells are disjoint, and their correlations are nonnegative. Hence
\[
\chi_R\ge \frac{a\lfloor R\rfloor}{6t}
\ge \frac{aR}{12t}=b_\beta R.
\]
The omitted origin and outside-box terms only increase the sum. This is a lower bound for the complete Gaussian observable; no truncated source is substituted into its spectral or profile identities.

The previously verified upper bound is \(V_R\le C_wR^3\chi_R\). Since \(b_\beta R\le\chi_R\),
\[
\frac{b_\beta}{C_w}V_R
\le b_\beta R^3\chi_R
\le R^2\chi_R^2.
\]
This verifies the direction of A5 and its constant. No exponent equality, amplitude asymptotic, rate, integer-only subsequence or new conformal assertion follows from this linear lower bound.

## 5. A6–A8: actual-domain event and all constants

The preceding complete review already checked the actual-domain small-loss hypothesis, the finite set \(A_D\) of at least \(cR^3\) points, and its fresh-RI moment estimate. The new addendum correctly carries them over with the same original source and same domain covariance. For
\[
B_\theta=1+\frac{8C_g}{\theta c^{1/3}}+\frac{2\gamma}{\theta c},
\]
A6 holds for \(R\ge\max(2,\theta/\gamma)\). The fresh increment is explicitly independent of the entire sigma-field that determines D. Conditioning on D is then legitimate; the same uniform bound also holds when conditioning on that whole past. This is not an adaptive within-increment occupation hazard.

On the A6 event, the previously checked weighted square bound has coefficient \(\theta ca^3/(16\gamma)\) in front of \(R^2\chi_R^2\). Multiplying A5 by that coefficient yields exactly
\[
\frac{\theta ca^3}{16\gamma}\,\frac{a}{12tC_w}V_R
=\frac{\theta ca^4}{192\gamma tC_w}V_R,
\]
so A7 is correct.

For A6's adapted-source neighbor construction, \(f_D(v)\ge a\chi_R/2\). The sufficient condition \(\chi_R\ge4/(at)\) ensures \(f_D(v)\ge2/t>1\), excludes isolated retained points, and allows a fixed deterministic neighbor selection. On that actual retained edge,
\[
F^{(v)}(v)\ge f_D(v)-1\ge f_D(v)/2,\qquad
F^{(v)}(a_v)\ge t f_D(v)-1\ge t f_D(v)/2.
\]
These are computed in D with the coefficient at v removed; the neighbor and the rest of the Gaussian source are not replaced by full-lattice objects.

A4 makes the sufficient chi threshold hold whenever
\[
\frac{aR}{12t}\ge\frac4{at},
\quad\text{equivalently }R\ge48/a^2.
\]
Multiplication of A7 by \(t/4\) cancels t and gives exactly
\[
k_\theta=\frac{\theta ca^4}{768\gamma C_w}.
\]
Thus for every real \(R\ge\max(2,\theta/\gamma,48/a^2)\), the A6 event implies A8, and the conditional probability remains at least \(1/(4B_\theta)\). Positivity and finiteness hold at each fixed \(\theta>0\); no uniform lower constant as theta tends to zero is asserted. A selected neighbor may also belong to the increment, but the statistic is explicitly evaluated in D before those deletions, so this causes no issue for the stated observable.

## 6. Remaining scope and completion

For the honest split \(\theta=\alpha/2\), the large first-stage-loss branch gives the previously checked expected retained-response inequality with the total-level \(O(1/R)\) endpoint fee. On the small-loss branch, A8 provides actual original-variance-scale pre-increment leading mass with a fixed conditional probability. This is stronger than a bare point count, but it still does not lower-bound the thermal covariance after the four-point correction, nor track subsequent changes of the domain and adapted source while deleting the second increment. A7's two listed barriers are both real and unremoved.

The base review's nonblocking finite-support wording clarification remains in force: neither object gains a compactly supported replacement for the full-Gaussian Fourier profile. The addendum uses the box only to lower-bound a nonnegative complete-source sum, which is valid.

I have separately and completely checked this 118-LF object; the base ticket did not automatically cover it. Combined scope is P1–P13 plus A1–A8, with all unnumbered arguments, degeneracies, sources and limits. The author's historical tool readings are not adopted as my own, and the bounded primary intake above does not claim a complete sharpness proof. One independent reviewer, one joint B51 vote, 0 formation, 0 mathematical R1. This scope is separate from my finite-FK and finite-absorption tickets.

All supplemental proof checking was completed by 2026-10-13 04:14:20 UTC before the review string was created. Its GitHub retrieval, actual complete self-read and final identity will be reported separately after they occur. No future root/author reception, adoption or publication is prefilled. Both frozen candidate blobs remain unchanged. Original thermal macro positivity and the non-Gaussian conformal-field limit remain OPEN.
