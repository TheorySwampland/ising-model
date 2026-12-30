# Reflection deficit: positive-cone reduction and a failed quadratic Gram structure

> 第六批依赖修复（2026-10-07）：Gaussian iff \(Q_4=0\) 现在引用 [gaussian-detection-repair.md](gaussian-detection-repair.md) 的正源 Lee–Yang 与正包络证明。旧 schwinger-measure 中字面 ADC 全阶上界已撤回；本稿的实际反射、Wick 支配、解析/接触及有限反例论证不使用该错误上界。

> 第六批接续（2026-10-07）：本稿固定 \(h_*\) 检测与所有有限反例继续有效。在 [rotation-audit.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) 的独立解析性审查后，[compact-detector.md](compact-detector.md) 将定性检测推广到任意四个预定正 Schwartz 探针，包括有缓冲的固定紧支撑半空间块；[smooth-packet.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/smooth-packet.md) 另给有限带符号包到本稿 \(h_*\) 的定量转换。第四缺陷核的非正定反例没有被新方法撤销，实际严格尺度振幅仍未证明。

Date: 2026-10-07. Status: proved finite-graph reduction, fixed-probe limit criterion and exact counterexamples, checked in [the independent review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-reflection-deficit.md); the strict macroscopic critical deficit remains unproved. This note continues [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md) and [block-correlation.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md).

The useful positive conclusion is a reduction to a matched reflection geometry, with exact constants. An arbitrary four-block witness already separated two against two by one actual reflection plane can be converted into a reflected diagonal witness with nonnegative weights. In that geometry the earlier Wick Gram ratio is exactly one. A different proposed improvement is false: the negative fourth-cumulant reflection kernel is not a positive semidefinite quadratic form, even on the span of two distinct positive-weight spin pairs in a complete planar free rectangle. Thus ordinary reflection positivity cannot be applied again to that difference kernel.

No result below creates the missing critical-scale strict deficit. In particular the examples involving a boundary chain or a small rectangle are finite-model calibrations, not replacements for the full three-dimensional critical state.

## 1. Actual reflection form and its difference kernel

Let a finite zero-field ferromagnetic Ising graph have a reflection \(\vartheta\), with fixed separator \(B\), open halves \(H_+\) and \(H_-\), and no direct edge between the halves. All couplings and the free law are reflection invariant. The main actual-model statements also apply to the critical free nearest-neighbor state on \(\mathbb Z^3\) with a coordinate reflection plane, because [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md), §6, has already proved its whole-half-space conditional identity.

For linear spin observables \(F,G\) supported in \(H_+\), define

\[
 K(F,G)=\mathbb E[F\,\vartheta G]
       =\mathbb E[\mathbb E(F\mid B)\mathbb E(G\mid B)].
 \tag{1.1}
\]

This is a positive semidefinite bilinear form, including for signed coefficients. For a pair \(A=(F_1,F_2)\), let

\[
 U_A=\mathbb E[F_1F_2-\mathbb EF_1F_2\mid B].
\]

For two pairs \(A=(F_1,F_2)\) and \(C=(G_1,G_2)\), set

\[
 \begin{aligned}
 P(A,C)&=\mathbb E[U_AU_C],\\
 W(A,C)&=K(F_1,G_1)K(F_2,G_2)
          +K(F_1,G_2)K(F_2,G_1),\\
 D(A,C)&=W(A,C)-P(A,C)\\
       &=-\kappa_4(F_1,F_2,\vartheta G_1,\vartheta G_2).
 \end{aligned}
 \tag{1.2}
\]

The last identity follows by conditioning the product of the two centered pair observables. Both \(P\) and \(W\) are positive semidefinite on the space of formal quadratic observables: \(P\) is an actual \(L^2(B)\) Gram form, and \(W\) is the symmetric tensor square of \(K\). Their difference need not be positive semidefinite.

If every linear coefficient in both pairs is nonnegative, expansion of Lebowitz gives

\[
 D(A,C)\ge0.
 \tag{1.3}
\]

On any fixed spin-pair basis this means entrywise nonnegativity, hence nonnegativity on its positive cone. It does not imply positivity on signed linear combinations of pair observables. Section 4 gives an exact counterexample with every four-point entry involving four different sites.

For a nonnegative linear \(M\) in \(H_+\), put

\[
 V=\mathbb EM^2,\qquad r=K(M,M),\qquad
 Q=\operatorname{Var}\big(\mathbb E[M^2\mid B]\big).
\]

