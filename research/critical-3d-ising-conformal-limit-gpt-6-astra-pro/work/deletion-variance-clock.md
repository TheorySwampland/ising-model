# A variance clock for the entire current-deletion lifetime

Ising 3.3.1. Research date: 2026-10-07. Read checkpoint: `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`. Original obligation: O3. The fixed pure-power, full-sequence, non-Gaussian conformal-limit proposition remains open.

## 1. Result and attribution

The actual sourced-plus-vacuum deletion chain has an almost deterministic variance-loss trajectory when parametrized by its own predictable response clock, on any family whose original normalized fourth defect tends to zero. The control holds through the **entire source-extinction lifetime**, without a restriction on the number of deletions or a lower cutoff on the remaining variance. A macroscopic loss in any single deletion anywhere in that lifetime is consequently a positive certificate for the ORIGINAL fourth defect.

The essential new estimate integrates a conditional second moment against the actual predictable loss, whose total mean is at most one. Bounding it by the number of steps instead would discard this lifetime conclusion. The clock speed in raw deletion count remains random and uncontrolled.

The annealed contraction, linear variance budget, and relative fourth-defect history stability are already peer results. They are adopted, not claimed as new here. In particular, [the peer annealed theorem](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md), Theorem 1 and (13)--(17), improves this unit's [replica iteration](replica-deletion-iteration.md) from `4^m delta -> 0` to `m delta -> 0`; [the peer relative theorem](../../critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect.md), (11)--(19), already combines it with this unit's [magnetic resolvent](magnetic-resolvent-defect-persistence.md). Their actual pinned proofs were read and reconstructed before this continuation.

[Source record](../input/sources/deletion-variance-clock.json) | [Independent proof audit](review-deletion-variance-clock.md) | [Independent exact checker](../checks/check_deletion_variance_clock.py) | [Check report](../output/deletion-variance-clock-checks.json)

## 2. Exact model and inherited finite identity

Let H be a finite free, zero-field Ising pair ferromagnet with finite nonnegative couplings. Fix a nonzero nonnegative source w, and retain all surviving source coefficients and couplings after every deletion. For an induced set A write

\[
 M_{w,A}=\sum_{x\in A}w_x\sigma_x,\quad
 V_w(A)=E_A M_{w,A}^2,\quad D_w(A)=-\kappa_{4,A}(M_{w,A}),\quad
 T_w(A)=\kappa_{6,A}(M_{w,A}).                         \tag{1}
\]

Put V=V_w(H), D=D_w(H), and delta=D/(2V^2). Finite four-point switching, including repeated labels, gives D>=2 sum_x w_x^4>0. Since E M^4>=(E M^2)^2, 0<delta<=1. The same bounds hold in every nonextinct remainder.

At A_j, choose ORDERED marks a,b with probability w_a w_b G_{A_j}(a,b)/V_j, draw independent currents with parity boundaries a triangle b and empty, and delete the **complete positive-support component** of the marked a in their union. Repeated marks remain marked when their parity cancels. This is Q_{w,A_j}. Set A_0=H and A_{j+1}=A_j minus that component. At V_j=0 keep the process fixed and put V_j=D_j=T_j=0 thereafter. The filtration F_j contains the full history through A_j.

Every nonextinct deletion removes at least one positive-source vertex. Consequently

\[
 \tau_{\rm ext}:=\inf\{j:V_j=0\}\le n_w:=|\{x:w_x>0\}|. \tag{2}
\]

This is a deterministic source-count bound, independent of the ambient graph size. There is no infinite-horizon optional-stopping assumption hidden below.

### 2.1 Reconstruct the annealed input

For current partition Z_A and W_A=Z_A^2, let B_{2,w}(S) be the intrinsic sum of two currents connected on all of S with boundaries a triangle b and empty, summed over ordered marks with weights w_a w_b. Let B_{4,h}(S) instead have boundaries a triangle b and c triangle d, with weights h_a h_b h_c h_d. Both activities sum every integer multiplicity and include a marked singleton. They do not contain any ambient variance normalizer.

Complete-component factorization and four-point switching give

