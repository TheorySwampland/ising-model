# Independent review: the original two-current physical-union budget

Reviewer: `survey_334_335`, delegated separately from the budget manuscript author. Date: 2026-10-08 UTC. The reviewer prepared this report in scratch and did not edit the author manuscript or any repository file. Repository input checkpoint: `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`.

## Exact manuscript binding and final review status

This completed review is bound to the following frozen author payload, not merely to an earlier title or equation list:

| Field | Reviewed value |
|---|---|
| Manuscript | [P17: NS residual covariance budget](ns-residual-covariance-budget.md) |
| Repository publication path | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-residual-covariance-budget.md` |
| SHA-256 | `883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f` |
| UTF-8 bytes | 26,758 |
| LF count | 396 |
| Git blob SHA-1 | `adfb1e4d70d243e92cd681927f6a383081fc2add` |
| Final mathematical read scope | Entire frozen manuscript, §§1–10 and RC1–RC22, including RC15a/b and RC20a |
| Verdict | **Pass, with the manuscript's stated finite-model assumptions and explicit inherited localization premise** |

The digest, byte count and LF count were independently computed from the scratch author file. The copy already placed at the repository publication path was also read and hashed; its bytes match this same author digest. The reviewer reread the entire final manuscript, rather than assuming that its core proof was unchanged. Section 9 below records the final additions and the bounded attribution check. This binding does not extend to future author bytes without a new review addendum.

## Verdict

The proposed exact identity is correct for every finite free zero-field Ising pair ferromagnet with finite nonnegative couplings and one fixed nonzero nonnegative source. Write `Q` for the source-averaged **sourced-plus-vacuum** component law, and `P` for the original source-averaged **two sourced currents** law. These laws must retain different names. If `K` is the complete marked component under `Q`, while `Kphys` is the union of all marked complete positive-support components under `P`, then

\[
 \boxed{\quad
 E_P\left[1-\frac{V_w(G\setminus K_{\rm phys})}{V_w(G)}\right]
 =2\delta_w-E_Q\left[\left(1-\frac{V_w(G\setminus K)}{V_w(G)}\right)^2\right].
 \quad}                                                     \tag{R1}
\]

In particular its right side lies between `delta` and `2 delta - delta^2`. Equivalently,

\[
 E_P\frac{V_w(G\setminus K_{\rm phys})}{V_w(G)}
 =E_Q\left[\left(\frac{V_w(G\setminus K)}{V_w(G)}\right)^2\right]. \tag{R2}
\]

For the actual original-law synchronous NS stopping graph `H=G\F`, every queried edge touches `Kphys`. Therefore

\[
 \boxed{\quad
 E_P\left[1-\frac{V_w(H)}{V_w(G)}\right]
 \le 2\delta_w-E_Q\ell_K^2
 \le 2\delta_w-\delta_w^2.
 \quad}                                                     \tag{R3}
\]

This is an actual original source-law residual covariance budget. It uses neither collision conditioning nor an added independent vacuum current in the original experiment. It is stronger than the provisional `5 delta` and `3 delta` bounds. The exact cancellation makes both the sixth-cumulant sign and the annealed fourth-defect contraction unnecessary premises of R1–R3.

The result does **not** establish a positive mean prediction from the actual random NS ports. Section 7 gives a complete original-source-law dimer family in which the residual graph preserves the bulk variance and two fixed bulk profiles keep positive correlation and positive nonlinear prediction, whereas every NS port prediction average tends to zero.

## 1. Sources and actual read scope

The following entire mathematical files were read, rather than inferring their content from an entry point or a historical review:

| Input at checkpoint `82493f8…` | Actual use | Git blob |
|---|---|---|
| `research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md` (286 LF, 15,895 bytes) | Intrinsic activities (3), component decomposition (4)–(6), complete exact exchange proof (7)–(10), accepted packing (18)–(21) | `be85bd3cfddb178eba4159f32a548f4b1445fdb7` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md` (278 LF, 18,375 bytes) | Definitions of the accepted law and original normalizer; independent check of the older sixth-order and packing formulas | `1f86ff555e55b3428ede262d2fde9a10c2028ce3` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deletion-variance-clock.md` (301 LF, 18,522 bytes) | Current adopted scope of the genuine annealed contraction; verified that the earlier deterministic cumulant monotonicity is not a premise | `b9e66583e6289859428f7bdceb3f924339802ef0` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md` (266 LF, 29,286 bytes) | Full NS construction, especially NS3, NS4–NS8 and the fixed-source passage in §6 | `752eb35dc455cb9465d91a05a6bc9d17e31bbd73` |