Then the matched reflection deficit is exactly

\[
 \boxed{\quad D(M,M;M,M)=2r^2-Q
       =-\kappa_4(M,M,\vartheta M,\vartheta M)\ge0.\quad}
 \tag{1.4}
\]

The notation \(D(M,M;M,M)\) specifies the two pairs in (1.2). There is no geometric Wick comparison loss in (1.4). The four test slots have two copies of one fixed half-space test and two of its reflection; repeated tests are allowed in the original non-Gaussianity target. Repetition of a smooth test does not restrict the four sampled lattice source sites to microscopic contacts.

## 2. A quantitative matched-reflection witness

**Proposition 1.** Let \(M\) be as above, \(r>0\), and suppose an independently established estimate gives

\[
 2r^2-Q\ge2\eta r^2,\qquad \eta>0.
 \tag{2.1}
\]

Then, for the nonnegative linear observable \(T=M+\vartheta M\),

\[
 \boxed{\quad
 \frac{-\kappa_4(T)}{2\operatorname{Var}(T)^2}
 \ge \frac{3\eta}{2}\left(\frac{r}{V+r}\right)^2
 \ge \frac{3\eta}{8}\left(\frac rV\right)^2.
 \quad}
 \tag{2.2}
\]

**Proof.** The multilinear expansion of \(-\kappa_4(T)\) has nonnegative terms. Its six terms with two copies of \(M\) and two of \(\vartheta M\) give

\[
 -\kappa_4(T)\ge6[-\kappa_4(M,M,\vartheta M,\vartheta M)]
              \ge12\eta r^2.
\]

Reflection invariance gives \(\operatorname{Var}(T)=2(V+r)\). Division proves the first inequality in (2.2). Conditional Jensen, or Cauchy--Schwarz for the two original observables, gives \(r\le V\), proving the second. \(\square\)

For the actual critical lattice take one fixed nonzero \(f\in C_c^\infty(H_+)\), \(f\ge0\), with its support at positive distance from the plane, and

\[
 M_L=\Gamma_L^{-1}\sum_x f(x/L)\sigma_x.
\]

Apply [block-correlation.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md) to \(f\) and \(\vartheta f\). One common actual regular-scale sequence gives \(r_L\ge b_f>0\); the all-scale block estimate gives \(V_L\le p(f)^2\). Thus (2.1), if proved with the same scales and a fixed \(\eta>0\), supplies a fixed Schwartz witness \(f+\vartheta f\), a positive normalized fourth deficit, and a non-Gaussian further field-law limit by the already proved all-moment transfer.

Equation (2.1) is the missing strict estimate, not a proved input. Proposition 1 improves the formulation of the research target by using exact reflection alignment; it does not infer a strict inequality from the already known \(Q\le2r^2\).

### 2.1 Positive-cone conversion from a separated four-block witness

**Proposition 2.** Let \(M_1,M_2\) be nonnegative linear observables in \(H_+\) and \(N_1,N_2\) nonnegative linear observables in \(H_-\). Write

\[
 q=-\kappa_4(M_1,M_2,N_1,N_2)\ge0.
\]

Define positive-side observables

\[
 H_1=M_1+\vartheta N_1,\qquad
 H_2=M_2+\vartheta N_2,\qquad
 H=M_1+M_2+\vartheta N_1+\vartheta N_2.
\]

Then

\[
 \boxed{\begin{aligned}
 -\kappa_4(H_1,H_2,\vartheta H_1,\vartheta H_2)&\ge2q,\\
 -\kappa_4(H,H,\vartheta H,\vartheta H)&\ge8q.
 \end{aligned}}
 \tag{2.3}
\]

**Proof.** Expand each negative cumulant by multilinearity. Every summand is nonnegative by Lebowitz and the nonnegative coefficients. In the first expansion retain the term with \(M_1,M_2,N_1,N_2\), and the term with their simultaneous reflection. Each equals \(q\).

In the second expansion the assignments \((M_1,M_2)\) to the two first slots and \((N_1,N_2)\) to the last slots give four terms equal to \(q\). Assigning \((\vartheta N_1,\vartheta N_2)\) first and \((\vartheta M_1,\vartheta M_2)\) last gives four more, equal by reflection invariance. These are eight assignments of the labeled summands even if some resulting functions happen to coincide. All remaining assignments are nonnegative. \(\square\)