\[
 Q_{w,A}(K)=\frac{B_{2,w}(K)W_{A\setminus K}}{V_w(A)W_A},\qquad
 D_h(A)=\frac2{W_A}\sum_{S\ne\varnothing}B_{4,h}(S)W_{A\setminus S}. \tag{3}
\]

The component contains all formal source marks on the switching event; crossing edges have zero counts in both currents, and the exterior contributes precisely W. Thus attached vacuum components are not omitted. Substitution and the nonnegative exchange of the disjoint K,S sums prove

\[
 E_{Q_{w,A}}D_h(A\setminus K)
 =\frac2{V_w(A)W_A}\sum_{S\ne\varnothing}
 B_{4,h}(S)V_w(A\setminus S)W_{A\setminus S}
 \le D_h(A).                                           \tag{4}
\]

The last inequality is ordinary GKS for the nonnegative w variance. It is not deterministic fourth-cumulant monotonicity. It holds for arbitrary nonnegative h, but only h=w is needed here. Source extinction in the inner sum causes no division by zero. Formula (4) is the peer's theorem, reconstructed here to specify the exact dependency.

Define Delta_j=V_j-V_{j+1}>=0. The exact switching mean and the sixth-order coefficient of the replica identity are

\[
 E[\Delta_j\mid\mathcal F_j]=\frac{D_j}{2V_j},\qquad
 E[D_{j+1}\mid\mathcal F_j]
 =D_j+6E[\Delta_j^2\mid\mathcal F_j]-\frac{T_j}{2V_j}.   \tag{5}
\]

