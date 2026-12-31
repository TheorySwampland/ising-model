# Single-positive-component capacity from the original Gaussian bubble

2026-10-08 UTC. Ising 3.3.5, batch 21. Authors: peer_survey_b and root. This is a new author manuscript, requiring a separate complete nonauthor review. All mathematical peer inputs are pinned at `13e635257ff78ef7da59c7dcd62d9c89bafb4f5b`; old owned manuscripts are unchanged.

Peer_survey_b proposed the conditional-completion square-kernel bound, localized original first-current mass, and the resulting capacity/Binder improvement. Root independently reconstructed that route and supplied the cleaner full-Gaussian trial, the all-real-scale Gaussian-bubble formulation, and its optimization with the existing native path floor. These are author contributions, not independent review votes.

The new conclusion is quantitative and may vanish. For the actual complete positive component \(T\) of one original sourced current, its mean actual-source capacity and its fresh-spin prediction energy have a lower bound in terms of the original Gaussian bubble. The new peer333 PT upper bound then gives a lower bound for the original Binder defect. On the unchanged RC/IB SQ list it improves the previously available uniform \(R^{-1/2}\) floor to \(R^{-2/5}[\log(2+R)]^{-7/5}\). It proves no strictly positive limiting amplitude, no comparison carrying complete-component capacity directly to the odd component \(S\), and no full conformal scaling limit. Earlier conditional and variance-normalized OS results retain their proved scope; the original problem's full collection of conclusions is not jointly closed here.

## 1. Original laws and statements

Use the prescribed nearest-neighbor, zero-field, critical infinite free Ising state on \(\mathbb Z^3\). At each real \(R\ge1\), put
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad X=\sum_iw_i\sigma_i,\quad
 G(i-j)=E\sigma_i\sigma_j,\quad F_i=E[X\sigma_i],\quad
 \lambda=F_0,\quad V=EX^2,\quad q_i=w_i/\lambda,
\]
\[
 \delta_R=\frac{3V^2-EX^4}{2V^2},\qquad
 \mathcal B_R=\sum_{z\in\mathbb Z^3}
     e^{-|z|_2^2/(4R^2)}G(z)^2 .
 \tag{SPC1}
\]
The symbol \(\mathcal B_R\) here is the deterministic Gaussian bubble, not a random mass, a Binder defect, or IB16's normalized double sum. It is finite and at least one, including its diagonal.
Throughout, \(Q_r=\{i\in\mathbb Z^3:|i|_\infty\le r\}\); real radii mean the corresponding lattice cubes.

Choose ordered physical marks with probability \(w_aw_bG(a-b)/V\), then one original full integer current \(n_1\) of sources \(a\triangle b\). Let \(S\) be its marked odd component and \(T\) its marked complete positive-support component. Append an independent original full-domain vacuum \(n_2\); let \(C\) be the complete positive component of \(n_1+n_2\) containing the physical root. In this coupling,
\[
 S\subseteq T\subseteq C .
 \tag{SPC2}
\]
Repeated \(a=b\) cancels parity but retains the physical root, including an isolated root. The first-current marginal is never reweighted by mass, capacity, survival, or an event below. All three components are finite almost surely in the already constructed fixed-\(R\) complete-record laws.

The spin experiment used for prediction is an independent copy of the original spin state. For a deterministic finite set \(A\), define
\[
 \mathscr P_w(A)=E\bigl(E[X\mid\sigma_A]^2\bigr),\qquad
 \operatorname{Cap}_R^F(A)=
 \sup_{\substack{b\ge0,\ b\ne0\\ \operatorname{supp}b\subset A}}
 \frac{(F\cdot b)^2}{V\,b^{\mathsf T}Gb},
 \qquad \operatorname{Cap}_R^F(\varnothing)=0 .
 \tag{SPC3}
\]
The source has mean zero. This is actual source prediction and the actual covariance kernel, not an auxiliary Riesz capacity. For any finite \(A\),
\(0\le\operatorname{Cap}_R^F(A)\le\mathscr P_w(A)/V\le1\).
Where \(F_i>0\), the capacity is inverse minimum probability energy for
\(K_R(i,j)=VG(i-j)/(F_iF_j)\). In this Gaussian source \(F_i>0\) everywhere.

