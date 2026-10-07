# Magnetic resolvent bounds and persistence of the original fourth defect

Ising 3.3.1. Research date: 2026-10-07. Inspected remote checkpoint: `874d79e46dae54191e2227a9a500a8901da04b24`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

## Research decision

The intended test was whether the preceding sixth-order balance improves the exponential-in-step deletion budget. That improvement is not obtained. Retaining the size of the sixth cumulant does, however, give a different result: a genuine weakening cannot substantially decrease the unnormalized fourth defect before it pays a quantitative variance cost. The proof uses ordinary positive-field magnetization monotonicity and the scalar Lee--Yang product, not monotonicity of fourth cumulants or an ordering of first complex zeros.

The resulting bound applies to each deterministic weakening and therefore to the real current-selected hole. Together with the inspected boundary screen it proves relative fourth-defect persistence under uniformly positioned holes of radius o(N^(1/4)) in the prescribed critical cubic state. The assertion is one-sided and relative to the original, possibly vanishing, defect. It is not a positive limiting defect theorem. An independent-spin family proves the square-root variance-cost and rare-destruction exponents sharp in the unrestricted source class. A separate moment-only process explains why the first and sixth balances alone do not extend the iteration horizon; that process is explicitly not an Ising deletion process.

[Checker](../checks/check_magnetic_resolvent_persistence.py) | [Source record](../input/sources/magnetic-resolvent-defect-persistence.json) | [Self-review](review-magnetic-resolvent-defect-persistence.md)

## 1. Original model and permitted weakening

Let H be a finite free zero-field pair Ising ferromagnet, with finite nonnegative couplings K_e. Fix w>=0, w not identically zero, and write

\[
 M=\sum_xw_x\sigma_x,\quad V=E_HM^2,\quad
 D=3V^2-E_HM^4=-\kappa_4(M),\quad
 T=\kappa_6(M),\quad\delta=D/(2V^2).
 \tag{1}
\]

All normalizers without a tilde refer to this original model. A permitted weakening has couplings 0<=Ktilde_e<=K_e and coefficients 0<=wtilde_x<=w_x on the same vertex set. Vertex removal is included by isolating the removed vertices and putting zero source there; their irrelevant free spins then cancel. All surviving interactions and sources may in particular be retained exactly. Let Vtilde,Dtilde denote its own unnormalized second and negative fourth cumulant. No magnetic field remains in either reference law, and no surviving coupling is retuned upward.

The finite fourth-defect signs imply D>=2 sum_x w_x^4>0 and 0<delta<=1. The coefficientwise assertion follows, for example, from finite Lebowitz/current switching; the repeated-label coefficient is exactly 2. Source extinction in the weakened model is allowed and has Vtilde=Dtilde=0. GKS gives 0<=Vtilde<=V. Ordinary GKS and GHS are used in their nonnegative-field ferromagnetic pair-interaction domains; see Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), equations (1.5) and (1.8).

## 2. A deterministic sixth-moment persistence theorem

Define the decreasing convex function

\[
 g(z)=(1-\sqrt z)_+^2,\qquad z\ge0.
\]

**Theorem 1.** Every permitted weakening satisfies

\[
 \boxed{\widetilde D\ge
 D\,g\!\left(\frac{3T(V-\widetilde V)}{10D^2}\right).}
 \tag{2}
\]

In particular,

\[
 \boxed{[(D-\widetilde D)_+]^2\le\frac65T(V-\widetilde V),}
 \tag{3}
\]

and, with ell=1-Vtilde/V,

\[
 \boxed{\frac{\widetilde D}{D}\ge
 \left[1-\left(\frac3{2\delta}\right)^{1/4}\sqrt\ell\right]_+^2.}
 \tag{4}
\]

These are lower persistence bounds. They do not assert Dtilde<=D, do not give a two-sided continuity theorem at the relative scale, and do not permit normalizing the weakened source to unit variance before comparison.

### 2.1 Scalar Lee--Yang algebra

The nonnegative weighted Ising source has the Lee--Yang property. Newman--Wu, *Lee--Yang Property and Gaussian Multiplicative Chaos*, Section 1 and Proposition 13, state the applicable weighted property and paired product. With f(z)=E exp(zM), it reads