The second equality follows by expanding
E_Q f_{A\setminus K}(z)^2=(f_A f_A''-(f_A')^2)/V_w(A)
through z^4, as in this unit's replica note (11). All divided expressions in (5) are assigned zero at extinction. Equation (4) makes D_j a nonnegative supermartingale, and (5) gives

\[
 E[\Delta_j^2\mid\mathcal F_j]\le\frac{T_j}{12V_j}.       \tag{6}
\]

Also E[V_j^2-V_{j+1}^2|F_j]=D_j-E[Delta_j^2|F_j]<=D_j. Summing and using E D_j<=D yields the inherited budget

\[
 E\ell_m\le E(1-v_m^2)\le B_m:=\min\{1,2m\delta\},
 \qquad v_j=V_j/V,\quad\ell_j=1-v_j.                    \tag{7}
\]

The random denominator V_j has not been replaced by V inside a one-step expectation.

### 2.2 A second moment relative to the actual drift

For every nonnegative weighted finite Ising source the ordinary paired Lee--Yang product is

\[
 f(z)=e^{Bz^2}\prod_k(1+r_kz^2),\quad B\ge0,\ r_k>0,
 \quad \sum_k r_k<\infty.
\]

Its logarithm gives D=12 sum r_k^2 and T=240 sum r_k^3. Hence T<=(10/sqrt(3))D^{3/2}. This scalar power-sum argument uses neither coupling monotonicity nor ordering of complex zeros. The weighted Ising property and product are stated in [Newman--Wu, Section 1 and Proposition 13](https://arxiv.org/html/1708.08820v3).

Combining it with (5)--(6), in EACH actual remainder, gives the central estimate

\[
 \boxed{E[\Delta_j^2\mid\mathcal F_j]
 \le\frac5{6\sqrt3}\frac{D_j^{3/2}}{V_j}
 =\frac5{3\sqrt3}\sqrt{D_j}\,E[\Delta_j\mid\mathcal F_j].} \tag{8}
\]

The second form permits integration against the loss itself. Introducing a lower bound on V_j is unnecessary.

## 3. Lifetime clock theorem

Define the actual normalized jump J_j, predictable increment a_j, clock C_k, and compensated process Z_k by

\[
 J_j=\Delta_j/V,\qquad
 a_j=\begin{cases}D_j/(2VV_j),&V_j>0,\\0,&V_j=0,\end{cases}
 \qquad C_k=\sum_{j<k}a_j,\qquad Z_k=\ell_k-C_k.          \tag{9}
\]

C is increasing and E[J_j|F_j]=a_j. Thus Z is a square-integrable martingale on every bounded horizon and on the entire lifetime (2). C is a clock determined by the actual successive domains, not a prescribed deterministic time scale.

Put c_0=5sqrt(2)/(3sqrt(3)) and Q_m=sum_{j<m}J_j^2.

**Theorem 1.** For every integer m>=0,

\[
 \boxed{E Q_m,\quad E Z_m^2
 \le 2c_0\sqrt{\delta\,E\ell_m}
 \le 2c_0\sqrt{\delta B_m}.}                            \tag{10}
\]

Consequently, for epsilon>0, each of the following two probability bounds holds separately:

\[
 \boxed{P\!\left(\max_{0\le k\le m}|\ell_k-C_k|\ge\varepsilon\right),\quad
 P\!\left(\max_{0\le j<m}J_j\ge\varepsilon\right)
 \ \le\min\{1,2c_0\sqrt{\delta B_m}/\varepsilon^2\}.}     \tag{11}
\]

The empty maximum for m=0 is zero. All these conclusions hold over the entire source-extinction lifetime with B_m replaced by 1, independent of n_w.

**Proof.** Let H_m=max_{0<=j<=m}D_j. Equation (8), predictability of D_j, and nonnegative finite summation give

\[
 \begin{split}
 E Q_m
 &\le\frac5{3\sqrt3\,V}E\sum_{j<m}\sqrt{D_j}\,a_j\\
 &=\frac5{3\sqrt3\,V}E\sum_{j<m}\sqrt{D_j}\,J_j\\
 &\le\frac5{3\sqrt3\,V}E[\sqrt{H_m}\,\ell_m].
 \end{split}                                           \tag{12}
\]

Replacing a_j by J_j inside this expectation is legitimate because sqrt(D_j) is measurable before deletion j+1 and E[J_j|F_j]=a_j. The maximum H_m is introduced only AFTER that conditional-expectation step. It is not incorrectly treated as predictable.

Write b=E ell_m. The nonnegative-supermartingale maximal inequality gives P(H_m>t^2)<=min{1,D/t^2}. Since 0<=ell_m<=1, no independence is required for

\[
 E[\ell_m\mathbf1_{\{\sqrt{H_m}>t\}}]\le\min\{b,D/t^2\}.
\]

If b=0, ell_m=0 almost surely and there is nothing to prove. Otherwise the layer-cake identity gives

\[
 E[\sqrt{H_m}\,\ell_m]
 \le\int_0^\infty\min\{b,D/t^2\}\,dt
 =2\sqrt{Db}.                                          \tag{13}
\]

The integration threshold is sqrt(D/b). Combining (12)--(13) and sqrt(D)/V=sqrt(2delta) proves the Q_m bound in (10). Martingale orthogonality gives

\[
 E Z_m^2=E\sum_{j<m}\operatorname{Var}(J_j\mid\mathcal F_j)
 \le E Q_m.
\]

For the first event in (11), apply the probability maximal inequality to the nonnegative submartingale |Z_k|^2; its constant is one. For the second event, a jump of size epsilon contributes at least epsilon^2 to Q_m. Markov and (10) prove both statements. The source-count bound (2) allows m=n_w and then B_m<=1 for the whole lifetime. QED.

No cutoff on D_j or V_j is needed. In particular the last deletion into extinction is included, and a rare upward excursion of D_j is paid through (13), not silently discarded. The two events in (11) have separate bounds; their union is not asserted to satisfy the same bound without an additional argument.

## 4. Mean control and a time change

Because every J_j>=0 and sum J_j=ell_m<=1, Q_m<=ell_m^2<=1 pathwise. Thus its right side in (10) may be capped at one. Doob's maximal-expectation inequality gives

\[
 \boxed{E\max_{k\le m}|Z_k|^2\le8c_0\sqrt{\delta B_m},
 \qquad E\max_{k\le m}|Z_k|
 \le\sqrt{8c_0}\,(\delta B_m)^{1/4}.}                   \tag{14}
\]

The maximum of Z is not bounded by one, so these left sides are not separately capped at one. The factor four in the maximal-expectation inequality is distinct from the constant-one probability inequality used above.

At extinction ell=1, and bounded optional stopping gives E C_{tau_ext}=1 exactly. Its random value converges to 1 in L2 as delta->0, uniformly over all finite graphs and nonnegative sources under consideration. If desired, the bound H_m<=2V^2 improves the full-lifetime square-sum estimate slightly: integrating the maximal tail only up to sqrt(2)V gives

\[
 \boxed{E Q_{\tau_{\rm ext}}\le
 \min\{1,c_0(2\sqrt\delta-\delta)\}.}                    \tag{15}
\]

The simple 2c_0 sqrt(delta) form will be retained in the remaining displayed conclusions.

The predictable increments have a separate bound. In a nonextinct remainder let delta_j=D_j/(2V_j^2)<=1. Then

\[
 a_j^2=\delta\frac{D_j}{D}\delta_j\le\delta\frac{D_j}{D},
 \qquad
 \boxed{P(\max_{j<\tau_{\rm ext}}a_j\ge\varepsilon)
 \le\min\{1,\delta/\varepsilon^2\}.}                    \tag{16}
\]

Integration gives E max a_j<=2sqrt(delta) (the bound 2sqrt(delta)-delta is also valid since a_j<=1).

For 0<=t<=1 define the clipped inverse clock

\[
 \rho(t)=\min\bigl(\{j\le\tau_{\rm ext}:C_j\ge t\}
                  \cup\{\tau_{\rm ext}\}\bigr).         \tag{17}
\]

On a first crossing, 0<=C_{rho(t)}-t<=max a_j. If no crossing exists, C_ext<t<=1, so |ell_ext-t|=1-t<=1-C_ext=Z_ext. These two cases give the PATHWISE inequality

\[
 \sup_{0\le t\le1}|\ell_{\rho(t)}-t|
 \le\max_{j\le\tau_{\rm ext}}|Z_j|+\max_{j<\tau_{\rm ext}}a_j. \tag{18}
\]

Consequently

\[
 \boxed{E\sup_{0\le t\le1}|\ell_{\rho(t)}-t|
 \le\min\{1,\sqrt{8c_0}\,\delta^{1/4}+2\sqrt\delta\}.}   \tag{19}
\]

This is uniform L1 convergence to the unit variance-loss ramp in the actual predictable clock. It is not almost-sure convergence across unrelated models, an ODE in deletion count, or a statement about the speed of source-scale evolution. Optimality of the displayed exponents and constants is not claimed.

## 5. A lifetime non-Gaussianity certificate

**Corollary 2.** If a genuine finite experiment has probability p that at some deletion its variance loss is at least epsilon times the ORIGINAL V, then

\[
 \boxed{\delta\ge\frac{27}{200}\,\varepsilon^4p^2.}          \tag{20}
\]

This follows directly by squaring (11) with B=1, since 4c_0^2=200/27. There is no deletion-count factor in the certificate, and no renormalization by the smaller variance at the time of the event. An event describing a large fraction of V_j instead of V would not give (20).

The criterion also gives an equivalence for arbitrary sequences of the stated finite models:

\[
 \delta\longrightarrow0
 \quad\Longleftrightarrow\quad
 \max_{j<\tau_{\rm ext}}J_j\longrightarrow0
       \text{ in probability}
 \quad\Longleftrightarrow\quad E Q_{\tau_{\rm ext}}\longrightarrow0. \tag{21}
\]

Indeed the forward implications follow from (11) and (15). In the other direction delta=E J_0<=E max J_j, and 0<=max J_j<=1. Also delta^2<=(E J_0^2)<=E Q_ext by Jensen, while Q_ext<=max J_j. Thus no source-law tightness or continuum current construction is needed for (21).

For completeness, standardized nonnegative Ising sources obey

\[
 M_w/\sqrt V\Rightarrow N(0,1)\quad\Longleftrightarrow\quad\delta\to0. \tag{22}
\]

One direct proof avoids any disputed higher-moment spectator inequality. In the Lee--Yang product of the standardized source, sum r_k^2=delta/6 and max r_k<=sqrt(delta/6). On every fixed complex disk, once max r_k |z|^2<1/2, the logarithm of the product is z^2/2+O_R(delta), using log(1+u)=u+O(u^2) and B+sum r_k=1/2. This proves locally uniform generating-function convergence and the forward Gaussian conclusion. Conversely the same product gives the ordinary scalar Wick bound E(M/sqrt(V))^6<=15: each factor 1+r_k z^2 is coefficientwise bounded by exp(r_k z^2), so the full generating function is coefficientwise bounded by exp(z^2/2). This sixth-moment bound gives uniform integrability of the fourth moments; Gaussian law convergence therefore forces delta->0. This is a familiar scalar diagnostic, reconstructed here to relate (21) to Gaussianity, not claimed as a new Lee--Yang theorem.

The new geometric formulation is therefore that asymptotic Gaussianity of a nonnegative source is equivalent to the absence of a macroscopic ORIGINAL-variance jump anywhere in its actual deletion lifetime. The proof supplies no positive jump probability for the prescribed critical lattice.

## 6. The prescribed critical free state

Fix f>=0, f nonzero, in C_c^infinity(R^3), set w_{N,x}=f(x/N), and take N sufficiently large that w_N is nonzero. First fix such an N. Work in genuine free outer boxes Lambda containing its finite support, at the original nearest-neighbor critical coupling. The lifetime is at most n_N positive-source sites, uniformly in Lambda. Apply all finite statements before taking Lambda to Z^3.

The original V_{N,Lambda}, D_{N,Lambda}, T_{N,Lambda} converge through finite spin moments; V_N,D_N are positive at each such fixed N. Thus (10)--(20) pass as finite-box limsup bounds with their original infinite-volume normalizers. Only afterward let N grow. A unique law of the full infinite random-domain deletion history is neither needed nor asserted.

For an especially explicit formulation put

\[
 p_N(\varepsilon)=\limsup_{\Lambda\uparrow\mathbb Z^3}
 P_{N,\Lambda}\!\left(\max_{j<\tau_{\rm ext}}
 \frac{V_{N,\Lambda,j}-V_{N,\Lambda,j+1}}{V_{N,\Lambda}}
 \ge\varepsilon\right).
\]

Then the actual critical source satisfies

\[
 \boxed{p_N(\varepsilon)\le\min\{1,2c_0\sqrt{\delta_N}/\varepsilon^2\},
 \qquad \delta_N\ge(27/200)\varepsilon^4p_N(\varepsilon)^2.} \tag{23}
\]

Moreover delta_N->0 iff p_N(epsilon)->0 for every epsilon>0: for the reverse implication use delta_{N,Lambda}=E J_0<=epsilon+P(max J>=epsilon) and then take the indicated limits. This statement is directly about the specified free state and finite-box experiments, not an abstract surrogate cluster model.

A positive limsup of p_N(epsilon) would give a positive limsup original fourth defect; a positive liminf would give a positive liminf. Neither is established here. The actual normalized field's tightness and moment-transfer results may be used subsequently to translate such a proved positive defect into a non-Gaussian tangent. They still would not alone provide the target's fixed power, full-sequence uniqueness or complete conformal covariance.

## 7. Calibration and remaining estimate

For n independent equal-source spins, genuine Q deletes one uniformly chosen remaining singleton. Exactly

\[
 V_j=n-j,\quad D_j=2(n-j),\quad J_j=a_j=1/n\ (j<n),
 \quad C_j=\ell_j=j/n,\quad\delta=1/n.
\]

This realizes a vanishing-defect lifetime with no macroscopic jump and zero clock martingale. A single spin gives delta=1 and J_0=1, testing extinction and the strict positive-source convention. Neither family is a substitute for the fixed three-dimensional critical state.

The independent checker constructs the full Q kernel from exact zero/positive-even/odd current sums and independently computes all induced spin moments. It checks the actual conditional drift, replica coefficient, annealed contraction, full-lifetime square sums, martingale quadratic variation, both separate maximal events, and the clipped inverse clock. The general theorem is the proof above; finite regression is a check of its normalization and boundary conventions.

The active geometric question is now concrete: can the prescribed critical source be shown to have a uniformly positive probability of an original-variance jump anywhere in the complete deletion history? A proof would close a genuine non-Gaussianity gap through (23). Merely deleting many sites, observing small remainders, obtaining a large fraction of the REMAINING variance, or showing that the predictable clock totals one does not provide that probability. The independent augmented/augmented meeting comparison remains a distinct challenger; its failed local-fusion shortcut is recorded separately.