The proof is a positive-cone expansion; it uses no Cauchy--Schwarz inequality for \(D\). It preserves fixed test functions and a fixed plane. If the original four variables have bounded variances, so do \(H_1,H_2,H\), by the \(L^2\) triangle inequality. Therefore a nonzero unnormalized mixed cumulant along a moment-convergent scale sequence converts into a nonzero matched reflection deficit on that same sequence.

The geometric hypothesis is explicit: the original supports must already be separated two against two by an actual coordinate reflection plane. The proposition does not assert that every four-block configuration can be separated by such a plane, or that reflection about arbitrary oblique planes is a lattice symmetry. It also does not preserve connectedness or pairwise disjointness of the new positive-side supports; neither property is needed for its Schwartz non-Gaussian witness.

This shows that the Gram penalty in [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md), §7, is avoidable when one chooses matched reflection tests from the outset. A proof of a strict diagonal deficit is still necessary. For a general prescribed four-block geometry, the previously recorded Gram inequality and its limitations remain correct.


### 2.2 A criterion for an individual continuum limit

The following corollary uses the companion [schwinger-measure.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md) as an explicit dependency. Its inputs are: for every variance-normalized field limit \(P\), the negative fourth Schwinger cumulant is a nonnegative locally integrable density on \((\mathbb R^3)^4\), and \(P\) is Gaussian if and only if that fourth cumulant vanishes. Those companion conclusions were independently checked in [review-schwinger-measure.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-schwinger-measure.md).

**Corollary 2a.** Under those inputs, for an individual field limit \(P\),

\[
 \boxed{\quad P\text{ is non-Gaussian}
 \ \Longleftrightarrow\
 \text{there exists }0\le h\in C_c^\infty(\{x_1>0\})
 \text{ such that }
 -\kappa_{4,P}(X(h),X(h),X(\vartheta h),X(\vartheta h))>0.
 \quad}
 \tag{2.4}
\]

Here \(X\) is the random distribution with law \(P\); no trace of \(X\) on the plane and no continuum boundary sigma algebra is defined or needed.

**Proof.** The reverse implication is immediate from the Gaussian Wick rule. For the forward implication, let \(q_4\) be the nonzero nonnegative fourth-cumulant density supplied by the companion result. The sets on which two marked first coordinates coincide have zero twelve-dimensional Lebesgue measure. After removing their finite union, one of the finitely many strict first-coordinate orderings carries positive \(q_4\) mass. Relabel the points and cut between the second and third first coordinates.

That ordering domain has a countable cover by product neighborhoods whose four compact closures are disjoint and have a common coordinate plane separating the first two from the last two. Some product neighborhood has positive cumulant mass. Inner regularity and positive smooth cutoffs supply four fixed nonnegative compact smooth probes supported there, with a strictly positive mixed negative cumulant. Translation invariance moves the separating plane to zero, and reflection invariance permits the reflected probes used in Proposition 2. Its second inequality constructs a fixed nonnegative \(h\) in the positive half-space with reflected diagonal deficit at least eight times that positive mixed value. This proves (2.4). \(\square\)

The first-coordinate coincidence sets are removed using absolute continuity, not merely by excluding coincident three-dimensional source points. Without the companion density result, the geometric selection step would need an additional justification. Reflection about the translated coordinate plane is obtained from translations and the already available coordinate reflection; no continuous rotation symmetry is assumed.

Criterion (2.4) is an equivalence for a given subsequential limit. It does not establish that any such \(P\) is non-Gaussian. It does show that, within this limit class, restricting the four-point research target to one matched nonnegative half-space probe loses no non-Gaussian possibilities. In the lattice argument the corresponding positive strict estimate still has to be proved and transmitted on a common scale sequence.


### 2.3 One fixed explicit Schwartz probe detects every non-Gaussian limit

The existential probe in (2.4) can be replaced by the same explicit function for the entire class of field limits. Define

\[
 h_*(x)=
 \begin{cases}
 \exp(-|x|^2-x_1^{-2}),&x_1>0,\\
 0,&x_1\le0.
 \end{cases}
 \tag{2.5}
\]

The function \(h_*\) is nonnegative and Schwartz, strictly positive on \(H_+\), and flat to every derivative order on the plane. Its support as a closed set is \(\{x_1\ge0\}\), so it is not a compact half-space probe with a positive geometric buffer. No assertion of such a buffer is made.

For a limit law \(P\), put