The scalar source switching identities and elementary GKS covariance monotonicity used in these notes were reconstructed in the finite argument below. This review does not claim a fresh complete primary-paper audit of NS's inherited infinite-current localization. Its use in §6 remains explicitly conditional on the localization premise recorded and adopted by NS. A truncated attempted read of `review-deletion-variance-clock.md` is not counted as a full proof reading or independent evidence.

## 2. Laws, source labels and raw normalizers

Let `G=(mathcal V,E)` be finite, with finite couplings `J_e >= 0`, and let `w >= 0` be nonzero. All induced graphs retain the original couplings and the original surviving source coefficients. Define

\[
 \omega_G(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
 Z_G(A)=\sum_{\partial n=A}\omega_G(n),\quad
 Z_G=Z_G(\varnothing),\quad W_G=Z_G^2.
\]

These are factorial-current partitions, **not** NS's high-temperature parity partitions. Set

\[
 V=E_G M_w^2,\quad D=3V^2-E_G M_w^4,\quad
 \delta=D/(2V^2).
\]

The original law `P` draws independent ordered source pairs `(a,b)` and `(c,d)` with probabilities `w_a w_b G_G(a,b)/V` and `w_c w_d G_G(c,d)/V`, followed by two independent sourced currents with boundaries `a triangle b` and `c triangle d`. Cancelling the sourced partition factors against the endpoint correlations gives the raw joint mass

\[
 \frac{w_aw_bw_cw_d}{V^2 W_G}\,
 \omega_G(n_1)\omega_G(n_2)
 \mathbf1_{\partial n_1=a\triangle b,\ \partial n_2=c\triangle d}. \tag{R4}
\]

Zero-correlation pairs have no sampling mass and need no conditional current law. Equivalently their raw sum in R4 is zero. The labels are ordered and remain physical marks even when two equal labels cancel in a parity boundary.

Each pair lies in a single complete positive-support component of the union: for distinct endpoints this is forced already by its own sourced current; for repeated endpoints it is the retained marked vertex. Therefore the complete marked union consists either of one component containing all four occurrences, the event `E4`, or of exactly two distinct components `K1,K2`, labelled by the first and second source pair. All unmarked components remain in the exterior.

Finite four-point switching, including repeated labels, says

\[
 D=\frac{2}{W_G}\sum_{a,b,c,d}w_aw_bw_cw_d
 \sum_{\partial n_1=a\triangle b,\ \partial n_2=c\triangle d}
 \omega_G(n_1)\omega_G(n_2)\mathbf1_{E_4}.
\]

Thus `P(E4)=delta`. For example, four identical labels give the contribution `-U4(a,a,a,a)=2`; pairs `a=a` and `c=c` at different sites give `-U4(a,a,c,c)=2G_G(a,c)^2`. Neither repeated-source branch may be discarded.

For comparison, `Q=Q_{w,G}` draws only one source pair followed by a sourced current **and an independent vacuum current**, then retains their full marked union component `K`. This additional vacuum belongs to the auxiliary law `Q`; it has not been silently inserted in `P`.

## 3. Exact original two-component law

Let `B2(S)` denote the intrinsic sum of connected sourced-plus-vacuum currents on the full induced graph `G[S]`, source-summed over the ordered marks with weights `w_a w_b`. Let `B4(S)` denote the analogous connected two-sourced-current activity with four ordered physical marks and weights `w_a w_b w_c w_d`. Include a marked singleton. The definitions agree with peer annealed (3).

The boundary of a complete support component has zero counts in **both** currents. Hence the factorization has no missing cross-edge weight and no boundary interaction:

\[
 Q(K)=\frac{B_2(K)W_{G\setminus K}}{V W_G},\qquad
 \sum_{K\ne\varnothing}B_2(K)W_{G\setminus K}=V W_G.             \tag{R5}
\]

Now restrict R4 to `E4^c` and its two marked complete components `(K1,K2)`. Inside `K1`, the current boundaries are the first pair and empty; inside `K2`, they are empty and the second pair. Swapping the two color restrictions **inside K2 only** is a weight-preserving bijection to the definition of `B2(K2)`. The exterior contributes the unrestricted double vacuum `W_R`, where `R=G\(K1 union K2)`. Consequently

\[
 P(K_1,K_2,E_4^c)
 =\frac{B_2(K_1)B_2(K_2)W_R}{V^2W_G}
 =:\nu_2(K_1,K_2).                                           \tag{R6}
\]

There is no factor `2` or `2!`: the ordered source pairs already label the two components. This is exactly the accepted packing subprobability. It is not the product of two independent full-domain `Q` laws; its exterior partition and the acceptance factor matter.

Equivalently, first draw `K~Q`, let `A=G\K`, accept with mass `V_w(A)/V`, then draw `Q_{w,A}` and delete its component. At `V_w(A)=0` this mass is zero; no division by zero is required. It follows that

\[
 \nu_2(1)=E_Q\frac{V_w(G\setminus K)}V=1-\delta,
 \qquad E_Q\ell_K=\delta,
 \quad\ell_K=1-\frac{V_w(G\setminus K)}V.                     \tag{R7}
\]

Applying this same finite identity on an actual remainder `A` gives the genuine one-step mean loss `D_w(A)/(2V_w(A))` in unnormalized variance. No changing denominator is replaced by the original `V` at that step.

Put

\[
 s_2=E_Q\ell_K^2,\qquad
 e_1=E_Q\frac{D_w(G\setminus K)}{2V^2}.
\]

For `A=G\K`, write `x=V_w(A)/V=1-ell_K`. The expected total loss of the accepted second deletion, multiplied by its acceptance factor, is

\[
 x\,E_{Q_{w,A}}\left[1-\frac{V_w(A\setminus K_2)}V\right]
 =x\ell_K+\frac{D_w(A)}{2V^2}.
\]

At extinction both sides are zero: `x=0`, `ell_K=1`, and `D_w(A)=0`. Therefore the **unnormalized original nonmeeting loss** is exactly

\[
 L_2:=E_P\left[\mathbf1_{E_4^c}
      \left(1-\frac{V_w(R)}V\right)\right]
 =\delta-s_2+e_1.                                            \tag{R8}
\]

In particular no factor `1/(1-delta)` enters this expression.

## 4. Exact meeting loss and cancellation

The analogous factorization on `E4` gives its complete marked component law

\[
 P(K_{\rm phys}=S,E_4)
 =\frac{B_4(S)W_{G\setminus S}}{V^2W_G}.
                                                                    \tag{R9}
\]

Its total mass is `delta`. If `D>0`, it equals `delta R_w(S)` with `R_w` as in peer annealed (9). A normalized quartic law is convenient notation but not needed in the following unnormalized calculation.

The complete exact exchange follows by substituting the quartic component representation on `G\K` into R5:

\[
 \begin{aligned}
 E_QD_w(G\setminus K)
 &=\frac{2}{VW_G}\sum_{K\cap S=\varnothing}
          B_2(K)B_4(S)W_{G\setminus(K\cup S)}\\
 &=\frac{2}{VW_G}\sum_{S\ne\varnothing}
          B_4(S)V_w(G\setminus S)W_{G\setminus S}.
 \end{aligned}                                                  \tag{R10}
\]

The inner `K` sum is R5 on the actual remainder. This includes empty remainders and extinct sources. All set sums are finite and all current series nonnegative; thus the exchange is justified without a limiting cancellation of signed quantities. This is precisely peer annealed Theorem 1's equality, rather than merely its contraction inequality.

Combining R9 and R10 gives

\[
 \begin{aligned}
 E_P\left[\mathbf1_{E_4}
     \left(1-\frac{V_w(G\setminus K_{\rm phys})}V\right)\right]
 &=\delta-\frac{E_QD_w(G\setminus K)}{2V^2}\\
 &=\delta-e_1.                                                  \tag{R11}
 \end{aligned}
\]

Adding R8 and R11 proves R1. The two terms `e1` cancel exactly. GKS gives `0<=ell_K<=1`; R7 and Jensen give

\[
 \delta^2\le s_2\le\delta,
 \qquad \delta\le 2\delta-s_2\le2\delta-\delta^2\le1.
\]

The contraction `e1<=delta` is itself already implied by the nonnegative meeting loss R11, but is unnecessary as a separate imported assumption. The `kappa6>=0` argument in the older replica note is also unnecessary. Neither deterministic-domain fourth-defect monotonicity nor a sign for arbitrary sixth-cumulant tensors has been used.

## 5. Actual NS edge deletion versus physical vertex deletion

NS queries both current parities on one common edge at every step. Its exposed positive graph consists of queried edges odd in at least one color. Every exposed positive component contains a physical source mark: a newly queried origin either lies in a previously marked positive component or carries a nonzero initial physical source bit. An odd newly queried edge attaches to that origin. A query with two zero values does not create a new positive component, but its origin remains in the marked component. At termination the parity boundary constraints put each pair's physical occurrences together, including repeated pairs retained as singleton marks.

Thus NS8 is a pathwise statement about **every** queried edge, including queried double-zero edges:

\[
 F\subseteq\{e:e\cap A_{\rm exposed}\ne\varnothing\},\qquad
 A_{\rm exposed}\subseteq K_{\rm phys}.
\]

It follows that every original edge with both endpoints outside `Kphys` is retained by `H=G\F`, with its original coupling. Consequently

\[
 H[\mathcal V\setminus K_{\rm phys}]=G[\mathcal V\setminus K_{\rm phys}].
\]

All vertices remain in `H`, whereas `G\Kphys` is a vertex deletion and its source is restricted. These are different operations. The needed comparison has the following justified direction. First discard the nonnegative source coefficients in `Kphys` from the `H` variance; all covariances are nonnegative, so this decreases it. Then remove the remaining external edges incident to `Kphys`; ordinary GKS decreases the correlations between surviving vertices. Hence, pathwise,

\[
 V_w(G\setminus K_{\rm phys})\le V_w(H)\le V_w(G).
\]

Averaging and applying R1 proves R3. Neither the two NS exposed cores nor the padded ports need equal a native single-current odd component. Queried padding changes the conditional port sets but does not change `F` or this variance budget; adding it to the record leaves the expectation unchanged.

The same argument works for any random edge deletion whose deleted edges all touch `Kphys`. No stopping-time property is needed for this comparison itself. The stopping property is needed for NS's separate exact conditional double-vacuum interpretation.

### 5.1 Review of the manuscript's bulk normalization and positive-cone capture

The complete interim scratch manuscript `ns-residual-covariance-budget.md`, RC1–RC20, was read after the independent reconstruction above, and the full frozen final RC1–RC22 payload specified at the top was subsequently reread. Its RC13 deterministic-envelope inequality is correct: entrywise nonnegativity of `G_G-G_H` gives

\[
 |f^{\mathsf T}(G_G-G_H)g|
 \le c_fc_g\,w^{\mathsf T}(G_G-G_H)w
 \quad\text{when }|f|\le c_fw,\ |g|\le c_gw.
\]

No positive semidefinite claim for the deterministic difference is needed. RC14's **relative original-source normalization** is necessary before using Markov in RC15; a positive correlation coefficient alone does not supply it.

For the actual Gaussian source this normalization follows from the full block estimates already written as GP31–GP33, conditional on their stated regular-scale premise. Let `W(u)=exp(-|u|^2/2)`, let `w_L(x)=W(x/L)`, and define

\[
 p_W=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}W(u)<\infty.
\]

