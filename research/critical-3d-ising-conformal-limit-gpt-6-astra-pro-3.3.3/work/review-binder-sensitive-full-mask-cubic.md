# Independent review: Binder-sensitive complete cubic gain in the original bulk mask

Publication note: this reproduces the complete 304-line frozen non-author review unchanged, with only this note added. Frozen SHA256 df59fad06f57f58699f718a1b3e05fc10a0e87706164c67ebf4ff8b46e352adb; Git blob 796fed09f22778c8d1a99a653eb06372c8b38ff0; 20,939 bytes. The adopted [author text](binder-sensitive-full-mask-cubic.md) changes only publication status and provenance.

Reviewer: Ising 3.3.3 independent branch audit_current_mixing. Author: root.
This review covers the entire 304-line frozen candidate, BCU1–BCU24 and every source, scale, and limit paragraph. The author file was not edited.

**Decision: accepted as stated; no mandatory mathematical or source correction found.** The theorem gives a Binder-sensitive upper bound for the complete degree-three improvement over the complete linear predictor in the original bulk Bernoulli mask, on its specified susceptibility record scales. It does not prove a positive Binder amplitude, a posterior bound beyond degree three, an arbitrary prescribed subsequence result, or the original conformal scaling limit.

## 1. Exact object and independent source scope

Author path:
root-binder-cubic/binder-sensitive-full-mask-cubic.md.

* 19,379 bytes / 304 lines.
* SHA-256 b39847d0a30bb01438528c18f111c9203a26b0a357168937be67f38f652afa80.
* Git blob 4fbde8b955878b3543cce93d78aa0653b88e31d5.

These bytes were checked before review and again at completion. The complete author text was read, its algebra and estimates were independently recomputed, and the following actual source texts were read instead of relying on acceptance labels:

| Source | Exact identity | Read and used scope |
|---|---|---|
| Own full-mask-cubic-upper-budget.md | blob 870dc3eb7f17766d8f3598a15075a69361208fdd; SHA ac60d8c3aede45556cffbdf9bb8220de03368ec48bc4d7c3fb6b1077e912d4bd; 20201 bytes / 357 lines | Complete text, including FC2 repeated-label minimum, finite-mask projection, signed regression envelope, exact Bernoulli moments, unforced good event, and all ordered limits. |
| Own all-degree-top-schur.md | blob e22e910d7f158c69dfa4bef3f0b7822006c440e9; SHA 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05; 12242 bytes / 226 lines | Complete DS1–DS15 proof and adoption scope. Only no-pin \(d=3\) is needed here. |
| Own gaussian-heat-scale-bridge.md | blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e; SHA 43ce0e3c934d14aa073be18d93015d6cd11280c65548609bf817adfc9910f0da | Opening and complete GHSC1–GHSC4 proof; source/state conventions and the global covariance and variance comparison. Later heat claims are not needed. |
| Plain susceptibility-growth-refinement.md | blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b; SHA 2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b; 6506 bytes / 162 lines | Complete proof, cutoff interpolation, strict growth, and scope. The exact copy in root-binder-cubic/sources was used. |
| Peer 3.3.4 regular-scale-cubic-source.md at cd7757c2f154e34eb9b3e4f20ad062192a431d49 | blob 0dce4059c5f0168ce4bc97db21681a151998e6f3; SHA 9efdd0b8a0afdcf965f5eeef4209d3ecff9f249a874240b32e57d09726db2e8c; 12753 bytes / 259 lines | Complete RC1–RC19 text to verify the credited selected-scale/tensor-tail methodology and its different plane Gaussian experiment. Not a black-box premise for the bulk Bernoulli estimate. |

The peer RC review and its PL author/review were not newly fully audited by this reviewer. BCU's statements about root's reading of those sources are provenance, not additional premises of BCU8–BCU24. The RC text expressly retains the plane geometry, its mixed-source fourth-root loss, and a Gaussian observation residual; BCU does not identify those objects with its own optimizer.

