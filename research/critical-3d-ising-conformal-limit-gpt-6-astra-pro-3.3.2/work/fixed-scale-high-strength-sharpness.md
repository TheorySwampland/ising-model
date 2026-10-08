# Fixed-scale high-strength sharpness for the original bulk channel

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Joint author work by this unit's coordinating investigator root and occupied_proof_review. Root proposed the debiased sign decoder, the finite-energy kernel argument and the sharp-normalization question. The writer reconstructed the countable experiment, supplied the necessary target-existence qualification, derived the exact supremum consequence, and checked the bounded source comparison below. Both are contributors; this manuscript has not yet had its required new nonauthor review. The writer's previous role as reviewer of OP is not independent review of the present deduction. The canonical links the [complete nonauthor review](review-fixed-scale-high-strength-sharpness.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

At each fixed source scale, the complete nonlinear bulk Gaussian predictor has normalized error \(o(1/t)\), whereas the complete linear predictor has a strictly positive exact \(1/t\) coefficient. The same coefficient is the supremum, over all finite positive strengths, of the strength-multiplied nonlinear excess, with or without the original damped deletion-likelihood excess. The latter excess itself is \(o(1/t)\). These statements use the unchanged original source, observation rates and pair-source-plus-vacuum law. No Binder-vanishing hypothesis is needed for the fixed-scale identities.

The older UE, AS, MS and OP inputs already provide reconstruction estimates, complete countable experiments and all-strength comparisons in their stated normalizations. This note credits those inputs and identifies a different high-strength endpoint. It neither establishes a scale-uniform rate for the new decoder nor contradicts a hypothetical Binder-vanishing branch.

## 1. Fixed-scale objects and the sharp statement

Use the prescribed infinite critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). Fix a real \(R\ge1\), and retain the original definitions
\[
 w_i=e^{-|i|_2^2/(2R^2)},\qquad
 W=\sum_iw_i,\qquad X=\sum_iw_i\sigma_i,\qquad
 V=EX^2,\qquad \lambda=\sum_iw_iG(0,i),\qquad q_i=w_i/\lambda .
 \tag{HS1}
\]
Thus \(w_i,q_i>0\), \(W<\infty\), \(0<V<\infty\), and \(\sum_iq_i=W/\lambda<\infty\). None of these normalizers is recomputed after deletion or observation restriction. The adopted source estimates are \(G*w\le\lambda\) and, on the same SQ tail as MS/AS, \(V\asymp\lambda W\). Only the latter comparison is restricted to that SQ list in the statements below.

For independent standard Gaussian noises independent of the spins, observe the complete countable record \(Y_i(t)=\sqrt{tq_i}\sigma_i+N_i\). Let \(P(t)=E[E(X\mid Y(t))^2]\), and let \(P_{\rm lin}(t)\) be the energy of the orthogonal projection onto the closed deterministic linear span of these same coordinates. The prior and outputs are centered. Write
\[
 u_R(t)=1-\frac{P(t)}V
       =\frac{\operatorname{MMSE}(X\mid Y(t))}V,\quad
 H_R(t)=1-\frac{P_{\rm lin}(t)}V,\quad
 \epsilon_R(t)=\frac{P(t)-P_{\rm lin}(t)}V=H_R(t)-u_R(t),\quad
 c_R=\frac{\lambda W}{V}.
 \tag{HS2}
\]
The original probability \(\mathcal Q_R\) selects ordered physical endpoints \((a,b)\) with weight \(w_aw_bG(a,b)/V\), then a current with boundary \(a\triangle b\) and an independent vacuum current. Its record retains the complete positive-union component \(C\) of the physical root \(a\). Repeated endpoints cancel the parity sources and retain the root, including a singleton. Zero-correlation choices have zero mixture weight. This is neither collision conditioning nor a first-color native odd-component law.

