# Shared-root source splitting, original mass windows, and a connected obstruction

2026-10-08 UTC. Ising 3.3.4, batch 17. Author: native17. **Complete author manuscript; separate nonauthor review pending.** Fixed research checkpoint: 49750f735354bbf8060266fbb64bbda159d47dee. The original fixed-power, full-real-mesh, non-Gaussian conformal-limit problem remains open.

This note reconstructs the source-plus-vacuum results of peer DE from its complete main and complete review, then gives an exact change of law when that component visits a specified vertex. The new law consists of two independently sampled original sourced currents sharing that vertex. A double-vacuum record gives exact avoidance densities for both laws and a two-sided hitting comparison. In particular, it produces a lower two-visit chain, a stronger upper chain with a diagonal correction, and a uniform second mass moment of 10 for the actual shared-root two-sourced union.

A second result gives strictly positive original mass windows for complete Gaussian sources, including moving roots in a fixed source-scale ball, at every real scale without SQ. These windows concern the specified source-plus-vacuum or shared-root law. They do not give lower mass for an individual native odd component. The last sections state an actual two-native-intersection lower certificate for the old CP cost and prove a connected fixed-coupling example where even a positive native mass mean and bounded third moments coexist with a vanishing original CP mean. This keeps the missing spatial meeting estimate separate from a mass-tail estimate.

## 1. Three precisely specified current laws

Let H be a finite graph with finite nonnegative pair couplings J. All induced graphs have free boundary and retained original couplings. Put
\[
 Z_A(H)=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},
 \qquad G_H(x,y)=Z_{x\triangle y}(H)/Z_0(H),
 \qquad X=\sum_xw_x\sigma_x,\quad Y=\sum_xv_x\sigma_x,
\]
\[
 F_k^X=E[X\sigma_k],\qquad F_k^Y=E[Y\sigma_k],
 \qquad V_{XY}=E[XY]>0,\qquad w,v\ge0.
 \tag{SR1}
\]

The sources need not coincide. A repeated pair cancels its parity source, but its physical root is retained. A graph with zero source response is never divided by that response.

Write \(\mathcal Q_{XY}\) for DE's ORIGINAL source-plus-vacuum law: choose ordered marks \((x,y)\) with probability \(w_xv_yG_H(x,y)/V_{XY}\), take independent original currents with boundaries \(x\triangle y\) and empty, and retain their complete positive-union component C containing the marks. This has raw component mass
\[
 \mathcal Q_{XY}(C)
 =\frac{\sum_{x,y}w_xv_yW_{xy}(C)\,Z_0(H\setminus C)^2}
        {V_{XY}Z_0(H)^2}.
 \tag{SR2}
\]

Here \(W_{xy}(C)\) is the connected internal weight, with both crossing currents zero. For \(F_k^X>0\), \(\mathcal Q_{X,k}\) is the same source-plus-vacuum experiment with the second physical mark fixed at k: its partner law is \(w_xG_H(x,k)/F_k^X\).

Define a third law \(\mathcal R_{XY}^{\,k}\), when \(F_k^XF_k^Y>0\). Independently choose x and y with densities
\[
 \frac{w_xG_H(x,k)}{F_k^X},
 \qquad
 \frac{v_yG_H(y,k)}{F_k^Y},
\]
then independently sample the ORIGINAL currents of boundaries \(x\triangle k\) and \(y\triangle k\). Retain their full positive-union component K containing the common physical root k. There is no extra vacuum in this third experiment. The two currents can connect through unmarked components, so K is not replaced by the union of their two individually rooted odd components.

The denominators \(V_{XY}\) and \(F_k^XF_k^Y\) belong to these explicitly defined auxiliary laws. They are never substituted for the \(V_f^2\) denominator of CP's original two-pair law \(Q_f\). In particular, a positive result under \(\mathcal R_{XX}^{\,k}\) is not a positive unconditioned four-point amplitude.

## 2. Exact conditional visit law

