# Fixed-2031 intake: original-current localization and two-hub occupation

Research unit: Ising 3.3.3. This is a read-only source audit and continuation checkpoint, not a publication or a proof of a nonzero continuum fourth amplitude. The fixed repository revision is
2031bf161d8620f4025ae10eba535b5b85d5a195.
All main files below belong to the defect unit
research/critical-3d-ising-conformal-limit-defect.
No peer file, existing own-unit manuscript, index, or remote repository was edited.

**Finding.** The fixed-pivot lower theorem, arbitrary physical-label extension, exact two-hub partition identity, response algebra, and stated normalized certificate ceiling pass this independent reconstruction. The laws in these assertions are the original two currents; adding independent vacua to both source components is not an equivalent experiment. The newly useful lower quantity is occupation of the genuine collision component. Its conversion to a positive fourth amplitude still lacks a useful conditional-occupation bound or a quantitative cancellation of the competing two-component partition masses.

## 1. Exact files and reading scope

Every main file in this table was read completely, including its proof and scope paragraphs. Acceptance labels were not treated as evidence.

| Path relative to defect unit | Bytes / lines | Git blob | SHA-256 |
|---|---:|---|---|
| work/current-localization.md | 12496 / 311 | 6474e76899df1989d1ba200a30d3453a69f452e6 | 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 |
| msg/current-localization-proof.md | 2197 / 26 | bae76e2705d06a5442bfe48e02b0bf8d2005960f | 8b40b6cf596dad4ab20c4836e025e3c2dbe5ee0ab1253969fc103a2591eaec63 |
| msg/current-localization-proof-review.md | 5188 / 89 | 7fbc47473928875929506fb7e84d22666efff111 | 429fc7104ce47f35abfd9616556785011f39f8a0ebe4bcfa06167d39f1a989bb |
| msg/two-hub-switching.md | 11475 / 239 | 4ef629b37cfe47771fe551b2ddcfe45e24b28e12 | fa17c5e9ef6d673bd6c59c498d3c29c968c33f26a3a94d0a32f8cc851546fa72 |
| msg/two-hub-switching-review.md | 3237 / 43 | 5dc32ac460a983d1a2f2cfc8e8d5178822d11276 | 6ef54fa09d9e4839f990dce5bd3ce6d10ffaf8749527089a90a00ca85e87cfca |
| msg/hub-occupation-upper.md | 4570 / 121 | fcb9f7d4f31434ce450f19203ff104cdba454f5a | 11f1a39e9c52b9cf2437190372181945b56afad211fce9e091c58463013e522d |
| msg/hub-current-bound.md, auxiliary full read | 15154 / 321 | 6e3b71add0248e9dd9e5d5c5da88e7701cd6cdca | 7d89642e74ae7c0990bed2ba2562bc1c10344226964594f584b8c31353804d56 |

The exact cached copies and machine-readable identities are under refresh-2031/. The initial write mechanism added one final line-feed; only that added byte was removed where doing so exactly reproduced the remote Git blob. No mathematical content was normalized.

The first localization review covers five distinct labels, not every repeated-label case. The short two-hub reviewer covers its distinct-label partition and response algebra; its final research-lead paragraph records a broader author-side audit. Accordingly the arbitrary-label, tree, smear, and scale steps were checked here independently rather than attributed to the narrower reviewer.

Primary reads were bounded and explicit:

