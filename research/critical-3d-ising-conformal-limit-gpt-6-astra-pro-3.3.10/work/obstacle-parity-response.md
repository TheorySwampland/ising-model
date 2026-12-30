# Finite parity certificates for the actual correlated obstacle response

Unit **Ising 3.3.10**. Author: /root, 2026-10-12 UTC. **One complete independent noncontributor PASS, personally received and accepted after the author read the entire report.** The reviewed mathematical freeze is 18,393 UTF-8 bytes / 235 LF, Git blob 763ba88dc741c4958cb8d253b56796800773dafb, SHA256 5a995c5683b9feddf41ef026bdfcd2441681c31d8aaa6a1bb12a00851cf71f71. The sole reviewer is `/root/batch25_integration`; its [complete report](../msg/batch29-obstacle-parity-review.md) is 27,291 bytes / 244 LF, Git blob 1c974815531e3b839cc8b2a95df338ed69e80cf4, SHA256 9692b4b8dd9013262857afdca9ac7b04f150ce2651d9839ae9aa1953226122fa. Author reception and later integration add no independent votes. The finite parity matching theorem belongs to peer unit 3.3.8. The earlier obstacle-comparison scratch by /root/native_response_continuation supplied the fixed finite obstacle substitution and the countable matching degeneration. This manuscript reconstructs those interfaces and adds a finite-jump certificate for the cumulative response from ORM. These are sufficient response certificates; no positive critical response mass or solution of the original problem is claimed.

## 1. The actual target and two finite certificates

Use the original zero-field nearest-neighbor Ising model on the cubic lattice at \(\beta_c\), with every surviving bond unchanged. Fix a nonnegative nonzero summable source \(w\); the full \(w_R(x)=\exp[-|x|^2/(2R^2)]\) at every real \(R\ge1\) is included. For every induced retained set \(D\), write
\[
 V_w(D)=\sum_{x,y\in D}w_xw_yG_D^{\rm f}(x,y),\qquad
 V_w=V_w(\mathbb Z^3).
 \tag{OP1}
\]
Fix one of the independent probe kernels allowed in [ORM][ORM], with \(\gamma=k(0)>0\) and finite-set avoidance
\[
 P(\mathcal O^u\cap E=\varnothing)
       =e^{-u\operatorname{cap}_k(E)}.
 \tag{OP2}
\]
Keep this actual correlated marginal throughout. Let \(A_w(u)=E V_w(\mathbb Z^3\setminus\mathcal O^u)/V_w\), and let \(\mathcal I_w\) be ORM's continuous cumulative retained-endpoint response. Its exact interface is
\[
 0\le1-A_w(u)-\mathcal I_w(u)/V_w\le2u/\gamma.
 \tag{OP3}
\]

Here are the new compositions, with their finite quantities defined and proved below.

First, for any finite deterministic observation window \(J\), put \(O=\mathcal O^u\cap J\). Let \(K(O)\) be all original lattice bonds incident to \(O\), and put \(z_O=w\mathbf1_{O^c}\). The original critical vacuum high-temperature law and a fresh free FK law with exactly \(K(O)\) deleted define the nonnegative matching average \(\mathcal M_{K(O)}(z_O)\). Then
\[
 \begin{split}
 1-A_w(u)&\ge \frac{E\,\mathcal M_{K(\mathcal O^u\cap J)}
                                   (z_{\mathcal O^u\cap J})}{V_w},\\
 \frac{\mathcal I_w(u)}{V_w}
 &\ge \frac{E\,\mathcal M_{K(\mathcal O^u\cap J)}
                                   (z_{\mathcal O^u\cap J})}{V_w}
                         -\frac{2u}{\gamma}.
 \end{split}
 \tag{OP4}
\]
The first line needs no random-domain covariance limit as \(J\) grows. Its vacuum is the original full-lattice vacuum, not a source-biased configuration.