Put \(M_R=q(C)\) and \(L_R(t)=E_{\mathcal Q_R}e^{-tM_R}\). For each fixed \(C\), let \(p^0_{C,t}\) be the actual Gaussian output of the genuine free spin law on \(\mathbb Z^3\setminus C\), with zero signal on \(C\), and \(p_t\) the original output. Define
\[
 \Xi_C(t)=1+\chi^2(p^0_{C,t}\Vert p_t),\qquad
 d_R(t)=E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)] .
 \tag{HS3}
\]
The fresh spin/output experiment is independent of the current geometry. The existing MS/AS construction provides these full-source, complete-record and countable-output probability laws and their associated quantities at every fixed \(R\) and finite \(t\). Section 5 specifies exactly the retained identity used.

The fixed-scale conclusion is
\[
 \begin{gathered}
 t u_R(t)\longrightarrow0,\qquad
 t H_R(t)\uparrow c_R,\qquad
 tL_R(t)\longrightarrow0,\qquad td_R(t)\longrightarrow0,\\
 t\epsilon_R(t)\longrightarrow c_R,\qquad
 t(\epsilon_R(t)+d_R(t))\longrightarrow c_R,\\
 \boxed{\displaystyle
 \sup_{0<t<\infty}t\epsilon_R(t)
 =\sup_{0<t<\infty}t(\epsilon_R(t)+d_R(t))
 =c_R=\frac{\lambda W}{V}.}
 \end{gathered}
 \tag{HS4}
\]
Every limit in HS4 holds as \(t\to\infty\) with this one \(R\) fixed. The suprema need not be attained at a finite strength. In particular, \(t\epsilon_R\) is not claimed monotone; the monotone quantity displayed is \(tH_R\).

## 2. A countable unbiased sign decoder

The following elementary lemma does not require centering, ferromagnetism or independence of the spins. Let \(I\) be finite or countable, let \(\sigma_i\in\{-1,1\}\) have any joint law, let \(q_i>0\), and let \(b_i\) be deterministic real coefficients. Assume
\[
 \sum_{i\in I}\frac{b_i^2}{q_i}<\infty,\qquad
 X_J=\sum_{i\in J}b_i\sigma_i\longrightarrow X_b
 \quad\hbox{in }L^2
 \quad\hbox{along a fixed finite exhaustion }J\uparrow I .
 \tag{HS5}
\]
The target-existence hypothesis in HS5 is needed for a general nonsummable rate array. For example, \(q_i=i^2\), \(b_i=1\) and all spins equal to the deterministic value \(1\) satisfy the first sum but do not give an \(L^2\) target. If \(\sum_iq_i<\infty\), Cauchy--Schwarz instead gives \(\sum_i|b_i|\le(\sum_i b_i^2/q_i)^{1/2}(\sum_iq_i)^{1/2}<\infty\), so target existence is automatic and independent of exhaustion. Zero-rate coordinates must be omitted or have coefficient zero; this lemma does not recover an unobserved target coordinate by assertion.

For \(s>0\), let \(\Phi,\phi\) denote the standard Gaussian distribution and density, and define
\[
 m(s)=2\Phi(\sqrt s)-1,\qquad
 h(s)=m(s)^{-2}-1,\qquad F(s)=s h(s).
 \tag{HS6}
\]
For fixed \(t>0\), set \(Y_i=\sqrt{tq_i}\sigma_i+N_i\) and
\[
 \eta_i(t)=\frac{\operatorname{sign}Y_i}{m(tq_i)}-\sigma_i,\qquad
 E[\eta_i(t)\mid\sigma]=0,\qquad
 E[\eta_i(t)^2\mid\sigma]=h(tq_i).
 \tag{HS7}
\]
Here the conditioning is on the entire spin configuration; each event \(Y_i=0\) has probability zero. Indeed \(E[\operatorname{sign}Y_i\mid\sigma]=m(tq_i)\sigma_i\) and \((\operatorname{sign}Y_i)^2=1\). Conditional independence of the noises shows that distinct \(\eta_i\) are conditionally independent and unconditionally orthogonal. Each is also orthogonal to every square-integrable spin-measurable random variable. The variance in HS7 is independent of the value and prior mean of \(\sigma_i\).

