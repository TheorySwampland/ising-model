# Complete quintic Binder control on the existing SQ scales

2026-10-08 UTC. Ising 3.3.3. Original derivation: native/reflection investigator. Reconstruction and complete proof verification: coordinator/root. This is a new, self-contained reconstruction of the previously fully read BQ manuscript. Its [new complete non-author review](review-square-root-scale-binder-quintic.md) passed; root also completely checked the saved review. The [frozen source and recovery record](../input/sq-quintic/reconstruction-source.json) preserve this newly reconstructed version and its exact review identity.

**Recovery record.** After the execution service recovered, scratch had reverted to an earlier snapshot. The original BQ author (28121 bytes / 418 LF lines, SHA-256 e142396c60499ed745d3c4ef6a41a5ba9deb7837260f4b80384e7c0db99bcd24, blob 2b85a4c9dedf072da23f2b1561106607a7c14aa8) and its complete mixing review (21183 bytes / 190 LF lines, SHA-256 396a7fda74cf2346475e7754cc2b066abdc5a25c11491ee47ffd6336e3734775, blob f48cb70b6a23ce716ed5e8d179c55b29951eca90) were no longer available in the recovered filesystem. They had both been read completely and their mathematics independently reconstructed before the outage. Those identities are historical records, not claims of present byte recovery. This text is newly written and receives its own identity and review. The numbering BQR distinguishes this presentation from the old BQ1–40. Published batches 40 and 41 were recovered byte for byte from GitHub; no peer was changed.

The result keeps the original critical free nearest-neighbor spin law, complete Gaussian source and complete rational Bernoulli mask. It controls the entire degree-at-most-five gain above the entire linear optimum. No positive Binder amplitude or full-posterior approximation is claimed.

## 1. Actual experiment and theorem

In the prescribed infinite critical zero-field free state on Z³, set
\[
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
X=\sum_xw_x\sigma_x,\quad F_x=E[X\sigma_x],\quad
\lambda=F_0,\quad V=EX^2,
\quad D=-\kappa_4(X),\quad \delta=D/(2V^2).
\tag{BQR1}
\]
Let \(G(x-y)=E\sigma_x\sigma_y\), \(U_4=-\kappa_4\ge0\), and \(K_6=\kappa_6\). Formal labels are retained even when physical sites coincide. No pointwise sign of \(K_6\) is used. The positive all-equal fourth terms and \(EX^4\ge V^2\) imply \(0<\delta\le1\).

The independent observation probabilities are exactly
\[
\pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda},
\qquad B=\{x:\xi_x=1\}.
\tag{BQR2}
\]
The mask is independent of spins and all absence flags remain known. At fixed \(R,\alpha\), \(\sum\pi_x\le\alpha W/\lambda<\infty\), so \(B\) is almost surely finite. Write \(P_{d,B}\) for the spin-\(L^2\) projection onto all raw monomials of degree at most \(d\) on the complete realized mask. Coefficients can depend on that whole mask. Define
\[
\Delta_{51}=E_B(\|P_{5,B}X\|^2-\|P_{1,B}X\|^2),\qquad
\omega(t)=t^{2/3}(1+\log(1/t)),\quad \omega(0)=0.
\tag{BQR3}
\]

Use exactly the existing SQ radii \(R_j=\lfloor n_j/16\rfloor\), after discarding a finite beginning and repetitions. There are constants \(C,\alpha_0\in(0,1]\) and \(R_0\), independent of the choice of positive strength, such that
\[
\boxed{\quad
0\le\frac{\Delta_{51}(R,\alpha)}{\alpha^3V}
\le C\{\delta^{2/3}+\alpha^2\omega(\delta)+R^{-1}\}
\le C\{\omega(\delta)+R^{-1}\}
\quad}
\tag{BQR4}
\]
for every SQ radius \(R\ge R_0\) and every \(0<\alpha\le\alpha_0\). In particular \(\alpha\) may decrease arbitrarily fast. For any fixed \(0<\eta<2/3\), the last bound is at most \(C_\eta(\delta^\eta+R^{-1})\).