For every nonnegative function \(\Psi\) of the complete total-current component and its total counts,
\[
 \boxed{\quad
 E_{\mathcal Q_{XY}}\!\left[\mathbf1_{\{k\in C\}}\Psi(C)\right]
 =\frac{F_k^XF_k^Y}{V_{XY}}\,
 E_{\mathcal R_{XY}^{\,k}}\Psi(K).
 \quad}
 \tag{SR3}
\]
Consequently
\[
 \mathcal Q_{XY}(k\in C)=\frac{F_k^XF_k^Y}{V_{XY}},
 \qquad
 \mathcal L_{\mathcal Q_{XY}}(C\mid k\in C)
 =\mathcal L_{\mathcal R_{XY}^{\,k}}(K).
 \tag{SR4}
\]

To prove this, fix x and y before normalizing their source channel. The switching lemma on labelled links gives
\[
 Z_{x\triangle y}Z_0\,
 E^{x\triangle y,0}
 [\mathbf1_{\{x\leftrightarrow k\}}\Psi(n_1+n_2)]
 =
 Z_{x\triangle k}Z_{y\triangle k}\,
 E^{x\triangle k,y\triangle k}\Psi(n_1+n_2).
 \tag{SR5}
\]
The switched currents put x, y and k in the same positive component automatically. The component of x on the left is therefore exactly the component of k on the right, with the same total edge counts and zero crossing counts. Multiplying by \(w_xv_y/(V_{XY}Z_0^2)\) and summing gives SR3. No original source normalizer is kept fixed while its source changes.

This also covers \(x=y\), \(x=k\), \(y=k\), and all marks equal. For example \(x=y\ne k\) is the usual double-vacuum connection identity with switched boundaries \(x\triangle k,x\triangle k\). If \(F_k^XF_k^Y=0\), the undivided left side is zero, and no conditional law is asserted. The identity concerns total components and counts; the original color allocation is replaced by the exact switched allocation, not asserted to stay unchanged.

## 3. One double-vacuum record compares three avoidance probabilities

Fix any deterministic vertex set B. Under an ORIGINAL double vacuum on H, reveal every complete component meeting B, with all internal colored counts and both zero crossing counts. Let U be their vertex union and \(D=H\setminus U\). Define
\[
 a_B=\frac{F_k^{X,D}}{F_k^{X,H}},\qquad
 b_B=\frac{F_k^{Y,D}}{F_k^{Y,H}},
 \qquad F_k^{X,D}=0\ \text{if }k\notin D.
 \tag{SR6}
\]
Every surviving source is its restriction to D. GKS gives \(0\le a_B,b_B\le1\). These variables are defined under the same double-vacuum B-record law. In particular, they are both zero when the exposed components contain k.

The exact avoidance identities are
\[
 \boxed{\quad
 \mathcal Q_{X,k}(C\cap B=\varnothing)=E^{00}a_B,\qquad
 \mathcal Q_{Y,k}(C\cap B=\varnothing)=E^{00}b_B,
 \qquad
 \mathcal R_{XY}^{\,k}(K\cap B=\varnothing)=E^{00}(a_Bb_B).
 \quad}
 \tag{SR7}
\]

Here is the record calculation, including the endpoint mixture. On avoidance, k and each of its partners lie in D; every exposed B-component is source-free. Its recorded internal factor and zero crossing conditions are exactly those of the double vacuum. The double-vacuum exterior has partition \(Z_0(D)^2\). Replacing its first current by the source mixture attached to k multiplies that exterior mass by \(F_k^{X,D}\), while the original normalization contributes \(1/F_k^{X,H}\). Replacing the second by its independently chosen Y-partner contributes the second ratio. Summing every complete B-record proves SR7. An exposed component with a physical source partner would also contain k and violate avoidance, so no omitted endpoint term remains. Repeated partners equal to k remain in D on avoidance and are included in the same source sum.

