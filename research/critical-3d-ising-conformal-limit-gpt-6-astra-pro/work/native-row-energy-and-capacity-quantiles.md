# Native row energy and actual source-capacity quantiles

Ising 3.3.1. Author: `/root/peer_audit_c`. Research date: 2026-10-13 UTC. NRE-v1 is a new author manuscript, not an independent review. The original non-Gaussian conformal-limit problem remains OPEN.

This note combines the old two-source occupation exponential majorant with the old original-native mass quantile. The additional step controls every covariance-energy row of the actual component in one fixed macroscopic box, with high probability, before choosing a native counting-measure trial. At every sufficiently large real scale this replaces the triple-bubble capacity certificate by a squared bubble and one logarithm. On the already established SQ list, combination with the old radial-path certificate gives the explicit Binder lower bound \(cR^{-1/3}[\log(2+R)]^{-5/3}\). This is a vanishing lower bound, not a fixed positive Binder amplitude.

All direct and comparison sources are pinned to repository `TheorySwampland/ising-model`, commit `5290db959478b408f7aa42750f4d04675517a2fc`. The personal ledger records full bodies, actual reading, old roles and partial navigation. No source program, mathematical checker, enumeration, simulation or CAS was run. No other unit or frozen predecessor was changed.

## 1. Original law, quantities and theorem

Use the prescribed zero-field critical nearest-neighbor free Ising state on \(\mathbb Z^3\), with original covariance \(G(x-y)=E\sigma_x\sigma_y\), \(G(0)=1\). At every real \(R\ge1\), retain the complete Gaussian source
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 F_R=G*w_R,\quad \lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}Gw_R,
 \qquad b_R=\sum_xw_R(x)G(x)^2.
 \tag{NRE1}
\]
Here \(b_R\) is a scalar Gaussian bubble, distinct from the observation-dependent scalar \(B_h\) used below. The original marked-current probability \(Q_R\) samples the ordered physical pair \((a,b)\) with mass \(w_R(a)w_R(b)G(a-b)/V_R\), then an original integer current \(n_1\) with parity boundary \(a\triangle b\), and one independent original vacuum current \(n_2\). Let \(S,T,C\) be the root's odd-edge component of \(n_1\), positive-support component of \(n_1\), and positive-support component of \(n_1+n_2\), respectively. Thus \(S\subset T\subset C\) on the same probability space. Repeated source marks cancel parity but retain their physical root. No current count is capped or removed.

For finite \(A\), the adopted nonnegative source capacity is
\[
 \operatorname{Cap}_R^F(A)=
 \sup_{\substack{h\ge0,\ h\ne0\\\operatorname{supp}h\subset A}}
 \frac{(F_R\cdot h)^2}{V_R h^{\mathsf T}Gh},
 \qquad \operatorname{Cap}_R^F(\varnothing)=0.
 \tag{NRE2}
\]
It is a deterministic fresh-spin functional evaluated after the current set is sampled. It is not a conditional spin covariance under the current record. Write \(X_{w_R}=\sum_xw_R(x)\sigma_x\) and put
\[
 \delta_R=\frac{3V_R^2-E X_{w_R}^4}{2V_R^2},\qquad
 L_R=\log(2+R),\qquad Q_r=\{x:|x|_\infty\le r\}.
 \tag{NRE3}
\]

**Theorem.** There are fixed \(c,p>0\), a fixed finite \(M\ge4\), and \(R_0\), such that every real \(R\ge R_0\) satisfies
\[
 \boxed{Q_R\left\{
 T\subset Q_{MR},\quad |S|\ge c\frac{\lambda_R}{b_R},\quad
 \operatorname{Cap}_R^F(S)\ge
 c\frac{\lambda_R^2}{R^3 b_R^2 L_R}
 \right\}\ge p.}
 \tag{NRE4}
\]
In particular, with constants reduced if necessary,
\[
 E_{Q_R}\operatorname{Cap}_R^F(S)\ge
 c\frac{\lambda_R^2}{R^3 b_R^2L_R},\qquad
 \delta_R\ge c\frac{\lambda_R^2}{R^3b_R^2L_R}.
 \tag{NRE5}
\]
There is no H/SQ, small-deficit, power-law, continuum-field or scale-selection hypothesis in NRE4–5. The threshold can tend to zero. The native marginal is the original one-current law obtained by forgetting \(n_2\); the auxiliary current is used only in the upper-energy comparison and the credited mass argument.

