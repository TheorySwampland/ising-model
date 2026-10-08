# Independent review of total natural dose and growing-plane comparison

Batch 93 adoption, 2026-10-08 UTC: exact completed review raw blob 693c3dbeb8de17e6348089bdf00c8c787c861e7e, concerning author raw a853a0e0c53e8e4382ce82dbd6580640d34c5080; this insertion adds no review vote and changes no frozen proof. See [the adoption audit](../input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. Reviewer: retained_profile_continuation. **PASS for NDT1–NDT26 and all unnumbered arguments in their stated scope; no mandatory mathematical or scope correction.** This is a complete nonauthor review of the new NDT theorem, not a new independent review of all its ancestors or a solution of the original Ising problem.

The immutable target is total-natural-dose-and-growing-plane-comparison.md, Git blob a853a0e0c53e8e4382ce82dbd6580640d34c5080, 27,282 bytes / 364 LF, SHA256 8181b7ab252cb1cab5d74ebb5cf7f7f2d70c51d2c1025099c71d9ca2d7491100. Its complete source ledger, identity protocol and freeze were fetched, identity-checked and read in full. All four remain unchanged. The author helper was read as data and never executed.

Current_six_degree_continuation developed the new proof; root supplied the disclosed prefreeze angular-endpoint, branch and schedule checks. Both have author-side roles. Before the true freeze I had only the task description and prepared existing-source roles; I neither saw the new proof nor suggested its construction or repairs. My old RLS complete independent review is retained and rebound below. Older FP/DX/SHF authorship and CT/MNP review roles are disclosed without another ancestor vote. UPF/FPG/RFG are separate work and not NDT premises. I did not read or rely on the newer FUV proof or its PASS as a substitute for the NDT argument.

## 1. The actual experiment and the quantity being controlled: NDT1–4

The model remains the critical free zero-field nearest-neighbor model and the original SQ list. The full Gaussian source, its \(V_R,\lambda_R,\delta_R\), and the Gaussian transverse plane norm \(\Lambda_R\) are unchanged. The exact plane norm scales as \(\lambda_R/R\) on this list. Translation changes the restricted original profile by the positive scalar \(e^{-s^2/(2R^2)}\), which cancels in its own covariance norm. Therefore the natural rate on height \(s\) is \(\zeta_R/\Lambda_R\), not the bulk Gaussian restriction with an uncancelled normal factor.

The geometry is the actual ordered-source-pair-plus-vacuum complete positive component under \(\mathcal Q_R\), independent of the observation spin sample. Physical repeated marks retain the root. The alternative uses one genuine free-complement spin field and zero signal at deleted coordinates. Neither the native odd set, a source-tilted geometry, independent vacancy, nor a matched Gaussian denominator is inserted.

For a finite-support height probability \(\pi\), \(z_\pi=\pi_s\zeta_R\), \(\nu_\pi=z_\pi/W_2\) is a probability and \(q_\pi=z_\pi/\Lambda_R\) has total rate \(W_2/\Lambda_R\). For copies with strengths \(\alpha_j\), a physical-site orthogonal rotation of their independent Gaussian noises retains the signal coordinate with squared signal amplitude \(\sum_{j:S_j=s}\alpha_j\zeta_R/\Lambda_R\). All orthogonal coordinates are independent pure noise under both original and deleted laws. This preserves posterior projections and likelihood comparisons. Equal plane positions share the same spins, not independent spin draws. The product of these deterministic finite-dimensional rotations over the countable physical sites is legitimate; it requires no Gaussian sample in \(\ell^2\). Zero total strength gives only pure noise.

The four scalar quantities have the same experiment: \(H\) is the normalized complete linear residual, \(A\) the actual conditional variance, \(L=E_\mathcal Q e^{-tm_\pi}\), \(D=H-A\ge0\), and \(E=E_\mathcal Q[e^{-tm_\pi}\chi^2(P_C\Vert P_0)]\). The exact split \(H-L=D+E\) is proved on complete records before its positivity is used as an error bound.

## 2. Uniform probability-mixture geometry: NDT6–7

For every fixed root \(x\), the event \(\mathcal K_R(x,y)>L\) forces
\(1+|x-y|_\infty<R L^{-2/3}\). If the right side is at most one it is empty. Otherwise each translated plane contains at most \(CR^2L^{-4/3}\) eligible transverse sites, each of probability at most \(C/R^2\). Summing its height weights gives one, independently of how many planes occur. Averaging the root with the same probability proves the weak-\(4/3\) estimate, including the strict threshold, the diagonal and all coincident planes.

For the row estimate, dropping normal separation can only increase the inherited upper envelope. One transverse plane contributes a constant part \(O(R^2)\) and singular part
\[
 R^{3/2}\sum_{r\le R}(1+r)(1+r)^{-3/2}=O(R^2).
\]
Multiply by \(a_0\asymp\lambda_R/R^3\), divide by \(\Lambda_R\asymp\lambda_R/R\), and average \(\pi\). This proves a common row bound for every root, genuine descendant and restricted observer, with no \(K\) or support-size cost. It uses entrywise ferromagnetic domination, not Loewner domination of deletion losses.

QT's translated normal increment is an \(L^2\) bound \(C(|h|/R)^{1/4}\), exactly zero at \(h=0\). Translation invariance makes it independent of the starting height. Its proof retains the Schwartz overlap in the distant transverse region. Positive ferromagnetic moment bounds give uniformly bounded sixth norms for each translated Gaussian plane and the original bulk source. Minkowski therefore gives the same bounds for every probability mixture. It does not require independence of plane spins, or a small-sixth-moment bound for a signed plane difference.

## 3. The explicit window cost, descendant measure and cutoff: NDT8–10

Average each plane over its exact \(2h+1\) neighboring lattice layers. At any physical site, the sum of contributing \(\pi_s\)'s is at most one, so the averaged coefficient is at most \(BR\zeta_R/(2h+1)\). Its normal coordinate is within \((K+1)R\) when \(0\le h\le R\). Comparison to the original \(w_R\) therefore costs only \(e^{(K+1)^2/2}R/(h+1)\), including the bulk coefficient after increasing a fixed constant. Four-slot negativity gives the fourth power of this factor, hence exactly \(d_K=e^{2(K+1)^2}\delta_R\).

For \(U=X_a/\sqrt{V_R}\), \(a=w_R+BRz_\pi\), expansion of the fourth moment puts one replacement difference in \(L^2\) and the other three factors in \(L^6\). Covariance products are separately controlled by Cauchy–Schwarz. Thus the replacement error is \(C_B(h/R)^{1/4}\), and
\[
 0\le-\kappa_4(U)\le
 C_B\{d_K[R/(h+1)]^4+(h/R)^{1/4}\}.
\]
For \(0<d_K<1\), \(h=\lfloor R d_K^{4/17}\rfloor\) balances the terms. If \(h=0\), the replacement error is exactly zero and \(d_KR^4\le d_K^{1/17}\). At \(d_K=0\) the same zero-width choice works without division. If \(d_K\ge1\), the uniform sixth norm bounds the entire fourth cumulant by a constant. This proves the \(\min(1,d_K)^{1/17}\) statement in all branches. No large-\(K\) moment constant is concealed.

The descendant step invokes exactly the adopted CLK16 all-physical-label, zero-field fourth-order comparison through VPR16. It is not a higher-cumulant or signed-posterior monotonicity assertion. Embed a genuine finite descendant, zero its removed interactions/source coefficients, apply that finite comparison, and pass the original summable source. Hence \(D_{a,H}\le C_B V_R^2\bar d_K^{1/17}\) with the original \(V_R\).

The local normalizer is removed before estimates. Write \(c_H=V_{a,H}/V_R\) and retain \(c_HE_{\mathcal Q_{a,H}}\) as a positive undivided measure divided by \(V_R\), zero when the source mass is zero. The exact component response and GKS give
\[
 c_HE b_C^H(i,z)\le
 \frac{F_{a,H}(i)F_{a,H}(z)}{V_Ra_0}\le C_B,
 \qquad b_C^H=\Delta_CG_H/a_0.
\]
Indeed \(F_{a,H}\le G w_R+BRGz_\pi\le C_B\lambda_R\); the row estimate pays this uniformly at every height. Since \(a\ge Rz_\pi\), contracting the fourth response in the other two slots yields
\[
 c_H\int Eb_C^H\,d\nu_\pi^{\otimes2}
 \le\frac{D_{a,H}}{2V_RR^2\Lambda_RW_2}
 \le C_B\bar d_K^{1/17}.
\]
The factor \(R^2\Lambda_RW_2\asymp V_R\) is essential. No lower bound on \(V_{a,H}\) or change of original target denominator is used.

Exactly \(q_\pi=z_\pi/\Lambda_R\) and \(a_0=\Lambda_R/W_2\) give
\(\Gamma_{\pi,H}=\int(b_C^H)^2d\nu_\pi^{\otimes2}\).
On the low region use \(b^2\le C Lb\); on the high region use \(b^2\le C\mathcal K_R b\) and the pointwise undivided mean. Tail integration, including its boundary term, gives
\[
 c_HE\Gamma_{\pi,H}\le C_B
 [L\bar d_K^{1/17}+L^{-1/3}].
\]
Taking \(L=\bar d_K^{-3/68}\) gives exponent \(1/68\). Zero integrated mean gives zero square by positivity/Tonelli. All repeats remain, and removing observer coordinates only decreases the square.

## 4. Exact signed reoptimization and small total strength: NDT5, NDT11

The finite identities are the adopted arbitrary-rate VPR algebra. The two-vacuum root-deletion process and the positive-source component law are different geometries; the squared-loss identity relates the precise observables:
\[
 E_z^{00}[(\Delta_z F_i^a)^2]
 =V_{a,H}E_{\mathcal Q_{a,H}}\Delta_CG(i,z)^2.
\]
It follows by subtracting the common visit term in the two-visit identity from the expanded deletion of \((F_i^a)^2\). In the diagonal case both sides are \((F_i^a)^2\). This is not an independence assertion.

For the actual linear quadratic, reoptimization after \(G'=G-\Delta\) gives
\[
 \psi_t(G')-\psi_t(G)
 =-r_t^{\mathsf T}\Delta r_t
 -t(\sqrt q\Delta r_t)^{\mathsf T}
      (I+t\sqrt qG'\sqrt q)^{-1}(\sqrt q\Delta r_t).
\]
The last inverse is a positive contraction because \(G'\) is a covariance; \(\Delta\) need not be PSD and no matrices commute. The row bound fixes \(t_0C\le1/2\) before choosing \(B\). A genuine descendant Neumann series then gives \(|r_t|\le w_R+BRz_\pi\), using \(\lambda_R/\Lambda_R\le CR\). This choice is independent of \(K\) and support size and is not circular.

Entrywise loss positivity, the inverse contraction and the exact squared-loss identity bound the nonnegative remainder by \(C_BV_R\bar d_K^{1/68}\) in every descendant, including empty ones. Differentiating \(P_s^q\psi_{t-s}\) gives \(-(t-s)P_s^q\mathcal R_{t-s}\). Integrating and using positivity of the Markov semigroup proves the \(Ct^2\bar d_K^{1/68}\) bound. It never propagates an inequality through \(I-T_z\), and never resets a posterior signed field to a free state. The final Laplace transform is again under the original \(w_R\)-marked law; the auxiliary source was only an envelope.

## 5. Full-record existence and the one-ray laws: NDT12–13

At each fixed \(R,\pi,t\), \(\sum q_\pi=W_2/\Lambda_R<\infty\). First fix a finite observer and pass genuine free outer boxes using ID's complete ordered marked/current TV convergence, genuine complement spin convergence for each fixed finite component, and the deterministic summable target tail. The common density bound
\[
 p_{C,I}^2/p_{0,I}\le\varphi_I
 \exp\{t\sum_Iq_i/2+2\sum_I\sqrt{tq_i}|y_i|\}
\]
is integrable and independent of the domain/component at those fixed parameters. The denominator uses the original zero-mean Jensen bound, not a covariance-matched Gaussian. Countable-component dominated convergence therefore passes the finite true-output/current identity.

On the joint reference \(\mathcal Q_R(dC)P_{0,t}^\pi(dY)\), the finite-observer likelihoods are consistent mean-one martingales. The exact identity bounds their second moments by \(e^{t\sum q_\pi}\). Their joint \(L^2\) limit has the genuine alternative cylinder laws and total mass one. Squared likelihoods converge in \(L^1\); deterministic rate tails make survival factors converge uniformly in \(C\); linear and conditional projections converge separately in \(L^2\). Thus the complete split \(A=L+E,\ H-L=D+E\) is exact for every finite total strength. The exponential bound is used for fixed-radius construction only.

For a translated plane, the bulk-coordinate multiplier \(q_s/(w_R/\lambda_R)\) is bounded at each fixed \(R,s\), even though not uniformly in scale or height. The \(A^*A/AA^*\) identity identifies \(\|B_s\|=1\). Consequently the probability mixture satisfies \(0\preceq B_\pi\preceq I\). This proves the stated linear residual spectral probability on \([0,1]\) without commuting different plane operators. Its resolvent is the Laplace transform of \(\ell E_0\). The exact first/two visits, with their diagonal labels, give
\[
 Em_\pi\le1,\qquad E(m_\pi^2+\Gamma_\pi)
 =2\langle v,B_\pi^2v\rangle/V_R\le2.
\]
Their fixed-radius passage has deterministic summable-rate majorants. A zero spectral atom is allowed; no whole-family joint spectral measure is asserted.

## 6. The quantitative Laplace lemma: NDT14–17

This new lemma is self-contained and correct for arbitrary probability laws on \([0,\infty)\). For \(t\ge t_0\), choose \(h=t_0/N\), \(p=t/h\ge N\ge2\), and \(y=e^{-hx}\). Under \(y=(1+\cos\vartheta)/2\), \(f_p=y^p\) is periodic Lipschitz. Direct differentiation gives
\[
 |f_p'|^2=p^2 y^{2p-1}(1-y)\le p/2.
\]
The maximum occurs at \(y=(2p-1)/(2p)\). The small-\(p\) endpoint failure is not used: \(t<t_0\) is handled solely by the original discrepancy bound.

For \(m=\lfloor N/2\rfloor+1\), the fourth power of the sine quotient is a nonnegative even trigonometric polynomial of degree \(2(m-1)\le N\). Its integral is \(\asymp m^3\), and its first absolute angular moment is \(O(m^2)\), by splitting at \(1/m\). After normalization its first moment is \(O(1/m)\). Convolution therefore approximates \(f_p\) within \(C\sqrt p/N\), while preserving its range \([0,1]\).

The resulting even trigonometric polynomial has cosine coefficients bounded by two. The monomial coefficient norm of \(T_k(2y-1)\) obeys \(a_{k+1}\le6a_k+a_{k-1}\), starting at \(1,3\), and is at most \(7^k\). Summing gives \(C7^N\), including \(N=2\). Each monomial expectation is the original transform at \(kh\in[0,t_0]\). Two approximation errors and the coefficient sum prove
\[
 \sup_{t\le S}|F_1(t)-F_2(t)|
 \le C_{t_0}\sqrt{(1+S)/N}+C7^N\epsilon.
\]
No mass moment, exponential tail, unstated approximation theorem or analytic-continuation rate is imported.

## 7. All branches and actual TV: NDT18–22

The two probabilities are exactly the original mass law and the one-ray exponential mixture. NDT5 gives their small-interval error \(C\bar d_K^{1/68}\). At \(\delta_R=0\), letting \(N\to\infty\) for each fixed \(S\) gives exact equality on every finite interval. The nonnegative split then gives zero damped error, and finite \(m_\pi\le\sum q_\pi\) at fixed \(R\) makes the actual TV zero. No existence of such a radius is claimed.

For \(0<d_K<1\), let \(D_K=\log(1/d_K)\) and \(N=\lfloor D_K/(136\log7)\rfloor\), used only when \(N\ge2\). Then
\(7^Nd_K^{1/68}\le e^{-D_K/136}\le7^{-N}\).
When \(d_K\ge1\) or the integer condition fails, the theorem explicitly retains only trivial \(H-L\le1\) and TV \(\le1\); there is no undefined logarithm. Zero total dose was already handled by pure noise.

For any positive cutoff \(A\), same-law Cauchy–Schwarz on \(m_\pi\le A\) and \(Em_\pi^2\le2\) give
\[
 {\rm TV}(\mathcal Q_RP_C,\mathcal Q_RP_0)
 \le\tfrac12e^{SA/2}\sqrt{\sup_{t\le S}(H-L)}+2/A^2.
\]
Taking \(A=\log N/[8(1+S)]\) gives \(e^{SA/2}\le N^{1/16}\). The square root of the approximation term contributes \((1+S)^{1/4}N^{-1/4}\), yielding exactly \(N^{-3/16}\). The remaining terms are \(N^{1/16}7^{-N/2}\) and \(C[(1+S)/\log N]^2\). This is actual complete-output joint TV with the original geometry marginal. It does not undamp chi-square or imply entropy convergence.

## 8. The prescribed growing original experiment: NDT23–26

For \(0<\delta_R\to0\), write \(L=e+\log(1/\delta_R)\), \(J=\log L\), \(M=\lfloor\sqrt J\rfloor\), \(K=\sqrt J\). Then \(J\ge1\), \(M\ge1\), \(K\ge1\), and all numbers are finite at each fixed radius. The exact original Gaussian height law obeys a uniform discrete Gaussian tail \(Ce^{-cK^2}\). The union bound gives failure probability \(CM e^{-cK^2}\le C\sqrt J\,L^{-c}\to0\), even for a very slowly vanishing defect.

On every good ordered location list, \(\pi_s\) is its empirical probability and total strength is \(S=\alpha M\). Its penalty obeys
\[
 D_K=L-e-2J-4\sqrt J-2\sim L,\qquad N\asymp L.
\]
Substitution gives exactly the gap bound \(C_\alpha J^{1/4}L^{-1/2}+C7^{-cL}\) and the TV terms \(C_\alpha J^{1/8}L^{-3/16}+C_\alpha J^{-1}+CL^{1/16}7^{-cL}\). Every term vanishes. Uniform conditional bounds allow averaging over the unchanged metadata law; bad lists cost at most their original probability. Shared geometry/location marginals make the joint TV exactly the conditional-TV average. No newly truncated or renormalized sampling law is used.

I freshly rechecked the exact RLS estimator calculation. Conditional on the spin configuration, heights sample the deterministic layer list independently; repeated heights keep the same spin values but independent channel noises. The sampling error is \((W_1^2K_0-V_R)/M\), and the independent noise error is \(W_1^2\Lambda_RW_2/(\alpha M)\). The first subtraction is retained and nonnegative. On the SQ, \(W_1^2\Lambda_RW_2/V_R\le D_*\), so risk is at most \(C_\alpha/M\le C_\alpha J^{-1/2}\). Conditional on the observed metadata this estimator is linear, so it also bounds the averaged best linear residual. The posterior risk is no larger.

Thus actual source recovery and the original-current complete-output comparison coexist in this very growing experiment. This does not transfer unbounded target risks between the two TV-close output laws, nor does the manuscript assert such a transfer. Total natural dose \(\alpha M\) diverges; total physical precision is \(\alpha MW_2/\Lambda_R\). All full-record and genuine-domain constructions are completed separately at fixed \(R\) before inserting the prescribed same-SQ schedule. No unspecified diagonal sequence is doing the work.

## 9. Reading depth, independent status and final boundary

The companion record distinguishes complete author-object reads from fresh source ranges. VPR544 LF was freshly read completely. Its complete review was freshly read at LF1–370, covering the exact finite laws, fourth comparison, signed remainder, full actual likelihood and spectral moments; its later material was not needed or claimed newly read. QT, NP, their reviews, ID and PC were read at the precise proof ranges recorded there. RLS's 287-LF original was already completely independently reviewed by me; the current 289-LF canonical is exactly that original with two adoption lines inserted. I independently checked that reversible binding and freshly read its LF1–126 estimator/calibration proof. No ancestor receives another review vote.

DS/NW/CLK's adopted finite interfaces are used through the fully read VPR proof and the specified VPR review ranges; I have not claimed a new complete audit of all their original texts or external primary papers. The new NDT polynomial lemma was reconstructed directly. Source blobs were freshly fetched and all exact identities checked; immutable path/ref provenance is the author's source index, not a freshly audited recursive tree. The received identity helper was never executed. Only my previously self-authored metadata helper was used for byte identities.

No mandatory revision was found. The conclusion remains conditional on a hypothetical defect-zero branch of the prescribed SQ. It supplies no positive Binder/native/thermal floor, late-clock height integrability, microscopic hard-plane recovery, all-real-mesh uniqueness, fixed scaling exponent or conformal invariance. The original problem remains open. Only new review orphan blobs are created; all author objects, old freezes, peer paths, trees, refs and Forum remain unchanged.
