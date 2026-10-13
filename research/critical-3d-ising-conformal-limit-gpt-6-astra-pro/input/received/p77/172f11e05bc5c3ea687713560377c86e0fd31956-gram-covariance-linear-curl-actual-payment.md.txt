# Original Gram covariance and its actual linear-curl contribution

Ising 3.3.9, 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate **GCL-author-v1**, with **0 completed independent reviews** at freeze. Root requested a bounded continuation of the original variable remainder and directed a read-only intake of public PG55; it supplied no formula, derivation or repair for this candidate. No future reviewer was selected or consulted.

This finite result uses an **already proved original initial Gram fee** to bound the full centered four-label covariance tensor left unpaid by ZMC20. It then pays that tensor's linear curl contribution under the **same actual observation output**, for every finite time. The cross term is retained exactly before a stated Young inequality. The nonlinear curl and field-dependent matrix-covariance remainder remain unestimated; the full VMA18/ZMC17 hypothesis and original conformal full-limit problem remain **OPEN**.

## 1. Original finite experiment and existing interfaces

Keep exactly ZMC1–5. The graph \(\Lambda\) is finite and loopless, with finite \(J_e\ge0\), free zero-field spins, full nonnegative source \(X=\sum_xw_x\sigma_x\), \(G_{ij}=E_0\sigma_i\sigma_j\), \(F=Gw\), and fixed finite rates \(q_i\ge0\) satisfying \(q_iF_i\le w_i\). On \(I=\{i:q_i>0\}\), set
\[
s_i=\sqrt{q_i}\sigma_i,\quad A=E_0[ss^{\mathsf T}],\quad
0<\rho=\|A\|_{\rm op}\le1,\quad f_k=\sqrt{q_k}F_k,\quad c=1+\rho .
\tag{GCL1}
\]
The full observed-space spectral bound is retained explicitly. The source-active Schur argument alone is not applied to an unrelated source-free block. Roots below have \(f_k>0\). If no such root exists, the raw source tensors vanish and no normalized conclusion is formed. In particular an active \(\rho=0\) case is impossible.

Use the original complete current law
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2 ,
\tag{GCL2}
\]
where \(Z_H(0)=2^{-|H|}\sum_{\sigma_H}\exp(\sum_{e\subset H}J_e\sigma_e)\), and \(W_{xk}(C)\) sums two factorial current weights \(\prod_eJ_e^{n_e}/n_e!\) on induced \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\) and complete union connected on \(C\). Both marks remain; \(W_{kk}(\{k\})=1\). All positive-even and higher integer currents and all physical source sites are retained.

Let \(\zeta_H(z)=E_{\mu_H}\exp(\sum_{i\in H\cap I}z_is_i)\), \(R_C=\zeta_{\Lambda\setminus C}/\zeta_\Lambda\). Complement variables are extended by zero on deleted coordinates. Set
\[
B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
\quad M_C=\operatorname{tr}B_C=\sum_{i\in C\cap I}q_i,\quad
\bar B_k=E_{Q_k}B_C,\quad g(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\tag{GCL3}
\]
Every \(B_C\) is symmetric and entrywise nonnegative, but it is **not assumed PSD**. All matrix and tensor norms use complete ordered coordinates, including every collision. As \(C,D\) contain active root \(k\), \(g(C,D)\ge q_k^2>0\). The normalizer and probability are
\[
T_0=4\sum_kf_k^2\|\bar B_k\|_{\rm HS}^2>0,\qquad
d\Pi_0(k,C,D)=\frac{4f_k^2g(C,D)}{T_0}\,dQ_k(C)dQ_k(D).
\tag{GCL4}
\]
There is one \(g\), and the \(Q_k\) mean is taken before squaring. The two currents defining each component, the two components, and the all-root sum are unchanged.

The actual experiment is \(O_t=ts+B_t^{\rm raw}\), with the original zero-field spin sample and independent raw Brownian noise. For \(t>0\),
\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
q_\Sigma=\sum_{i\in I}q_i,\qquad
E_{P_t}[O_tO_t^{\mathsf T}]=tI+t^2A.
\tag{GCL5}
\]
At \(t=0\), the law is \(\delta_0\). The covariance identity follows directly by expanding \(ts+B_t^{\rm raw}\); zero-field spin flip gives \(E_0s=0\). It neither replaces the actual law by a Gaussian nor bounds \(q_\Sigma\).