Let \(h_X(B),h_Y(B),h_{XY}(B)\) be the three corresponding hitting probabilities. Pointwise \(ab\le\min(a,b)\) and \(1-ab\le(1-a)+(1-b)\), so
\[
 \boxed{\qquad
 \max\{h_X(B),h_Y(B)\}
 \le h_{XY}(B)
 \le \min\{1,h_X(B)+h_Y(B)\}.
 \qquad}
 \tag{SR8}
\]
For equal sources, Cauchy--Schwarz in SR7 gives the stronger comparison
\[
 \boxed{\qquad
 h_X(B)\le h_{XX}(B)\le 2h_X(B)-h_X(B)^2.
 \qquad}
 \tag{SR9}
\]

This is a comparison of the probabilities of hitting each deterministic set. It is not asserted to be stochastic domination for every increasing function of a random component. Inclusion-exclusion of several hitting inequalities need not preserve an inequality for a multi-visit event. Nor is there a coupling of the two whole random sets claimed here.

One optional consequence requires only independent queries. For \(q_i\ge0\), put \(m(C)=\sum_{i\in C}q_i\), and independently select B with per-vertex probability \(1-e^{-tq_i}\). Averaging SR7 and applying Cauchy--Schwarz once more over B gives
\[
 \left(E_{\mathcal Q_{X,k}}e^{-tm}\right)^2
 \le E_{\mathcal R_{XX}^{\,k}}e^{-tm}
 \le E_{\mathcal Q_{X,k}}e^{-tm},
 \qquad t\ge0.
 \tag{SR10}
\]
No analogous comparison of all integer moments is inferred by differentiating inequalities with different first derivatives.

## 4. Lower two-visit chains, repeated sites, and a corrected upper chain

The one-visit identity in SR4, with the second source fixed at k, gives
\(\mathcal Q_{X,k}(i\in C)=F_i^XG_H(i,k)/F_k^X\).
Apply SR8 to \(B=\{i\}\), then use SR3. For every i and k, including i=k,
\[
 \boxed{\quad
 \frac{G_{ik}}{V_{XY}}
       \max\{F_i^XF_k^Y,F_k^XF_i^Y\}
 \le \mathcal Q_{XY}(i,k\in C)
 \le \frac{G_{ik}}{V_{XY}}
       (F_i^XF_k^Y+F_k^XF_i^Y).
 \quad}
 \tag{SR11}
\]
The upper side is the already known DE two-visit upper bound. The lower side follows from the shared-root record calculation above. If a required response vanishes, both sides follow from the undivided zero identity and GKS; there is no division by a zero response.

For \(Y=X\), write \(F=F^X,V=V_{XX}\). SR9, followed by its version with i and k interchanged, yields
\[
 \boxed{\quad
 \frac{F_iF_kG_{ik}}V
 \le A_{ik}:=\mathcal Q_{XX}(i,k\in C)
 \le
 \frac{2F_iF_kG_{ik}
             -\max(F_i^2,F_k^2)G_{ik}^2}{V}.
 \quad}
 \tag{SR12}
\]
When i=k all three displayed quantities equal \(F_i^2/V\). The nonnegative upper expression is proved by its probability derivation, not by an inverse-covariance argument.

DE's exact two-visit identity says
\[
 A_{ik}+E_{\mathcal Q_{XX}} B_C(i,k)^2
       =2F_iF_kG_{ik}/V,\qquad
 B_C(i,k)=G_H(i,k)-G_{H\setminus C}(i,k).
\]
Thus SR12 also gives
\[
 \frac{\max(F_i^2,F_k^2)G_{ik}^2}{V}
 \le E_{\mathcal Q_{XX}}B_C(i,k)^2
 \le\frac{F_iF_kG_{ik}}V.
 \tag{SR13}
\]
The deleted covariance is zero at deleted coordinates. No positive semidefiniteness of its difference matrix is used.

For any \(q\ge0\), summing the lower side of SR12 gives a mass lower bound in the SAME original law:
\[
 E_{\mathcal Q_{XX}}m^2\ge\frac{\Phi_2}{V},
 \qquad
 \Phi_2=F^{\mathsf T}D_qGD_qF.
 \tag{SR14}
\]
The corresponding upper bound \(2\Phi_2/V\) is DE's known second-moment bound, sharpened here by the summed explicit subtraction in SR12.

## 5. A uniform second mass moment for two actual sourced currents with one root

