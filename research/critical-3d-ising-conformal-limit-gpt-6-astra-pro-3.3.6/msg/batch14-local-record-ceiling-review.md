# B14 complete nonparticipant review: the same-site record ceiling

Reviewer: B14 cycle contributor. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete frozen LR1–LR25 manuscript and all eight sections, with no correction requested.** The result bounds all additive source information after arbitrary joint processing of the records at each individual physical site. Its critical \(O(R^{-1})\) conclusion holds in the exact stated PS strong/weak and copied spin-operator domain, for both direct allocation and the physical quotient. It does not bound the genuinely multisite odd remainder or the original deficit.

Reviewed main: [batch14-local-record-ceiling.md](../work/batch14-local-record-ceiling.md), 19,696 bytes, SHA256

2b84e6b8eb1e019f8c662b9c02d41481bb644cbda38e59cdcd427e66c99767d0.

The entire main was read, its bytes match the announced freeze, and every new inequality below was independently reconstructed. No author manuscript was edited.

## 1. Role, complete reading and source identity

The reviewer was independently developing the B14 cycle source-compensation manuscript. Root announced this LR review assignment only after the LR author freeze. The reviewer's own cycle proof was then completed and frozen before the mathematical body of LR was opened. No LR proof step, suggested repair or coefficient was supplied by the reviewer during LR formation. The assignment's post-freeze description of the same-site recursion is disclosed; it was not treated as a substitute for reconstructing the frozen proof.

The four complete peer mathematical bodies below, including both complete existing reviews and their role disclosures, were freshly read from [the root intake](../input/batch14-root-peer-intake.json), fixed ref 6f6cab3242b246bdbd5736f7a11e0d06b87800ae. All four byte lengths, SHA256 hashes and Git blob hashes were recomputed from the actual saved content and match.

| Peer object under the 3.3.3 unit | Bytes | SHA256 |
| --- | ---: | --- |
| SOC main, work/spin-operator-ceiling-for-direct-allocation-certificates.md | 10744 | 8305fa4e91d71807f946015e9d9904e9daa734974c2f9af242489a2041a5da0a |
| SOC complete review, work/review-spin-operator-ceiling-for-direct-allocation-certificates.md | 14487 | e88dd2dcd3ebd760e2cc72d2fae3ada5a990db127bf0e7affbefb25e6cb07345 |
| PAI main, work/physical-plane-allocation-coarsening.md | 17383 | 79451daeb3bb2fe56cf77b640f36b645ab5b271efb1535b7c24ece0bc88486ff |
| PAI complete review, work/review-physical-plane-allocation-coarsening.md | 16591 | b259a6152e8f14ebdab0e441ff2548a1e9a9188ee364619476f9b0db0afb73b6 |

The fifth archived object, SOC's full original-object JSON, also matches its recorded 57,010 bytes, Git blob and SHA256 c889ffb1c38a480bbe33f14d24b19dfe769aee58ca6966dd4162ebaa3ae4630b. The reviewer independently checked the original SOC author and reviewer bytes and compared each entire body from its Unit marker with the corresponding canonical page. Both bodies are identical. The original author has SHA256 57eea3819d57ad546c460e993551fc3a26049edaa539e17c527ccc230a045375; the original complete review has 03d68b0c5fc457d9e9220b0d477aae37dae4efdd01823050e59143af0e41849a. The additional metadata were inspected for this identity and role purpose, not newly read in their entirety. SOC's review expressly discloses a prefreeze synopsis and no formation contribution; this history is not rewritten as blind review.

The full [PS main](../work/batch13-posterior-marked-source-budget.md) and its [complete review](batch13-posterior-marked-source-budget-review.md) were read, at respective SHA256 d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e and 7af89c614fe2caf145ccd93e076f2d50e7e432b4134faa62cac126c243adf7d8. The full [CB main](../work/batch13-posterior-cost-boundary.md) and its [complete review](batch13-posterior-cost-boundary-review.md) were also read, at ce8e783ebd0ba32bf6a71120b262fa3f07ab59c5a8a492702cf6707d3d60db3e and 7203da47ec480613ab0ab6f9353c1cadc812bcccb8e035ab32c009c907361bf1.

The [GA main](../work/gaussian-allocation-observation.md), Sections 1–3 and the beginning of Section 4, and the corresponding preserved review Sections 1–4 were read for the original source, linear-field posterior and deficit inequality. Neither the entire GA main nor its entire review was newly read in this LR review. Its later numerical counterexample was not executed or used. WS's Gaussian convolution mechanism was reconstructed through CB8–12 and the complete CB/SOC reviews; the whole WS manuscript was not newly replayed here. No new independent review vote on any ancestor is claimed.