At a regular outer radius `R=KL`, use integer `L` and partition into translated `L`-blocks. Positivity of the spin correlations bounds each block's weighted `L2` norm by its coefficient supremum times `s_L`, the norm of the unweighted block sum. The `L2` triangle inequality, including the convergent Gaussian tail, gives

\[
 V_{w_L}\le p_W^2s_L^2\le p_W^2L^3\chi_R.                    \tag{B1}
\]

GP32 gives, for fixed nonzero compact nonnegative profiles,

\[
 C_G(f_{i,L},f_{j,L})
 \ge a_*K^{-3}a_i a_j L^3\chi_R
 \ge\frac{a_*K^{-3}a_i a_j}{p_W^2}V_{w_L}.                    \tag{B2}
\]

Here `a_i=(1/2) integral f_i>0`, and `K` is the same fixed integer used in GP32. Moreover `c_i=sup_u f_i(u)/W(u)<infinity`, because `f_i` has compact support and `W` is strictly positive there. Therefore `0<=f_{i,L}<=c_iw_L` and `V_G(f_{i,L})<=c_i^2 V_{w_L}`. Thus RC14 holds with `c_* = a_*K^{-3}a_i a_j/p_W^2`, `C_f=c_i^2`, and `C_g=c_j^2`. The source scale is **L**, while `R=KL` is the regular correlation radius. This calculation must not mix the two normalizers.

