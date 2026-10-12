# Whole-boundary influence and the original actual Gram fee

Unit **Ising 3.3.9**. Date **2026-10-12 UTC**. Sole mathematical author: **/root/repeated_sector_bounds**. Candidate **BIP-author-v1**; zero independent mathematical reviews at the author freeze. This is a new manuscript. The closed CBG chain, the separately frozen CIG objects and the earlier BIP checkpoint keep their bytes.

**Finite result.** Retain every original observation rate and the original zero-field covariance norm \(\rho\). For a deterministic deletion set \(C\), let \(B(C)\) be its physical boundary in its complement. The squared norm of the weighted full-model mean under the single event \(\sigma_{B(C)}=+\), denoted by \(\Gamma(C)\), pays the same actual observation moment that CBG bounded by \(\rho |B(C)|^2\):
\[
 E_{P_t}R_C^p\le
 \exp\!\left[\Gamma(C)\left\{
       \left(\frac52p^2+3p\right)t
                 +\frac{p^2}{2}\rho t^2\right\}\right],\qquad p\ge1.
\]
The original common-output Gram quantity therefore satisfies
\[
 \mathcal L(t)\le E_{\Pi_0}
   \exp[(26t+4\rho t^2)\{\Gamma(C)+\Gamma(D)\}].
\]
The deterministic comparison
\[
 \Gamma(C)\le 2\rho\log\frac1{P_0(\sigma_{B(C)}=+)}
       \le 2\rho |B(C)|\log2
\]
replaces the squared boundary cardinality by a first-power sufficient fee. It does not by itself bound that fee under the original critical three-dimensional \(\Pi_0\). The new quantity uses original couplings and rates, includes the pinned observation coordinates, and is not a typical-boundary conditional variance. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The unchanged finite experiment

Let \((V,E,J)\) be any finite loopless graph with finite \(J_e\ge0\), and take its original free zero-field pair-Ising prior \(P_0\). Set \(G_0(i,j)=E_0\sigma_i\sigma_j\). Retain the nonnegative source \(w\), all fixed rates \(q_i\ge0\), and
\[
 X=\sum_iw_i\sigma_i,\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad Q=\operatorname{diag}(q_i),
\]
\[
 F_k=\sum_xw_xG_0(x,k),\qquad f_k=\sqrt{q_k}F_k,\qquad
 A=\sqrt QG_0\sqrt Q,\qquad \rho=\|A\|_{\mathrm{op}}.
 \tag{BIP1}
\]
The original adapted class satisfies \(q_iF_i\le w_i\); retain that condition in every application to this class. The deterministic-set proof below only needs the finite prior and the actual value of \(\rho\). The full-space cap \(\rho\le1\) is invoked only when stated. Full positive rates are included without eliminating any spin. A positive source at a zero-rate site still belongs to \(X,F\) and the endpoint mixture.

For clarity, the original current and Gram definitions are repeated. Use normalized zero-field partitions
\(Z_U(0)=2^{-|U|}\sum_{\sigma_U}e^{\sum_{e\subset U}J_e\sigma_e}\).
For \(x,k\in C\), let \(W_{xk}(C)\) be the sum of two original current weights \(\prod_eJ_e^{n_e}/n_e!\) on the induced graph \(C\), with odd sources \((\{x\}\triangle\{k\},\varnothing)\), whose positive union is connected on all of \(C\). Then
\[
 \widehat Q_{xk}(C)=W_{xk}(C)
        \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2,
 \quad \sum_C\widehat Q_{xk}(C)=G_0(x,k),\qquad
 Q_k(C)=\frac{\sum_xw_x\widehat Q_{xk}(C)}{F_k}
 \quad(F_k>0).
 \tag{BIP2}
\]
Equivalently the endpoint prior is \(w_xG_0(x,k)/F_k\), followed by the sourced-plus-vacuum complete union component. A repeated endpoint cancels its odd source but retains the marked root. Every raw zero channel has zero weight and is not normalized.