\[
 d(P)=
 -\kappa_{4,P}(X(h_*),X(h_*),X(\vartheta h_*),X(\vartheta h_*)).
 \tag{2.6}
\]

**Corollary 2b.** Under the same companion-measure input as Corollary 2a,

\[
 \boxed{\qquad
 d(P)\ge0,\qquad
 P\text{ is non-Gaussian}\ \Longleftrightarrow\ d(P)>0.
 \qquad}
 \tag{2.7}
\]

**Proof.** If \(h\ge0\) is compactly supported inside the open half-space, strict positivity of \(h_*\) on the compact support gives a finite \(C_h\) such that \(h\le C_hh_*\) everywhere. Reflection gives the identical bound for \(\vartheta h\). The nonnegative fourth-defect measure therefore implies

\[
 -\kappa_{4,P}(X(h),X(h),X(\vartheta h),X(\vartheta h))
 \le C_h^4 d(P).
 \tag{2.8}
\]

The integrals against these Schwartz product weights are finite by the tempered growth and common moments. One can also prove (2.8) by expanding each slot into the nonnegative probes \(h/C_h\) and \(h_*-h/C_h\), using Lebowitz in every term. Corollary 2a proves the non-Gaussian implication, and Gaussian Wick factorization gives the converse. \(\square\)

This argument requires neither a continuum boundary trace nor an approximation of one by spin values on the plane.

There is an exact lattice observable for this fixed probe. For each fixed integer \(L\), the coefficients \(h_*(x/L)\) are absolutely summable. Thus

\[
 M_{*,L}=\Gamma_L^{-1}\sum_xh_*(x/L)\sigma_x
\]

is the uniform-in-spin limit of its finite-support truncations. Its nonzero lattice weights all satisfy \(x_1\ge1\). The finite-support whole-plane conditional identity extends to it by uniform convergence and the contraction property of conditional expectation. Consequently

\[
 d_L:=-\kappa_4(M_{*,L},M_{*,L},
                \vartheta M_{*,L},\vartheta M_{*,L})
      =2r_{*,L}^2-
        \operatorname{Var}\big(\mathbb E[M_{*,L}^2\mid\sigma_B]\big)
 \ge0,
 \tag{2.9}
\]

where \(r_{*,L}=\mathbb E[M_{*,L}\vartheta M_{*,L}]\). The field-scale moment budget gives \(0\le d_L\le2p(h_*)^4\). The regular-scale block theorem applies to \(h_*\) and its reflection using compact positive cores, so the existing common-scale lower bound for their cross covariance remains available.

The finite-support approximation in this paragraph is performed at fixed \(L\). It does not claim a rate of boundary-kernel convergence for supports growing with \(L\).

### 2.4 Exact quantifiers over the compact set of field limits

Let \(\mathcal K\) be the nonempty compact set of all weak accumulation laws of \(\Psi_L\) in the common harmonic-oscillator Hilbert state space \(E=H^{-6}\), as established in [variance-field.md](variance-field.md) and [scale-orbit.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-orbit.md). No full-sequence field-law uniqueness is assumed.

**Proposition 2c.** The fixed statistic \(d:\mathcal K\to[0,\infty)\) in (2.6) is continuous, and

\[
 \boxed{\quad
 \liminf_{L\to\infty}d_L=\min_{P\in\mathcal K}d(P),
 \qquad
 \limsup_{L\to\infty}d_L=\max_{P\in\mathcal K}d(P).
 \quad}
 \tag{2.10}
\]

Therefore the following equivalences are exact:

\[
 \begin{aligned}
 \exists P\in\mathcal K\text{ non-Gaussian}
 &\quad\Longleftrightarrow\quad \limsup_Ld_L>0,\\
 \forall P\in\mathcal K,\ P\text{ non-Gaussian}
 &\quad\Longleftrightarrow\quad \liminf_Ld_L>0,\\
 \forall P\in\mathcal K,\ P\text{ Gaussian}
 &\quad\Longleftrightarrow\quad d_L\longrightarrow0.
 \end{aligned}
 \tag{2.11}
\]

**Proof.** Evaluation at a fixed Schwartz test is continuous on \(E\). The common positive-envelope exponential-moment estimates imply uniformly bounded moments of every fixed order for \(X(h_*)\) and \(X(\vartheta h_*)\), uniformly for \(P\in\mathcal K\). They pass to all laws in \(\mathcal K\) from the lattice estimates. Hölder bounds then make every mixed monomial of degree at most four uniformly integrable. Thus weak convergence within \(\mathcal K\) implies convergence of the moments entering (2.6), proving continuity of \(d\).

