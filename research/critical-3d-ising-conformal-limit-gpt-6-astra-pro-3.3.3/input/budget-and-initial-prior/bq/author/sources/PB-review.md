# Complete nonauthor review: PB plane numerator and weak-channel boundary

**Verdict: PASS. Mandatory mathematical corrections: 0. Outstanding corrections: 0.**

Reviewer: foundation_audit, Ising 3.3.3. Review date: 2026-10-09 UTC. Author: new_unit_intake. This is one complete independent review of the frozen PB manuscript, not an additional review of its previously established ancestors.

The reviewed manuscript is author-packet/plane-spin-bubble-and-weak-channel-boundary.md, 16053 bytes, 285 LF, 0 CR, SHA256 f029957557de8182400e360af37a82130b7d2dbdb7b8fb1faa4cd20f00e56ef3, Git blob b0a0732cdad0855f2f00da462c664fff03dbfb6b. Its author freeze has SHA256 06ae6a9b3eed25d150c20abfa3f40d392e8d6ad64852c835ca209102ef76926d and binds 14 objects; all 15 author files, including that freeze, are retained byte-for-byte in this review packet.

## 1. Independence, evidence and exact scope

I read the complete frozen PB1–23 argument and independently reconstructed the two-dimensional Gaussian bubble, the resulting strength range, the finite source/spectral inequality, and both actual WA bulk-normalization conclusions. I did not contribute a proof or correction to PB before its author freeze. The parent supplied the assignment and source navigation, not a PB derivation.

My earlier author work includes IF, concerning initial source correlations, and MP, which used a three-dimensional mixed infrared/SQ bubble. Those works share some ancestors and general estimates with PB. Neither is a premise of PB or of this review. I do not count reviewing PB as independently reviewing my own work. The min-envelope mechanism is explicitly inherited from peer335 IB, and the finite coefficient theorem is inherited from NCS.

The read-scope ledger distinguishes fresh full reads, a retained complete NCS read whose bytes match this packet, selected ranges, and unreviewed ranges. In particular PC was read through line 160, including the complete plane-norm proof needed here, but not its remaining body. The contextual critical-bubble-Hardy paper was read only at lines 1–45 and 230–264. Its unreviewed intervening theorem and primary-source chain are not premises. NCS itself was previously read in full for intake; its complete 143-line review and both freeze records were freshly read here. That prior review was written by the present PB author and supplies provenance, not a second PB vote.

This review uses analytic reconstruction only. Mathematical programs, enumerations, symbolic checkers, numerical scans and test replays: all 0. Copying, parsing, hashing and metadata verification are not mathematical tests. No author file, repository file, peer unit or remote object was changed.

The positive conclusions are confined to the stand-alone positive numerator estimate and to the domain of this particular determinant comparison. There is no review or adoption here of a PTA/NCS combined posterior theorem, no upper bound on the full odd posterior from PB20, and no counterexample to WA0.

## 2. Fixed model, normalization and inherited finite theorem: PB1–6

PB retains the actual critical free cubic state, its existing SQ family, and the full original Gaussian source. The supplied QT/PC inputs give
\[
cR^{3/2}\le\lambda_R\le CR^2,\qquad
V_R\asymp R^3\lambda_R,\qquad F_R\le\lambda_R,\qquad
\Lambda_R\asymp\lambda_R/R .
\]
The last relation concerns the actual complete Gaussian plane covariance norm. It is not a compact-patch norm or a new normalization chosen to improve the bound. PC1–9 and their proofs lie in the range actually read. Thus
\[
L_R=\lambda_R/R^{3/2}\in[c,C\sqrt R],\qquad
\ell_R=\log(2+L_R),\qquad
\mathfrak b_R=R\ell_R/L_R^2
\]
have exactly the dimensions used in PB.

For an arbitrary finite ordered plane list, including repeated heights and physical copies, PAI gives the quotient's unconditional squared reliability \(e_i=b(\rho_i)^2\le\rho_i^2\). The copied noises remain the original independent noises. The condition \(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\) yields \(e_i\le1/2\) and
\[
t_{j,u}=\operatorname{atanh}e_{j,u}
 \le2\alpha_j^2\Lambda_R^{-2}\zeta_R(u)^2 .
\]
Zero strengths cause no exception. This is an unconditional channel statement; it does not replace the quotient by a posterior-selected reliability.