Extend all deleted-domain kernels by zero on deleted coordinates. The initial matrix and full ordered tensor normalization are
\[
 B_C=\sqrt Q(G_0-G_0^{V\setminus C})\sqrt Q,
 \quad g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},
\]
\[
 T_0=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
    =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\mathrm{HS}}^2,
 \qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{BIP3}
\]
These are the existing RP/CBG identities. GKS domain comparison gives nonnegative entries of \(B_C\), hence \(g_k\ge0\). For an active root, \(g_k(C,D)\ge q_k^2>0\). Thus \(T_0>0\) whenever an active root exists and the displayed \(\Pi_0\) is exactly the original probability. It uses \(g_k\) once, with both original component expectations inside the Gram square. No positive-semidefinite order of \(B_C\) is assumed.

For an induced domain \(U\), set
\[
 \zeta_U(z)=E_{U,0}\exp\!\left(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i\right),
 \quad \zeta_\varnothing=1,
 \quad R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)}.
\]
The one original actual observation is
\[
 z(t)=ts+W(t),\qquad
 h_i(t)=tq_i\sigma_i+\sqrt{q_i}W_i(t),\qquad
 N_{CD}(t)=E_{P_t}R_C(z(t))^2R_D(z(t))^2,
 \quad\mathcal L(t)=E_{\Pi_0}N_{CD}(t).
 \tag{BIP4}
\]
Here the same original spin sample supplies every signal and \(W\) is an independent standard Brownian vector. At fixed time this is the exact field \(tq_i\sigma_i+\sqrt{tq_i}Z_i\). Neither amplitudes nor signs are sampled from a different law.

If \(p_t\) is the full actual output density and \(p^0_{C,t}\) is the density with the original induced-complement signal and pure noise on \(C\), the constant signal norms give
\[
 \frac{p^0_{C,t}}{p_t}=e^{tM_C/2}R_C,
 \quad M_C=\sum_{i\in C}q_i,
 \quad
 N_{CD}(t)=e^{-t(M_C+M_D)}
   \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{BIP5}
\]
This identifies the third inverse power retained by the proof. Common zero-rate noise factors can be included or canceled identically. If there is no active root, the raw source-tensor channel is zero; no normalized \(\Pi_0\) or \(\mathcal L\) is formed. The deterministic-set inequalities still make sense. In particular, \(\rho=0\) forces every \(q_i=0\), since \(A_{ii}=q_i\), and then every ratio is one.

## 2. The whole-boundary profile under the original prior

For a fixed set \(C\subseteq V\), not necessarily connected, write
\[
 D_C=V\setminus C,\qquad
 B(C)=\{b\in D_C:J_{bc}>0\text{ for some }c\in C\},
 \qquad r(C)=|B(C)|.
 \tag{BIP6}
\]
This is a physical boundary, including sites with zero observation rate. For any \(B\subseteq V\), use the zero-field all-plus event in the original full graph:
\[
 \pi_B=P_0(\sigma_B=+)>0,\qquad
 m_B^+(i)=\sqrt{q_i}E_0[\sigma_i\mid\sigma_B=+],
 \qquad \Gamma_{\rm pin}(B)=\|m_B^+\|^2,
 \qquad \Gamma(C):=\Gamma_{\rm pin}(B(C)).
 \tag{BIP7}
\]
The pin-profile \(\Gamma_{\rm pin}(B)\) and the deletion fee \(\Gamma(C)=\Gamma_{\rm pin}(B(C))\) have separate notation. The matrix \(B_C\) in BIP3 is a different object from the vertex set \(B(C)\). The pinned entries of \(m_B^+\) are \(\sqrt{q_b}\); they are not discarded. At \(B=\varnothing\), spin flip gives \(m_B^+=0\), \(\Gamma=0\), \(\pi_B=1\).