Assume the positive profile condition
\[
 T_qF\le LF\quad\hbox{componentwise},\qquad T_q=GD_q,\qquad L\ge0.
 \tag{SR15}
\]
It is only imposed on the source X used by both rooted currents. For every k with \(F_k>0\), set
\(a_k=(T_qF)_k\), \(b_k=(T_q^2F)_k\). Then
\[
 \boxed{\quad
 \frac{a_k}{F_k}
 \le E_{\mathcal R_{XX}^{\,k}}m
 \le2\frac{a_k}{F_k}\le2L,
 \qquad
 E_{\mathcal R_{XX}^{\,k}}m^2
 \le2\left(\frac{a_k}{F_k}\right)^2
       +8\frac{b_k}{F_k}
 \le10L^2.
 \quad}
 \tag{SR16}
\]

The first line is SR9 applied to singletons and summed against q. For the second, use the fully read DE17 pointwise third-visit identity, dropping only its nonnegative deletion terms:
\[
 V\,\mathcal Q_{XX}(i,j,k\in C)
 \le2\{F_iF_jG_{ik}G_{jk}
       +F_iF_kG_{ij}G_{jk}
       +F_jF_kG_{ij}G_{ik}\}
       +U_X(i,j,k)^2,
 \tag{SR17}
\]
where \(U_X=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)\ge0\).
By SR3 the left side, divided by \(F_k^2\), is the actual shared-root two-visit probability. Summing \(q_iq_j\), the three chain terms give exactly
\(2a_k^2/F_k^2+4b_k/F_k\).
DE18 supplies both \(U_X\le2F_kG_{ij}\) and \(U_X\le2F_iG_{jk}\), so
\[
 \sum_{i,j}q_iq_jU_X(i,j,k)^2
 \le4F_k\sum_{i,j}q_iq_jF_iG_{ij}G_{jk}
 =4F_kb_k.
 \tag{SR18}
\]
This is the remaining \(4b_k/F_k\). Positivity of \(T_q\) and SR15 imply \(a_k\le LF_k\), \(b_k\le L^2F_k\). Every sum includes i=j and coincidences with k; DE's repeated-label identity is essential and was not discarded.

For the original Gaussian rate \(q_{R,i}=w_R(i)/\lambda_R\), DE proves \(G_HD_qF_H\le F_H\) in EVERY finite induced deletion graph H, using the original undeleted \(\lambda_R\). Hence SR16 gives actual shared-root bounds \((2,10)\), uniform in H, its finite holes, R and k. There is no exceptional small-response root: the response cancels through the explicitly written profile inequalities.

This is a second moment of the COMPLETE positive union of the two sourced currents. It is not just the sum of two individually rooted native masses. It is also not a second moment of a four-distinct-mark component conditioned on collision, nor the old collision-law full-cloud budget. No uniform third moment for this new shared-root union is asserted.

## 6. Complete Gaussian sources give all-real positive mass windows

Now use the prescribed infinite critical free state on \(\mathbb Z^d\), with d=3 for the original task. The following deterministic Gaussian comparisons use only its translation-invariant, nonnegative, positive-definite covariance G. For every real R>0 put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 F_R=G*w_R,\quad \lambda_R=F_R(0),\quad
 W_R=\sum_xw_R(x),\quad q_R=w_R/\lambda_R .
 \tag{SR19}
\]
The source and rate are the complete original ones.

Symmetry \(G(z)=G(-z)\) gives a useful lower potential bound:
\[
 F_R(x)
 =w_R(x)\sum_zG(z)w_R(z)\cosh(x\cdot z/R^2)
 \ge w_R(x)\lambda_R.
 \tag{SR20}
\]
The upper bound \(F_R(x)\le\lambda_R\) is the existing positive-spectral-measure argument used in DE/GN. It does not require \(G\in\ell^1\).