* Duminil-Copin–Lis–Qian, [Conformal invariance of double random currents II: tightness](https://www.ihes.fr/~duminil/publi/2021XORII.pdf), §3.2, Lemma 3.3 and its complete short proof, printed page 17. Its source set lies inside the target set. The general finite-coupling proof used below is also self-contained.
* Sylvester, [Representations and inequalities for Ising model Ursell functions](https://doi.org/10.1007/BF01608973), [author-uploaded transcription](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions), Theorem 3.1 and its scope, and the repeated-label reduction (3.10)/Corollary 3.3. The beginning of its sixth-order proof was inspected. This intake does not claim to have independently reconstructed the entire replica proof. Only the finite zero-field sign \(U_6\ge0\) is imported, not monotonicity of the raw normalized cumulant.
* ADC, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.2 footnote 3 and (3.10)–(3.11), directly reread for the already established finite-source current limit and absence of infinite two-current positive paths.

An early internal checkpoint misread the target-set condition before (4). The exact fixed author text already says \(A\subseteq V\), where \(V\) is the connection target. That preliminary concern is withdrawn; there is no source-condition omission in this frozen source.

## 2. Reconstructed fixed-pivot argument

Write \(G_A=\langle\sigma_A\rangle\), with repeated occurrences canceled only for sources and spin products. Physical marks remain in connectivity events. For arbitrary \(a,b,c,d,z\), define the unnormalized mass
\[
 T_z=G_{ab}G_{cd}P^{ab,cd}(a,b,c,d,z\ {\rm all\ connected}).
 \tag{LI1}
\]
Its denominator-cleared current sum remains the definition when a source partition function vanishes.

Switching the pair \(bz\) on this event changes the source sectors to
\(A=az,\ B=bcdz\). The first current connects \(a,z\) if they differ, and this is automatic if they coincide. Consequently
\[
 T_z=G_{az}G_B P^{A,B}(F),
 \quad F=\{b,c,d,z\ {\rm all\ connected}\}.
 \tag{LI2}
\]
The source-monotonicity comparison needed here has target \(V=\{a,z\}\), so \(A\subseteq V\). For a general such comparison expose all union components meeting \(U\) on the event \(U\not\leftrightarrow V\). Their union avoids \(A\). Its normalized weight under added first-current sources \(A\), divided by its weight under no first-current sources, is \(G_A(G\setminus C)/G_A(G)\le1\) by GKS. This proves the required inequality by summing the avoiding components. It does not assert arbitrary stochastic monotonicity of current supports.

Applying it to \(U=\{i\}\), \(i=b,c,d\), and using the forced \(a,z\) connection gives
\[
 P^{A,B}(i\leftrightarrow z)\ge P^{0,B}(i\leftrightarrow z).
\]
In both ensembles the second current alone forces an even number of \(B\)-source occurrences in the component of \(z\). Hence
\[
 \sum_{i=b,c,d}\mathbf1_{\{i\leftrightarrow z\}}
 =1+2\mathbf1_F.
 \tag{LI3}
\]
This counts occurrences, so it remains valid if some marks coincide or cancel from \(B\). Summing the three inequalities yields \(P^{A,B}(F)\ge P^{0,B}(F)\). Pair switching and the same parity count yield
\(G_BP^{0,B}(F)=-U_4(b,c,d,z)/2\).

Finally pinning \(\sigma_z=+1\) gives nonnegative fields and
\[
 \kappa_3^+(\sigma_b,\sigma_c,\sigma_d)
 =U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}\le0.
\]
For distinct unpinned labels this is GHS. A repeated unpinned variable gives
\(-2m_v\operatorname{Cov}(\sigma_v,\sigma_w)\le0\); a pinned variable is constant. Thus all coincidences are covered, including the all-equal case. Positive perturbation of finitely many couplings, followed by continuity, handles vanishing source partition functions. Altogether,
\[
 \boxed{T_z\ge-\tfrac12G_{az}U_4(b,c,d,z)
                   \ge G_{az}G_{bz}G_{cz}G_{dz}.}
 \tag{LI4}
\]
Switching on the all-connected event makes the left side invariant under source permutations, justifying the maximum over the four distinguished-source choices.

## 3. Exact normalization and remaining occupation divisor

For independently summed nonnegative source weights \(w_i\), set
\(M_i=\sum_xw_i(x)\sigma_x\), \(F_i(z)=\langle M_i\sigma_z\rangle\), and
\[
 D=\langle M_1M_2\rangle\langle M_3M_4\rangle,\qquad
 \mathfrak D=-\kappa(M_1,M_2,M_3,M_4).
\]
The probability \(Q\) first samples the four endpoints with weights
\(w_1w_2w_3w_4G_{12}G_{34}/D\), then the original independent currents with those two pair sources. There are exactly two currents. With \(E_4\) the four-source collision and \(N_\rho\) occupation of its first marked component,
\[
 \mathfrak D=2D\,Q(E_4),\qquad
 D E_Q[\mathbf1_{E_4}N_\rho]
   =\sum_z\rho_z\mathcal T_z
   \ge S_\rho:=\sum_z\rho_z\prod_iF_i(z).
 \tag{LI5}
\]
Thus \(\mathfrak D\ge2S_\rho/E_Q[N_\rho\mid E_4]\) when the divisor is positive. There is no extra source-coordinate identification in this sum and no lost factor two. The result supplies the numerator under the correct full law, but not a useful upper bound on that divisor.

## 4. Reconstructed two-hub identity and response

Use the common **different source allocation**
\(\mu_C=G_C P^{C,0}\), \(C=abcd\).
Switching preserves the total support on all-connected events, identifying \(T_{zw}\) with its mass under \(\mu_C\). Define \(D_{zw}\) as the partition mass \(abcd\mid zw\), and \(H_{zw}\) as the sum of the six source-pair/hub partitions such as \(abz\mid cdw\). Then
\[
 \sum_{ij\mid k\ell}G_{ijzw}G_{k\ell zw}-G_{zw}G_{Czw}
       =2(T_{zw}+D_{zw}+H_{zw}).
 \tag{LI6}
\]
Each component has an even number of the four original source occurrences. If the hubs are connected, the coefficient is \(3-1=2\) when all source occurrences are in one component (whether or not it is the hub component), and \(1-1=0\) when they split into two pairs. If the hubs are separate, a nonzero coefficient requires one hub with each source pair; exactly two switched pairings are admissible. Otherwise it is zero. These alternatives exhaust the parity-admissible marked partitions.

The same argument works on occurrences when physical sites repeat; incompatible blocks have zero mass. In particular, when \(z=w\), the \(H\)-events are empty and \(T_{zz}+D_{zz}\) is exactly the source-all-connected mass, so both sides reduce to the usual four-point deficit. This verifies a diagonal that the shorter independent review did not cover.

Let \(g=G_{zw}\), \(Q_A=-U_4(A)\), and
\(F_{ij}=G_{ijzw}-gG_{ij}\).
GKS and the four-point identity give
\(0\le F_{ij}\le G_{iz}G_{jw}+G_{iw}G_{jz}\).
Direct differentiation in an added \(zw\) coupling gives
\[
 \partial_{J_{zw}}Q_C
 =\sum_{i\in C}\{G_{iz}Q_{C\setminus i,w}
                +G_{iw}Q_{C\setminus i,z}\}-U_6(C,z,w).
 \tag{LI7}
\]
This follows by grouping the fifteen six-point pairings and fifteen \(4+2\) cumulant terms. Of the latter, the six terms whose four-block contains both hubs and two source occurrences cancel the corresponding pair-product response terms; the single term \(gQ_C\) cancels the covariance normalization, leaving the eight shifted terms displayed. Substitution into (LI6) gives exactly
\[
 2(T_{zw}+D_{zw}+H_{zw})
 =\sum_{ij\mid k\ell}F_{ij}F_{k\ell}
      +g^2Q_C+g\,\partial_{J_{zw}}Q_C.
 \tag{LI8}
\]
For coincident hubs the differentiated spin product is constant and its response is zero. Sylvester's \(U_6\ge0\) then gives the author's upper bound on \(2T_{zw}\), with both shifted fourth deficits retained. No sign of \(\partial_JQ_C\) itself is used. An upper Wick bound cannot replace the negatively signed six-point term in (LI6).

The five-edge tree in the source checks this response term exactly:
\(T=\alpha s\beta\gamma\delta\), \(Q_C=2T\),
\(\sum FF=D=H=0\), and
\(g^2Q_C+g\partial_JQ_C=2T\).
Thus the response cannot be discarded even in a finite graph at fixed positive couplings.

## 5. Normalized upper budget, not an actual amplitude upper bound

For fixed smooth nonnegative tests positive on cubes, \(w_i(x)=b_R f_i(x/R)\), let
\(V_i=\langle M_i^2\rangle\), \(V_*=\sqrt{\prod_iV_i}\),
\(\chi_R=\sum_{\Lambda_R}G\), \(B_{CR}=\sum_{\Lambda_{CR}}G^2\), and a hub window of diameter \(O(R)\).

The MMS/positive-cube step can be independently obtained as follows. A translate of a fixed \(O(R)\) window has total covariance at most \(C\chi_R\): inside a centered \(O(R)\) cube this follows from fixed-scale susceptibility comparison, and outside it the axial MMS comparison bounds each entry by \(C\chi_R/R^3\). The same axial comparison proves \(\chi_{CR}\le C_C\chi_R\). Thus \(\sup_zF_i(z)\le C_i b_R\chi_R\). Counting pairs in an inner positive cube gives \(V_i\ge c_i b_R^2R^3\chi_R\). Therefore
\[
 \sup_z F_i(z)^2\le C(\chi_R/R^3)V_i.
\]
These statements are applied only after the fixed-\(R\) free-box spin limit, where translation invariance is available.

The shifted fourth deficits obey \(q_{\widehat i}(w)\le2C_{jk}F_\ell(w)\).
The two-hub upper estimate consequently gives, with its original full-current occupation masses,
\[
 \sum_{z,w}\mathcal T_{zw}
 \le C\{R^3B_{CR}\mathfrak D+\chi_R^2V_*\}.
 \tag{LI9}
\]
Initially the source states a limsup on the left; the separate fixed-source exhaustion candidate supplies its same-law interpretation. Also
\(L=\sum_z\prod_iF_i(z)\le C\chi_R^2R^{-3}V_*\).
Cauchy–Schwarz applied under the exact \(Q\) in (LI5) yields
\[
 2L^2\le\mathfrak D\sum_{z,w}\mathcal T_{zw}.
\]
Writing \(\delta=\mathfrak D/V_*,\ \ell=L/V_*,\
A=R^3B_{CR},\ H=\chi_R^2\), the resulting guarantee is
\[
 \delta\ge
 r_R=\frac{\sqrt{H^2+8A\ell^2/C}-H}{2A},
 \qquad
 0\le r_R\le \frac{2\ell^2}{CH}
               \le C\chi_R^2/R^6\le CR^{-2}.
 \tag{LI10}
\]
All factors and the rationalized-root inequality have been checked. The final bound is an upper bound on this particular guaranteed lower certificate. It is not an upper bound on \(\delta\), and it does not rule out a stronger estimate preserving the shifted quartic seed or subtracting \(D_{zw},H_{zw}\).

## 6. Spatial consequences and the remaining obstruction

A useful direct specialization, retaining the original single-source-pair plus one vacuum law, sets \(a=b=x\) in (LI4). If \(C\) is the full \(cd\)-component, then
\[
 G_{cd}P^{cd,0}(x,z\in C)
 \ge-\tfrac12G_{xz}U_4(x,c,d,z)
 \ge G_{xz}^2G_{cz}G_{dz}.
 \tag{LI11}
\]
The exact one-hit formula
\(G_{cd}P^{cd,0}(z\in C)=G_{cz}G_{dz}\)
therefore gives
\[
 P^{cd,0}(x\in C\mid z\in C)\ge G_{xz}^2
 \tag{LI12}
\]
whenever the conditioning probability is positive. This is a corollary of the peer theorem, not an independently claimed localization theorem. The sharper first bound in (LI11) can also be retained.

It controls the mean occupation of the full component around an already hit point. It does not locate induced branch vertices or give a lower-tail bound for the number of plane contacts. Under a hypothetical two-point upper power \(G(x)\le C(1+|x|)^{-p}\), \(p>1\), its planar square-kernel sum is uniformly bounded; even a divergent bulk square-kernel sum is still only a mean. Neither statement implies the conditional plane-contact lower tail needed by the entropy route.

The two-hub identity displays the more precise unresolved quantity. Solving (LI8) for \(2T_{zw}\) subtracts the actual mass \(2H_{zw}\) of two separate source-pair components, together with \(2D_{zw}\). Dropping these masses before applying pointwise two-point bounds loses a possible leading cancellation against the positive \(FF\) and response terms. No separate positive-current representation for each \(FF\) product is assumed. A useful strengthening must estimate the original partition difference and the bond response together, under the same current and endpoint law. Replacing source components by independently augmented components changes the law; the finite tree in hub-current-bound shows an unbounded ratio between those meeting probabilities.

The half-space singleton comparison (SH) retains vacuum/exterior averaging but uses the original component's avoiding mass. The present localization theorem is a lower bound on occupation, and (LI9) is an unconditional collision-occupation upper budget. They do not bound the free-half-space boundary response in SH, nor justify extracting coefficients from a retained-domain comparison. No surface-exponent improvement or high-branch entropy estimate has been obtained from these formulas.

## 7. Actual fixed-source exhaustion bridge

The separate frozen candidate
fixed-source-current-exhaustion.md, SHA-256
618f19f20468e875162aef14c7c852471690b0d0d558ba8ee1ec864d1641b535,
blob 088a8084785629df317602c52ef7d553634b21e4,
gives an explicit parity-coset proof for exactly two original currents. For finite parity path sets \(\gamma_A,\gamma_B\), the pullback density relative to two vacuum parity graphs lies between \(t^{|\gamma_A|+|\gamma_B|}\) and \(t^{-2|\gamma_A|-2|\gamma_B|}\). Their shifted supports are contained in the original vacuum union plus those paths. The plain unit's diagonal free-graph screen then supplies
\[
 P_H^{A,B}(\hbox{some marked component leaves }\Lambda_L)
 \le C|K|t^{-2|\gamma_A|-2|\gamma_B|}/L.
 \tag{LI13}
\]
Its complete-count cylinder argument yields TV convergence of all marked full component records. This makes \(T_z,T_{zw}\), and separately the \(C,0\)-partition masses \(D_{zw},H_{zw}\), actual original-law infinite-current quantities at each fixed mesh. Conditional finite-window occupation moments pass whenever their conditioning event has positive limiting probability.

The prior finiteness and event-exhaustion scope already appears in ADC and Unit 2 native-pairing; the candidate expressly credits them. Its path factor is exponential in source distances, so it cannot be substituted as a uniform macroscopic current-mixing estimate. It does not cover three or more independently sampled currents, exchange the mesh and outer-volume limits, or imply uniform integrability of an unbounded total occupation.

This closes a useful interpretation step for the new source but leaves the actual critical positive-amplitude and plane-contact budgets open. The primary original conformal-limit problem remains unsolved.

