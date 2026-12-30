# Positive thermal response: a trace budget and a connected spectator obstruction

Unit: Ising 3.3.6. Batch 10. Developers: energy contributor; coordinator for the single-leg source-Ursell organization. **Complete nonparticipant review: PASS, PT1–PT26**, in [the review record](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch10-positive-thermal-review.md). B9 proofs are unchanged.

The exact positive thermal part admits an unconditional bound with an extra observation trace:
\[
\|R_+\|_{\rm HS}\le
\left[24+\sqrt{48\operatorname{Tr}M^2+96}\right]\sqrt A.
\tag{PT1}
\]
It closes the initial tensor estimate on families with bounded \(\operatorname{Tr}M^2\), but not on every family with \(M\preceq I\). A connected finite path example proves that the particular intermediate source-Ursell upper bound below has no uniform \(O(A)\) squared norm. In the example the actual \(R_+\) is identically zero. This is a limitation of that upper bound, not a counterexample to a uniform estimate for the actual response.

## 1. Original measure, source, and the current subtraction

Use a finite zero-field Ising measure with arbitrary nonnegative pair couplings, and the notation of the frozen [thermal decomposition](source-cumulant-thermal-decomposition.md), TD1–TD20:
\[
X=\sum_xw_x\sigma_x,\quad w\ge0,\quad
C=\langle X^2\rangle>0,\quad F_i=\langle X\sigma_i\rangle,
\quad s_i=F_i^2/C.
\]
The allocation is still \(q=\sigma\tau\) for two independent original replicas, and \(m=E(X^2/C\mid q)\). On a finite observation set I,
\[
M_{ij}=u_i u_j G_{ij}^2,\quad u_i\ge0,\quad
0\preceq M\preceq I,\qquad A=\sum_i u_i^2s_i^2.
\tag{PT2}
\]
All tensor norms sum over ordered four-position lists in I, including repeated physical labels. Write \(J=(i,j,k,l)\), \(u_J=u_i u_j u_k u_l\), and \(G_J=\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle\). The baseline C is not differentiated. Under the normalized tilt proportional to \(e^{\lambda X^2}\),
\[
R_J=\frac{u_JG_J}{C}D_XU_4(J),\qquad
(R_J)_+=\max\{R_J,0\}.
\tag{PT3}
\]

For four distinct observations choose a pairing and let N and \(Z_\varnothing\) be the connected two-sourced-current numerator and vacuum-current partition function in the reviewed [direct derivative attempt](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fourth-ursell-derivative-attempt.md), MA5–MA11. Thus \(-U_4=2N/Z_\varnothing^2\). The exact rank-one response is
\[
R_J=\frac{2u_JG_J}{C Z_\varnothing^2}
\sum_{x<y}2w_xw_y
\left(2G_{xy}N-\partial_{J_{xy}}N\right).
\tag{PT4}
\]
At N>0 this can be written as
\[
R_J=\frac{u_JG_J(-U_4(J))}{C}
\sum_{x<y}2w_xw_y
\left(2G_{xy}-\partial_{J_{xy}}\log N\right).
\tag{PT5}
\]
At positive \(J_{xy}\), the logarithmic derivative is the mean total edge occupancy divided by \(J_{xy}\) under the two sourced currents conditioned to connect all four observations. At zero coupling retain the analytic derivative in (PT4), not a division by zero. If N=0, its nonnegative coefficient series has nonnegative right directional derivative, so (PT4) gives \(R_J\le0\); no conditioned law is assigned to that zero-mass event. Repeated observation lists also have \(R_J\le0\), by the already reviewed GKS argument.

The subtraction in (PT4) is retained throughout. Bare nonnegative coefficients of N do not prove the sign or the desired source-weighted budget. There is no extra vacuum current in the definition of the response measure.

## 2. A source-weighted fourth-cumulant upper bound

Define
\[
b_i=F_i/\sqrt C=\sqrt{s_i},\qquad
K_{cd}=-\frac{U_4(X,X,\sigma_c,\sigma_d)}{C},
\qquad
h_{J,a}=-\frac{U_4(X,\sigma_{J\setminus a})}{\sqrt C}.
\tag{PT6}
\]
The four positions of J are always formal positions. The classical fourth-cumulant sign, GKS, and TD4 imply
\[
0\le K_{cd}=2b_cb_d-e_{cd}\le2b_cb_d,
\qquad h_{J,a}\ge0,
\quad e_{cd}=\operatorname{Cov}(X^2,\sigma_c\sigma_d)/C.
\tag{PT7}
\]