\[
 f(z)=e^{Bz^2}\prod_j(1+r_jz^2),\quad
 B\ge0,\ r_j>0,\ \sum_jr_j<\infty,
\]
\[
 V=2(B+\sum_jr_j),\quad D=12\sum_jr_j^2,\quad T=240\sum_jr_j^3.
 \tag{5}
\]

For the bounded finite-spin variable B=0, but that refinement is not needed. The sums and their differentiated expressions converge uniformly on compact real intervals. There is no division by f at complex zeros. Since D>0, also T>0.

For a real source-field parameter t>=0, put m(t)=d log f(t)/dt. The exact response is

\[
 m(t)=Vt-2t^3\sum_j\frac{r_j^2}{1+r_jt^2}.
 \tag{6}
\]

The function r -> 1/(1+t^2 r) is convex. Apply Jensen with probabilities r_j^2/(sum r_i^2) to obtain

\[
 \boxed{Vt-\frac{Dt^3}{6}\le m(t)\le
 Vt-\frac{Dt^3}{6[1+(T/(20D))t^2]}.}
 \tag{7}
\]

The left inequality uses 1/(1+r_jt^2)<=1. The right one retains the weighted mean sum r^3/sum r^2=T/(20D), instead of only its sign. Countable Jensen is justified by the finite first moment of that probability distribution.

The elementary power-sum comparisons also give

\[
 \boxed{\frac{10D^2}{3V}\le T\le\frac{10}{\sqrt3}D^{3/2}.}
 \tag{8}
\]

For the first inequality, (sum r^2)^2<=(sum r)(sum r^3) and sum r<=V/2. For the second, sum r^3<=(sum r^2)^(3/2). No interlacing or monotonicity of the zeros under weakening is used.

### 2.2 Compare actual magnetic responses and optimize

For every t>=0, ordinary GKS implies

\[
 \widetilde m(t)\le m(t).
 \tag{9}
\]

Indeed each spin mean increases when a nonnegative pair coupling or nonnegative field is increased. The weakened field is t wtilde<=t w, its coefficients in the source mean are also no larger, and all those spin means are nonnegative. Thus (9) includes simultaneous coupling and source weakening. It is a magnetization statement, not a statement about fourth derivatives being monotone.

Apply the left side of (7) to the weakened source and the right side to the original one. For every t>0,

\[
 \widetilde D\ge\frac{D}{1+(T/(20D))t^2}
                   -\frac{6(V-\widetilde V)}{t^2}.
 \tag{10}
\]

Set x=Tt^2/(20D) and z=3T(V-Vtilde)/(10D^2). The supremum over x>0 of 1/(1+x)-z/x equals g(z). For 0<z<1 the maximum occurs at x=sqrt(z)/(1-sqrt(z)); for z=0 take x down to zero, and for z>=1 the supremum is zero, approached as x tends to infinity. One can verify the interior maximum without differentiation by

\[
 (1-\sqrt z)^2-\left(\frac1{1+x}-\frac z x\right)
 =\frac{[(1-\sqrt z)x-\sqrt z]^2}{x(1+x)}.
 \tag{11}
\]

This proves (2). Since 1-g(z)<=2sqrt(z) for every z>=0, (3) follows. Substituting the upper bound in (8) into z yields z<=sqrt(3/(2delta)) ell, proving (4). QED.

The universal implication is ell=o(sqrt(delta)) => liminf Dtilde/D>=1. Replacing this liminf by convergence would require an additional upper comparison that is not proved here.

## 3. The real source-selected hole: rare destruction and mean persistence

Use exactly the preceding source-current experiment Q_H: choose an ordered pair a,b with mass w_a w_b G_H(a,b)/V, take independent ab-sourced and vacuum currents, and retain the full positive-support component of the marked a. Repeated a=b keeps its mark. Every integer multiplicity is summed. Let K be its vertex set and ell_K=1-V_(H minus K)/V, with the original surviving interactions and source coefficients.

Finite switching, inspected in the predecessor and ADC equation (3.11), Appendix A.1, gives E_Q ell_K=delta. Write

\[
 z_0=\frac{3T}{20DV}.
\]

Since g is convex, (2) and Jensen prove

\[
 \boxed{\frac{E_QD_{H\setminus K}}D\ge g(z_0)
 \ge[1-(3/2)^{1/4}\delta^{1/4}]_+^2.}
 \tag{12}
\]