This is an algebraic verification of the application of GP31–GP33, not a new primary-source audit of their regular-scale theorem. It applies on exactly the same unbounded scale set. A vanishing-defect subsequence selected independently elsewhere need not meet this regular set infinitely often.

RC16–RC17's additional positive-cone capture inequality is also correct. Let `Y_A` be the metric projection of `M_f` onto the closed cone of nonnegative linear spin sums on `A`, and define `Y_B` analogously for `M_g`. The cone is closed because the finite Gram matrix is positive definite and its coefficient map is injective. At a nonzero projection, variation along its own positive multiples gives `<M_f-Y_A,Y_A>=0`; at zero the same equality is automatic. Therefore `||Y_A||<=||M_f||`, and likewise for `B`. Writing

\[
 \langle M_f,M_g\rangle-\langle Y_A,Y_B\rangle
 =\langle M_f-Y_A,M_g\rangle+\langle Y_A,M_g-Y_B\rangle
\]

and applying Cauchy–Schwarz proves

\[
 r_+(H;A,B)\ge
 \left(\operatorname{Corr}_H(M_f,M_g)
       -\sqrt{d_A^+(f)}-\sqrt{d_B^+(g)}\right)_+^2.             \tag{B3}
\]

If the positive part is nonzero, both projections are nonzero legal port vectors. Dividing by their variances only strengthens the lower bound, since their norms do not exceed the original norms. If either projection is zero, the preceding Cauchy estimate makes the positive part zero. There is no assumption that an inverse Gram matrix produces nonnegative coefficients. The unresolved capture errors `d_A^+(f),d_B^+(g)` remain in full; R3 or B1 does not bound them.