On the **same pre-existing SQ list** used in SMC and IB, without selecting or intersecting another list,
\[
 \boxed{\delta_R\ge cR^{-1/3}L_R^{-5/3}.}
 \tag{NRE6}
\]
NRE6 is not an all-real evaluated power bound, and no intersection with an arbitrary prescribed Gaussianizing sequence is asserted. NRE5, with the actual unevaluated \(b_R,\lambda_R\), does hold on any real-scale sequence.

## 2. Credited source contracts

The following are used as already established mathematical inputs; their displayed arguments and complete available reviews were personally read. A self-review remains a self-review.

* **SW:** own `work/survival-weighted-occupation-transport.md`, blob `cfb14dd558325f09907670d5dd13cc4e92413cae`, and complete self-review `c2c55452fdf14dd351f68f4502abd68a9a016b35`. Its §4 gives the two-mark source-color determinant majorant, especially SW13–14. SW itself credits own earlier source-occupation-resolvent equation (2). The two-mark finite argument is recalled below. No survival-weighted four-source law is substituted for \(Q_R\).
* **AN:** own `work/all-real-native-capacity-and-ns-stop.md`, blob `5c01810c9d1592c487be6af663743bb80646b3a1`, and complete multi-manuscript independent review `f911984d31a3b5fb84ea8b353ae3f05d742b2e80`. AN3–4, AN7–11 and its fixed-scale passage provide the complete Gaussian comparisons, actual whole-component containment, and original-native mass quantile. AN5–6 already give the triple-bubble capacity threshold. Its separate rare NS obstruction remains unchanged.
* **NB:** own `work/native-mean-bubble-bridge.md`, blob `f0797b11651fb04ea370486565a62f087bd3ea19`, and full independent review `1b858af2b7aa331f39bf0b3a893392b42d0ee6f5`. NB7 is the original-native linear prediction/deficit comparison, with the original prior and fresh-spin order. Its NP/NA ancestry is credited, not claimed as newly proved here.
* **SMC:** peer 3.3.3 `work/same-sq-native-mass-and-capacity.md`, blob `a2945c8e5a903866bf181d972cb46f701180bded`, and full independent review `f4ec2913711c6f8daeaad5f2257a95533a3a9140`. SMC6–9 and AN14–15 give the same-SQ mixed-envelope Gaussian bubble budget; SMC23 states the existing IB radial-path certificate. This note uses those published results in exactly that source/list, not a new path or selector theorem.

The adopted actual-model inputs, using fixed model constants, are
\[
 W_R\asymp R^3,\quad \lambda_Rw_R(i)\le F_R(i)\le\lambda_R,
 \quad V_R\asymp\lambda_RR^3,\quad
 Q_R(C\not\subset Q_{MR})\le C_{\rm CT}/M,
 \tag{NRE7}
\]
and there are \(c_1,p_1>0\), independent of real large \(R\), such that
\[
 Q_R\{|S|>c_1\lambda_R/b_R\}\ge p_1,
 \qquad E_{Q_R}\operatorname{Cap}_R^F(S)
 \le E_{Q_R}{\cal L}_{w_R}(S)/V_R
 \le2\delta_R-\delta_R^2\le2\delta_R.
 \tag{NRE8}
\]
The first part is AN11. It comes from the conditional decoration inequality \(E[\sum_{z\in C}w_R(z)\mid\text{complete native record}]\le b_R|S|\), together with the actual augmented first/second moments. It is not a lower transfer through \(S\subset C\). The second part is NB7 and the inclusion of nonnegative trials in the signed linear optimum. The original spin conditional prediction and hitting comparisons are evaluated for a deterministic set before averaging over the current record.

## 3. Finite two-mark occupation majorant

