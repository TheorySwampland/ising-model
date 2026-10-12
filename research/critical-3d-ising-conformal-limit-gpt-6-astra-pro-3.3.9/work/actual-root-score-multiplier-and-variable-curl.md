# An actual root-score multiplier and one variable-curl absorption

Unit **Ising 3.3.9**, 2026-10-12 UTC. Sole mathematical author: **/root/repeated_sector_bounds**. Candidate **RSM-author-v1**, with **0 completed independent reviews** at freeze. Root assigned the original nonlinear cumulative remainder as the target and supplied no formula, proof step or repair. No future reviewer was chosen or consulted during formation.

The new estimate controls multiplication by the original root-averaged score under the **actual common output law**, for an arbitrary varying matrix test. Its gradient coefficient is \(O(t^2)\), independent of dimension. Applied to the exact variable mark, it removes one part of GCL's nonlinear curl at an explicitly small terminal cost and a weighted **actual first component mass**. The remaining centered covariance curl, signed matrix covariance and positive-time mass input are retained. This does **not** complete GCL24, VMA18, the original actual likelihood bound or the original conformal-limit problem.

## 1. Unchanged original finite experiment

Use the finite zero-field free Ising ferromagnet with finite \(J_e\ge0\), full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and fixed \(q_i\ge0\) with \(q_iF_i\le w_i\). On the entire observed set \(I=\{i:q_i>0\}\), set
\[
s_i=\sqrt{q_i}\sigma_i,\quad A=E_0ss^{\mathsf T},\quad
0<\rho=\|A\|_{\rm op}\le1,\quad f_k=\sqrt{q_k}F_k,\quad c=1+\rho .
\tag{RSM1}
\]
The full observed-space cap is explicit, including any unrelated source-free block. It is not inferred there from a vacuous source inequality. Roots in the sums have \(f_k>0\). With no active root, all raw source tensors vanish and no normalized claim below is formed. An active case with \(\rho=0\) is impossible.

Keep the complete original sourced-plus-vacuum component law
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
 \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2 .
\tag{RSM2}
\]
Here \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i)\), \(Z_\varnothing=1\), and \(W_{xk}(C)\) sums both original factorial current weights on induced \(C\), with boundaries \((\{x\}\triangle\{k\},\varnothing)\), complete positive-support union connected on \(C\), and both marked endpoints retained. In particular the physical root remains for \(x=k\), including \(W_{kk}(\{k\})=1\). There is no path-only or parity-only replacement.

For \(h_i=\sqrt{q_i}z_i\), write \(\zeta_U(z)=Z_U(h)/Z_U(0)\), \(R_C=\zeta_{C^c}/\zeta_\Lambda\), and
\[
\begin{gathered}
B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
M_C=\operatorname{tr}B_C=\sum_{i\in C\cap I}q_i,\quad
d_C=E_hs-\widetilde E_{C^c,h}s,\quad \omega_C=M_C-\|d_C\|^2,\\
\bar B_k^0=E_{Q_k}B_C,\quad U_k=E_{Q_k}R_C^2B_C,\quad
a_k=E_{Q_k}R_C^2,\quad V_k=a_k\bar B_k^0,\quad E_k=U_k-V_k,\\
T_0=4\sum_k f_k^2\|\bar B_k^0\|_{\rm HS}^2,\quad
\beta_k=\frac{4f_k^2}{T_0},\quad
g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\quad
d\Pi_0=\beta_k g(C,D)\,dQ_k(C)dQ_k(D).
\end{gathered}
\tag{RSM3}
\]
Deleted coordinates are extended by zero. \(B_C\) is symmetric and entrywise nonnegative, not assumed PSD. All matrix and tensor labels are ordered and may coincide. In every active channel \(g\ge q_k^2>0\), and \(T_0>0\). There is one \(g\); the component means remain inside the squared normalizer.

The observation is \(O_t=ts+B_t^{\rm raw}\), with the original zero-field spin sample and independent raw Brownian noise. For \(t>0\), its density and the pair-weighted density are exactly
\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
p_tR_C^2R_D^2
=\varphi_t e^{-tq_\Sigma/2}\zeta_{C^c}^{\,2}\zeta_{D^c}^{\,2}\zeta_\Lambda^{-3},
\quad q_\Sigma=\sum_Iq_i .
\tag{RSM4}
\]
At zero time use the point mass at zero. No bound on \(q_\Sigma\) is assumed.