## 6. Finite source and full Gaussian source passage

The finite theorem already gives a valid fixed-critical-box estimate, with each box's own original `V` and `delta`. For a fixed finite source, the right side converges through its second and fourth spin moments under free outer exhaustion. This alone yields the finite-box limsup inequality with `2delta-delta^2` and requires no new infinite random-domain construction.

To identify R3 with the actual infinite NS record law, use exactly NS §6's adopted fixed-source localization: complete marked original-current records are finite almost surely and converge in total variation, retaining the two individual parity fields and zero crossing counts. NS8 makes the stopping record a finite function of those records. For each fixed finite record, the free graph with its fixed finite deleted edge set has convergent finite-source correlations. The normalized loss is bounded by one, so finite-family truncation of the countable record set passes its expectation. This is the same bounded-record mechanism as NS's hitting-kernel passage. The exact R1 or R2 can also pass if the corresponding auxiliary `Q` marked record is included in the same adopted localization; R3 with `2delta-delta^2` does not need that additional right-hand random-law identification.

For the full Gaussian source at a **fixed** real scale `R`, `w_R` is summable. Let `w^(L)` truncate it, and let `m=sum_x w_R(x)` and `r_L=sum_x(w_R-w^(L))(x)`. Uniformly over every edge or vertex deletion,

\[
 |V_{w_R}(D)-V_{w^{(L)}}(D)|
 \le m^2-(m-r_L)^2\le2mr_L\longrightarrow0.
\]