The first-leg inequality DL7 of the reviewed directional Laplace proof applies to six formal spin positions:
\(G_{1\cdots6}\le\sum_{a=2}^6G_{1a}G_{\{2,\ldots,6\}\setminus a}\).
Expand each four-spin moment in the right side into its fourth cumulant and its three Wick pairs. The fifteen pure pairings agree exactly with the fifteen pure pairings in the six-spin moment-cumulant identity and cancel. Of the fifteen pair-times-fourth-cumulant terms, five contain position 1 and also cancel. The result is
\[
U_6(1,\ldots,6)
\le-\sum_{\substack{a<b\\a,b\ne1}}
G_{ab}U_4(\{1,\ldots,6\}\setminus\{a,b\}).
\tag{PT8}
\]
The argument uses the already proved single-leg inequality, not an entrywise sign assertion for a normalized coupling derivative. Nonnegative smearing in the first two positions gives
\[
\frac{U_6(X,X,\sigma_J)}C
\le\sum_{ab\subset J,\ |ab|=2}G_{ab}K_{cd}
+\sum_{a\in J}b_a h_{J,a}.
\tag{PT9}
\]
Here and below cd is the complementary position pair. The exact product-cumulant identity TD14 then yields
\[
\frac{D_XU_4(J)}C
\le\sum_{ab\subset J,\ |ab|=2}G_{ab}K_{cd}
-\sum_{a\in J}b_a h_{J,a}.
\tag{PT10}
\]
Define its actual normalized upper tensor
\[
\mathcal U_J=u_JG_J
\left[\sum_{ab\subset J,\ |ab|=2}G_{ab}K_{cd}
-\sum_{a\in J}b_a h_{J,a}\right].
\tag{PT11}
\]
Thus \(R_J\le\mathcal U_J\) and \(R_+\le\mathcal U_+\). The upper tensor may have either sign. The six-point nonnegative sign is not needed for (PT8)–(PT11); it remains the separately verified input for the lower-side estimate in TD20.

## 3. Exact separation of the remaining trace factor

Put
\[
B_{cd}=u_cu_dG_{cd}K_{cd}.
\tag{PT12}
\]
B is real symmetric and entrywise nonnegative. No positive-semidefinite property of B is assumed. By (PT7), with \(x_i=u_is_i\),
\[
\|B\|_{\rm HS}^2
\le4\sum_{c,d}u_c^2u_d^2G_{cd}^2s_cs_d
=4x^TMx\le4A.
\tag{PT13}
\]
The upper tensor has the exact decomposition
\[
\mathcal U=D+Q-T,
\tag{PT14}
\]
where
\[
\begin{aligned}
D_J&=\sum_{ab\subset J,\ |ab|=2}M_{ab}B_{cd},\\
Q_J&=u_J\sum_{ab\subset J,\ |ab|=2}
G_{ab}K_{cd}\left(G_J-G_{ab}G_{cd}\right),\\
T_J&=u_JG_J\sum_{a\in J}b_a h_{J,a}.
\end{aligned}
\tag{PT15}
\]
All three tensors are entrywise nonnegative. For Q, use GKS for its lower bound and the fourth-spin Lebowitz bound for its upper bound. Equation (PT7) supplies \(K_{cd}\le2\sqrt{s_cs_d}\). The resulting terms are precisely the same 24 oriented chains as in TD9–TD11, now with the complementary position pair as endpoints. Therefore, with the unchanged tensor S of TD9,
\[
0\le Q_J\le S_J,\qquad \|Q\|_{\rm HS}\le24\sqrt A.
\tag{PT16}
\]

The six symmetrized product terms in D have an exact norm identity:
\[
\boxed{\quad
\|D\|_{\rm HS}^2
=6\|M\|_{\rm HS}^2\|B\|_{\rm HS}^2
+6\big(\operatorname{Tr}(MB)\big)^2
+24\operatorname{Tr}(M^2B^2).
\quad}
\tag{PT17}
\]
To verify the coefficients, six diagonal inner products each equal
\(\|M\|_{\rm HS}^2\|B\|_{\rm HS}^2\). The three unordered pairs which exchange M and B on the same position split each give \((\operatorname{Tr}MB)^2\), counted twice. The remaining twelve unordered pairs, counted twice, each give \(\operatorname{Tr}(M^2B^2)\) by summing the two shared indices. This proof includes all repeated labels; the norm is over ordered tuples.

