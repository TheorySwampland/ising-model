# Complete nonauthor review of the cut-prior hypercontractive Gram transfer

Ising 3.3.9; 2026-10-12 UTC. Reviewer: **/root/source_split_review**. Mathematical author of the reviewed candidate: **/root/repeated_sector_bounds**. Candidate: **CPH-author-v1**. This is the separately designated, nonblind, nonauthor review of that candidate, not a second review of an ancestor.

**Mathematical conclusion: PASS for CPH1–22 and all unnumbered arguments within their stated finite scope. Required corrections: 0. Unresolved blockers: 0. Candidate repairs or byte edits: 0.** Final delivery is made only after the complete review text is personally read back and its exact identity is checked. Actual author reception is a separate subsequent act. No candidate or previously frozen source is edited.

## 1. Exact object, actual role, and review scope

The exact main is `/workspace/scratch/8adc72944d9b/cut-prior-hypercontractive-gram-transfer.md`: **25,817 bytes / 284 LF / 0 CR**, SHA256 `84cb6ac682a00daaacb08e546bf4737768e98fb9aa572a5efa6a3ad5c0e5f99e`, Git blob `ad0aabb1c5ceb48dc202ee14e9c67a9ff342c37d`.

Its exact author freeze is `/workspace/scratch/8adc72944d9b/cut-prior-hypercontractive-gram-transfer-author-freeze.json`: **18,780 bytes / 333 LF / 0 CR**, SHA256 `256328fa3d9da7c6f0025727a263892a9325c37fffded744d44137c143527e60`, Git blob `7b8d44d895a779a4ef19e266d67acb45e2b1c50e`.

I first opened the main only after the author's exact frozen handoff. I read all main LF 1–145 and 146–284, and the complete 333-LF freeze in a single separate output. Those reads were untruncated. Both five-part identities matched. At 2026-10-12T17:43:59.873379+00:00 I independently checked the freeze's main, 17 direct-source paths, and three preservation guards: **21 distinct paths, zero mismatches** in bytes, LF, CR, SHA256, or Git blob. Hashing a guard did not read its mathematical body.

I did not contribute to CPH's formulas, interpolation, cut-prior derivation, or critical calibration before this review. I am the author of older QTM and CGE material, and the designated reviewer of the now closed CWS source; the present CPH author previously reviewed CGE. Other earlier cross-review roles, including BIP, remain historical roles. Accordingly this review is nonauthor and nonblind with explicit dependency relationships, not independent of every ancestor in the whole research chain. My old CWS review and the author's actual CWS reception supply no CPH review vote.

The CPH-specific source-navigation helper is **/root/overlap_subdivision_review**. Its old-source locations and read-scope record are not CPH proof contributions, not my own source readings, and not mathematical reviews. Root supplied the original research target and scope, but no CPH proof steps. The author assigned this review along that already authorized continuation while root was reported interrupted by a stream error. During this review root explicitly reported actual recovery and directed me to finish the already assigned CPH review, with no remote or unit-stage writes. That later recovery does not retroactively change the assignment history or establish CPH adoption/publication. The CIG review, undelivered at CPH's freeze and subsequently reported delivered to its own author, is not opened, hashed, or used by me.

The review covers **CPH1–22 and all unnumbered arguments**, including regularity, zero-time conventions, empty/full cuts, source/rate/root degeneracies, the all-size critical estimate, source attribution and formation history. It is analytic reconstruction. No mathematical program, simulation, spin/current enumeration, quadrature, CAS, or received checker is used. Python is confined to text/JSON and deterministic file identities via `uv run --no-project python`. The only written object is this new scratch review.

## 2. Original finite contract and exact common output: CPH1–4

### 2.1 Rates, sources, and current law

The model has finite nonnegative unordered pair couplings and zero external field. Hence its probability is strictly positive on every finite spin configuration. The full nonnegative source remains \(X=\sum_xw_x\sigma_x\); unobserved source sites and observed source-free blocks are retained. The observation set is exactly \(I=\{i:q_i>0\}\), with \(s_i=\sqrt{q_i}\sigma_i\). The scalar cap \(\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1\) is imposed on this whole observation space. Adaptation \(q_iF_i\le w_i\) is not used to discard a source-free block or silently obtain its covariance cap. No sum-of-rates normalization occurs.

At zero field \(G\) is the covariance matrix, so \(A=\sqrt QG\sqrt Q\) is PSD, entrywise nonnegative, and has diagonal \(q_i\). Thus \(q_i\le\rho\), and \(\rho=0\) would force no positive-rate coordinate. The nontrivial contract explicitly uses \(0<\rho\le1\). An active root is an observed \(k\) with \(F_k>0\). If all such channels vanish, the raw source tensor vanishes and no division by \(F_k\) or \(T_0\) is made.

The factorial weights and the normalized partitions in CPH2 agree with RP's finite complete-union identity. More explicitly, the prior physical endpoint mixture is \(w_xG(x,k)/F_k\), followed by a current with parity \(x\triangle k\) and an independent vacuum current; their **complete positive-support union root component** is retained. Both currents outside that component give the square of the induced-complement partition ratio. Summing the unnormalized component weights for fixed marks gives \(G(x,k)\), and summing \(w_xG(x,k)\) gives exactly \(F_k\). This verifies the normalization in CPH2, with no alternative source distribution.

If \(x=k\), parity cancels but the marked root remains. In particular the singleton convention is the original \(W_{kk}(\{k\})=1\). Positive even edges, cycles, branches, repeated physical marks, and both exterior vacuum factors are present. No FK substitution, odd-edge-only support, current-support FKG, or posterior component law is used. The current construction is finite; no infinite-current limit is being inferred.

### 2.2 One Gram power and the complete denominator

Zero-field induced-domain comparison gives \(0\le B_C\le A\) entrywise. Neither \(B_C\succeq0\) nor a posterior deletion order follows or is used. On each supported pair for root \(k\),
\[
(B_C)_{kk}=(B_D)_{kk}=q_k,
\qquad g_k(C,D)\ge q_k^2>0.
\]
The original fourth-cumulant identity is
\[
-\kappa_{4,0}(X,s_k,s_i,s_j)
=2f_kE_{Q_k}(B_C)_{ij}.
\]
Squaring after the component mean and summing **all ordered** observation indices, including every coincidence, gives
\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2
=4\sum_k f_k^2E_{Q_k\otimes Q_k}g_k(C,D)>0.
\]
Therefore CPH2's \(\Pi_0\) has mass one with exactly one \(g_k\). This introduces no factorial, symmetrization coefficient, root change, or mean-square replacement. Independence of \(C,D\) applies only to the base \(Q_k\otimes Q_k\) used to expand that square, before the displayed Gram weighting.