The finite covariance input is Ding–Song–Sun, Corollary 1.3, combined with FKG and zero-field GKS domain monotonicity. For an induced free graph \(H\), at arbitrary real fields and with any further pins removed into the remaining fields,
\[
 0\le\operatorname{Cov}_{H,h}(\sigma_i,\sigma_j)
       \le G_0^H(i,j)\le G_0(i,j),
 \qquad \|\operatorname{Cov}_{H,h}(s)\|_{\mathrm{op}}\le\rho.
 \tag{BIP8}
\]
The operator assertion follows from nonnegative entries: for any real vector \(a\), the covariance quadratic form is at most \(|a|^{\mathsf T}A|a|\le\rho\|a\|^2\). Conditional covariances have zero rows at pins. This is an operator norm bound, not a Loewner comparison between full and deleted covariances. Integrating the tilted log moment generating function twice yields, for any such conditional law with its own mean \(u\),
\[
 E e^{a\cdot s}\le e^{a\cdot u+\rho\|a\|^2/2}.
 \tag{BIP9}
\]

The whole-boundary part of the same primary result is DSS equation (1.2), or Theorem 1.1 with perturbation \(+\infty\) on \(B\) and zero elsewhere. For every finite real background field \(h\) and \(i\notin B\),
\[
 E_h[\sigma_i\mid\sigma_B=+]-E_h[\sigma_i\mid\sigma_B=-]
 \le 2E_0[\sigma_i\mid\sigma_B=+].
 \tag{BIP10}
\]
The right side uses spin-flip symmetry at zero field. For \(i\in B\), both differences equal two. Finite couplings make every conditioned boundary configuration possible. FKG field monotonicity places the conditional mean for any configuration \(\eta\) between the all-minus and all-plus means at the same fields. Thus for any two boundary configurations,
\[
 |E_h[s_i\mid\sigma_B=\eta]-E_h[s_i\mid\sigma_B=\xi]|
       \le2m_B^+(i),
 \qquad
 \|m_h^\eta-m_h^\xi\|^2\le4\Gamma_{\rm pin}(B),
 \qquad \|m_0^\eta\|^2\le\Gamma_{\rm pin}(B).
 \tag{BIP11}
\]
The last bound also follows directly from FKG and zero-field spin flip. All entries of \(m_B^+\) are nonnegative. This comparison changes the boundary configuration jointly; it is not an assumption that boundary influence decreases monotonically along a mixed-field ray. DSS explicitly warns that the latter stronger assertion fails.

If \(H\subseteq V\) is induced and contains \(B\), let \(m_{H,B}^+\) denote its plus-pinned zero-field weighted mean, extended by zero off \(H\). Then
\[
 0\le m_{H,B}^+(i)\le m_{V,B}^+(i),
 \qquad \Gamma_{\rm pin,H}(B)\le\Gamma_{\rm pin,V}(B).
 \tag{BIP12}
\]
Indeed approximate the plus pins by finite nonnegative fields, add missing vertices as independent zero-field spins, restore the nonnegative couplings, and use GKS monotonicity of each one-spin mean. Take the finite spin-system pin limit. The comparison is entrywise and survives projection onto any subset of observation coordinates. It applies to the full graph conditioned on \(B(C)\), its free induced complement conditioned on that same boundary, and the conditional signal on \(C\). No current-support FKG statement enters.

## 3. Entropy and the deterministic first-power bound

At zero field the unconditioned weighted mean is zero. BIP9 therefore gives
\[
 \log E_0 e^{a\cdot s}\le\frac\rho2\|a\|^2
 \qquad(a\in\mathbb R^V).
 \tag{BIP13}
\]
Conditional Jensen on the single event \(\sigma_B=+\) gives
\[
 \pi_Be^{a\cdot m_B^+}
 \le E_0 e^{a\cdot s}
 \le e^{\rho\|a\|^2/2}.
\]
For \(\rho>0\), choosing \(a=m_B^+/\rho\) proves
\[
 \Gamma_{\rm pin}(B)\le2\rho\log(1/\pi_B).
 \tag{BIP14}
\]
This is the elementary conditional-mean consequence of a sub-Gaussian bound, equivalently the relative-entropy cost of conditioning on an event. It is not claimed as a new general information inequality.

