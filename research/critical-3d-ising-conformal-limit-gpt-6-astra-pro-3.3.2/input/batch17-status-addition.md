## Seventeenth batch: centered contraction and the deterministic scale boundary

The [scope report](../work/review-seventeenth-batch-scope.md), [independent report review](../work/review-seventeenth-batch-report.md) and [source manifest](../input/seventeenth-batch-sources.json) bind the exact proofs, reviews and source archives. The initial mathematical checkpoint is 24ec79bc14b0d014a86616548f0d9550ccb45df8; a bounded later read at 874d79e46dae54191e2227a9a500a8901da04b24 covers the new replica-deletion package. All 378 own-unit baseline files initially match the preceding publication. Every original obligation in the table above remains open.

### 1. An actual positive compression with a uniform factor

For every finite free zero-field ferromagnet, and every nonnegative variance-one \(\ell^1\) source in the prescribed infinite state, the physical two-pair-current contact kernel defines a bounded self-adjoint operator \(P_f\) on its original pair probability
\[
\pi_f(a,b)=f_af_bG_{ab}.
\]
Let \(\nu_f\) be the original endpoint marginal, \(J_fr(a,b)=r(a)+r(b)\), and \(Q_f\) the orthogonal projection onto the closed space \(\mathcal H_f=J_fL_0^2(\nu_f)\). The [contraction proof](../work/centered-endpoint-contraction.md) gives
\[
\boxed{0\le T_f=Q_fP_f|_{\mathcal H_f}\le\tfrac12 I,\qquad
\|(I-T_f)^{-1}\|\le2.}
\tag{B17.1}
\]
For \(X=M_f\), \(Y=M_{fr}\), \(E[XY]=0\), its exact upper defect is
\[
\tfrac12\|J_fr\|_{\pi_f}^2-\langle J_fr,P_fJ_fr\rangle_{\pi_f}
=\tfrac12E_{\pi_f}(r(a)-r(b))^2+2E[X^2Y^2].
\]
The lower bound uses the previously audited DSS fixed-slice positivity. The [complete independent review](../work/review-centered-endpoint-contraction.md) checks the completed domain, zero-correlation channels, repeated occurrences and every constant. The constant is sharp in the stated finite-ferromagnet class; at each fixed actual Gaussian scale the norm is strictly below \(1/2\), without a stronger uniform gap.

For the exact Gaussian score \(a_N(x)=|x|^2/N^2-\frac12\partial_{\log N}\log V_N\), put \(s_N=J_fa_N\), \(\delta_N=D(f_N,f_N,f_N,f_N)/2\), and \(g_N=Q_fP_f1\). The actual fourth-defect drift is
\[
\delta_N'=2\langle s_N,g_N\rangle,\qquad
\|g_N\|^2\le\delta_N/2,\qquad
|\delta_N'|^2\le2\delta_N\|s_N\|^2.
\tag{B17.2}
\]
This controls speed, not a convergent primitive. The [coordinate supplement](../work/endpoint-resolvent-interface.md) derives the exact partner operator \(K\), squared-spin operator \(W\), \(0\le W_0\le K_0\le I\), and
\[
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0).
\]
The factor order, changing endpoint measure and centered cubic response remain explicit. This is a static source identity, not a proved renormalization map.

