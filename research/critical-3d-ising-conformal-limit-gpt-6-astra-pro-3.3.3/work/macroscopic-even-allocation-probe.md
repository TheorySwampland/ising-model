# A macroscopic lower probe for the actual common allocation mode

Author draft, 2026-10-08. Authors: foundation_audit and root. This is a lower bound in the prescribed critical cubic model with its complete original Gaussian source. It does not prove an upper comparison of the common even mode with the Binder defect, a current attachment-fee bound, or a positive limiting defect. Independent nonauthor review is required before adoption.

The underlying two-point coefficient is already in peer Ising 3.3.6 [QB], (31)–(32), and its exact current-connectivity meaning is [CC], (22). The original-lattice lower envelope is peer 3.3.1 [IM], (13); the smaller-envelope bubble summation is peer 3.3.5 [IB], (17). The additional step here is a positive weighted quadratic probe on two separated macroscopic boxes: their accumulated Wick signal is bounded below, while the accumulated negative fourth cumulants cost at most a constant times the original defect. A fourth-moment bound pays the probe variance. No ancestor coefficient, current coloring coupling, H/SQ scale existence, or bubble theorem is claimed anew.

## 1. Original variables and the finite statement

First take any finite zero-field ferromagnetic Ising model with finite nonnegative couplings, and nonzero weights \(w_i\ge0\). Write
\[
 X=\sum_iw_i\sigma_i,\quad V=E X^2>0,\quad
 F_i=E[X\sigma_i],\quad G_{ij}=E[\sigma_i\sigma_j],\quad
 \delta=\frac{3V^2-E X^4}{2V^2}.
 \tag{MP1}
\]
Let \(\tau\) be an independent replica, \(Y=\sum_iw_i\tau_i\), and \(q_i=\sigma_i\tau_i\). The common allocation density is the conditional expectation
\[
 m=E\left[\frac{X^2+Y^2}{2V}\,\middle|\,q\right],\qquad Em=1.
 \tag{MP2}
\]
This is the exact [QB] common mode \((f+g)/2\). For a finite observation set \(K\), put
\(m_K=E[(X^2+Y^2)/(2V)\mid q_K]\); thus \(m_K=E[m\mid q_K]\).

Choose finite sets \(A,B\) each containing at least one site with positive source weight. Define
\[
 O_A=\sum_{i\in A}\frac{w_i}{F_i}q_i,
 \quad O_B=\sum_{j\in B}\frac{w_j}{F_j}q_j,
 \quad B_A=EO_A^2
 =\sum_{i,j\in A}\frac{w_iw_j}{F_iF_j}G_{ij}^2,
 \tag{MP3}
\]
and define \(B_B\) in the same way. A zero source weight contributes zero, even when \(F_i=0\); all ratios below are restricted to positive source weights. For such a site \(F_i\ge w_i>0\). In particular \(B_A,B_B>0\), because the diagonal is retained. Set
\[
 p_{AB}=\frac1V\sum_{i\in A,j\in B}w_iw_jG_{ij},
 \qquad M_{AB}=\max_{\substack{i\in A,j\in B\\w_iw_j>0}}
                 \frac{G_{ij}}{F_iF_j}.
 \tag{MP4}
\]
Here \(p_{AB}\) is the mass of \(A\times B\) in the original ordered physical pair law. No endpoint is sampled from an independent replacement prior.

**Finite probe inequality.** For \(K=A\cup B\),
\[
 \boxed{\quad
 \operatorname{Var}(m)\ge\operatorname{Var}(m_K)
 \ge\frac{\bigl(2p_{AB}-2\delta V M_{AB}\bigr)_+^2}
              {9B_AB_B}.
 \quad}
 \tag{MP5}
\]
The finite statement does not require disjoint boxes, a lattice, or positive couplings on every edge. The useful macroscopic application below uses separated boxes. All physical source repetitions and all repeated indices in moment expansions are retained.

## 2. Exact coefficient and the accumulated defect cost