This does not assert all real widths, intersection with another prescribed record set, or an intersection with an arbitrary Gaussianizing subsequence.

## 2. Precisely retained proved inputs

The published [SB proof](square-root-scale-binder-cubic.md) and [complete review](review-square-root-scale-binder-cubic.md), at 8811b98e0a1c7f423462d6dcc67bdeb66314c847, give on these same SQ radii
\[
\begin{gathered}
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
0\le F_x\le\lambda,\quad V\asymp W\lambda,\\
(W/\lambda)G(x-y)\le Ck(x,y),\qquad
k(x,y)=\max\{1,[R/(1+|x-y|_\infty)]^{3/2}\},\\
\sup_i\sum_aw_aG(i-a)^2\le CR.
\end{gathered}
\tag{BQR5}
\]
For \(\mu_x=w_x/W\), \(\mu(B_\infty(z,s))\le C(s/R)^3\) when \(s\ge1\), and \(\sup_x\mu_x\le CR^{-3}\), uniformly in the center. The envelope includes the diagonal and is constant at large separation, so no Gaussian source tail is deleted.

The same source gives, with all physical repetitions included,
\[
A_4:=\sum_{x_1,\ldots,x_4}\prod_jw_{x_j}U_4(x_1,\ldots,x_4)^2
\le C\lambda^4,\qquad
E_B\Delta_{3,B}\le C\alpha^3V(\delta^{2/3}+R^{-1}),
\tag{BQR6}
\]
where \(\Delta_{3,B}=\|P_{3,B}X\|^2-\|P_{1,B}X\|^2\).
Here \(A_4\) is the actual SB ordered-MST sum, not an integral omitting repeated sites.