Retain the exact finite normalization \(\pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z)\), and write
\[
\widehat d_k=E_{\pi_{k,z}}d_C,\quad
Y_k=-\log a_k,\quad \gamma_k=E_{\pi_{k,z}}\omega_C .
\]
The already proved RNI6–13, RNI15 and RNI18 facts used here are
\[
\begin{gathered}
0<a_k\le1,\quad0\le\gamma_k\le1,\quad
\nabla\log a_k=-2\widehat d_k,\quad
\|\widehat d_k\|^2\le\rho Y_k,\\
E_{P_t}a_k^{-p}\le[1-p(e^{2\rho t}-1)]^{-1/(2\rho)}
\quad\text{if }p>0,\ p(e^{2\rho t}-1)<1,\\
E_{P_t}Y_k\le\frac{e^{2\rho t}-1}{2\rho},\qquad
\mathcal L_0(t):=\sum_k\beta_kE\|V_k\|^2\le1,\qquad
\mathcal L(t):=\sum_k\beta_kE\|U_k\|^2\ge e^{-2ct}.
\end{gathered}
\tag{RSM5}
\]
All expectations in this manuscript are under the original \(P_t\), unless their measure is written explicitly. The component normalization is only algebra inside original sums.

## 2. Entropy under the actual output

Ding–Song–Sun Corollary 1.3 and positive association give \(0\le\operatorname{Cov}_h(s_i,s_j)\le A_{ij}\) entrywise. For signed \(v\), its quadratic form is therefore at most \(|v|^{\mathsf T}A|v|\le\rho\|v\|^2\). Thus \(0\preceq\mathsf C(z)\preceq\rho I\), not necessarily \(\mathsf C(z)\preceq A\). For fixed \(0<t\rho<1\),
\[
\nabla^2[-\log p_t(z)]=t^{-1}I-\mathsf C(z)
\succeq m_t I,\qquad m_t=t^{-1}-\rho>0,\qquad
\kappa_t=m_t^{-1}=\frac{t}{1-\rho t}.
\tag{RSM6}
\]
This is curvature of the actual observation density, with its full \(\zeta_\Lambda\).

The classical strong-convexity log-Sobolev inequality consequently gives, for every smooth finite-dimensional tensor field \(F(z)\) with the integrability required below,
\[
\operatorname{Ent}_{P_t}(\|F\|^2)
\le2\kappa_t E_{P_t}\|\nabla F\|^2 .
\tag{RSM7}
\]
Here \(\operatorname{Ent}(f)=E(f\log f)-(Ef)\log(Ef)\), \(0\log0=0\); all tensor coordinates are summed. This classical inequality and its curvature principle are not new results.

For a complete coefficient verification in this setting, let \(\mathscr A_t=\Delta-\nabla(-\log p_t)\cdot\nabla\), with semigroup \(P_u^{[t]}\) and invariant measure \(P_t\); \(u\) is an auxiliary proof parameter, not observation time. The Hessian in RSM6 lies between \(m_tI\) and \(t^{-1}I\). Its drift is globally Lipschitz, synchronous trajectories contract at rate \(m_t\), and the derivative flow has norm at most \(e^{-m_tu}\). Cauchy–Schwarz applied to the derivative-flow formula yields, for smooth \(f\) with bounded first derivatives, bounded above and below away from zero,
\[
\frac{\|\nabla P_u^{[t]}f\|^2}{P_u^{[t]}f}
\le e^{-2m_tu}P_u^{[t]}\!\left(\frac{\|\nabla f\|^2}{f}\right).
\]
The same contraction, coupled to a stationary trajectory, gives convergence of bounded Lipschitz tests to their \(P_t\) mean. Invariance and integration by parts give
\(\frac d{du}\operatorname{Ent}(P_u^{[t]}f)
=-E\|\nabla P_u^{[t]}f\|^2/(P_u^{[t]}f)\).
Integrating to infinity therefore gives
\(\operatorname{Ent}(f)\le(2m_t)^{-1}E\|\nabla f\|^2/f\).
Put \(f=\|F\|^2+\epsilon\); the quotient of gradient squares is at most \(4\|\nabla F\|^2\). Let \(\epsilon\downarrow0\), first for compactly supported smooth \(F\), then by cutoffs. This proves RSM7, in particular for all matrix fields used here, whose values and first derivatives have finite exponential-linear envelopes. No density or component law is replaced by the auxiliary semigroup.

