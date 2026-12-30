# Thermal decomposition of the fourth observation source tensor

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Developers: coordinator and query contributor, with independent development agreement; the later TD20 extension is by the coordinator. **Complete nonparticipant review: PASS for TD1–TD19, with a separate targeted PASS for TD20. The classical S6 input is now independently verified; M4 remains unproved here.**

The next zero-field connected observation tensor has an exact decomposition into a nonnegative pair-response term and a thermal derivative of a single-spin fourth Ursell function. The pair-response term has a dimension-independent Hilbert–Schmidt bound. The independently verified classical sixth-Ursell sign supplies a one-sided bound for the full tensor. Adding fourth-Ursell thermal monotonicity would close the full initial tensor bound with constant 2304 and give \(V_m''''(0)\le2496A\). A quantitative estimate on the positive thermal-response part is a weaker sufficient alternative, isolated in (TD20).

The distinction between these conclusions is part of the theorem. The external proof offered for thermal monotonicity has an independently verified counterexample to one of its auxiliary restricted lemmas. It is not adopted here as a completed proof of that input. The full 2304 and 2496 bounds below are therefore conditional. No uniform positive-time Taylor remainder is inferred.

## 1. Original source and the tensor to be bounded

Start with a finite zero-field Ising model with arbitrary nonnegative pair couplings and free spins. Expectations in the single-spin model are denoted by angle brackets when useful. Two independent original replicas are \(\sigma,\tau\). For a nonzero nonnegative source w, set

\[
X=\sum_x w_x\sigma_x,\quad C=\langle X^2\rangle>0,\quad
F_i=\langle X\sigma_i\rangle,\quad s_i=F_i^2/C.
\tag{TD1}
\]

Keep the original allocation \(q_i=\sigma_i\tau_i\) and source
\(m=E(X^2/C\mid q)\). On a finite observation set I, take \(u_i\ge0\), \(Z_i=u_iq_i\), and

\[
G_{ij}=\langle\sigma_i\sigma_j\rangle,\quad
M_{ij}=u_i u_j G_{ij}^2,\quad
0\preceq M\preceq I,\quad
A=\sum_{i\in I}u_i^2s_i^2.
\tag{TD2}
\]

The source covariance and its fourth observation cumulant are

\[
H_{ij}=E[(m-1)Z_iZ_j],\qquad
L_{i_1i_2i_3i_4}
=\operatorname{cum}(m,Z_{i_1},Z_{i_2},Z_{i_3},Z_{i_4}).
\]

Every occurrence of an index is a formal derivative position, even when physical labels coincide. Write J=(i,j,k,l), \(u_J=u_i u_j u_k u_l\), \(G_J=\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle\). In a sum over six position pairs ab, cd denotes the complementary position pair. The reviewed connected hierarchy gives

\[
L_J=E[(m-1)Z_iZ_jZ_kZ_l]
-\sum_{ab\subset J,\ |ab|=2} H_{ab}M_{cd}.
\tag{TD3}
\]

This is the exact cumulant subtraction, not a difference of separately bounded moments. Repeated-index contributions have a separate [complete bound](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/source-cumulant-repeated-indices.md); the argument below treats all formal positions at once.

Define

\[
e_{ab}=\frac{\operatorname{Cov}(X^2,\sigma_a\sigma_b)}C.
\]

GKS and the four-spin Lebowitz inequality imply

\[
0\le e_{ab}\le 2\sqrt{s_a s_b},\qquad
H_{ab}=u_a u_b G_{ab}e_{ab}.
\tag{TD4}
\]

Indeed expand X twice with nonnegative weights and sum
\(\operatorname{Cov}(\sigma_x\sigma_y,\sigma_a\sigma_b)
\le G_{xa}G_{yb}+G_{xb}G_{ya}\).
These identities and inequalities retain the original variance C.

## 2. An exact thermal decomposition

For four formal single-spin positions, let

\[
U_4(J)=G_J-G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk}.
\]

Define the thermal response at the original law by

\[
\begin{aligned}
D_XU_4(J)
&=\left.\frac{d}{d\lambda}U_{4,\lambda}(J)\right|_{\lambda=0},\\
d\mu_\lambda
&=\frac{e^{\lambda X^2}}{\langle e^{\lambda X^2}\rangle}\,d\mu .
\end{aligned}
\tag{TD5}
\]

The normalization C appearing elsewhere is the baseline variance; it is not differentiated. The perturbation preserves zero field. Since
\(X^2=\sum_xw_x^2+2\sum_{x<y}w_xw_y\sigma_x\sigma_y\),
the derivative is a nonnegative direction in pair-coupling space, allowing zero baseline edges. Ordinary finite differentiation gives

\[
D_XU_4(J)
=\operatorname{Cov}(X^2,\sigma_J)
-C\sum_{ab\subset J,\ |ab|=2} e_{ab}G_{cd}.
\tag{TD6}
\]

The original two-replica raw term in (TD3) is
\(u_JG_J\operatorname{Cov}(X^2,\sigma_J)/C\).
Substitute (TD6), and add and subtract the six exact pair terms. This proves

\[
\boxed{\quad L_J=P_J+R_J,\quad}
\tag{TD7}
\]

where

\[
\begin{aligned}
P_J&=u_J\sum_{ab\subset J,\ |ab|=2}
e_{ab}G_{cd}\big(G_J-G_{ab}G_{cd}\big),\\
R_J&=\frac{u_JG_J}{C}\,D_XU_4(J).
\end{aligned}
\tag{TD8}
\]

Both (TD7) and (TD8) are unconditional exact identities in the stated Ising setup.

## 3. A connected chain budget

For an ordered tuple define

\[
T_{ijkl}
=u_i u_j u_k u_l\sqrt{s_i s_l}\,
G_{ij}G_{jk}G_{kl},\qquad
S_{i_1i_2i_3i_4}
=\sum_{\pi\in\mathfrak S_4}
T_{i_{\pi(1)}i_{\pi(2)}i_{\pi(3)}i_{\pi(4)}}.
\tag{TD9}
\]

All 24 formal permutations are retained when labels repeat. These tensors are entrywise nonnegative. For \(x_i=u_is_i\),

\[
\sum_{i,j,k,l\in I}T_{ijkl}^2
=x^TM^3x\le x^Tx=A.
\]

The equality follows by inserting the three factors of M; the two end factors x provide the remaining \(u_i s_i\) and \(u_l s_l\). The inequality is spectral calculus for \(0\preceq M\preceq I\), not an entrywise replacement of a cumulant. Permuting ordered indices preserves the Hilbert–Schmidt norm, so the triangle inequality gives

\[
\|S\|_{\rm HS}\le24\sqrt A.
\tag{TD10}
\]

No source size or observation size enters this budget. It is valid also at A=0.

For each position split ab|cd, GKS and Lebowitz give

\[
0\le G_J-G_{ab}G_{cd}
\le G_{ac}G_{bd}+G_{ad}G_{bc}.
\]

Together with (TD4), this bounds the corresponding summand of P by

\[
2u_J\sqrt{s_a s_b}\,G_{cd}
\big(G_{ac}G_{bd}+G_{ad}G_{bc}\big).
\]

These are the two chains with endpoints a,b and the two orders of c,d, each with coefficient 2. Summing over six unordered endpoint pairs gives exactly the 24 oriented chains in S: each chain and its reversal have the same value. Thus

\[
\boxed{\quad 0\le P_J\le S_J,\qquad
\|P\|_{\rm HS}^2\le576A.\quad}
\tag{TD11}
\]

This is an unconditional new bound.

## 4. The two different sign inputs

The following assertions are separated rather than treated as a single input:

**S6.** At the original single-spin law,
\[
U_6(X,X,\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0
\quad\hbox{for all observation tuples}.
\tag{TD12}
\]

**M4.** At the same law and nonnegative source direction,
\[
D_XU_4(i,j,k,l)\le0
\quad\hbox{for all observation tuples}.
\tag{TD13}
\]

The six-spin sign theorem for arbitrary labels implies S6 by multilinearity and nonnegative w. This input has now been supplied by the [complete Sylvester 1975 primary-proof intake](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/shlosman-ursell-sign-intake.md), SI1–SI13, and its [full nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/sixth-ursell-sign-independent-review.md). The adopted proof is the non-strict sixth-order part of Sylvester's Theorem 3.1, with direct repeated-label and fixed critical/summable-source passages. The inaccessible Shlosman proof and the CJN monotonicity proof are not premises. Consequently S6 is a verified classical input in the stated Ising setup, so (TD17) and (TD20) are unconditional there. The displayed S6 labels are retained to show precisely which deduction uses that input.

The bondwise fourth-Ursell monotonicity statement, if established for all nonnegative pair couplings, implies M4 by the expansion of X squared in (TD5). These implications have different proof requirements. S6 alone does not state the sign of \(D_XU_4\).

The fixed primary Camia–Jiang–Newman source states the required bondwise monotonicity, but its supplied proof is currently blocked for intake by the [external audit](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/source-cumulant-thermal-decomposition-review.md) and the [coordinator's independent review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/cjn-proposition2-independent-review.md). The exact example refutes its auxiliary Proposition 2(43), not the main monotonicity theorem. After the unit independently reconstructed it, the same example was found in Borgnia, Chung and Shapiro, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), Appendix A, equations (A.1)–(A.3); that source is credited with the prior result. This manuscript therefore does not claim M4 as proved. The [separate direct derivative attempt](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fourth-ursell-derivative-attempt.md) proves it for repeated observation labels by GKS and records the remaining normalized-current comparison for four distinct observations.

## 5. Source legs in the single-spin sixth cumulant

At zero field, exact cumulant differentiation gives

\[
\boxed{\quad
D_XU_4(J)
=U_6(X,X,\sigma_J)
+2\sum_{a\in J}F_a\,U_4(X,\sigma_{J\setminus a}).
\quad}
\tag{TD14}
\]

One way to check the coefficient is the cumulant-of-a-product identity. Treat the two source legs X as separate formal arguments before merging them to X squared. The connected single block gives U6. If the two source legs lie in two separate blocks, each block must have even total degree by zero field. The four observation positions split as 1+3 or 3+1; each choice of the singleton observation occurs twice. These are the eight terms displayed in (TD14). Blocks with no connection to the merged source product cancel in the cumulant subtraction. Equivalently, differentiating the four-spin moment expansion directly gives the same identity. Repeated physical labels do not change formal multiplicities. The generic bondwise form of this identity also appears in the prior Appendix A, equation (A.5), directly checked after the unit's derivation. It is an exact reused identity, not a claimed new general cumulant formula.

For any four single-spin labels, the random-current four-point identity gives

\[
0\le -U_4(\sigma_x,\sigma_a,\sigma_b,\sigma_c)
\le 2\min\{G_{xa}G_{bc},G_{xb}G_{ac},G_{xc}G_{ab}\}.
\]

For distinct labels this is the usual current nonconnection/complementary connection probability bound, with each of the three choices of pairing. Its extension to repeated labels can be verified without a new current construction: the patterns 4,31,22,211 have U4 respectively
\(-2,-2G_{ab},-2G_{ab}^2,-2G_{ab}G_{ac}\).
In the last case GKS gives \(G_{bc}\ge G_{ab}G_{ac}\), which is the only further comparison needed for the minimum bound. The other patterns satisfy it immediately.

Multiply by \(w_x\ge0\) and sum x. Since each of the three separate upper bounds can be summed, their minimum can be taken afterwards:

\[
0\le-U_4(X,\sigma_a,\sigma_b,\sigma_c)
\le2\min\{F_aG_{bc},F_bG_{ac},F_cG_{ab}\}.
\tag{TD15}
\]

This uses the original one-copy F and C, not the posterior allocation covariance.

## 6. What the verified S6 input proves

Under S6, (TD14) and (TD15) give

\[
-R_J\le
4u_JG_J\sum_{a\in J}
\sqrt{s_a}\min_{b\ne a}
\big(\sqrt{s_b}\,G_{J\setminus\{a,b\}}\big).
\tag{TD16}
\]

This remains a valid upper bound when R is positive; no sign of R was used.
To compare its right side with S, use the four-spin Wick upper bound
\(G_J\le G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}\).
For a fixed pairing and a fixed first endpoint a, replace the minimum in (TD16) by the average over the two labels b in the opposite Wick pair.

There are three Wick pairings, four choices of a and two choices of b. Each resulting product is the chain with endpoints a,b, with its first and last edges given by those two Wick pairs. Every oriented four-position chain occurs exactly once. The coefficient is \(4/2=2\). Consequently

\[
-R_J\le2S_J,\qquad
(L_J)_-:=\max\{-L_J,0\}\le2S_J,
\]

where the second inequality uses \(P_J\ge0\). Therefore

\[
\boxed{\quad\text{S6 implies }
\|L_-\|_{\rm HS}^2\le2304A.\quad}
\tag{TD17}
\]

The negative part is entrywise, not the negative spectral part of a matrix flattening. This estimate alone does not control the squared norm of the positive entries and therefore does not close the next connected-derivative bound.

## 7. What the additional M4 input would prove

Under M4, \(R_J\le0\), since \(u_J,G_J,C\) have the appropriate nonnegative signs. Write \(N_J=-R_J\ge0\). Under S6 as well, (TD16) gives \(0\le N_J\le2S_J\), whereas (TD11) gives \(0\le P_J\le S_J\). The exact subtraction \(L=P-N\) then satisfies

\[
|L_J|\le\max\{P_J,N_J\}\le2S_J.
\]

The sharper maximum bound is legitimate because both terms have known signs. Adding separate absolute upper bounds would unnecessarily lose the cancellation. It follows that

\[
\boxed{\quad
\text{S6 and M4 imply }\|L\|_{\rm HS}^2\le2304A.
\quad}
\tag{TD18}
\]

The [reviewed Gaussian hierarchy](connected-observation-hierarchy.md), CH14, supplies
\(V_m''''(0)\le\|L\|_{\rm HS}^2+192A\).
It therefore gives the further conditional consequence

\[
\boxed{\quad
\text{S6 and M4 imply }V_m''''(0)\le2496A.
\quad}
\tag{TD19}
\]

All formal repeated indices are already included in (TD18); the repeated-index bound is not added again. The constants are not claimed optimal. This is a bound on the fourth derivative itself, whose Taylor coefficient is divided by 24.

Even if both inputs were independently settled, (TD19) would concern only the initial zero-field derivative. It would give no all-window uniform control of the positive-time source cumulants or of the next Taylor remainder. In particular it does not imply the desired \(V_m(t)\le Kt^2A\) on a scale-independent interval.

### 7.1. The positive thermal part is an exact alternative

Under S6 alone, define the entrywise positive thermal part
\[
(R_J)_+=\frac{u_JG_J}{C}\big(D_XU_4(J)\big)_+.
\]
The unconditional \(P\ge0\) gives \(R_+\le L_+\) entrywise. On entries with \(R\ge0\), \(L=P+R\ge0\) and \(L\le S+R_+\). On entries with \(R<0\), write \(N=-R\). The already proved S6 bound gives \(N\le2S\), so \(|P-N|\le2S\). Together these cases imply
\[
R_+\le |L|\le2S+R_+.
\]
Taking Hilbert–Schmidt norms and using (TD10) proves the quantitative comparison
\[
\boxed{\quad
\text{S6 implies }
\|R_+\|_{\rm HS}\le\|L\|_{\rm HS}
\le\|R_+\|_{\rm HS}+48\sqrt A.
\quad}
\tag{TD20}
\]
Thus a uniform \(O(A)\) bound for the full squared tensor norm is equivalent, up to explicit constants, to such a bound for \(\|R_+\|_{\rm HS}^2\). It is not necessary to prove the stronger pointwise M4 statement if this quantitative positive-part estimate can be obtained directly. If \(\|R_+\|_{\rm HS}^2\le K_+A\), the resulting derivative bound is
\[
V_m''''(0)\le\big((48+\sqrt{K_+})^2+192\big)A.
\]
At \(K_+=0\) this recovers 2496. The new estimate on \(R_+\) is not proved here. Formula (TD20) is an exact reduction of the remaining initial-tensor problem, not a bound for the positive-time posterior. This short extension was developed by the coordinator after the initial TD1–TD19 review freeze and received its own targeted nonparticipant review.

## 8. Actual critical state and fixed summable source

The exact identities and the unconditional P bound pass to the prescribed critical free state on the cubic lattice. For a fixed finite source and observation set, they involve only finitely many bounded spin moments. The finite-box correlations converge to the specified state. If u satisfies (TD2) for the limiting G, hold u fixed. GKS gives entrywise \(0\le G_\Lambda\le G\), hence entrywise \(0\le M_\Lambda\le M\). For symmetric entrywise nonnegative matrices this implies the required operator-norm inequality, by replacing a test vector by its absolute value in the Rayleigh quotient. No false Loewner comparison \(M_\Lambda\preceq M\) is needed. Thus every finite-box bound has the same admissible u and passes with \(A_\Lambda\to A\).

The same passage applies to S6 or M4 if the corresponding assertion has first been proved uniformly for the finite ferromagnetic models. At the infinite-volume state, \(D_XU_4\) may simply be defined by the finite moment combination (TD6). For a bounded fixed source, it is also the derivative under the bounded density tilt in (TD5). This is not a claim of differentiability of an infinite-volume critical Gibbs state with respect to all of its bulk couplings.

For a fixed nonnegative summable source, truncate w in finite sets. The spin sums converge uniformly and their variance denominator tends to the positive C. All F values on finite I, all cumulants with the two source legs, P,R,L,S and A converge. The displayed finite sums and inequalities therefore persist. No estimate uniform in a growing source family, no scale-uniform restoration rate and no new infinite conditional-law identification is used.

## 9. Evidence and next gap

The coordinator and query contributor obtained the allocation thermal decomposition, the chain counting and the conditional constants independently before comparing their derivations. This is development agreement. The generic single-spin product-cumulant identity and the auxiliary-lemma counterexample have the prior sources credited above; the unit's new contribution is their explicit separation and application to the original allocation source tensor and its Hilbert–Schmidt budgets. The endpoint contributor, who did not participate in that development, completed the [full nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/thermal-decomposition-manuscript-review.md) of TD1–TD19 and the subsequent targeted review of TD20. Both passed without mathematical changes. The earlier source-proof audit is a different task and is not counted as that manuscript review.

The initial mathematical freeze was d1ee7f63eb1825b843b08b45e81e391674b7e0e337e9c280942874024205a0e7; the priority-corrected version was 9f6560df5c9b639c659c380c285bc7e31b11bfd625818e9c66a0c3617478f9a6. The separate TD20 mathematical extension froze at b819ccc936c528a07d0b6a50d546451c3caffeeb92c1da50c10658f7ce2dc7db. The subsequent source-status update supplies the already isolated S6 premise from the separately reviewed classical proof and changes no equation or tensor argument. The primary intake's canonical SHA-256 is cc513f95c1aa277bbff661b18afa5faf133e95337eb120a6fe42234b33cd861f.

The unconditional new conclusions are the exact decomposition (TD7), \(\|P\|_{\rm HS}^2\le576A\), the entrywise negative-part estimate \(\|L_-\|_{\rm HS}^2\le2304A\), and the positive-thermal-part reduction (TD20), the latter two using the verified classical S6 input. M4 is an additional sufficient input for the full conditional estimates (TD18)–(TD19); a quantitative positive-part bound is a weaker alternative. The primary-source issue and all failed adoption decisions remain recorded rather than being hidden behind a theorem citation.

The immediate remaining alternatives are an independently verified proof of the needed M4 special case, a valid replacement estimate for the positive part of L, or a direct averaged positive-time source-Hessian estimate. The main unit target still requires much more, including a scale-independent non-Gaussian signal in the actual critical model, the full all-mesh limit and the stated conformal and OS properties. None is inferred here.
