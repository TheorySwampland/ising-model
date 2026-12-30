# Infinitesimal erasure gain and an exact three-pin Binder criterion

Research date: 2026-10-08. Unit Ising 3.3.2. New author manuscript and read-only research memorandum by branch_energy_audit. The direction arose while examining the actual Ising 3.3.4 complete small-strength erasure theorem and Ising 3.3.3 finite-energy channel sandwich. Root requested the impact check and subsequently required explicit finite-energy, triple-variance, multiplicity and limit-order checks; the complete derivation below is this author's work. This text is not its own nonauthor review. No remote write, numerical experiment, checker replay or change to an earlier frozen manuscript was made in preparing it. A positive three-pin energy floor remains unproved. The no-write statement describes preparation of the raw freeze. A subsequent complete raw review was independently frozen by occupied_proof_review. See the [complete non-author review and canonical binding](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-infinitesimal-erasure-three-pin-energy.md) and [batch49 source index](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch49-source-index.json). Root's direction, finite-energy, multiplicity and limit-order checks are contributor-side work, not a second non-author review.

## 1. Original experiment and main conclusion

At a fixed scale R, keep the original critical free nearest-neighbor zero-field spin law on Z^3 and the full positive Gaussian magnetic source
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad X=\sum_iw_i\sigma_i,\quad
 W=\sum_iw_i,\quad F_i=E[X\sigma_i],\quad \lambda=F_0,
 \quad V=EX^2,\quad D=-\kappa_4(X)=2\delta V^2.
 \tag{TP1}
\]
This is not a variance-normalized target. All sums are over the original lattice, including repeated physical labels where indicated. The source is absolutely summable at every fixed R. The adopted actual-source bound is F_i<=lambda, while lambda>=1 uses w_0=G(0,0)=1. The further comparisons V comparable to lambda W and lambda/W<=C/R will be used only on the declared SQ scales below. The convolution bound refers to the actual full Gaussian source. We do not claim that the center maximizes F in an arbitrary induced finite domain or edge-hole graph.

Choose the original independent rational mask, with all absence flags retained,
\[
 q_i=w_i/\lambda,\quad Q=\sum_iq_i=W/\lambda,\quad
 \pi_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},\quad
 B=\{i:\xi_i=1\},\qquad \alpha>0.
 \tag{TP2}
\]
The mask is independent of the spins and is finite almost surely at each fixed R,alpha. For a deterministic finite set T, let P_T be the spin-L^2 projection onto its complete linear span {sigma_i:i in T}, allowing all these coordinates. Define
\[
 \Delta_T=\|E[X\mid\sigma_T]\|_2^2-\|P_TX\|_2^2,\qquad
 A_E(R,\alpha)=\frac{E_B\Delta_B}{\alpha^3V},
\]
\[
 K_3(R)=\frac1{\lambda^3 V}
       \sum_{i<j<k}w_iw_jw_k\Delta_{\{i,j,k\}}.
 \tag{TP3}
\]
A fixed enumeration of lattice sites gives the notation i<j<k; every unordered triple of distinct sites appears once. The complete linear subtraction, source, spin law and mask are exactly those of the peer EC experiment. In particular, K_3 is a deterministic scalar of three-spin conditional laws, not a current-law conditional moment or a new ensemble.

The first result is the exact all-strength error bound
\[
 \boxed{\quad
 -\frac{\alpha Q^4}{6}\le A_E(R,\alpha)-K_3(R)
 \le\frac{\alpha Q^4}{24},\qquad \alpha>0.
 \quad}
 \tag{TP4}
\]
Hence K_3(R)=lim_{\alpha downarrow0}A_E(R,\alpha) at each fixed scale. No rate restriction on alpha is needed for TP4, although the bound is useful only when alpha Q^4 is small.