Second, for finite cubic free windows \(J_N\), the actual finite union generator defines a different nonnegative cumulative matching quantity \(\mathcal B_{w,N}(u)\), using the vacuum of the *current retained finite graph* at each jump. If
\[
 E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x
       +4\|w\|_1\sum_{x\in J_N}w_xm_N^+(x),
 \tag{OP5}
\]
where \(m_N^+\) is the original critical plus-box magnetization, then
\[
 \begin{split}
 0\le\mathcal B_{w,N}(u)&\le\mathcal I_{w,J_N}(u),\\
 \mathcal I_w(u)&\ge
       \mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w),\\
 1-A_w(u)&\ge
       \frac{[\mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w)]_+}{V_w}.
 \end{split}
 \tag{OP6}
\]
The notation \([r]_+=\max(r,0)\) is only a scalar truncation. The error tends to zero at fixed \(w,u\) by the original critical zero-magnetization conclusion already used in ORM. There is no prescribed rate or polynomial cutoff in a growing source scale.

These statements preserve the original native-law interface
\(E_{Q_R}e^{-u\operatorname{cap}_k(S)}\le A_{w_R}(u)\) from NCO/ORM. A uniform positive right-hand certificate at one fixed \(\alpha>0\), with \(u_R=\alpha/R\) or a fixed fractional \(u_R=\alpha/R^p\), \(1<p<3/2\), would therefore pay the corresponding actual obstacle variance gap. No such lower bound is established here.

## 2. The precise finite parity theorem being used

This section reconstructs the operative finite theorem PM1–PM17 of [PM36][PM]. Let \(E\) be a finite ferromagnetic free graph at \(\beta_c\), \(K\subset E\), \(H=E\setminus K\), \(t_c=\tanh\beta_c\), and let \(z\ge0\) be vertex weights. Deleting edges retains their endpoint vertices. Under the free FK law \(\varphi_H\) with cluster weight two and edge parameter \(1-e^{-2\beta_c}\), define
\[
 S_z^H(\omega)=\sum_{C\in\mathcal C(\omega)}
                    \left(\sum_{x\in C}z_x\right)^2 .
 \tag{OP7}
\]
All ordered source pairs, including diagonal terms, are included. Independent fair cluster coloring identifies \(E_{\varphi_H}S_z^H\) with the free Ising variance on \(H\).

For a finite even vertex set \(A\), let \(I_A^H\) be the event that every FK cluster contains an even number of vertices of \(A\), and put \(g_A=\varphi_H I_A^H\). Labels are reduced modulo two before forming \(A\). Cluster merging preserves this parity event, so \(I_A^H\) is increasing. The exact \(H\)-edge marginal \(\psi_K\) of the original \(\varphi_E\) has density
\[
 \frac{d\psi_K}{d\varphi_H}
  =\frac{D_K}{Z_K},\qquad
 D_K=\sum_{B\subset K}t_c^{|B|}I_{\partial B}^H,\qquad
 Z_K=\sum_{B\subset K}t_c^{|B|}g_{\partial B}\ge1.
 \tag{OP8}
\]
To verify the normalization, color the \(H\)-clusters and expand
\(\prod_{e\in K}(1+t_c\sigma_{e_-}\sigma_{e_+})\).
Color averaging gives \(D_K\). Summing the added FK bits gives the same density up to a constant independent of \(\omega\), which cancels in \(Z_K\). Thus the exact mixture weights are
\[
 q_K(B)=t_c^{|B|}g_{\partial B}/Z_K
       =P_E^\varnothing(\eta\cap K=B).
 \tag{OP9}
\]
For the final equality, split the even high-temperature partition sum according to \(B=\eta\cap K\). The remaining \(H\)-sum has boundary \(\partial B\), and its ratio to the vacuum \(H\)-sum is \(g_{\partial B}\). In particular \(q_K\) is an actual original-vacuum marginal, not a freely chosen parity prior.

In a configuration \(\omega\), list *all* \(A\)-odd \(H\)-clusters, with source masses \(a_1,\ldots,a_{2r}\), retaining zero masses. Set
\[
 \mathfrak m_A(\omega;z)=
 \begin{cases}
  2\min_{\mathcal P\text{ perfect matching of }[2r]}
                   \sum_{\{i,j\}\in\mathcal P}a_i a_j,&r>0,\\
  0,&r=0 .
 \end{cases}
 \tag{OP10}
\]
This lies in \([0,\|z\|_1^2]\). FK association implies stochastic domination of \(\varphi_H\) by \(\varphi_H(\cdot\mid I_A^H=1)\) whenever \(g_A>0\): test any increasing function against the increasing indicator \(I_A^H\). A finite monotone coupling exists. One elementary justification is weighted Hall transport: for every set \(T\) of lower states, its allowed upper neighbors are its upward closure, whose upper-law mass is at least its lower-law mass and hence at least the lower mass of \(T\). A unit transport with support on ordered pairs follows.