Keep the full original good event
\[
\mathsf G=\{\max_{i\in B}\sum_{j\in B\setminus\{i\}}G(i-j)\le q_0\},
\quad
q_0=1-\eta_0/2<1,\quad \eta_0=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
The credited peer FB factorial estimate is
\[
P(\mathsf G^c)\le C\alpha^3
\{WL^6/\lambda^3+(WL^2/\lambda)e^{-cL}\}
\le C\alpha^3R^{-1},\qquad L=\lceil R^{1/12}\rceil.
\tag{BQR7}
\]
It pays the actual root inclusion probability, two near neighbors or a quadratic far-row remainder. It is valid on one scale tail for all \(0<\alpha\le\alpha_0\). There is no deletion of selected sites and no lower strength floor.

[AP](appell-schur-layer-budget.md), its [independent review](review-appell-schur-layer-budget.md), [QF](full-mask-quintic-budget.md) and [the complete coordinating review](review-appell-quintic-and-degree-response.md), all published at c70adc7864f29793bc1c3332f1f6aed7d625c2b2, supply the finite same-law Appell and full Schur interfaces used in §7. The finite NK pair-avoidance inequality and arbitrary-weight six-matching lemma are proved in [normal-ordered-kernel-notes.md](normal-ordered-kernel-notes.md), finite §§1–3, and reconstructed in QF. Only those finite statements are used; its later conditional planar hypotheses are not imported.

## 3. A positive common-source absolute sixth-cumulant estimate

For a finite positive spin-linear source \(Y=\sum a_x\sigma_x\), weighted multivariate Lee–Yang applies to fields \(h_x=za_x\). Zero weights follow by positive approximation and locally uniform convergence; Hurwitz's identically-zero alternative is excluded by the value one at zero. Spin flip supplies the opposite half-plane. Arbitrary real nonnegative weights require no rationality assumption.

Because \(Y\) is bounded, its even entire MGF \(M\) has exponential order at most one. Writing \(M(z)=H(z^2)\) gives an entire function of order at most \(1/2\), with negative real zeros. Genus-zero Hadamard factorization and \(H(0)=1\) give
\[
M(z)=\prod_j(1+b_jz^2),\qquad b_j>0,\quad
\sum b_j=v/2,\quad \sum b_j^2=d/12,
\]
where \(v=EY^2\), \(d=-\kappa_4(Y)\).
The absence of a nonconstant exponential factor is confined to this bounded-source argument. General limits may have a Gaussian factor.

For three independent draws with weights \(b_j/\sum b\), the union bound for an index collision implies
\[
0\le(\sum b)^3/6-e_3(b)\le(\sum b)(\sum b^2)/2.
\]
Multiply by \(6!=720\) to obtain the repaired scalar estimate
\[
0\le15v^3-EY^6\le15vd.
\tag{BQR8}
\]
Countably many zeros are handled by increasing finite coefficient sums. This has a Gaussian spectator; the withdrawn estimate with a lower actual Ising spectator is not used.

For six formal labels let \(S_6\) be the moment and \(W_6\) its Wick pairing polynomial. The moment-cumulant identity is
\[
K_6=T_6-(W_6-S_6),\qquad
T_6=\sum_{\{i,j\}}G_{ij}U_4(\{1,\ldots,6\}\setminus\{i,j\}).
\tag{BQR9}
\]
There are fifteen pairs. The coefficient is checked by
\(\sum_{\{i,j\}}G_{ij}W_4(\mathrm{rest})=3W_6\).
Finite switching's pairing recursion gives \(W_6-S_6\ge0\), and \(T_6\ge0\). Separate leaves attached to coincident marks, followed by infinite leaf couplings, retain these statements with all physical coincidences while leaving the original parent-spin marginal unchanged.

Sum every label against the same nonnegative coefficient array. The two positive sums in BQR9 are \(15vd\) and \(15v^3-EY^6\). Hence, after fixed-source free exhaustion and then summable-source removal,
\[
\sum_{x_0,\ldots,x_5}\prod_{j=0}^5w_{x_j}|K_6(x_0,\ldots,x_5)|
\le30VD.
\tag{BQR10}
\]
No pointwise sign for \(K_6\), and no polarization of an unsupported mixed scalar inequality, occurs here.

For a five-label feature define
\[
A(S)=\sum_xw_x|K_6(x,S)|,\qquad a(S)=W^2A(S)/\lambda^3.
\]
Then
\[
\int a\,d\mu^5=
\frac{\sum_{x_0,\ldots,x_5}\prod_jw_{x_j}|K_6|}{W^3\lambda^3}
\le C\delta.
\tag{BQR11}
\]
The absolute value must stay inside the root fold; otherwise this expression would not control the later outside regression-index mean.

## 4. A four-edge path tail and its endpoint logarithm

For each forbidden matching edge, apply the finite absolute NK bound, multiply by the positive root weight and sum the root, and only then minimize over forbidden edges. Each matching has its root edge replaced by \(F_i\). The arbitrary nonnegative six-matching square lemma applies to these weights. A pair of edge-disjoint matchings has a six-cycle as union; deleting the source root leaves a four-edge path on the five feature labels. Using \(F_iF_j\le\lambda^2\) and BQR5 gives
\[
a(S)^2\le C\sum_{\text{four-edge paths on five labels}}
                 \prod_{\text{path edges }ij}k(i,j).
\tag{BQR12}
\]
This is a positive finite graph bound after folding; it does not interchange a signed root sum and absolute value.

The conditional one-edge tail satisfies
\(\mu\{k(x,\cdot)>t\}\le Ct^{-2}\) for \(t\ge1\), uniformly in the anchor.
Indeed the event forces a ball of radius \(R\,t^{-2/3}\), up to a fixed constant; when that radius is less than one it is empty, so lattice atoms are covered.

For a product \(Z_j\) of \(j\) tree edges, condition on a leaf. All factors are at least one, so
\[
P(Z_j>t)\le P(Z_{j-1}>t)
 +Ct^{-2}E[Z_{j-1}^2;Z_{j-1}\le t].
\tag{BQR13}
\]
Induction and truncated layer cake yield
\(P(Z_j>t)\le C_jt^{-2}(1+\log t)^{j-1}\).
For the finitely many paths in BQR12 this gives
\[
P(a>t)\le Ct^{-4}(1+\log t)^3,\qquad
E[a^2;a>M]\le CM^{-2}(1+\log M)^3.
\]
Also \(E[a^2;a\le M]\le CM\delta\), by BQR11.
For small \(\delta>0\), choose
\(M=\delta^{-1/3}(1+\log(1/\delta))\).
Each term is at most \(C\omega(\delta)\). The uniform second moment covers bounded \(\delta\); positivity covers \(\delta=0\). Thus
\[
A_5:=\sum_{i_1,\ldots,i_5}\prod_{j=1}^5w_{i_j}
                   A(i_1,\ldots,i_5)^2
\le CW\lambda^6\omega(\delta).
\tag{BQR14}
\]
The single logarithm is retained.

## 5. Full six-label square sum and all inside-feature contacts

We also need
\[
A_6:=\sum_{x_0,\ldots,x_5}\prod_{j=0}^5w_{x_j}K_6(x_0,\ldots,x_5)^2
\le C\lambda^6.
\tag{BQR15}
\]
NK bounds the square by finitely many six-cycles. Here is a direct uniform lattice proof of the required cycle integral.

The row integral of \(k\) is bounded. Splitting into the two endpoint balls, a comparable-distance region and dyadic annuli gives
\[
\int k(x,z)k(z,y)\,d\mu(z)
\le C\{1+\log_+[R/(1+|x-y|_\infty)]\}.
\tag{BQR16}
\]
For separation between two and \(R\), in each endpoint ball one factor is bounded by the separation while the other is locally integrable; the powers of that separation cancel. The comparable-distance region costs a constant. Each annulus up to \(R\) costs a constant, giving the logarithm. For separation at most two, the innermost atom costs \(O(R^3)O(R^{-3})\), and the remaining annuli give the same logarithm. For separation at least \(R\), split the endpoint balls and their complement: respectively the other factor or both factors are bounded, so the row bound applies. All centers, including those far in the Gaussian tail, are covered.

The square of the right side of BQR16 is uniformly integrable under \(\mu^2\), since each bin of radius \(s\le R\) has mass at most \(C(s/R)^3\), including the atomic innermost bin. On any finite cutoff define the symmetric matrix
\(K_{xy}=\sqrt{\mu_x}k(x,y)\sqrt{\mu_y}\).
Schur gives \(\|K\|\le C\) and BQR16 gives
\(\operatorname{Tr}K^4=\|K^2\|_{\rm HS}^2\le C\).
Real eigenvalues then give
\(\operatorname{Tr}K^6\le\|K\|^2\operatorname{Tr}K^4\le C\).
No positive semidefiniteness of \(K\) is assumed. Positive cycle sums pass monotonically through increasing cutoffs. Restoring the six factors \(\lambda/W\) and the six weights proves BQR15.

For a repeated source site inside a distinct five-site feature, differentiate
\(\partial_i^2\log Z=1-(\partial_i\log Z)^2\)
four more times at zero. Only the odd 1+3 splits survive, in both orders:
\[
K_6(i,i,j,k,l,m)
=-2\sum_{a\in\{j,k,l,m\}}G(i,a)\,
 \kappa_4(i,\{j,k,l,m\}\setminus\{a\}).
\tag{BQR17}
\]
Squaring this finite sum and then the sum over its possible repeated source site, keep the assigned five feature weights and enlarge only nonnegative index sums. It follows that
\[
\begin{split}
A_{\rm in}
&:=\sum_{|S|=5}\prod_{i\in S}w_i
       \big(\sum_{i\in S}|K_6(i,S)|\big)^2\\
&\le C\sum_iw_i
 \big(\sum_aw_aG(i,a)^2\big)
 \big(\sum_{j,k,l}w_jw_kw_lU_4(i,j,k,l)^2\big)
\le CR\lambda^4 .
\end{split}
\tag{BQR18}
\]
There is one \(w_i\), not two, for the already present source label. Physical repetitions remain in the enlarged \(A_4\) sum.

## 6. Every actual Bernoulli stratum

On each original good mask let \(b=G_B^{-1}F_B\) and
\(Y_1=X-\sum_{i\in B}b_i\sigma_i\).
The coefficients may be signed, but
\[
|b_i|\le\lambda/(1-q_0).
\tag{BQR19}
\]
For a distinct five-site feature \(S\subset B\), the absolute envelope for
\(t_S=\kappa_6(Y_1,S)\) is the sum of \(A(S)\), the outside-index sum
\(\lambda(1-q_0)^{-1}\sum_{\ell\in B\setminus S}|K_6(\ell,S)|\),
and the inside-feature sum with \(\ell\in S\).
Square after splitting into these three pieces. Only then remove the good indicator.

Conditioning on the five feature inclusions leaves every outside bit independent in the original law. For deterministic \(f_\ell\ge0\),
\[
E\Big(\sum_{\ell\notin S}\xi_\ell f_\ell\Big)^2
=\Big(\sum_{\ell\notin S}\pi_\ell f_\ell\Big)^2
 +\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)f_\ell^2.
\]
Thus all four contributions are
\[
\begin{array}{c|c|c}
\text{stratum}&\text{unnormalized bound}&\text{result}\\ \hline
\text{direct source}&(\alpha/\lambda)^5 A_5
   &C\alpha^5V\omega(\delta)\\
\text{outside mean}&\lambda^2(\alpha/\lambda)^7 A_5
   &C\alpha^7V\omega(\delta)\\
\text{same outside index in square}&\lambda^2(\alpha/\lambda)^6 A_6
   &C\alpha^6\lambda^2\\
\text{source already in feature}&\lambda^2(\alpha/\lambda)^5 A_{\rm in}
   &C\alpha^5R\lambda .
\end{array}
\tag{BQR20}
\]
Ordered/unordered finite factors are absorbed into \(C\).
The outside variance has one extra probability, not its square. The inside stratum has just five feature probabilities. A random regression coefficient is never separated from its mask by taking a product of expectations.