The actual sixth balance from `replica-deletion-iteration.md`, (11), is

\[
 E_QD_{H\setminus K}=D+6V^2E_Q\ell_K^2-\frac{T}{2V}.
 \tag{13}
\]

Keeping its subtraction and using ell^2<=ell and (8) gives the accompanying upper estimate

\[
 \boxed{E_QD_{H\setminus K}\le4D-\frac{T}{2V}
                   \le D\left(4-\frac{10}3\delta\right).}
 \tag{14}
\]

The leading worst-case factor at small delta is still four. Equation (12) does not change that upper iteration constant.

For 0<=q<1, (2) shows that D_(H minus K)<=q^2D implies

\[
 V-V_{H\setminus K}\ge\frac{10D^2}{3T}(1-q)^2.
\]

Markov with the exact mean loss, not a changed source law, therefore gives

\[
 \boxed{Q_H(D_{H\setminus K}\le q^2D)
 \le\min\left\{1,\frac{3T}{20DV(1-q)^2}\right\}
 \le\min\left\{1,\frac{\sqrt{3\delta/2}}{(1-q)^2}\right\}.}
 \tag{15}
\]

Thus a fixed-factor destruction of a small original fourth defect is rare under its actual Q law. This is not a bound on an arbitrary conditioned current history and does not compare normalized remaining defects with random denominators.

### Sharpness of the square-root order

Take k^3+1 independent spins. Give one site coefficient k and each other site coefficient one. Then

\[
 V=k^2(k+1),\quad D=2k^3(k+1),\quad
 T=16(k^6+k^3),\quad\delta=\frac1{k(k+1)}.
\]

Deleting the heavy site leaves Vtilde=k^3 and Dtilde=2k^3. Exactly,

\[
 \ell=\frac1{k+1},\qquad \frac{\widetilde D}{D}=\frac1{k+1},\qquad
 Q_H(K=\{\text{heavy site}\})=\frac1{k+1}\sim\sqrt\delta.
 \tag{16}
\]

The last probability follows from the original repeated-endpoint weights w_x^2/V. For any fixed 0<q<1 and large k, this deletion is a q^2 destruction, whereas deleting any light site is not. Hence (15)'s square-root order cannot be replaced by o(sqrt(delta)) uniformly over all nonnegative sources. The deterministic condition ell -> 0 alone also does not ensure relative persistence. No optimality of the numerical constants is claimed. This nonuniform independent-spin source is not the fixed smooth critical source.

## 4. A relative microscopic-hole theorem on the original critical lattice

Now use precisely the infinite-volume free zero-field nearest-neighbor critical Ising state on Z^3. Fix nonzero f>=0 in C_c^infinity(R^3), put w_(N,x)=f(x/N), and use its actual V_N,D_N,T_N,delta_N. Let chi_N=sum_(x in Lambda_N)G(x). No power law or continuum field limit is assumed.

The inspected source estimates in `screened-deletion-response.md`, Section 3, are

\[
 V_N\ge c_fN^3\chi_N,\quad \sup_xF_N(x)\le C_f\chi_N,
 \quad 1\le\chi_N\le CN^2,\quad W_N=\sum_xw_{N,x}\le C_fN^3.
 \tag{17}
\]

Their ingredients are the positive source plateau, MMS, and ADC Theorem 5.6 in its stated d>2 and beta<=beta_c range. A fixed source-ratio constant is allowed; the four-dimensional Gaussian theorem is not used. The pinning derivation in `pinned-ghs-macroscopic-defect.md`, Section 1, gives

\[
 \delta_N\ge V_N/W_N^2\ge c_f\chi_N/N^3.
 \tag{18}
\]

For completeness, conditioning sigma_x=+ creates only nonnegative neighbor fields. Classical GHS, including repeated labels, implies kappa_(3,x)^+(M,M,M)=kappa_4(sigma_x,M,M,M)+2F_x^3<=0. Multiplying by w_x and summing yields D>=2 sum w_xF_x^3; Jensen gives D>=2V^3/W^2. The pin has probability one half in every finite free box, so the identity passes through fixed-source spin exhaustion. This is an imported and reconstructed lower certificate, not a new critical exponent.

