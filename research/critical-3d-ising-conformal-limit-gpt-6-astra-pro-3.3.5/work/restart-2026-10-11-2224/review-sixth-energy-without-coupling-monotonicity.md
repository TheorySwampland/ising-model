# Complete nonauthor review of Development 56

**Unit:** Ising 3.3.5. **Date:** 2026-10-11 UTC. **Reviewer:** /root/relative_flow_oct11.

## 1. Decision, exact target and role boundary

**PASS for the frozen Development 56 theorem as stated.** No mathematical or source-scope revision is required for the reviewed pair of files. The finite sharp complete sixth source-energy estimate, its deterministic source cube, and its fixed-real-scale passage follow without H4Mon or H6Mon.

This is one complete nonauthor review of Development 56. I was an author of Development 55 and of the later contraction/reachability source audit. I did **not** participate in Development 56's new sixth-sign reconstruction, root-domination proof, or author manuscript. The present vote concerns the new proof only. It supplies no independent vote for my own earlier work, does not alter earlier reviews, and does not convert Development 55's conditional eighth-order results into unconditional ones.

The exact reviewed files are:

|Artifact|Bytes / LF / CR|SHA256|Git blob SHA1|
|---|---|---|---|
|sixth-energy-without-coupling-monotonicity.md|24504 / 422 / 0|7023c7575506f5866a487271a9300dd988d797955ec2f3ff33dd09aa6a41f9e3|208848542d834d7a97873ffe0efe968f849f4a74|
|sixth-energy-without-coupling-monotonicity-source.json|19477 / 375 / 0|b70e2e7ab24cea9ad5ba136f4f126c243812300235781cfc74fa25b4ac10e683|60bb21bf1ee3155b4199ca194b0c9b242f550975|

I read all 422 LF of the actual main in three consecutive ranges, 1--155, 156--295, and 296--422. I read all 375 LF of the final source in ranges 1--190 and 191--375. The main observed before the author-final handoff and both files observed after that handoff have the identities above. The source JSON parses, its main binding agrees with the actual main, and all 13 local identity records embedded in that source agree with the actual files. Metadata checks are not mathematical verification; the hand verification is detailed below.

## 2. Accepted finite statement

For a finite, zero-field, loopless pair ferromagnet with finite nonnegative couplings, take the complete physical source \(X_w=\sum_xw_x\sigma_x\), \(w\ge0\), and fixed rates \(q\ge0\) satisfying \(q_iF_i\le\alpha w_i\). On the active observation coordinates, let
\[
 s_i=\sqrt{q_i}\sigma_i,\quad f_i=\sqrt{q_i}F_i,\quad
 A_{ij}=\sqrt{q_iq_j}G_{ij},\quad \rho=\|A\|_{\rm op},
\]
\[
 a=-\kappa_4(X_w,s^{\otimes3}),\quad
 P=-\kappa_4(s^{\otimes4}),\quad
 H=\kappa_6(X_w,s^{\otimes5}),\quad T_0=\|a\|_{\rm HS}^2 .
\]
All observation tuples are complete ordered tuples, including collisions. The accepted conclusion is
\[
 \|H\|_{\rm HS}^2
 \le4\|P(f)\|_{\rm HS}^2
     +24\langle a,P(Af)\rangle
     +36\langle a,A_1^2a\rangle
 \le(28\alpha^2+36\rho^2)T_0
 \le64\alpha^2T_0.                                      \tag{V56-1}
\]
The last constant is sharp in this finite adapted class. The review does not assert separate optimality of the intermediate coefficients 28 and 36.

## 3. Independent verification of the physical sixth sign

### 3.1. Replica transformation and the normalized cumulant

I checked the algebra in R6-7--10 directly. With \(\omega=e^{i\pi/3}\),
\[
 T=\sigma^0+\omega\sigma^1+\omega^2\sigma^2,\quad
 U=\sigma^0-\sigma^1+\sigma^2,\quad
 \overline T=\sigma^0+\omega^5\sigma^1+\omega^4\sigma^2 .
\]
The signed cyclic permutation of the three configurations sends these coordinates to \(\omega T,-U,\omega^5\overline T\). It preserves the product zero-field law, since it is a permutation of independent identical copies combined with a global reversal of one copy.