The second result is a direct fourth-signal lower bound. Put r=V/(lambda W). A model-dependent finite-energy constant C_0 gives
\[
 \boxed{\quad
 K_3(R)\ge\frac{r^3}{6}
       \left(2\delta-\frac{C_0\lambda^2}{V}\right)_+^2 .
 \quad}
 \tag{TP5}
\]
Its proof uses only finite energy, the complete odd basis on three spins, the repeated-label fourth identity and nonnegativity of U_4=-kappa_4. It does not use a native Binder floor, the CG/CM complete-mask lower theorem, or a sixth/higher Ursell sign.

On the existing SQ radii, the actual EC7 direct complete-erasure upper theorem, followed by the fixed-R alpha limit, gives
\[
 \boxed{\quad
 c(\delta_R-C/R)_+^2
 \le K_3(R)\le C(\delta_R^{2/3}+R^{-1}).
 \quad}
 \tag{TP6}
\]
Constants may differ from line to line and are independent of R on this same SQ tail. This yields the precise equivalent remaining gates
\[
 \delta_R\longrightarrow0\quad\Longleftrightarrow\quad K_3(R)\longrightarrow0,
 \qquad
 \liminf_R\delta_R>0\quad\Longleftrightarrow\quad\liminf_R K_3(R)>0.
 \tag{TP7}
\]
The equivalences hold along any subsequence of the prescribed SQ radii. Neither alternative has been established by this note. The lower inequality in TP6 permits delta to vanish.

## 2. Exact rational-mask expansion

This section only needs a spin-flip invariant law, an odd target X in L^2, V=EX^2>0, and summable nonnegative deterministic q_i. The target need not yet be the Gaussian source. The complete mask-linear projection satisfies 0<=Delta_T<=V for every finite T. Moreover
\[
 \Delta_T=0\qquad\hbox{if }|T|\le2.
 \tag{TP8}
\]
Indeed E[X|sigma_T] is an odd function under simultaneous spin flip. For one or two binary coordinates, every odd function is linear in those coordinates. For an empty set it is zero. This is equality with the entire mask-linear space, not with some fixed linear predictor.

Let
\[
 Z_{\rm mask}(\alpha)=\prod_i(1+\alpha q_i),\qquad
 p_\varnothing=Z_{\rm mask}(\alpha)^{-1}.
\]
The product is finite and nonzero, since its logarithm is at most alpha Q. For every specified finite set T the original independent mask has exactly
P(B=T)=p_\varnothing alpha^{|T|} product_{i in T}q_i.
Define
\[
 a_k=\frac1V\sum_{|T|=k}q_T\Delta_T,\qquad
 0\le a_k\le e_k(q)\le Q^k/k!.
\]
Tonelli and TP8 therefore give the exact positive series
\[
 A_E(\alpha)
 =p_\varnothing\sum_{k\ge3}\alpha^{k-3}a_k
 =p_\varnothing\left(a_3+\sum_{k\ge4}\alpha^{k-3}a_k\right).
 \tag{TP9}
\]
At the Gaussian source normalization, a_3 is precisely K_3 in TP3. The series is finite at every positive alpha; no spin-count or current-count truncation is involved.

For the lower side of TP4, use the nonnegative remainder and
1-p_\varnothing=P(B nonempty)<=sum_i pi_i<=alpha Q:
\[
 A_E-a_3\ge-(1-p_\varnothing)a_3\ge-\alpha Q^4/6.
\]
For the upper side, drop the nonpositive term (p_\varnothing-1)a_3. The higher-mask remainder is bounded by
alpha^{-3}P(|B|>=4), since Delta_B<=V. Independent bits give
\[
 P(|B|\ge4)\le E\binom{|B|}{4}
 =\sum_{|T|=4}\pi_T
 \le\frac{(\sum_i\pi_i)^4}{24}
 \le\frac{\alpha^4Q^4}{24}.
 \tag{TP10}
\]
This proves the upper side without an exponential factor. All arguments hold for the full countable mask by monotone convergence of factorial sums and the convergent product. The positive series also shows that A_E(alpha)/p_\varnothing(alpha) is increasing, but not that A_E itself is increasing after its alpha^3 normalization. No such extra monotonicity is used.