Replica independence gives \(Eq_iq_j=G_{ij}^2\). As \(q_iq_j\) is allocation measurable,
\[
 \begin{aligned}
 \operatorname{Cov}(m,q_iq_j)
 &=\frac{G_{ij}}V\operatorname{Cov}(X^2,\sigma_i\sigma_j)\\
 &=\frac{G_{ij}}V
       \left[2F_iF_j+\kappa_4(X,X,\sigma_i,\sigma_j)\right].
 \end{aligned}
 \tag{MP6}
\]
The first line is exactly the inherited [QB]/[CC] coefficient. For the second line, expand the centered fourth cumulant and use zero mean. This is valid also at \(i=j\): the covariance then vanishes and the bracket is zero, so no diagonal correction is missing.

Write \(Q_{ij}=-\kappa_4(X,X,\sigma_i,\sigma_j)\). The finite ferromagnetic Lebowitz inequality with repeated labels and the nonnegative original source coefficients gives
\[
 Q_{ij}\ge0,\qquad
 \sum_{i,j}w_iw_jQ_{ij}=-\kappa_4(X)=2\delta V^2.
 \tag{MP7}
\]
Multiply MP6 by \(w_iw_j/(F_iF_j)\) and sum over \(A\times B\). For \(H=O_AO_B\), this yields the exact identity
\[
 \operatorname{Cov}(m,H)
 =2p_{AB}
   -\frac1V\sum_{i\in A,j\in B}
        w_iw_j\frac{G_{ij}}{F_iF_j}Q_{ij}
 \ge 2p_{AB}-2\delta V M_{AB}.
 \tag{MP8}
\]
The error uses the sum of nonnegative fourth defects over the *original complete source*. No pointwise estimate on \(Q_{ij}\), sourcewise Harnack loss, conditional defect, or deleted-domain comparison is inserted. GKS also makes every covariance in the first line of MP6 nonnegative. Thus the covariance in MP8 is at least the positive part of its displayed lower bound.

## 3. Fourth moment of the allocation probe

For any nonnegative finite coefficients \(u_i\), let \(O=\sum_i u_iq_i\) and \(B=EO^2=\sum_{i,j}u_iu_jG_{ij}^2\). Independent replicas imply
\(E[q_iq_jq_kq_l]=\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle^2\).
The ferromagnetic four-point pairing upper bound, followed by the elementary square inequality, gives
\[
 E[q_iq_jq_kq_l]
 \le3\left(G_{ij}^2G_{kl}^2+G_{ik}^2G_{jl}^2+G_{il}^2G_{jk}^2\right).
 \tag{MP9}
\]
Both inequalities allow coincident labels. Nonnegative summation therefore proves
\[
 EO^4\le9B^2,
 \qquad E(O_AO_B)^2\le\sqrt{EO_A^4EO_B^4}\le9B_AB_B.
 \tag{MP10}
\]
Since \(H\) is measurable in \(q_K\), its covariance with \(m_K\) equals its covariance with \(m\). Covariance Cauchy–Schwarz, \(\operatorname{Var}H\le EH^2\), MP8 and MP10 prove MP5. If the positive part is zero the asserted bound is simply zero. No division by a potentially zero covariance or probe variance is made.

## 4. The same actual H/SQ scales and two fixed boxes

Now work in the prescribed nearest-neighbor, zero-field critical free Ising state on \(\mathbb Z^3\). For each real \(R\ge1\), take the full original Gaussian
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\quad
 X_R=\sum_iw_R(i)\sigma_i,\quad
 F_i=(Gw_R)_i,\quad \lambda_R=F_0,\quad V_R=E X_R^2.
 \tag{MP11}
\]
The covariance and all spin laws below are the actual original ones. Fix any one family \(\mathcal H\) satisfying [IM]'s envelope with one constant \(A_0\):
\[
 G(z)\le
 \begin{cases}
 A_0\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A_0\lambda_RR^{-3},&|z|_\infty>R.
 \end{cases}
 \tag{MP12}
\]
The established original SQ lists satisfy this condition, as [IM] explains. We use the chosen family itself, do not intersect independent scale lists, and do not declare arbitrary real scales admissible. The source row and variance comparisons, the actual infrared bound, and the [IM13] lower envelope are
\[
 \lambda_Rw_R(i)\le F_i\le\lambda_R,\quad
 V_R\asymp\lambda_RR^3,\quad G(z)\le C/(1+|z|_\infty),
 \tag{MP13}
\]
\[
 G(z)\ge c\,\lambda_RR^{-3}e^{-C|z|_1/R}.
 \tag{MP14}
\]
The first comparisons are [IM4], the infrared bound is the adopted [IB3], and MP14 is the already proved [IM13]. No lower envelope is asserted for a deleted graph. Constants here and below may depend on the fixed model and \(A_0\), but not on \(R\in\mathcal H\) or \(\delta_R\).

