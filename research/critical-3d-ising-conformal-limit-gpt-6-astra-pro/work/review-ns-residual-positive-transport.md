# Independent review of P20 residual positive transport, RG1–RG14

2026-10-08 UTC. Reviewer: `p20_peer_delta`. Unit: Ising 3.3.1. Scratch-only independent report; no manuscript, repository unit, remote object, or forum was modified by this reviewer.

## 1. Author-payload binding, independence, and verdict

The final fully reviewed author manuscript is `/workspace/scratch/a42a54005e51/p20-residual-geometry.md`, author `p20_residual_geometry`:

| Identity | Value |
| --- | --- |
| Bytes | 10,195 |
| LF | 184 |
| SHA-256 | `86f2d4b598495966f53b55d72d7ec5dda6f1efc34bfd24d5986d993b968b0866` |
| Git blob | `18dcc254760a85db5335af57aa354270f71bbacb` |

The initial complete proof reading was at SHA-256 `457b620e4c717514457a279bf55fa8da410a1e7380f64a84fe4aef1b75d5128b`, blob `bb574530af4b8ec4dcb0ae4188ee61debe1bfc15`, 10,061 bytes and 184 LF. The final revision contains exactly the two wording changes described below. Reversing those two exact phrases in memory reproduced the initial SHA-256, verifying that all formulas and all other text are unchanged. Both final phrases were read in context. This report's final verdict is bound to the 10,195-byte final payload above.

This reviewer did not derive or edit the RG manuscript before receiving the review task. The preceding peer-delta survey was a separate read-only assignment. Its finite local-box observations were not used as premises for RG1–RG14. The root's disclosed parallel derivation of the surviving-path comparison is therefore not being presented as the independent review; this report supplies the separate reconstruction.

**Final verdict: PASS for RG1–RG14 under their stated finite-graph, original-law, and critical-scale scopes. No outstanding blocker.** The initial sentence introducing RG11 said “等价地保留正部”. RG11 has discarded the nonnegative `p^2 q_near` term retained in RG9 and the first inequality of RG10, so it is a consequence rather than an equivalent reformulation of that sharper statement. The final author phrase “进一步舍去非负 near 项，可得” resolves this. No displayed coefficient changed.

The final author text also attributes `t^(8r)` precisely: the two `q` weights each cost `t^(2r)`, their cross covariance costs `t^(4r)`, and squaring costs `t^(8r)`. The two variance comparisons in RG3 incur no additional power of `t`. The initial displayed inequality already had the correct exponent.

The formulas do **not** prove a positive mean of the actual NS active-pool statistic. The `O(L^-8)` estimate is an upper bound on the particular RG4 lower certificate, and is not an upper bound on `r_+`, linear prediction, or full conditional prediction. The author preserves this distinction explicitly.

## 2. Finite-graph reconstruction: RG1–RG5

Throughout this part, `H` is a finite free, zero-field ferromagnetic Ising graph, and `G_H(x,y)=<sigma_x sigma_y>_H`. The latter is both a nonnegative-entry kernel and a covariance matrix. All row measures and sources in RG1 are finite; in a finite graph this means their coefficients are finite nonnegative real numbers. No stochastic normalization of the row measures is required. The port sets `D_-` and `D_+` are disjoint.

### RG1–RG2: the two GKS chains

For any vertices `i,j,k`, including coincident vertices, the second GKS inequality and `sigma_j^2=1` give

\[
G_H(i,k)\ge G_H(i,j)G_H(j,k).
\]

Applying this twice gives both directions used in RG2:

\[
G_H(x,z)G_H(z,u)G_H(u,y)\le G_H(x,y),
\]

\[
G_H(z,u)\ge G_H(z,x)G_H(x,y)G_H(y,u).
\]

These are two applications with differently chosen endpoints. They do not assert a reverse general covariance monotonicity. They require no separator property for `D_-` or `D_+`, and no Markov property for the spin covariance inverse.

### RG3: variance and cross-covariance estimates

Expanding the first variance in RG1 gives

