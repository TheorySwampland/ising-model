# Nonparticipant review of the connected observation hierarchy

Unit: Ising 3.3.6. Reviewer: research coordinator. Developer: query contributor. Verdict: **PASS** for CH1–CH18, including the explicitly unproved status of CH16. The output-factorization wording clarification recorded below is complete. No mathematical formula required revision.

The complete [connected-observation-hierarchy.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/connected-observation-hierarchy.md) was read at submitted mathematical SHA-256 8281ed07ce1127b79aa8b8ce1bca616424d79a4e5d593dbefc78833c659b28ef. The reviewer assigned the general research direction but did not supply or develop its component reduction, higher filtering identities, fourth-derivative calculation or BSC cubic coefficient. All of those arguments were independently reconstructed in this review.

One sentence in Section 1 needed disambiguation. The actual **base** output law factors, and each component's source posterior uses its own outputs. The global density \(m=\sum_b p_bm_b\) instead makes the global source output a mixture; it need not be a product measure. The exact formulas in CH3–CH6 already use the base measure correctly. The requested wording correction changes no formula and introduces no new proof premise. The corrected sentence was checked at clarified mathematical freeze 3bc2ef231ee0aa4d7fbd840e01e21f39f93bb122bceba4740ab15f0cfe5332a4; the clarification is complete.

The inherited covariance flow is the separately reviewed Gaussian manuscript, canonical SHA-256 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c. The original physical coefficients and BSC likelihood convention are the separately reviewed binary manuscript, canonical SHA-256 d27a602da016070fe8414283a95c9c40f8457511d0161a824dff1a059927cd9e. Their existing reviews are retained, not counted again. No numerical calculation is needed for this new exact proof.

## 1. Component decomposition under the actual conditional law

At finite zero field, distinct positive-coupling components carry independent centered spin fields. Expanding \(X^4\), only the four-in-one-component and two-in-each-of-two-components terms survive. The mixed coefficient is six, giving CH2 after normalization by \(2C^2\). The contribution of component \(b\) is exactly \(p_b^2\delta_b\).

Conditioning the two replicas on their allocation is a componentwise disintegration. Simultaneously reversing both replicas in a component fixes its allocation and its conditional law. Hence its conditional one-source means vanish, not just its unconditional means. Conditional independence then removes every quadratic cross-component term in \(X^2,Y^2\), and \(XY\). This independently proves both additive identities in CH3.

Independent coordinate channels, whether binary or Gaussian, retain the component product structure of the actual base experiment. Conditional expectation of \(m_b\) or \(d_b\) uses only the corresponding output coordinates. Under that product base output law the centered component source posteriors are independent and have mean zero. Their cross terms in the variances therefore vanish. This proves all three identities in CH4; it does not assert factorization of the globally tilted source output.

The mixed source correlation at a vertex of component \(b\) receives no contribution from another centered independent component. Thus \(s_i=p_b s_i^{(b)}\), while the overlap covariance is block diagonal. The maximum-block operator norm and the squared-\(p_b\) identity for \(A\) in CH5 follow. The factor \(p_b\) cancels from the source-adapted ratio in CH6, so this choice also decomposes exactly.

For a zero-source component \(C_b=0\), ferromagnetic positivity gives \(C_b\ge\sum_{x\in V_b}w_x^2\), forcing all its nonnegative weights to vanish. It is correctly omitted from source-normalized expressions. In a positive-source component, every vertex is connected by a finite positive-coupling path to some positive source weight. Reducing to that path gives a strictly positive original two-point correlation, so every \(s_i^{(b)}\) there is positive. Therefore \(A_b=0\) forces all its observed strengths to be zero and its posterior variance to vanish. For \(A>0\) and positive channel strength, the claimed convex combination of the remaining ratios is valid. The reduction to connected graphs is exact.

## 2. The derivative recursion uses labelled positions