Let U be any finite region. Consider either deleting any subset of U, with its original source removed there, or decreasing any collection of couplings whose two endpoints lie in U. Combinations of these operations are also allowed. Sources outside U are unchanged; inside U they may only decrease. Removing all of U is a further weakening, so its variance gives a lower comparator. The existing whole-source boundary screen states

\[
 \ell_N:=1-\widetilde V_N/V_N
 \le C_f\left[\frac{|U\cap\operatorname{supp}w_N|}{N^3}
                  +\frac{|\partial_{\rm in}U|\chi_N}{N^3}\right].
 \tag{19}
\]

Here the inner boundary counts vertices, not edges. The screen retains the first-mark term inside U. It follows by complete-component factorization, the fact that an externally rooted connected component entering U visits this boundary, and the exact one-visit formula Q_(ab)(x in K)=G_ax G_xb/G_ab. Source contraction gives V-V_(H minus U)<=sum_(U)w_xF_x+sum_(boundary)F_x^2. This is an actual-free-model statement; it does not replace conditioning by deletion.

Combine (4), (18), and (19). There is C_f independent of N, U, its position and the allowed reductions such that

\[
 \boxed{\frac{\widetilde D_N}{D_N}\ge g\!\left(C_f\left[
 \frac{|U\cap\operatorname{supp}w_N|}{N^{3/2}\sqrt{\chi_N}}
 +\frac{|\partial_{\rm in}U|\sqrt{\chi_N}}{N^{3/2}}\right]\right).}
 \tag{20}
\]

For U=y+Lambda_r this implies

\[
 \boxed{\frac{\widetilde D_N}{D_N}\ge
 g\!\left(C_f\left[\frac{(r+1)^3}{N^{3/2}}
                      +\frac{(r+1)^2}{\sqrt N}\right]\right).}
 \tag{21}
\]

Consequently, for every deterministic integer sequence r_N=o(N^(1/4)),

\[
 \boxed{\liminf_{N\to\infty}\,
 \inf_{\substack{y\in\mathbb Z^3\\\text{allowed modifications in }y+\Lambda_{r_N}}}
       \frac{\widetilde D_N}{D_N}\ge1.}
 \tag{22}
\]

The retained chi_N version (20) may be stronger. The r_N scale is a sufficient range, not claimed optimal. The conclusion is one-sided persistence: a local change cannot erase a fixed fraction of the actual source's negative fourth cumulant, even if delta_N itself tends to zero. It does not prove delta_N bounded below, does not give Dtilde_N/D_N -> 1, and does not assert that a full Q_N cluster fits inside such a hole. If the remaining source is nonzero, its own normalized defect divided by delta_N is at least the same lower bound because Vtilde_N<=V_N; no new positivity conclusion follows.

All passages first fix N and the finite modification, use genuine free outer boxes, and pass their finite spin moments. The finite theorem is uniform in couplings and graph size, and the right side of (19) is the original infinite covariance envelope. This yields constants uniform in the position and strengths after passage. No rate for a fixed-ratio outer volume, random-domain uniqueness, infinite current law, or complex-zero convergence is required.

## 5. Consequence for genuine sequential deletion

Run the actual unweighted process from the preceding replica note: A_0=H, then K_(j+1) has the current-source law of the genuine remainder A_j with its own V_j, and A_(j+1)=A_j minus K_(j+1). Retain source coefficients, and absorb extinction. Every realized remainder is a permitted weakening of H, so (2) applies directly with the ORIGINAL D,T,V.

Write ell_j=1-V_j/V. The previous proven bound is E ell_m<=min(1,2(4^m-1)delta/3). If D_j<=q^2D for some j<=m, then ell_j and hence ell_m exceed the threshold from Section 3. Thus

\[
 \boxed{P\left(\min_{0\le j\le m}D_j\le q^2D\right)
 \le\min\left\{1,\frac{(4^m-1)T}{10DV(1-q)^2}\right\}
 \le\min\left\{1,\frac{(4^m-1)\sqrt{2\delta/3}}{(1-q)^2}\right\}.}
 \tag{23}
\]

The minimum event is recorded through the whole history; D_j need not be pathwise monotone. A hypothetical small-defect sequence therefore retains any fixed fraction q^2 of its original unnormalized defect, throughout every deletion horizon satisfying 4^(m_N) sqrt(delta_N) -> 0, with probability tending to one. This is a distinct event and a narrower subhorizon than the existing variance-loss theorem. It is not the sought extension to polynomially many deletions. The fixed-source free-volume order transfers its finite-box probability limsup version as before.

