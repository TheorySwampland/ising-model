# Actual attachment cost and whole-pool colored-variance bounds

Ising 3.3.3. ACW-v1 author candidate, 2026-10-12 UTC. Sole new-proof author: `/root/main_frontier_audit`. This author previously completed the separate nonauthor WPV review; that frozen review is unchanged and supplies no ACW review vote. Parent root assigned the research question and later reported a bounded overlap check, without supplying a new ACW proof or repair. The contribution/source ledger records the actual contact history. A complete independent review of this new manuscript is still required. The original problem remains **OPEN**.

WPV controls the complete original pool coefficient when the completion density is bounded. ICT controls the true, potentially unbounded attachment density in terms of its actual allocation cost. OPRM now supplies the higher original-P root moments that were explicitly conditional in RGT. The result here connects these particular contracts: it extends the whole-pool colored-variance upper bound to a finite Lq density, and then pays that norm and the pool norm on one specified original scale family. It is not the earlier large-pool response tail or the V²-normalized raw-current certificate bound.

The new conclusion is a quantitative necessary cost for a positive normalized whole-pool coefficient when the original Binder deficit and colored-FK variance both collapse. Neither collapse, positive coefficient, nor positive selected mass is established here. The generic Hölder and exponential-cutoff methods, WPV's four-sign reduction, and the source moment/cost theorems retain their existing credit.

## 1. The original law and the exact coefficient

First take a finite connected loopless free zero-field Ising graph with homogeneous coupling J>0 and nonzero nonnegative source w. Let
\[
 W=\sum_z w_z,\quad M_w=\sum_z w_z\sigma_z,\quad
 V=\langle M_w^2\rangle>0,\quad
 \pi(a,b)=w_aw_bG(a,b)/V,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{ACW1}
\]
For this finite algebra let λ>0 be any fixed comparison unit. The critical application below restores the prescribed λ_R rather than imposing a homogeneous convolution bound on an arbitrary finite graph.

P samples two independent ordered pairs (a,b) and (x,y), each with the complete prior π. Given the first pair, sample independent integer currents with sources (a△b,∅). Keep every repeated physical mark and every positive even count. Run the original nominal NS trajectory with its fixed order, stipulated proper stop and actual ordinary completion. Let β be the actual completed integer record, E=A∪V(F_β) its original pool, and W_E its w-mass. The prospective target-separating answer is still excluded from the proper history; the ordinary completion and both actual future currents are unchanged. At a proper prefix exposing integer arrays z_F¹,z_F², the two true residual sources are (a△b)△∂z_F¹ and ∂z_F², as in WPV4's SSG factorization. At the ordinary terminal record both are empty. This does not assert that simultaneous emptiness can occur only there; the second source is not artificially set to zero at a proper prefix.

Append the same CFK/SSG physical kernel K_G(N), N=n₁+n₂: fair colors q on complete positive-N components; the original augmentation coins 1−exp(−2J) on equal-q edges; then fair independent first-spin signs on the complete augmented components. The second spin is q times the first. Write P̄ for this probability extension and E_N for the complete physical-kernel expectation with every pre-color argument fixed. This is the original full-graph kernel, not a fresh kernel on G∖F_β.

A nonnegative density j is measurable before this physical kernel is sampled. It can depend on both pairs, the full original counts and the actual completion. Set
\[
 H=W_E/\lambda,\qquad m=E_Pj,\qquad
 \mathcal J=E_P\!\left[
 \frac{j E_N[M_1M_2M_{E,1}M_{E,2}]}{\lambda VW_E}\right],
 \quad M_i=M_w(\sigma^i),\quad M_{E,i}=M_{w1_E}(\sigma^i).
 \tag{ACW2}
\]
The zero-pool quotient is defined to be zero. On the supported Gaussian experiment E contains the positive-weight generating mark, so W_E>0 almost surely. We will assume a finite Lq norm, which implies m<∞. At fixed source, the absolute physical quotient is at most W³/(λV), so signed integration against j is well defined. No independence of j from the kernel output is asserted.