For any nonnegative \(Y\) with \(Ee^{pY}<\infty\), entropy's variational inequality gives
\[
pE[Y\|F\|^2]\le
\operatorname{Ent}(\|F\|^2)+E\|F\|^2\log Ee^{pY}.
\tag{RSM8}
\]
Indeed, if \(E\|F\|^2>0\), use Jensen for the logarithm under density \(\|F\|^2/E\|F\|^2\) relative to \(P_t\). If its mean is zero, both sides have the required zero interpretation. Cutoffs justify the same expression for the present unbounded fields.

## 3. A uniform multiplier for every varying matrix mark

Set, for \(0<t\rho<1\),
\[
\delta_\rho(t)=e^{2\rho t}-1,\qquad
\mathfrak a_\rho(t)=\frac{4\rho t\,\delta_\rho(t)}{1-\rho t},\qquad
\mathfrak b_\rho(t)=\delta_\rho(t)\log2.
\tag{RSM9}
\]
Both coefficients extend to zero by value zero, are increasing, and satisfy
\(\mathfrak a_\rho(t)=8\rho^2t^2+O_\rho(t^3)\),
\(\mathfrak b_\rho(t)=2\rho(\log2)t+O_\rho(t^2)\).
These expansions describe explicit coefficients, not Taylor remainders of any model-dependent quantity.

For each active root \(k\) and every smooth matrix or tensor field \(F\) in RSM7,
\[
\boxed{\quad
E_{P_t}[\|\widehat d_k\|^2\|F\|^2]
\le \mathfrak a_\rho(t)E_{P_t}\|\nabla F\|^2
 +\mathfrak b_\rho(t)E_{P_t}\|F\|^2 .
\quad}
\tag{RSM10}
\]
To prove it, use \(\|\widehat d_k\|^2\le\rho Y_k\), RSM8 and RSM7, and choose \(p=[2\delta_\rho(t)]^{-1}\). This choice is inside the strict RNI interval, since \(p\delta_\rho(t)=1/2\). The logarithm of its inverse-moment bound is \((\log2)/(2\rho)\). Therefore the gradient coefficient is \(2\rho\kappa_t/p=\mathfrak a_\rho(t)\), and the scalar coefficient is \(\rho(\log2)/(2\rho p)=\mathfrak b_\rho(t)\). The expectation always remains \(P_t\).

More generally a choice \(p=\alpha/\delta_\rho(t)\), \(0<\alpha<1\), gives coefficients \(2\rho\kappa_t\delta_\rho/\alpha\) and \(-\delta_\rho\log(1-\alpha)/(2\alpha)\). RSM9 fixes \(\alpha=1/2\) to avoid later optimization. At \(t=0\), \(\widehat d_k(0)=0\) and the inequality is the zero identity; no infinite value of \(p\) is used there. The endpoint \(t\rho=1\) is excluded. As \(\rho\downarrow0\) at fixed \(t\), the displayed coefficients tend to zero, without introducing a normalized active \(\rho=0\) model.

Multiplying RSM10 by any fixed nonnegative root weights and summing is legitimate without requiring those weights to sum to one. In particular define
\[
\mathcal S_E(t)=\sum_k\beta_kE[\|\widehat d_k\|^2\|E_k\|^2],
\quad \mathcal D_E(t)=\sum_k\beta_kE\|\nabla E_k\|^2,
\quad \mathcal L_E(t)=\sum_k\beta_kE\|E_k\|^2 .
\]
Then the new actual varying-mark bound is
\[
\boxed{\quad
\mathcal S_E(t)\le\mathfrak a_\rho(t)\mathcal D_E(t)
                    +\mathfrak b_\rho(t)\mathcal L_E(t).
\quad}
\tag{RSM11}
\]
It is not scalar RP8 multiplied by \(B_C\), and it does not give a pointwise bound in the output.

## 4. An original cumulative estimate for the root-score curl block

Write \(\widetilde B_k=E_{\pi_{k,z}}B_C-\bar B_k^0\), so \(E_k=a_k\widetilde B_k\). Isolate precisely the part of GCL19 carrying the root-averaged score:
\[
(\mathcal W_k)_{ij\ell}
 =(\widetilde B_k)_{ij}(\widehat d_k)_\ell
  -(\widetilde B_k)_{i\ell}(\widehat d_k)_j,\qquad
\mathcal W_{\rm act}(t)=2\sum_k\beta_kE[a_k^2\|\mathcal W_k\|^2]\ge0 .
\tag{RSM12}
\]
Symmetry of \(\widetilde B_k\) gives exactly
\(\|\mathcal W_k\|^2=2\|\widetilde B_k\|^2\|\widehat d_k\|^2
-2\|\widetilde B_k\widehat d_k\|^2\).
Thus \(\mathcal W_{\rm act}\le4\mathcal S_E\). No PSD or posterior-component association is used.