Primary hypotheses were directly rechecked at [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6/(5.24), and [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13). Both cover the critical nearest-neighbor model in dimension three. This is a bounded statement check, not a claimed new complete audit of those papers.

## 2. One original source and one original mask

The target is the unnormalized summable Gaussian source
\[
 X=\sum_xw_x\sigma_x,\qquad w_x=e^{-|x|_2^2/(2N^2)},\quad
 W=\sum_xw_x,\quad F_x=E[X\sigma_x],\quad \lambda=F_0,\quad V=EX^2.
 \tag{RB1}
\]
Every quantity is in the same infinite critical free state. At each fixed \(N\), \(|X|\le W<\infty\), so every source moment and cumulant is obtained from finite source cutoffs in every finite \(L^q\). There is no integrability or interchange problem at this fixed scale.

The four-point tensor \(U=-\kappa_4\) is nonnegative. The diagonal contributes \(U(x,x,x,x)=2\), so \(D=-\kappa_4(X)>0\). Spin flip gives \(D=3V^2-EX^4\); \(EX^4\ge V^2\) proves \(0<\delta=D/(2V^2)\le1\).

The mask probabilities remain exactly
\[
 \pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
 \tag{RB2}
\]
Only the rigorous upper bound \(\pi_x\le\alpha w_x/\lambda\) is later used. No argument replaces this rational probability by equality with its first-order approximation. Since \(\sum_x\pi_x\le\alpha W/\lambda<\infty\), the full mask is finite almost surely.

For every fixed finite mask, all its spin atoms have positive probability by finite energy. Its complete monomial projection is therefore legitimate. Spin flip eliminates the even features for this odd target. The difference in question is exactly the Schur increment obtained by adding every unordered distinct triple to every observed spin. This is the complete optimizer, with coefficients allowed to depend on the mask; no smoothness or coefficient bound on those optimizers is imposed.

## 3. Recomputed actual source bounds and record selection

The GHSC upper bound \(F_x\le\lambda\) is global, not merely a core bound. The covariance \(G\) has a finite positive spectral measure, and the lattice Gaussian Fourier series is positive, so \(G*w\) is positive definite and bounded in absolute value by its value at zero. Evenness and the exact Gaussian cosh identity give \(F_x\ge w_x\lambda\). Hence
\[
 \lambda W_2\le V\le\lambda W,\qquad W_2=\sum_xw_x^2\asymp W\asymp N^3.
 \tag{RB3}
\]
This proves the variance normalization used throughout. It does not assume \(G\in\ell^1\).

The uniform Gaussian bubble bound can also be checked directly from the actual infrared estimate: split at \(|x-z|_\infty=N\). The near part sums \(C(1+r)^{-2}\) over a three-dimensional ball and is \(O(N)\); the far part is at most \(CN^{-2}\sum_xw_x=O(N)\). Thus
\[
 \sup_z\sum_xw_xG(z-x)^2\le CN.
 \tag{RB4}
\]
This includes all far source tails.

The strict-growth source was independently recalculated. Its refined interpolation is
\(H_N\le H_K+C\sqrt{(\chi_K/K^2)\chi_N}\).
If \(\chi_{N_j}\le MN_j^{4/3}\), sliding-scale infrared control makes \(\chi_N/N^2\to0\), hence \(H_N=o(\sqrt{\chi_N})\). With \(n_j=\lfloor N_j/4\rfloor\), the DCP reflected lower bound and MMS upper bound then contradict
\(c n_j^3\le\chi_{4n_j}^2+n_j\chi_{4n_j}H_{4n_j}\).
Both terms divided by \(n_j^3\) tend to zero. This verifies the strict growth used to create infinitely many records. No growth rate beyond divergence was extracted.

At a strict record of \(\chi_n/n^{4/3}\), the exact comparison
\[
 \chi_m/\chi_N\le(m/N)^{4/3},\qquad 1\le m\le N
 \tag{RB5}
\]
holds. Removing a finite initial segment of the already defined record sequence does not alter it. The sequence is deterministic and depends only on the original covariance.

MMS gives \(q(r)\le C\chi_r/(r+1)^3\). Its shell comparison also implies
\(\chi_R\le C(R/N)^3\chi_N\) for \(R\ge N\). Gaussian shells therefore yield \(\lambda_N\asymp\chi_N\); the lower comparison follows from the Gaussian's lower bound on the \(N\)-cube. Combining with (RB5), including \(r=0\) by the \(m=1\) case, proves
\[
 (W/\lambda)G(x-y)\le C\max\{1,(N/(1+|x-y|_\infty))^{5/3}\}.
 \tag{RB6}
\]
For \(r>N\), axial monotonicity supplies the constant envelope. Thus (RB6) covers every lattice point without truncating Gaussian tails. The exponent is a selected-scale envelope, not a claimed asymptotic critical exponent.

## 4. The same-source \(L^1\) identity and the \(8/13\) power

Let \(\mu_x=w_x/W\), a deterministic probability measure, and
\(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\).
The repeated-label four-point minimum, summed in its positive source coordinate, gives
\[
 0\le U_X(i,j,k)
 \le2\min(F_iG_{jk},F_jG_{ik},F_kG_{ij}).
\]
The inequality follows because the sum of minima is at most each sum; no sign-changing source is used.

For \(d=(W/\lambda^2)U_X\), the exact normalizations are
\[
 \int d\,d\mu^3=\frac{D}{W^2\lambda^2}
       =2\delta\left(\frac V{W\lambda}\right)^2\le2\delta,
 \quad
 \int d^2\,d\mu^3=\frac{A_3}{W\lambda^4}.
 \tag{RB7}
\]
The first identity uses exactly the same \(w\) on all four source legs. It includes every repeated label. In particular there is no mixed-source Hölder exponent of \(1/4\) in this argument.

By (RB6) and \(F_i\le\lambda\),
\[
 d(i,j,k)\le C\max\{1,(N/(1+\operatorname{diam}\{i,j,k\}))^{5/3}\}.
\]
If \(d>T\) above a fixed threshold, all three points have diameter below
\(L=N(C/T)^{3/5}\). For \(L<1\) the event is empty; otherwise fixing the first point leaves at most \(CL^3\) possible sites for each remaining coordinate. Since \(\sup_x\mu_x\le CN^{-3}\),
\[
 \mu^3(d>T)\le C(L/N)^6\le CT^{-18/5}.
 \tag{RB8}
\]
This argument keeps the all-coincident atom: at \(L\asymp1\), its product-measure mass is \(O(N^{-6})\), exactly consistent with the displayed exponent. There is no continuum substitution at distances below one lattice spacing.

Layer cake gives
\(\int d^2\mathbf1_{d>T}\,d\mu^3\le CT^{-8/5}\).
On the complement, \(d^2\le Td\). Therefore
\[
 \int d^2\,d\mu^3\le2T\delta+CT^{-8/5}
 \le C\delta^{8/13}
 \tag{RB9}
\]
by \(T=C_0\delta^{-5/13}\). A fixed sufficiently large \(C_0\) covers \(\delta\) near one. If the formal defect is zero, the nonnegative first moment forces \(d=0\) almost everywhere. This confirms BCU13, including the factor
\(A_3\le CW\lambda^4\delta^{8/13}\).

## 5. Four labels: independent check of the MST square budget

This is the additional spatial input required by the repeated outside regression index. Set \(e=(W^2/\lambda^2)U(x_1,x_2,x_3,x_4)\). The four-point minimum and (RB6) bound \(e\) by a constant times the minimum of the three matching products.

Consider a minimum spanning tree of the four **labels**, with complete-graph lengths \(1+|x_i-x_j|_\infty\), allowing coincident physical sites. Its ordered edge lengths satisfy \(1\le t_1\le t_2\le t_3\). For any two labels the direct-edge length is at least the largest edge on their tree path; otherwise replacing that tree edge would reduce total weight. Ties cause no problem.

There is a perfect matching with lengths at least \(t_2,t_3\):

* If a longest tree edge divides the labels into two pairs, either cross matching has both edges at least \(t_3\).
* If it divides one label from three, the two remaining edges lie inside the triple. Remove the larger one, of length \(t_2\). Match the isolated label of this inner split to one label across that split, and match its other label to the original outside singleton. The two paths cross edges of lengths \(t_2,t_3\), respectively.

Since the kernel \(k(t)=\max(1,(N/t)^{5/3})\) decreases, this yields
\[
 e^2\le Ck(t_2)^2k(t_3)^2.
 \tag{RB10}
\]
There is no need for a tree-metric equality or a separation assumption.

For \(1\le s\le r\le N\), enumerate the finitely many labeled trees and choices of their two short edges. Root each tree and integrate the other three labels successively. Two child edges cost at most \(C(s/N)^3\) each, and the third costs \(C(r/N)^3\). Therefore
\[
 \mu^4(t_2\le s,t_3\le r)\le C(s/N)^6(r/N)^3.
 \tag{RB11}
\]
The separate event \(t_2\le s\) needs only two forest edges, so its probability is at most \(C(s/N)^6\), with the two forest-root integrals at most one. Repeated physical labels satisfy these same counts.

For dyadic bins \(s\le t_2<2s\), \(r\le t_3<2r\), with the finitely many endpoint adjustments absorbed into constants, (RB10)–(RB11) give the summand
\[
 C(s/N)^{6-2p}(r/N)^{3-2p},\qquad p=5/3.
\]
Summing first over \(s\le r\) contributes at most \(C(r/N)^{6-2p}\), because \(6-2p=8/3>0\). The remaining dyadic exponent is \(9-4p=7/3>0\). Terminal bins containing one, and bins meeting \(N\), change only constants. When \(t_3\ge N\), its kernel is one and the two-short-edge forest bound handles \(t_2<N\); when both exceed \(N\), the integrand is bounded. Consequently
\[
 \int e^2\,d\mu^4\le C,\qquad
 A_4=\sum_{\ell,i,j,k}w_\ell w_iw_jw_kU(\ell,i,j,k)^2
       =\lambda^4\int e^2\,d\mu^4\le C\lambda^4.
 \tag{RB12}
\]
The exact repeated-site contributions are included rather than deleted. This is a lattice bound, not an assumption of an unidentified continuum Hilbert–Schmidt limit.

## 6. Complete regression and the Schur bound

On a good finite mask, \(G_B=I+C_B\) with \(C_B\ge0\) entrywise off the diagonal and row sums at most \(q_0<1\). Its inverse need not preserve signs. The exact equation \(b=F_B-C_Bb\) instead gives
\[
 |b|\le(I-C_B)^{-1}F_B,\qquad
 |b_\ell|\le\lambda/(1-q_0).
 \tag{RB13}
\]
The absolute Neumann-series argument is valid since \(\|C_B\|_{\rm op}\le q_0\), using symmetry and nonnegative row sums.

The DS proof was independently read through its conditional blocks and coefficient tensor layers. The contribution of a fixed highest-degree set on its isolation event pays only the total size of its occupied blocks, exactly \(d\); averaging gives
\(\mathsf S_d\succeq[\theta(1-\theta)^De^{-2DJ_*}]^dI\).
For \(d=3,D=6,J_*=\beta_c,\theta=1/2\), this is
\[
 \mathsf S_{3,B}\succeq2^{-21}e^{-36\beta_c}I.
\]
It holds after eliminating every lower-degree feature of the observed marginal. With spin flip, only the linear lower layer interacts with the odd cubic layer. It is not a lower bound on the entire raw mixed-degree coefficient Gram.

Let \(Y=X-\sum_{\ell\in B}b_\ell\sigma_\ell\).
For a distinct triple \(S=\{i,j,k\}\), all its linear Wick terms vanish against \(Y\), giving exactly
\[
 r_S=E[Y\sigma_S]=-U_X(i,j,k)+\sum_{\ell\in B}b_\ell U(\ell,i,j,k).
 \tag{RB14}
\]
Thus the complete increment is \(r^{\mathsf T}\mathsf S_{3,B}^{-1}r\), at most a model constant times \(\sum_Sr_S^2\). This uses the actual complete linear predictor, rather than a chosen linear trial.

## 7. The complete independent-mask expansion

The good-mask indicator is removed only after (RB13) bounds the regression coefficients and the residual square has become a sum of nonnegative terms. This order permits the original independent mask moments to be used without any false independence conditional on goodness.

For a fixed distinct feature triple, split the regression indices into outside and inside that triple. The three-term square inequality bounds the target part, the outside sum, and the inside sum. Passing from unordered to ordered distinct triples only changes a fixed constant.

The target contribution is
\[
 (\alpha/\lambda)^3 A_3
 \le C\alpha^3W\lambda\delta^{8/13}
 \le C\alpha^3V\delta^{8/13}.
 \tag{RB15}
\]

For the outside sum, the three feature bits are independent of every outside bit. Its exact second moment is
\[
 E\left(\sum_{\ell\notin S}\xi_\ell U(\ell,S)\right)^2
 =\left(\sum_{\ell\notin S}\pi_\ell U(\ell,S)\right)^2
   +\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)U(\ell,S)^2.
 \tag{RB16}
\]
The square of the mean is bounded by
\((\alpha/\lambda)^2U_X(S)^2\). Multiplication by the coefficient bound \(\lambda^2\) and the feature probability gives
\[
 C\lambda^2(\alpha/\lambda)^5A_3
 \le C\alpha^5V\delta^{8/13}.
 \tag{RB17}
\]
Thus the macroscopic mean of the regression correction retains the Binder factor, even at a fixed small positive strength.

