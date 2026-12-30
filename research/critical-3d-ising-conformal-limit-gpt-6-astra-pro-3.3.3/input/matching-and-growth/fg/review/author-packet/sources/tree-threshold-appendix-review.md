# Independent review of the tree moment-threshold appendix

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed complete manuscript: [tree threshold appendix](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/tree-threshold-appendix.md), equations (A1)–(A33), and its dedicated exact program and recorded output. The reviewer did not participate in this appendix's development. The common finite-tree source definitions and seven-moment recursion were separately reviewed in [the tree-source review](query-even-mode-review.md).

**Verdict: PASS.** The final main-file SHA-256 is `bd492d1e39d06e49fef56ab8e47c78512924afe485e4ad266b24a39c87c1d5e2`. The mathematical review used `9ba2fcefc30f4fb4705e89e247905f40c9c8feab7c41dcba107a805d4373e1bd`; the final version changes only the review-status paragraph and its link. No mathematical correction was requested.

The two fixed-parameter phases, exact threshold amplitudes, monotonicity certificate, arbitrary joint approach to the threshold, and dependence on branching all hold as stated. The maximal fixed-parameter limiting ratio is \((32\sqrt2-33)/3\). This is a necessary lower value for a comparison constant covering all finite free ferromagnets and nonnegative sources. It is not proved to be an upper bound at every finite depth or outside this regular-tree leaf-source family.

## Original source and recurrence normalization

The appendix preserves the physical free-tree spin law, its independent replica, the nonnegative leaf weights, and the original \(C_h=\mathbb EX_h^2\). Its allocation-edge law has independent plus probabilities \(p=(1+t^2)/2\); the conditional edge variable is \(z=(t/p)I\), with mean \(t\) and second moment \(2s/(1+s)\). The root-relative spin sum \(Z_h\) is conditioned on the root being plus, so its odd moments are auxiliary quantities while its even moments equal the original free-spin moments.

The exact physical identities in (A6) and (A10) therefore apply with

\[
K_h=3C_h^2-\mathbb EX_h^4,
\quad V_h=C_h^2\operatorname{Var}(m_h),
\quad \frac{\operatorname{Var}(f_h)}{\delta_h}=1+\frac{4V_h}{K_h}.
\]

The reviewer checked the binary centered recurrences against the independent child variables and the original spin cubic and quartic expansions. Their coefficients match the separately reviewed general-tree calculation. In particular \(K_0=2\) and every term in its recursion is nonnegative, so division by \(K_h\) is valid at every finite depth. No artificial removal of diagonal source labels occurs.

## Closed auxiliary formulas and resonances

The scalar notation \(q=4s\) in the appendix is distinguished from the overlap field \(q_x\). Starting with the binary recurrences, the reviewer solved

\[
H_{h+1}=\xi H_h+2s q^h,
\qquad \xi=\frac{4s}{1+s}<q,
\]

to obtain

\[
H_h=\frac{1+s}{2s}q^h-\frac{1-s}{2s}\xi^h.
\]

Multiplication by \(v=2s/(1+s)\) and subtraction of \(sr_h^2\) gives exactly \(D_h=(1-s)q^h-e_s\xi^h\). Dividing the \(U,L\) equations by \(r_{h+1}=2tr_h\) yields increments \(6s q^h\) and \(2D_h\), respectively. Their finite sums reproduce all of (A14). The expression for \(C_h\) follows by dividing its recurrence by \(2^{h+1}\).

Using the finite polynomial \(S_h(z)=\sum_{j<h}z^j\) is essential at the two internal resonances. None of these formulas divides by \(q-1\) or \(\xi-1\), so \(s=1/4\) and \(s=1/3\) are included. The factors \(1/s\) in the formula for \(H_h\) are harmless on the stated range \(s>0\).

## Independent summation below the threshold

For \(0<s<s_c\), put

\[
x=2s,\qquad \gamma=8s^2,\qquad
\zeta=\frac{8s^2}{1+s},\qquad
\omega=\frac{8s^2}{(1+s)^2}.
\]

All relevant geometric products are below one. Interchanging the two absolutely convergent sums in \(\sum_hx^hS_h(z)\) gives (A15), including \(z=1\).

Unrolling the physical fourth-deficit recurrence gives

\[
\frac{K_h}{2^h}
=2+4s\sum_{j<h}(2s)^j[2+6sS_j(4s)]
+6s^2\sum_{j<h}(8s^2)^j.
\]

The infinite sum has common numerator \(2+4s-10s^2+4s^3=2(1-s)(1+3s-2s^2)\), proving (A16).

For the even variance, write \(A=1-s\), \(e=A/(1+s)\) temporarily. The three normalized forcing sums separate into terms with denominators \(1-\gamma\), \(1-\zeta\), and \(1-\omega\). Their combined coefficients are

\[
\frac{2A(6s^2-s+1)}{1-2s},\qquad
-\frac{4e(4s^2-2s+1)}{1-2s},\qquad
2e^2,
\]

