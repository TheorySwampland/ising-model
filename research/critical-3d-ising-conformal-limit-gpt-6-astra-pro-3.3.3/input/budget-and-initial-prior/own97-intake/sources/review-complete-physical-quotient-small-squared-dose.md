# Independent review of QAB: the complete physical quotient at small squared dose

Adopted in Ising 3.3.3 batch97 with the [frozen main proof](complete-physical-quotient-small-squared-dose.md). Original QAB proof/review bytes and its historical pending/unpaid statements remain unchanged; the completed reviews and later QP results are distinguished in the [adoption report](../../../../output/continuation-full-quotient-budget-2026-10-09.md) and [source audit](../../../full-quotient-source-audit.md). [Exact originals](../../../full-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Reviewer: review_native_initial_cost. 2026-10-09 UTC. **PASS for QAB1–QAB19 and every unnumbered proof, limit and scope statement; zero mandatory corrections.** This is a complete nonauthor review of the new all-degree summation and its physical application. It is not another review vote for QNB, PAI, QPI or DL.

The frozen author main is blob 1dfa08e2001a1624fa9828b3ee7f9ff97ec8f232, 14,658 UTF-8 bytes / 235 LF, SHA256 eac083a4d6573214913cac18d9dba2e0dbb6dbe0c8223cfb5e2453699e4d5cbf. Its metadata is blob 569f1ed9f28153b5477a7ef0017886c7c6c8e5fc, 11,343 bytes / 162 LF, SHA256 98739e399028aa4fd388c006f0efb223faafe310f63b250f83a40a24fe446338. Both entire strings and identities were checked independently. The author freeze was prepared at 00:12:29 UTC and its two-object readback reported at 00:12:42 UTC; the metadata's earlier main-only 00:11:38 event is separate. Both originals remain unchanged.

The new author is retained_profile_continuation. Root supplied the research direction and scope, not the new all-degree proof, and is not counted as its independent reviewer. I first saw QAB after its freeze, with no prefreeze contribution. I had just completed the separate QNB full independent review, frozen at 00:13:08 and finally read back at 00:13:21 UTC. That later completed dependency review is now explicitly available; QAB's historical statement that QNB review was pending at its own freeze is not rewritten. My earlier MPC and other author roles do not create ancestor votes or authorship of QAB.

## 1. Accepted claim, original law and the stronger costs

For original independent zero-field ferromagnetic replicas, keep the nonzero nonnegative source X, its independent counterpart X', the original V=EX^2, q=sigma tau, and original m,d. Copied observation coordinates use independent noises even at repeated physical sites. The magnitude-retaining quotient is exactly the PAI/QNB experiment. It is neither a Gaussian allocation observation nor the unquotiented physical spin field.

All costs use the stronger local reliabilities e_i=b(r_i^+)^2. Write
\[
 A=\sum_i e_i s_i^2,\quad T=\sum_i e_i s_i,\quad
 J=\sum_{ij}e_i e_jG_{ij}^2,\quad s_i=(EX\sigma_{x_i})^2/V.
\]
The original allocation has Eq_i=0 and E(q_iq_j)=G_ij^2. Hence J is exactly the variance of the deterministic probe sum_i e_i q_i, including all copied diagonals and repeated sites. It is not the Hilbert–Schmidt cost B_e=sum e_i e_j G_ij^4 used in QPI. Since |G_ij|<=1, B_e<=J, and no reverse comparison is assumed.

At 0<=r_i^-<=6^(-1/(1-r0))r_i^+, max r_i^+<=r0<1, and J<1, the claimed bounds are
\[
 E|E(d\mid Z_I^-)|^2\le
 A{1+10J+4J^2\over(1-J)^4},\qquad
 \operatorname{Var}E(m\mid Z_I^-)\le
 T^2{2+J\over(1-J)^3}.
\]
They control the whole finite quotient posterior, not a polynomial subspace. The even cost is T^2, not A. Nonnegative source weights are essential to the coefficient majorants below; QNB's more general signed-target theorem alone would not justify them for an arbitrary signed physical source.

## 2. QAB6–7: the actual denominator and exact source coefficients

QNB constructs the product balanced-mixture reference mu_r on raw coordinate pairs, T_i=tanh(sqrt(r_i)y_i)tanh(sqrt(r_i)y_i'), and likelihood D=E_q product_i(1+q_i T_i). The F-weighted density is N_F=E_q[F product_i(1+q_iT_i)]. They descend exactly to the physical quotient. Original q dependence is retained, as is the source-insertion conditional independence given q. Independent copied noises make T_i independent and symmetric only under the reference, not under the actual output law.

The completed QNB review reconstructs the common OU flow of reference, positive output and signed output, the curvature constant 1-r0, the passage through exponent zero and the signed comparison. Its precise usable conclusion is
\[
 E_{\mu_-}D_-^{-2}\le\mathcal B_I^2,\qquad
 E_{\rm actual}|E(F\mid Z_I^-)|^2\le\mathcal S_I(F)\mathcal B_I,
\]
where mathcal B=E_mu+ D_+^2 and mathcal S(F)=E_mu+ N_F,+^2. The two references genuinely differ; the physical prior and F do not. This accepts QAB6 at the exact QNB scope, without inferring a denominator bound from a fixed-degree result.

Under mu_+, distinct copied-subset monomials are orthogonal with square norm e_S. Factoring the two original replicas yields
\[
 Eq_S=G_S^2,\qquad
 E[(m-1)q_S]=V^{-1}G_S\operatorname{Cov}(X^2,\sigma_S),\qquad
 E[dq_S]=V^{-1}[E(X\sigma_S)]^2.
\]
These give all three sums in QAB7. Empty centered coefficients are zero; global spin flip leaves only even sizes in the base/even sums and odd sizes in the d sum. Formal copied labels remain distinct in the expansion. Only their physical spin factors are reduced modulo two inside the coefficients. No independent-allocation or Gaussian-physical-source replacement occurs.

## 3. DL inputs reconstructed at the required repeated-label scope

I freshly read the complete DL260 and its complete existing independent review160 at the fixed author-specified commit, not merely their summaries. The needed first-root inequality is
\[
 G_{x_1\cdots x_{2k}}\le
 \sum_{j=2}^{2k}G_{x_1x_j}G_{x_2\cdots\widehat{x_j}\cdots x_{2k}}.
\]
For distinct labels, in a sourced current plus an independent vacuum current, the first root's union component contains another source. The sum of its connection indicators to the other sources is therefore at least one. Switching each chosen pair out of the source set and dividing by the same vacuum partition factors gives the right side. A zero source partition function has zero left side and needs no conditional current probability. If the first physical label repeats, its matching repeated position already contributes the entire parity-canceled left side, because G_xx=1; all other terms are nonnegative. Iteration thus covers every formal list, without discarding repetitions from the pairing count.

Before smearing, applying this recursion with root x in the list (x,y,S), separating its y-pair term, gives
\[
 G_{xyS}-G_{xy}G_S\le\sum_{a\in S}G_{xi_a}G_{y,S\setminus a}
 \le\sum_{a\ne b}G_{xi_a}G_{yi_b}G_{S\setminus\{a,b\}}.
\]
The same isolated term is subtracted; this is not subtraction of two unrelated estimates. Nonnegative source smearing gives the centered two-source upper bound with factor two on unordered pairs. GKS supplies its lower side. Smearing the one-extra-root recursion gives the odd source upper bound. Formal-position arguments also cover coincidences between source and observation labels. These are precisely DL7–9, with the original variance and F_i=EX sigma_i>=0. QAB introduces no stronger cumulant sign or new current-law limit at this point.

## 4. QAB8–10: retaining the full subset factorial

For an even list of length 2k, let P_k=(2k-1)!! be the number of pairings. The first-root recursion gives G_list<=sum_pi product_pairs G_ab. Squaring and applying finite-sum Cauchy–Schwarz yields
\[
 G_{\rm list}^2\le P_k\sum_\pi\prod_{\{a,b\}\in\pi}G_{i_ai_b}^2.
\]
In the unrestricted weighted ordered sum, each fixed pairing factors into k independent sums sum_{ij}e_i e_j G_ij^2=J. There are P_k pairings, so H_2k<=P_k^2 J^k, exactly QAB8. At k=0 the convention H_0=1 is correct. Nonnegative weights are retained throughout.

Since P_k=(2k)!/(2^k k!), division by (2k)! gives c_k=binom(2k,k)/4^k. The positive binomial series is sum c_k z^k=(1-z)^(-1/2) for 0<=z<1. For a symmetric nonnegative function of a distinct copied list of size n, its subset sum equals its ordered distinct-list sum divided by n!. Extending to all ordered lists increases it. This remains valid when distinct copies already have the same physical site. It is the actual source of the factorial and cannot be replaced by a generic fixed-degree constant.

For even S, 0<=G_S<=1, hence G_S^4<=G_S^2. Therefore the base sum is at most sum_k H_2k/(2k)!<=(1-J)^(-1/2). Extending the finite subset sum to all k only adds nonnegative terms. This proves QAB10 as an L2 moment bound for the true density at strong precision; it is not a pointwise lower bound for D or a Gaussian prior assertion.

## 5. QAB11–13: the odd and even summations

For n=2k+1, the odd source inequality is E[X sigma_S]/sqrt V<=sum_a sqrt(s_{i_a})G_{S minus a}, with nonnegative summands. Taking the fourth power costs n^3 times the sum of fourth powers. After G_rest^4<=G_rest^2, each selected source position contributes A H_2k to the unrestricted ordered sum. There are n such positions. Dividing by n! gives
\[
 {n^4\over n!}A H_{2k}
 \le A(2k+1)^3 c_kJ^k.
\]
Thus the fourth-power inequality contributes n^3 and the marked-position sum another n; neither is omitted. At k=0 the coefficient is exactly the singleton source sum A. Every physical coincidence is covered by the formal-label inequalities and the nonnegative extension.

For n=2k>=2, the centered source inequality has 2 times a sum over L=n(n-1)/2 unordered position pairs. Squaring bounds it by 4L sum_{a<b}s_{i_a}s_{i_b}G_rest^2. Dropping G_S^2<=1 is a valid weakening. For each marked pair the unrestricted source sum is
\[
 \Big(\sum_i e_i s_i\Big)\Big(\sum_j e_j s_j\Big)H_{2k-2}=T^2H_{2k-2}.
\]
There are L choices, so the coefficient is 4L^2/n!. Since 4L^2/n!=n(n-1)/(n-2)!, the resulting bound is T^2(2k)(2k-1)c_{k-1}J^(k-1). At k=1 this is 2T^2. This derivation does not provide A in place of T^2 and the manuscript does not make that replacement. The even centered empty coefficient is zero.

The two generating functions can be checked without numerical work. For C(z)=(1-z)^(-1/2), let L=2z d/dz+1. Then LC=(1-z)^(-3/2), L^2C=(1+2z)(1-z)^(-5/2), and
\[
 L^3C=(1+10z+4z^2)(1-z)^{-7/2}.
\]
For the even sum, shift k to l=k-1 and apply (2z d/dz+2)(2z d/dz+1) to C, obtaining (2+z)(1-z)^(-5/2). Differentiation is legitimate inside |z|<1. This proves QAB13, including its constant terms and exact denominator powers.

Multiplication by mathcal B<=(1-J)^(-1/2) in the true-denominator bridge changes 7/2 to 4 in the odd bound and 5/2 to 3 in the even bound. This proves QAB5. The positive series are increasing for J>=0. At J=1/2 the respective prefactors are (1+5+1)/(1/2)^4=112 and (2+1/2)/(1/2)^3=20. If J=0, its copied diagonal sum sum_i e_i^2 forces all reliabilities zero, and the claims are trivial; zero source coefficients are also handled without division by A or T.

## 6. QAB14: countable records and critical passage

For a countable copied record with J<1 and finite A,T, every finite restriction has no larger nonnegative costs. The just-proved estimates uniformly bound the exact positive sums mathcal B_n, mathcal S_n(d), mathcal S_n(m-1). Thus QNB's countable hypothesis is now paid, not merely repeated as an additional assumption. Reference positive/signed density martingales converge in L2 and L1, preserving mass and cylinder restrictions. Under the actual experiment the finite-record conditional expectations converge in L2 to their complete-record counterparts. Passing the finite inequalities gives QAB5 for the entire record.

QNB's inverse bound gives E D_-^-2<=mathcal B_infinity^2<=(1-J)^-1, exactly QAB14. Its mean-one complete density and positivity follow from the QNB L2/UI and Fatou argument. No independent infinite whitening or square-summable Gaussian noise vector is needed. Zero weak-precision coordinates contribute only independent noise and can be forgotten.

For genuine finite free boxes with fixed finite source and copied window, every required correlation and source coefficient is a bounded local original-replica moment. The first-root and centered inequalities pass to the actual critical free state. Restore the fixed nonnegative summable source with uniform convergence of X, X^2 and XX'; V stays bounded away from zero eventually. No observation precision is recalibrated during source truncation. One may instead start directly with this limiting prior and prove the finite copied-channel statement there.

The finite posterior limit uses the explicit QNB exponential lower density and finite-observer Gaussian tails, together with the uniform source bound. This is not a claim of convergence of complete finite-volume allocation disintegrations under local convergence. Exhaust copied records only after fixing that law and source at R. Scale R varies later on the stated SQ; neither hard-record recovery nor a reverse ordering is inserted.

## 7. QAB15–18: the actual full Gaussian plane costs

The geometric input is the already adopted same-SQ full-Gaussian calibration Lambda_R~lambda_R/R, lambda_R>=cR^(3/2), F_R(x)<=lambda_R and V_R>=cR^3lambda_R. Hence s_x<=C lambda_R/R^3 everywhere. PAI/QPI give A<=C S2^+/R^2 for stronger doses beta_j and S2^+=sum beta_j^2. These are same-SQ bounds, not an all-scale critical power law.

Taking a square root of the displayed QPI12 fourth-power envelope and using sqrt(a+b)<=sqrt a+sqrt b gives
\[
 G((h,u-v))^2\le C\lambda_R^2
 \{R^{-3}(1+|u-v|_\infty)^{-3}+R^{-6}\}.
\]
The power-three kernel is summable on the two-dimensional plane, including its origin. Since zeta_R^2<=1 and sum zeta_R^2<=CR^2, its double Gaussian convolution is at most CR^2; the constant-kernel double sum is at most CR^4. No compact-support substitution occurs.

Using e_{j,u}<=beta_j^2 zeta_R(u)^2/Lambda_R^2 yields, explicitly,
\[
 J\le C(S2^+)^2{\lambda_R^2\over\Lambda_R^4}(R^{-1}+R^{-2})
 \le C(S2^+)^2{R^3\over\lambda_R^2}.
\]
The far constant term is retained and absorbed for R>=1. Likewise
\[
 T\le C {S2^+\over\Lambda_R^2}{\lambda_R\over R^3}R^2
 \le C S2^+R/\lambda_R.
\]
The same-SQ lower lambda_R gives J<=C_J(S2^+)^2 and T<=C_T S2^+R^-1/2. The plane pair indices sum exactly to (S2^+)^2. Normal separation was discarded before summation, so arbitrary integer heights and coincident/repeated planes are included uniformly. The original source remains centered at its original location; the global bound on s, not a translated source, pays distant planes.

Choose b_*>0 with C_J b_*^2<=1/2. Together with max beta_j/Lambda_R<=1/2, S2^+<=b_* supplies every finite and complete-record premise. Take alpha_j=beta_j/36; then max r_i^+<=1/2, r_i^-=r_i^+/36, exactly QNB's allowable comparison. The physical source, V_R, Lambda_R and height metadata remain unchanged. Applying the constants 112 and20 gives the odd O(S2^+R^-2) and even O((S2^+)^2R^-1) bounds in QAB18.

For any finite M_R>=1, alpha_j=a/sqrt(M_R) gives beta_j=36a/sqrt(M_R) and S2^+=36^2 a^2. A single sufficiently small a, depending only on the fixed SQ/model constants, pays the J budget. Since max beta_j<=36a and Lambda_R>=c sqrt R, the strong per-site condition is eventually uniform in M_R and heights. Thus even a radius-dependent finite number of copies is allowed. The theorem does not use a bound on their count or separation. For spin-independent observed random geometry, condition on the complete ordered list, apply the uniform bound in each fiber and average; the metadata itself has no source information.

## 8. QAB19: the actual common-source hidden sign

Conditional replica interchange preserves q and gives E((X')^2|q)=E(X^2|q). The elementary inequality 2|XX'|<=X^2+(X')^2 therefore proves |d(q)|<=m(q). Conditional expectation through the actual quotient preserves |d_-|<=m_-, while E m_-=1 and E d_-=0.

The normalized forced source densities are f=m+d and g=m-d. If a hidden unbiased sign chooses these two source laws, their common marginal weighting is m. After observation the marginal is m_- times the actual original output, and the hidden sign's conditional mean is d_-/m_- wherever m_->0. Its squared posterior energy is consequently exactly E_actual(d_-^2/m_-), with zero contribution on m_-=0. This verifies the source-weighted probability law as well as the algebra; it is not an expectation under a product allocation reference.

On m_->=1/2 the integrand is at most 2d_-^2. On m_-<1/2, it is at most m_-<=1/2, and the event has probability at most 4E(m_--1)^2. Thus
\[
 \Theta_-\le2Ed_-^2+2E(m_--1)^2.
\]
Mean one identifies the last quantity with Var(m_-). The constants and zero-density convention in QAB19 are correct. QAB18 therefore forces this complete, correctly weighted quotient information to vanish at the stated squared-dose schedule.

This does not transport raw-spin recovery through a noninvertible quotient. The total dose a sqrt(M_R) and its raw-estimator noise scope are compatible with the quoted RLS discussion, but RLS/NDT are not premises of the all-degree or hidden-sign proof. The finite-q hard record and growing S2 regimes remain different experiments.

## 9. Postfreeze GP comparison and actual source reading

After QAB was frozen, root supplied a new published same-unit GP/GPR pair at commit a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33. I fetched, matched the fixed paths, and fully read GP211 and GPR126. This is a bounded postfreeze use/scope comparison, not an additional independent review or an input silently added to QAB.

GP's main is blob d812c92d140002011736b5a371658913ba1a44c7; its complete review is blob6071787dd5e83eba2cf20fb79022d650b621ce78. GP retains the QPI polynomial space, extracts explicit degree constants, preserves an even source-path operator factor kappa, and proves kappa<=C S2/R from the same QT square-envelope and transverse power-three sum. QAB16 shares that existing geometric input and is not credited as a newly discovered critical estimate. GP's growing-degree bounds still expressly exclude the complete posterior and arbitrary continuous quotient estimators.

QAB instead bounds the exact all-degree positive density/source sums under the stronger small-J condition and uses QNB's precision degradation. Its even cost T^2 is different from GP's polynomial A kappa. Consequently QAB's complete quotient conclusion at small fixed S2 is not already the conclusion of the actually read GP theorem, while GP covers increasing S2/growing finite degrees outside QAB's full-posterior range. Neither comparison proves priority across unexamined repository or literature sources. GP's report and author freeze packet were not fetched; their contents or times are not inferred from the two read files.

New full proof-source reading in this task is DL260/DLR160 and postfreeze GP211/GPR126, 757 LF, besides both QAB objects totaling397 LF. Exact QNB190/260 plus my QNB review150/meta250, and PAI204/PAIR112/QPI233/QPIR125 were completely read in the immediately preceding QNB task and retained with their verified identities. I reused that exact reading, rather than claim another fresh full reading. No new external primary paper was opened for QAB; the required root inequalities were reconstructed from the entire DL proof and complete review, with ordinary switching/GKS ancestry retained at that scope. All actual identities and limitations are in the companion.

**Final verdict: PASS, zero mandatory revisions.** The original source law, true denominator, all-degree factorials, odd/even constants, full-plane costs and hidden-sign weighting are paid. The result covers the specified small squared-dose regime, with the weaker even T^2 budget. It neither proves a general A exp(CB_e) estimate nor gives a native positive floor or resolves the original critical conformal-limit problem. Only this new review and metadata are created as orphan blobs; all author/peer objects and repository paths, trees, commits, refs and Forum remain untouched.
