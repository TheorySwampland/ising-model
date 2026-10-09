# A second root-mass moment in the original proper Q law

Ising 3.3.3; RM-v2; author /root/new_unit_intake; 2026-10-09 UTC. New analytic manuscript requiring a separate complete nonauthor review. All earlier frozen packets and every repository file remain unchanged.

The result is a true second moment of the Gaussian-weighted complete root mass in the original proper four-source Q law. It is not inferred from the old first-moment clock bound. The proof combines a finite source-root avoidance comparison with switching and the original four-mark source sum. It pays uniform integrability of the normalized weighted root mass and a square-probability clock tail. A late, fully read published input PCC18 then supplies the complementary spatial escape estimate. Combining them pays an explicit high-core tail normalized by \(\lambda_R(1+R)\) on any actual deficit-collapse family, at thresholds large compared with \(\lambda_R\). It does not remove that growing normalization or the remaining factor \(w/(1+C)\), and gives no positive non-Gaussian amplitude.

## 1. Original probability and components

Initially let G be a finite connected loopless graph with positive finite ferromagnetic couplings, maximum incidence degree \(\Delta\), and a nonzero nonnegative source w. Write \(g(A)=\langle\sigma_A\rangle_G\), \(G_{uv}=g(u\triangle v)\), and
\[
 X=\sum_vw_v\sigma_v,\quad V=EX^2,\quad F_v=E(X\sigma_v),
 \quad F_*=\max_vF_v,\quad c=EX^4/V^2\in[1,3].
 \tag{RM1}
\]
Source sets are mod-two sets, whereas all four physical ordered marks are retained. The actual proper probability is exactly OQ's:
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2}.
 \tag{RM2}
\]
Given those marks, the original integer currents have sources \((a\triangle b\triangle x\triangle y,\varnothing)\). Their complete positive-support union components at a and b are \(K_a,K_b\), including a physical root even when its charge cancels. Define
\[
 M_a(f)=\sum_{z\in K_a}f_z,\quad
 M_b(f)=\sum_{z\in K_b}f_z,\quad M_w=M_a(w)+M_b(w).
 \tag{RM3}
\]
An overlap between the two components is deliberately counted twice in \(M_w\). The subsequent nominal NS algorithm starts with nominal sources \((a\triangle b,\varnothing)\), keeps both observed colors and may have many residual source vertices. OQ's rooted-origin containment gives its original all-query clock \(\mathcal A_w=\sum_{k<T}w(z_k)\le\Delta M_w\). This containment is an inherited algorithmic statement, not a new consequence of a pair-priority policy. T excludes only the target-separating answer by its common-stop convention; other permitted overshoot answers remain counted.

## 2. A finite source-root union comparison

Let A and B be feasible even source sets in G, and choose deterministic physical root sets \(R_A\supset A\) and \(R_B\supset B\). These sets may retain canceled formal marks and may overlap. Write \(\mathbb P^{A,B}\) for two independent integer currents with these sources. Fix a physical observer v. For the complete v-component C under \(\mathbb P^{0,0}\), define
\[
 r_A(C)=\mathbf1_{\{C\cap R_A=\varnothing\}}
                 \frac{g_{G\setminus C}(A)}{g_G(A)},\qquad
 r_B(C)=\mathbf1_{\{C\cap R_B=\varnothing\}}
                 \frac{g_{G\setminus C}(B)}{g_G(B)}.
 \tag{RM4}
\]
The correlation on the right is needed only when its source lies outside C; otherwise the entire expression is defined as zero. Empty sources have correlation one. Infeasible deleted-domain sources have correlation zero. Graph deletion and GKS give \(0\le r_A,r_B\le1\).