## 3. Complete three-spin odd projection and finite energy

First take a finite zero-field pair-ferromagnetic graph with a uniform incident coupling bound sum_j J_ij<=J_*. In the critical cubic application J_*=6 beta_c, including every finite free outer box. This is the only source of the uniform constants below. They are not constants uniform over arbitrary unbounded-degree graphs.

Let
\[
 \epsilon_*=(1+e^{2J_*})^{-1},\qquad k_*=8\epsilon_*^3>0.
 \tag{TP11}
\]
Every one-site conditional probability given all other spins is at least epsilon_*. Conditional probabilities given fewer spins obey the same bound by conditional averaging. Successively pinning three different sites therefore gives mu_T(epsilon)>=epsilon_*^3 for every one of their eight sign configurations.

For T={i,j,k}, the four odd functions
sigma_i,sigma_j,sigma_k,P_T^{(3)}=sigma_i sigma_j sigma_k
are orthonormal under independent uniform signs. Thus their actual Gram matrix is at least k_* times the identity. In particular the three-spin covariance G_T is positive definite. Set
\[
 t_T=(G_{jk},G_{ik},G_{ij})^{\mathsf T},\quad
 H_T=P_T^{(3)}-t_T^{\mathsf T}G_T^{-1}\sigma_T,\quad
 \rho_T=E H_T^2=1-t_T^{\mathsf T}G_T^{-1}t_T,
\]
\[
 b_T=G_T^{-1}F_T,\qquad h_T=E[XH_T].
 \tag{TP12}
\]
The order of coordinates is (i,j,k). The same finite-energy lower bound applied to P_T^{(3)} minus any linear combination proves rho_T>=k_*; projection contraction gives rho_T<=1.

The full space of odd functions on three binary spins has dimension four, spanned by the displayed functions. The orthogonal complement of the complete linear space inside this odd space is exactly the one-dimensional span of H_T. Since the full conditional mean E[X|sigma_T] is odd, its improvement over the complete linear predictor is exactly
\[
 \boxed{\quad
 \Delta_T=\frac{h_T^2}{\rho_T},\qquad
 k_*\le\rho_T\le1,\qquad
 h_T^2\le\Delta_T\le k_*^{-1}h_T^2.
 \quad}
 \tag{TP13}
\]
The scalar is not just a trial lower bound. If one considers a different law without the positive finite-energy assumption and rho_T=0, then H_T=0 in L^2 and h_T=0; the same odd-basis argument gives Delta_T=0. The quotient is then interpreted as zero. That degenerate case does not arise in the admitted cubic law or its finite free boxes.

For the source application assume 0<=w_i<=1, lambda>=1 and 0<=F_i<=lambda. In an arbitrary finite graph lambda may be any normalizer satisfying these bounds; it need not equal its center response. From G_T>=k_*I,
\[
 |b_{T,\ell}|\le\|b_T\|_2
 \le k_*^{-1}\|F_T\|_2\le C_b\lambda,
 \qquad C_b=\sqrt3/k_*.
 \tag{TP14}
\]
This bound holds for all triples, including adjacent sites; it uses no sparse-mask good event or separation scale.

Write U(a,b,c,d)=-kappa_4(sigma_a,sigma_b,sigma_c,sigma_d)>=0 and U_X(i,j,k)=sum_x w_x U(x,i,j,k). Expanding the fourth moment and using the exact complete linear normal equations gives
\[
 h_T=-U_X(i,j,k)
      +\sum_{\ell\in T}b_{T,\ell}U(\ell,i,j,k).
 \tag{TP15}
\]
One can check every pairing directly: E[X sigma_i sigma_j sigma_k]=F_T^{\mathsf T}t_T-U_X; the corresponding repeated-source vector is
(G_T-I)t_T=(2G_{ij}G_{ik},2G_{ij}G_{jk},2G_{ik}G_{jk})^{\mathsf T}.
Since b_T^{\mathsf T}G_T=F_T^{\mathsf T}, subtracting b_T^{\mathsf T}t_T yields TP15. In particular
U(i,i,j,k)=2G_{ij}G_{ik}, including all coincidences in this identity. This is an exact fourth-moment calculation, not a sign assumption on sixth or higher cumulants.