For this section only, \(H\) is any finite free zero-field ferromagnetic Ising graph with finite nonnegative couplings, and \(w\ge0\) is nonzero. All expectations use its original marked sourced-plus-vacuum experiment \(Q_w\), with true \(G,F=Gw,V=w^{\mathsf T}Gw\). For deterministic \(h\ge0\), let
\[
 Z_h=\sum_{i\in C}h_i,\quad
 P_h=D_{\sqrt h}GD_{\sqrt h},\quad a_h=D_{\sqrt h}F,\quad
 B_h=\operatorname{tr}P_h^2=\sum_{i,j}h_ih_jG_{ij}^2,\quad
 A_h=\frac{|a_h|^2}{V}.
 \tag{NRE9}
\]
The old two-mark coefficientwise majorant is
\[
 E_{Q_w}\sinh(tZ_h)
 \preceq \frac{t}{V}a_h^{\mathsf T}(I-t^2P_h^2)^{-1}a_h
             \det(I-t^2P_h^2)^{-1/2}
 \preceq tA_h(1-B_ht^2)^{-3/2}.
 \tag{NRE10}
\]
Here coefficientwise order compares nonnegative odd Taylor coefficients. The right side can be evaluated for \(0\le t< B_h^{-1/2}\) when \(h\ne0\). For \(h=0\), every occupation quantity is zero.

For completeness, this is the finite SW two-mark argument, not a Gaussian premise about Ising. Give every positive-support component an independent fair sign \(q_C\). Conditional on the currents and the root, sign averaging \(q_a\sinh(t\sum h_iq_i)\) gives \(\sinh(tZ_h)\) times the coshes of the other nonnegative component masses. This coefficientwise dominates \(\sinh(tZ_h)\). For an odd labelled tuple \(I\), switching the parity of \(a\) together with \(I\) between the sourced and vacuum current and summing the original ordered source marks gives
\[
 E_{Q_w}E_q\left[q_a\prod_{i\in I}q_i\right]
 =\frac{\langle X_w\sigma_I\rangle^2}{V}.
 \tag{NRE11}
\]
Labels may repeat, including physical marks. Parities cancel only inside products; no term is removed from the ordered sums. The switched current with the transferred source makes the component parity condition automatic. Zero-correlation mark pairs have zero mixture mass and need no division.

Ordinary ferromagnetic labelled Wick domination bounds each factor on the right of NRE11 by its centered Gaussian counterpart with covariance \(G\). Nonnegative source and observation coefficients allow the contraction. Two independent auxiliary Gaussian vectors \(\phi,\psi\) therefore give the middle expression in NRE10 by evaluating \(V^{-1}E[(w\cdot\phi)(w\cdot\psi)e^{t\phi^{\mathsf T}D_h\psi}]\). These Gaussian vectors are an analytic majorant, not sampled spins in the current experiment.

For the last inequality, covariance Cauchy–Schwarz gives \(a_ha_h^{\mathsf T}\preceq VP_h\). Since \(P_h\) is positive semidefinite,
\[
 A_h\le\|P_h\|\le\sqrt{B_h},\quad
 V^{-1}a_h^{\mathsf T}P_h^{2k}a_h\le A_hB_h^k,\quad
 \operatorname{tr}P_h^{2k}\le B_h^k\quad(k\ge1).
 \tag{NRE12}
\]
Expanding the positive log determinant proves the last coefficientwise comparison in NRE10. Zero eigenvalues require no inverse covariance. These steps reproduce the already published positive two-mark proof; they do not import the distinct SW four-mark insertion or its survival factor.

## 4. Simultaneous actual covariance-energy rows

Let \(D\) be a nonempty finite observation set. In the finite model define
\[
 b(D)=\max_{x\in D}\sum_{y\in D}G_{xy}^2,\qquad
 U_D(x)=\sum_{y\in C\cap D}G_{xy}\quad(x\in D).
 \tag{NRE13}
\]
This \(b(D)\ge1\) retains all diagonal terms. For a deterministic \(x\in D\), set \(h_y=\mathbf1_D(y)G_{xy}\). The symmetric nonnegative matrix \(K=(G_{ij}^2)_{i,j\in D}\) has row sums at most \(b(D)\), so its quadratic form is at most \(b(D)\sum_i h_i^2\). This follows also by \(2h_ih_j\le h_i^2+h_j^2\). Consequently
\[
 B_h=h^{\mathsf T}Kh\le b(D)\sum_{y\in D}G_{xy}^2\le b(D)^2,
 \qquad A_h\le\sqrt{B_h}\le b(D).
 \tag{NRE14}
\]
Evaluate NRE10 at \(t=1/(2b(D))\). It gives
\[
 E_{Q_w}\sinh\!\left(\frac{U_D(x)}{2b(D)}\right)
 \le\frac12(3/4)^{-3/2}=\frac4{3\sqrt3}<1.
 \tag{NRE15}
\]
For \(u\ge1\), \(\sinh u\ge e^u/4\), hence the probability that \(U_D(x)\ge2b(D)u\) is at most \(4e^{-u}\). A finite union bound over the actual sites of \(D\), for \(0<\varepsilon\le1\), proves
\[
 \boxed{Q_w\left\{\max_{x\in D}U_D(x)>
 2b(D)\log\frac{4|D|}{\varepsilon}\right\}\le\varepsilon.}
 \tag{NRE16}
\]
The logarithm is at least \(\log4>1\). This is a probability bound in the original \(Q_w\), uniform over its source. There is no new measure weighted by \(U_D\), no conditioning on a typical current, and no geometric independence assertion.