The function \(F\) is bounded on \((0,\infty)\), with precise endpoint behavior
\[
 \lim_{s\downarrow0}F(s)=\frac{\pi}{2},\qquad
 F(s)\sim\frac{4}{\sqrt{2\pi}}\sqrt s\,e^{-s/2}
 \quad(s\to\infty).
 \tag{HS8}
\]
At zero, use \(m(s)\sim\sqrt{2/\pi}\sqrt s\). At infinity, write \(p=\Phi(-\sqrt s)\), so \(h(s)=4p(1-p)/(1-2p)^2\), and use the elementary Gaussian tail asymptotic \(p\sim\phi(\sqrt s)/\sqrt s\). For a direct global domination, when \(0<s\le1\), \(m(s)=2\int_0^{\sqrt s}\phi(u)\,du\ge2\phi(1)\sqrt s\); when \(s\ge1\), \(h(s)\le4\Phi(-\sqrt s)/m(1)^2\). Consequently
\[
 F(s)\le\frac{1}{4\phi(1)^2}\quad(0<s\le1),\qquad
 F(s)\le\frac{4\sqrt s\,\phi(\sqrt s)}{m(1)^2}\quad(s\ge1).
 \tag{HS9}
\]
The Gaussian tail bound used here follows by integrating \(u\phi(u)\) over \(u\ge\sqrt s\); its asymptotic follows by integration by parts. Thus no sharp optimization of \(\sup F\) is needed.

Orthogonality and HS9 imply \(\sum_i b_i^2 E\eta_i^2\le t^{-1}(\sup F)\sum_i b_i^2/q_i<\infty\). Hence \(\sum_i b_i\eta_i\) converges in \(L^2\). Along the same exhaustion, the finite observation-measurable sums \(\sum_{i\in J}b_i\operatorname{sign}(Y_i)/m(tq_i)\) converge in \(L^2\) to
\[
 \widehat X_t=X_b+\sum_i b_i\eta_i(t),\qquad
 E|\widehat X_t-X_b|^2=\sum_i b_i^2h(tq_i).
 \tag{HS10}
\]
The limit is measurable with respect to the completed full-record sigma field: an \(L^2\) limit of variables measurable with respect to that field remains measurable. This establishes the estimator without assuming convergence of its absolute series.

Conditional expectation minimizes mean-square error. HS8--HS10 therefore give
\[
 \operatorname{MMSE}(X_b\mid Y(t))
 \le\sum_i b_i^2h(tq_i),\qquad
 0\le t\,\operatorname{MMSE}(X_b\mid Y(t))
 \le\sum_i\frac{b_i^2}{q_i}F(tq_i)\longrightarrow0 .
 \tag{HS11}
\]
The last limit is dominated convergence over one fixed summable coefficient array. The arrays, the target and its law do not vary in this limit. No common nested coupling of the experiments for different \(t\) is required.

For the original bulk target, \(b_i=w_i\), \(q_i=w_i/\lambda\), and \(\sum_i b_i^2/q_i=\lambda W<\infty\). Target existence is automatic since \(W<\infty\). Thus HS11 proves \(t u_R(t)\to0\) directly in the actual countable fixed-\(R\) experiment.

## 3. Finite energy removes the covariance kernel

On \(\ell^2(\mathbb Z^3)\), retain the original covariance operator and target vector
\[
 K=(\sqrt{q_iq_j}G(i,j))_{i,j},\qquad
 a_i=\sqrt{\lambda w_i/V},\qquad
 \langle a,Ka\rangle=1,\qquad
 \|a\|_2^2=c_R=\lambda W/V .
 \tag{HS12}
\]
The summable signal \(\sqrt q\,\sigma\) is an \(\ell^2\)-valued random variable of deterministic squared norm \(W/\lambda\). Hence \(K\) is positive trace class. The retained bound \(G*w\le\lambda\) gives \(K\le I\) by the symmetric Schur estimate with positive test vector \(\sqrt w\), as proved in MS5. These are covariance-operator statements and do not use Loewner monotonicity under deletion.