For \(0<r\le R\), Poisson summation gives
\[
 \widehat w_r(\theta)
 =(2\pi)^{d/2}r^d
   \sum_{\ell\in\mathbb Z^d}
       e^{-r^2|\theta+2\pi\ell|^2/2}
 \ge (r/R)^d\widehat w_R(\theta).
\]
Integrate against the positive spectral measure of G, or evaluate at \(\theta=0\) for the source sum. Thus
\[
 \lambda_r\ge(r/R)^d\lambda_R,\qquad
 W_r\ge(r/R)^dW_R.
 \tag{SR21}
\]
These are exact inequalities for all positive real radii. They do not assert a susceptibility exponent. In particular the dimensional factor at \(r=R/\sqrt2\) is \(2^{-d/2}\).

Write \(V_R=\sum_xw_R(x)F_R(x)\). DE's first-mass identity and Cauchy--Schwarz in the positive w-weight give
\[
 \begin{split}
 E_{\mathcal Q_{X_RX_R}}q_R(C)
 &=\frac{\sum_xw_R(x)F_R(x)^2}{\lambda_RV_R}
 \ge\frac{V_R}{\lambda_RW_R}\\
 &\ge\frac{W_{R/\sqrt2}}{W_R}
 \ge 2^{-d/2}.
 \end{split}
 \tag{SR22}
\]
The second inequality uses SR20. This lower bound and DE's upper bounds \((1,2,10)\) hold for the original full source-plus-vacuum law at each real \(R\ge1\).

There is also a uniform statement for a moving root. The exact first moment under \(\mathcal Q_{X_R,k}\) is
\[
 E_{\mathcal Q_{X_R,k}}q_R(C)
 =\frac{\sum_iG(k,i)w_R(i)F_R(i)}
        {\lambda_RF_R(k)}
 \ge\frac{F_{R/\sqrt2}(k)}{F_R(k)}
 \ge 2^{-d/2}e^{-|k|^2/R^2}.
 \tag{SR23}
\]
Therefore if \(|k|\le AR\), let \(a_A=2^{-d/2}e^{-A^2}\). The same lower bound \(a_A\) holds under the shared-root law \(\mathcal R_{X_RX_R}^{\,k}\), by SR16. This is uniform in all lattice roots in that deterministic ball, including roots not at a predetermined macroscopic point. It does not give a uniform lower bound in a punctured graph: translation invariance and the Gaussian convolution in SR20 were used in the original full state.

For clarity, the resulting positive windows can be made fully explicit. If M is the mass under \(\mathcal Q_{X_RX_R}\), use \(a=2^{-d/2}\); under \(\mathcal Q_{X_R,k}\) in the stated root ball, use \(a=a_A\). Paley--Zygmund and DE's third-moment tail give
\[
 \boxed{\qquad
 P\left\{\frac a2\le M\le(160/a^2)^{1/3}\right\}
 \ge\frac{a^2}{16}.
 \qquad}
 \tag{SR24}
\]
Indeed \(P(M\ge a/2)\ge a^2/8\) because \(EM^2\le2\), while \(P(M>K)\le10/K^3\). Under the actual shared-root law, SR16 instead gives \(EM\ge a_A\), \(EM^2\le10\), and hence
\[
 P_{\mathcal R_{X_RX_R}^{\,k}}
 \left\{\frac{a_A}{2}\le M\le\frac{\sqrt{800}}{a_A}\right\}
 \ge\frac{a_A^2}{80}.
 \tag{SR25}
\]
Only its second moment is used: the upper tail is at most \(10/K^2\).

No SQ list, infrared decay rate, conformal exponent or collision conditioning enters SR19--SR25. The lower windows are for the two declared augmented/merged geometries. A native odd component is contained in them and therefore inherits upper moments, not these lower windows.

## 7. Actual fixed-scale passage and the order of limits

The finite switching and B-record calculations are dimension independent. For their use at the prescribed critical state, this note adopts the existing fixed-source complete-record convergence and almost sure finiteness input at the exact depth stated by the fully read CP and DE main/review pairs. Their entire external primary nonpercolation ancestry was not newly audited here.