This block has the exact original Gram form
\[
\mathcal W_{\rm act}
=2E_{\Pi_0}E_{P_t}
 \left[R_C^2R_D^2\frac{\|\mathcal W_k(O_t)\|^2}{g(C,D)}\right].
\tag{RSM13}
\]
The numerator here depends on the original normalized component sums at the same output, not on a new sampled pair. Expanding \(a_k^2\) proves the identity. The original single \(g\) cancels its displayed inverse inside the finite sum; the common \(P^{-3}\) is exactly RSM4.

Introduce only existing likelihood quantities
\[
\begin{gathered}
\mathcal M_1(t)=E_{\Pi_0}E_{P_t}[R_C^2R_D^2(M_C+M_D)],\\
\mathcal E_{\rm sc}(t)=E_{\Pi_0}E_{P_t}[R_C^2R_D^2(\|d_C\|^2+\|d_D\|^2)],\quad
\mathcal G(t)=\sum_k\beta_kE\|\nabla U_k\|^2 .
\end{gathered}
\tag{RSM14}
\]
GL7/11, equivalently the old balance restated as GDB15, give
\(\mathcal L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G\).
All three displayed quantities are nonnegative; \(\mathcal G\)'s sign is after the original Gram sum. It is not a fixed-pair sign.

Put \(\mathcal D_0=\sum_k\beta_kE\|\nabla V_k\|^2\). Since \(\nabla a_k=-2a_k\widehat d_k\), \(\sum_k\beta_k\|\bar B_k^0\|^2=1\), and RSM5 holds,
\[
\mathcal D_0(t)\le2\delta_\rho(t),\qquad
\mathcal D_E(t)\le2\mathcal G(t)+4\delta_\rho(t),\qquad
\mathcal L_E(t)\le\mathcal L(t)+\mathcal L_0(t).
\tag{RSM15}
\]
The last inequality drops \(-2\sum\beta E\langle U_k,V_k\rangle\le0\), using only entrywise nonnegativity of \(U_k,V_k\). These are elementary consequences of the old constant-score and Gram balance, not a positive-time moment theorem for \(\Pi_0\).

