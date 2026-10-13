# O2 white-endpoint attempt: free-cube variance capture does not pay absolute flux

Unit Ising 3.3.1. Sole exploratory author: /root/plane_core_successor. This is a bounded failed research checkpoint, not a new theorem submission or an independent review. All formulas below were formed by hand. The fixed repository baseline is 5290db959478b408f7aa42750f4d04675517a2fc. No mathematical program, old checker, Git CLI, or forbidden TCL directory was used.

## 1. Target and result of this attempt

The original target is the critical, zero-field, unit nearest-neighbor Ising model on Z3 with the prescribed infinite-volume free law. O2 asks for a unique full-real-mesh field limit in the original fixed pure-power normalization, with all mixed Schwartz moments. Excluding the white-noise endpoint of susceptibility-normalized tangents would be a useful earlier step, but would still not prove O2 or O1.

This attempt first excluded the already paid normalized-tangent Euclidean/clustering route, then examined free-domain response as a possible binary-Ising mechanism for excluding white tangents. The actual-domain variance comparison I initially sought is already contained in this unit's native-component localization, especially (19), (21), and (26). It cannot be reported as a new mechanism.

A direct consequence does sharpen the bookkeeping of the older finite flux-operator audit: the true critical free-cube covariance norm and its positive propagation matrix have scale comparable to the native bulk susceptibility. Section 3 gives the complete hand deduction, and Section 4 gives an alternative derivation from the credited image inequality. This is recorded as a transparent consequence of existing inputs, with no claim of literature priority and no new theorem/vote count. It supplies neither an upper bound for the absolute boundary flux below one nor a contraction of actual field laws. This is the exact stopping point.

## 2. Sources and their distinct status

The full direct source ledger gives exact local/remote identities and personal read ranges. The following mathematical scopes matter.

* **NFV**: own unit, native-component-finite-volume-localization.md, blob 7884d5518d30a644b4882b25fff05251cf61dc5a. Entire 369 LF personally read, together with the complete 37 LF proof self-review and 93 LF source record. Its review explicitly is a self-review. It proves uniform free-box variance capture for arbitrary nonnegative supported sources, not just diffuse sources. Its deeper current/critical-uniqueness imports are credited, not assigned new review votes here.
* **FBF**: unit 3.3.3, free-boundary-flux-differential-operator.md, blob 5468eba6e3e891968c39c3e03ba18eac1efd4ca0, and complete review blob 967acddb72a4182675831be4301cb5cbc2348871. Both read in full. The reviewer disclosed participation in choosing the original direction; this is not silently converted to a noncontributor vote. Its prior interval for the actual cube operator is cR <= rho(CA) <= CR^2. Its exact signed fourth-cumulant subtraction and moving-weight derivative remain essential.
* **WDT/ABR**: base unit white-tangent-domain-transfer.md, blob cf9dd8355aca7ae4f17c68b8b3dea255e10d6e55, and actual-boundary-response.md, blob 3daa95b9559a973b00050c8667de17d57b391d62, both personally full-read. WDT already proves the local image comparison and dyadic cube comparison without assuming a white tangent; white convergence is used later for vanishing normalized loss. ABR retains the actual exterior marginal, gives the innovation comparison, and proves that the existing reflection majorant is too large for its flux criterion. Historical review narratives inside these files were read; separate full independent-review bodies were not located at this pin.
* **ADC**: Aizenman–Duminil-Copin, arXiv:1912.07973v4, archived original TeX blob 4a7775548d758d56ab0d6e93a64aa1cf1ab923bf. Personal bounded reading includes the model/MMS block and the complete printed sliding-scale theorem and proof; Theorem 5.6 applies at beta <= beta_c in d > 2. No four-dimensional Gaussian conclusion, relative-gradient assertion, or off-axis positive scalar spectrum is used.
* **DSS**: Ding–Song–Sun, arXiv:2107.09243v3, archived original TeX blob 1087542af80fad1694c12d8e7c8f52e9af4cb945. Personal bounded reading covers finite arbitrary-field hypotheses, Theorem 1.1/Corollary 1.3, the warnings about mixed-field-ray monotonicity, and the full corollary proof. The general theorem is an imported primary theorem; its entire induction proof was not reread. Only its entrywise covariance maximum is used.

The remaining peer reads are comparison/navigation, with no inherited primary reading. In particular 3.3.2's growing upper-coupling free-box note uses NFV's same variance capture; its larger-temperature window is not adopted or independently reviewed here. The ordinary Gaussian lattice mixture was inspected only for navigation. It is not an actual Ising counterexample in this checkpoint.

## 3. The actual free-cube scale: an already available consequence

Write Lambda_R = {x : |x|_infinity <= R}, for integer R >= 1. Let
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\quad
\chi_R=\sum_{x\in\Lambda_R}G(x),\quad
C_R(x,y)=\langle\sigma_x\sigma_y\rangle_{\Lambda_R,\beta_c}^{\rm f},
\quad A_R(x,y)=\mathbf1_{\{x,y\}\in E(\Lambda_R)}.
\tag{B1}
\]
All finite covariances use the genuine free graph with its original internal bonds. They are not conditional covariances given an exterior sample. Let M_R = sum_{x in Lambda_R} sigma_x, and T_R = C_R A_R. No artificial reference covariance replaces C_R.