This deterministic bound handles the fact that the loss functional itself changes when the source is cut off; endpoint-law total variation alone would not suffice. The original pair-pair laws converge in total variation by NS22, their original variances converge to a positive limit, and the normalized loss functionals converge uniformly. Thus R3 passes to the complete Gaussian source at this fixed `R`. Only afterward may the source scale vary. No uniform localization estimate in a growing source diameter is introduced.

## 7. A genuine original-law dimer negative control

Take `N` disconnected identical ferromagnetic dimers, vertices `L_i,R_i`, and `t=tanh J` in `(0,1)`. Put `w=1` on all `2N` vertices. This is a finite ferromagnet stress family, not the prescribed critical cubic lattice.

For one dimer, `V=2(1+t)` and `D=4(1+t)(1+3t)`. Independent components add fourth cumulants. Hence

\[
 V=2N(1+t),\qquad
 \delta=\frac{1+3t}{2N(1+t)}\longrightarrow0.                    \tag{R12}
\]

Each original ordered source pair selects its dimer uniformly. Within the selected dimer, it is repeated with probability `1/(1+t)` and distinct with probability `t/(1+t)`. The two pair choices are independent. With probability `1-1/N` they choose different dimers. All NS exposed and padded ports then belong to different connected components; every cross-port spin correlation, linear prediction, nonlinear prediction and double-vacuum hit probability is zero.

Let `q` be the number of distinct dimer edges queried by NS. A dimer edge is queried exactly when at least one of the two source pairs on it is distinct. There is no queried double-zero edge in this family. Thus `0<=q<=2`, and the actual edge-deleted residual satisfies, on **every** record,

\[
 \ell_H=\frac{qt}{N(1+t)}\le\frac{2t}{N(1+t)}\longrightarrow0.  \tag{R13}
\]

Consider the two deterministic bulk profiles `a=1_{L_1,...,L_N}` and `b=1_{R_1,...,R_N}`. On the actual residual graph,

\[
 V_a(H)=V_b(H)=N,\quad
 \operatorname{Corr}_H(M_a,M_b)=t\left(1-\frac qN\right)
 \ge t\left(1-\frac2N\right).                                \tag{R14}
\]

This remains positive as `N` grows. The full nonlinear prediction has the stronger exact formula

\[
 \frac{E_H\{E_H[M_b\mid\sigma_{L_1},\ldots,\sigma_{L_N}]^2\}}{V_b(H)}
 =t^2\left(1-\frac qN\right).                                \tag{R15}
\]

Indeed each intact dimer gives conditional mean `t sigma_L`, while a queried/deleted dimer contributes zero. The left spins remain independent, giving R15 directly. The full original bulk double-vacuum hit probability and its residual counterpart are

\[
 P_G^{00}(L\leftrightarrow R)=1-(1-t^2)^N,\qquad
 P_H^{00}(L\leftrightarrow R)=1-(1-t^2)^{N-q}.                 \tag{R16}
\]

Both tend to one, the latter uniformly over NS records. Each vacuum current on one dimer has even edge count; the union edge is positive with probability `1-sech^2 J=t^2`. Independence over dimers proves R16.

For a particularly precise port diagnostic, let `eta=1` on an already joined NS record and otherwise take the maximum normalized nonlinear prediction of a nonnegative block on one port set from the opposite port set. Equivalently in this family one may use the maximal squared positive block correlation. When the two pairs choose different dimers, `eta=0`. When they choose the same dimer, either at least one pair is distinct and the cores are already joined, or both pairs are repeated. In the latter case the repeated roots agree with probability `1/2`, giving `eta=1`, and are opposite vertices with probability `1/2`, giving `eta=t^2`. Consequently

\[
 E\eta
 =\frac1N\left[1-\frac1{(1+t)^2}
       +\frac{1+t^2}{2(1+t)^2}\right]
 =\frac{1+3t}{2N(1+t)}=\delta\longrightarrow0.                \tag{R17}
\]

Thus the desired failure boundary holds under the **actual complete original source law**, not on a hand-picked rare record or an arbitrary substitute geometry. It shows that residual bulk variance preservation, positive fixed-bulk correlation, positive fixed-bulk nonlinear prediction and even near-certain fixed-bulk vacuum hitting do not by themselves force positive energy from the actual source-generated ports.