Consequently
\[
E_B[1_{\mathsf G}\sum_{|S|=5}t_S^2]
\le C\{(\alpha^5+\alpha^7)V\omega(\delta)
                   +\alpha^6\lambda^2+\alpha^5R\lambda\}.
\tag{BQR21}
\]

## 7. Complete cubic correction and true fifth Schur complement

The original normalized DSS pin influence on each good marginal is bounded by the symmetric covariance matrix off the diagonal, with row and column sums at most \(q_0<1\), including every further pin within that same mask. The rate-one heat-bath maximal coupling contracts expected Hamming distance at rate \(g_0=1-q_0\), and hence gives the finite reversible spectral gap \(g_0\). This works for the original \(q_0\), without a \(q_0\le1/2\) restriction or pruning.

For that same law the formal squarefree Appell coefficients are
\[
A_S=[z_S]\frac{\prod_{i\in B}(1+z_i\sigma_i)}
                       {E\prod_{i\in B}(1+z_i\sigma_i)}.
\]
Their exact half difference is
\(\partial_i A_S=1_{i\in S}A_{S\setminus\{i\}}\).
Squarefree extraction sets the remaining \(z_i\) exponent to zero; the denominator uses fixed original-law moments and is not differentiated as a conditional law. Nonempty coefficients are centered. Iterating Poincaré, counting each degree-\(d\) set \(d\) times at its first step, gives the AP synthesis bound
\[
\Big\|\sum_{|S|=d}c_SA_S\Big\|^2
\le d!g_0^{-d}\sum_Sc_S^2.
\tag{BQR22}
\]
This is an upper bound on a synthesis map, not cross-degree orthogonality.