For any \(v\in\ell^2\), the series \(Z_v=\sum_i v_i\sqrt{q_i}\sigma_i\) converges absolutely, since \(\sum_i|v_i|\sqrt{q_i}\le\|v\|_2(\sum_iq_i)^{1/2}\). It is centered with variance \(\langle v,Kv\rangle\). Fix one site \(j\). The sum over all other sites is measurable with respect to their spins, and the nearest-neighbor Gibbs conditional law gives
\[
 \begin{split}
 \operatorname{Var}(Z_v\mid\sigma_{i\ne j})
 &=v_j^2q_j\operatorname{Var}(\sigma_j\mid\sigma_{i\ne j}),\\
 \operatorname{Var}(\sigma_j\mid\sigma_{i\ne j})
 &=\operatorname{sech}^2\!\left(\beta_c\sum_{i\sim j}\sigma_i\right)
 \ge\operatorname{sech}^2(6\beta_c)>0.
 \end{split}
 \tag{HS13}
\]
The prescribed critical free state is a Gibbs state, so this single-site conditional identity applies without imposing a spin condition at infinity. If \(\langle v,Kv\rangle=0\), the variance decomposition and HS13 force \(v_j^2q_j=0\) for every \(j\). Because every \(q_j>0\), \(v=0\). Therefore \(\ker K=\{0\}\).

This is only injectivity. It is not a positive lower spectral bound on \(K\); in infinite dimension the eigenvalues of a trace-class injective operator can tend to zero. Nor does it assert injectivity for an operator indexed by additional zero-rate coordinates.

## 4. Exact complete linear residual

The normalized target is \(X/\sqrt V=\sum_i a_i\sqrt{q_i}\sigma_i\). The output covariance, on deterministic finite linear combinations, is \(I+tK\), and its covariance vector with this target is \(\sqrt t\,Ka\). Minimizing the linear prediction quadratic form, then completing finite coefficients in \(\ell^2\), gives
\[
 \frac{P_{\rm lin}(t)}V
 =t\langle Ka,(I+tK)^{-1}Ka\rangle,\qquad
 H_R(t)=\langle a,K(I+tK)^{-1}a\rangle .
 \tag{HS14}
\]
The passage to the closed span is legitimate because \(I+tK\) is bounded and bounded below by \(I\). A noise sequence itself need not belong to \(\ell^2\) for its deterministic \(\ell^2\) linear combinations to converge in \(L^2\). Formula HS14 is the original scalar MS/AS resolvent, restated to make its normalization explicit.

For the finite spectral measure \(\mu_a(B)=\langle a,E_K(B)a\rangle\), the integrand \(t\kappa/(1+t\kappa)\) increases to \(\mathbf1_{\{\kappa>0\}}\). By the just-proved trivial kernel,
\[
 tH_R(t)=\int_{[0,1]}\frac{t\kappa}{1+t\kappa}\,\mu_a(d\kappa)
 \uparrow\mu_a((0,1])=\|a\|_2^2=c_R .
 \tag{HS15}
\]
This also sharpens the retained inverse-first-spectral-moment bound to equality for this particular strictly positive-rate Gibbs model. Namely the probability \(\nu_R(d\kappa)=\kappa\mu_a(d\kappa)\), of total mass \(\langle a,Ka\rangle=1\), satisfies
\[
 \int_{(0,1]}\frac{1}{\kappa}\,\nu_R(d\kappa)
 =\frac{\lambda W}{V}.
 \tag{HS16}
\]
The older MS7 formulation correctly kept a possible covariance kernel. HS16 uses the additional finite-energy argument; it is not a correction of the old general spectral statement.

## 5. The original deletion identity and exact supremum

