# An original-source clock behind plane-vacuum clearing

Date: 2026-10-07, batch 9. Status: passed the complete [independent non-author review](review-plane-clearing-bridge.md). The read checkpoint is [52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/tree/52d694c8b02206c991d8d7483f129b8eeddcbb41).

The selected-scale plane theorem concerns independent marks and two vacuum currents. This note transfers its positive variance loss to an exact **cumulative variance fraction in the genuine original-source deletion history**. The transfer retains the original source, all current multiplicities, every repeated source mark, and the original variance denominator. It gives neither a bounded deletion horizon nor a scale-uniform positive fourth deficit.

On each finite original graph, the main identity is
\[
 Q_w(K\cap B\ne\varnothing)
 =E_{\text{actual }Q_w\text{ history}}
       \sum_{j<\tau}\frac{V_j-V_{j+1}}{V_0}
                    \mathbf1_{\{K_j\cap B\ne\varnothing\}}.
 \tag{PB1}
\]
The set \(B\) is fixed before the history, or sampled independently once. The histories on the right always use the current surviving source in their genuine free remainder. They are not the vacuum query history on the left's dual experiment.

More generally a bounded component test with a finite disjoint packing budget \(k\) gives
\[
 \delta_w\ge \frac{(E_{Q_w}g(K))^2}{4k}.
 \tag{PB2}
\]
For the actual selected-scale plane marks this is of order \(\chi_R/R^3\), already accessible from the older source-star lower bound. Every mark strength gives a vanishing certificate of this particular form. The new content is the exact clock and change of measure, together with an explicit limitation on this counting conversion.

## 1. Frozen source and read boundary

The following external texts were read completely at the single checkpoint above:

| Source | Blob | Reading used here |
| --- | --- | --- |
| [Unit 2: plane-vacuum-clearing.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md) | 95701e60d411ed64ac482d9213d94ff70e9ca154 | Every display (1)–(16), smooth source extension, full exhaustion and scope |
| [Unit 2: plane-vacuum-clearing-review.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) | 5f6f2580e8dde75f882b05ea65cf7d6cfb42ddd4 | Entire review |
| [Plain unit: current-hit-prediction.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Entire text, including (15b), (15c), repeated labels and component-finiteness qualification |
| [Unit 2: annealed-defect-deletion.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md) | be85bd3cfddb178eba4159f32a548f4b1445fdb7 | Entire text; intrinsic activities, observing-source contraction, accepted packing and actual loss horizon |
| [Unit 2: visited-deletion-loss.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md) | 5643076271f091a8193151ca2ae1a05f827703af | Entire text; singleton exchange and Gaussian source profile |

The current-hit text was retrieved from the repository's archived identical-blob copy and checked against the canonical path's blob in the fixed tree. The canonical link is given above.

The local original-source conventions were read in [deletion-clock-bridge.md](deletion-clock-bridge.md), [even-port-transfer.md](even-port-transfer.md), [deletion-transfer.md, §1](deletion-transfer.md), [late-boundary-refresh.md](late-boundary-refresh.md), and [gaussian-linear-heat.md, §§3–5](gaussian-linear-heat.md). The accepted two-component exchange and the annealed fourth-defect supermartingale remain credited inputs; their finite algebra needed below is reproduced.

The plane theorem's selected-scale contact estimate is adopted with its source chain. This turn did not reopen the primary native Duminil-Copin–Panis inequality or the proof of critical component finiteness. Their roles and the earlier finite contact reconstruction are recorded in late-boundary-refresh §1. No conclusion below turns a local current limit into a full-component limit without that finiteness input.

## 2. Finite graph and complete-component activity

Let \(\Gamma\) be any finite zero-field Ising graph with finite nonnegative couplings. For an induced set \(A\), let \(Z_A\) be its sourceless current partition function and put \(W_A=Z_A^2\). Set both empty-graph partitions to one. Fix one nonzero source \(w\ge0\), restricted without retuning on every remainder:
\[
 M_A=\sum_{x\in A}w_x\sigma_x,\quad
 V_A=E_A M_A^2,\quad
 D_A=-\kappa_{4,A}(M_A),\quad
 V=V_\Gamma,\quad \delta=D_\Gamma/(2V^2).
 \tag{PB3}
\]
Covariances are zero-extended at a removed labelled vertex, including their diagonal. At source extinction put \(V_A=D_A=0\).

Write \(b_w(K)\) for the intrinsic two-mark activity on a nonempty set \(K\):
\[
 b_w(K)=\sum_{a,b\in K}w_aw_b
  \sum_{\substack{\partial n_1=a\triangle b\\
                   \partial n_2=\varnothing\\
                   \operatorname{supp}(n_1+n_2)\ {\rm connected\ on}\ K}}
        \omega_K(n_1)\omega_K(n_2).
 \tag{PB4}
\]
All integer counts are summed, the source labels are ordered, and a repeated pair still marks its vertex. The singleton is connected by convention. Complete-component factorization gives
\[
 Q_{w,A}(K)=\frac{b_w(K)W_{A\setminus K}}{V_AW_A},
 \qquad
 \sum_{\varnothing\ne K\subseteq A}
 b_w(K)W_{A\setminus K}=V_AW_A.
 \tag{PB5}
\]
Terms with no surviving source have zero activity. Thus no divided probability is needed when \(V_A=0\).

The credited two-component accepted subprobability is
\[
 \begin{split}
 \nu_A(K,L)
 &=Q_{w,A}(K)\frac{V_{A\setminus K}}{V_A}
                         Q_{w,A\setminus K}(L)\\
 &=\mathbf1_{\{K\cap L=\varnothing\}}
       \frac{b_w(K)b_w(L)W_{A\setminus(K\cup L)}}
                         {V_A^2W_A}.
 \end{split}
 \tag{PB6}
\]
This is symmetric in \(K,L\). Its total mass is \(1-D_A/(2V_A^2)\), by the ordinary one-deletion fourth-cumulant identity. It has not been conditioned on acceptance. In particular, a remainder with zero source contributes zero mass.

The companion batch-9 [augmentation calculation, AT6 and AT15](augmentation-transfer.md) expresses the same subprobability relative to independent original \(Q_w\) components through a squared partition ratio. Formula (PB6), which is all that is needed here, was independently reconstructed directly from the intrinsic activity.

## 3. Exact commutation with vacuum clearing

Fix a finite deterministic mark set \(B\subseteq A\). Under two independent vacuum currents on \(A\), let \(S_B\) be the union of every complete positive-support component touching \(B\), including isolated marked vertices, and let \(D_B=A\setminus S_B\).

For any bounded function \(\Phi(K,S)\), the following is an equality of subprobabilities:
\[
 \boxed{\begin{split}
 &E^{0,0}_{A,B}\left[
       \frac{V_{D_B}}{V_A}
       E_{Q_{w,D_B}}\Phi(K,S_B)\right]\\
 &\qquad =
 E_{Q_{w,A}}\left[
       \mathbf1_{\{K\cap B=\varnothing\}}\,
       E^{0,0}_{A\setminus K,B}\Phi(K,S_B)\right].
 \end{split}}
 \tag{PB7}
\]
The accepted expression on the left is zero at \(V_{D_B}=0\). The right-hand vacuum experiment is performed in the actual induced complement \(A\setminus K\). It is used only when all marks in \(B\) survive.

**Proof.** Fix the full internal double-vacuum record \(r\) of the cleared marked components, with union \(S\) and intrinsic weight \(a(r)\). All crossing occupations vanish. Its original probability has numerator \(a(r)W_{A\setminus S}\) and denominator \(W_A\). For a disjoint sourced component \(K\), multiplication by the acceptance factor and (PB5) leaves
\[
 \frac{a(r)b_w(K)W_{A\setminus(S\cup K)}}{V_AW_A}.
 \tag{PB8}
\]
If \(K\) is drawn first, its exterior partition \(W_{A\setminus K}\) cancels against the vacuum-clearing denominator, giving exactly the same weight. Summing the complete records and then the possible sets proves (PB7). The same calculation allows the internal component records and ordered source marks to be retained in \(\Phi\). All terms are nonnegative before the bounded test is inserted. \(\square\)

Taking \(\Phi=1\) recovers the inherited clearing identity with the original source:
\[
 E^{0,0}_{A,B}V_{D_B}
   =V_AQ_{w,A}(K\cap B=\varnothing).
 \tag{PB9}
\]
It identifies the positive plane loss as a **source-component hit probability**, rather than as the one-step source variance loss \(D_A/(2V_A^2)\).

There is a useful normalized reading of the change of measure. Write
\[
 X=V_{D_B}/V_A,\quad q=E^{0,0}_{A,B}X,\quad p=1-q.
\]
For \(q>0\), the distribution \(\widehat P_B\) of the cleared record obtained by first taking a \(Q_w\) component conditioned to avoid \(B\), and then clearing \(B\) in its complement, satisfies
\[
 \frac{d\widehat P_B}{dP_B}=\frac{X}{q},\qquad
 E_{\widehat P_B}(1-X)
       =p-\frac{\operatorname{Var}_{P_B}X}{q},
 \tag{PB10}
\]
\[
 \|\widehat P_B-P_B\|_{\rm TV}
    =\frac{E|X-q|}{2q}\le p,\qquad
 \chi^2(\widehat P_B\Vert P_B)
    =\frac{\operatorname{Var}X}{q^2}.
 \tag{PB11}
\]
The variation bound follows from \(0\le X\le1\), which implies \(E|X-q|\le2q(1-q)\). When \(q=0\), retain the unnormalized (PB7); a conditional law is not defined. These formulas keep the remaining-variance tilt explicit. No bound in terms of \(\delta\) for the displayed variance is asserted.

## 4. A component observable and its actual deletion clock

Let \(g(K)\in[0,1]\) be any fixed function of a nonempty component \(K\), independent of the ambient induced remainder. It may retain the original deterministic scale, mark probabilities and spatial cutoff. Define
\[
 F_g(A)=V_AE_{Q_{w,A}}g(K),
 \qquad F_g(A)=0\quad\hbox{if }V_A=0.
 \tag{PB12}
\]
For \(g(K)=\mathbf1_{\{K\cap B\ne\varnothing\}}\), (PB9) says \(F_g(A)=V_A-E^{0,0}_{A,B\cap A}V_{D_B}\). For independent marks with probabilities \(p_z\) on a fixed finite set \(\Pi\), their annealed test is
\[
 g_{\boldsymbol p}(K)
 =1-\prod_{z\in K\cap\Pi}(1-p_z).
 \tag{PB13}
\]
The same \(p_z\)'s are used on every remainder; they are not recomputed from its susceptibility.

**Theorem 1: one-step exchange.** At every actual induced state with \(V_A>0\),
\[
 \boxed{
 F_g(A)-E_{Q_{w,A}}F_g(A\setminus K)
   =E_{Q_{w,A}}\big[(V_A-V_{A\setminus K})g(K)\big].}
 \tag{PB14}
\]
To prove it, divide the second term by \(V_A\), insert (PB12), and identify the resulting integral as \(\int\nu_A(K,L)g(L)\). Exchange \(K,L\) in (PB6). The result is \(E_{Q_{w,A}}[(V_{A\setminus K}/V_A)g(K)]\), proving the formula. Ordinary GKS makes the right side nonnegative. This is an annealed supermartingale statement; it does not claim deterministic-domain monotonicity of \(F_g\).

Now use the genuine successive-deletion process. Let \(A_0=\Gamma\), and at step \(j\) draw \(K_j\sim Q_{w,A_j}\), then set \(A_{j+1}=A_j\setminus K_j\). At source extinction use the cemetery rule \(K_j=\varnothing\), \(g(\varnothing)=0\), and keep the state fixed. Since every nonempty component contains a positive source mark,
\[
 \tau\le n_w:=|\{x:w_x>0\}|.
\]
Freeze \(V=V_\Gamma\) and put
\[
 v_j=V_{A_j}/V,\quad J_j=v_j-v_{j+1}\ge0,\quad
 f_j=F_g(A_j)/V,\quad p_g=f_0=E_{Q_{w,\Gamma}}g(K).
 \tag{PB15}
\]
Then \(0\le f_j\le v_j\), \(\sum_{j<\tau}J_j=1\), and (PB14) gives the **bounded martingale**
\[
 Z_m=f_m+\sum_{j<m}J_jg(K_j),\qquad
 0\le Z_m\le1,\qquad E[Z_{m+1}\mid\mathcal F_m]=Z_m.
 \tag{PB16}
\]
Its terminal value is
\[
 Y_g=\sum_{j<\tau}J_jg(K_j),\qquad
 \boxed{E Y_g=p_g.}
 \tag{PB17}
\]
For \(g=\mathbf1_{\{K\cap B\ne\varnothing\}}\), this proves (PB1). If \(B\) is independent and random, first condition on its single initial realization; the actual source-deletion transition kernel does not depend on \(B\). Averaging gives the same identity. Equivalently use (PB13) after averaging the independent marks.

In particular, for \(0<\epsilon<1\),
\[
 \boxed{\quad
 P(Y_g\ge\epsilon)\ge\frac{(p_g-\epsilon)_+}{1-\epsilon}.
 \quad}
 \tag{PB18}
\]
This is just \(E Y_g\le\epsilon+(1-\epsilon)P(Y_g\ge\epsilon)\). A fixed positive plane contraction thus produces a positive-probability cumulative fraction in the **actual** history. The indices contributing to it may extend through the full lifetime. It does not yet produce a fixed-time loss or a single macroscopic jump.

## 5. Packing capacity and the exact scale of the counting certificate

Suppose a deterministic \(k<\infty\) satisfies
\[
 \sum_{i=1}^m g(K_i)\le k
 \quad\hbox{for every finite family of disjoint nonempty }K_i.
 \tag{PB19}
\]
For the deterministic hit test one can take \(k=|B|\). For (PB13), the union bound and disjointness give the possibly fractional budget
\[
 \sum_i g_{\boldsymbol p}(K_i)
 \le\sum_i\sum_{z\in K_i\cap\Pi}p_z
 \le\sum_{z\in\Pi}p_z=:k.
 \tag{PB20}
\]
Thus \(k\) is the expected number of independent marks, not the number of deleted vertices. For a more general independent random finite mark set, the same proof after conditioning and averaging gives (PB20) with \(k=E|B|\).

We reproduce the needed inherited variance-loss bound to avoid a changing-denominator error. The intrinsic nonnegative quartic activity in the annealed-defect source implies
\[
 E[D_{A_{j+1}}\mid\mathcal F_j]\le D_{A_j}.
 \tag{PB21}
\]
More explicitly its component exchange replaces each observing quartic component \(S\)'s weight by the factor \(V_{A_j\setminus S}/V_{A_j}\le1\). It makes no pathwise claim that \(D\) decreases when an arbitrary set is removed.

The one-deletion identity at a surviving state is
\[
 E[V_{A_j}-V_{A_{j+1}}\mid\mathcal F_j]
      =D_{A_j}/(2V_{A_j}).
\]
Writing \(\Delta_j=V_{A_j}-V_{A_{j+1}}\), it follows exactly that
\[
 E[V_{A_j}^2-V_{A_{j+1}}^2\mid\mathcal F_j]
    =D_{A_j}-E[\Delta_j^2\mid\mathcal F_j]\le D_{A_j}.
 \tag{PB22}
\]
All quantities are zero after extinction. Sum (PB22), use (PB21), divide by the original \(V^2\), and use \(1-v\le1-v^2\) on \([0,1]\). This proves
\[
 E(1-v_m)\le E(1-v_m^2)
              \le\min\{1,2m\delta\}.
 \tag{PB23}
\]
No lower bound on the random \(V_{A_j}\) has been inserted.

The martingale (PB16) and \(g\le1\) now give
\[
 E f_j=p_g-E\sum_{i<j}J_i g(K_i)
       \ge p_g-E(1-v_j)\ge p_g-2j\delta.
\]
On a surviving state,
\(E[g(K_j)\mid\mathcal F_j]=f_j/v_j\ge f_j\); both sides are zero in the cemetery. Therefore
\[
 E g(K_j)\ge(p_g-2j\delta)_+,\qquad
 E\sum_{j<m}g(K_j)\ge mp_g-\delta m(m-1).
 \tag{PB24}
\]
Apply (PB19) along every actual history. For \(\delta>0\), a decreasing-function left Riemann sum gives
\[
 k\ge\sum_{j=0}^\infty(p_g-2j\delta)_+
       \ge\int_0^\infty(p_g-2t\delta)_+\,dt
       =\frac{p_g^2}{4\delta}.
 \tag{PB25}
\]
If \(\delta=0\), the same inequalities force \(p_g=0\). This proves (PB2), with the zero-budget case interpreted as \(p_g=0\).

The bridge is useful when a positive capture probability has a scale-uniform packing budget. The planar budget below diverges. Equation (PB24) is also a precise unproved-horizon diagnostic: maintaining \(p_g\) through many low-loss source deletions consumes roughly \(p_g\) mark capacity per deletion. The plane theorem supplies the initial \(p_g\), while (PB14) supplies its actual-history drift; no homogeneous contact theorem is reapplied on a random punctured graph.

## 6. Actual selected-scale plane, including the unchanged full Gaussian source

Use the actual critical infinite free nearest-neighbor Ising state. Write
\[
 A_R^\pm=\pm3Re_1+[-R,R]^3,\quad
 \Pi_R=\{0\}\times[-R,R]^2,\quad
 \chi_R=\sum_{|x|_\infty\le R}G(x).
\]
On the deterministic selected sequence of the peer square-root contact theorem, put \(h_R=h_j\) and
\[
 \chi_R\asymp(R+1)^3h_R,\quad h_R\ge c(R+1)^{-3/2},
 \quad a_R=(R+1)/\chi_R,
 \quad p_z(\lambda)=1-e^{-\lambda a_R}.
 \tag{PB26}
\]
The exact component test and its budget are
\[
 g_{R,\lambda}(K)=1-e^{-\lambda a_R|K\cap\Pi_R|},
 \qquad
 k_R(\lambda)=|\Pi_R|(1-e^{-\lambda a_R}).
 \tag{PB27}
\]
All these parameters are frozen before the source history.

First let the original source be the peer's two fixed nonnegative nonzero smooth profiles on \(A_R^\pm\). Its proved bulk contraction gives
\[
 p_{R,\lambda}:=E_{Q_{w_R}}g_{R,\lambda}(K)
       \ge c_f(1-e^{-b\lambda}).
 \tag{PB28}
\]
The coefficients and variance stay those of that same source, with no renormalization after either kind of deletion.

The same statement also holds for the **full original Gaussian**
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=E\left(\sum_xw_R(x)\sigma_x\right)^2,
 \qquad \delta_R=-\kappa_4(M_R)/(2V_R^2).
 \tag{PB29}
\]
Here both source indices still range over all of \(\mathbb Z^3\). The block-tiling argument in gaussian-linear-heat §3 gives \(V_R\asymp R^3\chi_R\). On \(A_R^\pm\) the Gaussian is bounded below by a fixed positive constant, and the selected-scale cross correlations are at least \(c h_R\). Consequently the exact original source-pair measure assigns a fixed positive mass to \(a\in A_R^+, b\in A_R^-\):
\[
 \frac{\sum_{a\in A_R^+,\,b\in A_R^-}
             w_R(a)w_R(b)G(a,b)}{V_R}
       \ge \frac{cR^6h_R}{CR^3\chi_R}\ge c'>0.
 \tag{PB30}
\]
The peer contact quantile applies uniformly to those endpoint pairs. Restricting a nonnegative original-source sum to them proves (PB28) for the full Gaussian as well. This restriction establishes a lower bound; it does not redefine \(Q_{w_R}\), \(F_R\), \(V_R\), \(M_R\) or its fourth cumulant.