## 4. Ordered signal contraction and all constants

Initially use finite source support, so every sum in this section is finite. The same estimates pass to a positive summable source by Tonelli or absolute bounds. Recall
\[
 D=\sum_{i,j,k}^{\rm ordered}w_iw_jw_kU_X(i,j,k),\qquad
 V=\sum_iw_iF_i.
 \tag{TP16}
\]
The sum includes repeated feature labels. Its missing-feature-collision part after restricting to distinct i,j,k is nonnegative. Bound its union of three pair equalities separately. For the equality i=j the sum is exactly
\[
 \sum_{i,k}w_i^2w_k U_X(i,i,k)
 =2\sum_{i,k}w_i^2w_k F_iG_{ik}
 =2\sum_iw_i^2F_i^2.
\]
Using w_i<=1 and F_i<=lambda, the three collision classes therefore cost at most
6 sum_i w_i^2F_i^2<=6 lambda V.
Coincidences counted more than once only enlarge this nonnegative upper bound. The hidden source label x inside U_X is never omitted.

For the regression correction in TP15, each triple contributes three possible repeated linear legs. Use TP14, the exact repeated-label identity and nonnegative two-point correlations. Extending the distinct feature restrictions only increases the resulting absolute upper sum:
\[
 \begin{split}
 \left|
 \sum_{i,j,k\ {\rm ordered,\ distinct}}w_iw_jw_k
       \sum_{\ell\in\{i,j,k\}}b_{T,\ell}U(\ell,i,j,k)
 \right|
 &\le6C_b\lambda\sum_iw_i
             \left(\sum_jw_jG_{ij}\right)^2\\
 &\le6C_b\lambda^2 V .
 \end{split}
 \tag{TP17}
\]
No coefficient b is assumed nonnegative. The factor 6 is the three choices of the repeated leg times the exact factor 2 in U(i,i,j,k); the surrounding sum is ordered throughout.

Combining the two errors, and using lambda>=1 only to bound lambda V by lambda^2 V, proves
\[
 \sum_{i,j,k\ {\rm ordered,\ distinct}}w_iw_jw_k h_{\{i,j,k\}}
 =-D+E,\qquad
 |E|\le C_0\lambda^2V,\quad C_0=6(1+C_b).
 \tag{TP18}
\]
Every unordered triple has six distinct permutations, and h_T is symmetric as a set-defined projection residual. Hence its weighted unordered signal is (-D+E)/6, not (-D+E) or half that number.

Let e_3(w)=sum_{i<j<k}w_iw_jw_k<=W^3/6. If e_3(w)>0, weighted Cauchy--Schwarz and rho_T<=1 give
\[
 \begin{split}
 K_3
 &\ge\frac1{\lambda^3V}
         \sum_{i<j<k}w_iw_jw_k h_T^2\\
 &\ge\frac{(D-C_0\lambda^2V)_+^2}{36\lambda^3V e_3(w)}
 \ge\frac{(D-C_0\lambda^2V)_+^2}{6\lambda^3V W^3}\\
 &=\frac{r^3}{6}
     \left(2\delta-C_0\lambda^2/V\right)_+^2.
 \end{split}
 \tag{TP19}
\]
The last equality uses D=2delta V^2 and r=V/(lambda W) exactly. If e_3(w)=0, there are fewer than three positive source sites. The ordered distinct sum in TP18 is zero, so D<=C_0lambda^2V; both the positive-part lower bound and K_3 are zero. This covers that degeneracy without dividing by zero.

This proves TP5 in its finite generality under the declared bounds. No native-capacity theorem, full-mask trial variance calculation or complete-channel comparison is an input. In the actual Gaussian critical state, lambda>=1 comes from the origin as stated in Section 1. The proof never substitutes the center response of a changing finite domain for that fixed normalizer.