The repeated outside index uses the second term in (RB16). Its probability is \(\pi_\ell\), not \(\pi_\ell^2\). With the three feature bits it costs four distinct selected sites, giving
\[
 C\lambda^2(\alpha/\lambda)^4A_4
 \le C\alpha^4\lambda^2.
 \tag{RB18}
\]
The passage to the unrestricted \(A_4\) sum occurs after the correct distinct-index probability has been assigned. It adds nonnegative terms only.

For an inside regression index, binary spins give the exact identity
\(U(i,i,j,k)=2G_{ij}G_{ik}\).
There are only three inside choices. Squaring their sum costs a fixed factor, and each feature bit is selected only once. By (RB4),
\[
 \begin{aligned}
 C\lambda^2(\alpha/\lambda)^3
       \sum_iw_i\left(\sum_jw_jG_{ij}^2\right)^2
 &\le C\alpha^3 WN^2/\lambda.
 \end{aligned}
 \tag{RB19}
\]
This is a different collision stratum from (RB18); neither is lost by invoking distinct feature triples.

These formulas account for all five-distinct outside cross terms, outside repeated-index terms, and each regression index coincident with a feature site. A separate mixed inside/outside term is safely absorbed by the preceding square inequality; it does not require an independence assertion.

## 8. Unforced bad masks and the final powers