NCS supplies the finite spin-covariance matrix
\(T=D_{\sqrt t}GD_{\sqrt t}\), with \(r=\|T\|\), \(H=\operatorname{Tr}T^2\), and \(a=\sum_i t_iF_i^2/V\), and proves
\[
N_d\le\frac{a}{1-r^2}
 \exp\!\frac{H}{2(1-r^2)},\qquad
N_{m-1}\le\frac{ar}{4(1-r^2)}
 \exp\!\frac{H}{2(1-r^2)}
\]
for \(r<1\). No separate premise \(H<1\) is present. PB correctly uses NCS's uniform \(r,a\le CS_2R/\lambda_R\).

The Gaussian realization also checks the normalization needed later. For the copied covariance \(\Gamma\), write
\(B=\Gamma^{1/2}D_t\Gamma^{1/2}\) and
\(z=\Gamma^{1/2}w/\sqrt V\). Then \(\|z\|=1\), \(a=z^TBz\), and the nonzero spectra of \(B\) and \(T\) agree. Singular copied covariances from repeated positions are allowed; no inverse of \(\Gamma\) is required.

## 3. Uniform complete-plane bubble: PB7–11

The actual infrared envelope is available from QT4 with the lower scale fixed, giving \(\chi_n\le Cn^2\), followed by the MMS averaging bound preceding QT10. This gives \(G(x)\le C/(1+|x|_\infty)\). The same-SQ QT bound gives
\[
G(x)\le CL_R(1+|x|_\infty)^{-3/2}
\quad (|x|_\infty\le2R),
\]
with fixed enlarged constants on the outer annulus, and QT10 gives
\[
G(x)\le CL_RR^{-1/2}(1+|x|_\infty)^{-1}
\quad (|x|_\infty>R).
\]
The manuscript neither asserts nor needs these estimates in a deleted domain or under a tilted source law.

I checked the dependence on the normal displacement \(h\), which is essential because the plane heights are arbitrary. If \(n=|z|_\infty\le R\) and \(|h|>R\), the far bound is at most \(CL_RR^{-3/2}\), hence at most \(CL_R(1+n)^{-3/2}\) after adjusting fixed constants. The infrared bound remains valid for every \(h\). If \(n>R\), the full displacement has norm at least \(n\). Therefore the two cases in PB9 hold uniformly over all heights:
\[
G((h,z))^2\le C
\begin{cases}
\min\{(1+n)^{-2},\,L_R^2(1+n)^{-3}\},&n\le R,\\
(L_R^2/R)(1+n)^{-2},&n>R.
\end{cases}
\]

The Gaussian overlap is exact before its final estimate:
\[
\zeta_R(u)^2\zeta_R(u-z)^2
 =\exp[-2|u-z/2|_2^2/R^2]\,
  \exp[-|z|_2^2/(2R^2)].
\]
The shifted lattice sum over \(u\in\mathbb Z^2\) is bounded by \(CR^2\), uniformly also for half-integer centers. The two-dimensional shell count has order \(n\), not \(n^2\). Its near contribution is bounded by
\[
C\!\left[1+\sum_{1\le n\le R}
 \min\{n^{-1},L_R^2n^{-2}\}\right]
 \le C\log(2+L_R).
\]
Splitting at a fixed multiple of \(\max\{1,L_R^2\}\) proves this. The cases \(L_R<1\) and \(L_R^2>R\) are harmless because \(L_R\ge c>0\) and constants absorb the crossover. The onsite term is retained.

The complete Gaussian tail contributes
\[
C\frac{L_R^2}{R}
 \sum_{n>R}n^{-1}e^{-cn^2/R^2}
 \le C\frac{L_R^2}{R}\le C,
\]
which is absorbed by \(\log(2+L_R)\). Hence the plane bubble is at most
\(CR^2\log(2+L_R)\), uniformly in normal displacement. In particular the proof has not silently discarded either distant heights or tangential Gaussian tails.

The crossover mechanism belongs to IB. IB's one-dimensional capacity calculation and three-dimensional bulk bubble do not themselves state this two-dimensional complete-Gaussian plane estimate. PB accurately uses the old mechanism in this different dimension and with the physical plane weights; it does not claim the min-envelope principle as new.

## 4. Trace estimate and sufficient strength range: PB12–18

Using the physical \(t\)-bound twice and summing the pair of plane labels gives
\[
H\le CS_2^2\Lambda_R^{-4}R^2\log(2+L_R)
 \le C\frac{S_2^2\ell_R}{L_R^4}.
\]
Indeed \(\Lambda_R^{-4}R^2\asymp R^6/\lambda_R^4=L_R^{-4}\). The power of \(R\) cancels exactly. All diagonal, repeated-plane and repeated-position terms remain in the trace; no extra number-of-planes factor is introduced.