Every \(P\in\mathcal K\) is the limit along some \(L_j\to\infty\). The already proved field-to-moment transfer gives \(d_{L_j}\to d(P)\), hence

\[
 \liminf_L d_L\le d(P)\le\limsup_Ld_L.
\]

Conversely, choose a lattice subsequence on which the bounded scalar sequence \(d_L\) approaches its liminf. Tightness supplies a further field-law subsequence converging to a \(P_-\in\mathcal K\), and moment convergence identifies \(d(P_-)\) with that liminf. The limsup is treated in the same way. This proves (2.10) and attainment. Alternatively, continuity and compactness also give the extrema directly.

Corollary 2b identifies the zero set of \(d\) with the Gaussian laws in \(\mathcal K\). A continuous strictly positive function on a compact set has a strictly positive minimum. Applying this fact and (2.10) gives all three statements in (2.11). \(\square\)

These are quantitative interfaces with the correct limit quantifiers. They prove none of the three alternatives for the target model. In particular, finding one non-Gaussian limit only requires a positive limsup of this fixed statistic; excluding every Gaussian accumulation law requires a positive liminf. The criterion concerns the existing actual-variance normalization. The specified fixed pure-power normalization and full-sequence continuum law remain separate requirements of the original problem.

## 3. Exact transport through a genuine reflection boundary

A useful calibration makes explicit what reflection and a noisy odd channel can do without further geometry.

Let \(B\) be any finite zero-field ferromagnetic Ising graph with spins \(\tau_z\). Attach two leaves \(z_+\), \(z_-\) to every \(z\in B\), with identical coupling \(J>0\); there are no other leaf edges. Reflection exchanges \(z_+\) and \(z_-\) and fixes \(B\). Put \(t=\tanh J\). The full graph is connected whenever \(B\) is.

Summing either leaf gives a factor \(2\cosh J\), independent of \(\tau_z\). Therefore the actual boundary law remains precisely the original Ising law on \(B\). Conditional on this boundary, all leaves are independent. For nonnegative weights define

\[
 M_i=\sum_z w_{i,z}\sigma_{z_+},\qquad
 S_i=\sum_z w_{i,z}\tau_z.
\]

Direct conditioning gives

\[
 \begin{aligned}
 \mathbb E[M_i\mid B]&=t S_i,\\
 \operatorname{Cov}(M_i,M_j\mid B)
   &=(1-t^2)\sum_z w_{i,z}w_{j,z},\\
 U_{(M_i,M_j)}
   &=t^2(S_iS_j-\mathbb E_B S_iS_j).
 \end{aligned}
 \tag{3.1}
\]

The conditional covariance term is constant, even when the weights overlap. Consequently

\[
 \boxed{\quad
 D(M_1,M_2;M_1,M_2)
   =-t^4\kappa_{4,B}(S_1,S_2,S_1,S_2).
 \quad}
 \tag{3.2}
\]

Both the reflection Wick denominator and \(Q\) carry the same factor \(t^4\). Thus the normalized diagonal deficit is transported exactly from the boundary law. Adding these two genuine reflected leaf systems creates no extra normalized deficit.

### 3.1 A connected, bounded-degree, fixed-coupling sequence with vanishing deficit

Take \(B=\{1,\ldots,N\}\) to be a free chain whose edge correlation is \(\rho=\tanh K\in(0,1)\). Take \(J=K\) if identical positive coupling on every graph edge is desired. The reflected leaf graph is connected, has maximum degree four, and embeds as the three columns of a rectangular square-lattice strip; the vertical edges in the two outer columns are absent. The model is explicitly not the full critical cubic lattice.

Let \(M=\sum_{z=1}^N\sigma_{z_+}\) and \(S=\sum_{z=1}^N\tau_z\). Write \(A_N=\operatorname{Var}_B S\). The exact chain formula is

\[
 A_N=N+2\sum_{k=1}^{N-1}(N-k)\rho^k
     =N\frac{1+\rho}{1-\rho}
       -\frac{2\rho(1-\rho^N)}{(1-\rho)^2}.
 \tag{3.3}
\]

Thus

\[
 r=t^2A_N,\qquad
 V=N(1-t^2)+t^2A_N,\qquad
 \frac rV\longrightarrow
 \frac{t^2\chi}{1-t^2+t^2\chi}>0,\quad
 \chi=\frac{1+\rho}{1-\rho}.
 \tag{3.4}
\]