Fix the whole pre-color data together with q and the augmentation Ω. For complete augmented components C, put a_C=W_C and b_C=W_(C∩E). Thus 0≤b_C≤a_C and Σb_C=W_E. Define
\[
 \rho=\frac{\sum_Ca_C^2}{V},\qquad
 d=\frac{\sum_Cq_Ca_C^2}{V},\qquad
 T_4=\frac{\sum_Ca_C^4}{V^2},\qquad
 a_\star=\sup_C\frac{a_C^2}{V}.
 \tag{ACW3}
\]
These are augmented physical components, not raw-current components. Isolates are included. No conditional independence of the q_C's given Ω is used.

Let B be CFK's base colored-FK probability. Its two physical spin replicas are independent original Ising replicas. WPV12–16, including their complete critical passage, give
\[
 \overline P_{q,\Omega}=\rho B_{q,\Omega},\qquad E_B\rho=1,
 \qquad E_B\rho^k\le k!\quad(k=1,2,\ldots),
 \qquad |d|\le\rho,\quad a_\star^2\le T_4\le\rho^2,
 \tag{ACW4}
\]
\[
 \upsilon=\operatorname{Var}_B\rho,\qquad
 s=E_Bd^2=\upsilon+\delta\in[0,1],\qquad
 t=E_BT_4=\tfrac32\upsilon+\delta,\qquad s\le t\le\tfrac32s.
 \tag{ACW5}
\]
The density in ACW4 is only for the stated hidden-mark output marginal. It is not a density of the complete integer-current space. The independent target prior can be summed out in this unselected marginal; it cannot be discarded inside jH. The factorial estimate is the full-field conditional Jensen/Wick calculation for B in BFV/WPV, rather than a smaller-field estimate transported to a larger field. The base FK parameter 1−exp(−4J) and the original augmentation parameter 1−exp(−2J) remain distinct.

Let F be the conditional average of M₁M₂M_(E,1)M_(E,2) over the first-spin component signs, with all the pre-color data and q,Ω fixed. WPV7–9's exact four-sign calculation gives
\[
 \begin{split}
 F&=\Big(\sum_Cq_Ca_C^2\Big)\Big(\sum_Cq_Cb_C^2\Big)
       +4\sum_{C<D,\ q_C=q_D}a_Cb_Ca_Db_D,\\
 |F|&\le VW_E^2(|d|+2a_\star),\qquad
 |\mathcal J|\le E_{\overline P}[jH(|d|+2a_\star)].
 \end{split}
 \tag{ACW6}
\]
For the second term use Σa_Cb_C≤√(Va_*)W_E; for the first use |Σq_Cb_C²|≤W_E². This preserves the possibly negative conditional first term. The derivation requires j≥0 and pre-color measurability, not a pointwise bound on j. Equivalently apply the old calculation to j∧n and pass to j using the fixed-source integrable majorant W³j/(λV). This extends this step to the density class used here; it does not resample or truncate the original experiment.

## 2. A finite Lq whole-pool bound with explicit constants

Fix finite exponents and actual norms
\[
 1<q\le2,\qquad q'=q/(q-1),\qquad r>q',\qquad
 p=\left(1-\frac1q-\frac1r\right)^{-1}>2,\qquad
 B_q=\|j\|_{L^q(P)}<\infty,\quad K_r=\|H\|_{L^r(P)}<\infty.
 \tag{ACW7}
\]
Define the following deterministic constants and function; log is the natural logarithm:
\[
 n_p=\lceil p+1\rceil,\quad A_p=2+2^{n_p+1}n_p!,\quad
 \Gamma_p=1+2(3/2)^{1/p},\quad \Psi_p(0)=0,
 \quad
 \Psi_p(s)=\left\{s\left[1+\{2\log(A_p/s)\}^{p-1}\right]\right\}^{1/p}
       \quad(0<s\le1).
 \tag{ACW8}
\]
Then the general whole-pool theorem is
\[
 \boxed{\quad |\mathcal J|\le\Gamma_p B_qK_r\Psi_p(s).
 \quad}
 \tag{ACW9}
\]
Every norm is under the same unselected original P. In particular, this is not a bound involving a product of separately reweighted source or history expectations. At each fixed finite graph the norms are the actual norms. The statement does not make them uniform in a family.