The only bulk scale comparison needed is the credited ADC inequality, with beta_c absorbed into one constant K:
\[
\chi_s\le K(s/r)^2\chi_r,\qquad s\ge r\ge1.
\tag{B2}
\]
For w = 1_{Lambda_n}, the original bulk variance V_n satisfies
\[
c n^3\chi_n\le V_n\le C n^3\chi_n.
\tag{B3}
\]
For the upper bound, each covariance row in the source cube is at most chi_{2n}, then use B2. For the lower bound, each displacement in Lambda_n is represented by at least (n+1)^3 ordered pairs of vertices of Lambda_n; every coefficient is nonnegative. This establishes B3 including all coincident spin labels.

NFV uses the open cube D_L = {x : |x|_infinity < L}. Its (21),(26), with the identical source retained, say
\[
\operatorname{Var}_{D_L}^{\rm f}M_n
\ge [1-\min\{1,A n/(L-n)\}]\,V_n,\qquad L\ge2n,
\tag{B4}
\]
where A is one finite symbolic constant independent of n,L,w. Choose once and for all an integer J >= 4(A+1). For sufficiently large R set n = floor(R/J), so n >= R/(2J), and take L = R+1. Then D_L = Lambda_R, n/(L-n) <= 1/(J-1), and the bracket in B4 is at least 1/2.

Since all free correlations are nonnegative, the total-cube variance is at least the inner-source variance. Combining B2–B4 gives
\[
\begin{aligned}
\operatorname{Var}^{\rm f}_{\Lambda_R}M_R
&\ge \operatorname{Var}^{\rm f}_{\Lambda_R}M_n
\ge c n^3\chi_n\\
&\ge (c/K)\,(n/R)^5 R^3\chi_R
\ge c_J R^3\chi_R .
\end{aligned}
\tag{B5}
\]
The constants J,c_J are fixed, not chosen along a white sequence. Domain monotonicity and B2 give the matching upper bound
\[
\operatorname{Var}^{\rm f}_{\Lambda_R}M_R
\le |\Lambda_R|\chi_{2R}\le C R^3\chi_R.
\tag{B6}
\]
The finite number of smaller integer R are absorbed using finite positive variances. Thus the all-scale free-cube variance comparison is an immediate consequence of NFV, not a newly obtained capture theorem.

C_R is a real symmetric positive-definite covariance matrix, by finite-spin full support. Its maximum row sum is at most chi_{2R}, while its Rayleigh quotient on the constant vector is the variance in B5 divided by |Lambda_R|. Therefore
\[
c\chi_R\le \|C_R\|_{\rm op}=\rho(C_R)\le C\chi_R.
\tag{B7}
\]
Put t_c = tanh(beta_c)>0. For an internal nearest-neighbor pair x~y, single-edge GKS gives C_R(x,y)>=t_c. The product GKS inequality, with repeated occurrences retained, gives C_R(a,x)>=C_R(a,y)C_R(y,x). Each vertex y of a cube has at least three internal neighbors, including corners. Hence
\[
T_R(a,y)=\sum_{x\sim y}C_R(a,x)\ge3t_c C_R(a,y).
\tag{B8}
\]
For a nonnegative matrix, spectral radius is monotone under entrywise comparison. Also its spectral radius is at most its maximum row sum. B7,B8 consequently yield
\[
c\chi_R\le \rho(C_R A_R)\le
6\max_a\sum_x C_R(a,x)\le C\chi_R.
\tag{B9}
\]
The matrices CA and C need not commute, and CA is not claimed symmetric. This proof uses entrywise order only. For R>=1 every entry of CA is positive, so Perron–Frobenius gives
\[
\inf_{w>0}\max_a\frac{(C_R A_R w)(a)}{w(a)}
=\rho(C_R A_R)\asymp\chi_R.
\tag{B10}
\]
This infimum is at the fixed original critical coupling. It gives no beta-independent minimizing weight or control of the derivative of a beta-dependent weight. B9 identifies the true instantaneous positive-operator scale; it does not estimate the signed evolution or its boundary profile.

## 4. Direct image proof of the same capture: why this is duplication

For completeness this route can avoid the native parity experiment altogether. I give the hand proof because it was the candidate before NFV was located. It reconstructs WDT's already written image mechanism from precisely the primary inputs above.

Let S be a finite free graph reflected in a coordinate site plane P, with no edge directly joining its two open halves H and theta H. Conditional on sigma_P, the halves are independent and their laws are reflections. DSS bounds the conditional covariance inside H by the free covariance G_H, even though the induced fields have mixed signs. Total covariance and zero-field spin-flip symmetry give
\[
0\le G_S(x,y)-G_H(x,y)\le G_S(x,\theta y),\qquad x,y\in H.
\tag{B11}
\]
The left inequality is ordinary GKS domain monotonicity. For the right inequality, the covariance of the two conditional means is exactly G_S(x,theta y). No entrywise DSS bound is promoted to an order for signed quadratic forms.