A matching first-moment upper bound will be useful for assessing all strengths:
\[
 p_{R,\lambda}\le \min\{1,C_w\lambda\}.
 \tag{PB31}
\]
The exact one-visit formula gives
\[
 E_{Q_{w_R}}|K\cap\Pi_R|
     =\frac1{V_R}\sum_{z\in\Pi_R}F_R(z)^2,
 \qquad F_R(z)=\sum_xw_R(x)G(x-z).
 \tag{PB32}
\]
For the two-block smooth source, selected-scale leg bounds give \(F_R(z)\le CR^3h_R\), while its cross covariance gives \(V_R\ge cR^6h_R\). Thus (PB32) is at most \(CR^2h_R\asymp C/a_R\).

For the full Gaussian, \(F_R(z)\le C\chi_R\) uniformly on \(\Pi_R\), and \(V_R\ge cR^3\chi_R\), which gives the same conclusion. Here is an elementary justification of the endpoint upper bound. The cube-overlap variance comparison and a finite cube cover give
\[
 \chi_{LR}\le C L^3\chi_R\qquad(L\ge1),
 \tag{PB33}
\]
with harmless rounding of integer radii. Indeed a cube of scale \(LR\) is covered by \(O(L^3)\) translates of a scale-\(R\) cube, so its spin-sum variance is at most \(CL^6\) times the latter variance, and \(\Gamma_s^2\asymp s^3\chi_s\) converts this to (PB33). For \(|z|_\infty\le R\),
\[
 w_R(x)\le e^{3/2}e^{-|x-z|^2/(4R^2)}.
\]
Sum over the dyadic shells of \(x-z\), apply (PB33), and use the summability of \(2^{3j}e^{-c4^j}\). This proves \(F_R(z)\le C\chi_R\) without assuming a correlation power. Finally \(1-e^{-u}\le u\), (PB32), and (PB27) prove (PB31).