respectively. Replacing the latter two geometric denominators by their polynomial forms reproduces every term in (A17). Its positivity follows from the original nonnegative forcing sum, and is strict since already \(D_0=s(1-s)/(1+s)>0\).

The rational simplification in (A19) was independently checked by multiplying its three remaining denominators. With

\[
D_1=1+3s-2s^2,\quad D_2=1+s-8s^2,\quad D_3=1+2s-7s^2,
\]

the combined numerator of \(v_-/k_-\) is

\[
(6s^2-s+1)D_2D_3
-2(4s^2-2s+1)(1-8s^2)D_3
+(1-s)(1-2s)(1-8s^2)D_2.
\]

Its coefficients are exactly \(0,0,3,6,1,-50,16\), giving the displayed \(s^2\) polynomial. The three denominator factors stay strictly positive through \(s_c\): \(D_1>0\), \(D_2=(1-8s^2)+s>0\), and \(D_3=(1-8s^2)+2s+s^2>0\). At zero their values are one. Thus no extra singularity remains in the lower-side ratio.

Since \(C_h/2^h\to(1-s)/(1-2s)>0\), the two individual amplitude asymptotics (A18) have the correct factors of two and both decay as \(2^{-h}\).

## Above and at the threshold

For \(s>s_c\), the exact auxiliary formulas give

\[
D_h/r_h^2\to1-s,\quad
U_h/r_h^3\to6s/(4s-1),\quad
L_h/r_h^3\to2(1-s)/(4s-1).
\]

Substituting them into the two fourth-order recurrences produces precisely

\[
A_K=\frac{12s^2(4s+3)}{4s-1},\qquad
A_V=\frac{4(1-s)(4s^2+7s-1)}{4s-1}.
\]

After division by \(r_{h+1}^4\), the common recursion coefficient is \(2/q^2<1\). The limits in (A22) therefore have denominator \(q^2-2=16s^2-2\). The ratio formula does not require \(2s<1\), because the physical second-moment normalization cancels exactly at each finite depth.

The separate physical amplitude statements were also checked. For \(s_c<s<1/2\), \(C_h\sim c2^h\), giving (A23). At \(s=1/2\), the exact formula is \(C_h=2^h(1+h/2)\), while \(A_K=15\), \(A_V=7\), and \(q^2-2=2\). Hence \(\delta_h\sim15h^{-2}\) and \(\operatorname{Var}(m_h)\sim14h^{-2}\), as stated. For \(s>1/2\), \(C_h\sim[s/(2s-1)]q^h\), which gives positive limiting individual amplitudes in this auxiliary leaf-source family.

At \(s_c=\sqrt2/4\), \(q^2=2\), so normalized fourth-order increments converge rather than contract. Cesàro summation yields the two limits divided by \(h2^h\). Setting \(u=\sqrt2\), the reviewer obtained

\[
c=\frac{3+u}{2},\qquad
A_K/2=\frac{15+12u}{4},\qquad
A_V/2=\frac{19+4u}{4}.
\]

Dividing by the actual \(C_h^2\) gives exactly the two constants in (A25). Their ratio is

\[
1+4\frac{19+4u}{15+12u}
=\frac{32u-33}{3}.
\]

The lower-side formula has the same endpoint value: at \(s_c\), its numerator and denominator reduce to \((54-u)/128\) and \((30+27u)/128\), and their ratio equals \((19+4u)/(15+12u)\). Thus the continuity assertion retains both sides, rather than identifying a threshold value from only one asymptotic branch. The actual fourth deficit at the threshold still tends to zero, at order \(h2^{-h}\).

## Independent positivity and monotonicity certificate

The derivative below the threshold requires the polynomial identity

\[
P'D-PD'=2sQ(s),
\qquad
D=(1+3s-2s^2)(1+s-8s^2)(1+2s-7s^2).
\]

The reviewer checked this exact coefficient identity and independently converted the power coefficients of \(Q(3x/8)\) to the degree-nine Bernstein basis. If \(Q(s)=\sum_jq_js^j\), the conversion used was

\[
b_k=\sum_{j=0}^k q_j(3/8)^j
\frac{\binom{k}{j}}{\binom9j}.
\]

One rational coefficient audit, without importing the author program, reproduced all ten values in (A27), each strictly positive. This is sufficient because the Bernstein basis is nonnegative and sums to one on \([0,1]\). The interval \([0,3/8]\) contains \([0,s_c]\). Therefore \(Q(s)>0\) throughout the needed interval, and the lower-side derivative is strictly positive for \(s>0\).

For the upper side, the rational expression can be rewritten as

\[
\mathcal R(s)=-\frac13+\frac43\frac{8s-1}{s^2(4s+3)}.
\]

Differentiating this simpler form gives exactly (A28). Its numerator is positive for \(s\ge s_c\), since \(32s^2\ge4\). This proves strict decrease above the threshold. Continuity and the two derivative signs establish (A1)–(A2) on the complete range \(0<t<1\).