**Proof.** From the factorial budget, nonnegative termwise summation gives
\[
 E_Be^{\rho/2}\le2,\qquad
 E_B[\rho^{n_p}e^{\rho/2}]
 \le\sum_{k\ge0}\frac{(n_p+k)!}{k!2^k}=2^{n_p+1}n_p!,
 \qquad E_B[\rho^{p+1}e^{\rho/2}]\le A_p.
 \tag{ACW10}
\]
The series identity is the ordinary binomial power series (1−z)^(-n_p−1) at z=1/2. The final inequality uses ρ^(p+1)≤1+ρ^n_p, splitting ρ≤1 and ρ≥1. No noninteger factorial estimate is needed.

For any L≥1, use precisely the marginal in ACW4. On ρ≤L, ρ|d|^p≤L^(p−1)d² and ρa_*^p≤L^(p−1)T₄. On the complement both are at most ρ^(p+1). Therefore
\[
 \begin{split}
 E_{\overline P}|d|^p&=E_B[\rho|d|^p]
               \le sL^{p-1}+A_pe^{-L/2},\\
 E_{\overline P}a_\star^p&=E_B[\rho a_\star^p]
               \le tL^{p-1}+A_pe^{-L/2}.
 \end{split}
 \tag{ACW11}
\]
Here the nonnegative power p−2 justifies the two low-ρ bounds. The tail estimate follows by multiplying by exp(ρ/2) before using ACW10. The extra ρ in this calculation is the genuine original-source bias and has not been dropped.

Three-factor Hölder under P̄, with exponents q,r,p, now yields
\[
 |\mathcal J|\le B_qK_r
  \left[(sL^{p-1}+A_pe^{-L/2})^{1/p}
       +2(tL^{p-1}+A_pe^{-L/2})^{1/p}\right].
 \tag{ACW12}
\]
Appending the physical probability kernel preserves the two pre-color norms. Only the last factors, now depending on q,Ω alone, use the marginal source-bias identity. No conditional independence of j,H,d or a_* is required.

For 0<s≤1 choose L=2log(A_p/s)>1, so A_p exp(−L/2)=s. Using t≤3s/2 gives the respective bounds Ψ_p(s) and (3/2)^(1/p)Ψ_p(s) for the two last norms, proving ACW9. If s=0, then d=0 and T₄=0 B-almost surely by nonnegativity and ACW5; hence a_*=0. Absolute continuity of the q,Ω marginal makes both zero P̄-almost surely, and ACW6 proves J=0 without taking a logarithm or dividing by s. A zero density or zero pool norm likewise gives zero. Finally,
\[
 \Psi_p(s)\le2s^{1/p}[\log(A_p/s)]^{1-1/p}\quad(0<s\le1),
 \qquad \Psi_p(s)\longrightarrow0\quad(s\downarrow0).
 \tag{ACW13}
\]
The bound uses 2log(A_p/s)>1. All exponents and constants are fixed; neither an endpoint r=q′ nor R-dependent uniformity of p is claimed. This is an extension of WPV's already credited source-biased exponential cutoff to the Lp factor needed by an actual Lq density. □

## 3. Paying the pool norm on the original record family

Take the fixed critical free zero-field nearest-neighbor state on Z³. For every real R≥1 retain w_R(z)=exp(−|z|²/(2R²)), its full V_R, and λ_R=Σ_z w_R(z)G(0,z). Let K_a be the complete positive-N component of the original generating mark a, without translating the source. Fix 0<η<3/2 and define exactly
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G(0,z),\quad
 s_j^{\rm rec}=\log_2\Xi(2^j),\quad
 I_\eta=\{j\ge1:s_j^{\rm rec}-\eta j>
                   \max_{0\le i<j}(s_i^{\rm rec}-\eta i)\},\quad
 E_\eta=\bigcup_{j\in I_\eta}[2^j,2^{j+1}).
 \tag{ACW14}
\]
This is GRC's strict-record rule, with its original initial index and half-open real intervals. The symbol s_j^rec is separate from the colored-variance quantity s_R. GRC gives upper logarithmic density at least (3/2−η)/(3−η), and, for η<4/3, lower logarithmic density at least (4/3−η)/(3−η). These are two different quantifiers, not a claim of bounded gaps or an intersection with a prescribed collapse sequence.