Factor the factorial-current weights on a complete component atom \(C=K\). On the event \(K\cap(R_A\cup R_B)=\varnothing\), neither current has a source in K, both vanish on its boundary, and their internal connected-component weight is the same as for two vacuum currents. Their exterior partition factors are \(Z_{G\setminus K}^A Z_{G\setminus K}^B\), compared with \((Z_{G\setminus K}^0)^2\), while the full normalizers are \(Z_G^A Z_G^B\) compared with \((Z_G^0)^2\). The two ratios are exactly \(r_A(K)r_B(K)\). Summing over the finite component vertex sets gives
\[
 \mathbb P^{A,B}\{v\not\leftrightarrow R_A\cup R_B\}
       =E^{0,0}[r_A(C)r_B(C)],
 \quad
 \mathbb P^{A,0}\{v\not\leftrightarrow R_A\}=E^{0,0}r_A(C),
 \quad
 \mathbb P^{0,B}\{v\not\leftrightarrow R_B\}=E^{0,0}r_B(C).
 \tag{RM5}
\]
No conditional independence of \(r_A(C)\) and \(r_B(C)\) is asserted. The elementary pointwise inequality \(1-r_Ar_B\le(1-r_A)+(1-r_B)\) yields
\[
 \boxed{\quad
 \mathbb P^{A,B}\{v\leftrightarrow R_A\cup R_B\}
 \le\mathbb P^{A,0}\{v\leftrightarrow R_A\}
    +\mathbb P^{0,B}\{v\leftrightarrow R_B\}.
 \quad}\tag{RM6}
\]
This comparison concerns hitting the specified union of source-containing root sets. It is not stochastic domination of all current events, nor the same statement for an arbitrary observation event disjoint from some omitted source. Complete-component factorization and GKS are existing mechanisms, as in ADC Lemma A.1. The form needed here is proved directly to keep both source factors and the canceled roots explicit.

## 3. Two visits under the original four-source law

Fix formal marks \(a,b,x,y\) and observer sites z,u. Set \(A_0=a\triangle b\triangle x\triangle y\) and \(B=b\triangle z\triangle x\triangle y\). Ordinary total-current switching gives
\[
 g(A_0)\mathbb P^{A_0,0}\{z,u\in K_a\}
 =G_{az}\,g(B)\,\mathbb P^{az,B}\{u\leftrightarrow a\}.
 \tag{RM7}
\]
Here and below pair notation denotes symmetric difference. The switched pair-source current connects a to z; when \(a=z\), that connection is the trivial root connection. The additional event is a function of the complete total current, so switching preserves it. This proof operation changes source allocation temporarily; it does not change the actual Q experiment or its nominal policy.

Apply RM6 to \(R_A=\{a,z\}\) and the physical set represented by the four formal positions \((b,z,x,y)\) for \(R_B\). The event on the right of RM7 is contained in hitting their union. In the first term of RM6, a and z are connected under the pair-source law. In the second term, union-bound over the four formal root positions, retaining duplicate terms as valid overcounts. OQ5's one-hit switching identity therefore gives
\[
 g(A_0)\mathbb P^{A_0,0}\{z,u\in K_a\}
 \le G_{au}G_{uz}\,g(B)
      +G_{az}\sum_{r\in(b,z,x,y)}
                    G_{ur}\,g(B\triangle u\triangle r).
 \tag{RM8}
\]
The sum has four positions, not the cardinality of the mod-two source B. This is essential if marks cancel. All correlations divided in the derivation are positive in this finite connected positive-coupling graph. The final undivided inequality includes \(a=z\), \(u=z\), \(x=y\) and all other physical repeats.

Let \(S_3(z)=E(X^3\sigma_z)\) and \(D_{zu}=E(X^2\sigma_z\sigma_u)\). Multiply RM8 by all four original source weights, sum a,b,x,y and divide by the exact \(cV^2\). The first term and the summand r=z become \(G_{zu}F_uS_3(z)\) and \(G_{zu}F_zS_3(u)\). Each of r=b,x,y becomes \(F_zF_uD_{zu}\). Thus
\[
 Q\{z,u\in K_a\}\le
 \frac{G_{zu}[F_uS_3(z)+F_zS_3(u)]+3F_zF_uD_{zu}}{cV^2}.
 \tag{RM9}
\]
Ordinary four-spin Lebowitz with all formal labels gives \(S_3(z)\le3VF_z\) and \(D_{zu}\le VG_{zu}+2F_zF_u\). Consequently
\[
 \boxed{\quad
 Q\{z,u\in K_a\}\le
 \frac{9F_zF_uG_{zu}}{cV}
 +\frac{6F_z^2F_u^2}{cV^2}.
 \quad}\tag{RM10}
\]
The b-root obeys the same inequality. The diagonal is included. This is a two-visit estimate under the proper four-mark law; it is not the sharper pair-source law of OE6/LCN4. No higher-query Hamiltonian-chain bound is asserted.