Under the original free zero-field spin law, each event \(\{\sigma_b=+\}\) has probability one half. Repeated FKG association of these increasing events gives \(\pi_B\ge2^{-|B|}\). Consequently
\[
 \boxed{\Gamma_{\rm pin}(B)\le2\rho|B|\log2.}
 \tag{BIP15}
\]
At \(\rho=0\) the already established zero-rate convention proves the same result directly. At an empty boundary BIP14–15 are equalities. No rate sum or lower bound on an individual \(q_b\) has been used.

The prior CBG single-pin telescoping also gives \(\Gamma_{\rm pin}(B)\le\rho|B|^2\). Its short reason is that a one-pin influence vector \(v_i=\sqrt{q_i}G_0^H(i,b)\) satisfies \(vv^{\mathsf T}\preceq\sqrt QG_0^H\sqrt Q\), by taking the covariance of \(s-v\sigma_b\). Its norm is at most \(\sqrt\rho\); balancing the field at that pin and applying BIP8 bounds a flip by \(2\sqrt\rho\). Flipping the \(|B|\) pins successively and using spin flip gives the mean bound \(|B|\sqrt\rho\). Therefore one may retain
\[
 \Gamma_{\rm pin}(B)\le\rho\min\{|B|^2,\,2|B|\log2\}.
 \tag{BIP16}
\]
The single-pin statement is inherited from CBG8–10. BIP15 improves its cardinality dependence for large boundaries, while BIP7 retains the actual interaction-dependent profile instead of replacing it by either cardinality bound.

## 4. Exact boundary mixtures, with neither probability array changed

Fix a deletion set \(C\) and abbreviate \(D_C\) by \(D_0\), \(B(C)\) by \(B\), and \(\Gamma(C)\) by \(\Gamma\). Define
\[
 \alpha_\eta=P_0(\sigma_B=\eta),\qquad
 \beta_\eta=P_{D_0,0}(\sigma_B=\eta),
 \qquad \sum_\eta\alpha_\eta=\sum_\eta\beta_\eta=1.
 \tag{BIP17}
\]
These two exact zero-field marginal arrays need not be equal. No lower bound on their entries, and no replacement by a wired, uniform or posterior boundary distribution, is made.

Let \(\mu_C^\eta\) be the full-prior conditional law on \(C\) given its boundary. Let \(\mu_{D_0}^\eta\) be the free-induced-\(D_0\) law given the same pin. Once \(B\) is fixed, every interaction across the cut is a field on \(C\). The full conditional law is exactly \(\mu_C^\eta\otimes\mu_{D_0}^\eta\). The pinned coordinates occur on the \(D_0\) side only. The normalized exponential moments consequently obey
\[
 \zeta_V=\sum_\eta\alpha_\eta\zeta_C^\eta\zeta_{D_0}^\eta,
 \qquad \zeta_{D_0}=\sum_\xi\beta_\xi\zeta_{D_0}^\xi.
 \tag{BIP18}
\]
Convexity of \(x^p\) and \(x^{-p}\), for \(p\ge1\), applied separately to these two probability mixtures gives
\[
 R_C(z)^p\le\sum_{\xi,\eta}\beta_\xi\alpha_\eta
  \left[\frac{\zeta_{D_0}^\xi(z_{D_0})}
              {\zeta_{D_0}^\eta(z_{D_0})\zeta_C^\eta(z_C)}\right]^p.
\]
Write \(u_\eta=E_{\mu_C^\eta}s_C\). Jensen gives \(\zeta_C^\eta(z_C)\ge e^{u_\eta\cdot z_C}\). Conditioning the original planted sample on its actual boundary configuration gives the actual output decomposition
\(P_t=\sum_\nu\alpha_\nu P_{C,t}^\nu\otimes P_{D_0,t}^\nu\).
Therefore
\[
 E_{P_t}R_C^p\le
 \sum_{\xi,\eta,\nu}\beta_\xi\alpha_\eta\alpha_\nu
   E_{P_{D_0,t}^\nu}
       \left(\frac{\zeta_{D_0}^\xi}{\zeta_{D_0}^\eta}\right)^p
   E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C(t)}.
 \tag{BIP19}