## 5. Fixed-scale completion, the EC upper input and the SQ schedule

The lower proof first holds in finite free boxes with a finite positive source cutoff containing the origin. For the passage one may keep the original infinite-state lambda_R as normalizer. Finite ferromagnetic two-point domain comparison and the positive source imply every finite F_i is at most the full infinite F_i and hence at most lambda_R; lambda_R>=1 independently of the box. There is no need to assert a center maximum in those boxes or in any edge-hole graph.

At fixed R, fix a source support and a triple, take the free outer-volume limit, and then restore the full source by its deterministic ell^1 tail. Finite pin probabilities have the common lower bound epsilon_*^3, so the triple Gram inverse and rho_T quotient converge continuously. The finite target converges uniformly, hence in L^2. Finally, the sum over all triples is dominated by w_iw_jw_k V and sum w_iw_jw_k<infinity. The fourth source sums are also bounded absolutely by a constant times W^4, and the estimates TP16--19 remain valid. These arguments yield the original infinite-state K_3 at each fixed scale before any alpha or R limit.

The rational-mask argument of Section 2 can then be applied directly in that infinite state. The complete mask is almost surely finite. Restoring observation windows with that same pre-sampled mask eventually restores the whole realized mask; the energies are bounded by V. Thus its full-record definition matches TP9. No uniform outer-volume convergence rate, infinite noise construction or exchange of scale and volume limits is used.