One further original-source cancellation is proved. If \(m_N(u)=E_{\pi_N}[(P_N1)(U,V)\mid U=u]\), then \(0\le m_N\le1\), and differentiation yields
\[
\delta_N''+2\delta_N'
=6D(f_N,f_N,a_Nf_N,a_Nf_N)
-4\delta_NE[(X_N')^2]
+4\operatorname{Cov}_{\nu_N}(m_N,a_N^2).
\tag{B17.2a}
\]
Every prime is a logarithmic-scale derivative and \(X_N=M_{f_N}\). The covariance on the right has no proved sign or integrable bound. The constant-probe derivative cancels a polarized term exactly; differentiating a general corrector still requires that term and the changing projection. No dissipation inequality is inferred.

The final coordinate supplement and [deterministic interface](../work/deterministic-scale-interface.md), ER33 and DI23–DI25, also prove an original Gaussian-path uniform bound. For the actual squared-spin form \(\langle r,W_Ns\rangle_{\nu_N}=E[X_N^2M_{f_Nr}M_{f_Ns}]\) and polarized form \(\langle r,C_Ns\rangle_{\nu_N}=E[X_NX_N'M_{f_Nr}M_{f_Ns}]\),
\[
C_N^2\le C W_N,\qquad
\|C_Nv_N\|_{\nu_N}^2\le C\delta_N(1-\delta_N),\qquad N\ge1,
\]
where \(v_N\) is the actual static endpoint corrector. The proof uses the nonnegative source \((|x|^2/N^2)f_N\) in DSS, keeps every finite-cutoff variance factor, and completes the forms in \(L^2(\nu_N)\). This controls magnitude without integrable decay and does not justify differentiating the entire moving-metric resolvent in operator norm.

### 2. Concentration does not choose the deterministic field law

The [scale-germ theorem](../work/sequence-scale-germ.md), with [complete review](../work/review-sequence-scale-germ.md), proves
\[
0\le E[Y_NY_M]\le C(N/M)^{1/2},\qquad 1\le N\le M,
\]
using the actual variance at each real width and the retained all-ratio susceptibility estimate. A positive dyadic Gaussian envelope extends the estimate to every real Schwartz Lipschitz cylinder.

For a fixed bounded such cylinder \(F_N\), define \(\mathcal A_{a,T}=T^{-1}\int_a^{a+T}F_{e^t}\,dt\). Its actual centered MGF satisfies
\[
E e^{s(\mathcal A_{a,T}-E\mathcal A_{a,T})}
\le e^{C_Fs^2/T}.
\tag{B17.3}
\]
Consequently a prescribed countable family has almost-sure deviation \(O_F(\sqrt{\log T/T})\) at every real \(T\to\infty\), for fixed starting point \(a\ge0\). The deterministic means \(E\mathcal A_{a,T}\) and unmixed \(EF_N\) are not proved convergent.

The complete countable record of \(Y_N\) over a dense subset of any open interval \((R,R+1)\) generates exactly the sigma-algebra of the radial shell sums \(A_m=\sum_{|x|^2=m}\sigma_x\). In particular it determines \(A_0=\sigma_0\), giving joint/product TV exactly \(1/2\). Analytic uniqueness is supplemented by a compact measurable inverse and a weighted \(\ell^1\) density proof of finite signed reconstruction. A fixed-sensitivity finite reconstruction has covariance at most \(C\sum_j\ell_jN_j^{-1/2}\) with \(\sigma_0\), so uniform accuracy costs total sensitivity at least \(c\sqrt R(1-e)\).

Every fixed bounded microscopic observable nevertheless becomes independent of each fixed bounded Lipschitz field cylinder in the stated covariance limit. No claim is made for arbitrary discrete widths accumulating only at infinity. The [deterministic interface](../work/deterministic-scale-interface.md) keeps local logarithmic continuity and bounded long-window signed averages separate from the missing uniform tail Cauchy property.

### 3. All fixed-order chain masses and the exact unproved remainder

The [higher-insertion manuscript](../work/higher-annular-insertion.md), [root review](../work/review-higher-annular-insertion-root.md) and source ledger prove, for every fixed \(r\), original critical chain mass \(c_{x,r}=1+O_r(1/L)\) and normalized near-root TV \(C_r|x-x'|/m\). The proof converts the two-chain mass and one-sided regular link bound into an absolute aggregate link error, then telescopes fixed-order products. It does not assume a higher-hit chain inequality.

The finite colored insertion keeps every retained-color exterior observation, source normalizer and prefix factor. Its \(r\)-th outer error is at most \(C_rM^{2r+1}/N\) after fixed-parameter free exhaustion. The multi-target gain is an alternating deletion difference over the actual partition of unhit components. A positive-probability homogeneous square record has \(H_2=-\tanh^4\beta\); negativity after the remaining records are averaged is not proved.

Ordinary powers contain positive repeated-scale mass at least \(1-(L)_r/L^r\). Sampling without replacement removes those collisions exactly and leaves the complete centered signed measure \(\mathscr R_{x,4}^\Gamma\), including chain-mass and colored-gain corrections. The required new estimate is
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\sup_{0\le F\le1,\ F\text{ on a fixed finite exterior projection}}
|\mathscr R_{x,4}^\Gamma(F)|\le C_*/L^2,
\tag{B17.4}
\]
with one constant independent of all admissible geometry, roots, far endpoint, marker sets and projection. **B17.4 / HI43 remains open.**

If it holds, \(n\le N^{1/100}\), \(m=\lceil N^{1/40}\rceil\), \(M=\lfloor N^{1/12}\rfloor\) give the integrable conditional comparison
\[
\operatorname{TV}(\mu_{xp}|_{\mathcal E_N},\mu_{x'p}|_{\mathcal E_N})
\le C[(\log N)^{-2}+N^{-3/200}+N^{-1/4}].
\]
The unconditional exterior modulus remains the batch16 \(C/\log N\) theorem. Constant-test cancellation of the remainder is not a variation bound.

### 4. Exact-model limits of two proposed upgrades

The [full-count theorem](../work/full-current-boundary-source.md), [flow review](../work/review-full-current-boundary-source.md) and root current review show that revealing all counts on \(E(\Lambda_R)\) changes the exterior law to the actual deleted-edge current with source set \(A\triangle\partial k\). With \(P_R\) its number of interface sources,
\[
P(P_R<\epsilon_\beta R(2R+1)/2)
\le e^{-\epsilon_\beta R(2R+1)/8},
\qquad \epsilon_\beta=\frac{\tanh^4\beta}{1+\tanh^4\beta}.
\tag{B17.5}
\]
The bound is volume- and source-uniform and passes to the actual critical free current. New ports can arise from microscopic crossing loops. This excludes a direct reuse of a fixed-pair mixing theorem after full internal conditioning; it does not exclude a controlled alternative exploration.

The [native dipole proof](../work/native-dipole-translation.md), with [independent review](../work/review-native-dipole-translation.md), gives a nonnegative translation kernel whose matrix at three dipoles is
\[
\begin{pmatrix}c&c&d\\c&c&c\\d&c&c\end{pmatrix},
\qquad c=2G(Le_1)^2,\quad 0\le d\le2G(2Le_1)^2<c.
\]
Its vector \((1,-2,1)\) has negative quadratic form. The same direction embeds in the complete Gaussian pair \(L^2(\pi_N)\), with a possibly growing norm. The first nonzero spectator sector retains its mass \(z^2/(2M_N(z))\) and inverse-component factor \(2/3\). Coincident/shared marks are essential to this short resolved certificate, and no nonvanishing smooth-source contribution or sign of the radial covariance is inferred. The positive additive compression in B17.1 is fully compatible with this unrestricted negative direction.

### 5. New peer evidence, preservation and next estimate

The [peer audit](../work/review-peer-deletion-transport.md) reconstructs four complete deletion/screen/transport packages at the initial checkpoint. The four-source Hölder estimate was already proved in this unit and is not new input. The exact two-source deleted-field coupling and screened response retain their actual hole laws, original variances and revealed-history scope. The exchangeable/wire examples retain their nonhomogeneous finite-model limitations.

The [replica-deletion audit](../work/review-replica-deletion-iteration.md) separately inspects the later source. Its full replica-difference identity preserves a common random hole, the original source-square tilt and conditional independence. The scalar sixth-cumulant sign gives an annealed unnormalized fourth-defect factor four. Iteration controls \(m\) actual fresh-domain deletions when \(4^m\delta\to0\); it neither restores the older qualified linear-step claim nor proves a positive critical response.

The priority remains proving an exponent and a finite signed variance primitive, and making a determining family of actual unmixed field expectations Cauchy. The static endpoint compression has not been identified with a scale transition; its forcing and higher spectator sectors remain. HI43 is an explicit possible improvement of a remote-current input, whose transfer to the comparable-scale source law also requires proof.

No original obligation is closed. One exploratory floating-point finite gain search found no certified averaged counterexample; it is not proof evidence. Earlier mathematical executables and peer checkers were not run in this batch. Artifact checks verify declared byte identities, preserved historical content and write scope, separately from the analytical reviews.