For the actual finite vector \(Z_i=u_iq_i\), \(Z_i^2=u_i^2\) is constant. Let \(F(h)\) and \(\psi(h)\) be the normalized source mean and log partition function as in CH7. Differentiating the exponential-family ratio twice in one coordinate gives
\[
F_{jj}=-2z_jF_j,\qquad z_j=\psi_j.
\]
The posterior field process satisfies \(dO=dW+z\,dt\), so its generator acting on any derivative \(F_I\) is
\[
z\cdot\nabla F_I+\frac12\sum_jF_{I,jj}.
\]
Apply the labelled Leibniz rule to the displayed single-coordinate identity. The term in which all derivatives fall on \(F_j\) cancels \(z\cdot\nabla F_I\). Every nonempty subset of derivative positions falling on \(z_j\) leaves exactly the drift sum in CH8. Repeated physical indices are still distinct derivative positions; the subset multiplicities therefore produce the correct combinatorial factors.

For one position this is \(db=H\,dW-Rb\,dt\). For two it gives
\[
dH_{ij}
=\sum_kJ_{ijk}\,dW_k
-\left[(RH+HR)_{ij}+\sum_kT_{ijk}b_k\right]dt,
\]
which proves CH9 with its third-cumulant term. Similarly, differentiating \(\psi_{jj}=u_j^2-z_j^2\) and applying the generator gives \(dR=T\,dW-R^2dt\). No posterior covariance ceiling or Gaussian latent law is needed.

## 3. The third derivative and its initial sign

In the quadratic norm of \(H\), the two matrix drifts contribute \(-4\operatorname{tr}(RH^2)\), the remaining drift contributes \(-2H:Tb\), and the quadratic variation gives \(\|J\|_{\rm HS}^2\). This verifies the first derivative identity before CH10.

For \(b^TRb\), the drifts of its two \(b\)'s and one \(R\) give \(-3b^TR^2b\). The two-\(b\) quadratic variation gives \(\operatorname{tr}(RH^2)\). The two symmetric cross variations between \(b\) and \(R\) give \(2H:Tb\). Combining these with the already accepted \(V''=E\|H\|^2-2E(b^TRb)\) produces
\[
V'''=E\{\|J\|^2-6\operatorname{tr}(RH^2)+6b^TR^2b-6H:Tb\}.
\]
All constants and signs in CH10 follow.

At zero field the allocation law is flip symmetric and the original \(m\) is even. Hence \(b_0,T_0,J_0\) vanish. The initial third derivative is consequently \(-6\operatorname{tr}(MH_0^2)\). This trace is nonnegative even if \(H_0\) is not positive semidefinite, since \(M\succeq0\) and \(H_0^2\succeq0\). With \(M\preceq I\) and the physical \(\|H_0\|^2\le4A\), CH11 and the complete fixed-experiment expansion CH12 follow. No sign is asserted at positive time.

## 4. Fourth derivative: the cumulant square and its remaining contractions

At zero, the quadratic variation of \(J\), which itself vanishes there, is \(\|L_0\|^2\). In the generator of \(\operatorname{tr}(RH^2)\), both initial diffusion tensors \(T_0,J_0\) vanish, leaving ordinary differentiation along the drifts:
\[
-3\operatorname{tr}(M^2H_0^2)
-2\operatorname{tr}(MH_0MH_0).
\]
In \(b^TR^2b\), only the two-\(b\) quadratic variation survives, giving \(\operatorname{tr}(M^2H_0^2)\).

Finally, in \(H:Tb\), both \(T_0\) and \(b_0\) vanish. The only surviving contribution pairs the diffusion \(Q_0\) of \(T\) with the diffusion \(H_0\) of \(b\), while the outside \(H_0\) is fixed. Its contraction is exactly \(Q_0[H_0,H_0]\), with no additional factor two because these are two different factors in the product. Substitution into CH10 gives the constants \(24,12,-6\) in CH13.

For any centered real vector with covariance \(M\), the fourth-cumulant contraction with symmetric \(H\) is
\[
Q[H,H]
=\operatorname{Var}(Z^THZ)-2\operatorname{tr}(MHMH).
\]
Both Gaussian pair contractions are needed for the factor two. The variance is nonnegative. Also
\(\operatorname{tr}(MHMH)=\|M^{1/2}HM^{1/2}\|_{\rm HS}^2\ge0\).
Using \(M\preceq I\) bounds both matrix traces in CH13 by \(\|H_0\|^2\), giving exactly
\[
V''''(0)\le\|L_0\|^2+48\|H_0\|^2
\le\|L_0\|^2+192A.
\]
This check does not assume a sign for the overlap fourth cumulant.