## 4. Uniform second mass and clock moments

For an arbitrary nonnegative observer f, sum RM10 against \(f_zf_u\):
\[
 E_Q M_a(f)^2\le
 \frac9{cV}(fF)^{\mathsf T}G(fF)
 +\frac6{cV^2}\left(\sum_zf_zF_z^2\right)^2.
 \tag{RM11}
\]
For f=w, positivity of G gives \((wF)^{\mathsf T}G(wF)\le F_*^2V\), while \(\sum wF^2\le F_*V\). Using \((M_a+M_b)^2\le2M_a^2+2M_b^2\) and the unchanged OQ containment proves
\[
 \boxed{\quad
 E_Q M_a(w)^2\le\frac{15}{c}F_*^2,\qquad
 E_Q M_w^2\le\frac{60}{c}F_*^2,\qquad
 E_Q\mathcal A_w^2\le\frac{60\Delta^2}{c}F_*^2.
 \quad}\tag{RM12}
\]
These finite statements hold for every nonnegative source w, not only a Gaussian. They are actual second moments, rather than squaring a bound on a first expectation.

On the actual critical cubic graph, take the unchanged \(w_R(z)=e^{-|z|^2/(2R^2)}\) at every real \(R\ge1\). WS4 gives \(F_*=\lambda_R\). With \(Y_R=M_{w_R}/\lambda_R\) and \(L>0\),
\[
 E_QY_R^2\le60/c,\quad
 Q\{Y_R>L\}\le\min(1,60/(cL^2)),\quad
 E_Q[Y_R\mathbf1_{\{Y_R>L\}}]\le60/(cL),\quad
 Q\{\mathcal A_{w_R}>L\lambda_R\}\le\min(1,60\Delta^2/(cL^2)).
 \tag{RM13}
\]
This pays uniform integrability of \(Y_R\), not of \(Y_R^2\). The actual target law remains \(q^{\rm tar}_{xy}=w_xw_yD_{xy}/(cV^2)\). No conditioning on that target pair, or on a reached history, is claimed for RM12–13.

## 5. A target-weighted moment and the remaining ordinary probability

For the actual CP consistent core rule initially equal to the full cubic graph, put \(t=\tanh\beta_c\) and keep OQ/FF's fixed model constant \(h_t\), \(B_{xy}=h_t+\log(1/G_{xy})\), \(b_t=\log(1/t)\), and \(D_k/(1+C_k)\le2B_{xy}\). Here \(C_k\) counts the original core compensator over preceding internal nonbridge queries, and \(D_k\) is the actual conditional first-bit KL divergence; the second conditional kernel is common. The old constants and query conventions are unchanged. Put \(s=\sqrt2\). The already published GW4 comparisons needed below are
\[
 \lambda_{sR}\le s^3\lambda_R,\qquad
 V_{sR}/V_R\le s^6.
 \tag{RM14}
\]
For clarity, the existing proof is short. The positive periodized Gaussian Fourier sum is
\(\widehat w_R(k)=(\sqrt{2\pi}R)^3\sum_n e^{-R^2|k+2\pi n|^2/2}\); its summands give \(\widehat w_{sR}\le s^3\widehat w_R\). Integrating this inequality, and its square, against the actual positive covariance spectral measure proves respectively the response and variance bounds. These are the exact constant-one powers three and six of GW4, for the homogeneous infinite state. The same response comparison appeared in this author's separately frozen SO application; GW is the published antecedent and keeps that attribution.