Thus every moment of \(m\) inserted \(T\)'s vanishes for \(1\le m\le5\), whether or not their physical sites repeat. Every proper block in the sixth cumulant expansion therefore vanishes. Independence of the three copies gives
\[
 E^{\otimes3}\prod_{\ell=1}^6T_{j_\ell}
 =\kappa_6^{\otimes3}(T_{j_1},\ldots,T_{j_6})
 =\left(\sum_{\beta=0}^2\omega^{6\beta}\right)
      \kappa_6(\sigma_{j_1},\ldots,\sigma_{j_6})
 =3\kappa_6(\sigma_{j_1},\ldots,\sigma_{j_6}).             \tag{V56-2}
\]
This verifies the normalization factor three and avoids a distinct-pin assumption.

The coefficient of \(\sigma_u^\beta\sigma_v^\gamma\) in
\(T_u\overline T_v+U_uU_v+\overline T_uT_v\) is
\[
 2\cos\!\left((\beta-\gamma)\pi/3\right)+(-1)^{\beta+\gamma}.
\]
For \(\beta,\gamma\in\{0,1,2\}\), it is three on the diagonal and zero off the diagonal. This checks the factor \(1/3\) in R6-10, independently of any OCR formula in the historical paper.

### 3.2. Every local sign and the global parity

The uniform local law is invariant under the same signed permutation, so
\(E_{\rm ind}T^aU^b\overline T^c=0\) unless
\(a+3b+5c=0\pmod6\). After removing positive factors \(|T|^2\) and \(U^2\), neutrality leaves a power of \(T^6\) or its conjugate when \(b\) is even, and an additional \(T^3U\) or its conjugate when \(b\) is odd.

I checked the four local spin representatives, with their simultaneous reversals understood:

|Local spins|\(T\)|\(U\)|\(T^6\)|\(T^3U\)|
|---|---|---|---|---|
|\((+,+,+)\)|\(2\omega\)|\(1\)|\(64\)|\(-8\)|
|\((+,+,-)\)|\(2\)|\(-1\)|\(64\)|\(-8\)|
|\((+,-,+)\)|\(0\)|\(3\)|\(0\)|\(0\)|
|\((+,-,-)\)|\(2\omega^{-1}\)|\(1\)|\(64\)|\(-8\)|

Both quantities are unchanged by simultaneous reversal. Their conjugates have the same real values. Consequently every neutral local monomial satisfies
\[
 (-1)^bT^aU^b\overline T^c\ge0.
\]
The case \(b\) odd with no remaining \(T\) or \(\overline T\) factor cannot satisfy neutrality, so there is no missing residual odd-\(U\) case.

In the expansion of R6-11, every \(U\) comes from one edge factor \(U_uU_v\); the inserted six pins contribute only \(T\)'s. Hence the total \(U\) exponent is even. A nonzero product of local expectations has sign \(+1\). All expansion coefficients are nonnegative.

The bound \(3^6\exp(9\sum_eJ_e)\) is a valid absolute majorant: there are three edge monomials, each of modulus at most nine, each multiplied by \(J_e/3\). Thus the finite expectation and all exponential sums can be interchanged. This proof includes zero couplings without an endpoint argument.

Division by \(3Z(J)^3>0\) yields the physical sixth sign for every labelled tuple. Repeated pins only change local exponents. At one isolated site the six nonzero local configurations each contribute \(64\), giving \(E_{\rm ind}T^6=48\) and \(\kappa_6=16\). The submitted proof therefore does not inherit the erroneous all-repeated-pins zero baseline discussed in the earlier CJN audit.

### 3.3. What is and is not imported from Sylvester