On exactly this family, OPRM's new original-P theorem and GRC's original mark theorem give
\[
 C_{\eta,r}^{\rm root}:=\sup_{R\in E_\eta}
 E_P(W_{K_a}/\lambda_R)^r<\infty
       \quad\left(1\le r<p_*(\eta)=2+\frac{2\eta}{3-2\eta}\right),
 \qquad
 C_{\eta,\ell}^{\xi}:=\sup_{R\in E_\eta}E_P\xi_R^\ell<\infty
       \quad\left(1<\ell<\frac3{3-\eta}\right),
 \quad \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}}.
 \tag{ACW15}
\]
The second pair is inert only for the unselected root norm; the mark-only ξ norm lifts to P because the original conditional current/completion kernel has mass one. The OPRM proof has the original two-source one-path V cancellation. A proper-Q high root moment or a relative-root/IIC law is not substituted here.

Use PPD's exact unselected field H_par=σ(β̄,x,y), with β̄=(a,b,F,η₁,η₂), and p_D=tanh²β_c. The pool E is measurable there. The actual positive queried block T obeys T⊂K_a and p_D W_E≤E_P[W_T|H_par]. For every fixed r≥1, conditional Jensen before selection proves
\[
 p_D^rW_E^r\le E_P[W_T^r\mid\mathscr H_{\rm par}]
                 \le E_P[W_{K_a}^r\mid\mathscr H_{\rm par}],
 \qquad
 K_{r,R}\le\mathcal K_{\eta,r}:=p_D^{-1}(C_{\eta,r}^{\rm root})^{1/r}
                      \quad(R\in E_\eta).
 \tag{ACW16}
\]
This is the same transfer already written in RGT/PRT, now used in ACW9. At fixed R all masses are bounded by W_R. No j is inserted into this conditional expectation, no full integer field is added, and no pointwise W_E≤p_D^(-1)W_K is asserted.

## 4. The actual attachment density: two different cost versions

Use the actual ICT/AD2/AGO finite-cap construction on this original P. Its supported loss and allocation variables retain
\[
 h_k^+=1_{\mathscr I_+}1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\quad
 \mathfrak a_k=m_k\omega_k/\varpi_k,\quad 0\le\mathfrak t_k\le1,
 \qquad\sum_kh_k^+\le1_{\mathcal A}\min\{\xi_R,\Lambda_R\},
 \quad 0<\Lambda_R<\infty.
 \tag{ACW17}
\]
All divided terms use their original supported zero convention before division. The exact heavy completion, one allocation factor m_k, restored hit score t_k, original k<ν and later ordinary future are retained. Let 0≤F_k≤1 be pre-color masks and f_R≥0 deterministic with F_k²≤f_R(z_k). The actual quantities are
\[
 j_F=\sum_{k<\nu}h_k^+\mathfrak a_k\mathfrak t_kF_k,\qquad
 Y_f=\sum_{k<\nu}h_k^+\mathfrak a_k^2\mathfrak t_k f_R(z_k),\qquad
 \kappa_f=E_PY_f<\infty,\quad m_F=E_Pj_F.
 \tag{ACW18}
\]
Thus κ_f is the true attachment allocation cost, not BFV's differently defined fragment variable or a new free constant. The masks may depend on unread original currents and the future ordinary completion; predictability is not imposed to move such a mask to a proper-Q future.

The old finite-horizon weighted Cauchy estimate and nonnegative limit give j_F²≤min(ξ_R,Λ_R)Y_f. Consequently ICT's two distinct norm bounds are
\[
 \|j_F\|_{q_\ell}\le\|\xi_R\|_\ell^{1/2}\sqrt{\kappa_f},
 \quad q_\ell=\frac{2\ell}{\ell+1},\qquad
 \|j_F\|_2\le\sqrt{\Lambda_R\kappa_f}.
 \tag{ACW19}
\]
For the first use Hölder on ξ_R^(q_ℓ/2)Y_f^(q_ℓ/2) with exponents ℓ+1 and (ℓ+1)/ℓ, then take the q_ℓ-th root. The second uses the actual finite cap. Neither changes the selected density or removes its real cost; no infinite-cap process or cap-limit interchange is constructed.