\[
V_H(a)=\sum_{x,x',z,z'}
 f_xf_{x'}\pi_x(z)\pi_{x'}(z')
 G_H(x,z)G_H(z,z')G_H(z',x').
\]

The first GKS chain bounds every summand by its coefficient times `G_H(x,x')`. Summing the two row measures gives exactly `V_H(f m_-)`. The plus-side variance argument is identical. This is a positive-coefficient calculation; it does not claim an operator inequality on arbitrary signed probes.

For the cross covariance,

\[
C_H(a,b)=\sum_{x,y,z,u}f_xg_y\pi_x(z)\rho_y(u)
 G_H(x,z)G_H(z,u)G_H(y,u).
\]

The second GKS chain changes the product of the three displayed covariances into the lower bound

\[
G_H(x,z)^2G_H(x,y)G_H(y,u)^2.
\]

Summing gives `C_H(f q_-,g q_+)`. This reconstructs all of RG3 without dropping a diagonal or an anchor factor.

### RG4: the actual port statistic

The inherited GP21/AB definition is

\[
r_+(H;D_-,D_+)=\sup_{a,b\ge0,;a,b\ne0}
 \frac{C_H(a,b)^2}{V_H(a)V_H(b)},
\]

with value zero when a port is empty. Whenever the numerator in RG4 is positive, both transported vectors in RG1 are nonzero. For every nonzero nonnegative vector `v`, `V_H(v)>=sum_x v_x^2>0`. Thus division is legitimate, and RG3 gives RG4 by using `a,b` as a trial pair. If the numerator is zero, the asserted lower bound is zero. If a denominator source or a port is zero, the author's zero-certificate convention applies. No division by a possibly vanishing residual source variance is needed on such records.

Since `0<=m_±<=1` implies `0<=f m_-<=f` and `0<=g m_+<=g`, RG3 also gives the stated variance nonexpansion for subprobability rows. Positivity of `G_H` is the relevant comparison.

### RG5: the surviving-path constant

Choose, before any further random sampling, one reachable anchor for each source vertex. A path of at most `r` surviving edges, each with `tanh J_e>=t` and `0<t<1`, has endpoint correlation at least `t^r`: delete all other couplings and use the product formula along a simple path, or iterate GKS and the single-edge bound. This is a comparison inside the actual `H`.

For the point-mass row measures, `m_±=1` on the relevant supports and `q_±>=t^(2r)`. Therefore

\[
C_H(fq_-,gq_+)\ge t^{4r}C_H(f,g),
\qquad
r_+(H;D_-,D_+)\ge
t^{8r}\frac{C_H(f,g)^2}{V_H(f)V_H(g)}.
\]

The exponent is **8r**, not 4r or 16r. Zero sources and `r=0` are consistent with the same conventions. No claim that this comparison is optimal for arbitrary Ising geometry is justified or made.

## 3. Original NS law and the random masks: RG6–RG8

The model imported from AB is a finite free graph with one positive finite coupling `beta`; hence

\[
t=\tanh\beta\in(0,1),\qquad p=t^2.
\]

In the actual critical application, these are the fixed constants `t=tanh(beta_c)` and **`p=tanh(beta_c)^2`**. In particular, `p` is not `tanh(2 beta_c)`, a single-color padding probability, or an FK edge parameter.

The two ordered endpoint pairs are sampled independently from `w_a w_b G(a,b)/V`, with original sourced currents. The parity record marginal has the AB1/NS density

\[
Q_w(\alpha)=\frac{w_aw_bw_cw_d}{V^2}
 t^{N(\alpha)}
 \left[\frac{\mathcal Z_0(H_\alpha)}{\mathcal Z_0(G)}\right]^2,
\qquad H_\alpha=G\setminus F_\alpha.
\]

All vertices are retained. There is no `1/delta` normalization, and no conditioning on physical collision or noncollision. The `s_2` input below belongs to a separate original single-augmented experiment, but RC proves the identity that relates it to this two-pair experiment; it is not substituted as a replacement law for `alpha`.

The AB distance `d_alpha` is the distance between exposed cores in the **original** graph, and is zero on the already joined branch. By contrast, the distance in RG6 is the distance from a bulk vertex to an active pool in the **residual** graph. Both choices are appropriate and must remain distinct. `Far={d_alpha>=3}` includes infinite distance on disconnected finite graphs. On this event AB7 gives finite, disjoint pools `D_-` and `D_+`, and padding cannot join the two exposed cores. On its complement the RG integrands are set to zero; no artificial disjoint-core representation of a joined record is needed.

The windows and integer radius are fixed before the experiment. Then `B_±^r`, `f_alpha`, and `g_alpha` are measurable functions of the permitted parity record and actual residual graph. The supports need not be deterministic. Every included point has a surviving path of length at most `r` to its matching pool, so RG5 applies record by record.

For RG8, let `Delta_alpha(x,y)=G(x,y)-G_{H_alpha}(x,y)`. Edge-deletion monotonicity gives `Delta_alpha(x,y)>=0` entrywise. Since `0<=f_alpha,g_alpha<=w`, on each individual record

\[
\begin{split}
0&\le C_G(f_\alpha,g_\alpha)-C_{H_\alpha}(f_\alpha,g_\alpha)\\
&=\sum_{x,y}f_\alpha(x)g_\alpha(y)\Delta_\alpha(x,y)\\
&\le\sum_{x,y}w_xw_y\Delta_\alpha(x,y)
=V-V_{H_\alpha}(w).
\end{split}
\]

Multiplication by the Far indicator and division by `V>0` prove RG8. This proves the validity for **record-dependent random masks directly**. It does not extend the deterministic-probe RC13 statement by an unjustified independence argument. Neither the Loewner order `G-G_H>=0` nor positive association of current support is used. Entrywise nonnegativity suffices because all probe coefficients are nonnegative.

The same comparison gives `0<=X_H<=X_G<=1` and `0<=K_r<=1`, with the original normalizer `V` throughout.

## 4. The RC and padding budgets: RG9–RG11

RC1 defines

\[
\ell_K=1-V_w(G\setminus K)/V,
\qquad s_2=E_{Q_w^{\rm aug}}\ell_K^2.
\]

The exact single-augmented switching identity is `E ell_K=delta`, and `0<=ell_K<=1`. Consequently

\[
\delta^2\le s_2\le\delta.
\]

RC2 obtains the original physical marked-union deletion loss `2 delta-s_2` by the complete `B_2/B_4` activity exchange, keeping repeated physical marks and raw source weights. Every NS queried edge touches its exposed marked union, which is contained in that physical union. Thus actual NS edge deletion loses at most the physical union's vertex-deletion loss, yielding RC4:

\[
E_{Q_w}\left[1-V_{H_\alpha}(w)/V\right]\le 2\delta-s_2.
\]

This expectation may be written over the parity marginal because the integrand does not depend on queried padding. Combining with the preceding pointwise mask inequality gives `E(X_G-X_H)<=2 delta-s_2`. This is the same full-source RC loss; no extra sparse-probe multiplier is introduced.

Write

\[
q_{\rm near}=Q_w(d_\alpha\le2),\qquad
R_\alpha=\mathbf1_{\mathrm{Far}}r_+(H_\alpha;D_-,D_+).
\]

AB4 bounds joining on near records by at least `p^2`. On far records, AB11 pays `p^2` for the active-pool-to-actual-port thinning, and GP supplies the factor `1/2` from positive block correlation to vacuum hitting. Hence the adopted AB13 is precisely

\[
\delta\ge p^2q_{\rm near}+\frac{p^2}{2}E R_\alpha.
\]

The near and far terms are on disjoint events. There is no double counting of already joined records; these are included in `q_near` through `d_alpha=0` and have actual hitting probability one.

By RG5 and `V_{H_alpha}(f_alpha),V_{H_alpha}(g_alpha)<=V`,

\[
R_\alpha\ge t^{8r}X_H(\alpha)^2.
\]

Therefore RG9 has the correct constant:

\[
\delta-p^2q_{\rm near}\ge
\frac{p^2t^{8r}}2 E X_H^2\ge0.
\]

Cauchy–Schwarz and RG8 now give

\[
K_r\le2\delta-s_2+E X_H
\le2\delta-s_2+
\frac{t^{-4r}}p\sqrt{2(\delta-p^2q_{\rm near})}.
\]

Using `s_2>=delta^2` and discarding the near subtraction gives the second inequality of RG10 exactly. Notice that its square-root denominator is `p`, while the original quadratic coefficient is `p^2/2`; no padding factor is missing.

The sharp positive-part consequence actually retains the near term:

\[
\delta-p^2q_{\rm near}\ge
\frac{p^2t^{8r}}2
(K_r-2\delta+s_2)_+^2.
\]

Discarding `p^2 q_near` gives the first displayed RG11. This is why its initial “equivalent” introductory phrase required the now verified correction even though the formula was valid.

For the coarse second RG11, if `delta<K_r/4`, then `K_r-2 delta+s_2>K_r/2`, giving

\[
\delta\ge\frac{p^2t^{8r}}8 K_r^2.
\]

If `delta>=K_r/4`, then `K_r<=1` and `p^2 t^(8r)<=1` imply the same lower bound. The equality cases and `K_r=0` cause no difficulty. Thus the coefficient `1/8` is valid; it remains conditional on the actual value of `K_r`, whose positivity has not been established.

## 5. Critical windows and the fixed scale class: RG12

The critical specialization uses the actual nearest-neighbor, zero-field, free critical Ising model on `Z^3`, with complete Gaussian `w_L(x)=exp(-|x|_2^2/(2L^2))`. The windows are understood as their lattice intersections:

\[
U_-=L[-2/5,2/5]^3,
\qquad U_+=3Le_2+U_-.
\]

For `x in U_-`, `y in U_+`, each coordinate difference contributes at most `0.8L`, with the additional `3L` in coordinate 2. Hence

\[
\|x-y\|_1\le 5.4L<8L=R.
\]

On the same unbounded regular dyadic radius set already used by GP30–GP31 and NC3,

\[
G(x-y)\ge a_*\chi_R/(8^3L^3).
\]

The exact Gaussian values on the windows satisfy `w_L>=b_±>0`. Consequently, pointwise on Far,

\[
X_G\ge
\frac{b_-b_+a_*\chi_R}{8^3L^3 V_L}
 |B_-^r||B_+^r|.
\]

RC15b gives `V_L<=p_W^2 L^3 chi_R`, where

\[
p_W=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}e^{-|u|_2^2/2}<\infty.
\]

Writing `|B_±^r|=L^3 theta_±^r` cancels all powers of `L` and proves exactly

\[
K_r\ge\frac{b_-b_+a_*}{8^3p_W^2}
 E[\mathbf1_{\mathrm{Far}}\theta_-^r\theta_+^r].
\]

The normalizer is the original full Gaussian variance, not a window variance or a conditioned source normalizer. The class of scales is fixed and common to all these estimates. Neither the original model's criticality nor a hypothetical vanishing-defect subsequence licenses an unproved intersection with a different regular-scale set.

If `delta_L->0` on this same class, RG10 proves vanishing of this joint volume-fraction mean for fixed `r`. For a deterministic choice `r_L`, the stated sufficient condition `t^(-4 r_L) sqrt(delta_L)->0` is correct. Let `lambda=|log t|`. The example

\[
r_L\le(1/(8\lambda)-\varepsilon)\log(1/\delta_L)
\]

gives `t^(-4r_L) sqrt(delta_L)<=delta_L^(4 lambda epsilon)->0`. A nonvacuous positive radius allowance requires `epsilon<1/(8 lambda)`; if larger epsilon is allowed the displayed constraint simply has no nonnegative solutions when `0<delta_L<1`. This is not a mathematical counterexample to the author's conditional statement.

## 6. Finite to infinite and Gaussian limits

The limit order in the manuscript is sufficient and must remain part of its statement.

First fix a real Gaussian scale `L`, finite windows, and a finite integer `r`; begin with a finite source cutoff and free outer boxes. For a fixed finite NS record, `F`, the exposed cores, and their active pools are finite. Membership of `B_±^r` is determined by paths of bounded length in a finite neighborhood. Whether a fixed vertex has positive residual degree is also local in the cubic graph. Therefore all geometric masks stabilize in a sufficiently large outer box for that record.

A fixed deleted edge set `F` changes the full spin law by a strictly positive bounded density proportional to

\[
\exp\left(-\sum_{e\in F}J_e\sigma_e\right).
\]

Thus the residual free spin laws converge in every finite local moment to the same fixed-deletion infinite-volume law. All entries used in `X_H` then converge. The unqueried graph is still the actual common edge-deleted graph; no effective boundary field or arbitrary exterior condition has been inserted.

The complete fixed-source marked-current record localization and total-variation passage are the NS §6/GP/RC inputs. Finite-record truncation combines this with the uniform `0<=X_H,X_G<=1` bound. This is enough for expectations and avoids any uniform moment bound on the number of core vertices. The pre-padding Far branch is determined by a finite record with a fixed integer distance criterion, so no continuity assertion at a random covariance threshold is needed.

At this same fixed `L`, remove the finite Gaussian source cutoff after the outer limit. The original two-pair law has total-variation error

\[
1-\left(V_{w_L^{(M)}}/V_{w_L}\right)^2\longrightarrow0.
\]

Once the cutoff contains the two finite windows, the local probe weights there agree with the full Gaussian weights. The remaining variance normalization converges by the deterministic `l1` tail of `w_L`; the complete second and fourth moments, and RC's bounded loss moments including `s_2`, have the inherited fixed-scale passage. Only afterward may `L`, or a deterministic `r_L`, grow. The proof does not assert growing-source localization with a uniform rate, and does not exchange that order.

## 7. Diffuse positive transport: RG13–RG14 and the exact limitation

For each source vertex,

\[
q_-(x)=\sum_z\pi_x(z)G_H(x,z)^2
\le m_-(x)\max_{z\in D_-}G_H(x,z)^2,
\]

and similarly on the plus side. This is RG13 for every finite row mass, including zero mass. Enlarging row mass cannot change the ratio `q_-/m_-` beyond the largest squared source-to-port correlation.

In the critical cubic application, suppose every relevant source-to-matching-port separation in the original sup distance is at least `cL`. NC2's actual critical MMS/infrared bound gives `G(x-z)<=C_IR/(cL)` for sufficiently large `L`. Actual edge deletion can only decrease that two-point function. Therefore

\[
q_-\le\epsilon_Lm_-,\qquad
q_+\le\epsilon_Lm_+,\qquad
\epsilon_L=(C_{\rm IR}/(cL))^2.
\]

By nonnegative entries of `G_H`,

\[
C_H(fq_-,gq_+)\le
\epsilon_L^2 C_H(fm_-,gm_+).
\]

After squaring and using covariance Cauchy–Schwarz,

\[
\frac{C_H(fq_-,gq_+)^2}{V_H(fm_-)V_H(gm_+)}
\le\epsilon_L^4=O(L^{-8}).
\]

The powers are correct: each local squared correlation is `O(L^-2)`, the cross-covariance estimate contains two such factors, and its square is `O(L^-8)`. Sources, row measures, and row masses may depend on `L` without changing this upper bound, provided the stated separation and finiteness assumptions hold; Cauchy–Schwarz controls the remaining normalized covariance by one.

This calculation upper-bounds **only the particular right side of RG4**, obtained by the two pointwise GKS comparisons. It does not upper-bound the actual transported port correlation `C_H(a,b)^2/(V_H(a)V_H(b))`, because the intervening inequalities can be very wasteful. A fortiori it does not upper-bound the supremum `r_+`, the larger `eta_lin` or `eta_pred`, or an alternative diffuse certificate that estimates actual covariance energies more efficiently. The author's explicit warning has the correct strength. There is no new thin-set no-go theorem for genuine prediction here.

The result remains useful as an obstruction to interpreting a larger number of positive anchors, or arbitrarily large row masses, as a free capacity gain inside this specific proof. The same mass appears in its variance bound. It does not refute more informative two-port energy estimates.

## 8. What remains open after these inequalities

RG10 and RG12 state a necessary geometric consequence of a hypothetical small defect. They do not establish that the two actual residual neighborhoods occupy positive joint volume at any radius for which the `t^(8r)` cost stays useful. Positive capacity of a random thin set and positive microscopic volume fraction are different properties. A small fixed-radius volume fraction may also occur when the defect is positive; there is no converse in the manuscript.

At macroscopic radius the surviving-path cost may be exponentially small. A deterministic long path or a positive-probability source-separation event therefore does not, by itself, produce a scale-independent Binder bound through RG11. The missing input remains a quantitative statement under the **same original NS record law**, controlling actual active-pool geometry together with residual covariance energy. No source-adapted confinement estimate is supplied in RG1–RG14, and the closing suggestion to investigate such estimates is a research direction rather than an adopted theorem.

No positive lower bound for `K_r`, `E_original R_alpha`, the P18 capacity/retention quantity `B_L`, or the original two-core prediction mean is proved. Original O1–O5 remain open. No Gaussianity/non-Gaussianity, unique scaling limit, Euclidean rotation invariance, or conformal covariance claim follows from this batch alone.

## 9. Exact dependency identities and actual reading scope

The file identities below were recomputed from the local bytes. The own source subtree agrees with the pre-P20 frozen inputs identified by their existing source files and reviews. The independent peer-delta audit separately pins the current remote checkpoint `abf09d168d5298ae104856db224b277600235935`; nothing from a changed peer file was silently substituted here.

All own source paths in this table are relative to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. The NS path is explicitly in peer 3.3.4. A source's earlier peer-reviewed status is not being substituted for the calculations above.

| Source | Exact SHA-256 / Git blob | Actual reading and use in this review |
| --- | --- | --- |
| `work/ns-active-boundary-padding-interface.md` | SHA `6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c`; blob `8bae8ab5597e92c8f744fd895df9dbc31930e053`; 23,498 bytes, 329 LF | Complete manuscript read. AB1–AB14 supply the original marginal law, actual graph, `p=t^2`, disjoint active pools, near/far split, and padding-paid factor. The extra capacity and legal-record sections were not promoted into new RG premises. |
| `work/ns-residual-covariance-budget.md` | SHA `883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f`; blob `adfb1e4d70d243e92cd681927f6a383081fc2add`; 26,758 bytes, 396 LF | Complete manuscript read. RC1–RC4 give the single-augmented loss moment and exact original physical-union comparison. RC13 is checked against the direct random-mask argument rather than applied outside its printed deterministic-probe formulation. RC15b and the fixed-scale passage provide the Gaussian normalization and limits. |
| `work/ns-critical-transversal-obstruction.md` | SHA `62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2`; blob `09cd00efecb5db6e897916405dae649ed963923b`; 27,787 bytes, 507 LF | Fresh bounded reading of opening/model/two-point inputs through NC6a, including all NC1–NC3 derivations. Only NC1–NC3 are mathematical premises here. No claim of a new full independent review of all P18 examples and port-capacity results. |
| `work/stopped-source-hit-comparison.md` | SHA `6078e419822822fa46c91904306c1a1053c93a7d7b32b39a6590dd7fcb1ae027`; blob `25a9658fea38390a8e0ce398306cfb6203db97d3`; 25,417 bytes, 369 LF | Complete manuscript freshly read: GP1–GP36, the HP inputs as reconstructed there, stopped covariance telescoping and tail comparison, GP19–GP22 port statistics, original NS composition, complete fixed-scale passage, and regular block-covariance derivation. The full historical HP/primary proofs are inherited as identified inputs rather than described as newly read. |
| Peer `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md` | SHA `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911`; blob `752eb35dc455cb9465d91a05a6bc9d17e31bbd73`; 29,286 bytes, 266 LF | Lines 1–205 were read in the preceding same-agent original-NS scope audit; lines 190–240 were freshly read for this review, including all of §6, NS21–NS23. This checks the fixed-source complete-record/critical-Gaussian passage and original law. The late verification footer is not a new proof input. |

The external MMS/infrared and regular-scale theorems are inherited, explicitly identified inputs through NC2/NC3 and GP30–GP31: Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition 5.1, Theorem 5.6, Definition 5.11 and Theorem 5.12, in their stated nearest-neighbor `d>2` scope. Their application and the local algebra are checked here. This review does not claim to have freshly reread the full historical spectral, reflection-positivity, regular-scale, switching, or localization proofs. In particular, NC2's safe derivation uses the stated susceptibility infrared bound and MMS, not the problematic intermediate HTML transcription lines identified in P18.

No numerical Ising test, broad enumeration, or duplicate `K_{2,3}` example was run or needed. The only computation was exact byte/hash metadata and the exact two-phrase revision check for binding this review to its payloads. Any subsequent author change requires an identified diff and a final binding update; the final PASS above refers to SHA-256 `86f2d4b598495966f53b55d72d7ec5dda6f1efc34bfd24d5986d993b968b0866` in §1.