Two further exact scalar checks are available. The number of queried edges obeys

\[
 E q=\frac{2t}{1+t}-\frac{t^2}{N(1+t)^2},\qquad
 E\ell_H=\frac{2t^2}{N(1+t)^2}-\frac{t^3}{N^2(1+t)^3}.
\]

Under the auxiliary `Q`, the selected marked component is the whole dimer with probability `t` and a singleton with probability `1-t`. Its two possible original normalized losses are `1/N` and `(1+2t)/(2N(1+t))`. Therefore

\[
 s_2=\frac{1+7t+8t^2}{4N^2(1+t)^2},\qquad
 s_2-\delta^2=\frac{t(1-t)}{4N^2(1+t)^2}.
\]

R1 predicts the physical-union mean loss `2delta-s2`. These formulas include the independent-spin limit `t=0` and the strongly locked dimer limit `t` tending to one, without changing which law is used.

## 8. Remaining research obligation

The new upper budget removes one genuine uncertainty: a hypothetical small-defect branch cannot cause a macroscopic loss of the original source variance merely through the actual synchronous stopping edge deletions. It allows deterministic envelope observables to retain their original bulk covariance up to the displayed mean error.

The missing estimate still concerns the **same record's source-generated ports**. Even an adaptive profile dominated by a deterministic envelope has a controlled absolute deletion error only at that envelope's variance scale; its own variance and its original cross-port prediction may be arbitrarily small. One must prove a quantitative capture or geometry statement for the prescribed critical cubic source that couples the available ports to the retained bulk covariance. The dimer family demonstrates that such a statement cannot be a consequence of finite ferromagnetic structure and source averaging alone.

The ordinary-fold positive `Gamma`, positive native lower energy, fixed pure-power normalization, full-sequence uniqueness and full conformal covariance remain separate unproved obligations. Neither R1 nor R3 closes them. This review verifies the finite algebra and the stated NS comparison; it does not label an unperformed finite-current regression or an inherited historical review as fresh certification.

## 9. Final frozen-manuscript addendum

The final author bytes are exactly those bound at the top. The RC5 quartic sum now states its domain explicitly as `empty != S subseteq U`; this agrees with its intrinsic component definition. The original finite branch calculation and the NS incidence proof remain correct under the final wording.

### New normalization, dimer and cutoff statements

RC15a/b agrees with the independent calculation B1–B2 above. The new text consistently uses Gaussian source scale `L` and regular correlation radius `R=KL`; it verifies both the covariance lower bound relative to the original `V_{w_L}` and the deterministic source envelopes `c_i,c_j`. The restriction to the same regular scale set is explicit. No unproved intersection with an arbitrary vanishing-defect subsequence is used.

RC20a agrees with the independently reconstructed dimer formulas R15–R16. It refers to the actual residual graph `H`, not just the undeleted graph. A queried dimer edge separates its two spins, so its prediction vanishes; each intact dimer contributes `t^2` to the normalized bulk prediction numerator. Independence of the intact dimers gives exactly `1-(1-t^2)^(N-m)` for residual bulk hitting. The interpretation as a finite disconnected-graph failure boundary is properly restricted.

RC21's finite-box limsup claim follows from the finite theorem and convergence of the original second and fourth spin moments alone. Its stronger identification with an actual infinite NS record expectation is kept separate and explicitly uses the adopted localization premise. Thus the manuscript does not quietly promote a limsup statement to an infinite random-domain law.

RC22's additional normalized-loss constant was checked directly. Write `A=V_w(D)`, `B=V_{w^(M)}(D)`, `V=V_w`, and `U=V_{w^(M)}>0`. Then

\[
 \left|\frac AV-\frac BU\right|
 \le\frac{|A-B|}{V}+\frac B U\frac{|V-U|}{V}
 \le\frac{4m r_M}{V},
\]

