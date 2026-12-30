# Same-SQ native mass and actual covariance capacity

> 第90批采用：原始完整源、同一 SQ 列表上的 SMC1–23 及明确的未证边界，已经[完整非作者审查](../../../../../../record-laws/ac-review/author-packet/sources/review-same-sq-native-mass-and-capacity.md)。本注记之外逐字保留作者冻结稿；[原稿、来源与角色记录](../../../../../../single-current-mass-and-attachment-source-audit.md)不作追溯改写。

Ising 3.3.3. Author: review_native_initial_cost. New research after completion of the independent PT review, 2026-10-08 UTC. Root proposed investigating the actual single-current geometry and requested the present complete write-up; no new mathematical proof step was supplied by root before this draft. This manuscript is an author candidate, not an independent review. All earlier author and review freezes remain unchanged. The original non-Gaussian conformal scaling-limit problem is OPEN.

On the existing SQ list, this note obtains a localized positive mass quantile for the original odd component S, hence also the complete positive component T of that same single sourced current, with the complete original Gaussian source. The principal input is unit 2's already proved conditional-decoration inequality, not a downward transfer of the larger sourced-plus-vacuum component's occupation lower bound. The resulting actual-covariance capacity threshold can still vanish. Combining it with the already published IB radial-path certificate improves a vanishing Binder bound, and does not establish a positive limiting floor.

## 1. Laws, scale, and theorem

Work in the specified critical zero-field nearest-neighbor infinite free Ising state on Z^3, with its prescribed free-exhaustion current laws. Set
\[
 B_r=\{x\in\mathbb Z^3:|x|_\infty\le r\},\quad
 w_x=e^{-|x|_2^2/(2R^2)},\quad
 W=\sum_xw_x,\quad F_x=\sum_yw_yG(x-y),
\]
\[
 \lambda=F_0,\quad V=E X_w^2,\quad X_w=\sum_xw_x\sigma_x,\quad
 \delta=\frac{3V^2-E X_w^4}{2V^2},\quad
 a_R=\frac{\lambda}{R^{3/2}},\quad
 D_R=1+\log_+\!\left(\frac{R^4}{\lambda^2}\right)
     =1+\log_+(R/a_R^2).
 \tag{SMC1}
\]
The letter D_R here is a deterministic scalar, not a deleted domain.

Always use the original ordered marks with density w_aw_bG(a-b)/V, one current n_1 with sources a triangle b, and an independent vacuum n_2. Let S be the marked odd-edge component of n_1, T its marked complete positive-support component, and C the marked complete positive-support component of n_1+n_2. Thus S subset T subset C on this one probability space, denoted Q_R. Equal physical marks cancel parity but retain their root. Current records are independent of the fresh spin sample used to define prediction or covariance capacity.

The SQ list is exactly the previously adopted record/quasirecord list: for g(n)=G(ne_1), select n_j with (n_j+1)^{3/2}g(n_j)>=eta>0 and a fixed finite C_rec bounding all earlier amplitudes by C_rec times the selected amplitude; put R_j=floor(n_j/16), and discard repeated or finitely many initial radii. Every assertion below is uniform on that same retained list. It is neither an all-scale theorem nor a selector preserving an arbitrary separate Gaussianizing sequence. No assumption delta_R->0, pure power law, regular variation, or existence of a continuum field is made.

For a finite set A define the actual nonnegative covariance capacity
\[
 {\rm Cap}_R^F(A)=
 \sup_{\substack{b\ge0,\ b\ne0\\ {\rm supp}\,b\subset A}}
 \frac{(\sum_i b_iF_i)^2}{V\sum_{i,j}b_iG(i-j)b_j},
 \qquad {\rm Cap}_R^F(\varnothing)=0 .
 \tag{SMC2}
\]
It is the RC/IB capacity. All F_i>0. The kernel K_R(i,j)=VG(i-j)/(F_iF_j) gives the equivalent inverse minimum energy over probability measures on A. Nonnegative covariance entries and the diagonal make every displayed nonzero denominator positive. In particular
\[
 0\le {\rm Cap}_R^F(A)\le
 V^{-1}E_\mu\{E_\mu[X_w\mid\sigma_A]^2\}\le1.
 \tag{SMC3}
\]
Only nonnegative Rayleigh coefficients are optimized; no assertion identifies this with the full signed-coefficient optimum.