Take D_k = {1,...,2^k L-1}^3. Cut D_k along its three midpoint site planes, one after the other, retaining the lower half each time. Each remaining rectangular box is invariant under the next cut. Apply B11, then GKS to replace each image term by G. After telescoping to the positive octant and then applying three origin-plane cuts to compare the octant with the full lattice, one gets, for x,y in D_0,
\[
0\le G(x-y)-G_{D_0}(x,y)
\le \sum_{i=1}^3G(x-\theta_{0,i}y)
+\sum_{k\ge1}\sum_{i=1}^3G(x-\theta_{2^{k-1}L,i}y).
\tag{B12}
\]
All finite outer limits are taken at fixed x,y,L. The free limits exist monotonically by GKS; the series is summable by the following original-model tail bound. No common torus or infinite-half-space conditional independence is required.

MMS implies G(z)<=q(|z|_infinity), where q(s)=G(se_1) is decreasing. A cube of order s contains order s^3 displacements with l1 norm at most s, each correlation at least q(s). Thus q(s)<=C chi_s/s^3. With B2 this gives
\[
G(z)\le C\frac{\chi_n}{n^2|z|_\infty},
\qquad |z|_\infty\ge n\ge1.
\tag{B13}
\]
Use L=2R+2 and shift Lambda_R to D_0 by (R+1,R+1,R+1). For x,y in its central Lambda_n, n<=R/4, the three origin images and the first midpoint images have distance at least cR. The images at index k>=2 have distance at least c2^k R. The geometric series in B12 and B13 therefore give
\[
\sup_{x,y\in\Lambda_n}
[G(x-y)-C_R(x,y)]
\le C\frac{\chi_n}{n^2R}.
\tag{B14}
\]
Summing the nonnegative deficit over the inner source yields a loss at most C n^4 chi_n/R. By B3, its relative loss is at most C'n/R. Choose a sufficiently small fixed n/R, absorb rounding, and recover B5. This uses no hypothesized white tangent, anomalous exponent, or field-law uniqueness.

The mechanism and all its nontrivial inputs predate this checkpoint. B11–B14 are not being counted as a new independent theorem. The Perron consequence B9 is a simple algebraic combination with the FBF argument, also not offered as a separate research batch.

## 5. Why the attempted O2 implication stops

The absolute critical sharpness flux on Lambda_R is a root-to-boundary sum,
\[
\varphi_c(\Lambda_R;0)=\beta_c
\sum_{\substack{u\in\Lambda_R,\ v\notin\Lambda_R\\u\sim v}}
C_R(0,u).
\tag{B15}
\]
The analogous tanh-prefactor convention in FBF is distinct. Neither B5 nor B9 estimates this boundary row below its critical threshold. They control bulk sums and the dominant positive mode. The first is compatible with both white and nonwhite susceptibility-normalized tangents.

The exact FBF evolution is C_beta' = C_beta A C_beta - R_beta, where R_beta is the nonnegative-entry sum of minus four-spin cumulants. Its boundary profile obeys
\[
(C_\beta d)'=C_\beta A(C_\beta d)-\mathcal R_\beta d.
\tag{B16}
\]
B9 concerns beta=beta_c only. Dropping the subtraction, replacing the ordered propagator by a pointwise Perron value, or suppressing the derivative of a moving weight would each discard information required in the already audited formula. No time interval budget or bound for that signed subtraction was derived here.

The other tempting implication, from small normalized prediction to a free-flux contraction, is already explicitly blocked by the existing exact-model boundary notes. ABR distinguishes actual conditional response from zero-field free response, and its reflection-majorant lower bound is a statement about the numerical majorant, not a lower bound on actual prediction. This checkpoint obtains no reverse conditional-response comparison and no faster prediction estimate. It does not assign an impossibility theorem to the true unknown response.

Thus the proposed O2 route has not advanced beyond an existing capture input and its fixed-scale spectral consequence. In particular this work does not prove eventual strict susceptibility doubling, white-endpoint exclusion, regular variation, a unique tangent, a fixed pure power, a non-Gaussian anchor, or any new Ward identity. All O1–O5 and PS16 remain OPEN.

## 6. Formation and verification boundary

Root supplied only the broad new-direction task and earlier publication status. No root/b/c formula, parameter choice, or proof repair entered B1–B16. My historical sole-author and reviewer roles in earlier unit work are unchanged; they create no independence claim for this checkpoint. I did not send the new derivation to a potential reviewer before freezing.

All needed reasoning above is analytic. Python was used only to save received text/JSON, compare complete API bodies, compute byte/LF/SHA/blob identities, and check preservation. Search result emptiness was treated as inconclusive: six GitHub code searches returned no results even for known existing words, so no absence/priority claim relies on them. Directory navigation covered the other units' work listings at the pin, with the legacy -2 work path returning 404. Bounded peer/source reads and unavailable historical full-review bodies are recorded honestly in the ledger. No inherited self-review or historical acceptance is counted as a new review vote.

Status: failed endpoint-closure attempt; credited exact-model corollary retained for future use; 0 newly submitted theorems, 0 independent votes, 0 original obligations closed.