**Version without an explicit cap factor.** Fix
\[
 \eta_c=\frac{9-3\sqrt5}{2}<\eta<\frac32,\qquad
 \frac{3-\eta}{\eta}<\ell<\frac3{3-\eta},\qquad
 \frac{2\ell}{\ell-1}<r<p_*(\eta),\qquad
 p=\left(\frac{\ell-1}{2\ell}-\frac1r\right)^{-1}.
 \tag{ACW20}
\]
The ℓ interval is nonempty exactly because (3−η)²<3η. Its lower endpoint is precisely the condition q_ℓ′<p_*(η); the r interval is strict. Combining the first ACW19 with ACW9 and ACW16 gives, on every real R∈E_η,
\[
 \boxed{\quad
 |\mathcal J_R(j_F)|\le
 \Gamma_p\mathcal K_{\eta,r}
       (C_{\eta,\ell}^{\xi})^{1/(2\ell)}
       \sqrt{\kappa_f(R)}\,\Psi_p(s_R).
 \quad}
 \tag{ACW21}
\]
The displayed coefficient has no explicit Λ_R factor. The density is still the original admitted finite-cap density, and its κ_f may depend on that cap. This is not a cap-free existence theorem.

**Version retaining the cap.** For any fixed 0<η<3/2 and any fixed 2<r<p_*(η), put p₂=2r/(r−2)>2. The second ACW19, ACW9 with q=2, and ACW16 give
\[
 \boxed{\quad
 |\mathcal J_R(j_F)|\le
 \Gamma_{p_2}\mathcal K_{\eta,r}
      \sqrt{\Lambda_R\kappa_f(R)}\,\Psi_{p_2}(s_R)
             \quad(R\in E_\eta).
 \quad}
 \tag{ACW22}
\]
This version needs no ξ moment beyond the original cap contract and needs only r>2, rather than r>q_ℓ′. Its cost is genuinely different. With fixed cap it gives a stronger small-s power in the example below; a growing cap must remain in the estimate. Neither version uniformly dominates the other for arbitrary cap/variance/cost families.

## 5. A completely fixed family and quantitative necessary costs

Choose η=13/10, ℓ=3/2 and r=8. GRC/OPRM/PRT give, on the same exact E_(13/10), lower logarithmic density at least 1/51 and upper logarithmic density at least 2/17. The original root ceiling is 17/2>8 and the likelihood ceiling is 30/17>3/2. OPRM's single odd order n=93 has α₉₃=1183/197>6, so the eighth moment is paid by a fixed finite order, not an endpoint limit. Here
\[
 q_\ell=6/5,\quad q_\ell'=6,\quad p=24,\quad p_2=8/3,
 \quad
 |\mathcal J_R|\le\sqrt{\kappa_f(R)}
 \min\{C_0\Psi_{24}(s_R),\ C_1\sqrt{\Lambda_R}\Psi_{8/3}(s_R)\},
 \tag{ACW23}
\]
where \(C_0=\Gamma_{24}\mathcal K_{13/10,8}(C_{13/10,3/2}^{\xi})^{1/3}\) and \(C_1=\Gamma_{8/3}\mathcal K_{13/10,8}\) are the explicit fixed coefficients from ACW21–22. For 0<s_R≤1, ACW13 also gives
\[
 \begin{split}
 |\mathcal J_R|&\le2C_0\sqrt{\kappa_f(R)}\,
           s_R^{1/24}[\log(A_{24}/s_R)]^{23/24},\\
 |\mathcal J_R|&\le2C_1\sqrt{\Lambda_R\kappa_f(R)}\,
           s_R^{3/8}[\log(A_{8/3}/s_R)]^{5/8}.
 \end{split}
 \tag{ACW24}
\]
For each actual m_F(R)>0 let j_R^obs=|J_R|/m_F(R). If also s_R>0, the exact necessary cost is
\[
 \boxed{\quad
 \frac{\kappa_f(R)}{m_F(R)^2}\ge (j_R^{\rm obs})^2
 \max\left\{
   \frac1{C_0^2\Psi_{24}(s_R)^2},\quad
   \frac1{\Lambda_R C_1^2\Psi_{8/3}(s_R)^2}
 \right\}.
 \quad}
 \tag{ACW25}
\]
In particular, on a specified unbounded subfamily of E_(13/10), assume s_R→0 and liminf j_R^obs>0. Then κ_f/m_F²→∞. If the actual masses also stay uniformly positive, κ_f itself must diverge. With that fixed positive coefficient floor, the explicit first small-s lower cost has order s_R^(-1/12)[log(A₂₄/s_R)]^(-23/12). The cap-retaining lower cost has order Λ_R^(-1)s_R^(-3/4)[log(A_(8/3)/s_R)]^(-5/4). These are necessary estimates from the displayed upper bounds, not claims of optimality or of existence of a positive response. Mere pointwise positivity with a coefficient that tends to zero does not imply cost divergence.