**Theorem.** There are fixed model constants \(c>0\) and \(R_0<\infty\) such that, for every real \(R\ge R_0\),
\[
 \boxed{
 \frac{c\lambda_R^2}{R^3\mathcal B_R^3}
 \le E_{\rm first}\operatorname{Cap}_R^F(T)
 \le \frac{E_{\rm first}\mathscr P_w(T)}{V}
 \le 2\delta_R-\delta_R^2
 \le2\delta_R .
 }
 \tag{SPC4}
\]
Consequently \(\delta_R\ge c'\lambda_R^2/(R^3\mathcal B_R^3)\) on all such real scales. Constants do not depend on \(R\), and there is no Binder-vanishing, SQ, pure-power or regular-variation premise in SPC4.

On precisely the previously fixed RC/IB SQ list, define
\[
 a_R=\lambda_R/R^{3/2},\qquad
 L_R=1+\log_+(R/a_R^2)
     =1+\log_+(R^4/\lambda_R^2),\qquad
 D_R=1+\log(1+a_R).
 \tag{SPC5}
\]
The existing inequalities are \(c_0\le a_R\le C_0\sqrt R\). The new bound and the already proved IB14 combine to give
\[
 \boxed{
 \delta_R\ge c\max\left\{
       \frac1{a_R^4L_R^3},
       \frac{a_R}{\sqrt R\,D_R}
                    \right\}
 \ge \frac{c'}{R^{2/5}[\log(2+R)]^{7/5}} .
 }
 \tag{SPC6}
\]
Both conclusions hold for every sufficiently large member of that one list, with no re-extraction. The first lower bound in SPC4, including the capacity and predictor terms, is also at least \(c/(a_R^4L_R^3)\) there. A branch with bounded \(a_R\) has a \([\log(2+R)]^{-3}\) Binder floor. These lower bounds can still tend to zero.

The right-hand comparison in SPC4 is adopted from peer333's **PT5/PT14**, which newly applies to \(T\), rather than only to \(S\). Sections 2–5 prove the left-hand bound. The normalized capacity definition, Hilbert inequality, current visit identities, and Gaussian/SQ estimates are credited inputs, not new mechanisms claimed here.

## 2. Exact conditional completion: a square-kernel upper bound

Work first in a finite free zero-field ferromagnetic graph \(U\), with finite nonnegative couplings. Use normalized-spin/current vacuum partitions \(Z_A\), with isolated vertices contributing one. Condition the original first current on a legal complete positive-component record
\(\tau=(a,b,T,n_1|_{E(T)})\), including all zero crossing counts. Its exterior on \(D=U\setminus T\) is an actual vacuum current on \(D\); this is PT6's exact factorization.

For a physical test vertex \(z\notin T\), appending the independent full-domain vacuum reaches \(z\) precisely when the marked component rooted at \(z\) in vacuum\((D)\)+vacuum\((U)\) reaches \(T\). Denote that conditional probability by \(\rho_T^z\). Let \(h_T^z\) be the hit probability of \(T\) by the rooted **full-domain double-vacuum** component at \(z\).

Apply PT9–PT11 with the target source \(v=\mathbf1_{\{z\}}\). Its full and deleted variances are both one, so \(s_T=1\). If \(Q_z^D\) is the genuine double-vacuum rooted-component law in \(D\), their exact formulas are
\[
 1-h_T^z=E_{Q_z^D}A_T(B)^2,\qquad
 1-\rho_T^z=E_{Q_z^D}A_T(B),\qquad
 A_T(B)=\frac{Z_DZ_{U\setminus B}}{Z_UZ_{D\setminus B}},
 \quad B\subset D .
 \tag{SPC7}
\]
The same original endpoint source \(w\) still chooses \(T\); the singleton \(z,z\) only indexes this deterministic completion test. No endpoint resampling or positive-current stochastic ordering is used.

Here the partition ratio has the additional elementary bound
\[
 0<A_T(B)\le1 .
 \tag{SPC8}
\]
For completeness, this is exactly the finite partition supermodularity already proved in own *single-current-occupancy.md*, (4.1)–(4.3). On one fixed vertex set,
\[
 \partial_{J_e}\partial_{J_f}\log Z
 =\operatorname{Cov}(\sigma_{e^-}\sigma_{e^+},
                     \sigma_{f^-}\sigma_{f^+})\ge0
\]
by finite zero-field GKS. Integrating the couplings in two edge subsets gives
\(Z(E_1)Z(E_2)\le Z(E_1\cap E_2)Z(E_1\cup E_2)\).
Take \(E_1=E(U\setminus T)\), \(E_2=E(U\setminus B)\). Their intersection is \(E(U\setminus(T\cup B))\). Their union may omit edges from \(T\) to \(B\); increasing the nonnegative missing couplings increases \(Z\), by the first GKS inequality. This proves SPC8 with all partition normalizations intact.

Since \(A_T(B)^2\le A_T(B)\), SPC7 gives \(\rho_T^z\le h_T^z\).
For a full double-vacuum component rooted at \(z\), the exact one-visit identity is \(P(x\in C_z)=G_U(z,x)^2\), including \(x=z\). A union bound therefore proves
\[
 \boxed{
 P(z\in C\mid\tau)=\rho_T^z
 \le h_T^z
 \le \sum_{x\in T}G_U(z,x)^2 .
 }
 \tag{SPC9}
\]
When \(z\in T\), the left two probabilities equal one and the right sum contains its diagonal one. Thus SPC9 covers every physical test vertex and every legal record, including repeated original marks and zero-correlation sectors in their undivided raw meanings. The conditional probability depends on \(T\), not on its internal counts.

This upper bound on *completion from \(T\)* is not the false assertion \(P(z\in T)\ge cP(z\in C)\). The latter is obstructed in general graphs by the old branch example in *single-current-occupancy.md*. What we will extract is an averaged quantitative cost of supplying the known complete-component mass through SPC9.

The usable infinite-state form is, for every bounded nonnegative function \(\phi(T)\) vanishing unless \(T\subset K\), where \(K\) is a fixed finite set, and every finite target set \(J\),
\[
 E\left[\phi(T)\sum_{z\in J}q_z\mathbf1_{\{z\in C\}}\right]
 \le
 E_{\rm first}\left[\phi(T)
       \sum_{x\in T}\sum_{z\in J}q_zG(z-x)^2\right].
 \tag{SPC10}
\]
First prove this in true finite free outer graphs, then use the established complete-record limit at fixed physical sources and fixed \(R\). On the specified support, both sides are bounded by deterministic finite constants, and the right uses finitely many covariance entries. The joint \((T,C)\) record is a measurable map of one sourced-plus-vacuum completed record. Restore the original summable endpoint mixture afterwards, exactly as in PT's full-source passage. This proves SPC10 without assigning an infinite partition quotient or assuming monotonicity of whole current events.

## 3. A positive mass must be supplied by the first component

The all-real original Gaussian comparisons, recalled in RC5 and CT4, are
\[
 W\asymp R^3,\qquad
 \lambda w_i\le F_i\le\lambda,\qquad
 V\asymp\lambda R^3 .
\]
For the original complete \(C\), write
\[
 m_C^0=\sum_{z\in C\cap Q_R}q_z,\qquad
 E m_C^0\ge a_0>0,\qquad E(m_C^0)^2\le2 .
 \tag{SPC11}
\]
These are RC4–RC6's existing bounds, valid for all sufficiently large real \(R\), independently of SQ. Explicitly \(P(z\in C)=F_z^2/V\), so
\(E m_C^0\ge W^{-1}\sum_{z\in Q_R}w_z^3\ge a_0\).
The two-visit inequality
\(P(i,j\in C)\le2F_iF_jG(i-j)/V\), including repetitions, and \(F_i\le\lambda\) give \(E q(C)^2\le2\), hence the displayed second moment.

The specific containment input is **CT9**:
\[
 P(C\not\subset Q_{MR})\le C_{\rm CT}/M
 \quad(R\ge R_{\rm CT},\ M\ge4).
\]
It is a whole-component spatial probability bound, not a Gaussian-weighted mass tail. CT first proves its unnormalized finite-free-graph reflected escape inequality, then the fixed-\(R\) original complete-record passage. It applies to the full Gaussian endpoint source in this experiment.

Choose one fixed \(M\ge4\), sufficiently large that
\(\sqrt{2C_{\rm CT}/M}\le a_0/2\), and let \(E_R=\{T\subset Q_{MR}\}\).
Because \(T\subset C\), Cauchy–Schwarz and SPC11 imply
\[
 E[m_C^0\mathbf1_{E_R}]
 \ge a_0-\sqrt{E(m_C^0)^2\,P(E_R^c)}
 \ge a_0/2 .
 \tag{SPC12}
\]
No independence between the mass and the escape event is assumed. The value of \(M\) is chosen once, before \(R\) varies.

Set
\[
 B_{R,M}=\sup_{x\in Q_{MR}}\sum_{z\in Q_R}G(z-x)^2.
\]
Apply SPC10 with \(\phi=\mathbf1_{E_R}\), \(J=Q_R\), and \(q_z\le1/\lambda\). Then
\[
 E[|T|\mathbf1_{E_R}]
 \ge \frac{a_0\lambda}{2B_{R,M}} .
\]
Use the **full** random first-component measure
\(\mu_T(i)=q_i\mathbf1_{\{i\in T\}}\), with \(m_T=\sum_i\mu_T(i)\).
On \(E_R\), \(w_i\ge e^{-3M^2/2}\) throughout \(T\). Consequently
\[
 E_{\rm first}m_T
 \ge \frac{a_0 e^{-3M^2/2}}{2B_{R,M}}
 \ge \frac{c}{\mathcal B_R}.
 \tag{SPC13}
\]
For the last step, every displacement \(z-x\) in \(B_{R,M}\) has sup norm at most \((M+1)R\), hence Euclidean squared norm at most \(3(M+1)^2R^2\). Therefore
\(B_{R,M}\le e^{3(M+1)^2/4}\mathcal B_R\).
The constants may be small, but are positive and independent of scale. Neither \(m_T\) nor the original law is redefined by conditioning on \(E_R\).

## 4. The full Gaussian energy and the capacity lower bound

For the actual source kernel \(K_R(i,j)=VG(i-j)/(F_iF_j)\), set
\[
 I_R(\mu)=\sum_{i,j}\mu_i\mu_jK_R(i,j),\qquad
 \mu_C(i)=q_i\mathbf1_{\{i\in C\}} .
\]
All entries are nonnegative and all \(F_i\) are strictly positive. Thus \(I_R(\mu_T)\le I_R(\mu_C)\) pathwise in the original coupling. The complete-component two-visit identity pays the same exact potential cancellation as RC19/IB16:
\[
 \begin{split}
 E I_R(\mu_T)
 &\le E I_R(\mu_C)\\
 &\le\frac{2}{\lambda^2}\sum_{i,j}w_iw_jG(i-j)^2
 \le C\frac{R^3\mathcal B_R}{\lambda^2}.
 \end{split}
 \tag{SPC14}
\]
The last step is the full Gaussian convolution
\[
 \sum_iw_iw_{i-z}
 =e^{-|z|_2^2/(4R^2)}
     \sum_i e^{-|i-z/2|_2^2/R^2}
 \le CR^3e^{-|z|_2^2/(4R^2)} ,
 \tag{SPC15}
\]
where the shifted lattice Gaussian sum is uniformly \(O(R^3)\) for every shift and \(R\ge1\). Tonelli is applicable to all nonnegative terms. This is a full-source energy bound, not a claim that pointwise source potentials have a uniform positive lower bound throughout space.

For every realized finite \(T\), the probability \(\mu_T/m_T\) is a legitimate nonnegative trial on \(T\), so
\(m_T^2\le\operatorname{Cap}_R^F(T)I_R(\mu_T)\).
On a zero-mass set take both sides to be zero. Cauchy–Schwarz, SPC13 and SPC14 now give
\[
 \begin{split}
 (E m_T)^2
 &\le E\operatorname{Cap}_R^F(T)\ E I_R(\mu_T),\\
 E\operatorname{Cap}_R^F(T)
 &\ge
 \frac{c/\mathcal B_R^2}{C R^3\mathcal B_R/\lambda^2}
 \ge c'\frac{\lambda^2}{R^3\mathcal B_R^3}.
 \end{split}
 \tag{SPC16}
\]
No optimal capacity matrix inverse or sign of an optimizer is used. Random trials are allowed only after their actual realized support is fixed; their source \(w,F,V\) is deterministic throughout.

Finally PT5 with \(v=w\) says
\[
 \frac{E_{\rm first}\mathscr P_w(T)}V
 \le P(T\cap C'\ne\varnothing)\le2\delta_R-\delta_R^2,
\]
where \(C'\) is an independently sampled original sourced-plus-vacuum component, and the spin predictor uses fresh independent spins. The finite Hilbert inequality in SPC3, followed by PT's fixed-\(R\) full-source passage, proves the remainder of SPC4.

## 5. Evaluation on the unchanged SQ and the optimized floor

The exact RC2 list is
\[
 g(r)=G(re_1),\quad H(r)=(r+1)^{3/2}g(r),\quad
 H(n_j)\ge\eta>0,\quad H(r)\le C_{\rm rec}H(n_j)\ (r\le n_j),
 \quad R_j=\lfloor n_j/16\rfloor ,
 \tag{SPC17}
\]
with zero/repeated radii and a fixed initial segment removed. Running records are used in the unbounded-amplitude case, quasirecords with one finite \(C_{\rm rec}\) in the bounded case. This is precisely the adopted RC/IB list; no new list is selected here.

IB2–IB4 supply \(c_0\le a_R\le C_0\sqrt R\), the original infrared bound \(G(z)\le C/(1+|z|_\infty)\), and
\(G(z)\le C a_R(1+|z|_\infty)^{-3/2}\) for \(|z|_\infty\le R\).
The diagonal is included. Taking the smaller bound **before summing**, as already done in IB, gives
\[
 \sum_{|z|_\infty\le R}G(z)^2
 \le C\left[1+\sum_{r=1}^{\lfloor R\rfloor}
                       \min\{1,a_R^2/r\}\right]
 \le C a_R^2 L_R .
 \tag{SPC18}
\]
Split at a fixed multiple of \(a_R^2\), or at one if that is smaller. The lower bound \(a_R\ge c_0\) pays the diagonal; if the splitting point exceeds \(R\), the entire sum is \(O(a_R^2)\). Constants in the two envelopes only change fixed factors.

For the Gaussian far tail use CT3 at the **original same scale \(R\)**:
\(G(z)\le C\lambda_R/[R^2(1+|z|_\infty)]\) when \(|z|_\infty\ge R\).
Three-dimensional shell counting gives
\[
 \sum_{|z|_\infty>R}e^{-|z|_2^2/(4R^2)}G(z)^2
 \le C\frac{\lambda_R^2}{R^4}
          \sum_{r>\lfloor R\rfloor} e^{-r^2/(4R^2)}
 \le C\frac{\lambda_R^2}{R^3}=Ca_R^2 .
 \tag{SPC19}
\]
Thus \(\mathcal B_R\le C a_R^2L_R\). No SQ power envelope is extrapolated beyond its record endpoint, and no estimate is assigned to an arbitrary deleted graph. Inserting this into SPC4 gives the new \(c/(a_R^4L_R^3)\) bound.

The independent native radial-path mechanism is already IB14:
\(\delta_R\ge c a_R/(\sqrt R D_R)\).
Retaining it, rather than claiming it anew, proves the first inequality in SPC6.
To eliminate \(a_R\), put \(\ell_R=\log(2+R)\). The allowed amplitude range gives
\(D_R,L_R\le C\ell_R\), so
\[
 \delta_R\ge c\max\left\{
       \frac{a_R}{\sqrt R\,\ell_R},
       \frac1{a_R^4\ell_R^3}\right\}
 \ge c\left(\frac1{\sqrt R\,\ell_R}\right)^{4/5}
          \left(\frac1{\ell_R^3}\right)^{1/5}
 =\frac{c}{R^{2/5}\ell_R^{7/5}} .
 \tag{SPC20}
\]
The middle inequality is the elementary minimization of
\(\max\{Aa,Ba^{-4}\}\), whose unrestricted minimum is \(A^{4/5}B^{1/5}\). It needs no assumption that the actual amplitude attains the balancing value. The final rate is asymptotically larger than the old uniform \(R^{-1/2}\) lower bound. It is not uniformly larger than every parameter-specific IB14 value; SPC6 retains the maximum of the two valid bounds.

## 6. Fixed-scale passage and scope

The finite completion step uses only genuine finite normalized partitions and the exact PT exterior factorization. Its infinite use is SPC10, obtained at a fixed real \(R\) through actual free outer volumes, fixed physical endpoints, completed records with integer counts/zero crossings, and then nonnegative summable endpoint restoration. Repeated roots and zero-probability sectors retain their raw interpretations. It is not necessary to construct a finite component for an infinite union of three or four currents.

After that passage, CT9 and RC's original one/two-visit identities concern the actual translation-invariant state. The event \(T\subset Q_{MR}\) and the finite core occupation involve bounded functions of the completed sourced-plus-vacuum record. All \(G,F,V,\lambda\) in spatial estimates are the restored original-state quantities. In particular no Fourier maximum, MMS estimate, or translation invariance is imposed on the conditioned exterior.

For each fixed \(R\), \(T,C\) are finite almost surely; the full random measures \(\mu_T,\mu_C\) have masses bounded by the deterministic \(\sum_iq_i<\infty\). The energy sums are nonnegative and their expectations are bounded by SPC14, so Tonelli and increasing finite observer cutoffs justify their use. Every trial in the actual capacity is finite because its support is the realized finite \(T\). There is no unproved convergence of a random covariance inverse. Only after these fixed-\(R\) statements are established is \(R\) varied, either over all large real scales in SPC4 or over the one existing SQ list in SPC6.

The first-current set \(T\) is larger than the original odd set \(S\). A lower predictor bound for \(T\) does not imply the same lower bound for \(S\). The Binder conclusion is legitimate because PT specifically proves the needed upper predictor bound for this same original \(T\) law. It does not arise by reversing \(S\subset T\subset C\), and it does not control the additional attachment \(C\setminus T\) by a small upper budget.

There is no scale-independent positive predictor or Binder lower bound in this manuscript. A vanishing-deficit sequence can remain consistent with SPC4/SPC6. The SQ estimate also does not prove that every prescribed bad-scale sequence meets the existing SQ. Fixed pure-power normalization, nonzero full-real-mesh field convergence, uniqueness, all Schwartz mixed moments, scalar OS/clustering, and complete Möbius covariance are not jointly established in the full sense of the original problem. This does not withdraw the earlier conditional and variance-normalized OS results or other separately proved partial statements.

## 7. Exact inputs, reading, credit and verification

All peer paths below are at `13e635257ff78ef7da59c7dcd62d9c89bafb4f5b`. “P333” denotes `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`.

| Input | Exact canonical blob | Direct reading and use |
|---|---|---|
| [PT](https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md) | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | B read complete 241-LF main and its complete 220-LF review, blob bb12222d516babfd6ba623ff1992ef5279d01492. PT6–11 supply the exact exterior sums; PT5/PT14 supply the actual \(T\) predictor/capacity upper bound and fixed-\(R\) passage. |
| [CT](https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md) | 2b6493be12992cd915ec327625fee959b443fab1 | B read complete 243-LF main. CT3 and CT9 are used with their all-real original-law hypotheses. The separate CT review and its full WSO/FE/ADC/MMS primary ancestry were not freshly read by B. |
| [RC](original-component-riesz-capacity.md) | f69e616b5f9132d285a33df8bd3cc67958c647dd | Existing original mass/energy identities and exact SQ list. B's earlier complete RC review remains historical; current LF1–160 reread. |
| [IB](mixed-envelope-capacity-bounds.md) | fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b | B read the complete main again; earlier joint authorship disclosed. Its min-envelope sum, native path theorem and actual-kernel cancellation retain their original credit. |
| [Single-current occupancy](single-current-occupancy.md), §4 | existing unchanged owned input | B freshly read LF139–213, including the finite GKS partition supermodularity and zero-crossing component decomposition. SPC8 is this old ratio inequality, not a new general partition theorem. Its branch obstruction rules out a generic pointwise reverse visit comparison. |
| [CIC](https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md) | c6ee9bc1eceb40dfe330f7fa7e90efeeac721cc9 | Main and full review read for route selection. Its positive clock expectation and initial-height theorem are not premises of SPC4. |
| TC/P24 route screen | exact objects in the scratch batch21 intake | TC main LF1–327,526–562; HR main LF1–125,172–226; QH complete main 223 LF; FB main LF1–57,186–280. Their separate reviews were not newly read. These clarify other outstanding laws; none is a premise of SPC4. |

Root separately read the complete PT main and review, CT main and review, RC and IB mains, and LF1–210 of single-current occupancy, and checked the new chain as a coauthor. C separately reported complete PT/CT main-plus-review and RC/IB input preparation; that preparation is not yet a review of this new manuscript. The authors' checks do not replace the required new nonauthor review. The old RC/IB review statuses likewise do not certify this new combination. No whole-repository or literature priority claim is made.

No mathematical enumeration, simulation, numerical critical-coupling approximation or old checker was run. This proof uses finite partition algebra, existing actual critical-current laws, deterministic Gaussian sums and elementary inequalities. File identity checks are metadata operations. Only this new owned manuscript is written by B; no peer or old owned file is modified.