First fix a finite source list, a finite root k and any finite hole set. CP's complete marked TOTAL positive-union record retains both original colors, every internal count and both zero crossing counts. It covers the two sourced currents sharing k as well as the source-plus-vacuum law. Fixed-source convergence gives the corresponding complete-record total variation. Every fixed finite B-record and its actual induced complement can be handled by a positive finite edge-zero event and actual deleted-domain free covariance limits. Thus SR3--SR9 concern the true current laws in the limiting graph.

Alternatively, SR3 itself identifies the total-component law of the shared-root experiment: condition the actual source-plus-vacuum law on the positive-probability event \(k\in C\), then use the exact finite switching allocation on its complete finite total record. This is an identification with the original two-rooted-current experiment, not a declaration that the source-plus-vacuum colors retain their original conditional distribution.

Next fix a real R and restore the full Gaussian source. For \(\mathcal Q_{XY}\), summable endpoint weights give a total-variation marked-mixture passage after a finite endpoint list has been handled. For a fixed-root law, its remaining partner tail is bounded by \(\sum_{x\notin L}w_R(x)/F_R(k)\), which tends to zero at this fixed R,k. The shared-root product mixture has the two corresponding tails. Positive normalizers and every repeated root are retained. At this stage no rate uniform in moving k or R is claimed.

At fixed R, \(q_R\in\ell^1\) and every component mass is bounded by the deterministic finite sum \(\sum q_R\). Complete-record total variation therefore passes the mass moments and window events, even if a threshold is an atom. Coefficient identities involving q and covariances pass by their fixed-R absolutely summable bounds. The shared-root moment bound also follows by nonnegative Fatou from its uniform finite bound. Finally, after these actual laws have been identified for each R and each finite k, the displayed uniform constants apply to any chosen sequence of real scales and roots in the stated ball. This does not exchange an outer-volume limit with the scale limit.

DE's uniform upper budgets in finite holes pass in the same fixed-hole order. The unpunctured lower convolution estimates are not transferred into a current-dependent deleted graph. The full original pure-power field and all-moment/Möbius requirements are separate and remain unproved.

## 8. A lower certificate for the original CP mean uses actual native densities

Return to a finite source f on H and to CP's ORIGINAL two-pair law \(Q_f\), with denominator \(V_f^2\). Let S be the complete marked odd component of ONE original sourced current with its original pair mixture, and define
\[
 p_i=P(i\in S),\qquad p_{ij}=P(i,j\in S).
\]
Under \(Q_f\), the two such native sets \(S_1,S_2\) are independent. For finitely supported \(u_i\ge0\), let
\(Z_u=\sum_i u_i\mathbf1_{\{i\in S_1\cap S_2\}}\).
Then \(EZ_u=\sum_i u_ip_i^2\) and \(EZ_u^2=\sum_{i,j}u_iu_jp_{ij}^2\). Since native intersection lies in CP's already joined branch, its cost equals one there. Consequently
\[
 \boxed{\quad
 E_{Q_f}\mathcal C^{cp}
 \ge P(S_1\cap S_2\ne\varnothing)
 \ge
 \frac{\left(\sum_i u_ip_i^2\right)^2}
      {\sum_{i,j}u_iu_jK_{ij}^2},
 \qquad
 K_{ij}=\frac{2F_iF_jG_{ij}
              -\max(F_i^2,F_j^2)G_{ij}^2}{V_f}.
 \quad}
 \tag{SR26}
\]
This statement is used when its numerator is positive; otherwise take the certificate to be zero.

The proof of the last comparison is a genuine coupling with unchanged original endpoints and first current: append an independent vacuum only to dominate \(S\) by its source-plus-vacuum component C. Thus \(p_{ij}\le A_{ij}\le K_{ij}\), with SR12 applied to that source. Nonnegative weights preserve the square bound, and Cauchy--Schwarz on \(Z_u\) supplies the stated probability lower bound. The p's in the numerator remain NATIVE probabilities. Substituting augmented one-point probabilities there would reverse the only available comparison and is not allowed.

One may optimize over predetermined nonnegative u. No positive semidefiniteness of the displayed upper kernel K or sign of an inverse matrix is asserted. For the exact kernel \(A_{ij}\), its entrywise square is an actual indicator Gram kernel; replacing it by the upper K is only an entrywise estimate with nonnegative coefficients. Fixed-R finitely supported witnesses pass through the same actual native complete-record limit as CP.