The same assertion holds at fixed \(R,D\) in the original infinite critical law, with \(G\) its infinite covariance and \(C\) the actual component. To see this without exchanging limits, in every finite outer graph use the deterministic observer \(h_y=\mathbf1_D(y)G(x-y)\) built from the infinite covariance. Its source-color quantities still use the genuine finite \(G_H,F_H,V_H\). Entrywise \(G_H\le G\) bounds its \(B_h\) by the same \(b(D)^2\); the finite covariance inequality still bounds \(A_h\) by \(\sqrt{B_h}\). The statistic \(\sum_{C\cap D}G(x-y)\) is bounded by a deterministic finite sum. The adopted fixed-mark complete-record passage then passes NRE15, first with a finite source cutoff, followed by unchanged full Gaussian restoration at fixed \(R\). Since \(D\) is finite, its finitely many rows and the union bound are taken only after that passage. Alternatively bounded continuous functions of the finite indicator vector give the same limit. There is no uniform-in-\(R\) outer-box convergence claim.

## 5. One positive-probability native event

Choose \(M\ge4\) once, after \(p_1\) in NRE8, so \(C_{\rm CT}/M\le p_1/4\). Put \(D=Q_{MR}\) and \(\varepsilon=p_1/4\). On this observation set,
\[
 b(D)\le\sum_{|z|_\infty\le2MR}G(z)^2
 \le e^{6M^2}b_R,\qquad
 |D|\le C_MR^3,\qquad
 \log(4|D|/\varepsilon)\le C_{M,p_1}L_R.
 \tag{NRE17}
\]
The Gaussian lower weight on the displacement cube proves the first comparison. It is valid for all real \(R\ge1\), with the literal lattice cube convention. No two-point exponent or doubling estimate is assumed.

By NRE8, NRE7 and NRE16–17, an event of probability at least \(p_1/2\) has all three properties
\[
 |S|>c_1\lambda_R/b_R,\qquad C\subset Q_{MR},\qquad
 \max_{x\in Q_{MR}}\sum_{y\in C\cap Q_{MR}}G(x-y)
 \le C_{M,p_1}b_RL_R.
 \tag{NRE18}
\]
Only a union bound is used; the events need not be independent. In particular \(S\subset C\) now transfers an **upper** row-energy estimate. It is not used for the native mass lower bound. On this same event,
\[
 \sum_{x,y\in S}G(x-y)\le C_{M,p_1}|S|b_RL_R,
 \qquad \sum_{x\in S}F_R(x)\ge e^{-3M^2/2}\lambda_R|S|.
 \tag{NRE19}
\]
The allowed nonnegative trial \(h=\mathbf1_S\) in NRE2 and \(V_R\le C\lambda_RR^3\) therefore give
\[
 \operatorname{Cap}_R^F(S)
 \ge c\frac{\lambda_R|S|}{R^3b_RL_R}
 \ge c'\frac{\lambda_R^2}{R^3b_R^2L_R}.
 \tag{NRE20}
\]
The component is finite in the adopted fixed-\(R\) law, so this is a legitimate finite test vector even though it is chosen after the native record. Every denominator is positive; \(S\) contains its marked root. Equation NRE18 also gives the stated whole-\(T\) containment. Reducing constants proves NRE4. Averaging a nonnegative capacity and then applying the original NB comparison NRE8 proves NRE5. No capacity-to-NS-capture bridge is used.