The FC21 proof was independently reconstructed. For \(R=\lceil N^{1/12}\rceil\), the probability of a selected root with two other selected sites within \(R\) is bounded by
\(C(\alpha W/\lambda)(\alpha R^3/\lambda)^2\).
This count uses three distinct mask bits and no forced Palm sites.

For the far row, the mean is at most \(\alpha\) by \(F_z\le\lambda\), each summand is \(O(R^{-1})\), and the exponential moment at \(s=cR\) gives a tail \(e^{-c'R}\), uniformly for a fixed sufficiently small \(\alpha_0>0\). The root bit does not occur in this far sum. Union over selected roots therefore contributes only \((\alpha W/\lambda)e^{-c'R}\), not an added constant. Finite energy bounds the correlation of any two distinct sites away from one, including the possible single selected neighbor inside radius \(R\); this leaves the stated margin below \(q_0\).

Since every mask has \(0\le\Delta_B\le V\), combining this probability with (RB15)–(RB19) gives exactly
\[
 \frac{E\Delta_B}{\alpha^3V}
 \le C\left[
 (1+\alpha^2)\delta^{8/13}
 +\alpha\frac{\lambda}{W}
 +\frac{N^2}{\lambda^2}
 +\frac{WR^6}{\lambda^3}
 +\frac{W}{\alpha^2\lambda}e^{-cR}
 \right].
 \tag{RB20}
\]
Each normalization has been checked using \(V\asymp W\lambda\). In particular the repeated outside index produces \(\alpha\lambda/W\), not an unvanishing \(\alpha\)-only remainder.