Put \(u_3=(P_{3,B}-P_{1,B})X\) and \(Y_3=Y_1-u_3\).
Appell fifth features have raw fifth leading terms and lower degrees three and one. The exact generating identity with one auxiliary target is
\(E[Y_1A_S]=\kappa_6(Y_1,S)\).
Since \(Y_3\) is orthogonal to all lower degrees, the actual full response is
\[
r_{5,S}=E[Y_3\sigma_S]
       =\kappa_6(Y_1,S)-E[u_3A_S],\qquad
\sum_{|S|=5}|E[u_3A_S]|^2
\le120g_0^{-5}\Delta_{3,B}.
\tag{BQR23}
\]
The last inequality is the adjoint of BQR22. It retains the entire cubic correction, including the cross matrix in peer FS. The complete same-mask closure was published in AP/QF/FI; it is not newly attributed to this reconstruction.

DS bounds the genuine fifth Schur complement after eliminating every lower raw degree by \(c_*^5I\), where \(c_*=2^{-7}e^{-12\beta_c}\). Therefore
\[
\Delta_{5,B}:=\|P_{5,B}X\|^2-\|P_{3,B}X\|^2
\le2c_*^{-5}\{\sum_{|S|=5}t_S^2
                  +120g_0^{-5}\Delta_{3,B}\}
\quad\text{on }\mathsf G.
\tag{BQR24}
\]
Even lower degrees are included in the Schur quotient; they are orthogonal to the odd target. No raw full-Gram lower bound is substituted.