The same upper bounds give two sufficient vanishing conditions. On any specified family contained in this same record family, either of the following cost balances forces the unnormalized whole coefficient to zero:
\[
 \kappa_f(R)\Psi_{24}(s_R)^2\longrightarrow0,
 \qquad\text{or}\qquad
 \Lambda_R\kappa_f(R)\Psi_{8/3}(s_R)^2\longrightarrow0.
 \tag{ACW26}
\]
For the normalized conclusion insert m_F(R)^(-2) in the corresponding balance. A bounded cost plus s_R→0 pays the first balance; the second retains the actual cap. A claimed upper bound such as κ_f≤Cλ_R would still require its displayed joint balance with s_R, and does not by itself establish decay. We do not replace log(A/s_R) by log R without an additional legitimate whole-function estimate.

If m_F=0, the nonnegative density is zero P-almost surely, all unnormalized responses vanish and no normalized selected law is defined. If κ_f=0, ACW19 gives the same conclusion. If s_R=0, ACW9 already gives J_R=0. Thus no division by these zero quantities is used to assert a positive response.

## 6. Physical meaning, limits and unfilled obligations

For the unchanged unit-noise pool statistics of WPV31–32, at fixed finite intensity α_R≥0,
\[
 O_z^i=\sqrt{\alpha_Rw_R(z)/\lambda_R}\,\sigma_z^i+\zeta_z^i,
 \quad S_i=\sum_{z\in E}\sqrt{w_R(z)/W_E}\,O_z^i,
 \quad U=M_1M_2/V_R,
 \qquad \int U S_1S_2\,d\mathfrak F_R=\alpha_R\mathcal J_R.
 \tag{ACW27}
\]
Here F_R is j_F P̄ with the original independent standard Gaussian noises appended. At fixed source the signals and U are bounded and m_F<∞, so the identity also holds for the unbounded density. The coefficients have norm one; there is no change of the spatial profile, intensity or observer field. A varying intensity keeps its explicit α_R factor.

ACW controls this one entire legal pool coefficient, including its contributions outside the generating augmented component. It supplies neither an upper bound on the optimal nonlinear Gaussian prediction energy nor on the selected bulk second moment. The Rayleigh relation gives a lower certificate for that energy; reversing it would be invalid. The coefficient's upper bound also supplies no positive selected mass, no positive coefficient, no variance collapse, no unconditional variance floor, and no natural-versus-fresh information surplus.

For the critical application the actual finite-source integer laws and their complete raw components, and the separate complete base-FK component passage, are the already proved CFK/SSG/WPV contracts. Nonlocal connections are not passed from cylinder total variation alone. These fixed-source constructions precede restoration of both complete Gaussian priors and all countable component sums at each fixed real R. OPRM uses its own fixed-mark finite-path witness upper passage for its root moments; it does not replace the physical kernel passage.

After that original critical P and its full sources exist, the actual ordinary record, pool and admitted finite-cap density are defined on them. ACW6 and ACW10–12 apply directly to this actual law. The auxiliary truncation j∧n is only an integrability argument with a fixed-source multiple of j as majorant, not convergence of numerical caps or of a moving stopped experiment. Conditional padding is used before selection on exactly H_par. Only then are fixed exponents chosen and R varied within the stated E_η. No all-real uniform root moment outside this family, arbitrary collapse-family intersection, varying-exponent endpoint, growing-hole theorem, complete-current total variation or infinite-cap construction is added.

