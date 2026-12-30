# Conditioned current hits as a fixed Hilbert-space MMSE

第66批经[完整非作者审稿](review-conditioned-hit-hilbert-and-disagreement.md)采用。数学正文保持；下文待审措辞保留冻结历史。仅有限终点记录与所述 separator 情形，尚无无限记录或 R-first 恢复结论。[来源与实际阅读](../input/conditioned-hit-hilbert-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Author: **retained_profile_continuation**. This is a complete finite-model candidate prepared for independent review; its frozen identity is recorded separately. The new statement identifies the entire current-hit budget remaining inside a fixed full hard record as an ordinary conditional Hilbert-space variance. Its exact decrease under the original rational erasure clocks retains both the actual target gain and the deletion-likelihood variance gain.

The general CL18 sign for a new pin outside the specified hit set, the scale-uniform high-strength recovery rate, and the original non-Gaussian conformal-limit problem remain open. All results below retain the same original spin law. In particular, the target may be supported entirely outside the observation set.

## 1. Finite model and the established component identity

Let $V$ be a finite loop-free graph, with finite ferromagnetic edge couplings $J_e\ge0$ and arbitrary finite real site fields $h_x$. All induced graphs inherit these couplings and restricted fields. Use normalized partitions
\[
Z_U(J,h)=2^{-|U|}\sum_{\sigma_U}
\exp\left(\sum_{e\subset U}J_e\sigma_{e^-}\sigma_{e^+}
+\sum_{x\in U}h_x\sigma_x\right),\qquad Z_\varnothing=1.
\]
Write $\mu_h$ for the corresponding spin law on $V$. The target is the positive linear observable $Z=\sum_{x\in V}b_x\sigma_x$, with deterministic $b_x\ge0$; the use of $Z$ for this observable is distinguished from partition functions by the latter's subscript.

For a nonempty $C\subset V$ containing ordered physical labels $x,y$, let $W_{xy}(C)$ be the sum of the two internal current weights with boundaries $A_{xy}=\{x\}\mathbin\triangle\{y\}$ and $\varnothing$, restricted to their union being connected on all of $C$. The edge weight is $J_e^{n_e}/n_e!$. Repeated labels have empty parity sources but retain the physical root, so $W_{xx}(\{x\})=1$. Put
\[
W_Z(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C)\ge0.
\]
This is entrywise positivity summed against nonnegative coefficients; it does not presume that each matrix $W(C)$ is positive semidefinite.

The HP signed-field component identity gives
\[
\operatorname{Var}_h Z=\sum_{\varnothing\ne C\subset V}W_Z(C)r_C(h)^2,
\qquad
r_C(h)=\frac{Z_{V\setminus C}(J,h)}{Z_V(J,h)}.
\tag{D1}
\]
Define the hit functional
$H_h(T)=\sum_{C:C\cap T\ne\varnothing}W_Z(C)r_C(h)^2$.
It is a positive component sum. Its identification with an actual hard-spin prediction energy is not assumed. Section 2 also provides a direct positive-replica verification of D1, without assigning probabilities to signed currents.

## 2. Positive disagreement representation, including its normalization

Take two independent actual spin configurations $\sigma,\tau\sim\mu_h$ and let $D=\{x:\sigma_x\ne\tau_x\}$. Then
\[
\mathbb P_h(D)=
\frac{2^{-|V|}Z_D(2J,0)\,Z_{V\setminus D}(2J,2h)}
{Z_V(J,h)^2}.
\tag{D2}
\]
Indeed $a_x=(\sigma_x+\tau_x)/2$ is a $\{\pm1\}$ spin on $V\setminus D$, and $d_x=(\sigma_x-\tau_x)/2$ is a $\{\pm1\}$ spin on $D$. Their joint energy is
$2\sum_eJ_e(a_{e^-}a_{e^+}+d_{e^-}d_{e^+})+2\sum_xh_xa_x$.
Edges crossing $D$ have zero contribution. The two sums over spins on their disjoint supports supply $2^{|V|}$, whereas the original pair normalization is $2^{-2|V|}$. This proves the factor $2^{-|V|}$. Conditionally on $D$, the $d$ spins have the zero-field Ising law at coupling $2J$ on $D$, independently of the $a$ spins. Arbitrary common signed $h$ still gives a positive probability in D2.

Fixed-total-current coloring gives, for each connected marked $C$,
\[
W_{xy}(C)=2^{1-|C|}
\sum_{\substack{\partial n=A_{xy}\\
\text{support of }n\text{ with the roots is connected on }C}}
w_{2J,C}(n).
\tag{D3}
\]
All edges in this sum lie in the induced graph on $C$. To prove it, take a total multigraph with $m=\sum_en_e$ labelled edge copies and connected support on $C$. Its incidence constraints over $\mathbb F_2$ have rank $|C|-1$. There are exactly $2^{m-|C|+1}$ choices of the first current with prescribed boundary $A_{xy}$; the second then has boundary $\varnothing$. The two-current weight summed over these choices is $w_{J,C}(n)$ times this number, and $2^m w_{J,C}(n)=w_{2J,C}(n)$. The singleton rooted case has rank zero and is included. There is no occupation cutoff.

For a single-spin target $Z=\sigma_x$, conditionally on the actual $D$, sample an independent vacuum current at coupling $2J$ on $D$, with normalizer $Z_D(2J,0)$. Its rooted component is defined only when $x\in D$, and the following integrand is zero otherwise. Then
\[
H_h^x(T)=
2\mathbb E_h\left[
\mathbf1_{\{x\in D\}}
\mathbf1_{\{C_n(x)\cap T\ne\varnothing\}}
\right].
\tag{D4}
\]
For verification, specify the component $C_n(x)=C$, sum the vacuum current on $D\setminus C$, and then sum $D\setminus C$. D2 applied on $V\setminus C$ makes that last sum
$2^{|V|-|C|}Z_{V\setminus C}(J,h)^2$.
Together with the outer factor $2\cdot2^{-|V|}$, this is precisely the coefficient $2^{1-|C|}$ in D3.

For general positive $Z$, the corresponding positive **unnormalized** measure has atoms $(D,x,y,n)$, where $x,y\in D$ are ordered and $\partial n=A_{xy}$, of weight
\[
2^{1-|V|}b_xb_y\,w_{2J,D}(n)\,
\frac{Z_{V\setminus D}(2J,2h)}{Z_V(J,h)^2}.
\tag{D5}
\]
Its total mass is $\operatorname{Var}_h Z$. This follows directly from
$\operatorname{Var}_h Z=\tfrac12\mathbb E[(Z(\sigma)-Z(\tau))^2]
=2\mathbb E[(\sum_{x\in D}b_xd_x)^2]$
and the ordinary single-current expansion of the conditional $2J$ zero-field correlations on $D$. Extracting its rooted component and using the same complementary sum as in D4 gives total component mass $W_Z(C)r_C(h)^2$, verifying D1 and its hit restriction. The marked component contains both labels, because its total boundary is $A_{xy}$.

Thus D5 must be divided by $\operatorname{Var}_h Z$ before being used as a probability; the zero-variance case is trivial and requires no division. The disagreement-set marginal is source tilted. It cannot be replaced by the unweighted D2 law after inserting general target labels.

**Primary attribution.** The zero-field XOR/single-current coupling is established in Hansen–Jiang–Klausen, *A General Coupling for Ising Models and Beyond*, [arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2), revised 5 August 2026, EJP 31 (2026), paper 117, [DOI 10.1214/26-EJP1573](https://doi.org/10.1214/26-EJP1573). Their Proposition 3 and appendices relate double currents to a $2J$ single current on the agreement-edge graph of XOR spins; the inserted-source version changes the XOR law. That zero-field principle is credited to this work and its stated predecessors. The elementary derivation here explicitly selects the negative XOR color class and keeps arbitrary common signed fields. It does not assert that their zero-field proposition already states this signed-field extension.

Nor is D2 an FKG law for arbitrary signed fields. For two sites, take $\tanh J=1/3$, $\tanh h_x=1/2$ and $h_y=-h_x$. Direct two-spin sums give $m_x=4/11$, $m_y=-4/11$, and $\mathbb E[\sigma_x\sigma_y]=1/11$. For $\eta=\sigma\tau$,
\[
\operatorname{Cov}(\eta_x,\eta_y)
=\mathbb E[\sigma_x\sigma_y]^2-m_x^2m_y^2
=-135/14641<0.
\tag{D6}
\]
The disagreement-indicator covariance is one fourth of D6. This rules out an automatic FKG argument for D2; it is not a counterexample to CL18.

## 3. A fixed full-record Hilbert vector

Fix the original finite law and a deterministic full hard observation set $I\subset V$. For every $C$ avoiding $I$, define on the **same original spin sample**
\[
L_C(\sigma)=
\exp\left(
-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_{e^-}\sigma_{e^+}
-\sum_{x\in C}h_x\sigma_x
\right),\qquad
r_C^A=\mathbb E_h[L_C\mid\sigma_A],\quad A\subset I.
\tag{D7}
\]
These are bounded finite-model conditional-expectation martingales. Given $\sigma_A$, the graph is $V\setminus A$ with fields
$h_j^A=h_j+\sum_{i\in A}J_{ij}\sigma_i$.
Multiplication by $L_C$ cancels all interactions incident to $C$, including those with the actual pins, and all original fields on $C$. The normalized average of the now isolated spins on $C$ is one. Therefore
\[
r_C^A=
\frac{Z_{V\setminus(A\cup C)}(J,h^A)}
{Z_{V\setminus A}(J,h^A)}.
\]
The numerator only restricts $h^A$ to its remaining graph. No field from the deleted $C$ is added. These exact ratios are not evaluated under an independently sampled deleted spin law.

Define the finite-dimensional, $I$-measurable Hilbert vector
\[
\Psi_I=
\left(
\mathbb E_h[Z\mid\sigma_I],
\left(\sqrt{W_Z(C)}\,r_C^I\right)_{C\cap I=\varnothing}
\right).
\tag{D8}
\]
For every deterministic $B\subset I$, pointwise in its actual pin values,
\[
\boxed{
H_{\mu_h(\cdot\mid\sigma_B)}(I\setminus B)
=
\mathbb E_h\left[
\left\|\Psi_I-\mathbb E_h[\Psi_I\mid\sigma_B]\right\|^2
\,\middle|\,\sigma_B
\right].
}
\tag{D9}
\]
Here and below the conditioned hit functional is computed on $V\setminus B$ with its actual fields $h^B$. Target spins already pinned contribute constants and hence no covariance. Each coefficient $W_Z(C)$ for $C\cap B=\varnothing$ is the same internal coefficient as in the original graph.

To prove D9, the first coordinate contributes
\[
\operatorname{Var}(\mathbb E[Z\mid\sigma_I]\mid\sigma_B)
=\operatorname{Var}(Z\mid\sigma_B)
-\mathbb E[\operatorname{Var}(Z\mid\sigma_I)\mid\sigma_B].
\]
D1 after the complete hard record identifies the last term as
$\sum_{C\cap I=\varnothing}W_Z(C)\mathbb E[(r_C^I)^2\mid\sigma_B]$.
The remaining coordinates contribute precisely this sum minus
$\sum_{C\cap I=\varnothing}W_Z(C)(r_C^B)^2$, by D7 and the tower property. D1 after $B$ leaves exactly the components that avoid $B$ and meet $I\setminus B$, proving D9. In particular
$\mathbb E\|\Psi_I-\mathbb E\Psi_I\|^2=H_h(I)$.

For a next pin $i\in I\setminus B$, put
$v_i(B)=\operatorname{Var}(\sigma_i\mid\sigma_B)>0$.
Write $H_B=H_{\mu_h(\cdot\mid\sigma_B)}(I\setminus B)$. Conditional variance reduction in D9 gives the exact nonnegative decrement
\[
\boxed{
\begin{aligned}
H_B-\mathbb E[H_{B\cup\{i\}}\mid\sigma_B]
&=\frac{\operatorname{Cov}(Z,\sigma_i\mid\sigma_B)^2}{v_i(B)}\\
&\quad+\sum_{C\cap I=\varnothing}W_Z(C)
\,\mathbb E\left[
(r_C^{B\cup\{i\}}-r_C^B)^2\mid\sigma_B
\right]\ge0.
\end{aligned}}
\tag{D10}
\]
The first coordinate has this covariance with $\sigma_i$ because $i\in I$ and conditional expectation onto $\sigma_I$ preserves it. For a binary spin, its conditional predictor is affine, and its prediction gain is the stated squared covariance divided by $v_i(B)$. All second-coordinate increments are genuine second moments under the same conditional spin law.

Taking $B=\varnothing$ and $I=T$ proves the CL18 nonpositive sign when the new pin $i$ belongs to the hit set. A separate elementary case is when $i\notin T$ and deleting $T$ separates $i$ from every vertex with $b_x>0$: every contributing component avoiding $T$ then also avoids $i$. Subtracting this entire complement sum from the total variance and using the D7 martingale on it proves the same sign. This latter argument does not assert that $\sigma_i$ lies in the fixed record of D8. No sign for general $i\notin T$ is obtained.

## 4. The original complete erasure clocks and their actual gains

Let $q_i>0$ be deterministic precisions on the finite set $I$. Take independent $U_i\sim\mathrm{Unif}(0,1)$, independent of the original spins, and set
\[
\tau_i=\frac{U_i}{q_i(1-U_i)},\qquad
B_\alpha=\{i\in I:\tau_i\le\alpha\},\qquad
\mathsf E_\alpha=(B_\alpha,\sigma_{B_\alpha}),\quad \alpha\ge0.
\tag{D11}
\]
This is exactly the original rational erasure law
$\pi_i(\alpha)=\alpha q_i/(1+\alpha q_i)$.
Every failure flag is part of $\mathsf E_\alpha$. The survival probability is $(1+\alpha q_i)^{-1}$ and the hazard of an unrevealed site is $q_i/(1+\alpha q_i)$. The whole reveal history contains independent clock metadata; conditional on the current mask and its observed spins, that metadata gives no further spin information. Hence the posterior remains the original $\mu_h(\cdot\mid\sigma_{B_\alpha})$. If some $q_i=0$, take $\tau_i=\infty$ and restrict terminal full-revelation claims to the positive-precision support.

For each fixed strength, the hard comparison record is $(\sigma_I,B_\alpha)$, which contains $\mathsf E_\alpha$. Adjoining this spin-independent mask does not change the hard predictor $\mathbb E[Z\mid\sigma_I]$. This is the nesting used in the projection identities below; the erasure flags are not claimed to be measurable from $\sigma_I$ alone. The time filtration for D13 contains only the reveal history up to the current strength.

Averaging D9 gives
\[
\mathcal H(\alpha):=\mathbb E H_{B_\alpha}
=
\mathbb E\left\|
\Psi_I-\mathbb E[\Psi_I\mid\mathsf E_\alpha]
\right\|^2.
\tag{D12}
\]
The actual process $H_{B_\alpha}$ is a nonnegative supermartingale in the reveal-history filtration. It need not decrease on each realized reveal branch. At finite $V,I$, the exact expected drift is
\[
\boxed{
\begin{aligned}
-\mathcal H'(\alpha)
&=\mathbb E\sum_{i\in I\setminus B_\alpha}
\frac{q_i}{1+\alpha q_i}
\Bigg[
\frac{\operatorname{Cov}(Z,\sigma_i\mid\sigma_{B_\alpha})^2}
{v_i(B_\alpha)}\\
&\hspace{38mm}
+\sum_{C\cap I=\varnothing}W_Z(C)
\mathbb E\left[
(r_C^{B_\alpha\cup\{i\}}-r_C^{B_\alpha})^2
\,\middle|\,\sigma_{B_\alpha}
\right]
\Bigg].
\end{aligned}}
\tag{D13}
\]
In the inner conditional expectation the realized set $B_\alpha$ is held fixed. The generator of the independent clocks gives D13 by applying D10 to each eligible jump. Equivalently, one may differentiate the finite smooth sum over masks. Simultaneous reveal times have probability zero. Integrating D13 between finite strengths gives the expected compensator identity; no new spin samples or replacement current laws enter.

The two coordinate groups split this budget exactly:
\[
\begin{aligned}
\Delta_Z(\alpha)
&=\mathbb E\left|
\mathbb E[Z\mid\sigma_I]-\mathbb E[Z\mid\mathsf E_\alpha]
\right|^2,\\
\mathcal L(\alpha)
&=\sum_{C\cap I=\varnothing}W_Z(C)
\mathbb E\left|r_C^I-r_C^{B_\alpha}\right|^2,\\
\mathcal H(\alpha)&=\Delta_Z(\alpha)+\mathcal L(\alpha).
\end{aligned}
\tag{D14}
\]
Thus $-\Delta_Z'$ is the first term of D13 and $-\mathcal L'$ is its second term. In the uncentered convention
$\mathcal P(\mathcal O;F)=\mathbb E[\mathbb E(F\mid\mathcal O)^2]$,
the quantity $\Delta_Z$ is exactly
$\mathcal P(\sigma_I;Z)-\mathcal P(\mathsf E_\alpha;Z)$; no zero-mean assumption is needed. The positive likelihood-coordinate MMSE is retained rather than replaced by a mean or dropped from an identity.

For completeness, the same finite upper budget applies to a real target $F$ satisfying
$|F(\tau)-F(\sigma)|\le Z(\tau)-Z(\sigma)$ whenever $\sigma\le\tau$.
Conditionally on each actual $\sigma_B$, monotone coupling makes both predictors
$\mathbb E[Z\pm F\mid\sigma_I]$ increasing in the remaining observed spins. Conditional ferromagnetic association then gives
$\operatorname{Var}(\mathbb E[F\mid\sigma_I]\mid\sigma_B)
\le\operatorname{Var}(\mathbb E[Z\mid\sigma_I]\mid\sigma_B)$.
Averaging masks proves $\Delta_F(\alpha)\le\Delta_Z(\alpha)\le\mathcal H(\alpha)$. This is the CL10 envelope argument with the same real exterior target; it does not require $F$ to be supported in $I$.

There is an elementary finite-model terminal bound:
\[
\boxed{
0\le\Delta_Z(\alpha)\le\mathcal H(\alpha)
\le H_h(I)\,\mathbb P(B_\alpha\ne I)
\le H_h(I)\min\left\{1,\sum_{i\in I}\frac1{1+\alpha q_i}\right\}.
}
\tag{D15}
\]
For each deterministic mask, the spin-averaged Hilbert residual is at most
$\operatorname{Var}\Psi_I=H_h(I)$, by projection contraction, and it is zero for mask $I$. Mask independence followed by the union bound proves D15. Consequently $\mathcal H(\alpha)\to0$ at fixed finite $V,I$ with all $q_i>0$.

D15 supplies no scale-uniform rate when $I=I_R$ grows and the original $q_{R,i}$ vanish. In particular its sum of failure probabilities does not control the required $R$-first high-strength tail. D13 gives the exact eligible-jump weights, but no established coercive lower bound for that drift in terms of the current $\mathcal H(\alpha)$, uniform in $R$. The dimension and coordinates of $\Psi_I$ themselves depend on the finite graph and record. An infinite-current Hilbert vector is not constructed here.

For the original strip/profile calibration, one must still take each fixed $R,\alpha$ outer-box and complete-record passage with the original normalizer and law, and only then control $\limsup_R$ before $\alpha\to\infty$. The fixed finite terminal statement above does not prove
$\lim_{M\to\infty}\limsup_R\Delta_{Z_R}(M)=0$.
Nor does it establish that D13 can be integrated or passed through those infinite limits without an additional budget. No fixed-model, complete-record, geometric-scale, or strength limit is exchanged.

## 5. Finite diagnostic, remaining obstruction, and source roles

The accompanying exact checker treats only the four-cycle with edges $01,12,23,03$, all $\tanh J_e=1/2$, target spin $0$, hit set $T=\{1\}$, and next pin $2$. The field at the pin is zero. For the other three vertices it tests all sign patterns at common absolute $\tanh h$ equal to $1/2$ or $9/10$, totaling sixteen cases.

The calculation uses exact rational arithmetic for the original spin partition squared. It recursively recovers the connected rooted-current coefficients from the full finite zero-field covariance identity, with no current-occupation truncation. Each signed-field and pinned branch checks its total component mass against the independently summed spin variance. The checker was executed once. Its output contains sixteen cases and zero violations of the general CL18 sign. This is a finite diagnostic, not a proof of that sign, and no broader graph or parameter scan is claimed. D6 is a separate direct analytic two-spin calculation.

For a pin outside the specified hit set, the original issue remains: the pin removes components containing it while the actual squared likelihood increases the surviving components' average weights. Total variance can pay that increase without a hit restriction. A gluing that localizes the payment to the required marked hit event has not been proved here. D9 avoids this unresolved step specifically by keeping the entire terminal hard record $I$ fixed. Neither the positive disagreement representation nor that Hilbert identity supplies the missing high-strength scale estimate.

The existing [HP source](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) supplies the precise component definitions and signed-field identity, and the author's frozen [CL source](conditional-current-likelihood-and-erasure-budget.md) supplies the common original likelihood martingale, general CL18 question, original complete-erasure budget, and safe scope of finite exhaustion. Their exact local bytes are bound in the source ledger. D2–D5, D7's common-field extension, and D8–D15 are reconstructed explicitly above; the zero-field coupling attribution is kept separate from claims of novelty.

For HJK v2, the actual primary reading covered Theorem 1 and its proof, the zero-field finite graph setup, complete Proposition 3, Appendix A.25–A.30, and the complete B.2 proof. Exact renderer line ranges and the saved tool-return excerpts are in the ledger. The source's short warning about single-current monotonicity was read; its antecedent counterexample was not independently audited. No full-paper or PDF review is claimed. During this investigation, [DSS v3](https://arxiv.org/html/2107.09243v3), complete finite Theorem 1.1 proof and normalized-pin corollary at renderer lines 115–286, was freshly read; no DSS inequality is needed to prove D1–D15. The separately located [The End of the Double Random Current](https://arxiv.org/abs/2607.07616v1) was opened only at its abstract/metadata and is not a mathematical premise.

The current investigator is the mathematical author of this checkpoint and previously authored CL, HG, CS, RP, PD, and the N normalization audit; those earlier author roles are not independent review. Root requested this checkpoint and coordinates publication and review. Root's author-side contributions to the separate CL comb and local-mean calculations retain their prior attribution; they do not constitute a new independent review here. No other unit, repository file, or previous frozen manuscript was modified.