Integrate RSM11–12 using RSM15 and \(\mathcal G\le\mathcal L'+\mathcal M_1\). Since \(\mathfrak a_\rho(0)=0\), integration by parts yields, for every \(0\le T<1/\rho\),
\[
\begin{split}
\int_0^T\mathcal W_{\rm act}(t)\,dt\le{}&
8\mathfrak a_\rho(T)\mathcal L(T)
-8\int_0^T\mathfrak a_\rho'(t)\mathcal L(t)\,dt
+8\int_0^T\mathfrak a_\rho(t)\mathcal M_1(t)\,dt\\
&+16\int_0^T\mathfrak a_\rho(t)\delta_\rho(t)\,dt
+4\int_0^T\mathfrak b_\rho(t)\mathcal L_E(t)\,dt .
\end{split}
\tag{RSM16}
\]
This keeps the helpful derivative term explicitly. Dropping it only after noting \(\mathfrak a_\rho'\ge0\), and using \(\mathcal L_0\le1\le e^{2ct}\mathcal L\), gives
\[
\boxed{\quad
\int_0^T\mathcal W_{\rm act}
\le8\mathfrak a_\rho(T)\mathcal L(T)
 +8\int_0^T\mathfrak a_\rho\mathcal M_1
 +\int_0^T\mathfrak e_\rho(t)\mathcal L(t)\,dt ,
\quad}
\tag{RSM17}
\]
where
\[
\mathfrak e_\rho(t)=
4\mathfrak b_\rho(t)(1+e^{2ct})
+16\mathfrak a_\rho(t)\delta_\rho(t)e^{2ct}.
\tag{RSM18}
\]
No Dirichlet energy remains on this cumulative right side. Its one extra model-dependent input is the displayed **actual first mass**, with coefficient \(O(t^2)\). Its initial bound \(\mathcal M_1(0)\le2c\) is old GM; that does not pay the positive-time integral in RSM17.

All finite-model integrations are justified on compact time intervals by the finite positive partition sums and their derivative exponential-linear envelopes, with Gaussian-mixture tails. The same applies to \(E_k\), despite possibly small but fixed positive \(f_k\). These finite envelopes are not used as uniform constants. The bounds themselves have no graph size, number of observed sites, \(\sum q_i\), inverse root weight or static cut fee.

## 5. Complete placement inside the nonlinear remainder

Keep GCL18–20's exact covariances \(K_k=\operatorname{Cov}_{\pi}(B_C,\omega_C)\), \(K_k^0=\operatorname{Cov}_{Q_k}(B_C,M_C)\), and \(K_{k,\ell}=\operatorname{Cov}_{\pi}(B_C,(d_C)_\ell)\). The already paid fixed coefficient is exactly
\(\Gamma_{k,ij;\ell m}=\operatorname{Cov}_{Q_k}(B_C(i,j),B_C(\ell,m))\) and
\(\Xi_{k,ij\ell m}=\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm}\);
\((\Xi_kz)_{ij\ell}=\sum_m\Xi_{k,ij\ell m}z_m\).
Let
\[
(\mathcal H_k)_{ij\ell}
=(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell}-(\Xi_kz)_{ij\ell},
\qquad N_k=\mathcal W_k+\mathcal H_k .
\tag{RSM19}
\]
The fixed \(\Xi\) and its actual linear contribution are those already paid in GCL. Define the retained signed expression
\[
\widehat{\mathcal R}_{\rm cov}(t)
=2\sum_k\beta_kE a_k^2
 \left[4\|\mathcal H_k\|^2-\gamma_k\|\widetilde B_k\|^2
       -\langle\widetilde B_k,K_k-K_k^0\rangle\right].
\tag{RSM20}
\]
All labels and both signed terms remain unchanged. The ordinary pointwise square inequality \(2\|\mathcal W+\mathcal H\|^2\le4\|\mathcal W\|^2+4\|\mathcal H\|^2\) gives
\[
\mathcal R_{N,1}(t)
\le\widehat{\mathcal R}_{\rm cov}(t)+4\mathcal W_{\rm act}(t).
\tag{RSM21}
\]
This specifies the full cross-term cost. There is no claim of a sign for the retained covariance or of a bound for \(\mathcal H_k\).

For clarity, set the old nonnegative coefficient
\[
\begin{gathered}
\eta_t=\frac{\rho^2}{1-4t\rho},\quad
b_{0,\rho}=2e^{2ct}\delta_\rho,\quad
d_\rho=8t\eta_t(e^{ct}+e^{2ct}),\\
b_\rho=2e^{ct}+2ce^{2ct},\quad
b_{\Xi,1,\rho}=144t(1+t\rho)e^{2ct},\qquad
e_\rho^{\rm old}=b_{0,\rho}+d_\rho+4t\eta_t+b_\rho+b_{\Xi,1,\rho}.
\end{gathered}
\]
Combining the already closed VMA17, ZMC16 and GCL24 with RSM17/21 proves
\[
\boxed{\begin{split}
\left(\tfrac12-32\mathfrak a_\rho(T)\right)\mathcal L(T)
\le{}&1+\int_0^T
 [\widehat{\mathcal R}_{\rm cov}(t)+32\mathfrak a_\rho(t)\mathcal M_1(t)]\,dt\\
&+\int_0^T[e_\rho^{\rm old}(t)+4\mathfrak e_\rho(t)]\mathcal L(t)\,dt .
\end{split}}
\tag{RSM22}
\]
This holds on the original swapped-score interval \(T\rho<1/4\), where all the coefficients are defined. It is an unconditional finite reduction with an explicitly retained unestimated integral.

There is a common absorbable terminal interval. Since \(e^x\le(1-x)^{-1}\) for \(0\le x<1\), if \(\rho\le1\) and \(0\le T\le1/64\),
\[
32\mathfrak a_\rho(T)
\le\frac{256T^2}{(1-T)(1-2T)}
\le\frac{128}{1953}<\frac18 .
\tag{RSM23}
\]
Thus the left coefficient in RSM22 is at least \(3/8\) on this interval. If, additionally, a common \(b\ge0\) bounded the still unestimated integral in RSM22 by \(\int_0^T b(t)\mathcal L(t)\,dt\) for every terminal \(T\) in a fixed interval, Gronwall would give \(\mathcal L(T)\le(8/3)\exp\{(8/3)\int_0^T[b+e_\rho^{\rm old}+4\mathfrak e_\rho]\}\). That additional premise is **not proved here**.

## 6. Sources, bounded deduplication and remaining scope

The actual law, current representation, full \(T_0\), one-\(g\) Gram measure and likelihood balance are old RP/GL/MC facts. RNI supplies the inverse-\(a\), logarithmic-score and constant-mark estimates. VMA and ZMC supply their exact signed reductions; GCL supplies \(\Xi\)'s original actual payment and the nonlinear interface. Their constants and authorship are retained. The auxiliary entropy inequality and strong-convexity log-Sobolev principle are classical; the new claim is their precise RNI-to-actual varying-mark application RSM10–11 and the cumulative absorption RSM16–23.

The primary covariance input is Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3). I directly checked its statement and neighboring signed-field limitations, in addition to the already read RNI/GL sources. No full new audit of that paper or of a higher-cumulant theorem is claimed. The log-Sobolev curvature principle is credited to Bakry–Émery, [Diffusions hypercontractives, Séminaire de probabilités XIX (1985), 177–206](https://numdam.org/item/SPS_1985__19__177_0/), particularly the diffusion curvature formula and sufficient criterion. I read the retrieved primary text around Proposition 3 and Corollary 2, not the full paper; some formula extraction was incomplete. The specialized constant and semigroup argument needed here are proved explicitly in section 2, rather than asserted from that extraction.

During this stage I reread GCL all 285 LF and GDB all 220 LF; RNI 75–310, GL 32–170, VMA 22–265 and ZMC 75–195 were read for the operative interfaces. These ranges supplement, but do not overwrite, my own earlier full author readings and complete review receptions of RNI/VMA/ZMC/GCL. The final GCL review 300 LF and delivery 118 LF were personally read in full before my separate frozen 102 LF author reception. Existing source reviews are reused at exact identities and are not newly awarded tickets.

The earlier frozen post-GCL public intake contains my complete reading of the GDB/CNH/CSH main and respective final review/actual-adoption records at cut 28280b91bdce6d282b2d81214307b5d7e2604637. GDB14–17 retains an actual positive-time first/second mass input; its inequality is not reversed to close that input. The present proof uses the old GL balance restated as GDB15, not GDB14 as a new bound on \(\mathcal L\).

A last public check used fixed main 059e033ed4edc88ef60543e76cf798532231ace4. The compare was ahead by eight commits but returned only 300 file paths, so it was not treated as a complete changed-file inventory. I read 1–90 LF of the 3.3.5 and 3.3.1 README files, then personally read the newly published SAT main all 408 LF, complete review all 314 LF and actual author acceptance all 113 LF. Its zero-background single-clock, full-original-tensor bound is \(1+48\rho^2t^2\), while its biased-background step retains a positive fifth-cumulant square. It is not a synchronous-clock or RSM10 theorem and is not a mathematical premise here. SAT's MM/root author contributions and RCO's one complete review remain its own. SAT source/freeze/evidence bodies were not newly fully read; batch57 source was used only for locators.

The bounded text check also covered the named AC/MC/GL/FCM/RNI/VMA/CPH old entropy, score and semigroup locations. The source-split branch supplied only an old-reading-scope notice that it had no exact matching multiplier locator in its previously read RNI/VMA/CPH; it supplied no formula, proof step or repair. No whole-library priority claim follows. CPH's input-output entropy transport and AC's pair-output Langevin covariance estimate are different old results; neither is renamed as RSM10.

All new mathematics was derived analytically. No mathematical program, symbolic or numerical evaluation, model search, enumeration or simulation ran. Tools served read-only source retrieval, text creation and administrative JSON/byte/hash work. No other author's forming candidate or unreceived review was opened. Only new scratch objects are written; all old freezes, peer/repo/remote files and AGENTS2 are untouched, and the AGENTS2 body was not read.

RSM17 pays the isolated root-score block only with its displayed original first-mass term and terminal absorption cost. RSM22 still requires the complete retained covariance expression and that positive-time first-mass contribution. Initial moments, GCL's fixed-model \(O(t^2)\), and the endpoint value \(E_k(0)=0\) do not provide this missing uniform cumulative bound. No general \(\mathcal L\) bound, moving-tensor comparison, original infinite \(\Pi_0\), new limiting passage, positive original Gaussian-pool amplitude or original three-dimensional all-real-scale/all-real-Schwartz non-Gaussian conformal limit is proved. Those tasks remain **OPEN**.