## 8. Combination and ordered limits

On a bad mask the entire increment satisfies \(0\le\Delta_{3,B}+\Delta_{5,B}\le V\). Pay this cost once. On good masks use BQR21 and BQR24, and enlarge the good cubic part by its established unconditional bound:
\[
\Delta_{51}\le
 C\{E_B\Delta_{3,B}+(\alpha^5+\alpha^7)V\omega(\delta)
                      +\alpha^6\lambda^2+\alpha^5R\lambda\}
 +VP(\mathsf G^c).
\tag{BQR25}
\]
By BQR5 and \(\alpha\le1\),
\[
\frac{\alpha^6\lambda^2}{\alpha^3V}
\le C\alpha^3\lambda/W\le CR^{-1},\qquad
\frac{\alpha^5R\lambda}{\alpha^3V}
\le C\alpha^2R/W\le CR^{-2}.
\tag{BQR26}
\]
The direct and mean terms give \(C\alpha^2\omega(\delta)\).
BQR6–7 now prove BQR4 with one threshold independent of positive strength.

First fix a finite magnetic support and finite observation window, then exhaust containing free outer boxes. The mask probabilities and sufficient good rule continue to use the original infinite covariance; finite free covariance domination makes that rule valid for the finite DSS/gap arguments. Fixed-site moments converge, and finite energy keeps the limiting finite Gram matrices nonsingular. The finite Lee–Yang/current/Appell/Schur identities therefore pass to the prescribed state.

Next remove the magnetic cutoff at fixed width and observation window. Its deterministic \(\ell^1\) coefficient tail controls \(X\) in every \(L^p\); projections are contractions. Nonnegative tensor sums converge monotonically, with the bounded moments identifying the scalar sums. Gaussian convolution, translation invariance and the SQ spatial lower bounds are used only after this infinite-state passage, not in arbitrary finite free boxes.

Finally couple increasing observation windows to the one full independent mask. Its realized finite set, good event and complete polynomial spaces eventually stabilize. Projection gains are bounded by \(V\), so dominated convergence needs no moment bound on individual random optimizing coefficients. Only afterward does \(R\) increase along the fixed SQ sequence. There is no uncontrolled simultaneous outer-box/scale limit. Deterministic rescaling of \(X\) scales gains and \(V\) equally and preserves \(\delta\), while the mask calibration remains BQR2.

## 9. Sources, exact attribution and the parallel cubic result

The bounded positive-source scalar mechanism is credited to the repaired Lee–Yang chain, especially peer 3.3.4's [gaussian-detection-repair.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) and its review, whose 174/224 lines were completely read. Only the scalar product, coefficient estimate and fixed-source passages are premises. Its later field conclusions are not freshly adopted here.