\]
The coefficients sum to one. The conditional product law is justified before separating the two expectations; the unconditioned actual observation has not been replaced by a product law. This exact normalized triple-mixture step is inherited from CBG12–14 and is restated to make the sharpened estimate independently checkable.

## 5. The same conditional actual output and the sharper score diameter

On \(D_0\), every conditioned prior has signal norm squared \(\sum_{i\in D_0}q_i\), including the pinned entries. Relative to the same Brownian terminal density,
\[
 p_t^\eta(z)=\varphi_{t,D_0}(z)
       e^{-t\sum_{i\in D_0}q_i/2}\zeta_{D_0}^\eta(z),
 \qquad
 \ell_{\xi,\eta}=p_t^\xi/p_t^\eta
       =\zeta_{D_0}^\xi/\zeta_{D_0}^\eta.
\]
Let \(m^\eta(z)=\nabla_z\log\zeta_{D_0}^\eta(z)\). The entire observation path has likelihood proportional to \(\exp(z(t)\cdot s-t\|s\|^2/2)\), so its posterior mean is this same terminal function. Under the actual conditional output with label \(\nu\),
\[
 \mathcal W^\nu(t)=z(t)-\int_0^t m^\nu(z(v))\,dv
\]
is Brownian innovation. Bounded finite signals justify its conditional martingale identity, and its quadratic variation is \(tI\). This innovation is distinct from the original planted noise.

With \(\Delta=m^\xi-m^\eta\) and \(d=m^\nu-m^\eta\), Itô's formula and equal signal norms give
\[
 d\log\ell_{\xi,\eta}
   =\Delta\cdot d\mathcal W^\nu
        +\left(\Delta\cdot d-\frac12\|\Delta\|^2\right)dt,
 \qquad \|\Delta\|,\|d\|\le2\sqrt\Gamma.
 \tag{BIP20}
\]
The norm bound uses BIP11 in the free induced complement, followed by BIP12 to use the original full profile. Arbitrary observation fields are allowed. Separating the stochastic exponential in \(\ell^p\), its remaining drift is bounded by
\[
 p\Delta\cdot d+\frac{p(p-1)}2\|\Delta\|^2
       \le2p(p+1)\Gamma.
\]
Novikov holds on every finite interval because the martingale \(p\int\Delta\cdot d\mathcal W^\nu\) in the exponent has quadratic variation at most \(4p^2\Gamma t\). The stochastic exponential has mean one and \(\ell(0)=1\). Hence
\[
 E_{P_{D_0,t}^\nu}\ell_{\xi,\eta}^p
          \le e^{2p(p+1)t\Gamma}.
 \tag{BIP21}
\]
This comparison is among actual conditioned output laws on the same full coordinates. It introduces neither a small denominator from a boundary weight nor a separate source or rate array.

For the deleted side, BIP11–12 imply \(\|u_\eta\|,\|u_\nu\|\le\sqrt\Gamma\). The exact conditional observation and BIP9 give
\[
\begin{split}
 E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C(t)}
 &=e^{p^2t\|u_\eta\|^2/2}
       E_{\mu_C^\nu}e^{-ptu_\eta\cdot s_C}\\
 &\le\exp\!\left[
      -ptu_\eta\cdot u_\nu
       +\frac{p^2t}{2}\|u_\eta\|^2
       +\frac{p^2\rho t^2}{2}\|u_\eta\|^2\right]\\
 &\le\exp\!\left[\Gamma\left\{
       \left(p+\frac{p^2}{2}\right)t
       +\frac{p^2}{2}\rho t^2\right\}\right].
\end{split}
 \tag{BIP22}
\]
No sign is imposed on \(u_\eta\cdot u_\nu\). The Gaussian noise term is proportional to \(t\); the tilted-signal covariance term is proportional to \(t^2\).

## 6. Fixed deletion moments and the original Gram average