Since \(\|M\|_{\rm op}\le1\),
\[
\operatorname{Tr}(M^2B^2)=\|MB\|_{\rm HS}^2\le\|B\|_{\rm HS}^2,
\qquad
|\operatorname{Tr}(MB)|\le\|M\|_{\rm HS}\|B\|_{\rm HS}.
\]
Consequently, for \(r_2=\operatorname{Tr}M^2\),
\[
\|D\|_{\rm HS}^2\le(48r_2+96)A.
\tag{PT18}
\]
Now \(R_+\le\mathcal U_+\le D+Q\le D+S\) proves (PT1). Together with the independently verified S6 input and TD20 it gives
\[
\|L\|_{\rm HS}
\le\left[72+\sqrt{48r_2+96}\right]\sqrt A.
\tag{PT19}
\]
These are unconditional finite-model estimates. They imply a uniform \(O(A)\) squared norm on any family with a uniform bound on \(r_2\). The condition \(M\preceq I\) by itself supplies only \(r_2\le\operatorname{Tr}M\le|I|\); it does not make (PT1) dimension independent. The constants are not claimed optimal.

## 4. A precise obstruction for this upper tensor

Fix \(t\in(0,1)\). Take N+1 disjoint edges
\((c,d),(a_1,b_1),\ldots,(a_N,b_N)\), each with coupling \(\operatorname{arctanh}t\). Let I be all their vertices,
\[
X=\sigma_c+\sigma_d,\qquad
u_i=u=(1+t^2)^{-1/2}.
\tag{PT20}
\]
The M matrix consists of identical blocks
\[
u^2\begin{pmatrix}1&t^2\\t^2&1\end{pmatrix},
\qquad \|M\|_{\rm op}=1.
\]
The exact source quantities are
\[
C=2(1+t),\quad
s_c=s_d=(1+t)/2,\quad
s_{a_r}=s_{b_r}=0,\quad
A=\frac{u^2(1+t)^2}{2}.
\tag{PT21}
\]
For every r consider the four distinct observations \(J_r=(c,d,a_r,b_r)\). The two connected components are independent even after the source tilt, so
\[
U_4(J_r)=D_XU_4(J_r)=R_{J_r}=0.
\]
Directly from the repeated-label fourth-cumulant identities,
\[
-U_4(X,X,\sigma_c,\sigma_d)=4t(1+t),
\qquad K_{cd}=2t.
\tag{PT22}
\]
K vanishes when one of its two arguments belongs to a spectator dimer. Each source-containing fourth cumulant \(h_{J_r,a}\) also vanishes: for an active a, its four arguments split between two independent components; for a spectator a, its coefficient \(b_a\) is zero. The single nonzero position-pair contribution to (PT11) is therefore
\[
G_{J_r}=t^2,\qquad
\mathcal U_{J_r}=D_{J_r}=2u^4t^4>0,
\qquad Q_{J_r}=T_{J_r}=S_{J_r}=0.
\tag{PT23}
\]
All 24 permutations have the same value. Thus even retaining the negative term T in the single-leg upper bound cannot prevent
\[
\frac{\|\mathcal U_+\|_{\rm HS}^2}{A}
\ge
\frac{192N u^6t^8}{(1+t)^2}
\longrightarrow\infty.
\tag{PT24}
\]
No scan is involved. The lower bound sums only these explicit four-distinct tuples. For this whole model \(R_+=0\): distinct observations split into independent components, whereas all repeated-observation cases have nonpositive thermal derivative by GKS.

The known exact reduction to source-relevant independent components remains valid. This example does not invalidate that reduction or an \(A\)-bound for the actual connected tensor. It identifies precisely how the first-leg upper estimate loses it: a source fourth deficit B can be multiplied by an independent spectator pair M.

### 4.1. Connected graphs do not repair this intermediate estimate

Arrange the same vertices on a nearest-neighbor path in the order
\(c,d,a_1,b_1,\ldots,a_N,b_N\). Keep the old dimer couplings and give each joining edge the same coupling \(\varepsilon>0\). This is a finite induced subgraph of \(\mathbb Z^3\), with positive but nonuniform ferromagnetic couplings. Define
\[
u(\varepsilon)
=\lambda_{\max}\!\left((G_{ij}(\varepsilon)^2)_{i,j\in I}\right)^{-1/2}
\]
at every observation vertex. Then \(\|M(\varepsilon)\|_{\rm op}=1\), and for every fixed N all finite moments, u, A and the finitely many tensor entries are continuous at \(\varepsilon=0\). At that point A has the positive value in (PT21). Hence for each N an \(\varepsilon_N>0\) can be chosen so that the ratio in (PT24) is at least half its displayed lower bound.

In these connected examples the actual response still satisfies \(R_+=0\) exactly. For any four distinct path sites ordered as \(r_1<r_2<r_3<r_4\), write \(t_{[p,q]}\) for the product of \(\tanh J_e\) over the intervening edges. Independence of the tree edge spins gives
\[
-U_4(r_1,r_2,r_3,r_4)
=2t_{[r_1,r_2]}\,t_{[r_2,r_3]}^2\,t_{[r_3,r_4]}.
\tag{PT25}
\]
Every factor is nondecreasing in each positive edge coupling. The source tilt has
\(X^2=2+2\sigma_c\sigma_d\), so it increases only the already present edge cd by \(2\lambda\). Thus \(D_XU_4\le0\) on all distinct observation tuples; repeated tuples again follow from GKS. The divergence concerns \(\mathcal U_+\), never \(R_+\).