Set \(\widetilde H_R=2h_t^2+(48/e)b_t^2R^2\). The coordinate-path GKS lower bound implies
\(B_{xy}^2\le2h_t^2+12b_t^2(|x|^2+|y|^2)\).
With \(u=(|x|^2+|y|^2)/R^2\) and \(u\le(4/e)e^{u/4}\), this is at most \(\widetilde H_Re^{u/4}\). Hence, at the level of the original nonnegative four-mark sum,
\[
 \begin{aligned}
 E_{Q_R}[B_{xy}^2M_{w_R}^2]
 &\le\widetilde H_R
       \frac{c_{sR}V_{sR}^2}{c_RV_R^2}
       E_{Q_{sR}}M_{w_{sR}}^2\\
 &\le\frac{60s^{18}}{c_R}\,
             \widetilde H_R\,\lambda_R^2.
 \end{aligned}\tag{RM15}
\]
This is a positive comparison, not a substitution of the actual target law. To verify its first line directly: multiply the original weights of x,y by \(e^{u/4}\), which changes them to \(w_{sR}(x),w_{sR}(y)\); bound the original a,b weights by the corresponding wider ones; and use \(M_{w_R}\le M_{w_{sR}}\) on the same currents and marks. The conditional current kernel given those marks is unchanged. The exact displayed ratio restores the different four-mark normalizers. Apply the already proved RM12 to the auxiliary wider-source sum, where \(c_{sR}\) cancels. Both sides are at fixed R. No change of the original model or source on the left is made.

In particular \(E_{Q_R}[B_{xy}^2M_{w_R}^2]\le C_J\lambda_R^2(1+R)^2\). For any event E of the original marked complete-current experiment, this pays the genuine transfer
\[
 E_{Q_R}[B_{xy}M_{w_R}\mathbf1_E]
 \le C_J\lambda_R(1+R)\sqrt{Q_R(E)}.
 \tag{RM16}
\]
An event may include a specified actual-history/core function of those records, but no posterior resampling is involved. All quantities and its probability on the left/right remain under the original \(Q_R\).

Let \(U=|K_a|+|K_b|\), allowing infinity, and \(\kappa_{\max}=\log(1+t)\). OQ's pathwise \(C_k\le\kappa_{\max}\Delta U\), root containment and pointwise KL give
\[
 \boxed{\quad
 E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\C_k\ge A}}
      w_R(z_k)\frac{D_k}{1+C_k}
 \le C_J\lambda_R(1+R)
       \sqrt{Q_R\{U\ge A/(\kappa_{\max}\Delta)\}},
 \qquad A>0 .
 \quad}\tag{RM17}
\]
This is the useful improvement over the previously unpaid joint root-size moment: the multiplier is now paid, leaving an ordinary original-Q probability. In particular U is not assumed finite. The next section pays a coarse version of that probability using the late published PCC input. The growth of the normalization and any desired unnormalized or sharper deficit-sensitive payment remain additional obligations.

For comparison, the portion of the same information sum with prequery Gaussian clock already at least \(L\lambda_R\) is at most \(C_J\lambda_R(1+R)/L\), by RM13 and RM16: this event implies \(\Delta M_w\ge L\lambda_R\). This pays a high weighted-clock tail. It is not a high-C tail, since distant origins can have very small Gaussian weights.

## 6. Late PCC input and an actual high-core tail

After RM1–17 had been derived and written, root reported the newly published own-unit PCC batch. Its whole main, complete review and report were then read at fixed 5529b376b2298f489d2c5f0fec5fdd0cb1dcb665 before this author's final freeze. Put \(\delta_R=3-c_R=-\kappa_4(X_R)/V_R^2\). PCC2 instead writes \(\delta_R^{\rm PCC}=(3-c_R)/2=\delta_R/2\). PCC18, with its CT/XC ancestry, gives the following complete four-source finite-measure bound after the explicit relaxation \(\delta_R^{\rm PCC}\le\delta_R\)
\[
 \bar N_R\{\text{a labeled component leaves }\mathsf Q_{MR}\}
 \le6C_{\rm CT}/M+\delta_R,\qquad
 \mathsf Q_{MR}=\{z:|z|_\infty\le MR\},\quad M\ge4,\ R\ge R_0.
 \tag{RM18}
\]
The constant \(C_{\rm CT}\) and \(R_0\) are fixed. This spatial input is separate from PCC's stronger response-capture theorem: RM18 requires neither its initial \(L^p\) assumption nor the H/P39 hypotheses. The actual all-four collision mass in PCC is \(\delta_R^{\rm PCC}=\delta_R/2\); RM18 and the later RM22–24 deliberately retain the looser budget \(\delta_R\). The two deficit conventions are not identified. PCC's \(\bar N_R\) has total mass \(c_R\); its complete normalized mark/current law is exactly the \(Q_R\) in RM2. The stopped use of the letter Q in PCC is the pushforward of this same complete law, not a new target prior. The event in RM18 concerns complete components.