## 6. Same-SQ evaluation and comparison

On exactly the SMC/IB list let \(a_R=\lambda_R/R^{3/2}\) and \(D_R=1+\log_+(R/a_R^2)\). The already proved mixed-envelope and old native radial certificate say
\[
 c\le a_R\le C\sqrt R,\quad b_R\le Ca_R^2D_R,\quad
 \delta_R\ge c\frac{a_R}{\sqrt R[1+\log(1+a_R)]}.
 \tag{NRE21}
\]
The last inequality is IB's old path result, explicitly retained as SMC23. The full Gaussian bubble comparison, including its outer Gaussian tail, is AN14–15/SMC; the local SQ history is not extended beyond its valid radius. Inserting NRE21 into NRE5 gives \(\delta_R\ge c/(a_R^2D_R^2L_R)\). Both \(D_R\) and \(1+\log(1+a_R)\) are at most \(CL_R\). Thus the two actual lower bounds combine as
\[
 \delta_R\ge c\max\left\{\frac1{a_R^2L_R^3},
                              \frac{a_R}{\sqrt R L_R}\right\}
 \ge c'\left(\frac1{a_R^2L_R^3}\right)^{1/3}
          \left(\frac{a_R}{\sqrt R L_R}\right)^{2/3}
 =c'R^{-1/3}L_R^{-5/3}.
 \tag{NRE22}
\]
This proves NRE6. The cancellation is between bounds for the same actual \(a_R\), source and SQ radius; it is not an optimization over fictitious covariances. The old AN all-real certificate remains \(c\lambda_R^2/(R^3b_R^3)\). The ratio of the new displayed certificate to that expression is \(b_R/L_R\), up to fixed constants. No claim is made that this ratio diverges in the actual model, nor that either certificate has a positive limit. Their maximum remains available. The older SMC/IB numerical bound \(cR^{-2/5}L_R^{-7/5}\) is credited to those sources; NRE22 is a strictly stronger eventual power bound on that same list, although it too vanishes.

## 7. Limit, source and novelty boundaries

All new probability estimates start in the unchanged finite two-current marked experiment. The finite argument keeps the vacuum denominator and the original \(V\); it never divides by a random deleted-source variance. Fixed source cutoffs and true free outer exhaustion precede complete Gaussian endpoint restoration. The full integer-record convergence and critical component finiteness are inherited through AN/NB/SMC, not re-proved as new primary results. Fixed finite \(D\) bounds every row observable, so exponential expectations pass at that fixed scale. The deterministic infinite \(G\) can be used in the finite observer because only \(G_H\le G\) is required. The native mass quantile is adopted in its already constructed countable complete-record law. Only after these operations is \(R\) allowed to grow; SQ is imposed solely for NRE21–22.

Bounded deduplication included complete DEC, BOUND, NC, AN, NB and SMC author/review pairs. DEC already gives the conditional native quantile, and BOUND/NA already use ordinary near/far energy budgets under additional powers. NC already controls native mass in adaptive small-diameter covers from a two-visit budget. AN/SMC already use a mean total-energy estimate on the native mass event. None of those inspected statements is identified with the simultaneous row bound NRE16 or the resulting NRE20. SW's general positive occupation majorant is expressly prior work; this manuscript claims only its covariance-row application and the resulting original-law native quantile/evaluation. This is not a literature-wide priority assertion, and unsuccessful/incomplete repository search results are not proof of absence.

The earlier support-level and high-allocation failed checkpoints remain failed explorations, not premises. A rare finite-energy native construction is not used as a typical event. There is no switch of ordered priors, no four-source collision conditioning, no erasure of the auxiliary vacuum when estimating its own occupation, and no false lower transfer from \(C\) to \(S\). The physical Binder comparison uses the separate already proved native comparison, not an augmented-collision lower bound.

The result pays a new quantitative average and fixed-positive-probability capacity threshold for the original native geometry. It supplies no fixed positive non-Gaussian amplitude, positive completed-attachment mass, original NS scalar/restoration response, same-output inverse fee, pure-power normalization, full-sequence law, uniqueness, OS reconstruction or special conformal covariance. In particular the old AN complete-record capacity-to-stop obstruction is unaffected. Original obligations O1–O5 remain OPEN. An independent noncontributor review and actual author acceptance are still required before this candidate is adopted.