Put \(q_R=S_2/(\sqrt R L_R)\). Then
\(\mathfrak b_Rq_R^2=S_2^2\ell_R/L_R^4\) identically. On choosing the stated fixed \(c_0\) so \(q_R\le c_0\) implies \(r\le1/2\), the inherited numerator bounds become
\[
N_d\le C_1q_R e^{C_0\mathfrak b_Rq_R^2},\qquad
N_{m-1}\le C_1q_R^2 e^{C_0\mathfrak b_Rq_R^2}.
\]
This uses an improved available upper bound for \(H\); it does not establish sharpness of the actual trace.

Both bounds on \(\mathfrak b_R\) were checked. The upper bound \(CR\) follows because \(\log(2+L)/L^2\) is bounded on \(L\ge c\). For its lower bound, if \(L\le R^{1/4}\) then \(\mathfrak b_R\ge c\sqrt R\); otherwise \(\ell_R\ge c\log R\) and \(R/L^2\ge c\). Thus \(c\log R\le\mathfrak b_R\le CR\) for large \(R\).

If \(\mathfrak b_Rq_R^2=o(\log\mathfrak b_R)\), then \(q_R\to0\), and
\[
\frac{\max_j\alpha_j^2}{\Lambda_R^2}
 \le \frac{CS_2}{RL_R^2}
 =\frac{Cq_R}{\sqrt R L_R}\longrightarrow0.
\]
The physical weak-precision hypothesis is therefore automatic on this tail. The prefactor and exponential together yield
\(N_d\le\mathfrak b_R^{-1/2+o(1)}\) and
\(N_{m-1}\le\mathfrak b_R^{-1+o(1)}\).
At zero total strength the exact numerators are zero, so no logarithm of that strength is taken.

The fixed endpoint condition
\(\mathfrak b_Rq_R^2\le\vartheta\log\mathfrak b_R\),
\(0<\vartheta<1/(2C_0)\), gives precisely the powers and logarithmic prefactors of PB17. The odd numerator is the stricter constraint on \(\vartheta\). No endpoint optimality follows.

Solving the small-o condition for \(S_2\) gives PB18:
\[
S_2=o\!\left(L_R^2
 \sqrt{\frac{\log\mathfrak b_R}{\log(2+L_R)}}\right).
\]
The three tabulated parameter cases are correct. In particular \(L_R\asymp\sqrt R\) gives \(\mathfrak b_R\asymp\log R\) and the sufficient range
\(o(R\sqrt{\log\log R/\log R})\), not all \(o(R)\). For example, within that parameter case, \(S_2=R/(\log R)^{1/4}\) has \(q_R\asymp(\log R)^{-1/4}\) but \(\mathfrak b_Rq_R^2\asymp\sqrt{\log R}\); PB13 then cannot prove smallness. This is a check on the comparison's strength, not an actual-model counterexample. PB states the same limitation and treats all three parameter cases as illustrations, not proved critical asymptotics.

## 5. Finite source/spectral interface and its logical direction: PB19–20

For the original WA channel the conditional amplitude is \(\sqrt\theta\,u_i\), its squared reliability is \(\epsilon_i=\theta u_i^2<1\), and the NCS variable is \(t_i=\operatorname{atanh}(\theta u_i^2)\). Taking the inverse hyperbolic tangent of the amplitude instead would be incorrect; PB uses the right variable.

Let \(s_i=F_i^2/V\), \(s_*=\max_i s_i\), \(A=\sum_i u_i^2s_i^2\). The Gaussian realization above gives \(a=z^TBz\le\|B\|=r\). Because \(t_i\ge\theta u_i^2\),
\[
\theta A
 \le s_*\theta\sum_i u_i^2s_i
 \le s_*a\le s_*r .
\]
This is exact on every finite graph in the stated class and uses neither an overlap normalization nor small \(\theta\). Zero source responses or observer weights, empty observation, repeated positions and singular covariance are covered by the manuscript's conventions.

For the actual full Gaussian source,
\(s_*\le\lambda_R^2/V_R\le C\lambda_R/R^3\le C/R\).
Thus within \(r<1\), the coefficient \(\theta A\) is at most \(C/R\), uniformly over observation locations. This is the physical source, not a replacement prior.

The logical boundary is crucial and correctly maintained. When WA's separate overlap and coordinate restrictions hold, WA17 is the lower bound
\(E d_\theta^2\ge\theta A/(1+\theta)\).
An upper bound on its right-hand side is not an upper bound on \(E d_\theta^2\). PB20 only prevents this particular linear lower-bound coefficient from retaining positive amplitude inside the determinant domain. It neither proves an odd full-information upper bound nor disproves a uniform even estimate \(\operatorname{Var}(m_\theta)\le K\theta^2 A\).