The already closed ZMC/RNI/VMA inputs are
\[
a_k=E_{Q_k}R_C^2\in(0,1],\quad
U_k=E_{Q_k}R_C^2B_C,\quad
\mathcal L(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}\|U_k\|^2
             \ge e^{-2ct}.
\tag{GCL6}
\]
These statements hold at all finite times. The lower bound is the original **Gram-averaged** GL/GM estimate, not a pointwise pair sign or a forest upper bound.

## 2. The precise old initial fee used

The mathematical premise used here is the previously published 3.3.5 E8-45, after its separate AM59 premise adoption:
\[
E_{\Pi_0}\frac{\langle D_C^{(6)},D_D^{(6)}\rangle}{g}
 +60E_{\Pi_0}\langle D_C^{(4)},D_D^{(4)}\rangle
 +240E_{\Pi_0}g^2\le136^2 .
\tag{GCL7}
\]
Here \(D_C^{(4)}=\kappa_{4,C^c,0}-\kappa_{4,\Lambda,0}\) and \(D_C^{(6)}=\kappa_{6,\Lambda,0}-\kappa_{6,C^c,0}\) in the scaled observation coordinates, with zero extension. AM59's finite internal proof gives the repeated-pin deletion signs, so all three integrands in GCL7 are nonnegative. We use the adaptation parameter \(\alpha=1\).

For provenance, the old E8 manuscript and its one complete review are historically conditional on H4Mon/H6Mon. AM59 subsequently supplied those exact finite zero-field premises by its complete-current marked-block induction; its two historical complete reviews and actual author adoption are separate objects. Nothing here rewrites either old review, repairs a printed CJN auxiliary proposition, or transfers an old vote to GCL.

The reader can also see the origin of the normalization directly in E8-20/44: one specified three-pair tensor is \(8f_kE_Q(B_C\otimes_\pi B_C\otimes_\pi B_C)\). Its square divided by \(T_0\) is \(16E_{\Pi_0}g^2\). There are fifteen nonnegative labelled placements; their squares together give \(240E_{\Pi_0}g^2\). This is an original initial-law fee, not a native counting-pair law.

E8 uses the source-active observation block. It applies literally here: for a source-free positive-coupling component, \(B_C\) is zero in its rows and columns for every root component under consideration, and cross-block covariances are zero. Adding those zero tensor coordinates leaves \(g,T_0\) and GCL7 unchanged; its actual observation factor remains in \(P_t\). No unrelated-block spectral cap is inferred.

Since \(\Pi_0\) is a probability, GCL7 and Cauchy–Schwarz give the inherited consequence
\[
E_{\Pi_0}g\le (E_{\Pi_0}g^2)^{1/2}
       \le G_*:=\frac{136}{\sqrt{240}}=\frac{34}{\sqrt{15}}<9 .
\tag{GCL8}
\]
This convenient nonsharp constant is used to avoid a second older sixth-energy interface. **The \(g^2\) fee and its first-moment consequence are not claimed as new results.** PG55's all component-mass moments are also not a premise of GCL7.

## 3. A genuine covariance operator, with the original denominator

Let \(\mathscr H=\mathbb R^{I\times I}\) with its full ordered Hilbert–Schmidt inner product, and write \(b_C=\operatorname{vec}B_C\). For each root define operators on \(\mathscr H\)
\[
S_k=E_{Q_k}(b_C\otimes b_C),\qquad
\Gamma_k=S_k-\bar b_k\otimes\bar b_k
        =\operatorname{Cov}_{Q_k}(b_C).
\tag{GCL9}
\]
Here \((b\otimes b)v=\langle b,v\rangle b\). For every signed \(v\),
\(\langle v,\Gamma_kv\rangle=\operatorname{Var}_{Q_k}\langle v,b_C\rangle\ge0\), and \(S_k-\Gamma_k=\bar b_k\otimes\bar b_k\succeq0\). Thus \(0\preceq\Gamma_k\preceq S_k\). This is a PSD statement about a covariance operator on matrices, not about any individual deletion matrix.