**Theorem SMC.** There are fixed c,p>0 and a fixed finite L>=4 such that, for every sufficiently large R on this SQ list,
\[
 \boxed{\quad
 Q_R\!\left\{
 T\subset B_{LR},\
 |S|\ge c\,\frac{R^3}{\lambda D_R},\
 {\rm Cap}_R^F(S)\ge
       c\,\frac{R^6}{\lambda^4D_R^3}
 \right\}\ge p.
 \quad}
 \tag{SMC4}
\]
The same event gives both displayed lower bounds for T by inclusion. The upper containment in SMC4 is for the *whole* single-current positive component, not merely the tested part of S. Constants can depend on the fixed model and its fixed SQ constant. None depends on R. The capacity threshold is c/(a_R^4D_R^3), and may vanish.

Together with PT and the already published IB path bound, this gives
\[
 \delta_R\ge
 c\max\!\left\{
 \frac{1}{a_R^4D_R^3},\
 \frac{a_R}{\sqrt R[1+\log(1+a_R)]}
 \right\}
 \ge \frac{c'}{R^{2/5}[\log(2+R)]^{7/5}} .
 \tag{SMC5}
\]
Both lower bounds remain vanishing bounds. In particular SMC5 is not a positive native-information floor or a contradiction to delta_R->0 on that list.

## 2. Exact adopted inputs and what is new here

Unit 2's [ND] Proposition 1 and (9a) already give the finite conditional decoration and native mass-quantile mechanism. Its published critical application assumes a two-sided power law and a compact source. [NC], the offcritical mass theorem, and the localized mass corollary also retain their additional power assumptions. Here the conditional finite estimate is rederived in Section 3, then used on the established SQ list and the complete Gaussian source without those extra power assumptions.

[SQ], equations SQ9–14, [RC], equations RC5/8, and [IB], equations IB2–4, give the following deterministic infinite-state inputs:
\[
 W\asymp R^3,\qquad V\asymp\lambda R^3,\qquad
 \lambda w_i\le F_i\le\lambda,\qquad
 c\le a_R\le C\sqrt R,
 \tag{SMC6}
\]
\[
 G(z)\le\frac C{1+|z|_\infty},\qquad
 G(z)\le Ca_R(1+|z|_\infty)^{-3/2}
       \quad(|z|_\infty\le4R).
 \tag{SMC7}
\]
The local extent 4R is within the existing n_j>=16R history. We never extend that SQ history to arbitrary distances. For distant points we instead use the all-real, already proved CT3:
\[
 G(z)\le \frac{C\lambda}{R^2(1+|z|_\infty)}
       \quad (|z|_\infty\ge R,\ R\ge R_0).
 \tag{SMC8}
\]
CT9, in the same complete Gaussian Q_R law, gives
\[
 Q_R(C\not\subset B_{LR})\le C/L,\qquad L\ge4 .
 \tag{SMC9}
\]
This is used only in its valid direction: it bounds the escape of the smaller T and S from above. It supplies no lower occupation bound for either smaller set.

The exact augmented one-visit and the all-physical-label two-visit upper bound are
\[
 Q_R(i\in C)=F_i^2/V,\qquad
 Q_R(i,j\in C)\le2F_iF_jG(i-j)/V .
 \tag{SMC10}
\]
Their finite versions have the original finite V_H,F_H,G_H. The first identity is assigned only to C. The second may be used as an *upper* bound for S or T by inclusion. Repeated query labels and repeated source marks are retained.

FE/ID provide fixed-source complete integer-record convergence and its summable marked-source extension. The actual marginal S,T is a measurable extraction from that finite complete two-current record. PT, newly adopted in batch 88, gives for this single-current T
\[
 E_{Q_R}\frac{E_\mu\{E_\mu[X_w\mid\sigma_T]^2\}}V
 \le2\delta-\delta^2\le2\delta .
 \tag{SMC11}
\]
This author's earlier role was PT's independent reviewer, not PT's author. The present work is a new author role. It is not another review vote for PT, ND, CT, SQ, or IB.

The new deductions are the SQ/full-Gaussian evaluation of ND's observer bubble uniformly over its entire source domain; the localized native mass in SMC4; the unweighted native-set trial energy in the actual kernel; and the combination with the already published IB bound. ND's conditional proof, CT's containment, the general capacity method, and IB's radial certificate retain their original credit. This is bounded repository deduplication, not a literature-wide originality claim.

## 3. Finite conditional-decoration input, with its real normalizers

Let H be any finite free zero-field ferromagnetic graph with finite K_e>=0. Put t_e=tanh K_e and
\[
 Z_{\rm ev}(U)=\sum_{\partial\eta=\varnothing}t^\eta,\qquad
 Z_{\rm cur}(U)=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh K_e .
\]
Use a fixed nonzero nonnegative source, its genuine V_H, and the original marked current pair. Condition only on the complete odd record r=(a,b,S,xi) of n_1. Write D=H\setminus S. The exterior n_1|D has the vacuum-current law on D. Every edge from S to D has an independent even count with zero probability sech K_e. The second current still has its original independent vacuum law on H. These statements follow by summing the parity expansion, not by assuming current FKG. They include singleton S and coincident marks.

For a deterministic query A disjoint from S, let W_A(K) be the unnormalized weight of two vacuum currents on K whose every positive-union component meets A. Isolated points in A count. With r_U(K)=Z_cur(U\setminus K)/Z_cur(U), exact component factorization gives
\[
 P(C\cap A=\varnothing\mid r)
 =\sum_{A\subseteq K\subseteq D}
 W_A(K)r_D(K)r_H(K)
       \prod_{e:K\leftrightarrow S}\operatorname{sech}K_e .
 \tag{SMC12}
\]
Every crossing edge is zero on this avoidance event. The analogous full-H double-vacuum avoidance sum is \(\sum_KW_A(K)r_H(K)^2\).

The even-partition insertion ratio for adjoining a vertex v is
\[
 Z_{\rm ev}(U\cup\{v\})/Z_{\rm ev}(U)
 =\sum_{\substack{L\subset E(v,U)\\|L|\ {\rm even}}}
 t^L\,\langle\sigma_{\partial_U L}\rangle_U .
\]
Domain GKS increases the old even correlations and adds nonnegative terms as U grows. Its insertion ratios are therefore increasing. Applied to D and H\setminus K this gives
\[
 Z_{\rm ev}(D\setminus K)/Z_{\rm ev}(D)
 \ge Z_{\rm ev}(H\setminus K)/Z_{\rm ev}(H).
\]
Upon expanding the cosh factors, r_D(K) times the boundary sech product in SMC12 is at least r_H(K): together they include exactly once every edge of H incident to K. Thus, for two independent full-H vacuum currents,
\[
 P(C\cap A\ne\varnothing\mid r)
 \le P_H^{\varnothing,\varnothing}(S\leftrightarrow A).
 \tag{SMC13}
\]
Queries meeting S and empty queries have the corresponding trivial values. This is a hitting comparison, not stochastic domination of all increasing events.

For a deterministic finite observer I, set
\[
 Z=|C\cap I|,\quad m=E Z,\quad r_2=E Z^2,\quad
 b_I(v)=\sum_{u\in I}G_H(u,v)^2,\quad
 B_I^*=\sup_{v\in H}b_I(v),\quad
 Y=\sum_{v\in S}b_I(v).
\]
Double-vacuum switching gives P(u<->v)=G_H(u,v)^2, including u=v. The singleton case of SMC13 and a union bound imply E[Z|r]<=Y. For 0<=z<m, conditional expectation on {Y<=z} and Cauchy–Schwarz on its complement give
\[
 m\le z+\sqrt{r_2P(Y>z)},\qquad
 P\!\left\{|S|>\frac{m}{2B_I^*}\right\}
 \ge\frac{m^2}{4r_2}.
 \tag{SMC14}
\]
Here z=m/2 and Y<=B_I^*|S| were used. For m>0 all denominators are positive. The case m=0 is the trivial zero bound. This is precisely ND (9a), reproduced to retain its conditional law and direction.

## 4. The observer bubble on the same SQ list

Take I=B_R. SMC6–7 and the mixed-envelope shell sum of IB imply
\[
 \sum_{|z|_\infty\le4R}G(z)^2
 \le C\left[1+\sum_{r=1}^{4R}\min\{1,a_R^2/r\}\right]
 \le C a_R^2D_R .
 \tag{SMC15}
\]
For the last inequality split at max(1,ceil(a_R^2)); c<=a_R controls the diagonal. If that cutoff exceeds 4R the entire sum is bounded by C a_R^2. Fixed constants in the two envelopes only change C and the cutoff by fixed factors. The shell factor is three-dimensional r^2, and the diagonal has not been omitted.

If |v|_infinity<=3R, the terms in b_I(v) are contained in the radius-4R sum of SMC15. If |v|_infinity>3R, every u in I has |u-v|_infinity>=2|v|_infinity/3>=R. CT3, rather than the local SQ envelope, gives
\[
 b_I(v)\le C R^3\frac{\lambda^2}{R^4|v|_\infty^2}
 \le C\lambda^2/R^3=C a_R^2 .
\]
Consequently the supremum over the *entire* infinite lattice, and therefore over every outer free graph, satisfies
\[
 \sup_v\sum_{u\in B_R}G(u-v)^2
 \le C\,\frac{\lambda^2}{R^3}D_R .
 \tag{SMC16}
\]
This finite observer is why an infinite global bubble is unnecessary.

In the actual infinite law, the one-visit identity and F_i>=lambda w_i on I imply
\[
 m_R=E|C\cap I|=V^{-1}\sum_{i\in I}F_i^2
       \ge c\lambda .
\]
For the second moment, F_i<=lambda and SMC10 give
\[
 r_{2,R}\le\frac{2\lambda^2}{V}
                 \sum_{i,j\in I}G(i-j)\le C\lambda^2.
 \tag{SMC17}
\]
Indeed \(\sum_{|z|\le2R}G(z)\le C\lambda\): this follows either by summing the SQ envelope or by w_z>=e^{-6} on B_{2R} and the definition of lambda. Thus the double sum is at most C R^3 lambda and V>=c lambda R^3. Every diagonal is included.

It follows from the genuine finite inequality SMC14 and the fixed-R passage detailed below that constants c_0,eta_0>0 exist with
\[
 Q_R\!\left\{|S|>c_0\,\frac{R^3}{\lambda D_R}\right\}
 \ge\eta_0 .
 \tag{SMC18}
\]
For clarity, this conclusion does not replace E|S| by E|C|. SMC13 bounds the *conditional* augmented mean by a function of the realized S; the nonvanishing augmented second-moment ratio then forces the displayed S event. The original endpoint law is untouched.

Choose one fixed L>=4 so that the CT escape bound in SMC9 is <=eta_0/4. Since T subset C, intersecting SMC18 with {T subset B_{LR}} retains probability at least 3eta_0/4. This choice occurs after eta_0, which was obtained with the observer B_R and is independent of L. There is no circular large-box choice.

## 5. Actual covariance energy on that native mass event

Let A=S cap B_{LR} and use its counting measure as an unnormalized trial measure in the actual target kernel:
\[
 {\cal E}_R(A)=\sum_{i,j\in A}
                 \frac{V G(i-j)}{F_iF_j}.
 \tag{SMC19}
\]
This is finite because the set is finite and every F_i>0. If A is nonempty, normalizing its counting measure gives
\[
 {\rm Cap}_R^F(A)\ge |A|^2/{\cal E}_R(A).
\]
Equivalently the allowed Rayleigh trial has b_i=1_A(i)/F_i. This avoids replacing the spatially varying F_i by an unproved constant on the large box.

Only an upper two-visit transfer is needed. By A subset C and SMC10, all positive source and variance factors cancel:
\[
 E_{Q_R}{\cal E}_R(S\cap B_{LR})
 \le2\sum_{i,j\in B_{LR}}G(i-j)^2
 \le C_L\lambda^2D_R .
 \tag{SMC20}
\]
For the last step, use SMC15 through radius 4R. At 4R<r<=2LR, SMC8 and shell counting instead give a sum at most
\[
 C\sum_{4R<r\le2LR}r^2\frac{\lambda^2}{R^4r^2}
 \le C_L\lambda^2/R^3.
\]
Thus each row through radius 2LR costs at most C_L lambda^2 R^{-3}D_R; multiplying by |B_{LR}|<=C_L R^3 proves SMC20. L is now a fixed model constant. The SQ envelope was not extended beyond its valid history.

Markov's inequality allows a fixed K, depending on eta_0 and L but not R, such that the event \({\cal E}_R(S\cap B_{LR})\le K\lambda^2D_R\) fails with probability at most eta_0/4. Intersect it with the mass/containment event. On the resulting event, of probability at least eta_0/2, A=S and
\[
 {\rm Cap}_R^F(S)
 \ge \frac{c_0^2R^6}{K\lambda^4D_R^3}.
 \tag{SMC21}
\]
This proves SMC4, after reducing c and p. No independence between the mass, containment, and energy events is used. No lower visit probability of C was transferred to S or T by inclusion.

## 6. Binder comparison and combination with the old path certificate

Capacity is monotone in the observed set, so SMC3 and the original PT inequality SMC11 yield
\[
 2\delta\ge E\,{\rm Cap}_R^F(T)
           \ge E\,{\rm Cap}_R^F(S)
           \ge \frac{c}{a_R^4D_R^3}.
 \tag{SMC22}
\]
The spins in these prediction quantities are fresh and independent of the current record, as in PT. PT's authors, root and retained_profile_continuation, supplied that earlier theorem; the present author reviewed it independently before beginning this new research.

The published IB13–14 already prove, with the same original source and SQ list,
\[
 \delta_R\ge
 c\frac{a_R}{\sqrt R[1+\log(1+a_R)]}.
 \tag{SMC23}
\]
That radial-path proof is not new here. Combine SMC22 with SMC23. Since c<=a_R<=C sqrt R,
\[
 D_R\le C\log(2+R),\qquad
 1+\log(1+a_R)\le C\log(2+R).
\]
The maximum of positive numbers dominates their weighted geometric mean. Raise the SMC23 lower bound, with denominator C log(2+R), to power 4/5 and the SMC22 lower bound, with denominator C a_R^4 log(2+R)^3, to power 1/5. The factors a_R cancel, giving exactly the last bound in SMC5. This is a consequence of the two real certificates, not an optimization over fictitious model parameters.

For bounded a_R the new displayed lower bound is at least c/[log(2+R)]^3. For other allowed amplitudes it can be much smaller; the combined all-SQ bound still tends to zero. Neither example asserts which amplitude regime the actual model attains.

## 7. Finite boxes, full Gaussian marks, and actual complete records

All finite conditional formulas in Section 3 hold for the original Gaussian restricted unchanged to each free outer graph H; their normalizers are exactly V_H and their potentials exactly F_H. The observer I=B_R and R are fixed first. Source summability and finite spin convergence give V_H->V>0 and F_H(i)->F_i for every i in the finite observer. Therefore all sufficiently large outer boxes have m_H>=c lambda. Their threshold may depend on R.

G_H<=G and F_H<=F<=lambda, together with V_H>=V/2 on that outer tail, give r_{2,H}<=C lambda^2. SMC16 bounds the entire finite-domain supremum B_{I,H}^* by C lambda^2 R^{-3}D_R uniformly in H. Thus the finite SMC14 proves SMC18 with constants independent of R and all sufficiently large H at this fixed R. No finite-box Gaussian lower potential is asserted before taking that fixed-R tail.

For finitely many fixed physical source pairs, FE's complete two-current integer-record convergence includes the exterior zero counts. The finite marked positive union component is almost surely finite in the established critical law. Extracting n_1's odd S and positive T is a deterministic operation on that record, including repeated source roots. It preserves total-variation convergence on the countable record space. The actual Gaussian mixture is then restored at fixed R by ID: the absolute weights w_aw_b are summable, source correlations are bounded by one, and V_H->V>0. Truncating that endpoint tail incurs arbitrarily small normalized mass before letting the cutoff grow. This is the unchanged original ordered law.

The event {|S|>c_0R^3/(lambda D_R)} is a bounded measurable function of that complete record, even though its support need not lie in a predetermined box. Record TV passes its probability directly. It is not being treated as an unverified local connectivity cylinder. SMC9 supplies the already adopted quantitative containment in the established infinite law afterwards.

The mean energy SMC20 is a finite sum of occupancies in B_{LR}, evaluated using deterministic infinite-state F,V,G. It follows from the actual infinite-law SMC10, which is the same fixed-R FE/ID passage of the finite one/two-visit identity. Thus no unbounded random-energy expectation is passed without control. For each fixed R,L all terms of that finite sum are bounded. The trial measure is chosen only after the record is drawn; the deterministic source and original current marks never adapt to it.

Finally use all these original-law statements while R ranges along the one specified SQ list. No scale limit is exchanged with the outer exhaustion, and no uniform outer convergence rate is assumed. The inherited qualitative primary-current finiteness and continuity inputs are adopted through the already reviewed FE/ID chain; this manuscript does not claim a fresh proof of those primary theorems.

## 8. Remaining geometric input and verification boundary

SMC4 supplies a localized mass and actual-kernel capacity event for S itself, so it also supplies one for the larger single-current T in PT. It avoids the unresolved downward transfer from the augmented C. It does not show that the threshold c/(a_R^4D_R^3) stays away from zero, and gives neither a nonvanishing mean native predictor nor a positive overlap probability independent of R.

The energy budget in SMC20 is an upper bound obtained from the larger component, in the permitted direction. Improving the actual native joint geometry or choosing a better record-dependent trial measure could improve it. This note gives no matching capacity upper bound and no proof that the displayed bubble or logarithmic loss is necessary. A large native vertex count alone is not being called a capacity floor.

No enumeration, simulation, author helper, or finite-current truncation was executed. The finite partition calculation, conditional-moment estimate, shell sums, and limiting arguments above are the mathematical evidence. Source text identity checks serve provenance only. The companion source ledger separates new complete reads, partial path-source reads, retained earlier PT/FE/ID reads, and the precisely bounded new official ADC reading. Prior author/self-review or independent-review labels do not create new review votes.

[ND]: https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md
[NDR]: https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity-review.md
[NC]: https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md
[SQ]: https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md
[RC]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md
[IB]: https://github.com/TheorySwampland/ising-model/blob/efe591db16eb819b7cc0e745f8dafb1765b4ef99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mixed-envelope-capacity-bounds.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[PT]: https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md
[FE]: https://github.com/TheorySwampland/ising-model/blob/561dbe52d6dd327cafa08ad3bc5c60cc03de6fd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