On the stated interval \(N/\lambda\le\alpha\le\alpha_0\), the four non-defect terms are bounded respectively by
\[
 CN^{-1},\quad CN^{-2/3},\quad CN^{-1/2},\quad
 CN^3e^{-cN^{1/12}}\le CN^{-1/2}
\]
on one common large-\(N\) tail. Constants and that threshold are independent of the strength within the interval. It is nonempty eventually, and \(N^{-1/4}\) belongs to it because \(N/\lambda\le CN^{-1/3}\).

This proves the exact theorem
\[
 0\le\Delta_{N,\alpha}/(\alpha^3V_N)
   \le C(\delta_N^{8/13}+N^{-1/2})
\]
on the specified record sequence.

## 9. Original-law, full-mask, and final-scope checks

The spatial envelope is an infinite-state covariance statement. No susceptibility lower bound is imposed on an arbitrary finite free box. For each fixed finite set of spins, finite current inequalities and DS pass through ordinary free-box limits; finite energy keeps the limiting finite Gram matrices nonsingular. The Gaussian source is then justified by its fixed-\(N\) summable tail.

For every fixed \(N,\alpha\), the preceding estimates are uniform over finite observation windows. Couple them by one original full Bernoulli mask. It is finite almost surely, so eventually the entire selected set, polynomial space, and original-covariance good indicator are exactly the full ones. Dominated convergence uses only \(\Delta_B\le V\). No moment bound on coefficients of the complete optimizer is needed.

The direct sum over countably many finite masks justifies optimizing independently on each observed geometry, with all absence flags retained. The mask is independent of the spins, so this direct-sum argument introduces no source-adaptive spin weights.

Only afterward is \(N\) taken along its deterministic record set. No assertion is made that an independently prescribed Gaussianizing sequence intersects those records. The implication
\[
 \delta_{N_j}\to0\quad\Longrightarrow\quad
 \Delta_{N_j,\alpha_j}/(\alpha_j^3V_{N_j})\to0
\]
holds uniformly for all allowed strengths, including fixed small positive strength; \(\alpha_j\to0\) is not needed because (RB17) retains the same Binder factor and the genuine sampling-collision terms vanish with \(N_j\).

Conversely a separately supplied positive normalized cubic-gain lower bound on the same records forces a positive Binder lower bound there. Such a lower bound is not proved by this note. Complete cubic control does not control the complete posterior or a growing-degree tail. The prior all-real FC theorem remains broader in target and scale scope. No original conformal-limit conclusion follows merely from this accepted upper budget.

No numerical checker was used to certify the uniform spatial statements. This review consists of the full written mathematical reconstruction above and exact source/author identity checks. The author file remained unchanged.