Use the deterministic lattice boxes
\[
 A_R=\{i\in\mathbb Z^3:|i+(R/2)e_1|_\infty\le R/8\},\qquad
 B_R=\{i\in\mathbb Z^3:|i-(R/2)e_1|_\infty\le R/8\}.
 \tag{MP15}
\]
For all sufficiently large real \(R\), each has between fixed positive multiples of \(R^3\) sites. They lie inside \([-R,R]^3\), their mutual sup distance is between \(3R/4\) and \(5R/4\), and each one's diameter is at most \(R/4\). In these boxes \(w_R\ge c\) and \(F_i\ge c\lambda_R\). MP14, cardinality and MP13 give
\[
 p_{A_RB_R}\ge c_0>0.
 \tag{MP16}
\]
For the error, either branch of MP12 at the separated distances in MP15 gives \(G_{ij}\le C\lambda_R/R^3\). Hence
\[
 M_{A_RB_R}\le\frac C{\lambda_RR^3},\qquad
 V_RM_{A_RB_R}\le C_0.
 \tag{MP17}
\]
Equations MP16–MP17 preserve the same initial physical pair law; the boxes are used as deterministic test supports and are not source cutoffs.

## 5. Paying the probe variance with the inherited bubble calculation

Set
\[
 a_R=\lambda_R/R^{3/2},\qquad
 D_R=1+\log_+(R/a_R^2)
     =1+\log_+(R^4/\lambda_R^2).
 \tag{MP18}
\]
The onsite instance of MP12 gives \(a_R\ge A_0^{-1}\). The infrared bound summed against the original Gaussian gives \(\lambda_R\le CR^2\), so \(a_R\le C\sqrt R\). These bounds pay the diagonal and the short-distance cutoff in the sum below; neither gives a constant upper bound on \(D_R\).

Because the diameter of each box is at most \(R/4\), the inner branch of MP12 applies to all its pairs. Nonnegative summation and \(F_i\ge c\lambda_R\) give
\[
 \begin{aligned}
 B_{A_R}
 &\le\frac C{\lambda_R^2}|A_R|
       \sum_{|z|_\infty\le R/4}G(z)^2\\
 &\le\frac C{a_R^2}
       \left[1+\sum_{r=1}^{\lfloor R/4\rfloor}
                     \min\{1,a_R^2/r\}\right]
 \le C D_R.
 \end{aligned}
 \tag{MP19}
\]
The same bound holds for \(B_{B_R}\). The middle inequality takes the smaller infrared and SQ/H bound *before* summing the three-dimensional shells. It is the same calculation as [IB17], applied to these probe coefficients. Explicitly, split at \(\max\{1,\lceil a_R^2\rceil\}\). The shorter part divided by \(a_R^2\) is bounded; the longer part is harmonic. If the cutoff exceeds the radius, the whole sum divided by \(a_R^2\) is bounded. Fixed envelope constants only change the total constant. The term one is the retained diagonal.