For a useful local count, first keep the spatial decay of the original source potential. CT3 and the exact GW4 response comparison give
\[
 F_R(z)\le C_F\lambda_R\frac{R}{R+|z|_\infty},
 \qquad R\ge R_0 .
 \tag{RM19}
\]
Here is the whole deduction. Write \(r=|z|_\infty\). For \(r<2R\), use \(F_R\le\lambda_R\). For \(r\ge2R\), split its source sum at \(|u|_\infty=r/2\). In the inner sum, \(|z-u|_\infty\ge r/2\ge R\), so CT3 bounds its kernel by \(C\lambda_R/[R^2(1+r)]\). Since \(\sum w_R\le CR^3\), its contribution is at most \(C\lambda_R R/(1+r)\). In the outer sum,
\(w_R(u)\le e^{-r^2/(16R^2)}w_{\sqrt2R}(u)\).
Its contribution is at most \(e^{-r^2/(16R^2)}\lambda_{\sqrt2R}\le2^{3/2}\lambda_Re^{-r^2/(16R^2)}\), also at most \(C\lambda_R R/r\). All constants are independent of z and R. This uses CT's actual all-real far-field theorem, not a selected near-field exponent or an additional SQ assumption.

Let \(U_M=|K_a\cap\mathsf Q_{MR}|+|K_b\cap\mathsf Q_{MR}|\), with coincident roots counted twice. Sup-norm shell counting in RM19 gives
\[
 \sum_{z\in\mathsf Q_{MR}}F_R(z)^2
       \le C\lambda_R^2R^3M,\qquad M\ge1 .
 \tag{RM20}
\]
The inside radius R contributes \(C\lambda_R^2R^3\); every subsequent unit shell contributes at most \(C\lambda_R^2R^2\), and there are at most \(C MR\) such shells. The restricted covariance matrix has Schur norm at most \(\chi_{2MR}\). The old critical dilation GW4b and the Gaussian lower bound in that cube give
\(\chi_{2MR}\le e^{3/2}\lambda_{2MR}\le C M^2\lambda_R\).
These are existing real-radius statements; the second inequality needs \(R\ge R_0\). Therefore, with \(f=\mathbf1_{\mathsf Q_{MR}}\),
\[
 (fF)^{\mathsf T}G(fF)\le C M^3\lambda_R^3R^3,\qquad
 E_{Q_R}U_M^2\le\frac{C_{\rm loc,2}}{c_R}\lambda_R^2M^3.
 \tag{RM21}
\]
For the second conclusion apply RM11, the actual full-source lower bound \(V_R\ge c_0\lambda_RR^3\), and \((M_a(f)+M_b(f))^2\le2M_a(f)^2+2M_b(f)^2\). The first RM11 term is at most \(C\lambda_R^2M^3/c_R\), and its second is at most \(C\lambda_R^2M^2/c_R\). Because \(M\ge1\), the displayed constant absorbs both. This is an unweighted local root-count second moment under the original law; it is not a second moment of the possibly infinite total count U.

Let \(\mathcal E_M\) be the complement of the event in RM18. On \(\mathcal E_M\), both original root components lie in \(\mathsf Q_{MR}\), hence \(U=U_M\). Divide RM18 by its exact mass c and combine RM21 with Markov's inequality:
\[
 \boxed{\quad
 Q_R\{U\ge L\lambda_R\}
 \le\min\!\left\{1,\frac{6C_{\rm CT}/M+\delta_R+
                         C_{\rm loc,2}M^3/L^2}{c_R}\right\},
 \quad M\ge4,\ L>0,\ R\ge R_0 .
 \quad}\tag{RM22}
\]
No weight is discarded on an unconfined component. If U is infinite, its contribution lies in the escape event; this argument does not assume its a.s. finiteness. The exact original full Gaussian source is retained in RM19–22; f is an observer, not a substituted source cutoff.