## 6. Why the first and sixth balances alone do not improve the horizon

The following is a countercheck on a proposed moment-only inference, NOT a counterexample to genuine current deletion. At a state n=4^k, take n independent spins with coefficients 1/sqrt(n), so

\[
 V=1,\quad D=2/n,\quad T=16/n^2,\quad\kappa_8=-272/n^3.
\]

With probability 1/n replace the state by the empty model. Otherwise replace it by n/4 independent spins with coefficients 2/sqrt(n). This resets source weights and is not an induced-domain operation. The surviving state's variance remains one, D'=8/n and T'=256/n^2. Nevertheless its loss and sixth balance hold EXACTLY:

\[
 E\ell=\delta=1/n,\qquad
 ED'=D+6E\ell^2-T/2=8/n-8/n^2.
 \tag{24}
\]

Each state separately is a bounded Lee--Yang Ising source. The square-variance drift derived from E ell also holds. Starting at n=4^m, extinction within m steps has probability

\[
 1-\prod_{j=1}^m(1-4^{-j})\ge1/4,
\]

even though m^2 delta=m^2/4^m -> 0. Thus these moment constraints and scalar signs cannot alone imply that horizon. The example does not satisfy the full replica identity or the fixed-source weakening condition in Theorem 1.

This failure is detected by the next coefficient, which also supplies a useful exact audit of the true process. Put H_8=kappa_8(M). Expanding the preceding identity E_Q f_deleted(t)^2=(ff''-f'^2)/V through t^6 gives

\[
 \boxed{E_QT_K+30V E_Q[\ell_KD_K]-60V^3E_Q\ell_K^3
       =T+\frac{15D^2}{V}+\frac{H_8}{2V}.}
 \tag{25}
\]

To verify the coefficients, f_A(t)^2 has t^6 coefficient (E_A M^6+15V_A E_A M^4)/360. The other side has coefficient (E M^8+4V E M^6-5(E M^4)^2)/(720V). Substitute the moment-cumulant identities and then (13) to obtain (25). It is an identity for the real current-averaged induced model, not a sign assertion about an eighth-order tensor. In the artificial transition above, left minus right in (25) equals -60(n-1)(n-2)/n^3<0. Exact checks reject it. More structural or higher-identity input is needed for a genuine improvement; adding a few moment inequalities without verifying the whole model is insufficient.

## 7. Evidence and remaining obligation

The checker hashes the unchanged replica/current modules before import. A new high-temperature source-XOR polynomial calculation independently verifies their direct spin moments through order eight on every induced fixture. Actual Q laws still come from the separate untruncated integer-current construction, not from the identities being tested. Deterministic vertex, source and edge weakenings are all checked, as are positive magnetic-response order, the optimized radical-free inequality, both sixth power-sum bounds, real one-step destruction, and the sequential EVER-hit event. The eighth equality is checked on every nonextinct induced current model. The full eight-vertex cube is included for spin/parity weakening tests only, not claimed as a raw-current enumeration. Closed-form independent-source and moment-only examples have separate rational checks.

Finite paired-product algebra checks are not asserted to define Ising random variables; they only test Jensen and the optimization identities. All bounds use rational arithmetic, with no floating optimizer, zero fit or changed expected inequality. General Lee--Yang, GKS/GHS, infinite-lattice and all-size statements rest on the written proofs and explicitly qualified sources. This is mathematical self-review with independently organized finite calculation, not independent-agent, external-referee or proof-assistant certification.

The initial 4^m horizon question remains unresolved. The achieved critical result (22) constrains how sharply local weakening can suppress the existing nonlinearity; it does not supply the missing positive macroscopic response. Fixed pure-power normalization, full-sequence convergence, final OS requirements and full conformal covariance are not advanced by a claim of completion. Only new Ising 3.3.1 files belong to this batch. Peers, repository instructions and old checkers are unchanged. Ordinary Git failed local DNS; a complete checkout, full consistency checking and central view regeneration remain unavailable and are not replaced by a partial inventory. Actual publication and byte replay are recorded after execution.