For finite PSD operators \(0\preceq\Gamma\preceq S\),
\[
\|S\|_{\rm HS}^2-\|\Gamma\|_{\rm HS}^2
=\operatorname{Tr}[(S-\Gamma)(S+\Gamma)]\ge0.
\]
The trace of a product of two PSD operators is nonnegative even when they do not commute. Furthermore, complete independent \(Q_k\) sums give
\[
\|S_k\|_{\rm HS}^2
=E_{Q_k\otimes Q_k}\langle b_C,b_D\rangle^2
=E_{Q_k\otimes Q_k}g(C,D)^2 .
\tag{GCL10}
\]
Consequently the **centered full four-label tensor**, in ZMC18's exact convention, obeys
\[
\boxed{\quad
\Psi_\Gamma:=\frac4{T_0}\sum_kf_k^2\|\Gamma_k\|_{\rm HS}^2
\le\frac4{T_0}\sum_kf_k^2E_{Q_k\otimes Q_k}g^2
=E_{\Pi_0}g\le G_*<9 .
\quad}
\tag{GCL11}
\]
The equality in the middle uses one original \(g\) from the measure and one from the integrand. No rootwise normalizer, Jensen change to \(E_Q\|B_C\|^2\), or bound on a source-ratio fee is used. The covariance operator can have signed entries, so its PSD proof is essential rather than an entrywise centering claim.

Define the same ordered row-curl tensor as ZMC20,
\[
\Xi_{k,ij\ell m}=\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm},
\qquad
\chi_\Xi:=\frac8{T_0}\sum_k f_k^2\|\Xi_k\|_{\rm HS}^2 .
\tag{GCL12}
\]
Exchanging the second and third labels is an isometry of the full four-label tensor space, including all physical coincidences. Hence \(\|\Xi_k\|\le2\|\Gamma_k\|\), and
\[
\boxed{\quad 0\le\chi_\Xi\le8\Psi_\Gamma
       \le \frac{272}{\sqrt{15}}<72 .\quad}
\tag{GCL13}
\]
Combined with ZMC19–20, this pays its finite initial coefficient:
\[
0\le\mathcal R_{\Delta K}'(0+)=\chi_\Xi<72,\qquad
0\le\mathcal R_E'(0+)=\chi_\Xi+2\Theta_0<82 .
\tag{GCL14}
\]
These are uniform bounds on the finite-model right derivatives. They are not uniform Taylor remainders and do not imply a common positive-time window for either complete remainder.

## 4. The original actual linear-curl block is paid at every time

Treat \(\Xi_k\) as a map from \(\mathbb R^I\) to the ordered three-label space, and define
\[
\ell_k(z)=\Xi_k z,\qquad
\mathcal B_\Xi(t)=\frac8{T_0}\sum_kf_k^2
 E_{P_t}\big[a_k(O_t)^2\|\ell_k(O_t)\|^2\big]\ge0 .
\tag{GCL15}
\]
The notation \(\ell_k\) is a fixed linear function of the **actual same output**. It is not a new independent Gaussian mark or a separately sampled component. Its exact original Gram form is
\[
\mathcal B_\Xi(t)
=2E_{\Pi_0}E_{P_t}\left[
 R_C(O_t)^2R_D(O_t)^2
 \frac{\|\ell_k(O_t)\|^2}{g(C,D)}
 \right].
\tag{GCL16}
\]
Indeed expansion of \(a_k^2\) uses the same two original \(Q_k\) sums. The only division by \(g\) is canceled inside the original finite sum. In this form the same-output density is exactly
\[
p_tR_C^2R_D^2
=\varphi_t e^{-tq_\Sigma/2}
  \zeta_{\Lambda\setminus C}^2\zeta_{\Lambda\setminus D}^2
  \zeta_\Lambda^{-3}.
\]
The following estimate starts from GCL15/16 and does not substitute another law for this density.

For a deterministic linear map \(\Xi_k\), GCL5 gives
\[
E_{P_t}\|\Xi_kO_t\|^2
=\operatorname{Tr}[\Xi_k^{\mathsf T}\Xi_k(tI+t^2A)]
\le t(1+t\rho)\|\Xi_k\|_{\rm HS}^2 .
\]
Use the pointwise \(a_k^2\le1\) only after retaining its exact expression. With GCL13,
\[
\boxed{\quad
0\le\mathcal B_\Xi(t)
\le\chi_\Xi t(1+t\rho)
\le72t(1+t\rho)
\le72t(1+t\rho)e^{2ct}\mathcal L(t).
\quad}
\tag{GCL17}
\]
This holds for every finite \(t\ge0\), including the zero endpoint. The coefficient on \(\mathcal L\) is common to the finite class and locally integrable. This is an actual positive-time subterm estimate, rather than only a first derivative bound.

## 5. Complete cross term and the precise remaining quantity