For each fixed \(R,\lambda\), apply the finite theorem in a genuine free outer box, with the same restricted original source. Passing to the prescribed state as described in §8 gives the actual inequality
\[
 \boxed{\quad
 \delta_R\ge
 C_R(\lambda):=\frac{p_{R,\lambda}^2}
                         {4|\Pi_R|(1-e^{-\lambda a_R})}.
 \quad}
 \tag{PB34}
\]
The certificate is defined as zero at \(\lambda=0\). At every fixed \(\lambda>0\), (PB26), (PB28), and \(a_R\to0\) give
\[
 C_R(\lambda)\asymp_{w,\lambda}\frac{\chi_R}{R^3}
 \asymp_{w,\lambda}h_R\ge c_{w,\lambda}R^{-3/2}.
 \tag{PB35}
\]
This is a selected-scale bound. It does not establish a positive limiting fourth amplitude.

In fact changing the mark strength cannot make this particular certificate positive uniformly in scale:
\[
 \boxed{\quad
 \sup_{\lambda\ge0}C_R(\lambda)\le C_w\frac{\chi_R}{R^3}
                         \le \frac{C_w'}R\longrightarrow0.
 \quad}
 \tag{PB36}
\]
The final inequality is the inherited actual infrared upper bound \(\chi_R\le CR^2\). To verify the first one, take \(a_R\le1\), use
\(1-e^{-a_R\lambda}\ge(1-e^{-1})\min\{a_R\lambda,1\}\), and use (PB31). On \(0<\lambda\le1\), the ratio is bounded by \(C\lambda/(a_RR^2)\); on \(1\le\lambda\le1/a_R\), by \(C/(a_R\lambda R^2)\); and on \(\lambda\ge1/a_R\), by \(C/R^2\). All are at most \(C/(a_RR^2)\asymp C\chi_R/R^3\).

Equation (PB36) is an upper bound for the **right side of our lower certificate**, not an upper bound for \(\delta_R\). It excludes only a successful scale-uniform conclusion from this mark-counting certificate, including a scale-dependent choice \(\lambda_R\). It leaves spatial capacity, interaction estimates, signed boundary response and the correct two-unaugmented-current heat witness available.

## 7. Comparison with the older lower bound and an exact calibration

The new power in (PB35) is not an improvement over the existing source-star estimate. The older even-port result has
\[
 \delta_R=\sum_{x,y}\nu_R(x)\nu_R(y)R_R(x,y),
 \quad \nu_R(x)=w_R(x)F_R(x)/V_R,\quad R_R(x,y)\ge G(x-y).
 \tag{PB37}
\]
For the two-block smooth source, its positive subprofiles and the selected-scale leg bounds give a fixed positive \(\nu_R\) mass in each opposite block. More explicitly \(F_R(x)\ge cR^3h_R\) there and \(V_R\le CR^6h_R\); the profile lattice sums are of order \(R^3\). For the Gaussian, \(F_R(x)\ge c\chi_R\) on both fixed macroscopic blocks, \(w_R(x)\ge c>0\), and \(V_R\le CR^3\chi_R\), giving the same mass statement. Restricting (PB37) to the opposite blocks then gives
\[
 \delta_R\ge c h_R\asymp c\chi_R/R^3.
 \tag{PB38}
\]
Thus the substantive gain here is (PB7), (PB16)–(PB18), and the precise budget obstruction (PB36), rather than a claimed improvement in a fourth-deficit exponent.

There is a simple exact finite Ising calibration of why a positive full-lifetime capture fraction is insufficient. Take \(n\) independent fair spins, the flat source \(M=\sum_{i=1}^n\sigma_i\), and independent marks of fixed probability \(r\in(0,1)\) on those \(n\) vertices. Then
\[
 V=n,\quad -\kappa_4(M)=2n,\quad\delta=1/n,
 \quad p_g=r,\quad k=nr.
 \tag{PB39}
\]
Every vacuum component is a singleton. The actual \(Q_w\) deletion chooses a surviving site uniformly and removes one spin, so every original-normalized jump is \(J_j=1/n\). With the marks sampled once,
\[
 Y_B=|B|/n,\qquad E Y_B=r.
 \tag{PB40}
\]
For the annealed test \(g(K)=r\) on a singleton, \(Y_g=r\) identically. Thus the exact positive capture persists while every jump and \(\delta\) vanish. These are finite zero-coupling graphs, not the prescribed critical cubic model; the example calibrates only the proposed general inference from (PB17) and a growing mark budget.

## 8. Quartic clearing, order of limits and remaining input

One more exact identity records what happens to the fourth defect under the distinct vacuum clearing law. Let \(b_{4,w}(T)\ge0\) be the intrinsic connected four-mark activity used in the annealed-defect source. Its normalization is
\[
 D_A=\frac2{W_A}\sum_{T\ne\varnothing}
                       b_{4,w}(T)W_{A\setminus T}.
 \tag{PB41}
\]
When \(D_A>0\), let \(\mathcal R_{w,A}\) be the probability proportional to the summands on the right. Clearing a fixed \(B\) and cancelling the exterior partitions exactly as in (PB8) gives
\[
 \boxed{\quad
 E^{0,0}_{A,B}D_{D_B}
       =D_A\,\mathcal R_{w,A}(T\cap B=\varnothing)\le D_A.
 \quad}
 \tag{PB42}
\]
For independent marks, replace the probability by
\(E_{\mathcal R}\prod_{z\in T\cap\Pi}(1-p_z)\), or by
\(E_{\mathcal R}e^{-\lambda a_R|T\cap\Pi_R|}\) for (PB27). If \(D_A=0\), positivity in (PB41) makes both sides zero without introducing \(\mathcal R\).

For clarity, the proof fixes a complete vacuum marked record \(r\), multiplies its weight \(a(r)W_{D_B}/W_A\) by (PB41) on \(D_B\), and sums first over the disjoint quartic component \(T\). The allowed marked records on \(A\setminus T\), together with their remaining exterior partitions, sum to \(W_{A\setminus T}\) when \(T\) avoids \(B\), and to zero otherwise. This proves (PB42) for all repeated labels as well.

Writing \(\delta_{D_B}=D_{D_B}/(2V_{D_B}^2)\), zero at extinction, the original-normalized version is
\[
 E^{0,0}_{A,B}\left[
       (V_{D_B}/V_A)^2\delta_{D_B}\right]
 =\delta_A\,\mathcal R_{w,A}(T\cap B=\varnothing).
 \tag{PB43}
\]
It does not bound the unweighted \(E\delta_{D_B}\), and the two-mark plane contact theorem is not a contact theorem for \(\mathcal R\). Consequently (PB42) does not convert its positive two-point clearing loss into a positive fourth defect.

The actual-state use has the following fixed order. First fix \(R,\lambda\), the finite plane \(\Pi_R\), and a finite free outer box. Prove all exact identities there. For compact sources, keep their complete support fixed during exhaustion. For the Gaussian, restrict the same full source to the outer box; at fixed \(R\) its deterministic \(\ell^1\) tail controls all source-pair sums and spin moments uniformly.

For a fixed finite mark set and fixed endpoint labels, the component-finiteness input retained by the plane theorem justifies closed-component truncation before the outer-box limit. For a fixed closed deleted set \(S\), the remaining free covariance converges on \(\mathbb Z^3\setminus S\). Boundedness and Gaussian \(\ell^1\) tails then pass \(V_{D_B}\), the source-pair mixture and (PB9). Random marks form only a finite sum at fixed \(R\). Only afterward is \(R=R_j\) allowed to grow. This proves the static actual inequalities (PB28)–(PB36).

For the history statement, a construction of an infinite-domain, infinite-lifetime Gaussian deletion chain is unnecessary and is not asserted. In every finite outer box let \(Y_{R,H}\) be the full-lifetime variable in (PB17), with its own original restricted-source variance. The exact identity and the preceding exhaustion give
\[
 \lim_{H\uparrow\mathbb Z^3}E Y_{R,H}=p_{R,\lambda},
 \qquad
 \liminf_{H\uparrow\mathbb Z^3}P(Y_{R,H}\ge\epsilon)
    \ge\frac{(p_{R,\lambda}-\epsilon)_+}{1-\epsilon}.
 \tag{PB44}
\]
The static inequality (PB34) passes through the converging original second and fourth moments. There is no uniform growing-\(R\) component approximation hidden in this passage.

The useful next input would locate a positive portion of (PB17) in a bounded number of source deletions, or force a macroscopic original-normalized jump, or replace the diverging plane mark budget by a scale-uniform capacity for an actual positive capture functional. The theorem itself supplies none of these. A component hitting many marked-plane vertices can carry many small future variance contributions. The old endpoint-visit identity and its \(O(\delta)\) core bound likewise do not bound a whole marked-component law or erase the squared partition ratio in the independent-component comparison.

## 9. Exact finite check

The independent [finite-forest checker](../check/plane-clearing-bridge-check.py) computes spin moments from their rational high-temperature product and separately sums the exact full-current support law. It does not truncate integer edge counts: on a forest the source path is forced, and every remaining double-current union edge is open with probability \(\tanh^2 J_e\). The unequal three-site path and unequal four-site star check every nonzero-source induced subgraph, including repeated source labels, disconnected remainders and zero source coefficients.

The [recorded run](../check/plane-clearing-bridge-check.json), executed with uv run, passes 21 induced source states, 111 complete joint cleared/source-component records, and 60 quartic-component records. It checks the source normalization, (PB7), (PB9), (PB14), the recursively computed full capture (PB17), the capacity inequality and the quartic identity (PB42). These computations guard the finite algebra and conventions; the proofs above establish the general statements, and the checker supplies no critical estimate.

The full target—non-Gaussianity, fixed pure-power normalization, unique full real-mesh field law, exact two-point structure, and complete conformal covariance—remains open.