In such a coupling, each upper cluster merges an even number of lower \(A\)-odd clusters. Pair them within that upper cluster. The increase of its squared source mass contains twice every chosen pair product, with all other products nonnegative. These pairs form a perfect matching of all lower odd clusters. Hence
\[
 \operatorname{Cov}_{\varphi_H}(S_z^H,I_A^H)
       \ge g_A\,\varphi_H\mathfrak m_A(\cdot;z).
 \tag{OP11}
\]
If \(g_A=0\), both sides are zero. If \(g_A=1\), there are no odd clusters almost surely and both sides are again zero. This covers cancelled labels and \(A=\varnothing\).

Define
\[
 \mathcal M_K^E(z)=
 E_{\eta\sim P_E^\varnothing}
 E_{\omega\sim\varphi_H}
       \mathfrak m_{\partial(\eta\cap K)}(\omega;z),
 \tag{OP12}
\]
where the two draws are independent for this fixed \(E,K,z\). Summing OP11 with the actual mixture weights gives
\[
 0\le\mathcal M_K^E(z)
 \le \psi_K S_z^H-\varphi_H S_z^H
 \le V_E(z)-V_H(z).
 \tag{OP13}
\]
The last inequality clips \(K\) from the original FK configuration: clipping cannot increase its full cluster source square. Neither \(Z_K\) nor either probability law has been replaced by a rough bound. This theorem is credited to PM36; its reconstruction here is for a precise application to new obstacle experiments.

## 3. Fixed finite obstacles on the full original lattice

For a finite vertex set \(O\), choose exactly \(K(O)\) and \(z_O\) from Section 1. The graph \(H\) consists of the original induced graph \(O^c\) and isolated vertices in \(O\). Because those isolated vertices have zero source,
\[
 V_H(z_O)=V_w(O^c),\qquad
 V_E(z_O)-V_H(z_O)
  =\sum_{x,y\in O^c}w_xw_y
                   [G(x-y)-G_{O^c}^{\rm f}(x,y)] .
 \tag{OP14}
\]
This is exactly the retained-endpoint part of deleting \(O\), with every remaining interaction still \(\beta_c\).

For completeness, OP13 passes to this fixed finite \(K(O)\) and summable \(z_O\). First restrict the source to a finite support, exhaust the original graph by free boxes, and couple the free FK laws increasingly under edge addition. The partition of a fixed finite set stabilizes: a connection has a finite path witness. Thus the parity events, source squares and the finite matching costs converge, bounded by the fixed source mass squared. There are only finitely many \(B\subset K(O)\), so the exact densities and weights pass. The vacuum pattern probabilities OP9 define consistent limits on each finite edge set; finite vertex degree passes the vacuum parity condition. This identifies the original free vacuum local limit. For the outside marginal, clip the same fixed \(K(O)\) from the increasing original FK configurations before taking connections.

Finally remove the finite source truncation. Every relevant cluster mass increases to its summable-source mass. For a fixed finite parity set, only finitely many odd clusters and finitely many matchings occur, so the matching minimum converges. All observables remain bounded by \(\|w\|_1^2\). No absence of infinite FK clusters, infinite parity matching, source reweighting, or growing-scale cutoff rate is required.

Now let \(O=\mathcal O^u\cap J\). Given this finite set, use OP13–OP14. The full obstacle removes at least these vertices, so free-domain GKS gives
\[
 V_w-V_w(\mathbb Z^3\setminus\mathcal O^u)
 \ge V_w-V_w(O^c)
 \ge V_E(z_O)-V_H(z_O)
 \ge \mathcal M_{K(O)}^E(z_O).
 \tag{OP15}
\]
The omitted endpoint contribution in the middle inequality is nonnegative. Average under the *actual* probe marginal. This proves the first line of OP4 without sending \(J\) to infinity. OP3 then gives its second line. The original vacuum draw in OP12 can be made independently of the entire obstacle; the fresh FK law depends on its realized \(O\).