### 2.3 Actual density, posterior, and deleted-signal ratio

For \(t>0\), Bayes' formula follows from
\[
\varphi_t(z-ts)
=\varphi_t(z)\exp\{z\cdot s-t\|s\|^2/2\},
\qquad \|s\|^2=q_\Sigma.
\]
The constant is the **squared** signal norm, and it can grow with the finite graph. Thus the full actual density is precisely CPH3 and the posterior of the original spins is \(\mu_z\). This same posterior is obtained from the whole observation history: the constant-drift Gaussian likelihood of that history depends on its endpoint through the displayed exponential. This sufficiency also supports the conditional-expectation martingale used below.

For the deleted-signal output, the squared norm is \(q_\Sigma-M_C\), and deleted coordinates retain their original Gaussian noise. Consequently
\[
\frac{p^0_{C,t}}{p_t}=e^{tM_C/2}R_C,
\qquad
p_tR_C^2R_D^2
=e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
This is CPH4 on one common \(\mathbb R^I\), with overlap in \(M_C+M_D\) counted twice. There is one output sample, no separate sign/field resampling, and no lost inverse third power. CPH's later full-spin cut output has constant squared norm \(q_\Sigma\), so it is a different auxiliary output, not \(p^0_{C,t}\). At \(t=0\), use the deterministic observation \(O_0=0\), \(R_C(0)=1\), and \(\mathcal L(0)=1\), rather than a Lebesgue-density formula at variance zero.

**Verdict on CPH1–4: PASS.** These are the unchanged finite RP/OGM contracts, explicitly reconstructed and accurately inherited, not newly claimed current identities.

## 3. All-real covariance and the entropy comparison: CPH5–6

I directly checked the primary DSS finite-graph setup, Theorem 1.1, Corollary 1.3 and the latter's differentiation proof. Its cap applies to arbitrary real, inhomogeneous physical fields, including \(h_i=\sqrt{q_i}z_i\) on observed sites and zero elsewhere. Finite ferromagnetic positive association gives nonnegative truncated pair covariances even at those mixed fields. Consequently the weighted covariance \(C_z=\operatorname{Cov}_{\mu_z}(s)\) is PSD and satisfies \(0\le(C_z)_{ij}\le A_{ij}\) entrywise. For arbitrary real \(v\),
\[
v^{\mathsf T}C_zv
\le |v|^{\mathsf T}C_z|v|
\le |v|^{\mathsf T}A|v|
\le\rho|v|^2.
\]
This proves CPH5. The usable Loewner conclusion is only \(C_z\preceq\rho I\). No nonscalar Loewner conclusion \(C_z\preceq A\), field-ray monotonicity, or covariance cap for arbitrary changes of prior has been inserted.

For a direct check of every constant in CPH6, write \(\Lambda(z)=\log\zeta_V(z)\). Since \(\nabla\Lambda(z)=m_z\), the segment integral gives
\[
\begin{split}
\Lambda(z+v)-\Lambda(z)-v\cdot m_z
&=\int_0^1(1-u)v^{\mathsf T}C_{z+uv}v\,du\\
&\le\frac\rho2|v|^2.
\end{split}
\]
For any probability \(\nu\ll\mu_z\), the finite Gibbs variational inequality applied to \(v\cdot s\) then gives
\[
D(\nu\Vert\mu_z)
\ge v\cdot(E_\nu s-m_z)-\frac\rho2|v|^2.
\]
Maximizing the displayed quadratic in \(v\) yields exactly
\[
|E_\nu s-m_z|^2\le2\rho D(\nu\Vert\mu_z).
\]
The comparison covers every probability on the original finite configurations, including ones obtained by a highly nonferromagnetic density. It does not assert that those new priors have a DSS covariance cap. The proof also avoids any need to invert a possibly singular signal covariance or to represent a boundary barycenter by a finite exponential-tilt parameter.

This entropy-versus-barycenter principle is established prior work. The author's Chen–Eldan attribution is supported by my own direct reading of Definition 29, Fact 30 and Lemma 31, and Lemma 40 and its proof in the specified primary v2 PDF. I also read the Section 3.2.3 martingale/entropy computation and Proposition 39 with its proof. Those sources explain the inherited mechanism; their entire paper and their other mixing theorems are not newly audited or imported. CPH's written finite variational argument supplies the exact constants needed here.

**Verdict on CPH5–6: PASS**, with the prior attribution retained. No general entropic-stability novelty is assigned by this review.

## 4. The actual observation interpolation: CPH7–10

### 4.1 Fixed-exponent martingale and the correct Brownian motion

Fix a strictly positive function \(r\) on the original finite spin configurations. It need not integrate to one. For fixed \(a\), the function
\[
F_a(z)=E_{\mu_z}r^a
\]
is the conditional expectation of the fixed hidden variable \(r(\sigma)^a\). Under the observation filtration,
\[
W_t=O_t-\int_0^t m_{O_u}\,du
\]
is the innovation Brownian motion: its drift vanishes conditionally and its quadratic variation is \(tI\). The independent raw noise in \(O_t=ts+B_t^{\rm raw}\) is not asserted to be this adapted innovation. Finiteness and boundedness of the signal justify the elementary filtering likelihood and the martingale statements.

The candidate's independent quotient-generator check is also correct. If
\(H_a(z)=E_\mu[r^ae^{z\cdot s}]\) and \(Z(z)=\zeta_V(z)\), then
\(\Delta H_a=q_\Sigma H_a\) and \(\Delta Z=q_\Sigma Z\). Direct differentiation gives
\[
\Delta(H_a/Z)=-2\nabla\log Z\cdot\nabla(H_a/Z),
\qquad
\mathscr L F_a=0,
\quad \mathscr L=\tfrac12\Delta+m_z\cdot\nabla.
\]
The gradient is
\(\nabla F_a=F_a(m_{z,a}-m_z)\). Hence
\[
dF_a(O_t)=F_a(O_t)(m_{O_t,a}-m_{O_t})\cdot dW_t.
\]
The missing drift would not be justified by using a Langevin diffusion for a separately normalized pair-output density; the candidate does not make that substitution.

For \(\mu_{z,a}=r^a\mu_z/F_a(z)\), differentiation in the scalar exponent gives
\[
D_a=E_{\mu_{z,a}}\log\frac{r^a}{F_a}
=a\partial_a\log F_a-\log F_a.
\]
This proves both identities of CPH7. In particular, \(r^a\mu_z\) need not be a ferromagnet for CPH6 to apply to it as \(\nu\).

### 4.2 Moving exponent and the sign of the derivative

For fixed \(p>1,T\ge0\), CPH8 has
\[
a(t)=p-(p-1)e^{-\rho(T-t)},
\qquad p-a(t)>0,\qquad
a'(t)=-\rho(p-a(t)),\qquad a(T)=1.
\]
It decreases from \(\alpha_p(T)\) to one; the output power \(p/a(t)\) moves as well. For \(Y=F_a^{p/a}\), the spatial generator contributes
\[
\mathscr L Y
=\frac{p(p-a)}{2a^2}Y|m_{z,a}-m_z|^2,
\]
and exponent differentiation contributes
\[
\partial_aY=\frac p{a^2}YD_a.
\]
Adding the time term therefore gives the **exact** first line of CPH9, not merely a differential inequality with its moving term omitted. Since \(p-a\ge0\), CPH6 bounds it above by
\[
\frac p{a^2}\{\rho(p-a)+a'\}\,E_{P_t}(YD_a)=0.
\]
All factors, including the half in the quadratic variation, are consistent. The sign of \(a'\) is essential and is correct.

For each fixed finite model and strictly positive \(r\), let \(r_-\) and \(r_+\) be its positive minimum and finite maximum. On the compact exponent interval \([1,p]\), \(F_a\) stays between positive finite constants depending on these bounds. Weighted finite sums express every needed derivative through bounded signal coordinates and bounded powers of \(r\) and \(\log r\). Thus \(Y,D_a\), its drift, and its noise coefficient have finite bounds uniform in \(z\) and \(t\in[0,T]\). The stochastic integral is a true integrable martingale and differentiation/integration of expectations is justified. No uniform-in-volume derivative bound or analytic time series is required.

At time zero \(O_0=0\), so \(Y_0=(E_\mu r^{\alpha_p(T)})^{p/\alpha_p(T)}\). At the terminal time \(Y_T=(E_{\mu_{O_T}}r)^p\). Integrating the nonpositive derivative proves exactly CPH10:
\[
E_{P_T}(E_{\mu_{O_T}}r)^p
\le (E_\mu r^{\alpha_p(T)})^{p/\alpha_p(T)},
\qquad \alpha_p(T)=p-(p-1)e^{-\rho T}.
\]
The degree-\(p\) homogeneity shows explicitly that normalization of \(r\) was never needed.

### 4.3 Function and time endpoints

For a nonnegative finite \(r\), replace it by \(r+\epsilon\) and let \(\epsilon\downarrow0\). The finite input powers converge, while the conditional expectations on the output side are bounded by \(r_++1\) for \(0<\epsilon\le1\). Dominated convergence, or the corresponding bounded monotone limit, gives the claimed extension. The identically zero function gives equality. For \(p=1\), conditional expectation preserves its expectation. At \(T=0\), \(\alpha_p=1\) and the inequality is equality. Every finite \(T\) is allowed in CPH10; the later shorter interval is used only to simplify the cut-energy moment.

**Verdict on CPH7–10: PASS.** The result concerns the original hidden-spin input and original observation output. It does not use AC's fixed-pair Langevin semigroup as that observation operator. The finite calculation verifies the stated application without claiming global priority for a general hypercontractivity theorem.

## 5. Full cut prior, exact density moments, and the original Gram fee: CPH11–16

### 5.1 Cut symmetry and reverse entropy

For deterministic \(C\subseteq V\), \(\nu_C=\mu_C\otimes\mu_{V\setminus C}\) retains all vertices, all original rates, and the original within-block couplings. Only crossing couplings are removed. Its cut interaction is the finite bounded variable \(V_C=\sum_{e\in\delta C}J_e\sigma_e\), counting each unordered crossing edge once.

Flipping all spins on the \(C\) side preserves this zero-field product prior and changes \(V_C\) to \(-V_C\). Therefore its moment generating function \(\Xi_C\) is even, \(E_{\nu_C}V_C=0\), and \(\Xi_C(u)=E_{\nu_C}\cosh(uV_C)\ge1\). Restoring the crossing interaction gives
\[
\frac{d\mu}{d\nu_C}=\frac{e^{V_C}}{\Xi_C(1)},
\qquad r_C=\frac{d\nu_C}{d\mu}=\Xi_C(1)e^{-V_C}.
\]
It follows that
\[
D(\nu_C\Vert\mu)=\log\Xi_C(1),
\qquad
E_\mu r_C^a
=\Xi_C(1)^{a-1}E_{\nu_C}e^{(1-a)V_C}
=\Xi_C(1)^{a-1}\Xi_C(a-1).
\]
These are precisely CPH11–12, with the last sign changed by the actual cut symmetry. At \(a=1\) the moment is one, as required of a prior density. There is no missing Ising partition or Gaussian normalization. This reverse relative entropy is not the usual mutual information of the original two spin blocks, whose marginals need not equal the free cut priors. No information-bit bound is inserted.

When \(a>1\), the density \(r_C^a\mu\) can have negative effective crossing couplings. This causes no gap: CPH6 is an entropy comparison for arbitrary \(\nu\ll\mu_z\), and no DSS/FKG estimate is applied to that changed measure. The symmetry and moment identities likewise need no positive association of it.

### 5.2 Full cut output is not deleted signal

The output under \(\nu_C\) has density
\[
p^{\rm cut}_{C,t}(z)
=\varphi_t(z)e^{-tq_\Sigma/2}
   \zeta_C(z)\zeta_{V\setminus C}(z).
\]
Its Gaussian norm factor equals the full original one, because all spin signals remain. Hence, both by Bayes conditioning and by dividing these normalized densities,
\[
\ell_C(z)=E_{\mu_z}r_C
=\frac{p^{\rm cut}_{C,t}(z)}{p_t(z)}
=\zeta_C(z)R_C(z).
\]
The zero-field prior on \(C\) is centered; Jensen gives \(\zeta_C(z)\ge1\) for every real mixed field. Thus \(0<R_C\le\ell_C\), proving CPH13. It is a pointwise upper comparison at the original output, not an equality between cut and deleted-signal priors. The original CPH4 denominator remains the exact representation of the target.

For an empty cut interaction \(V_C=0\), \(r_C=\ell_C=1\) and \(\Xi_C=1\). In particular \(C=\varnothing\) has \(R_C=1\); \(C=V\) instead has \(R_C=1/\zeta_V\le1\), which need not equal one away from zero field. Both endpoint cuts satisfy the stated bounds without being confused.

### 5.3 Fourth output moment and common-output pairing

Set \(u_t=3(1-e^{-\rho t})\), so \(\alpha_4(t)=1+u_t\). Apply CPH10 to the positive bounded finite density \(r_C\), use \(R_C\le\ell_C\), and insert the exact input moment. This gives
\[
E_{P_t}R_C^4
\le[\Xi_C(1)^{u_t}\Xi_C(u_t)]^{4/(1+u_t)},
\]
which is CPH14 for every finite \(t\ge0\). Cauchy–Schwarz under the **same** \(P_t\) then yields
\[
N_{C,D}(t)
\le(E_{P_t}R_C^4)^{1/2}(E_{P_t}R_D^4)^{1/2}
\le K_C(t)K_D(t),
\]
with the exact exponent \(2/(1+u_t)\) in CPH15. No independent outputs are introduced, and the argument includes \(C=D\) and arbitrary overlap. Averaging with the unchanged nonnegative once-\(g\) probability proves CPH15's original \(\mathcal L\) bound with its full \(T_0\).

If \(0\le\rho t\le\log(3/2)\), then \(0\le u_t\le1\). Log-convexity of the moment generating function and \(\log\Xi_C(0)=0\) give
\[
\log\Xi_C(u_t)\le u_t\log\Xi_C(1)=u_t I_C.
\]
Therefore
\[
\log K_C(t)
\le\frac{4u_t}{1+u_t}I_C
=\kappa_\rho(t)I_C,
\qquad
\mathcal L(t)\le E_{\Pi_0}e^{\kappa_\rho(t)(I_C+I_D)}.
\]
At the upper time endpoint \(u_t=1\), \(\kappa_\rho=2\) and the convexity bound is still valid. At zero, \(u_t=\kappa_\rho=0\). Its first-order coefficient is \(12\rho t\), exactly as stated. The absence of \(q_\Sigma\) or an off-diagonal trace in this displayed bound does not itself pay its new random cut-entropy fee.

**Verdict on CPH11–16: PASS.** The result is a finite original-law sufficient fee, including its closed stated time interval. No general graph or original three-dimensional uniform entropy payment has been deduced at this stage.

## 6. Exact critical Curie–Weiss fee payment: CPH17–22

### 6.1 The prescribed family and its actual inherited inputs

Here the graph is exactly \(K_N\), \(N\ge2\), with every unordered edge coupling \(1/N\), every source weight one, and the **original** rate \(q_N=1/\chi_N\). Hence \(q_NF_i=w_i=1\), \(f_k^2=\chi_N\), and all roots are active. The matrix \(A_N=q_NG_N\) is symmetric, PSD and entrywise nonnegative with row sum one, so its full-space norm is exactly one. Its other eigenvalue is \(q_N(1-r_N)\), of multiplicity \(N-1\). No deleted block is reassigned the coupling \(1/|U|\), a new susceptibility rate, or a new source normalization.

The required old CWS facts are precisely the finite original \(Q_k\) identity \(E_{Q_k}S_C=1\), the already proved critical asymptotic \(\chi_N/\sqrt N\to v_0>0\), and its true root-law window and pointwise Gram bounds. Here \(S_C=q_N|C|\). I previously fully reviewed CWS and have now reread its LF 1–216, including CWS1–13. Its complete 562-LF review and actual 75-LF author reception are already real historical acts, with exact identities bound below. CPH uses them as antecedents, without issuing another CWS or QTM ticket.

In particular, CWS's \(Q_k(1/2\le S_C\le8)\ge3/32\) came from the exact first/second root occupation identities. The positive off-diagonal deletion gap on that window, not merely the common-root diagonal, gave \(g_k(C,D)\ge g_*>0\) for all sufficiently large \(N\). These are facts about the complete sourced-plus-vacuum component law, not about a convenient random-graph surrogate. CWS's scalar quartic constant is a proved finite Curie–Weiss limit, not an assumed three-dimensional critical exponent or positive scaling amplitude.

### 6.2 Partition normalization and cancellation: CPH17

For a block of \(n\) spins with the original coupling \(1/N\),
\[
\sum_{i<j\le n}\frac{\sigma_i\sigma_j}{N}
=\frac{M_n^2-n}{2N}.
\]
Thus its actual normalized Ising partition is
\(e^{-n/(2N)}\mathcal Z_{n,N}\), where
\[
\mathcal Z_{n,N}
=E_{\rm iid}e^{M_n^2/(2N)}
=\sqrt{\frac N{2\pi}}
  \int_{\mathbb R}e^{-Ny^2/2+n\log\cosh y}\,dy.
\]
The integral follows by the elementary Gaussian completion for each fixed finite spin sum. It is also valid for \(n=0\), when \(\mathcal Z_{0,N}=1\). The cut partition is the product of the two block partitions at that same denominator \(N\). The factors \(e^{-n/(2N)}\) multiply to \(e^{-1/2}\) on both sides, giving exactly
\[
\Xi_C(1)=\frac{\mathcal Z_{N,N}}
 {\mathcal Z_{m,N}\mathcal Z_{N-m,N}},\qquad m=|C|.
\]
There is no factor of \(2^m\), diagonal correction, endpoint multiplicity, or altered coupling left in CPH17.

### 6.3 Bounds uniform over all block sizes: CPH18–19

For the upper bound on \(\mathcal Z_{N,N}\), fix a small positive \(\epsilon\). Taylor's theorem supplies \(c>0\) such that
\(\log\cosh y\le y^2/2-cy^4\) for \(|y|\le\epsilon\). The ratio
\((y^2/2-\log\cosh y)/y^2\) has a positive infimum on \(|y|\ge\epsilon\): the numerator is strictly positive there, since the derivative on the positive half-axis is \(y-\tanh y>0\), and the ratio tends to \(1/2\) at infinity. The inside and outside integrals are therefore bounded by constants times \(N^{-1/4}\) and \(N^{-1/2}\), respectively. Multiplying by \(\sqrt{N/(2\pi)}\) proves
\(\mathcal Z_{N,N}\le c_1N^{1/4}\), uniformly for \(N\ge2\).

For the lower bound, choose a finite Taylor constant \(C\) with
\(\log\cosh y\ge y^2/2-Cy^4\) on \([-1,1]\). For \(0\le m\le N/2\), integrate over
\[
|y|\le a_{N,m}:=(\sqrt N+m)^{-1/2}\le1.
\]
On that interval,
\[
\begin{split}
-Ny^2/2+(N-m)\log\cosh y
&\ge-my^2/2-CNy^4\\
&\ge-1/2-C,
\end{split}
\]
because \(my^2\le m/(\sqrt N+m)\le1\) and
\(Ny^4\le N/(\sqrt N+m)^2\le1\). The interval length and prefactor give
\[
\mathcal Z_{N-m,N}
\ge c_2\sqrt N\,a_{N,m}
=c_2\frac{N^{1/4}}{\sqrt{1+m/\sqrt N}}.
\]
This is a global inequality for all indicated finite sizes. No compact-window asymptotic in \(m/\sqrt N\) has been extrapolated to \(m\) of order \(N\).

Since \(\mathcal Z_{m,N}\ge1\), symmetry between the two cut sides and CPH17 imply
\[
1\le\Xi_C(1)
\le c\sqrt{1+\min(m,N-m)/\sqrt N}.
\]
The previously proved susceptibility limit supplies a deterministic finite
\(c_\chi=\sup_{N\ge2}\chi_N/\sqrt N\). The finitely many sizes preceding the asymptotic range have finite susceptibility, so this statement requires no numerical enumeration. With
\(m/\sqrt N=(\chi_N/\sqrt N)S_C\), one can choose
\(K\ge\max\{1,c\sqrt{\max(1,c_\chi)}\}\) to obtain exactly
\[
1\le\Xi_C(1)\le K\sqrt{1+S_C}
\]
for every \(N\ge2\) and every \(C\subseteq V\). This includes empty/full cuts and every atypically large supported component. The complete law is not truncated to CWS's good window.

### 6.4 Root symmetry and the real Gram denominator: CPH20

Permutation symmetry makes
\(D_N=E_{Q_k\otimes Q_k}g_k(C,D)\) independent of \(k\). For sufficiently large \(N\), the CWS window supplies
\[
D_N\ge(3/32)^2g_*,\qquad
g_k(C,D)\le C_*=1+4/v_0^2
\]
for all supported pairs in the upper bound. The latter follows from entrywise \(B_C,B_D\le A_N\) and the displayed spectrum of \(A_N\), not a PSD order on deletion matrices.

For the remaining finite collection of sizes, \(1\le\chi_N\le N\) gives
\(D_N\ge q_N^2\ge N^{-2}>0\), while \(g\le\|A_N\|_{\rm HS}^2\le N\). Taking a smaller deterministic positive lower constant and a larger finite upper constant proves CPH20 for all \(N\ge2\). For example one can choose them from the large-size constants and a fixed threshold size; this does not require computation of any finite current distribution.

Now the exact initial mass is
\[
T_0=4N\chi_N D_N,
\qquad
\Pi_0(k,C,D)=\frac1NQ_k(C)Q_k(D)\frac{g_k(C,D)}{D_N}.
\]
Thus CPH20 pays the actual denominator through \(D_N\ge d_0>0\). It does not suppress \(T_0\), replace it by the number of roots, or treat the Gram-tilted pair as independent.

### 6.5 The whole-law moment and the closed interval: CPH21–22

Let \(X_{C,D}=\Xi_C(1)\Xi_D(1)\ge1\), the auxiliary scalar in CPH21, distinct from the source observable \(X\). CPH19 bounds
\(X_{C,D}^2\le K^4(1+S_C)(1+S_D)\). Restoring the exact original density just obtained gives
\[
\begin{split}
E_{\Pi_0}X_{C,D}^2
&=\frac1{ND_N}\sum_k
 E_{Q_k\otimes Q_k}[g_k(C,D)X_{C,D}^2]\\
&\le\frac{K^4c_0}{d_0}\frac1N\sum_k
  E_{Q_k\otimes Q_k}[(1+S_C)(1+S_D)]\\
&=\frac{K^4c_0}{d_0}\frac1N\sum_k
  \{E_{Q_k}(1+S_C)\}^2\\
&=\frac{4K^4c_0}{d_0}=\mathcal M<\infty.
\end{split}
\]
The only independence step is visibly under the original base product measure after a valid pointwise upper bound on \(g\); the complete \(D_N\) is retained. All dimensions, component sizes, overlaps, diagonal pairs, source-endpoint channels and roots are included. This proves CPH21 without an exponential-tail claim for the original current size.

For \(0\le\kappa\le2\), concavity of \(y\mapsto y^{\kappa/2}\) gives
\[
1\le E_{\Pi_0}X_{C,D}^{\kappa}
\le(E_{\Pi_0}X_{C,D}^2)^{\kappa/2}
\le\mathcal M^{\kappa/2}.
\]
For this family \(\rho=1\) and \(I_C+I_D=\log X_{C,D}\). Inserting \(\kappa=\kappa_1(t)\), whose range is \([0,2]\) on \(0\le t\le\log(3/2)\), and applying CPH16 proves both inequalities of CPH22. The endpoint \(\kappa=2\) uses the already proved second moment itself; it is not obtained by an uncontrolled limit from \(\kappa<2\). Since \(\mathcal M\) is independent of \(N\) and \(\kappa_1(t)\to0\), the fee tends to one uniformly in \(N\) as \(t\downarrow0\).

**Verdict on CPH17–22: PASS.** The critical-family calibration pays this particular reverse cut-entropy fee on the displayed closed interval. Its constants are deterministic finite uniform constants for this prescribed family, not sharp constants and not general-graph constants.

## 7. Endpoint, integrability, old-result, and original-model boundaries

**The exact endpoint claim.** CPH21–22 assert a uniform second moment of \(X_{C,D}\) and a uniform fee bound at \(\kappa=2\). A uniform second moment alone does not imply uniform integrability of the family \(X_{C,D}^2\). The manuscript does not make that additional assertion and does not need it for its endpoint bound. During review the author explicitly confirmed that the handoff phrase “all-size UI” was not meant to add such a claim to the frozen manuscript. This is a scope confirmation, not a change to CPH's bytes or proof.

For any fixed \(0<\kappa<2\), the displayed second-moment bound does give the expected interior uniform-integrability implication. For \(H>0\),
\[
E_{\Pi_0}[X_{C,D}^{\kappa}\mathbf1_{\{X_{C,D}^{\kappa}>H\}}]
\le\mathcal M H^{1-2/\kappa}\longrightarrow0.
\]
At \(\kappa=0\) the variable is identically one. This is a check of what follows from CPH21, not an extra assumption or a new ancestor result. The uniform small-time limit of the fee already follows from its deterministic squeeze and requires no endpoint-UI claim. No expectation limit as \(N\to\infty\) at fixed positive time is asserted. In particular the upper estimate on \(\mathcal L_N\) is not a claim that \(\mathcal L_N(t)\to1\) in that limit.

**Old actual complete-graph payment remains credited.** I directly reread OGM19–20. For every finite uniform nonnegative coupling on a complete graph with the original all-one source and susceptibility rate,
\[
\mathcal S_N=N(N-1)q^2r^2
=\frac N{N-1}(1-q)^2\le2.
\]
The old OGM theorem therefore already gives
\[
\mathcal L_{N,J}(t)
\le\exp\!\left\{\frac3{16}(\log2-1/2)\right\},
\qquad 0\le t\le1/16,
\]
uniformly in those sizes and couplings. CPH does not count the existence of an actual small-time complete-graph bound again as new. Its explicit reverse-entropy fee and the displayed larger interval are proved here for the narrower prescribed critical \(J=1/N\) family; no comparison of the sharpness of the two constants is asserted.

**CWS is a fee obstruction, not an actual counterexample.** Its closed result shows that the older SCF soft-field exponential fee diverges in this same critical family for every fixed positive time. CPH's fee is a different deterministic function of a component, with a different time coefficient. Paying the new fee neither disproves SCF's sufficient inequality nor changes CWS's actual-law lower bound for its own fee. Neither manuscript supplied an actual \(\mathcal L\) counterexample. No general pointwise comparison of these two fees is inferred.

**Likelihood mass remains different from the moving tensor.** The inherited original fourth tensor contains
\(H_C(z)=\operatorname{Cov}_{\mu_z}(s)-\widetilde{\operatorname{Cov}}_{\mu_{V\setminus C,z}}(s)-2d_C(z)d_C(z)^{\mathsf T}\), whereas CPH's Gram average uses the initial \(B_C\). MC's already written distinction is accurate: a bound on the likelihood-only mass does not control the moving \(\langle H_C,H_D\rangle/g_k\) factor. CPH also supplies no general MC9 curl sign, no new GL22 forest theorem, and no uncontracted-score trace payment merely from an input/output norm bound.

**Original three-dimensional scope.** CPH16 still has an unpaid \(\Pi_0\) moment of \(I_C+I_D\) for general finite graphs and for the original critical three-dimensional Gaussian probe. \(I_C\) is reverse cut-relative entropy, not a boundary-bit count automatically controlled by adaptation. CPH17–22 concern a finite dense graph family with its explicitly prescribed couplings; they do not identify the original nearest-neighbor critical graph, original \(\lambda_R\), or any infinite source/current/observation law. There is no exchange of an infinite-volume limit, a source exhaustion, and time integration. The all-real-Schwartz pure-power limit, OS/clustering, positive non-Gaussian amplitude, and full conformal covariance remain **OPEN** under their original normalization.

## 8. Exact sources and my own reading depth

All local paths in the next tables are relative to `/workspace/scratch/8adc72944d9b/`. The author-freeze identity in §1 binds its complete 17-source list. I checked every listed source's five-part identity, but do **not** turn that check into a claim to have freshly read every source body. The following descriptions are my own actual reading scope, distinct from the author's ledger and the helper's ledger.

### 8.1 The 17 exact direct sources

| Exact local object | Bytes / LF / CR | SHA256 | Git blob | My actual reading and role in this review |
| --- | ---: | --- | --- | --- |
| `peer_alb_upstream/root-pair-posterior-budget.md` | 15923 / 266 / 0 | `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf` | `016dbf0d0bddadbda6910aa0f24852657732f497` | Current LF 1–145, complete output; original law, full tensor/Gram denominator, and common output. My earlier complete reading during QTM formation was LF 1–155 and 156–266. No new complete RP review. |
| `peer_two_terminal_reference/review-root-pair-posterior-budget.md` | 18961 / 217 / 0 | `a63c11701a0c4354c7388bb1624d78883837b2adc1a903385cc0aef39e83128d` | `d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e` | Current identity check only. My prior BIP source reading covered all LF 1–110 and 111–217. This is RP's existing complete review, not a CPH vote. |
| `off-diagonal-gram-mass-payment.md` | 33458 / 470 / 0 | `010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172` | `83b12715ebba64c18abbe823cb5ba09babc3a01c` | Current LF 1–125, 120–152 and 340–365, all complete after recovery of the separately omitted short output. Thus current unique body coverage is 1–152 and 340–365. Original setup, covariance cap, and already paid all-uniform-coupling complete-graph comparison. Earlier CWS readings also included 210–263. Not a fresh complete 470-LF reading. |
| `off-diagonal-gram-mass-payment-author-freeze.json` | 13422 / 273 / 0 | `200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1` | `755854128820bfee433f90d61c475c7f7e138bcd` | Current identity check only; no new complete semantic reading of this 273-LF freeze. |
| `off-diagonal-gram-mass-payment-review.md` | 43249 / 494 / 0 | `13491a264687177bf5b298c9ab5ace681e8db7d13b2ceda53697c86ade48805d` | `c93ac695535a7690f18f32748facfd0d11d1b71f` | Current identity check only. My CWS source reading was LF 1–67, 199–284, 356–407 and 468–494, not the complete 494 LF. Its historical complete-review status remains its own. |
| `off-diagonal-gram-mass-payment-acceptance.md` | 12656 / 126 / 0 | `f4403b9e648a136ce2a065f7a082b9033df8d539dd74d51b3dc017f7b72aa67c` | `a9c1c6e22255ab6a4a83eaf793974d04d9c771c1` | Current identity check only. I previously fully read all 126 LF during CWS review, including the all-finite-uniform-coupling scope. That actual author reception does not add a CPH ticket. |
| `soft-cut-field-gram-fee.md` | 29010 / 395 / 0 | `39978f1c039a920516d9eb04a59a24ce55ddc8141e809f3c5d882d6d85feed8f` | `edc993fdb464068a06657668f63cb5d4d5bd30fb` | Current complete LF 1–125: exact original law, full cut prior, soft-fee definition, DSS scope. Earlier CWS readings additionally included 158–214 and 361–395. Not a new complete 395-LF reading; the CPH cut density is reconstructed here. |
| `soft-cut-field-gram-fee-author-freeze.json` | 34049 / 499 / 0 | `d0c27083304baf344527c32f5b6ba93d078214ae58e530aaa606b2531a396f94` | `6c9ae83bbb4d49c2df3f36a809217175a0c34739` | Current identity check only; no new complete 499-LF semantic reading. |
| `soft-cut-field-gram-fee-review.md` | 34702 / 438 / 0 | `04d4ea7e42cb860a9c184095d22ca77ceec9a456cd2b0ad503244af86b68f239` | `689a78854753aec06fe2959f71c3c81903754e99` | Current identity check only. My previous CWS reading covered LF 1–69 and 390–438, not the entire review. Its full PASS and its author's actual reception remain historical source status. |
| `soft-cut-field-gram-fee-acceptance.md` | 10448 / 84 / 0 | `84de418bb5527f7707320bdd3ce82a3e35d39dfb15d723e5c44ca97ee5c880fb` | `388e5a8dcb02ac9491eded029cd7f576e31a226a` | Current identity check only. I personally read its entire 84 LF during CWS review. No new SCF proof or vote. |
| `critical-curie-weiss-soft-fee-obstruction.md` | 28998 / 327 / 0 | `2b21c501eb55f10c37c9c6e265b822e10f4cfa90f44464cbae373cad8bd86fb1` | `bc3abeea25453860d6e4af44984a4c46ae8dda6b` | Current LF 1–200 and 201–216, both complete. Previously all LF 1–180 and 181–327 read and fully reviewed by me. Operative first moment, susceptibility asymptotic, good window, Gram bounds; the old soft-fee obstruction stays distinct. |
| `critical-curie-weiss-soft-fee-obstruction-author-freeze.json` | 18036 / 304 / 0 | `440dc1c48ef530ce3f3e3775755ed0150d7758012c3192dee638602553cf9d1c` | `4e79dabd94de6d04be361f78c1bdbb17742ab5aa` | Current identity check only; my previous CWS review included a complete single 304-LF read. |
| `critical-curie-weiss-soft-fee-obstruction-review.md` | 40041 / 562 / 0 | `58c7ad1aa3bada1af78862376b32b143852e53ff7c62480f97c7e6973509f5e0` | `1b2ea8f6e38bb192f0000eccde19591789227272` | My own previous complete designated review, with final-byte self-read covering 1–190, 191–380 and 381–562. Current identity check only. It is the single old CWS ticket, not a review of CPH. |
| `critical-curie-weiss-soft-fee-obstruction-acceptance.md` | 10930 / 75 / 0 | `ac86c72e704716322469d45794f8b42d0f3ab111f085dd5df57eb2dec6247dd0` | `635b62bef9fcf2cf930270e11fd5e88474e4d8b0` | Before the CPH handoff I personally read all 75 LF in a complete output and independently checked the four CWS chain objects at 17:20:12.540551 UTC. Current identity check confirms the same bytes. It records the actual author's full reception, not my authorship of CWS. |
| `peer_alb_upstream/mass-curl-likelihood-interface.md` | 18005 / 408 / 0 | `56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8` | `e821fff6a3d7b041b8aca91b6af6fc36631125f3` | Current complete LF 1–204 and 205–408. An earlier large combined output had an internal omission; these two later untruncated reads recovered the entire body. Original generator and moving-tensor scope comparison, not a new MC review or MC9 premise. |
| `fixed-cut-prior-and-score-source-navigation.md` | 11197 / 91 / 0 | `d07193b30e8007c56797d8fc7c115f3709f739393ab42dbeac78536fdd6b52ee` | `9d98866c8c22403d9baba804216df94b0cd35a97` | Current complete single 91-LF read. The helper's five complete old-main readings and partial FCM reading remain that helper's own record. I separately checked only the direct GL/AC passages listed below; I do not inherit its other body readings or bounded absence claim as a global priority result. |
| `cph-primary-source-scope.md` | 2600 / 20 / 0 | `a9721755c37545dcf5cfec8432d7fe2142a7f7da187ff3ac1ba7456fb8a2683a` | `0f87760b64c0f203a02c02f6da7c9940461d9961` | Current complete single 20-LF read. It records the author's own primary reading and expressly is not a whole-paper byte freeze. My separate direct primary reading is listed next. |

The identities of prior reviews and receptions establish their exact historical source objects; they do not claim that I completed their original proof chains afresh. SFA appears only in the author's account of its earlier reading, not as an additional mathematical premise in the CPH proof. I did not add a fresh SFA audit or inherit the author's SFA reading. QTM's older moment lineage is retained through the already closed CWS input; neither QTM's third-moment theorem nor QFM, CJN, or EH is newly invoked to prove CPH.

### 8.2 My direct primary reading

**Chen–Eldan.** I opened the primary PDF at `https://stanford.edu/~montanar/TEACHING/Stat319/PAPERS/chen2022localization.pdf`; the retrieved header identifies *Localization schemes: A framework for proving mixing bounds for Markov chains*, Yuansi Chen and Ronen Eldan, arXiv:2203.04163v2, 6 June 2022, 62 pages. I read the exponential-tilt definition, Definition 29, Fact 30 and its entropy-minimization argument, Lemma 31, and the adjacent Lemma 33 context; then Section 3.2.3's martingale/entropy calculation, Proposition 39 and its proof, and Lemma 40 with its proof. In the primary text extraction the operative intervals are lines 1731–1824 and 2039–2149, with the header at 0–3. These are passage readings, not a complete 62-page-paper review. The retrieved source directly supports the old entropy-stability attribution and its normalization: with the scalar matrix cap \(\rho I\), the comparison for half the squared barycenter displacement has coefficient \(\rho\). I did not establish a global priority claim for CPH10 by a search of that paper.

**Ding–Song–Sun.** I directly opened `https://arxiv.org/html/2107.09243v3` and read its finite-graph setup, Theorem 1.1, Corollary 1.3 and the latter's two-sided-field differentiation proof, with the mixed-field cautions in the adjacent remarks. The operative primary HTML text is lines 42–84 and 263–267. This independently verifies the exact all-real-field cap used here. It is not a new audit of the theorem's complete induction proof or of the paper's other consequences.

The text retrievals were usable. Requests for three Chen–Eldan page screenshots did not provide mathematical content that I could inspect visually, so I count **no visual page reading** from those requests. No entire external PDF byte hash is asserted. The new primary reading is mine, not copied from the author's 20-LF declaration. These source locators and actual passage ranges suffice for the stated interfaces; the finite CPH computations are explicitly reconstructed in §§2–6.

### 8.3 Supplementary bounded source checks

These two old sources were located by the frozen navigation note and personally opened only to verify the stated source distinctions, not to extend the CPH premises or undertake whole-source reviews.

| Exact local object | Bytes / LF / CR | SHA256 | Git blob | My current body reading |
| --- | ---: | --- | --- | --- |
| `peer_alb_upstream/gram-likelihood-forest-payment.md` | 21137 / 330 / 0 | `dc9e2fcbc454e4f38090eb37d77bf210d470fa53bd3bd6ee7408d2e7a7a6d5c2` | `3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b` | LF 265–330, complete: GL19–22's already stated forest consequences and explicit general-cycle/moving-matrix boundary. No complete GL branch-proof reread. |
| `peer_alb_upstream/actual-pair-score-contraction-v2.md` | 21578 / 431 / 0 | `4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030` | `2f6aa32af5e703565a1f52d4289a52457f8b2341` | LF 169–259, complete: the fixed normalized pair-output setting, AC12–15 and its reversible Langevin generator. No complete AC or FCM review is claimed. |

The printed \(\mathrm{GL22}\) forest bound and the \(\mathrm{AC13}\) semigroup identification support the manuscript's bounded old-result comparison. I do not use the helper's keyword nonmatches to prove the absence of a theorem elsewhere. The unrelated downstream original-lattice checkpoint remains unopened, unhashed, and outside the proof/review scope.

### 8.4 Preservation guards and reading integrity

Only byte identities, not mathematical bodies, were read for the three author-declared guards:

| Exact local guard | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| `cut-prior-hypercontractive-gram-transfer-checkpoint.md` | 17306 / 253 / 0 | `2059b47056d5e9481729ee154d48f3555fa1de0aa46470ba77ea0aae55b8135f` | `99d0d81640ba458ec43e9952565d8b811e093d66` |
| `cut-interaction-actual-gram-fee.md` | 24653 / 352 / 0 | `666c594bc096d973c6f83af43ac0dae994d2dae8851c81569575ec2306e27622` | `9f57c0dc0a3f013a4c87699d4c864150f3fd37ad` |
| `cut-interaction-actual-gram-fee-author-freeze.json` | 19297 / 274 / 0 | `998f1ccb60389090870c6917981a512db5f4ebad726602c64168ebfee4d43ff2` | `5e0c39f35e76f8a6e79ad7df02a1b63997ba1f41` |

In particular the CPH checkpoint was not read before or during the review to obtain proof steps, and no CIG review draft/final ticket was opened or hashed. The CPH author-main and freeze were the first CPH mathematical objects I read. Administrative identity checks are not simulations or source adoption.

The large combined MC read initially exposed a truncation, and another short OGM output was omitted in that combined response. I recovered MC with LF 1–204 and 205–408, and OGM with the complete separate LF 120–152. All final source ranges declared above were actually read with the missing material restored. `rg` output served navigation only. No omitted text is silently counted as a complete read.

## 9. Formula-by-formula disposition

| Item | Disposition | Checked content and exact restriction |
| --- | --- | --- |
| CPH1 | **PASS** | Original source/rates, complete observation space, separately imposed scalar cap; inactive channels are not normalized. |
| CPH2 | **PASS** | Complete sourced-plus-vacuum law, two exterior factors, repeated marks, one Gram power, positive supported diagonal and full \(T_0\). |
| CPH3 | **PASS** | One actual constant-squared-norm signal/noise observation, its exact density and likelihood-only target. |
| CPH4 | **PASS** | Full-space deleted-signal density, correct overlap mass and common \(p_t^{-3}\). |
| CPH5 | **PASS** | DSS at every real field plus finite positive association yields \(C_z\preceq\rho I\), not a nonscalar deletion order. |
| CPH6 | **PASS** | Finite segment/entropy-variational proof with constant \(2\rho\); prior Chen–Eldan mechanism credited. |
| CPH7 | **PASS** | Conditional-expectation martingale, true innovation, quotient-generator cancellation, and exponent/entropy identity. |
| CPH8 | **PASS** | Terminal condition, interval \(1\le a\le p\), and the negative derivative \(a'=-\rho(p-a)\). |
| CPH9 | **PASS** | Both spatial quadratic-variation and moving-exponent terms, with exact coefficients and justified finite expectations. |
| CPH10 | **PASS** | Original input/output norm transfer for every finite terminal time; nonnormalized/nonnegative functions and \(p=1,T=0\) conventions. |
| CPH11 | **PASS** | Full-spin cut prior, original within-block couplings, unordered cut energy and reverse relative entropy. |
| CPH12 | **PASS** | Cut symmetry, normalized prior density, zero cut-energy mean, exact power moment including its sign. |
| CPH13 | **PASS** | Actual cut-output likelihood equals posterior prior-density expectation and bounds \(R_C\); no cut/deleted-output identification. |
| CPH14 | **PASS** | \(p=4\) substitution with \(\alpha_4=1+u_t\) and exponent \(4/(1+u_t)\), all finite times. |
| CPH15 | **PASS** | Cauchy–Schwarz at one common output; exact original Gram average and half-power exponent retained. |
| CPH16 | **PASS** | Convexity for \(0\le u_t\le1\), closed interval, correct \(\kappa_\rho=4u_t/(1+u_t)\) and small-time coefficient. |
| CPH17 | **PASS** | True \(1/N\) block partitions and cancellation of every diagonal normalization factor. |
| CPH18 | **PASS** | Critical upper integral and block lower integral uniform over the full size range, not a compact-window extrapolation. |
| CPH19 | **PASS** | Both cut sides, all sizes including endpoints, original \(S_C=q_N|C|\), uniform finite susceptibility constant. |
| CPH20 | **PASS** | Real \(Q_k\)-window lower bound, pointwise Gram upper bound, and positive deterministic extension to all finite sizes. |
| CPH21 | **PASS** | Actual once-\(g\)/full-\(T_0\) second moment; independence used only under the explicit base product before tilt. |
| CPH22 | **PASS** | Uniform reverse-entropy fee and actual-mass upper bound on the closed interval; uniform fee limit as \(t\downarrow0\). No endpoint-UI or fixed-positive-time thermodynamic expectation limit is silently added. |
| Unnumbered material | **PASS** | Finite regularity, all-real fields, source/role/read-depth history, old OGM/SCF/CWS credit, and original-model/moving-tensor OPEN boundaries. |
| Full author freeze | **PASS** | Exact main/source/guard identities, historical zero-vote status and explicit read/dependency restrictions. Later root recovery is a later event, not a rewrite of that record. |

## 10. Final decision and real reception boundary

**PASS**, for exactly the frozen CPH-author-v1 main and its complete author freeze bound in §1. All CPH1–22 and all unnumbered mathematical and scope claims have been reconstructed. **There are zero required corrections, zero unresolved blockers, zero candidate repairs, and zero candidate/source byte edits.**

The finite norm-transfer computation preserves the actual observation process and pays the original Gram mass through an explicit reverse cut-entropy fee. The new critical calibration controls that fee over all component sizes with its true root-pair denominator. The original general-graph fee and three-dimensional moving-tensor/scaling-limit problems remain unpaid. The endpoint clarification in §7 prevents adding a uniform-integrability statement absent from the frozen theorem; it is not a repair of that theorem.

This is **one** designated complete nonauthor, nonblind review. My own QTM/CGE authorship, old CWS review, source reading, administrative checks, root's recovery and any later adoption reading add no tickets. Neither this review nor its source ledger stands in for the mathematical author's actual full reading of the final review. That reception must be a separately written act by **/root/repeated_sector_bounds**, with any agreement, disagreement, or repair explicitly recorded.

The review is written incrementally only in the authorized scratch file. Its final delivered byte/SHA256/Git identity is issued after my personal complete final readback and final preservation checks, and binds precisely that fully read version. No remote publication, canonical unit edit, or adoption by root is certified by this ticket.