because `B/U<=1` and both unnormalized differences are at most `2m r_M`. This bound is uniform over every edge or vertex deletion, including the actual random NS `H`; no record-dependent denominator lower bound is needed. The one-pair and two-pair total-variation formulas are correct because cutoff is exactly conditioning the original ordered marks to lie in the source box. The conditional current and record kernels do not depend on the source coefficients. The explicit functional bound, these record-law bounds, and `|x^2-y^2|<=2|x-y|` on `[0,1]` therefore justify all stated fixed-scale cutoff passages, including the optional `s2` term.

### Bounded prior-art attribution

The final §9 correctly attributes the complete `B2/B4` activities, accepted packing, source-transfer formulas and exact quartic exchange to the existing notes. It explicitly declines a historical-priority claim and does not identify equal-looking bounds from different laws. That is the appropriate scope of its bounded search.

For this final attribution check, the reviewer independently read the following additional fixed-checkpoint scopes. These are the reviewer's actual scopes, distinct from the author's broader reading inventory:

| Additional source | Scope independently read by this reviewer | Verified attribution boundary |
|---|---|---|
| Own `work/physical-iic-deficit-interface.md` | Entire file, PI1–PI27 and all proofs | PI12–PI17 transfers original physical nonmeeting to one augmented complement and gives `E_Q ell=delta`. It does not license adding a vacuum to an arbitrary physical event. |
| Peer `research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md` | Entire file, (1)–(17), including (8a) and (15a) | Its (10) has the law `Z(K)Q(dK)`, with `E_Q Z=1`, and the site-weighted square remainder. This differs from RC2's full physical pair-pair union and `E_Q ell^2`. Its `2delta-delta^2` bound is therefore credited without changing its law. |
| Own `work/source-averaged-current-transfer.md` | §§1–2, including all proofs of (1)–(10) | Complete intrinsic component factorization and the ordered nonmeeting mass formula are already present. The summation is over ordered disjoint components without dividing by two. |
| Own `work/sequential-source-packing.md` | §§1–4, including all proofs of (1)–(17) | The accepted `nu2` law and its exact loss integrand are inherited. Its older weaker upper bound is not a premise of RC2. |
| Peer 3.3.2 `work/native-prediction-hit-kernel.md` | §4, complete NP11–NP16 proof | The `theta_na` bound uses one native odd-component record and an independent full-domain augmented component. It is not a physical marked-union deletion identity. |
| Peer `research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md` | Entire finite proof through (10), before the total-variation and critical-passage section | The inside-record density, retained even crossing factors and Cauchy inequality give the native/augmented `2delta-delta^2` bound under its stated law. |

The entire own `two-source-deletion-stability.md` and peer `annealed-defect-deletion.md` had already been read during the preceding review; their entries in the author's attribution table agree with those proofs. This check does not assert that the author's bounded search exhausts the repository or the literature, or independently certify every historical reading claim. No such exhaustive or priority claim is needed for the accepted finite argument.

### Execution evidence and its limits

The root reported an actual `uv run --offline python` execution of the portable checker in the own unit. The reviewer inspected the resulting JSON and independently hashed the checker and report at the publication paths:

| Artifact | SHA-256 | Bytes / LF |
|---|---|---|
| `checks/check_ns_residual_covariance_budget.py` | `f3a4697b941cc04c551ed2db258d9ec7b678091b99dbda70bbf70b5b5d209b47` | 10,544 / 251 |
| `checks/ns-residual-covariance-budget-exact.json` | `804c8dfb318c26aba15987d4e8e032aac92ea6165bcf3d03977cd27f3c72c3fd` | 3,826 / 124 |

The report records three exact graph fixtures and three exact dimer checks, all passing. Its four-cycle fixture includes a hidden zero-source vertex, 931 fine parity/support records, 171 empty-query records and 272 queried double-zero incidences. The recorded checks include the full nonmeeting component law, the meeting retained variance, RC2–RC3, actual NS query incidence and the pathwise variance ordering. The dimer checks at `t=3/5`, `N=1,2,7` give each port-statistic mean equal to `delta`.

This reviewer did not execute that checker or perform a new full code audit; those tasks remain distinct from the root's reported run and the author's implementation. Reading its output is supplementary normalization evidence. The all-finite-graph conclusion is based on the complete mathematical reconstruction above. The final verdict for the bound author payload remains **pass**, with no mathematical change requested by this review. The review is frozen after this addendum.