SR26 is a concrete lower interface in the original four-point normalization. It still requires a native spatial occupation estimate that makes its right side nonvanishing. Neither SR24's augmented window nor a collision-conditioned window proves that estimate.

## 9. A connected fixed-coupling family keeps native mass positive while CP vanishes

The following example isolates this remaining normalization and spatial issue without using an edgeless or disconnected graph. It is a finite one-dimensional family, not a counterexample to the fixed critical cubic model.

Take the free path on N vertices, put the SAME fixed \(t=\tanh J\in(0,1)\) on every edge, and choose the original source \(f\equiv1\). Its covariance is \(G(a,b)=t^{|a-b|}\). Set
\[
 \chi=\frac{1+t}{1-t},\qquad q_i=1/\chi,\qquad
 V_N=N+2\sum_{d=1}^{N-1}(N-d)t^d .
 \tag{SR27}
\]
The q denominator is the undeleted infinite-chain response for this fixed coupling; \(F_i^H\le\chi\) on every finite induced subgraph, so DE's original profile bound applies. The physical fourth defect and all source-pair probabilities always keep their actual \(V_N^2\) denominator.

On a forest the sourced parity is the UNIQUE path between its two physical marks, with a singleton retained for a repeated pair. Thus the native S is an interval. Its length minus one, d, has original probability
\[
 P(d)=\frac{(N-d)(2-\mathbf1_{\{d=0\}})t^d}{V_N},
 \qquad 0\le d<N.
 \tag{SR28}
\]
It follows directly that
\[
 \lim_{N\to\infty}E\,q(S)
 =\frac{1+2t-t^2}{(1+t)^2}\ge\frac12.
 \tag{SR29}
\]
For example this limit is \(7/9\) at \(t=1/2\). All first three original native mass moments are bounded by \((1,2,10)\), because adding an independent vacuum gives precisely a DE law with this original rate. No collision conditioning or change in endpoint distribution is involved. Direct geometric sums also give finite limits for every fixed integer mass moment.

Let \(I_N=\{S_1\cap S_2\ne\varnothing\}\) for the TWO independently sampled original intervals. If the intervals are disjoint with gap g edges, both parities are even on those gap edges. Their original positive-union flags are independent with probability \(p=t^2\), so the exact physical collision probability conditional on the intervals is \(p^g\). It is one on intersection.

The CP exploration reads the complete two-parity closure. On an interval intersection its cost is one. For a gap of one or two edges, all connecting gap edges are queried padding, so its expected cost is \(p^g\). For a gap \(g\ge3\), the two boundary gap edges are queried: unless both are positive the cost is zero. If both are positive, the only accessible residual channel is a path of length \(g-2\) between one minus port and one plus port. Its linear prediction charge is \(t^{2(g-2)}=p^{g-2}\), on both hit and miss. Other ports are isolated or lie in disconnected outer tails and have zero charge. Therefore, for every N,
\[
 E_{Q_f}\mathcal C_N^{cp}
 =E_{Q_f}L_N^{cp}
 =\delta_N
 =P(I_N)+E[\mathbf1_{I_N^c}t^{2g}].
 \tag{SR30}
\]
The equality of means here is specific to the path geometry; it is not added to CP as a general theorem.

The exact asymptotics are
\[
 \boxed{\qquad
 N\,P(I_N)\longrightarrow\frac{1+4t-t^2}{1-t^2},
 \qquad
 N\,\delta_N\longrightarrow\frac{1+4t+t^2}{1-t^2}.
 \qquad}
 \tag{SR31}
\]
To verify them, the limiting length distribution in SR28 has total normalizer \(\chi\) and mean \(E d=2t/(1-t^2)\). Two intervals of fixed lengths d,e have \(N(d+e+1)+O((d+e+1)^2)\) allowed intersecting placements; the exponential length weights make the error summable. Division by \(V_N^2\), with \(V_N/N\to\chi\), yields \(1+2Ed\) for the first limit. For each fixed positive gap g there are asymptotically N placements and the two endpoint-summed interval weights each tend to \(\chi\). Summing the additional two orientations gives \(2\sum_{g\ge1}t^{2g}=2t^2/(1-t^2)\), proving the second. The same exponential domination controls boundary errors and justifies summing before taking the limit.