The adopted peer theorem is precisely [EC7](https://github.com/TheorySwampland/ising-model/blob/dd70b5ff722943fa9dcd1403bbd2a0a884439138/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/erasure-complete-small-strength-batch14.md) of erasure-complete-small-strength-batch14.md: on its original SQ radii, for all sufficiently large R and all 0<alpha<=R^{-3/4},
\[
 A_E(R,\alpha)\le C(\delta_R^{2/3}+R^{-1}).
 \tag{TP20}
\]
Its constant and scale threshold do not depend on how small alpha is. It concerns the exact source, rational mask, complete posterior and complete mask-adaptive linear space used here. This is the new direct EC theorem, not its later EC8/US high-degree Gaussian combination.

For each such fixed R, let alpha decrease to zero in TP4 while keeping Q_R finite. The error alpha Q_R^4 tends to zero, so TP20 proves the upper side of TP6. No growing degree or alpha-dependent comparison error is divided through in this passage. TP5 together with r_R>=c>0 and lambda_R/W_R<=C/R gives its lower side. The native SQ floor delta_R>=cR^{-1/2} appearing in the peer EL combination is not needed for either implication in TP7.

There is a second, distinct limit statement. On these SQ scales, W_R<=CR^3 and lambda_R>=cR^{3/2}, so Q_R<=CR^{3/2}. For the prescribed positive schedule alpha_R=R^{-7}, TP4 yields
\[
 |A_E(R,R^{-7})-K_3(R)|\le C R^{-1}.
 \tag{TP21}
\]
For all R>=1 this schedule also lies in the EC7 interval. TP21 is derived from a quantitative all-strength estimate at each R; it is not obtained by silently substituting a moving R into an unquantified fixed-R limit. More generally any prescribed schedule with alpha_R Q_R^4->0 has vanishing absolute difference. Extremely small strengths are admissible because the complete experiment and its alpha^3 normalization were retained exactly.

For explicit directions in TP7, TP6 implies
delta_R<=C/R+C sqrt(K_3(R)),
whereas delta_R->0 forces K_3(R)->0 by its upper bound. A uniform positive delta floor eventually pays the O(1/R) subtraction in the lower bound and gives a positive K_3 floor. Conversely a positive K_3 floor in the upper bound forces a positive delta floor after its O(1/R) error is absorbed. TP21 also makes the single prescribed rare-mask schedule an equivalent vanishing/positive-floor test. None of these equivalences supplies the missing positive floor itself.

## 6. What the fresh peer inputs do and do not bridge

The actual EC small-strength proof supplies new uniformity that is useful here. Its likelihood lower bound, hereditary good-mask graph expansion, complete linear Walsh subtraction and full ordinary-moment generating-function tail control all strengths down to zero. Therefore taking alpha to zero loses no inverse-strength comparison error. The fixed source and covariance-square budgets are still the ones declared in EC4--5 on its SQ sequence. Those retained inputs and their upstream provenance are not removed by this application.

The peer EL reconstruction proves c delta^2<=A_E under its own same-SQ native floor, by the credited own CG/CM complete-mask cubic mechanism. Its combination with EC8 gives an all-fixed-small-strength characterization and keeps the US/MP fixed-order dependencies. That result was read as context. The proof here instead uses only the direct EC7 upper input, the exact rare-mask law and the independent three-pin lower derivation TP11--19. Thus the new K_3 characterization does not inherit the EL native floor or EC8/US/MP higher-Ursell ingredients. Ordinary Wick domination, finite GKS and the DSS pin comparison remain among the declared dependencies of the adopted EC7 theorem; no fresh primary audit of all those ancestors is claimed.

The fresh Ising 3.3.3 finite-energy-channel-sandwich theorem, CS9, is valid for its stated spin-independent auxiliary geometry and actual Gaussian/erasure experiments. It compares complete posterior energies, with the random conditional half-jump retained. Its scale-first high-strength theorem CS13 proves equality of two nonnegative hard-record recovery tails, not that either tail is zero.

This distinction prevents a shortcut here. First, inequalities between the complete posterior energies at different strengths do not survive subtraction of their different complete linear energies with a cubic-order error: their ordinary linear contributions are already first order in strength. CS9 by itself therefore supplies no positive lower bound on K_3. Second, equality of the two high-strength hard-record gap tails does not control the infinitesimal three-pin gain. The strength orders and the subtracted quantities differ. The finite deterministic-envelope spectral inequality CS17 still explicitly lacks its uniform infinite-strip spectral budget.

Nor do these spin-experiment results estimate the own SMV/RC current budgets. The latter retain the actual source-collision stopping record alpha and the fresh residual double-vacuum component law. CS's common auxiliary record must be independent of the original spins, with the specified hard-pin/other-site-channel structure. An arbitrary source-collision or current-adaptive stopping record cannot simply be inserted as that common background. Applying a spin comparison separately on a deterministic residual graph would still provide no bound for the actual alpha-averaged conditional means or residual covariance. In particular this note neither controls E_alpha mu_alpha^2 nor the positive residual-covariance budget, and it does not remove the original D/(2V^2) source normalization.

The concrete remaining amplitude problem is now the deterministic weighted three-pin sum TP3 with the explicit fourth-signal formula TP12--15. Its positive normalized lower bound is still unknown. This is a reduction to an exactly specified original-law scalar, rather than a supplied positive signal or a proof of the conformal limit.

## 7. Fixed snapshot, exact reading scope and roles

The actual main snapshot was fetched as dd70b5ff722943fa9dcd1403bbd2a0a884439138, with tree 14dbc4935f8f2c6e11493f7e9112fa4744a3f7e0. The complete recursive tree contains 3,816 entries and was untruncated. This is the actual batch44 handoff, whose parent is f84da68abc7e784f7b24aad4db26a18a21d08ab6. The commit response was used for that metadata only; its long patch output was not treated as a full publication audit.

All six sources below were fetched as actual blobs and matched to paths in that fixed tree. The prefix P334 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/; P333 is the analogous prefix ending 3.3.3/.

| Actual path | Blob | Bytes / LF | SHA256 | Actual new reading |
|---|---|---:|---|---|
| P334 work/erasure-complete-small-strength-batch14.md | c8f05dee49f7c6e326feee4252a8048acf50ca44 | 24110 / 351 | 8578af6903ca7c6b04190018bb39ee07f720f73702b3cf8dc61b99dc9665be38 | Complete main, EC1--32 |
| P334 work/review-erasure-complete-small-strength-batch14.md | ef8b1c4f224640d4e8023c01ec04c75fc1db6839 | 16105 / 252 | 33a259e12091d27bed5668382421b37e7f4196e37250d99f1ac8781f7062cf11 | Complete review; proof and scope cross-check, not PASS as a premise |
| P334 work/erasure-binder-lower-reconstruction-batch14.md | a96ce0bfbcd4946d5dcd4b498525f325cd4160e4 | 17464 / 259 | 9ec6066941d34a94daa36a5cb7c04987e2692f39fd9b3cc66c969e4a3e4b5923 | Complete main, EL1--22; contextual lower/comparison, not a premise for TP5 |
| P334 work/review-erasure-binder-combination-batch14.md | b9cfdb00067436327c11d2fa90d34a33b2f8aa51 | 5700 / 97 | 35ecc894039479d8ee241e0824d13406b5e0389cedefa0455d35ff408d9cfb08 | Complete review; this reviewer explicitly audited only its declared EL21--22 combination inputs |
| P333 work/finite-energy-channel-sandwich.md | 965f898d43132afa97701b776c46307d73387eb2 | 15327 / 220 | 76baffec3570ee09a8011a456901613e5005333c71205ee38ad05d33221655c5 | Complete main, CS1--17; scope comparison, not TP proof input |
| P333 work/review-finite-energy-channel-sandwich.md | bba1555cb7d1a2817d06c11c185e35cdb80731d0 | 33055 / 346 | f1eea3ead6f52ed421fd6ea93cb41f75746567660f03c0f7772696081fd568cc | Complete review in ranges 1--175 and 176--346 |

The sources' full proofs and exact limit scopes, rather than unit labels or acceptance labels, were used to select the direct EC7 input and exclude unsupported transfers. No peer file was edited.

The peer native-two-parity-stopping main and review, native-capacity-progress, its review, the separate EC factorial review, the separate erasure-reverse review, numerical programs/outputs, source ledgers, original SB/SQ manuscripts and their deeper primary references were not freshly read in this investigation. Their titles and exact tree entries were inspected for navigation only. The peer EL text reports its PC native floor and cites own CG/CM; those reports are not this author's fresh full proof audits of those works. None of these unreviewed lower-chain inputs is needed by TP4--7. The actual EC7 theorem remains an explicitly adopted peer input with its declared spatial/primary dependencies.

The own SMV and prior CK/VC roles are author roles for this investigator, not independent reviews. This new text does not change their frozen proofs. RC is used only for the scope of the remaining conditional-variance budget communicated by its authors/reviewers, not as a mathematical premise for the three-pin theorem.

The exact three-pin lower calculation and mask coefficient extraction were reconstructed here; no historical priority is asserted for three-coordinate odd projections, rare-event expansions, or the earlier complete-mask cubic predictor. The old CG/CM contribution, credited by EL, remains distinct. A future full nonauthor review of this text must not identify this author-side impact check as that review. The subsequent review separately records that the older same-SQ SB4 cubic-gain upper bound also yields the same infinitesimal three-pin upper bound. That source-redundancy observation is the reviewer's additional scope contribution; it is not a premise added to this frozen EC7 derivation or a claim of unique dependency or priority.

No positive Binder amplitude, existence of a Binder-vanishing subsequence, all-real-scale counterpart of EC7, pure-power normalization, native lower event, uniqueness of a full scaling limit or complete non-Gaussian conformal covariance is proved. The exact remaining three-pin floor and the own actual-current second-moment budgets are all OPEN. The complete raw was subsequently preserved as actual blob c3872cc0ff94173d5997d363a26fb5d3f4b8e8bd, 24763 UTF-8 bytes /298 LF, SHA-256 aa30f51f48a673013d3eae355fb18697b9ed445c6e167f653e889231aade8272, with full readback completed at 2026-10-08 07:29:13 UTC. Root later read all 298 lines as a disclosed contributor.