The adopted actual-output NW identity, as completed at fixed \(R,t<\infty\) in AS16 and MS9, is
\[
 u_R(t)=E_{\mathcal Q_R}[e^{-tM_R}\Xi_C(t)]
       =L_R(t)+d_R(t),\qquad
 0\le L_R(t),d_R(t)\le u_R(t).
 \tag{HS17}
\]
Its likelihood direction, endpoint mixture, genuine free complement and original rates are exactly those of HS1--HS3. This identity uses the actual output denominator, not a Gaussian reference denominator. No spin law conditional on the current record is substituted for the fresh deleted spin experiment.

The finite-volume identities and their fixed-source, summable-source and countable-observer passages are retained inputs from MS/AS and their stated ancestry. At each finite \(t\), those inputs have already constructed the actual complete record and likelihood. We use HS17 only after that construction, and then take \(t\to\infty\). No convergence of finite-volume errors uniform in \(t\), no interchange with \(R\to\infty\), and no newly invented infinite current event is required here.

HS11 implies \(tL_R,td_R\to0\). Combining HS2 and HS15 gives \(t\epsilon_R=tH_R-tu_R\to c_R\). Also \(\epsilon_R+d_R=H_R-L_R\), whence
\[
 0\le t\epsilon_R(t)\le tH_R(t)\le c_R,\qquad
 0\le t(\epsilon_R(t)+d_R(t))
    =t(H_R(t)-L_R(t))\le c_R .
 \tag{HS18}
\]
Both left-hand quantities have limit \(c_R\), so their suprema over finite positive \(t\) equal \(c_R\). This proves all of HS4. The undamped likelihood excess is not estimated by this argument.

On the prescribed SQ tail, the previously proved source estimates give
\[
 1\le c_R=\lambda W/V\le C .
 \tag{HS19}
\]
The lower bound also follows directly from \(K\le I\) and \(\langle a,Ka\rangle=1\). Therefore \(\sup_{t>0}t\epsilon_R\) and \(\sup_{t>0}t(\epsilon_R+d_R)\) cannot tend to zero there. This statement remains true on any hypothesized Binder-vanishing subbranch; it supplies no proof that such a subbranch exists or does not exist.

AS/MS already give absolute all-strength convergence under that Binder hypothesis; AS/OP also distinguish particular negative-power strength normalizations. HS19 is compatible with all of them: an absolute error can approach zero across scales while its high-strength \(1/t\) coefficient stays positive. The present proof provides neither a rate uniform in \(R\) for HS11 nor a fixed prescribed schedule \(t_R\) reaching that coefficient. It gives no native lower information floor, hard-plane recovery, positive Binder amplitude or non-Gaussian conformal scaling limit.

## 6. Exact sources, overlap and personal reading scope

The comparison in this section is restricted to the actually read UE, AS, MS and OP texts. It is not a repository-wide or literature-wide priority claim. No external result beyond elementary Gaussian calculus and the displayed single-site Gibbs identity is newly imported for the sign or kernel proofs.

The immutable repository pin \(9917587321b201b817b3a1730c841a8afab7d2fd\) was fetched as a complete tree in this task: 4,707 entries, truncated=false. It binds the six UE/AS/MS paths below. Let P333 be research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/ and P332 be research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. All byte counts are UTF-8 and LF counts are literal newline characters.