Primary scope was directly rechecked in [Fröhlich–Rodriguez, arXiv:1205.6643v1](https://arxiv.org/pdf/1205.6643), Theorem 1/(2.1)–(2.4), PDF page 3: the even Ising two-atom prior has all required Gaussian-tail integrals and its Laplace transform is zero-free in the positive half-plane. [Newman–Wu's published paper](https://link.springer.com/article/10.1007/s00220-019-03453-0), §1's weighted Ising statement and Proposition 13 with its product proof, was directly read. No whole-paper reading or inaccessible arXiv version is claimed. Its general Gaussian exponential factor is compatible with the bounded-source proof above.

The finite current normalization/switching was directly reopened in ADC arXiv:1912.07973v4 §§3.1–3.2. Finite NK §§1–3 and peer contact-removal's finite §1 were reconstructed; no higher-dimensional scaling theorem or later planar premise is imported. SQ/SB, Gaussian source bounds, DS, normalized DSS and FB keep the explicit earlier primary/review scopes recorded in [the batch 40 source audit](../input/sq-energy-source-audit.md) and [batch 41 source audit](../input/quintic-chain-source-audit.md). Those published source ledgers and proofs were recovered exactly. Hash recovery does not replace mathematical reading.

Peer 3.3.1's [FS at 79d34fb4](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-residual-six-point-budget.md) and its complete review (347/197 lines) were fully read. Its publicly earlier root-cut/direct-six-point mechanism and own NK independent derivation are both credited. The additional complete-cubic-correction closure is the already published AP/QF/FI result.

The same parent commit already contained peer [BR](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bulk-cubic-budget-on-plane-records.md) and its review, fully read at 337/140 lines. BR proves the complete cubic \(2/3\) Binder bound for its abstract \(H_m/H_N\le C\sqrt{m/N}\) scales and also fixed nonnegative compact smooth targets under the unchanged Gaussian mask. This peer result was public in the actual parent of SB's batch 40 publication. SB has no first-publication claim for the shared exponent and all-positive-strength range.

The selectors need not be identified as lists. On the existing SQ radius \(R=\lfloor n/16\rfloor\), with \(h=q(n)\), the SQ envelope and axial monotonicity give
\[
H_m\le Ch(R+1)^{3/2}\sqrt{m+1},\qquad
H_R\ge ch(R+1)^2,\qquad
H_m/H_R\le C\sqrt{m/R}\quad(1\le m\le R).
\tag{BQR27}
\]
Thus SQ satisfies BR's abstract regularity hypothesis. This does not assert intersection of two independently prescribed strict-record lists. BR's compact-target comparison uses its stated positive-cone PC input and a recomputed target regression; optimal increments are not ordered from pointwise source domination. No compact-target quintic theorem is asserted in BQR4.

The old BQ exact checker and saved rational outputs had also been fully read before rollback: a three-site path checked 729 six-label and 243 repeated-contact tuples. That historical calibration is not used as proof, and the missing checker is not represented as currently archived. Every estimate in this reconstruction is justified above from named proved inputs.

## 10. What this advances, and what remains

The new mathematical content relative to the published AP/QF chain is the same-source absolute sixth budget, its SQ logarithmic endpoint interpolation, the six-cycle/contact integrals and their passage through the complete fifth projection. It gives an actual-model Binder-sensitive upper bound on the original SQ sequence.

If \(\delta_R\to0\) there, the normalized complete quintic gain vanishes for every allowed positive strength schedule. The proof supplies neither a positive gain nor a positive lower Binder amplitude. It does not control the sum over unbounded degrees, the full posterior, CP17, fixed-power full-grid convergence, or full special conformal covariance. The arbitrary fixed-odd-degree candidate and the full erasure/Gaussian posterior-energy comparison are separate manuscripts with their own review chains; neither is a premise here. The original joint problem remains unresolved.