Combining MP5, MP16, MP17 and MP19 proves the actual-model statement
\[
 \boxed{\quad
 \operatorname{Var}_{\mu_R}(m_R)
 \ge\operatorname{Var}_{\mu_R}(m_{A_R\cup B_R})
 \ge\frac{(c-C\delta_R)_+^2}{C D_R^2}
 \quad(R\in\mathcal H,\ R\ge R_0).
 \quad}
 \tag{MP20}
\]
Here \(\mu_R\) denotes the original two-spin-replica allocation law; its underlying infinite spin law is unchanged with \(R\), while the conditional source density and test coefficients depend on \(R\). In particular, on any such sequence with \(\delta_R\to0\), the right side is at least \(c'/D_R^2\) for all sufficiently large members of that same sequence. We do not prove the existence of a vanishing-defect sequence.

## 6. Fixed-scale passage and observation scope

For a fixed real \(R\), the Gaussian is summable. Therefore \(X_R\) is a bounded random variable in the actual infinite spin law, with bound \(\sum_iw_R(i)<\infty\); all displayed second and fourth sums converge absolutely. Two independent replicas define the actual full allocation directly, and the conditional expectations MP2 and its finite-observation version exist in \(L^2\).

Alternatively, first restrict the source and spin law to genuine growing free boxes. For the fixed finite observation set \(A_R\cup B_R\), all local replica identities and the four-point inequalities pass under free-state convergence. Source tails in the quadratic and fourth expressions are bounded by the tails of the summable coefficient products, uniformly in the outer box. Finite conditional probabilities are used only on positive-probability cylinders; equivalently, one can use the limiting covariance identity directly against the bounded finite-cylinder probe \(O_AO_B\). This identifies MP6–MP10 in the actual law without interchanging a complete-allocation conditional disintegration with a volume limit.

The nonnegative coefficient sum in MP7 remains exactly \(2\delta_RV_R^2\) after restoring the complete source. MP20 then follows in the actual model at that fixed \(R\). Only afterwards is \(R\) increased along the stated family. No current-component localization theorem, uniform query-time estimate, or quenched infinite-domain uniqueness claim is needed for this probe proof.

Under the credited [CC22] current-color identification, MP6 also expresses the enhanced pair connectivity of the *entire* original sourced-plus-vacuum union relative to two vacuum currents. Thus the macroscopic probe detects an actual change in the unforced current-color output. It is not an occupation lower bound for the marked first-current component \(T\), and it is not the scalar augmented-collision correction \(A-\delta\).

The upper bound \(\operatorname{Var}m\le1-\delta\) from [QB]/[CC]/[FI] remains compatible with MP20. If an additional actual-model estimate \(\operatorname{Var}m\le K\delta\) with uniform \(K\) were proved, MP20 would give an inverse-square-bubble defect floor, not automatically a positive constant floor. No such upper estimate is proved here. The general finite-model subdivision counterexample in the separately frozen SF manuscript has different couplings, degrees and sources; it is not a counterexample to that fixed-critical possibility.

The original mean positive-component capacity, ZA retained-avoidance fee, allocation mutual-query response, positive limiting Binder amplitude, pure-power full scaling limit, and full conformal covariance remain unpaid by this note. No mathematical numeric program or scan was run.

## 7. Bounded deduplication and authorship

The complete [QB] manuscript and its review, [CC], [FI] and its review, [CCC] and its review, peer 3.3.6's fixed-reference README, [IM], and [IB] were read in this continuing investigation. The source ledger records exact objects and which reviews were not freshly read. [QB31–32] and [CC22] already give the pointwise covariance and its current interpretation; [IB17] already gives the smaller-envelope bubble. These are explicitly inherited. The listed read texts do not contain MP5 or the macroscopic MP20 lower bound. This is bounded repository deduplication, not a claim of literature-wide priority or a whole-ancestry independent audit.

Root proposed the separated-box quadratic probe, the total-defect error control, and its proposed bubble consequence on the author side. Foundation_audit reconstructed the finite MP5 inequality, completed the fourth-moment and same-real-H-family argument, and wrote this draft. Both are authors; neither is an independent reviewer of this note. A later review must be by an agent who did not participate in these derivations.

[QB]: https://github.com/TheorySwampland/ising-model/blob/e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md
[CC]: https://github.com/TheorySwampland/ising-model/blob/e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md
[FI]: https://github.com/TheorySwampland/ising-model/blob/e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-source-information-sharpening.md
[CCC]: https://github.com/TheorySwampland/ising-model/blob/0ca839d19f3fb81fa032fba6a413e91c56888cbe/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md
[IM]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md
[IB]: https://github.com/TheorySwampland/ising-model/blob/efe591db16eb819b7cc0e745f8dafb1765b4ef99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mixed-envelope-capacity-bounds.md