The path embedding does not include surrounding cubic-lattice bonds and is not the full critical state. Neither (PT24) nor its connected extension negates any assertion in the unit's original scaling-limit problem.

## 5. A separate sign-to-positivity shortcut is invalid

Entrywise positivity of \(U_6(X,X,\sigma_i,\sigma_j,\sigma_k,\sigma_l)\) does not make its pair-index flattening positive semidefinite. This matters if one tries to turn the classical sign input into a Gram estimate.

On a two-spin edge let \(A_0,B_0\in\{-1,1\}\) have correlation t, take the permitted nonnegative source \(X=B_0\), and set \(Y=A_0-2tB_0\). The exact generating function is
\[
\log E e^{hA_0+kB_0}
=\log\cosh h+\log\cosh k
+\log(1+t\tanh h\tanh k).
\]
Its sixth cumulants, classified by the number of \(A_0\) arguments, are
\[
\begin{array}{c|rrrrrrr}
\# A_0&0&1&2&3&4&5&6\\\hline
U_6&16&16t&16t^2&4t+12t^3&16t^2&16t&16.
\end{array}
\]
Multilinear expansion consequently gives
\[
U_6(B_0,B_0,Y,Y,Y,Y)=16t^2(2t^2-1)<0
\quad(0<t<1/\sqrt2).
\tag{PT26}
\]
For instance t=1/2 gives −2 exactly. This is the quadratic form of the pair flattening at the rank-one vector formed from Y's signed coefficients. The source weights themselves are nonnegative. There is no contradiction with the classical sign theorem, which concerns spin positions and nonnegative smearing. Here \(X^2=1\), so the exact thermal response is zero: (PT26) is only a counterexample to the proposed matrix-positivity shortcut, not to thermal monotonicity or an actual-response bound.

## 6. Actual critical scope and the remaining physical input

For a fixed finite source and finite observation window, all displayed source, correlation and cumulant quantities are finite polynomials or continuous ratios of bounded spin moments with positive C. They pass through the prescribed critical free-box limit. If u is admissible for the limiting covariance, free-boundary GKS monotonicity gives \(0\le G_\Lambda\le G\) entrywise. The nonnegative symmetric matrix Rayleigh-quotient comparison implies \(\|M_\Lambda\|_{\rm op}\le1\), with u held fixed. Moreover \(\operatorname{Tr}M_\Lambda^2\le\operatorname{Tr}M^2\). Thus (PT1), (PT17)–(PT19), and the finite tensor identities pass with \(A_\Lambda\to A\). Fixed nonnegative \(\ell^1\) sources follow by uniform source truncation, keeping the final fixed u and I. No infinite-volume derivative under a bulk coupling perturbation is asserted.

The unresolved estimate remains a dimension-independent bound on the actual \(\|R_+\|_{\rm HS}^2/A\), or another bound for the actual positive part of L. The new source-weighted upper keeps a nonnegative source fourth deficit but loses the cancellation against spectator components. Equations (PT23)–(PT25) show that even connectedness of the underlying graph and retention of its explicit negative term T do not restore a uniform \(A\) budget for that upper. Any further use of (PT8) must retain additional connected structure or subtract these spectator contributions before taking absolute values and summing squares.

No normalized derivative sign is inferred from a bare nonnegative coefficient expansion. No uniform positive-time observation remainder, scale-independent non-Gaussian signal, all-mesh limit, conformal covariance, or OS conclusion follows from this batch.

## 7. Development and review status

The coordinator proposed the source-first use of the six-point single-leg inequality and its conversion to (PT10); the energy contributor developed the exact tensor decomposition, trace norm identity, quantitative trace budget, connected path obstruction and matrix-positivity counterexample. These are development contributions, not independent reviews. The single-leg input itself is the already reviewed DL7, not a new unverified theorem or the disputed CJN lemma.

The endpoint contributor completed the [full nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch10-positive-thermal-review.md) of PT1–PT26 with PASS and no mathematical revision. The reviewed mathematical freeze is `753e126a2f5523a1d7c83637ab331149c932a28a268fbf4cb0f132c268617757`; the final update changes only this review-status metadata and the header. No numerical tests were used: all examples and constants above were derived and independently checked analytically. Only new B10 files are written; the B9 source and proof records remain unchanged.