Insert BIP21–22 into BIP19 and sum its actual probability weights. Since \(2p(p+1)+p+p^2/2=5p^2/2+3p\),
\[
 \boxed{
 E_{P_t}R_C(z(t))^p\le
 \exp\!\left[\Gamma(C)\left\{
       \left(\frac52p^2+3p\right)t
                 +\frac{p^2}{2}\rho t^2\right\}\right],
 \quad p\ge1,\quad t\ge0.}
 \tag{BIP23}
\]
This is a finite deterministic-set theorem. It does not require \(C\) to be connected or chosen independently of a later current law. A set is fixed while taking this observation expectation, and only then is the resulting deterministic bound averaged over the original initial current law.

For two fixed sets the observation is common. Cauchy–Schwarz under the original \(P_t\), applied at \(p=4\), gives
\[
 N_{CD}(t)\le
    \big(E_{P_t}R_C^4 E_{P_t}R_D^4\big)^{1/2}
 \le e^{(26t+4\rho t^2)\{\Gamma(C)+\Gamma(D)\}}.
\]
Restoring the entire original root sum and BIP3 proves
\[
 \boxed{
 \mathcal L(t)\le E_{\Pi_0}
       e^{(26t+4\rho t^2)\{\Gamma(C)+\Gamma(D)\}}
 \le E_{\Pi_0}
       e^{2\rho\log2(26t+4\rho t^2)\{r(C)+r(D)\}}.}
 \tag{BIP24}
\]
Neither \(\Pi_0\) nor \(T_0\) changes, and BIP5 remains the precise integrated density expression. A separately proved uniform exponential moment of the displayed original profile sum would pay a uniform actual \(\mathcal L\) on the corresponding time interval; this manuscript does not supply that additional moment.

If \(B(C)=\varnothing\), the prior factors into free zero-field laws across the deletion, and \(R_C=1/\zeta_C\le1\). This includes \(C=\varnothing\), \(C=V\), and a union of independent blocks. It also follows from the same calculation with a single empty boundary configuration and \(\Gamma=0\). At \(t=0\), every ratio equals one. All couplings and graph sizes in the proof are finite.

As an already covered comparison, supported components of a finite simple cycle have \(r\le2\). The new profile bound may improve numerical constants there, but the existence of an interval uniform in every cycle length is the previously proved CBG22–23 result, not a new cycle theorem in this manuscript. Likewise the stronger forest and four-cycle increasing-mark payments remain credited to GL and FC47. BIP24 provides no general increasing-mark domination or posterior component FKG.

## 7. Sources, overlap and exact remaining scope

The direct source identities and actual personal reading depths are recorded in the companion author-freeze JSON. The source hierarchy is by hypotheses and proofs; all units have equal standing.

| Source | Existing scope retained | Relation to BIP |
| --- | --- | --- |
| DSS, arXiv:2107.09243v3, model and pin convention, equation (1.2), Theorem 1.1 and Corollary 1.3 | Entire-boundary influence at arbitrary real backgrounds, and the arbitrary-field covariance cap | Supplies BIP8 and BIP10. Neither scalar nor vector-free correlation foundations are newly claimed. |
| Own closed CBG main, root's complete review and actual author reception | Single-pin Euclidean bound, exact normalized triple boundary mixture, actual conditional likelihood calculus, original finite-cycle Gram payment | Supplies BIP16 and BIP17–22's existing calculation. The increment is its replacement of the old squared-cardinality parameter by the original simultaneous-boundary weighted profile, together with BIP14–15 and the resulting original fee. |
| 3.3.5 RP main and complete review | Original sourced-plus-vacuum component mixture, full initial Gram, repeated root, actual density and moving kernel | BIP2–5 retain this interface. No current law or Gram construction is recounted as new. |
| 3.3.5 GL main and complete review | Stronger pointwise marked payment and \(\mathcal L\le1\) on finite forests; general-graph initial curvature and score identities in their stated scope | BIP is a deterministic-boundary actual-moment estimate, not a replacement or extension of the marked forest proof. |
| Own earlier wired-response.md | Two DSS comparisons for the full positive magnetic source, its symmetric wired response and a maximal-boundary scalar budget | Whole-boundary DSS response is an existing tool in this unit. The prior scalar source budget and source-containing restriction are retained. They are not the present weighted Euclidean observation profile or original \(\Pi_0\) fee. |
| Own earlier conditional-response.md | Actual magnetic boundary reweighting, conditional concentration inherited there from 3.3.8, and failure of substituting a typical second moment for a worst-boundary amplitude | The current all-plus profile is deterministic and is never replaced by an average over the typical boundary. No zero-field boundary law is frozen after a magnetic tilt. Those older conditional and entropy principles are not claimed anew. |
| Own earlier joint-boundary-response.md and its full review | One common physical-box field coupling, signed Schwartz moment transfer and actual localized magnetic response | The matching title concerns a different quantity. Its critical spatial and reflection inputs are not premises of this finite Gaussian-observation proof. |