The consequent finite counterexample argument is logically valid: fix the exact coupling with \(t=t_c\), and then choose a sufficiently large finite depth for any proposed constant smaller than the limiting ratio. It does not assume an infinite-tree Gibbs state or assert that the threshold value is an upper bound for all finite depths.

## Arbitrary joint approach to the threshold

The compact scalar interval \([7/20,9/25]\) contains \(s_c\), with \(q>1\), \(\xi>1\), and positive gaps \(q-1,\xi-1\) bounded away from zero. In the exact auxiliary formulas, division by \(r_h^3\) or \(r_h^2\) leaves errors consisting of bounded multiples of \(q^{-h}\) and \((\xi/q)^h\). The stated \(\rho=20/27\) dominates both ratios uniformly.

The fourth-order forcing terms are polynomials of these bounded normalized moments. Their errors are therefore uniformly \(O(\rho^h)\). Also

\[
\gamma\rho\le\frac{648}{625}\frac{20}{27}
=\frac{96}{125}<1.
\]

Unrolling the \(K,V\) recurrences after division by \(2^h\) makes the accumulated error a convergent series bounded independently of both depth and coupling. This proves both \(O(1)\) statements in (A30), including the fixed initial contribution to \(K\).

For any sequence \(s_h\to s_c\), \(\gamma_h\to1\). Given any fixed positive integer \(m\), the first \(m\) terms of \(S_h(\gamma_h)\) are present for large \(h\) and their sum tends to \(m\). Thus the whole sum tends to infinity, whether the parameters approach from below, above, or alternate sides. Since \(A_K,A_V\) are continuous and positive near \(s_c\), division in (A30) gives (A3). No exchange of a fixed-parameter limit with a parameter limit is used. This closes the claimed finite-depth divergence scenario within the stated family.

## General branching at its moment threshold

The recurrences in (A31) agree with the separately reviewed independent-branch expansion. At \(s=b^{-3/2}\), \(r_h^4=b^h\), while the normalized auxiliary recurrences remain strict contractions. Their fixed points give (A32). Cesàro summation then yields \(K_h/(hb^h)\to N_K/b\) and \(V_h/(hb^h)\to N_V/b\). The physical second-moment factor tends to \((1-s)/(1-bs)>0\), so both original amplitudes are of order \(hb^{-h}\).

The reviewer independently substituted \(b=y^2\), \(s=y^{-3}\). The factorization

\[
y^3-2y+1=(y-1)(y^2+y-1)
\]

gives \(d_*=A/(y^3B)\), and the other two auxiliary constants reduce as displayed. The fourth-order forcing factors become

\[
N_K=\frac{2(y^2-1)AC}{y^4},\qquad
N_V=\frac{2(y^2-1)A}{y^4B^2}
[A+2(y+1)^2B].
\]

This proves the exact ratio (A4). For example \(b=4\), \(y=2\), gives \(A=7,B=5,C=11\), and the ratio is \(663/275\).

For \(y>1\), both \(B,C\) are positive and strictly increasing. In the manuscript's decomposition, \(A/B=1+2/B\) is decreasing, and direct differentiation gives

\[
\frac{d}{dy}\frac{(y+1)^2}{B}
=-\frac{(y+1)(y+3)}{B^2}<0.
\]

Each positive summand of \(N_V/N_K\) therefore decreases strictly. Its expansion is \(2/y^2+O(y^{-3})\), yielding \(1+8/b+O(b^{-3/2})\) for the full ratio. Thus the branching comparison and limit to one are correct. They apply at the analogous threshold for each fixed branching number, not to an optimization over every tree geometry and source.

## Verification decision and research boundary

The dedicated check program was read in full. Its rational-function comparison uses exact polynomial cross multiplication, and its \(\mathbb Q(\sqrt2)\) arithmetic correctly implements the critical substitutions. Its finite closed-form checks include both internal resonances. The check and output SHA-256 values are respectively `dc15e4ef9cf42cef2df5e8fadb10139204020914746580a66ad91fa031ee0307` and `bf7d7dadbbcb4709db8e5046634ae0595620f254535390685560d45c4130aaa4`.

The author program was not rerun. Independent analytic reconstruction covered the infinite sums, physical normalization, radical constants, uniform limit argument, and branching monotonicity. A single additional exact coefficient calculation verified the displayed derivative and Bernstein certificate through an independent basis conversion. No new numerical scan or large-depth fit was used.

The results concern finite free regular trees with boundary leaf sources. Their moment threshold is unrelated to a claimed thermodynamic or conformal threshold of the original full cubic model. Bounded degree is insufficient for a unit-edge cubic embedding of arbitrarily deep regular trees, as the manuscript explicitly explains. The supremum in (A2) is over fixed-parameter long-tree limits, while (A3) is a separate proved joint-limit statement. Neither asserts a universal upper comparison constant.

The original critical three-dimensional non-Gaussian conformal-limit problem remains unresolved. This appendix supplies a sharper actual-model calibration and removes two particular divergence mechanisms; it does not supply the required positive macroscopic fourth deficit or a lattice-specific variance comparison.