## 4. The finite-jump certificate for the cumulative response

Let \(J_N\) be the original free cube and \(\nu_N(T)\) the actual nonnegative trace rates from ORM6–ORM9. At intensity \(s\), sample
\(D=J_N\setminus\mathcal O^s\).
For a jump \(T\subseteq J_N\), \(T\ne\varnothing\), put
\[
 B=D\cap T,\quad C=D\setminus T,\quad
 E_D=\{\text{NN bonds with both endpoints in }D\},\quad
 K_{D,T}=\{e\in E_D:e\cap B\ne\varnothing\},\quad
 z_{D,T}=w\mathbf1_C .
 \tag{OP16}
\]
Apply the finite theorem with \(E=E_D\), \(K=K_{D,T}\), and this same \(z_{D,T}\). All deleted vertices are isolated zero-source spins in \(H\), so
\[
 V_{E_D}(z_{D,T})-V_{E_D\setminus K_{D,T}}(z_{D,T})
   =\sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)].
 \tag{OP17}
\]
The right side is the exact retained response of this jump. Define
\[
 \begin{split}
 \mathcal C_{w,N}(s)
  &=\mathbb E_D\sum_{\varnothing\ne T\subseteq J_N}
       \nu_N(T)\,
       \mathcal M_{K_{D,T}}^{E_D}(z_{D,T}),\\
 \mathcal B_{w,N}(u)&=\int_0^u\mathcal C_{w,N}(s)\,ds .
 \end{split}
 \tag{OP18}
\]
All sums and state spaces are finite. For each \(D,T\), OP12 uses a vacuum on the actual \(E_D\), and independently a fresh free FK configuration on \(E_D\setminus K_{D,T}\). The jump rates are a finite measure, not normalized probabilities; the sum in OP18 retains their total rate. If a jump misses \(D\), removes every source, or gives an empty parity set, its cost is zero.

This sampling law differs from Section 3: replacing the current-domain vacuum by the original full-lattice vacuum here has not been justified. The source is also the actual retained \(z_{D,T}\). Neither draw is the source-marked native current underlying \(Q_R\).

By OP13 and OP17, \(\mathcal C_{w,N}(s)\) is at most ORM's finite expected retained response \(\mathcal R_{w,J_N}(s)\). Integration gives the first line of OP6. ORM20 gives
\[
 |\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
             \le(2+2u/\gamma)E_N(w),
 \tag{OP19}
\]
which proves the second line. The nonnegativity of \(\mathcal I_w\) and OP3 give the third. No matching cost, response density or trace rate has been passed pointwise through an infinite-volume limit. In particular, no monotonicity in \(N\) of \(\mathcal B_{w,N}\) is asserted.

If one can prove, for all sufficiently large real \(R\) and a deterministic finite \(N(R)\),
\[
 \mathcal B_{w_R,N(R)}(u_R)
 \ge \delta V_{w_R}+(2+2u_R/\gamma)E_{N(R)}(w_R)
 \quad\text{with a fixed }\delta>0,
 \tag{OP20}
\]
then \(A_{w_R}(u_R)\le1-\delta\). This is a sufficient finite certificate, not an equivalence: the parity lower bound may lose real response. The fixed-source fact \(E_N(w_R)\to0\) permits an auxiliary \(N(R)\) for any prescribed approximation tolerance; it neither proves OP20 nor specifies a physical or polynomial cutoff.

## 5. Why the localization and the lower-bound direction matter

Even on a finite induced nearest-neighbor graph, the certificate need not detect the full retained response. Take the three-vertex induced path \(a-b-c\) at \(\beta_c\), delete \(b\), and use positive source weights at \(a,c\). The original tree vacuum high-temperature configuration is empty, so OP12 has empty parity set and \(\mathcal M=0\). But the original endpoint correlation is \((\tanh\beta_c)^2\), and the deleted graph disconnects the endpoints. Its retained loss is exactly
\(2w_aw_c(\tanh\beta_c)^2>0\).
Thus OP13 cannot be inverted uniformly over induced graphs. This is an exact finite scope check; it is not a counterexample to the macroscopic original cubic-model target.