Despite this positive reflection correlation fraction, the normalized diagonal deficit tends to zero.

To prove this without a central-limit approximation, let \(i\le j\le k\le l\). Independence of the chain bond variables gives

\[
 -\kappa_4(\tau_i,\tau_j,\tau_k,\tau_l)
 =2\rho^{(j-i)+2(k-j)+(l-k)}.
 \tag{3.5}
\]

This formula also includes repeated indices. Every unordered list has at most \(24\) ordered permutations. Summing over its first index and its three nonnegative gaps gives

\[
 2N\le-\kappa_4(S)
 \le \frac{48N}{(1-\rho)^2(1-\rho^2)}.
 \tag{3.6}
\]

The lower bound retains the \(N\) all-equal source lists. Using \(N\le A_N\le N\chi\), (3.2) therefore proves

\[
 \boxed{\quad
 \frac{1}{N\chi^2}
 \le\frac{D(M,M;M,M)}{2r^2}
 \le\frac{24}{N(1-\rho)^2(1-\rho^2)}
 \longrightarrow0.
 \quad}
 \tag{3.7}
\]

This rules out a graph-uniform strict multiplier based only on actual reflection, connectedness, bounded degree, a fixed finite positive coupling, and a positive ratio \(r/V\). It strengthens the disconnected-channel calibration in [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md), §8, but leaves its conclusion unchanged for the actual critical problem. The blocks here have growing tangential size and fixed distance from the plane; they are not fixed three-dimensional smooth shapes dilated at a fixed geometric ratio.

Equation (3.2) also shows why an appeal to a non-Gaussian boundary law alone is insufficient: its cumulant must be measured at the same normalized collective scale.

## 4. The negative fourth reflection kernel is not a Gram kernel

### 4.1 A planar identity used only to construct a counterexample

Let

\[
 \Lambda=\{-1,0,1\}\times\{0,1,2,3\}
\]

carry every nearest-neighbor edge with strictly positive finite couplings, invariant under \(\vartheta(x,y)=(-x,y)\), and free boundary conditions. Set \(a_j=(1,j)\), and

\[
 K_{ij}=\langle\sigma_{a_i}\sigma_{\vartheta a_j}\rangle.
\]

All \(K_{ij}\) are positive and \(K_{ij}=K_{ji}\). For \(i<j\), \(k<l\), the four sites \(a_i,a_j,\vartheta a_l,\vartheta a_k\) occur in that cyclic order on the exterior face. The boundary Pfaffian identity gives

\[
 \boxed{\quad
 D_{(i,j),(k,l)}
 :=-\kappa_4(\sigma_{a_i},\sigma_{a_j},
             \sigma_{\vartheta a_k},\sigma_{\vartheta a_l})
 =2K_{il}K_{jk}.
 \quad}
 \tag{4.1}
\]

For completeness, the four-point identity follows directly from the general double-current switching formula: currents with the two alternating source pairs have source paths that must intersect in a planar graph. Their intersection probability equals one, so the negative fourth cumulant is twice the product of those alternating two-point functions. The primary source [ADTW, equations (1.5)--(1.7)] gives precisely this argument. It is not being imported as a three-dimensional identity.

Take the two positive-coefficient spin pairs

\[
 A=(\sigma_{a_0},\sigma_{a_3}),\qquad
 C=(\sigma_{a_1},\sigma_{a_2}).
\]

Equation (4.1) gives

\[
 D(A,A)=2K_{03}^2,\qquad
 D(C,C)=2K_{12}^2,\qquad
 D(A,C)=2K_{02}K_{13}.
 \tag{4.2}
\]

Moreover,

\[
 K_{02}K_{13}-K_{03}K_{12}
 =\operatorname{Cov}(\sigma_{a_0}\sigma_{a_1},
                     \sigma_{\vartheta a_2}\sigma_{\vartheta a_3})
 >0.
 \tag{4.3}
\]

The equality again uses the cyclic Pfaffian identity; the weak sign is GKS. Here is a direct verification of strictness, so that no unspecified strict-correlation theorem is needed.

Write \(a=a_0\), \(b=a_1\), \(c=\vartheta a_2\), \(d=\vartheta a_3\). Switching all four sources into the first current gives