Retain ZMC/VMA's exact functions
\[
\begin{gathered}
\pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z),\quad
\widetilde B_k=E_{\pi_{k,z}}B_C-\bar B_k,\quad
\widehat d_k=E_{\pi_{k,z}}d_C,\\
d_C=E_hs-\widetilde E_{C^c,h}s,\quad
\omega_C=M_C-\|d_C\|^2,\quad
\gamma_k=E_{\pi_{k,z}}\omega_C\in[0,1],\\
K_k(z)=\operatorname{Cov}_{\pi_{k,z}}(B_C,\omega_C),\quad
K_k^0=\operatorname{Cov}_{Q_k}(B_C,M_C),\quad
K_{k,\ell}=\operatorname{Cov}_{\pi_{k,z}}(B_C,(d_C)_\ell).
\end{gathered}
\tag{GCL18}
\]
These are algebraic normalizations of original sums, not a new outer observation law. Write
\[
(\mathcal A_k^E)_{ij\ell}
=(\widetilde B_k)_{ij}(\widehat d_k)_\ell
-(\widetilde B_k)_{i\ell}(\widehat d_k)_j
+(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell},
\quad N_k(z)=\mathcal A_k^E(z)-\ell_k(z).
\tag{GCL19}
\]
There is no sign assumption on \(K_k-K_k^0\), \(N_k\), or a covariance under \(\pi\). Let
\[
\begin{split}
\mathcal R_{N,\varepsilon}(t):=\frac8{T_0}\sum_kf_k^2 E_{P_t}a_k^2
\big[(1+\varepsilon)\|N_k\|^2
-\gamma_k\|\widetilde B_k\|^2
-\langle\widetilde B_k,K_k(z)-K_k^0\rangle\big],
\end{split}
\tag{GCL20}
\]
for \(\varepsilon\ge0\), with all arguments evaluated at the same \(O_t\). The exact identity is
\[
\mathcal R_{\Delta K}
=\mathcal B_\Xi+\mathcal R_{N,0}
+\frac{16}{T_0}\sum_kf_k^2
  E_{P_t}[a_k^2\langle\ell_k,N_k\rangle].
\tag{GCL21}
\]
It retains every cross term. For any fixed \(\varepsilon>0\), the ordinary pointwise Young inequality
\(2\langle\ell,N\rangle\le\varepsilon\|N\|^2+\varepsilon^{-1}\|\ell\|^2\) gives
\[
\boxed{\quad
\mathcal R_{\Delta K}(t)
\le\mathcal R_{N,\varepsilon}(t)
 +(1+\varepsilon^{-1})\mathcal B_\Xi(t)
\le\mathcal R_{N,\varepsilon}(t)+b_{\Xi,\varepsilon,\rho}(t)\mathcal L(t),
\quad}
\tag{GCL22}
\]
where one may take
\[
b_{\Xi,\varepsilon,\rho}(t)
=72(1+\varepsilon^{-1})t(1+t\rho)e^{2ct}.
\tag{GCL23}
\]
The sign and coefficient of the damping and the complete covariance contraction in GCL20 are unchanged. The coefficient \(1+\varepsilon\) on the nonlinear square is the explicit cost of absorbing the cross term, not a claim that this remaining square has been paid. With \(\varepsilon=1,\rho\le1\), a common coefficient is \(144t(1+t)e^{4t}\).

For every terminal \(T<\infty\), GCL22 integrates as written. For fixed finite models the normalized component means and covariances in GCL18 are bounded by finite spin/source/rate constants; \(N\) is such a bounded function minus a fixed linear function. All terms therefore have finite actual Gaussian-mixture integrals on compact time intervals. No common bound on those *unestimated* finite constants is used.

Inserting GCL22 into ZMC16 gives the proved cumulative reduction
\[
\int_0^T\mathcal R_E
\le\int_0^T\mathcal R_{N,\varepsilon}
 +\int_0^T(b_\rho+b_{\Xi,\varepsilon,\rho})\mathcal L .
\tag{GCL24}
\]
If a common nonnegative locally integrable \(b_N\) additionally bounded the first integral by \(\int_0^T b_N\mathcal L\) for **every** terminal \(T\) in an interval with \(T\rho<1/4\), the inherited VMA18/ZMC17 conclusion would follow with the coefficient
\(b_N+b_\rho+b_{\Xi,\varepsilon,\rho}+b_{0,\rho}+d_\rho+4t\eta_t\).
That extra condition remains **unproved**. The all-time bound GCL17 does not enlarge the separate swapped-score interval.