I independently opened the [official Sylvester article page](https://link.springer.com/article/10.1007/BF01608973) and the [author-uploaded primary text](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions). The uploader attribution, bibliographic identity, sixth-sign statement and non-strict \(n=6\) replica argument agree with the manuscript's attribution. The text has damaged OCR formulas; the proof accepted here is the explicit reconstruction just checked, not an assertion that an unread clear PDF resolves them.

No sign for a derivative of a normalized cumulant follows merely from a positive expansion of its unnormalized numerator. R6-14 is the sign of the cumulant itself. The manuscript consistently keeps that distinction.

## 4. Original current law, one-sided deletion bound and collisions

### 4.1. The root law is unchanged

I checked the old root representation in SE8--9 and RP1--3, and followed its normalization back to NL1--3 and the finite signed-field covariance construction NW3. These are bounded reads of the existing structural identities, not new review votes on those older packages.

For a complete union component \(C\) of the marked root \(k\), summing the two vacuum currents outside \(C\) gives the factor \(Z_{C^c}(0)^2\). Thus the law of triples \((x,\mathbf n^1,\mathbf n^2)\) stated in Development 56 has marginal
\[
 Q_k(C)=
 \frac{\left(\sum_xw_xW_{xk}(C)\right)Z_{C^c}(0)^2}
      {F_kZ_\Lambda(0)^2}.
\]
The original source partition identity sums this to one. The case \(x=k\) retains its marked root, including \(C=\{k\}\); a zero-correlation endpoint channel has zero mass. There is no missing vertex-normalization factor.

The old exact finite field identity is used with \(h_i=\sqrt{q_i}z_i\), yielding
\(\operatorname{Cov}_z(X_w,s_k)=f_kE_{Q_k}R_C(z)^2\).
Its finite signed-field justification and its zero-field law do not use fourth- or sixth-coupling monotonicity. All physical source sites remain in the sum defining \(Q_k\), including unobserved sites.

### 4.2. The derivative expansion uses only the upper bound on \(D_C\)

For retained pins, zero-field domain comparison gives \(0\le B_C\le A\). For a deleted pin, the complement variable is exactly zero. An isolated retained spin remains a spin; in particular its diagonal covariance is one before weighting.

The ordinary fourth sign on the induced complement gives \(P_C\ge0\). Therefore \(D_C=P-P_C\le P\), with no lower bound on \(D_C\). This is all that is needed.

At zero field, the second and fourth derivatives of \(\log R_C^2\) are \(-2B_C\) and \(2D_C\). Its odd derivatives vanish. Differentiating the exponential gives exactly one fourth derivative and all three pairings of second derivatives. Thus
\[
 a_{kij}=2f_kE B_C(i,j),
\]
\[
 H_{kijlm}=2f_kE D_C(i,j,l,m)
  +4f_kE\!\left[B_C(i,j)B_C(l,m)
                 +B_C(i,l)B_C(j,m)+B_C(i,m)B_C(j,l)\right].
                                                               \tag{V56-3}
\]
These are labelled derivative identities: no pair partition disappears when physical sites coincide. There are finitely many possible components, so no infinite differentiation-under-a-current-law step occurs.

In each quadratic term, bound one nonnegative \(B_C\) by \(A\), and pay the mean of the other by the first line of V56-3. In the linear term use only \(D_C\le P\). With the separately proved \(H\ge0\), this gives
\[
 0\le H_{abcde}\le2f_aP_{bcde}
       +2(A_{bc}a_{ade}+A_{bd}a_{ace}+A_{be}a_{acd}).
                                                               \tag{V56-4}
\]
The root \(a\) and singled-out occurrence \(b\) are arbitrary observation occurrences, including repeated physical sites. This establishes the replacement for the former coupling cut.

## 5. Full contractions, source comparisons and the constant

Multiplication of V56-4 by \(H\ge0\), followed by the complete five-index sum, gives
\[
 h^2\le2T_f+6T_A,\quad
 T_f=\sum H_{abcde}f_aP_{bcde},\quad
 T_A=\sum H_{abcde}A_{ab}a_{cde}.
                                                               \tag{V56-5}
\]
The following checks keep the index carrying each covariance contraction visible.

For \(T_A\), retain root \(a\) and single out \(b\). The \(fP\) term is
\(\sum A_{ab}a_{cde}f_aP_{bcde}=\langle a,P(Af)\rangle=S\).
Each of the other three terms is, after permuting \(c,d,e\),
\[
 \sum A_{ab}a_{cde}A_{bc}a_{ade}
   =\sum(A^2)_{ac}a_{cde}a_{ade}=M.
\]
Hence \(T_A\le2S+6M\). The two covariances meet at \(b\); the result is an operator acting on a free tensor slot, not \(\operatorname{Tr}A^2\).

For \(T_f\), use root \(b\) and single out \(a\). Its first term is
\[
 \sum f_aP_{bcde}f_bP_{acde}=\|P(f)\|_{\rm HS}^2.
\]
Each of the remaining three terms is, up to \(c,d,e\) symmetry,
\[
 \sum f_aP_{bcde}A_{ac}a_{bde}
   =\sum(Af)_cP_{bcde}a_{bde}=S.
\]
Therefore \(T_f\le2\|P(f)\|^2+6S\). Combining the two estimates in V56-5 gives coefficients \(4,24,36\), exactly as in V56-1.

I also checked the comparisons that finish the proof. The auxiliary vector \(f\) represents the physical coefficients \(q_iF_i\), which obey \(q_iF_i\le\alpha w_i\), with zero coefficients at unobserved sites. Fourth-sign positivity yields \(P(f)\le\alpha a\). The weighted Schur estimate gives \(Af\le\alpha f\) and \(\rho\le\alpha\), so \(P(Af)\le\alpha P(f)\). It follows that
\[
 \|P(f)\|^2\le\alpha^2T_0,\quad S\le\alpha^2T_0,\quad
 M\le\rho^2T_0.
\]
The resulting coefficient is \(4+24=28\) before adding \(36\rho^2\). No source is truncated to the observation set, no source-adapted rates are invented, and no pure fourth-tensor full-HS or trace estimate is substituted.

## 6. Equality, source cube and zero channels

At one spin, \(\kappa_4=1-3=-2\) and \(\kappa_6=1-15+30=16\). With \(\alpha=\rho=q\), the tensors are \(a=2wq^{3/2}\), \(H=16wq^{5/2}\); also \(P(f)=qa\) and \(S=M=q^2T_0\). Thus every inequality in V56-1 is an equality and the constant 64 is necessary.

Physical sixth-sign positivity and source multilinearity give \(0\le H_\eta\le H_w\) for every deterministic \(0\le\eta\le w\). This pays the entire source cube with the original \(w,q,F,T_0\), without an \(\eta\)-dependent adaptation requirement.

The zero cases are handled correctly. A rate-zero slot vanishes. If \(F_i=0\), its positive-coupling component has no source weight; independence of distinct such components makes every one-source cumulant containing that component zero. On an active coordinate,
\(a_{iii}=2q_i^{3/2}F_i>0\).
If there is no active coordinate, every tensor in question vanishes and no ratio is formed. In particular \(\alpha=0\) forces this case. The proof does not divide by \(T_0\), \(\rho\), \(V\), or a zero rate.

## 7. Original fixed-real-scale passage

I checked the bounded DE20 and FD22--23 source domains and the argument given directly in Section 6. For fixed real \(R\ge1\), the lattice Gaussian is summable and has nonnegative Fourier transform by Poisson summation. Multiplying that transform with the covariance spectral measure proves the center maximum \(F_{R,i}\le\lambda_R\). Positivity and \(G_{00}=1\) give \(1\le\lambda_R\le W_R<\infty\).

In each genuine finite free box the source is all of \(w_R\) restricted to the box, including unobserved sites. Domain comparison gives \(F_i^{(n)}\le F_{R,i}\), while the observation rates remain the original \(q_{R,i}=w_R(i)/\lambda_R\). Thus \(\alpha=1\) is valid in every box without changing a normalization.

For a fixed physical tuple, every finite moment in the cumulant polynomial converges by the genuine free-state cylinder limit. The finite partition bound \(C_m\) on a spin cumulant and the summable factor \(w_R(x)\) justify passage through the full source sum. This includes the unobserved source tail and every repeated tuple.

The fourth-square array has the explicit common summable dominator
\[
 16W_R^2q_{R,i}q_{R,j}q_{R,k}.
\]
Consequently its sum converges by dominated convergence. After zero-extension outside the increasing observation sets, each sixth-square coordinate converges and is nonnegative, so Fatou gives
\[
 T_{6,R}\le64T_{4,R}=64\cdot6V_RJ_3(R)
 \qquad\hbox{for every fixed real }R\ge1.
\]
No uniform convergence rate in \(R\) is needed or asserted. The same reasoning applies to every deterministic \(\eta\le w_R\), or equivalently follows by passing the physical sixth-sign comparison. There is no countable component-law or posterior-time limit in this argument.

## 8. Scope of the pass and unrecovered conclusions

The proof restores the sixth-tensor estimate and the precise source and scale consequences stated in the manuscript. It does not establish \(D_C\ge0\), H4Mon, H6Mon, or the old deletion-fourth Gram payment. In V56-3, a signed first term plus a nonnegative second term cannot be squared and bounded by the square of their sum by simply dropping the second term.

This vote does not clear the CJN auxiliary-proof obstructions and does not provide an unconditional eighth-order or joint Gram theorem for Development 55. It also supplies no fixed positive observation-strength relative cumulative budget, mixed-field tensor theorem, macroscopic fourth-amplitude theorem, or conformal scaling limit. The original problem remains **OPEN**.

The exact read domains, primary-source limitations, failed aggregate display and its recovery, byte checks, and reviewer role are recorded in the companion review source. All mathematical checks were manual. Code was confined to text, paths, JSON and byte identities. Only the two authorized new review files were written.