The fixed full real-mesh non-Gaussian scaling field, pure-power normalization, every Schwartz mixed moment, uniqueness, OS/clustering and full Möbius/special-conformal covariance remain unproved. The current result is the stated actual-cost necessary condition and sufficient vanishing balance for one original response coefficient.

## 7. Sources and bounded novelty claim

- **WPV** supplies the original experiment, exact four-sign whole-pool reduction, source-biased output marginal, factorial full-field budget and the identities s=υ+δ and t=3υ/2+δ. Main: `whole-pool-response-and-colored-fk-variance.md`, blob `70955b7d265d7c08499f22e7b78818a1eb3715eb`; this author's complete unchanged WPV review is separately frozen with SHA256 `8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d`. The complete main was reread for this new result. BFV/CFK/CCS and their actual critical source roles retain their older credit.
- **OPRM**, fixed commit `a76c365c7d09a7741ee649b47d452f832ab7057f`, peer 3.3.4, `original-p-two-source-gaussian-root-moments.md`, blob `41e5d8f7738f737a0c23a4773cadcfdc95efb780`, plus its complete review `4bf516d1d0477d1ba139defb2827d2430815a03d`. It pays the original-P high root moment, retaining GM/CET/GRC ancestry and the one-path V normalization.
- **PRT**, same fixed commit/unit, `original-p-moments-and-actual-attachment-response-tails.md`, blob `1ea542ddd411fecefa076d3d544e643a68766047`, plus complete review `b7cfb1567fffc281b5cb02fdfd3ed5d54fb01404`. Its same-family parameter payment and actual-cost tail remain earlier results; that tail is not the new whole-variance bound.
- **ICT**, same fixed commit/unit, `initial-crossed-pair-tails-and-attachment-transfer.md`, blob `c4555b7a576a1079f672990494362f8356e9bd37`, plus complete review `e0f70980c7480e3a0c559f728544a2ba12da748c`. ICT23–27 retain the true AD2/AGO density, supported loss, heavy completion, allocation and κ_f; ICT's raw-certificate transfers are not identified with J.
- **RGT**, same fixed commit/unit, `conditional-root-moments-and-pool-response-gates.md`, blob `0d2c6d6486c281757feb0b32252304320596cfaf`, plus complete review `7c75f81c664cdc19cc357e8f26db5cc37f437d23`. Its root-to-pool Jensen, low-q tail and sine-trial extension are prior work, with the original conditional formation history preserved.
- **GRC**, fixed `76ceb465a295f60f4cd03e9441ae3df6f8499cb2`, own unit, `susceptibility-growth-and-completed-clock-powers.md`, canonical blob `cd2c9334925db68b2392f00d050228f206eabfe0`, plus complete review `9a53fd280d1edff7269235f0dac11628ceff798f`. The main is its reviewed raw body `8446450998210312479edbe531ea356ed31ba6d4` with the exact two-line publication prefix. Its SG/SD/SUI/ADC source roles and distinct density quantifiers remain unchanged.
- **PPD**, `genuine-padding-pool-mass-and-response-certificate-decay.md`, blob `f069e36cfbbaf904231124a866d3ae08c5040d72`, plus complete review `0d4d16e7fcabab57932625498c85beaf38eef733`. This author reuses the exact previously complete personal reading and reread the original field/padding proof; SP's actual count law is not replaced by selected resampling.

All ten newly obtained main/review bodies above were personally read in full. Exact fixed requests, returned leaves, byte identities, previous personal read scopes, one recovered source display clipping and current source-use boundaries are in the companion ledger. No ancestor author's or reviewer's reading is inherited as this author's own. AD2/AGO, CET/SUI/SD and other deeper proofs are adopted only through the precisely stated directly read contracts where used; no fresh exhaustive audit of their complete genealogy is claimed.

Within this inspected range, the new step is the Lq whole-response variance estimate with the genuine source-bias factor, followed by the two actual attachment-cost applications. Parent root reported no matching bridge within its own bounded BFV/WPV/EIV/peer334 reading, without supplying EIV formulas; this is not a repository-wide or literature-wide novelty certification. This author has not opened EIV or the unassigned new candidate directories. All peer units remain read-only. No mathematical program, numerical experiment, simulation, enumeration, CAS, formal checker or received helper was executed. New files exist only in this isolated research directory; independent review and any later publication are separate future acts.