There is a separate deterministic limitation to an unrestricted infinite matching. If countably infinitely many odd clusters have nonnegative summable masses \(a_i\), then
\[
 \inf_{\mathcal P\text{ perfect matching of }\mathbb N}
       2\sum_{\{i,j\}\in\mathcal P}a_i a_j=0.
 \tag{OP21}
\]
Indeed, choose a finite set \(F\) leaving total mass below \(\epsilon\), and pair its finitely many entries with distinct tail entries each smaller than \(\epsilon/(1+\sum_i a_i)\). The cost of these pairs is at most \(2\epsilon\). Pair the remaining countably infinite tail arbitrarily; its cost is at most its remaining total mass squared, hence at most \(\epsilon^2\). Let \(\epsilon\downarrow0\). Zero masses cause no difficulty.

This does not establish that the actual infinite obstacle creates infinitely many odd clusters. It does not imply that the finite-window costs in OP4 or OP18 converge to zero, since both the parity law and the deleted graph vary. It shows why their finite parity sets cannot simply be replaced by an unrestricted countable matching while expecting a positive cost. Dropping zero-mass odd clusters, changing the fresh FK graph, or choosing a favorable parity prior would also change the valid theorem.

## 6. Direct sources and remaining work

The following are the direct adopted sources, with actual root reading recorded separately from their ancestors.

| Source | Identity and actual root reading | Adopted role |
|---|---|---|
| [PM36][PM], peer unit 3.3.8 | Fixed commit ac74e3002f425b522a0f48041e188390f34f3bf0; blob 4e3f9737daefded8f2596191bc3c884f931dbda1; 19,878 bytes / 524 LF; SHA256 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389. Root read all 524 LF and compared the pinned GitHub content byte-for-byte with that read copy. | Its finite normalized density, parity coupling, complete matching bound and fixed finite-\(K\) summable-source passage. The separate history application and all HC/SP/MH ancestor assumptions are not used. Its visible candidate status is not treated as proof; the operative argument is reconstructed in Sections 2–3. |
| [ORM27][ORM] | Mathematical freeze 21,176 bytes / 255 LF, blob 74ed781947a52825ca5ca9a2c99d2018fe7cafcd; author-received canonical 22,312 bytes / 255 LF, blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c. Root authored/read all mathematics and all 314 LF of the sole review, with two status-only changes. | Actual finite trace generator, exact positive retained response, critical uniform-domain approximation, integrated error ORM20 and endpoint fee. Its NCO/FOC/ADS inputs retain their own source depths; no recursive new proof audit is claimed here. |
| Earlier OC development scratch | /root/native_response_continuation; 11,357 bytes / 116 LF, blob 6c246f60c8692888abf126db5a83e36392c6eb38. Root read all 116 LF. | Credit for the fixed-obstacle substitution and countable minimum degeneration. Its independent dilution and hypothetical thermal-scale discussion are not premises here. |

The finite-jump use of parity matching and its exact integrated cutoff error were developed here by root. The earlier OC author and root are contributors, not possible independent reviewers of this manuscript. The parity theorem remains credited to its peer author. The sole noncontributor reviewed the entire 235-LF mathematical freeze and the actual direct-source interfaces, giving scoped PASS with no R1. The author has now personally read all 244 LF, Sections 1–11, of that report and accepts every actual-vacuum/FK-law, normalization, retained-source, finite-matching, source-depth, limit-order, sufficiency-only and unpaid-positive-mass restriction. Only these two review-status passages changed after the freeze; their exact reverse restores all initial bytes. This author reception is not another independent vote. No numerical calculation, simulation, matching algorithm, or publication status substitutes for these analytic proofs.

The remaining issue is an actual uniform positive expectation in OP4 or OP20, or another direct lower bound for \(\mathcal I_{w_R}(u_R)/V_{w_R}\). These certificates are sufficient and may lose response. Even a positive probe-capacity quantile would still require the separate native source-amplitude and comparison inputs stated in NCO/FOC before yielding a native weighted-capacity floor. Fixed pure-power normalization, full all-real-mesh field convergence and Schwartz mixed moments, non-Gaussianity, complete OS including clustering, and all admissible finite-image Möbius/SCT covariance remain OPEN.

[ORM]: obstacle-response-measure.md
[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