For \(L\ge16\), the deterministic real choice \(M=\sqrt L\) is permitted. With \(C_*=6C_{\rm CT}+C_{\rm loc,2}\), it gives the explicit original-law tail
\[
 Q_R\{U\ge L\lambda_R\}
 \le \min\!\left\{1,\frac{\delta_R+C_*L^{-1/2}}{c_R}\right\}.
 \tag{RM23}
\]
In particular, on any actual family with \(R\to\infty\) and \(\delta_R\to0\), the variables \(U/\lambda_R\) are asymptotically tight in this ordered sense, with \(\lim_{L\to\infty}\limsup_R Q_R\{U/\lambda_R\ge L\}=0\). The assertion is conditional on that family; it does not assert one exists or produce a deficit-collapse sequence. At a fixed nonzero deficit, the displayed bound has a flat \(\delta_R/c_R\) remainder and asserts no moment of the full U.

Putting \(A=\kappa_{\max}\Delta\lambda_RL\) in RM17 and using RM23 now proves
\[
 \boxed{\quad
 \frac{1}{\lambda_R(1+R)}
 E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\
              C_k\ge\kappa_{\max}\Delta\lambda_RL}}
      w_R(z_k)\frac{D_k}{1+C_k}
 \le C_J
 \sqrt{\frac{\delta_R+C_*L^{-1/2}}{c_R}},
 \qquad L\ge16,\ R\ge R_0 .
 \quad}\tag{RM24}
\]
Thus for any deterministic \(L_R\to\infty\) on such a collapse family, the normalized high-core cost tends to zero at most as \(C(\sqrt{\delta_R}+L_R^{-1/4})\). Near-origin queries after remote excursions are included because \(C_k\le\kappa_{\max}\Delta U\) applies to the entire preceding history; no near-return sector is dropped.

This does not control the undiscounted KL, remove w, remove \(1/(1+C_k)\), or make the growing factor \(\lambda_R(1+R)\) vanish. It need not be useful at \(C\) of order \(\log(1/\delta_R)\), which may be much smaller than \(\lambda_R\). RM23 also supplies no positive power moment of U in the actual fixed-deficit law, so the OQ20 cases with \(\gamma<1\) remain unproved. BAC/HSA's unsigned auxiliary weak-source measure and a legal residual-spin capture still require separate inputs.

## 7. Critical passage and horizon boundaries

RM4–10 are proved only as finite graph identities/inequalities. No infinite partition functions or complete-component density on a possibly infinite atom are asserted. Fix finite original source support and physical marks. Restrict the two visits to root-to-site path witnesses in a fixed ball. Their local event is bounded by the finite-box full connection event. Pass the original fixed-source integer-current local law in true free outer boxes and the finite-spin correlations on the right. Then increase the witness ball. This proves the infinite-law upper two-visit bound by nonnegative convergence, without convergence of the full components or their almost-sure finiteness.

First sum over a finite observer set, then increase that set with its nonnegative weights. RM11 passes with the actual infinite-state covariance. Next remove the finite Gaussian source cutoff at fixed R under the original current kernels: the four-mark mixture has overlap \(E(X_{\rm cutoff}^4)/E(X^4)\to1\). Root observer squares are bounded by their deterministic summable totals at this fixed R; alternatively finite observers can be retained until after that mixture passage. All spin source sums converge by summability. RM12 follows either through this order or its actual-covariance consequence. No uniform-in-R free-box rate is needed.

The Gaussian spectral comparison RM14 is used only after this passage to the homogeneous state. RM15 is then a direct comparison of two well-defined summable-source mixtures of the same current kernels; its source normalization ratio is explicit. The target entropy is finite at every fixed pair. RM16 follows from the resulting genuine joint second moment. For RM17 use the actual finite-prefix FF/OQ inequality and nonnegative time sums, retaining the permitted final overshoot. No independent lifetime or a.s. finite-root hypothesis is hidden in this step. RM18 is adopted from the completely read PCC theorem and review, whose proof keeps the finite-box source normalizer before its fixed-R positive-witness passage. RM19–21 use the actual infinite covariance and finite observer f after this passage. No growing-R finite-volume interchange is added by RM19–24.