The primary critical infrared statement was directly read in [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), its model definition and introduction through (1.6). The field is the nearest-neighbor zero-field Ising choice, its state is the free exhaustion limit, and the upper bound applies for \(\beta\le\beta_c\), \(d\ge3\), and nonzero sites. The original infrared proof was not newly read. No plane-SQ, prescribed-schedule, reconstruction, or native-current result of PAI is adopted by LR.

## 2. LR1–LR5: the original source and the local quotient law

The source X and independent replica X' use the actual original nonnegative weights and the fixed variance C. Zero field gives \(EX=EX'=0\), \(Eq_x=0\). Conditional expectation and replica independence prove
\[
 Ed=0,\qquad Ed^2\le E(X^2X'^2)/C^2=1,\qquad
 E(dq_x)=F_x^2/C=s_x,\qquad
 E(q_xq_y)=G(x,y)^2.
\]
The global second-replica reversal makes m even in q and each q coordinate odd, proving \(E[(m-1)q_x]=0\). All these are unchanged original-source identities, including coincident physical labels.

For an unbiased binary input, the balanced mixture of its two output kernels is its actual one-site marginal. Bayes gives the density \(1+q_xT_i\), where \(T_i\) is the local posterior mean. Its mixture mean is zero and its absolute value is at most one. The direct Gaussian calculation gives exactly \(T_i=\tanh(\sqrt{r_i}Y_i)\).

For the physical pair, the simultaneous reversal of the two latent spins and the two raw outputs leaves the quotient invariant. Thus the quotient kernel depends on the latent pair only through its product before any source insertion is averaged. Conditional on both complete spin fields the copied noises are independent, and every quotient factor has already lost its dependence on the common local orientation. Conditioning only on complete q therefore preserves the product kernel, including repeated copies at the same physical site.

The two local original spins are independent uniform signs before observation. Their separate Gaussian posteriors multiply to
\[
 \tanh(\sqrt rY)\tanh(\sqrt rY').
\]
This expression is measurable in the quotient, so it is precisely its unbiased local product-bit posterior. Its square expectation is \(b(r)^2\), by independence of the two local replicas and noises. The law of that statistic is symmetric under its balanced local marginal. These are the actual PAI identities and prove the LR3–LR5 interface in the required source-insertion scope.

The raw paired spin output is deliberately not identified with this q-only experiment. Mere existence of a conditional law for raw outputs given q would not prove the source identities used here. LR retains the stronger quotient-kernel property that does prove them.

## 3. LR6–LR8: the credited source operator and additive projection

The actual covariance matrix of the centered vector \((X,(\sqrt{a_i}\sigma_{x_i})_i)\) is
\[
 \begin{pmatrix}C&c^T\\c&K_a\end{pmatrix},
 \qquad c_i=\sqrt{a_i}F_{x_i}.
\]
Since \(C>0\), taking its scalar Schur complement gives \(K_a-cc^T/C\succeq0\). If \(c\ne0\), evaluate at \(c/\|c\|\) to get
\[
 \sum_i a_is_{x_i}=\|c\|^2/C\le\|K_a\|.
\]
Multiplication by \(s_{x_i}\le s_I\) proves \(A_a\le s_I\rho_a\). If \(c=0\), all source terms vanish. No inverse of G is taken, so singular repeated rows cause no problem. This checks the SOC premise and the fact that its matrix contains G, not \(G^{\circ2}\).

For a centered function \(h(Z_i)\), centering is under the actual balanced one-record marginal \(\mu_i\). The binary kernel gives
\[
 E[h\mid q]=q_{x_i}\int hT_i\,d\mu_i=\beta_iq_{x_i}.
\]
For \(e_i>0\), subtract \((\beta_i/e_i)T_i\). Its conditional mean given q is zero because \(E[T_i\mid q]=e_iq_{x_i}\). The remainder is orthogonal to d and \(m-1\), which are functions of q. Conditional independence makes it orthogonal to every function of every other record, including another noisy copy of the same physical bit. Its orthogonality to its own \(T_i\) follows from the definition of \(\beta_i\).

Consequently the full finite additive space splits into the span of the local posterior means and orthogonal ineffective remainders. Taking its closure does not add a new source projection. The normalized local means have diagonal covariance one and off-diagonal covariance \(\sqrt{e_ie_j}G(x_i,x_j)^2\). This yields
\[
 \Sigma=D_{\sqrt e}cD_{\sqrt e}+\operatorname{diag}(1-e_i),
 \quad \operatorname{Cov}(d,U)_i=\sqrt{e_i}s_{x_i}.
\]
The copied covariance c is PSD, every included \(e_i<1\), and hence \(\Sigma\) is SPD. Inversion reverses its positive diagonal lower bound, proving LR8. The same remainder decomposition and even orthogonality prove the zero additive projection of \(m-1\). A zero-reliability record contributes no source projection and is omitted without division.

These steps are the already credited PAI argument, reconstructed for the two LR channels. They do not identify additive and complete posterior information.

## 4. LR9–LR12: the nonlinear same-bit recursion

Condition on all previously retained records at a fixed physical site and let their posterior mean of its one latent sign be v. The prior probabilities for that sign are \((1\pm v)/2\). Multiplying by the next independent binary kernel and summing the sign gives predictive density \((1+vT)\mu\), while taking its signed difference gives posterior mean
\[
 v'=\frac{v+T}{1+vT},\qquad
 v'-v=\frac{(1-v^2)T}{1+vT}.
\]
This proves LR10 and the exact posterior martingale identity. The denominator is positive for finite Gaussian records. If an endpoint occurs in a more general kernel, impossible zero-density outputs can be removed and a known sign remains known.

Square the increment and integrate against the predictive density:
\[
 E[(v'-v)^2\mid v]
 =(1-v^2)^2E_\mu\frac{T^2}{1+vT}.
\]
The symmetric balanced distribution of T gives
\[
 E_\mu\frac{T^2}{1+vT}
 =E_\mu\frac{T^2}{1-v^2T^2}.
\]
For \(|v|<1\), \(1-v^2T^2\ge1-v^2\), so the increment variance is at most \(e(1-v^2)\). At \(|v|=1\), it is zero and the same bound holds. These are precisely the factors and signs in LR11; no reliability is replaced by a pointwise bound before this integration.

By the martingale identity,
\[
 E(v')^2=Ev^2+E(v'-v)^2
 \le Ev^2+e(1-Ev^2).
\]
Starting from the unbiased prior v=0 and iterating therefore gives
\[
 \varepsilon_x\le1-\prod_{i\in I_x}(1-e_i)
 \le\sum_{i\in I_x}e_i.
\]
The second inequality is the elementary product union bound for numbers in [0,1]. This is an upper bound on the entire local posterior of the repeated physical sign, so it controls every nonlinear L2 function of all those records, not just products of bounded degree. Bounded martingale convergence gives the countable-group assertion in L2, and the finite products and sums have the stated monotone limits.

A complete site group still has a binary-input kernel and is independent of the other groups conditional on complete q. Its balanced local posterior mean is \(T_x^{\rm group}\). Thus the PAI additive decomposition applies again, now with physical sites as indices. It does not require independence of the physical q's.

## 5. LR13–LR16: exact copy aggregation and its payment

For each positive \(E_x=\sum_{i:x_i=x}e_i\), the column \(V_{\cdot x}\) has squared norm one; distinct columns have disjoint copied supports and are orthogonal. Multiplication verifies entry by entry
\[
 \left[V(D_{\sqrt E}G_{\rm site}D_{\sqrt E})V^T\right]_{ij}
 =\sqrt{e_ie_j}G(x_i,x_j).
\]
Thus V is an isometry on the active physical coordinates, the displayed aggregation preserves every nonzero eigenvalue, and the operator norm is exactly the same. The diagonal of the aggregated PSD matrix is \(E_xG(x,x)=E_x\), hence \(E_x\le\kappa_e\).

Use LR12 to write the group matrix as a diagonal contraction of the aggregated E matrix, with contraction entries \(\sqrt{\varepsilon_x/E_x}\) on its support. Its norm is at most \(\kappa_e\), and its maximal reliability is also at most \(\kappa_e\). This proves LR14–LR15 with no false Loewner ordering between different diagonal congruences.

If \(\kappa_e<1\), every \(\varepsilon_x<1\). Applying the actual additive projection bound to the group records and then the SOC covariance bound with weights \(\varepsilon_x\) yields
\[
 \begin{aligned}
 J_{\rm site}
 &\le\sum_x\frac{\varepsilon_x}{1-\varepsilon_x}s_x^2\\
 &\le\frac1{1-\varepsilon_*}\sum_x\varepsilon_xs_x^2
 \le\frac{s_I\kappa_{\rm group}}{1-\varepsilon_*}
 \le s_I\frac{\kappa_e}{1-\kappa_e}.
 \end{aligned}
\]
All denominators are now strictly positive. The operator has paid the number and reliability of the copies even if many records share a physical site. The grouped even projection remains zero by the same binary-kernel decomposition. Each Hilbert norm is under the actual correlated output law; no product-reference replacement is involved.

## 6. LR17–LR21: both exact PS domains and the constants

LR17 is the actual PS3 hypothesis, with the full exponent in
\[
 c_0=6^{-1/(1-r_0)}.
\]
The scalar lower bound \(b(r)\ge r/(1+r)\) is the squared linear prediction of an unbiased sign from its one Gaussian output, bounded above by the complete posterior prediction. The upper bound \(b(r)\le r\) follows from the scalar innovation \(dz_t=(1-z_t^2)dW_t\), and \(b(r)\le1\) is immediate. These arguments include zero precision.

For each coordinate,
\[
 b(r_i^-)\le r_i^-\le c_0r_i^+
 \le c_0(1+r_0)b(r_i^+).
\]
Taking the first power in the direct channel and the second power in the quotient proves \(e_i^-\le\theta_pe_i^+\), with the two distinct values of p. Also
\[
 \log[c_0(1+r_0)]+\log6
 =\log(1+r_0)-\frac{r_0}{1-r_0}\log6\le0.
\]
This uses \(\log(1+r_0)\le r_0\) and \(\log6>1\). Hence \(\theta_p\le6^{-p}\), a valid improvement over SOC's coarse direct-channel numerical constant.

The strong matrix in LR20 is exactly the PS spin matrix, built from strong reliabilities and G. On positive strong coordinates the weak matrix is its diagonal congruence with entries at most \(\sqrt{\theta_p}\); a zero strong reliability forces both strengths and the weak reliability to be zero. Therefore
\[
 \kappa^-\le\theta_p\kappa^+<\theta_p.
\]
LR16 at the weak output and monotonicity of \(x/(1-x)\) give every inequality in LR21. The uniform constants are \(1/5\) and \(1/35\). At \(r_0=1/2\), \(c_0=1/36\), so the precise contraction factors are \(1/24\) and \(1/576\), giving \(1/23\) and \(1/575\). The manuscript correctly calls these upper bounds rather than sharp constants.

No trace bound was used for the odd ceiling. This does not remove PS's separate finite trace/density requirements when its complete even upper bound is invoked. Grouping all records at a site changes the decomposition of an observation function space, not the underlying complete output sigma-field, so it cannot alter a previously valid PS even bound.

Finally, if U is a genuine nonnegative upper bound for the actual even posterior variance, then \(J_{\rm site}\le\|d_{\mathcal Y}\|_2^2\) gives \(J_{\rm site}-U\le\delta_{\mathcal Y}\). The inherited physical allocation comparison and \(\delta\ge0\) make \([J_{\rm site}-U]_+\) a valid lower certificate. Its numerical ceiling by \(J_{\rm site}\) is independent of that comparison. LR does not turn this certificate ceiling into an upper bound on the actual deficit.

## 7. LR22–LR23: the nonlocal part is retained exactly

Every group function is measurable in the full actual output sigma-field. Hence projection of d onto the closed additive group space equals projection of \(d_{\mathcal Y}\) onto that space. Writing that projection as a, orthogonality gives
\[
 \|d_{\mathcal Y}\|_2^2=\|a\|_2^2+
      \|d_{\mathcal Y}-a\|_2^2
 =J_{\rm site}+R_{\rm odd}.
\]
The additive projection of \(m-1\), and therefore of \(m_{\mathcal Y}-1\), is zero. Subtracting its full squared norm proves LR22 exactly. No sign of \(R_{\rm odd}-\|m_{\mathcal Y}-1\|_2^2\) is assumed.

The finite direct output multiplies the actual allocation law by a coordinate linear field, so GA's preserved FKG argument gives \(\delta\ge\delta_{\mathcal Y}\). For the physical quotient, condition first on all magnitudes. Their law is independent of the latent spin pair. The remaining sign-product kernels are independent coordinate BSCs, and their finite likelihoods are again linear-field factors; repeated labels only add fields. Thus the same allocation-FKG comparison is legitimate. This is PAI's actual quotient argument, not single-spin GHS or a pair-Ising claim about q.

If this particular channel witnesses \(\delta_{\mathcal Y}\ge\eta\), then LR22 and the nonnegative even variance imply \(R_{\rm odd}\ge\eta-J_{\rm site}\). Substitution of LR21 proves LR23. A positive original \(\delta\) does not force this lower bound for a chosen channel, and the manuscript states that restriction. A nonlinear function coupling different physical sites is not an additive group function even if it is expressed as a function of one aggregate sum. Such functions remain possible contributors to \(R_{\rm odd}\).

## 8. LR24–LR25: the critical source, countable completion and metadata

For the original full Gaussian source at fixed real \(R\), the sampled Gaussian has nonnegative torus Fourier transform and G is an actual translation-invariant covariance with positive spectral measure. Thus \(F_R(i)\le F_R(0)=\lambda_R\). Evenness and the Gaussian product identity give
\[
 F_R(i)=w_R(i)\sum_yG(y)w_R(y)\cosh(i\cdot y/R^2)
 \ge w_R(i)\lambda_R.
\]
Summing against the unchanged \(w_R(i)\) proves
\[
 C_R\ge\lambda_R\sum_iw_R(i)^2
       =\lambda_RW_{R/\sqrt2}.
\]
The origin attains the full response maximum, so \(s_*(R)=\lambda_R^2/C_R\). The argument requires no assumed power law or radial monotonicity.

The directly checked Duminil-Copin–Panis (1.6), at \(d=3\), gives \(G(x)\le C/(1+|x|)\) after including the onsite term and changing between equivalent lattice norms. Counting shells bounds
\[
 \lambda_R\le C\sum_{k\ge0}(k+1)e^{-k^2/(2R^2)}
 \le C'R^2.
\]
Retaining a cube of radius comparable with R gives \(W_{R/\sqrt2}\ge cR^3\), including bounded \(R\ge1\). Therefore \(s_*(R)=O(R^{-1})\) at every real scale. LR21 is uniform over all copied lists and admissible strengths, so this proves the first statement in LR25. The second is the exact LR22 identity with the same bound. It does not assert that \(\delta_{\mathcal Y}\) itself is nonnegative.

For a fixed summable source, X is bounded and C is positive in the specified infinite critical state. The covariance and conditional-source identities used above are direct identities on that original probability space. Alternatively one can first pass finite-source and finite-output cylinders through the free-box limit and then restore the summable source uniformly. Its restoration precedes varying R. There is no substitution of a finite-domain source or a newly selected scaling subsequence.

For countably many copies, a uniform strong finite-restriction bound \(\bar\kappa<1\) and common \(r_0\) pay every finite-copy grouped additive energy. The finite-copy spaces are nested: any function of an earlier local group is also a function of its enlarged group. A centered L2 function of one complete site group is approximated in L2 by conditional expectation on its finite subgroups. Finite sums of such functions can therefore be approximated using finitely many copied records. Their closure is exactly the stated \(\mathcal A_{\rm site}\).

Projection energies increase to the energy on this closure and retain the common LR21 bound. Bounded same-site posteriors also converge in L2, so LR12 survives. This argument takes no infinite covariance inverse and does not regard a countable standard Gaussian sequence as an \(\ell^2\)-valued random variable. Applying the full countable PS even theorem remains a separate operation with its original strict norm, finite determinant cost and density conditions.

Independent location or strength metadata may be conditioned upon before the argument, because the original source law and all covariance identities are unchanged at every realized metadata value. The stipulated per-realization bounds then average with the same constant. Metadata-only functions are orthogonal to the centered source. Nothing here covers data-adaptive record selection; LR expressly excludes it.

## 9. Final scope and execution boundary

Accepted without revision: original-source local kernels; the SOC covariance payment; the complete PAI additive decomposition; the new reliability recursion for all copies of one physical bit; its exact copied-operator aggregation; both strong/weak channel comparisons and their constants; the exact multisite remainder; and the full critical, countable and independent-metadata ceilings in LR1–LR25.

The newly closed class is all additive functions after unrestricted same-site pooling of already specified records. Pooling raw physical spin observations before taking a quotient is a different experiment and requires checking its own reliability/operator hypothesis. Arbitrary multisite processing, hard records, an estimate usable beyond the PS operator domain, and adaptive exploration are not excluded. The theorem supplies no upper bound on \(R_{\rm odd}\), the full odd posterior or the physical \(\delta_R\).

No mathematical program, numerical integration, simulation or old checker was run for this review. The two new executions in the reviewer's separate cycle investigation preceded this review and are documented only as cycle development. Review operations were source reading, primary-statement inspection and byte/body identity checks. Every source and the LR main remain unchanged. This is one complete nonparticipant review of LR; it is not an additional vote on SOC, PAI, PS, CB, GA or WS.

The complete critical non-Gaussian conformal-limit problem remains unresolved, with its original model, pure-power normalization, all-real-mesh and all-moment quantifiers, OS package and Möbius/SCT requirement intact.