| Source and exact path | Actual Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| UE: P333 work/all-strength-smooth-record-energy.md | 517b70813e586a9c8ec60024eddb8e3b3b076b90 | 16151 / 221 | ec8f22d70da02cf6419b2cb04c316ce1ef671a60ea28d80addd89b2f8aaf1dc5 |
| UE review: P333 work/review-all-strength-smooth-record-energy.md | 3d1177e763c083a91ecb8dcdb40a4ca0d42fabdf | 25599 / 256 | b977936188d9dc62674ed4bd30d21c892be352333854eb13120fe52f65418dac |
| AS: P333 work/all-strength-native-gain-and-mass-resolvent.md | 94afe4569e51456bfddd0d0efa1c4bd5df3bc171 | 31947 / 373 | f30f23b4733910477a448e0bda79da6aa14ca458ea9123b5d108edeaca22b68d |
| AS review: P333 work/review-all-strength-native-gain-and-mass-resolvent.md | e17d59e3c44edf03463793e27a788791a5f2e8f7 | 46468 / 465 | 966fb7ee2de0c08a594d5f4f8b1d9144b00be82a4b0b1af46ecb8b3da11412c4 |
| MS: P332 work/original-component-mass-spectral-mixture.md | a555917e380c13b7fb9cffe40219809ac2b0b44b | 33700 / 294 | 5d38c98c73f9e176b70d911074a835f6e19653ff08ecbb3464b6856c0f6d5ffd |
| MS review: P332 work/review-original-component-mass-spectral-mixture.md | d89e0577737e4d4e8dedaa326d9dbb498898f6b1 | 39572 / 252 | 5bd4489503f83574f53c3560f34824c83cad14b84eb29db28f3470c1e8639c6e |
| OP canonical: P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| OP complete final review: P332 work/review-bounded-precision-occupation-spectral-mixtures.md | 8c89be523060d1bd025a267c016b53a7c374c371 | 43165 / 186 | b3134c66a95a78faadfdee0066d28c6000cdd9391b1341444d42c6a6f74a7a21 |

OP and its review are identified by their previously actually saved immutable objects and intended canonical paths; this table does not claim that they belonged to the earlier 991758 tree. Later publication reports are not backdated into this source reading record.

UE main and its complete review were both newly fetched, hashed and read in full during this task. UE7--15 already prove centered linear channel reconstruction with its explicit \(O(1/t)\) noise cost, including observed-support qualifications and the conditional all-strength energy conclusion. The debiased sign decoder and exact nonzero strength-multiplied supremum were not found in those fully read texts. Their older reconstruction remains credited rather than presented as an invention here.

AS main and its review were fully read previously during preparation for OP. In this task the writer reread main lines 9--99, 139--194 and 290--308, and searched the retained complete texts for the relevant endpoint assertions. AS29 already bounds the original linear residual by \(1/(1+t r_R)\), \(r_R=V/(\lambda W)\). AS16 supplies the completed exact output identity; AS8's absolute and negative-power all-strength normalizations differ from multiplying the gap by \(t\). The present proof does not adopt its native gain upper bound as a lower premise.

MS main and its complete review were also fully read previously. The current reread covered main lines 53--98, 121--136 and 164--177, with keyword checks of the retained full strings. MS7 explicitly allows a covariance kernel in its inverse spectral bound; MS8--9 supply the original resolvent and completed NW identity. MS15--16 use an \(O(1/t)\) tail to prove the absolute all-strength conclusion. Those results, source normalizations and completed probability laws are adopted here; their full upstream proofs are not freshly audited in this task.

The writer previously completed the full nonauthor review of OP, including the entire 313-LF canonical and its exact binding. The current task rechecked the stored high-strength and zero-spectrum clauses, rather than claiming another fresh full review. OP19 treats the specified negative-power normalizations over bounded deterministic profiles, and OP21 requires a positive lower profile for its absolute all-strength extension. The present scalar result uses strictly positive full-bulk \(q\); it does not remove OP's zero-profile qualifications or transfer automatically to sparse observation sets.

The new material is the qualified countable decoder, its application to the fixed original experiment, the finite-energy removal of the spectral kernel, and their combination with the already established exact NW identity to yield HS4. Root and the writer are authors of this combination. No new numerical tests were performed, and no existing manuscript or peer unit was edited. At author freeze this complete text is retained only in memory; no remote storage or publication of it has been performed. The original critical non-Gaussian conformal-limit question remains open. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 092e249a0ccaff3c6b1ba6a764655c3113d429f8 and fully read back at 2026-10-08 17:11:37 UTC. Its separately actual complete raw-review prefix is 422ef62d0483e725f73e8e0f177e247c292a5ac4, 30182 B /140 LF, SHA-256 0e81d0b2671965997841185a8c428a91b2aed10bb99a6405a01b5889f54e0dc4, read back at 2026-10-08 17:27:00 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