A probability of ever reaching outside a large ball is not bounded by a weighted occupation moment alone: the first far visit may contribute a very small weight. The new second moment does not reverse that implication. The separate PCC spatial input is indispensable to the deduction here. Nor does a nearby origin force a small preceding C; RM24 instead controls that case through the complete root count. Without PCC18, RM17 would remain only an unpaid-probability reduction, which was the precise frontier of the initial draft before the late source intake.

PCC13 also proves the same pathwise origin domination through its longer complete nominal killed lifetime \(\widehat\tau\), including the killing answer. If that clock is considered, RM12 gives its second moment with the same \(60\Delta^2F_*^2/c\) constant under the complete normalized Q. This extension uses PCC's stated longer-horizon containment, not an assertion that the original OQ text had already used that horizon. All KL/core formulas RM17 and RM24 retain the pre-target-separation T of their own definitions.

## 8. Bounded dedup, roles and execution

OE6/9 and LCN4 already establish a sharper two-visit/second-mass estimate for the ordinary two-source-plus-vacuum Gaussian endpoint law. ADC Proposition A.3 is their primary finite two-query mechanism. They are not statements for the four-source proper Q of RM2. FRA3–4 give higher mass moments in the physical FK mass-biased law; that law is not identified with either of these current laws. OQ supplies the proper normalization, ordinary switching, source limit and original algorithmic containment. This manuscript reuses them and proves the displayed proper-Q comparison rather than renaming any of those old bounds.

The author read OE completely, LCN110–159, FRA1–120, and the selected ADC A.1/A.2 statement/proof ranges recorded separately. Prior full OQ/NS/FRA/WS/FF source and review reading is retained at its exact identities. GW76–194 and its review43–80 were freshly read to identify and adopt the exact GW4 all-ratio bounds and the stronger, input-dependent GW4b critical response dilation. CT1–139 and 182–214 plus its review58–85 were freshly read; these selected ranges cover the adopted actual CT3 far-field input, CT4 normalization, and real-radius scope, not a fresh full CT review. PCC main384, review137 and report127 LF were freshly read in full after the initial RM1–17 draft and before freeze. Its one-visit clock overlaps OQ's unconditional mechanism, with the complete killed-horizon distinction just stated; neither text is renamed as this second-moment proof. The CT/XC/PCC escape mechanism retains its existing provenance; no fresh full XC audit is claimed.

The candidate initial draft used a looser Gaussian-sum bound for \(V_{sR}/V_R\); this was replaced before freeze by existing GW4's \(s^6\). The initial statement that no useful U-tail input had been read was superseded by the actual PCC18 intake. A first unpublished prefreeze combination used the minimum Gaussian weight in a containing cube and yielded a logarithmic tail. RM19–24 replace that weaker candidate by retaining the true potential decay and a local unweighted observer moment. All these are recorded prefreeze changes, not edits to OQ, SO, PCC or any other frozen source. No broad repository priority audit or whole-primary-paper reading is claimed. The directly adopted current factorization is reconstructed in RM4–5, and no unproved general k-query tree bound is used.

Root selected this problem and supplied source coordination; root received provisional formulas but supplied no proof or repair. The author previously wrote CP/HC/SD/SO and independently reviewed OQ/KR, while FF and its review were read inputs. These upstream roles create no nonauthor review of RM. Foundation is the designated independent reviewer and received only existing source navigation before its source-preparation freeze, not this new derivation.

Zero mathematical programs, enumerations, simulations, symbolic packages or received helpers were run. Metadata-only byte/identity operations and actual bounded primary retrieval are separately logged. This is an original-law second-moment advance and a collapse-conditioned normalized high-core tail, not an undiscounted information payment. The critical non-Gaussian amplitude and complete conformal scaling-limit problem remain open.