\[
 \langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
 -G_{ab}G_{cd}
 =
 \frac{1}{Z_\varnothing^2}
 \sum_{\partial n_1=\{a,b,c,d\}\atop\partial n_2=\varnothing}
 w(n_1)w(n_2)\,
 \mathbf1_{\{a\not\leftrightarrow b\text{ in }n_1+n_2\}}.
 \tag{4.4}
\]

Choose \(n_2=0\). For \(n_1\), use multiplicity one on the two disjoint paths

\[
 \begin{aligned}
 a_0&\to(0,0)\to(-1,0)\to(-1,1)\to(-1,2)=c,\\
 a_1&\to(1,2)\to(1,3)\to(0,3)\to(-1,3)=d,
 \end{aligned}
\]

and zero on all other edges. Its four sources are \(a,b,c,d\), its two components separate \(a\) from \(b\), and its weight is positive because every indicated coupling is positive. Thus (4.4) is strictly positive. The use of \(Z_\varnothing\) is the standard current normalization, with the common spin-independent factors removed.

It follows that

\[
 \boxed{\quad
 D(A,A)D(C,C)-D(A,C)^2
 =4\big[(K_{03}K_{12})^2-(K_{02}K_{13})^2\big]<0.
 \quad}
 \tag{4.5}
\]

**Theorem 3.** On this complete finite free rectangle, for every reflection-invariant strictly positive choice of couplings, the negative fourth-cumulant reflection kernel fails positive semidefiniteness already on the span of the two indicated spin-pair observables. In particular its putative Cauchy--Schwarz inequality fails:

\[
 D(A,C)^2>D(A,A)D(C,C).
 \tag{4.6}
\]

Each pair uses two distinct positive-side sites, and every four-point entry in the \(2\times2\) matrix uses four distinct sites. This failure is not caused by coincident spin labels, disconnected components, a non-ferromagnetic replication correction, or lack of ordinary reflection positivity. The graph is the full nearest-neighbor graph of the stated finite rectangle.

The argument proves failure at any chosen positive common coupling, including the numerical value of the cubic critical coupling if inserted into this finite rectangle. It does not show that the corresponding kernel of the infinite critical cubic state fails positivity: adding the rest of that model changes the correlations. The conclusion is that reflection positivity and the general Ising inequalities available so far do not justify this proposed operator theorem.

### 4.2 Exact rational calibration

At the uniform coupling \(\tanh K=1/2\), independent spin enumeration gives

\[
 \begin{aligned}
 D(A,A)&=\frac{14845609}{84318098},\\
 D(A,C)&=\frac{12832178}{42159049},\\
 D(C,C)&=\frac{21177032}{42159049},\\
 D(A,A)D(C,C)-D(A,C)^2
 &=-\frac{7471823797440}{1777385412584401}.
 \end{aligned}
 \tag{4.7}
\]

These fractions are reproducibility checks of the all-coupling proof, not evidence for an unproved infinite-volume conclusion.

## 5. Even the rank-one signed quadratic contraction can be arbitrarily wrong

A smaller complete rectangle gives a closed formula. Let

\[
 \Lambda_2=\{-1,0,1\}\times\{0,1\}
\]

carry every nearest-neighbor edge with one common \(K>0\); put \(t=\tanh K\). Denote the positive-side spins by \(a,b\), plane spins by \(U,V\), and let \(X=\sigma_a-\sigma_b\). This linear probe is deliberately signed.

Conditioning on \(U,V\), summing the two positive-side spins gives a factor proportional to \(1+t^3UV\). The negative side gives the same factor, so the actual boundary law is

\[
 \nu(U,V)\ \propto\ (1+tUV)(1+t^3UV)^2.
\]

With

\[
 Z_*=1+2t^4+t^6,\qquad
 \rho_B=\mathbb E_\nu UV=\frac{t+2t^3+t^7}{Z_*},
\]

direct two-spin conditioning gives

\[
 \begin{aligned}
 \mathbb E[X\mid U,V]
 &=\frac{t(1-t)(U-V)}{1+t^3UV},\\
 \mathbb E[\sigma_a\sigma_b\mid U,V]
 &=\frac{t+t^2UV}{1+t^3UV}.
 \end{aligned}
 \tag{5.1}
\]

Since \(X^2=2-2\sigma_a\sigma_b\), simplification yields

\[
 r_X=\mathbb E[X\,\vartheta X]
     =\frac{2t^2(1-t)^3}{Z_*},
 \qquad
 Q_X=\operatorname{Cov}(X^2,(\vartheta X)^2)
     =\frac{4t^4(1-t^2)^3}{Z_*^2}.
 \tag{5.2}
\]