## 5. The connected source tensor is correctly left open

Centering \(m\) removes its singleton cumulant. At zero field the only nonzero subtractions in the five-variable cumulant consist of \(m-1\) and two observation positions in one block, and the remaining pair in the other block. There are six such choices of positions. This gives CH15, with repeated-index multiplicities included.

The raw numerator and those six products can contain cancelling disconnected pieces. A bound for the whole Hilbert–Schmidt norm does not follow by subtracting separate moment bounds. CH16 is therefore correctly stated as an unproved next target, and this review does not certify it.

One can also see CH17 directly from the finite exponential family: the normalized source mean is \(\sum_b p_bF_b(h_b)\). Any derivative involving more than one physical component vanishes; a derivative within one component equals \(p_b\) times that component derivative. Squaring and summing gives the displayed exact tensorization. It reduces the desired connected bound to connected physical graphs without proving that bound.

## 6. The binary cubic coefficient is different

Write the binary even numerator as \(tE_2+t^2E_4+\cdots\) and its output density as \(1+tZ_2+\cdots\). Then
\[
E_\nu(E_t^2/Z_t)
=t^2E_\nu E_2^2
+t^3E_\nu(2E_2E_4-E_2^2Z_2)+O_I(t^4).
\]
The degree-two and degree-four Walsh characters are orthogonal, so the first cubic term vanishes. In the second, three unordered edges must form a triangle on distinct coordinates. Counting the two orders of the two numerator edges for every denominator edge gives precisely \(\operatorname{tr}(H_0^2K_{\rm off})\), with coefficient one.

The diagonal of \(H_0\) vanishes because \(q_i^2=1\). Thus the quadratic coefficient is \(\|H_0\|^2/2\). Actual ferromagnetic source coefficients and off-diagonal overlap entries are nonnegative, so the triangle sum is nonnegative. Subtracting the diagonal covariance part and then using \(K\preceq I\) gives the bound stated after CH18. The Gaussian formula includes that diagonal part and cannot be substituted for the binary one.

## 7. Regularity, critical scope and review decision

For a fixed finite observation set and any fixed bounded source observable, all exponential-family derivatives of a fixed order are bounded. Their denominators are finite sums of positive terms and their normalized derivatives are cumulants of bounded variables. Repeated Itô differentiation and finite right Taylor expansions at zero are therefore justified at the fixed experiment.

The already constructed critical source with each fixed nonnegative summable weight is bounded, since its spin sums are uniformly bounded and its variance is positive. Conditioning on the finite observation vector reduces it to finitely many bounded conditional values. The derivative identities therefore apply directly in that actual state. No new thermodynamic exchange of a full quenched conditional law is needed. Physical coefficient bounds are the previously reviewed ones.

The source tensor bound, the positive-time hierarchy, and a scale-independent even-posterior estimate remain unproved. The initial cubic sign and fourth-derivative identity are actual new exact information but not a uniform remainder theorem.

**Decision: PASS for all CH1–CH18 formulas and scopes after the stated one-sentence output-law clarification.** No numerical experiment or repeated earlier certificate is required. The final canonical manuscript is 371ca7e76cfa575fad2216940cf4a22104cd8380dac88215b396524ffcbcdb38, following review-status metadata updates only after the clarified mathematical freeze. The handoff note at this review stage is acd7e670a165dece39a5de26588c210c82788820c3b262bd47f33a3d7b310e12. The author identified one missing joining sign in this review's display of the already correctly reconstructed H equation; its drift is now displayed with an explicit minus sign, without any change to the derivation or verdict.