## 6. Actual bulk channels outside the determinant domain: PB21–23

The matrix \(G_{I_R}\) is the restriction of the actual infinite-state covariance to the original WA/WS ball. It is not the free Gibbs covariance in that ball. In the constant-vector Rayleigh quotient a fixed positive fraction of rows permits all displacements in a smaller fixed-fraction cube. Consequently
\[
\|G_{I_R}\|\ge c\chi_{c'R}\ge c\chi_R\asymp c\lambda_R.
\]
The direction of QT4 is correct here: its normalized susceptibility comparison gives a lower bound at a fixed fraction of the larger radius. The Gaussian-shell comparison supplies \(\chi_R\asymp\lambda_R\).

For the row bubble \(B_I=\max_i\sum_jG(i-j)^2\), the inherited three-dimensional min-envelope calculation gives
\[
B_I\le C\!\left[1+\sum_{n\le CR}\min\{1,L_R^2/n\}\right]
 \le CL_R^2[1+\log_+(R/L_R^2)] .
\]
The onsite term and constant-radius/norm changes are absorbed using \(L_R\ge c\). With \(x=L_R/\sqrt R\in(0,C]\),
\[
\frac{B_I}{\lambda_R}
 \le\frac C R x[1+\log_+(x^{-2})]\le C'/R.
\]
The last function is bounded also as \(x\downarrow0\), since \(x\log(1/x)\to0\).

For uniform original weights \(u_i^2=B_I^{-1}\), the diagonal \(G(0)^2=1\) ensures \(B_I\ge1\), so every fixed \(\theta\in(0,1)\) defines a valid channel. Its spin radius satisfies
\[
r=\operatorname{atanh}(\theta/B_I)\|G_{I_R}\|
 \ge c\theta\lambda_R/B_I\ge c\theta R.
\]
Thus a fixed-strength original WA experiment eventually lies outside \(r<1\); staying inside forces \(\theta\le C/R\).

For the existing source-adapted weights \(u_i^2=s_i/(cs)_i\), \(c_{ij}=G(i-j)^2\), WS6 gives \(s_i\asymp\lambda_R/R^3\) throughout the original ball. Hence \((cs)_i\le s_{\max}B_I\), so \(u_i^2\ge c/B_I\). A positive Rayleigh vector for the entrywise nonnegative spin matrix gives
\(\|D_uG_{I_R}D_u\|\ge c\|G_{I_R}\|/B_I\).
Equivalently, in the Gaussian realization the diagonal inequality
\(D_{\operatorname{atanh}(\theta u^2)}\ge\theta D_{u^2}\)
persists under congruence as a positive-semidefinite inequality. This justifies \(r\ge c\theta R\) without falsely treating entrywise domination as general PSD domination.

The adapted weights still satisfy the original WA19/WS8 overlap normalization and \(u_i\le1\). PB does not replace overlap normalization by spin normalization. The conclusion concerns a genuine mismatch between two different operators for the actual source and channel. It is not an artificial hidden-bit model and not a failure theorem for WA0.

## 7. Limits, attribution and final disposition

The order of passage is legitimate: start with finite copied observers and finite source/free-box spin moments; use the inherited NCS theorem; restore the fixed summable original Gaussian source with its physical rates and actual normalization held fixed; exhaust observer copies using nonnegative coefficient sums and the common \(r<1\), \(H\), \(a\) bounds; only then vary \(R\) on the same SQ family. An infinite determinant is never invoked. The spatial estimates themselves are for the one actual critical state. For PB19 use a fixed finite observation window during free-box and source limits; the growing WA ball is examined only afterward at each fixed \(R\).

Uniformity in the deterministic ordered heights permits subsequent averaging over independent original height metadata. It does not authorize choosing those heights from the spins, changing their law, or changing the source law. No random-current component-finiteness premise or deleted-graph envelope is introduced.

The manuscript credits the min-envelope crossover to IB, the actual state/SQ/normalization to QT and PC, the physical quotient to PAI, the finite numerator theorem to NCS, and the original WA/WS channels and weights to those peer sources. The contextual own-unit Hardy material is not promoted into a premise. The added complete-plane application and spectral-domain diagnosis are clearly separated from those ancestors.

There is no mandatory revision. This complete review approves PB1–23 with precisely the stated hypotheses and limitations. It does not approve a positive limiting physical deficit, an all-scale even posterior budget, uniqueness or conformal covariance of a continuum limit, or the original joint critical-Ising target. Those remain open. The author packet is unchanged, and this review constitutes one new nonauthor review of PB only.