Therefore

\[
 \boxed{\quad
 \frac{Q_X}{2r_X^2}
 =\frac12\left(\frac{1+t}{1-t}\right)^3
 =\frac12 e^{6K}.
 \quad}
 \tag{5.3}
\]

The proposed quadratic contraction already fails for \(K>(\log2)/6\), and its factor can diverge on this fixed graph as \(K\to\infty\). At \(t=1/2\),

\[
 r_X=\frac4{73},\qquad
 Q_X=\frac{432}{5329},\qquad
 2r_X^2-Q_X=-\frac{400}{5329}.
 \tag{5.4}
\]

This does not contradict the actual nonnegative-weight theorem \(Q\le2r^2\) in [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md): \(X\) has a negative coefficient. It does refute upgrading that theorem to an operator contraction on the symmetric tensor square of all odd linear observables, or to the corresponding positive Schur-complement statement. Section 4 separately shows that forbidding repeated source labels in a pair basis does not restore the claimed Gram positivity.

## 6. What remains of a current or spectral strategy

The two distinct positive structures must remain separate:

1. \(P\) is the Gram form of actual even boundary projections.
2. \(W\) is the symmetric tensor Gram form of actual odd boundary projections.

Their entrywise ordering on positive pairs is exact and useful. The difference \(D=W-P\) has positive entries, but the counterexample (4.5) forbids treating it as a new reflection-positive two-point kernel. A second spectral representation, a deficit-kernel Cauchy--Schwarz bound, or a Schur-complement contraction needs additional model-specific information; it does not follow from the existing lattice reflection identity.

For a matched pair of nonnegative blocks the current formula still identifies the missing gain honestly. In a finite graph, expansion of

\[
 D(M_1,M_2;M_1,M_2)
 =-\kappa_4(M_1,M_2,\vartheta M_1,\vartheta M_2)
\]

is a nonnegative weighted sum of genuine double-current connection probabilities, multiplied by their cross-source two-point normalizations. A uniform positive normalized contribution for four macroscopically separated source regions would prove the needed strict diagonal gain. The current formula alone does not supply it.

The planar argument in §4 works because alternating boundary paths cannot avoid one another. In three dimensions the corresponding paths can be disjoint, so the forced probability-one step is absent. This is the only planar fact used in the counterexample proof; no planar boundary exponent or continuum OPE is assumed.

The exact leaf transport (3.2) gives a second stopping criterion: controlling an odd transmission factor while treating its boundary collective field as an unspecified non-Gaussian object merely passes the normalized four-point question to that field. A useful new estimate must quantify the boundary collective deficit, or produce an independently controlled physical-current intersection.

The continuation target can therefore be taken in the simpler matched form (2.1), on the same regular scales where \(r_L\) has a positive lower bound. The finite positive-cone reduction and the counterexamples sharpen its scope; they do not settle it. Pure-power normalization, full-sequence uniqueness, non-Gaussianity of the target, higher-point smoothness, full rotational symmetry and Möbius covariance remain open in this note.

## Source and check

- **[ADTW]** M. Aizenman, H. Duminil-Copin, V. Tassion, S. Warzel, *Emergent Planarity in two-dimensional Ising Models with finite-range Interactions*, [primary author PDF](https://www.ihes.fr/~duminil/publi/2018universality_pfaffian.pdf), Theorem 1.1, equations (1.5)--(1.7), and Lemma 2.1. Opened directly on 2026-10-07. The planar boundary four-point identity is used only for the finite counterexample; the switching identities themselves are general-graph statements.
- **[ADC]** M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3 and its switching convention. Opened directly on 2026-10-07. No dimension-four scaling result is used.
- The actual whole-plane conditional identity and the nonnegative-weight reflection Lebowitz theorem are proved and independently reviewed in [even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-response.md) and [review-even-response.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-even-response.md). The present note does not silently strengthen either one.
- The common-scale denominator and all-moment field passage are those of [block-correlation.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md) and [moment-transfer.md](moment-transfer.md).

The dedicated [checker](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/reflection_deficit.py) uses exact rational finite spin laws. It verifies the reflection forms, the displayed rectangle fractions, the positive-cone amplification, and the boundary-chain transport identity; its [saved result](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/reflection_deficit_result.json) separates these finite checks from the unproved critical-scale gain. The checks do not substitute for the all-positive-coupling proof in §4 or the chain estimate in §3.