For source duplication I searched the available local Markdown copies for whole-boundary, influence, plus-pinned and entropy terminology without opening AGENTS2. I then personally read the older wired-response main in 1–180 and 181–337 LF, conditional-response in 1–200, 201–400 and 401–593 LF, joint-boundary-response in 1–200 and 201–311 LF and its full 154-LF review. I also read the 155-LF review-wired-check.md in full; that historical object is a static checker/calibration review with its stated scope, not a fresh general mathematical review by me. None of these readings creates a new predecessor vote. The deeper 3.3.8 amplitude-mechanism body was not locally available or newly read for this candidate; it is an acknowledged older concentration attribution through conditional-response, not an unexamined mathematical premise.

The full CBG chain was already personally read in its actual author/reviewer-reception sequence; during this continuation its 426-LF main was reread in 1–220 and 221–426 LF. Earlier complete RP main/review and GL main/review readings at unchanged byte identities are reused with their precise scope. For DSS I reused the directly retrieved official version-3 model, pin convention and theorem/corollary range, rendered lines 48–81, and personally reread that stored exact primary text in this derivation. The source statements were checked directly; no new full-paper proof audit or subcritical spatial-mixing application is claimed.

The new profile derivation was formed by this manuscript's author after the formal CIG freeze and before the separately assigned CGE review. Root supplied the continuing boundary-fee research target, then received only the new checkpoint result and scope. Root supplied no equation, formation step or proof repair here. The CGE author supplied only an old-source locator and the scope of previously read work, not a BIP proof step. CGE is not a premise of this manuscript; my designated review of that separately frozen work is not a review of BIP. The prior checkpoint was explicitly unfrozen and had zero votes. Only the final main and its new freeze are intended for a later full nonauthor review.

The improvement from \(r^2\) to \(r\) is a sufficient-fee improvement. It proves neither that \(r(C)\) is uniformly bounded nor that \(e^{a\Gamma(C)}\) is uniformly integrable under an original current or Gram law. It does not supply a counterexample to \(\mathcal L\) or identify the optimal physical boundary parameter. The separately frozen CIG cut-interaction estimate is not needed for any proof here and is not enlarged, reclassified or edited.

For the original critical Gaussian spatial source, the prescribed \(q_i=w_R(i)/\lambda_R\), the full original observations and the original infinite free state remain required. No replacement by a finite-volume normalization or a finite mean-field graph is made. This manuscript supplies no infinite-volume Gram construction, no scale-uniform bound for its new exponential fee, and no estimate for the full moving tensor involving \(H_C(h)=\operatorname{Cov}_{V,h}(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)-2d_C(h)d_C(h)^{\mathsf T}\). In particular it does not infer that tensor's square from the fixed initial \(B_C(0)\) Gram. No general monotonicity of \(\mathcal L(t)\), nonzero fourth amplitude, full-sequence limit, pure-power normalization or conformal covariance is proved.

All proofs here are finite and analytic. No mathematical program, enumeration, simulation, quadrature or symbolic checker was used. Text programs only read sources and check file/JSON/byte identities. Earlier authors' disclosed checker use is preserved as history and is not treated as a proof premise here. Only new scratch objects are written; all earlier frozen documents, repository snapshots, peer sources and remote objects are kept unchanged. A later actual nonauthor full review and this author's full reception must be recorded separately.