For each fixed finite model, ZMC18–20 also show \(\mathcal A_k^E(z)=\Xi_kz+O(|z|^3)\), so \(N_k(z)=O(|z|^3)\). The other two terms in GCL20 start at \(O(|z|^4)\), and a fixed-model local Taylor/cutoff argument gives
\[
\mathcal R_{N,\varepsilon}(0)=0,\qquad
\mathcal R_{N,\varepsilon}(t)=O_{\Lambda,w,q,J,\varepsilon}(t^2)
\quad(t\downarrow0).
\tag{GCL25}
\]
This last identity records the removed linear-curl coefficient only. Its model-dependent \(O\)-constant supplies neither a uniform time window nor the additional condition after GCL24.

## 6. Read-only PG55 intake, actual source depth and contribution boundary

The initiating public cut was main fa6fdeae29dc130681241f080832edcf9318a0b1. I personally read all 689 LF of PG55's original-gram-all-component-moments.md, its complete 239 LF review, actual 211 LF author acceptance and 150 LF freeze. Its 852 LF source JSON was read only at 94–180 and 312–390 for precise predecessor identities; metadata is not a claim to have read all protected bodies.
PG uses exactly the original complete \(Q_k\), one \(g/T_0\), and full all-root \(\Pi_0\). It proves all joint integer mass moments \(E_{\Pi_0}M_C^pM_D^q\le D_pD_q\), with \(D_0=1\), \(D_n=2^{-n}(-1)^n(\operatorname{sech}^4)^{(2n)}(0)\), beginning \(1,2,14,188,4016\), and the joint square-root-mass cosh/exponential and fixed-power UI consequences. It explicitly leaves linear \(\exp(\lambda M)\), actual positive time and moving tensor control open. These new public results are **credited to PG's actual two authors**; their title alone was not adopted as a positive-time theorem. None is silently substituted for GCL7.

The GCL proof uses the older E8 budget reached through that intake. I newly read E8 main all 480 LF, its historical complete conditional review all 247 LF, and eighth-energy-premise-adoption.md all 154 LF. I also newly read AM59 main all 341 LF, author source all 266 LF, both complete historical reviews all 158 and 200 LF, and actual batch59-intake all 158 LF. The second AM review was reread alone in full after an earlier combined tool return truncated it. Neither E8 source JSON nor the two AM review-source JSON bodies was newly read; no full external CJN or Shlosman paper reading is claimed. E8's underlying older SE50 proof is used as the antecedent recorded by that already reviewed E8 theorem, not claimed newly audited here.

The already closed ZMC main/freeze/review/acceptance retain their actual prior author/read/reception records. During this stage I freshly reread ZMC main 1–115 and 175–265, the complete final review 194 LF and delivery 45 LF, and actually formed and fully self-read its separate 82 LF reception. ZMC's original main was fully read before its freeze. This source use does not recount its one review or alter its earlier unpaid statement.

The bounded deduplication also checked the relevant old MC, FCM, RNI, VMA, HM and DC locations. Their trace fees, scalar and fixed-mark identities, mixed absorption, and old deletion-covariance budgets are not new here. In the read domains I did not locate GCL9–24's exact covariance-operator-to-original-Gram argument and its same-output linear-curl application; this is a bounded statement, not a global priority claim. DC's differently indexed Gamma and MC/FCM's spectral trace Xi are not the four-label objects defined here.

The new contribution claimed is the centered full covariance estimate GCL11/13, the finite initial-coefficient consequence GCL14, and the actual linear-curl payment with its fully stated cross/remainder interface GCL15–24. The old E8 constant, AM proof, original \(Q,\Pi_0\), PG moments, ZMC Taylor formulas and VMA conditional Gronwall remain credited to their respective sources. The chosen constants are not asserted sharp.

All derivations were analytic. No mathematical program, numerical or symbolic computation, enumeration, simulation or mathematical helper ran. Tools served only source reading, new text/JSON creation and byte/hash administration. Source_split supplied only public old-source locator confirmations and read-depth notices, with no GCL formula or proof step. No other forming candidate or review was opened. This new main and its author-freeze are the only GCL author objects; all earlier frozen objects, repo/remote/peer paths and AGENTS2 remain untouched, and the AGENTS2 body was not read.

Uniformity here is over the stated finite class. It does not construct an infinite \(\Pi_0\), exchange a time derivative with infinite-volume passage, or pass a nonlocal component law through a free-box limit. The complete original nonlinear \(R_{\Delta K}/R_E\) cumulative payment, MC9, actual full \(\mathcal L\), moving tensor, original three-dimensional positive amplitude, fixed-power full-real-mesh/all-real-Schwartz non-Gaussian conformal scaling limit and its OS/clustering/covariance requirements all remain **OPEN**.