Thus the graph is connected, its coupling is fixed and positive, its original native mass mean stays positive, and its first three normalized native mass moments are uniformly controlled, while BOTH the physical defect and CP's original mean tend to zero. The example only rules out a graph-uniform inference from those mass facts. The cubic critical geometry could supply an additional spatial meeting mechanism, but it is not supplied by the moment window itself.

## 10. Exact checks, source depth, and continuation

The new [checker](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/shared_root_source_splitting_batch17.py) and [captured output](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/shared_root_source_splitting_batch17_result.json) were run once by the author with uv run --offline python. They use Fraction/integer arithmetic and no occupation cutoff. Each two-current edge is analytically summed into five categories: double-even absent with weight \(1-t^2\), double-even positive with weight \(t^2\), the two single-odd categories with weight t, and double-odd with weight \(t^2\), after the common cosh factors are removed. This known compression was read and credited in DE's complete main/review; the present program is a new implementation and imports no old checker.

Six finite fixtures include an isolated root, an unequal edge, a triangle, a square with a diagonal, a lollipop and a disconnected graph with a zero-response root. The run enumerated 6,406 compressed support configurations and 658 admissible aggregated records. Direct current laws were compared against independently enumerated spin covariances in every induced domain. There were 818 complete-component switching equalities, 868 deterministic-hit-set triples, 188 two-visit sandwiches including all diagonals, 18 actual shared-root first/second budgets, 54 inherited DE fixed-root moment calibrations, two zero-visit roots and one zero-response source mixture. The deterministic B enumeration includes empty, full and root-containing sets.

The same program checked 21 connected path cases at \(t=1/3,1/2,2/3\) and \(N=1,2,4,8,16,64,128\). Its spin fourth moments come from an exact Markov-spin recursion, whereas its collision probabilities come from independently summed native interval endpoints and original \(t^2\) gap padding. All equalities are exact fractions. Decimal renderings of larger outputs are only for display. The limiting constants in SR29/SR31 and the CP residual-channel calculation are analytic results above; a finite list of path sizes is not their proof. No three-dimensional critical simulation, fitted exponent or old large enumeration was run.

Fresh complete reads for this contribution are the root AGENTS.md and own complete problem; CP main and complete review; peer DE main and complete review; peer GN main and complete review; and peer NR native-path main and complete review. All peer byte strings were fetched at the fixed checkpoint and independently matched to the complete tree. DE's exact original laws, two/three-visit identities, fourth minimum and actual fixed-scale passage are adopted at the ancestry explicitly recorded in those complete texts. CP supplies the original cost-one inclusion and its actual native/current localization. The full external FE/ID/HP/current-finiteness ancestry was not reopened.

GN and NR were read for direction and failure boundaries. GN's persistence estimate retains its original initial energy; NR's positive native core quantile is only at the intrinsic square-root-susceptibility size. Neither is silently strengthened or used as a premise of the new shared-root identities. Own augmentation and reserve-capacity texts were additionally screened for overlap; their partition interaction and reserve witness laws were not inserted into SR3--SR31. A bounded external search located the Camia--Jiang--Newman Ursell monotonicity paper, but only search/abstract material was inspected and no theorem from it is adopted. Cache identities, actual ranges, the single execution and author freeze are in the separate native17 source ledger.

The next geometric input remains a positive original native-intersection certificate such as SR26, or an equally direct lower mean for the new CP cost. The shared-root second moment and full-Gaussian positive windows now give verified interfaces for several nearby actual laws. They do not remove the separation between coincident-root, source-plus-vacuum, individual native, and collision-conditioned experiments. The original pure-power normalization, full-real-mesh convergence, all Schwartz moments, scalar OS/clustering, non-Gaussianity and complete finite-admissible Möbius covariance remain open.
