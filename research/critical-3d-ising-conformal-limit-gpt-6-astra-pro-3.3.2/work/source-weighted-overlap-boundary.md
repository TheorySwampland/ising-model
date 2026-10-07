# Original-source weighting of the critical overlap boundary comparison

Research batch 19, 2026-10-07. Independent derivation by the peer-unit audit branch for Ising 3.3.2. Repository source snapshot: `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`; this batch follows publication `91c43611e02727505384054bbc1d41f7e1c51496`. The complete [root review](review-nineteenth-batch-root.md) reconstructs the source weighting, color normalization, boundary coupling, primary-source passage and quantifier limits. The original conformal-limit target remains open.

## 1. Actual model, adopted input, and precise scope

Let \(\mu\) be the specified infinite-volume critical free, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). Let \(\sigma,\tau\) be independent samples of \(\mu\), let \(\eta_x=\sigma_x\tau_x\), and let \(\nu\) be this actual overlap law. Write \(S_\pm=\{x:\eta_x=\pm1\}\). Every color domain retains all original nearest-neighbor edges whose endpoints are in that domain, at coupling \(2\beta_c\).

The adopted peer statement is the exact native comparison in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/critical-deficit.md`, Sections 1–3, blob `fdc3e22b4d135bb8796917258e0f8cd6c9df0bc4` at the snapshot. The present branch read the complete proof and reconstructed its finite set-weight argument. For finite \(W\subset B\), put

\[
 D_{B,W}^{\pm}(\eta)=\sup_{\xi,\zeta}
 \left\|\mu_{S_\pm\cap B}^{\xi}|_{W\cap S_\pm}
       -\mu_{S_\pm\cap B}^{\zeta}|_{W\cap S_\pm}\right\|_{\mathrm{TV}}.
 \tag{1}
\]

The finite Gibbs kernels in (1) have the doubled couplings and zero internal fields. The boundary choices are on the active exterior of the realized graph. They can depend on the entire overlap. Total variation is one half the \(\ell^1\) distance. The peer theorem gives

\[
 0\le D_{B,W}^{\pm}\le1,\qquad
 E_\nu D_{B,W}^{\pm}\le\sum_{x\in W}m_B^+(x),
 \tag{2}
\]

where \(m_B^+(x)\) is the original-temperature, original-domain plus magnetization. It also proves that almost every realized \(S_+\) and \(S_-\) has a unique zero-field Gibbs state. Their product, with \(\tau=\eta\sigma\), is the actual conditional pair law given the complete overlap.

Here is the essential input reconstruction, to keep the law and the comparison separate. In a finite free graph \(H\), the agreement-set weight is

\[
 \nu_H(S)=Z_{2\beta}(S)Z_{2\beta}(H\setminus S)/Z_\beta(H)^2.
\]

Insertion of one vertex into \(Z_L(S)\) expands into nonnegative even correlations and proves log supermodularity. Fixing all exterior overlaps to plus and then increasing only the plus-color couplings on an exterior spanning tree increases every increasing overlap statistic by FKG. The final exterior spins are one common sign. Conditional on that sign, the two interiors are independent original-temperature plus systems. For the increasing color response

\[
 R_B(A;x)=\mathbf1_{x\in A}\langle s_x\rangle_{A,2\beta_c,2h_B},
 \qquad h_B(u)=\beta_c\#\{v\notin B:v\sim u\},
\]

its reference expectation is exactly \(m_B^+(x)\). The genuine color-domain plus response \(p_{S,B}(x)\) has fields from only active exterior neighbors, so \(p_{S,B}(x)\le R_B(S\cap B;x)\). Therefore \(E_\nu p_{S_\pm,B}(x)\le m_B^+(x)\). Monotone coupling of all finite boundary conditions gives (2). Taking increasing boxes and using original critical magnetization continuity gives zero plus magnetization on almost every color domain at every site; countability and the extremal-state squeeze give uniqueness. No new partition-function tilt appears in this argument.

The primary last step was checked directly in Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3, Corollaries 1.4–1.5 and Proposition B.1. The latter is explicitly a general locally summable ferromagnetic graph theorem. These sources provide convergence to zero for each fixed site; they supply no three-dimensional boundary decay exponent.

This note transfers (2) to positive original-source weights, uniformly over source scale and support. It does not identify these overlap laws with the source-resolved ghost-current law. It does not claim that a pinned root has a variance-normalized positive spin density. It does not prove a macroscopic fourth defect or any scale-law Cauchy estimate.

## 2. Source, original normalization, and moment control

Take any nonzero nonnegative \(\ell^1\) source \(f\), normalized with the actual infinite-state covariance:

\[
 X=\sum_xf_x\sigma_x,\qquad E_\mu X^2=1,
 \qquad M(z)=E_\mu e^{zX}.
 \tag{3}
\]

The source may depend on a macroscopic width \(N\). All following constants are independent of \(N\), the support size, and \(\|f\|_1\). In particular the normalization is never replaced by the variance on a random domain or by a truncated source variance.

Ordinary finite-current Wick domination, followed first by free-volume exhaustion and then by the \(\ell^1\) source cutoff, gives

\[
 E X^{2m}\le(2m-1)!!,
 \qquad E e^{tX}\le e^{t^2/2},\qquad t\in\mathbb R.
 \tag{4}
\]

The source is symmetric and the even moments are nonnegative. Formula (4) follows by summing the Wick moment bound; it does not use the withdrawn ADC all-order upper expression. A fully reconstructed peer version is `3.3.4/work/gaussian-detection-repair.md`, Sections 4–5, blob `c8033128742b87b2667aa6690c7bfe916492bdbe`. The complete source cutoff at a fixed \(N\) is harmless because its deterministic \(\ell^1\) tail tends to zero. No bound on that deterministic tail uniformly in \(N\) is presumed.

For every integer \(p\ge2\), (4) implies

\[
 \|X^2\|_p=(E X^{2p})^{1/p}\le2p,
 \qquad E e^{t|X|}\le2e^{t^2/2}.
 \tag{5}
\]

No Gaussian assumption is involved. The estimates apply to every actual source in (3), including the Gaussian or compact smooth profile at its original variance.

## 3. The original source-square overlap law

Define the probability density with respect to the actual overlap law

\[
 \rho_2(\eta)=E[X^2\mid\eta],\qquad d\nu_2=\rho_2\,d\nu.
 \tag{6}
\]

It is exactly the overlap marginal when the first original replica is weighted by \(X^2\); the second remains unweighted and independent before overlap is taken. The denominator is one because of (3). Conditional Jensen and (5) give

\[
 E_\nu\rho_2=1,\qquad \|\rho_2\|_{L^p(\nu)}\le2p.
 \tag{7}
\]

Let \(F\) be any \(\eta\)-measurable variable with \(0\le F\le1\), and put \(\epsilon=E_\nu F\). If \(\epsilon=0\), then \(F=0\) almost surely under every density considered here. For \(0<\epsilon\le1\), Hölder and \(F^{p/(p-1)}\le F\) give

\[
 \boxed{E_{\nu_2}F\le2p\,\epsilon^{1-1/p}\quad(p=2,3,\ldots).}
 \tag{8}
\]

Put \(L=\log(e/\epsilon)\ge1\), and choose \(p=\max(2,\lceil L\rceil)\). Then \(p\le2L\), \((L-1)/p\le1\), and

\[
 \boxed{E_{\nu_2}F\le\min\{1,4e\,\epsilon\log(e/\epsilon)\}.}
 \tag{9}
\]

This improves a fixed square-root transfer to a nearly linear bound. The elementary density argument has no current connectivity assumption. It controls the actual complete source-square weight without conditioning on endpoints whose correlation denominator could be small.

The same constant applies to the natural one-color variance weight. Indeed let \(X'=\sum f_x\tau_x\), \(U_\pm=(X\pm X')/\sqrt2\). Independence makes \(E U_\pm^2=1\), and (4) gives \(E e^{tU_\pm}\le e^{t^2/2}\). Their even moments satisfy the same Wick bound by the following separate coefficient calculation, not by inferring moments from a pointwise MGF bound:

\[
 \begin{aligned}
 E U_\pm^{2p}
 &=2^{-p}\sum_{j=0}^{p}\binom{2p}{2j}
          E X^{2j}\,E(X')^{2p-2j}\\
 &\le2^{-p}\sum_{j=0}^{p}\binom{2p}{2j}
          (2j-1)!!(2p-2j-1)!!\\
 &=2^{-p}\frac{(2p)!}{2^p}
          \sum_{j=0}^{p}\frac1{j!(p-j)!}
 =\frac{(2p)!}{2^pp!}=(2p-1)!!.
 \end{aligned}
 \tag{9a}
\]

Odd terms vanish by independence and symmetry; the even terms have positive signs for either choice of \(U_\pm\), with \((-1)!!=1\). Equivalently \(U_+\) is a nonnegative source on the disjoint union of the two original replicas, and \(U_-\) has the same law by flipping the second replica. With the full-overlap disintegration,

\[
 E[U_\pm^2\mid\eta]=2\,\operatorname{Var}_{\mu_{S_\pm,2\beta_c}}
      \left(\sum_{x\in S_\pm}f_xs_x\right).
 \tag{10}
\]

The conditional means vanish by the unique zero-field color-domain spin-flip symmetry. The expectation of the variance on the right is exactly \(1/2\). Thus (8)–(9) apply with that actual color variance as the source-selection density. This is a genuine random-domain statement, with all normalization factors retained.

## 4. Complete positive odd Taylor weight

For \(z>0\), define

\[
 \rho_z^{\mathrm{odd}}(\eta)
 =\frac{E[X\sinh(zX)\mid\eta]}{M'(z)},
 \qquad d\nu_z^{\mathrm{odd}}=\rho_z^{\mathrm{odd}}d\nu.
 \tag{11}
\]

The numerator is nonnegative pointwise before conditioning. Symmetry gives \(M'(z)=E[X\sinh(zX)]\). Its full, nontruncated series is

\[
 M'(z)=\sum_{m\ge0}\frac{z^{2m+1}}{(2m+1)!}E X^{2m+2}\ge z.
 \tag{12}
\]

Hence (11) is a probability law at every \(z>0\), even if \(z=z_N\to0\). The original derivative denominator is retained. Expanding \(X=\sum_xf_x\sigma_x\) in (11) includes every source occurrence and factorial, including repeated sites. The source root has been averaged with its original coefficient. This differs from specifying one root first.

For \(0<z\le Z\), the elementary inequality \(|\sinh u|\le|u|e^{|u|}\) yields

\[
 \frac{X\sinh(zX)}{M'(z)}\le X^2e^{Z|X|}.
 \tag{13}
\]

Using conditional Jensen and then Cauchy–Schwarz,

\[
 \begin{aligned}
 \|\rho_z^{\mathrm{odd}}\|_p
 &\le\|X^2e^{Z|X|}\|_p\\
 &\le (E X^{4p})^{1/(2p)}
       (E e^{2pZ|X|})^{1/(2p)}\\
 &\le4\sqrt2\,p\,e^{pZ^2}.
 \end{aligned}
 \tag{14}
\]

Thus, uniformly over \(0<z\le Z\), the exact transfer is

\[
 \boxed{E_{\nu_z^{\mathrm{odd}}}F
 \le\min\left\{1,\inf_{p\in\mathbb Z,\ p\ge2}
  4\sqrt2\,p e^{pZ^2}\epsilon^{1-1/p}\right\}.}
 \tag{15}
\]

To obtain an explicit optimized expression, retain \(L=\log(e/\epsilon)\) and choose

\[
 r=\frac{L}{1+Z\sqrt L},\qquad p=\max(2,\lceil r\rceil).
\]

Then \(p\ge r\), \(p\le r+2\le3L\), and

\[
 \frac{L-1}{p}\le1+Z\sqrt L,\qquad
 pZ^2\le Z\sqrt L+2Z^2.
\]

Substituting into (15) proves

\[
 \boxed{\sup_{0<z\le Z} E_{\nu_z^{\mathrm{odd}}}F
 \le\min\{1,C_Z\epsilon\log(e/\epsilon)
             e^{2Z\sqrt{\log(e/\epsilon)}}\},
 \quad C_Z=12\sqrt2\,e^{1+2Z^2}.}
 \tag{16}
\]

The displayed constant is deliberately simple. Formula (15) is sharper and should be retained when a numerical budget matters. When \(z\downarrow0\), dominated convergence at each fixed source gives \(\rho_z^{\mathrm{odd}}\to\rho_2\) in every fixed finite \(L^p\); (9) is then the better estimate. For any fixed \(\theta\in(0,1)\), (15) also gives \(C_{Z,\theta}\epsilon^{1-\theta}\). No source-normalizer loss grows with \(N\).

## 5. Exact relation to the actual real-tilt overlap

If the first original replica is tilted by \(e^{zX}/M(z)\), keeping the second independent and unweighted, its overlap marginal has density

\[
 \rho_z^{\mathrm{tilt}}(\eta)=E[e^{zX}\mid\eta]/M(z)
 =E[\cosh(zX)\mid\eta]/M(z).
 \tag{17}
\]

The equality follows from the conditional global sign symmetry: the transformation \((\sigma,\tau)\mapsto(-\sigma,-\tau)\) fixes \(\eta\) and reverses \(X\). Since \(M(z)\ge1\), for integer \(p\ge2\),

\[
 \|\rho_z^{\mathrm{tilt}}\|_p
 \le2^{1/p}e^{pZ^2/2},\qquad |z|\le Z.
 \tag{18}
\]

The same Hölder argument applies to this exact actual tilt law. For bounded \(F\), differentiation at fixed source is justified by (4), and for \(z>0\)

\[
 \boxed{\partial_z E_{\nu_z^{\mathrm{tilt}}}F
 =\frac{M'(z)}{M(z)}
 \left(E_{\nu_z^{\mathrm{odd}}}F
              -E_{\nu_z^{\mathrm{tilt}}}F\right).}
 \tag{19}
\]

All terms in (19) are actual overlap expectations. The odd-source probability is the normalized derivative component of this overlap tilt. From the correct Wick moments one has \(M'(z)\le z e^{z^2/2}\), so \(M'(z)/M(z)\le z e^{z^2/2}\). Equations (15), (18), and (19) control the derivative of a bounded overlap error uniformly on bounded positive tilt intervals.

This identity does not convert an arbitrary current score or current connectivity record into an overlap statistic. Such a conversion would require its own joint representation. No such representation is asserted here.

## 6. Native boundary consequence

Apply (9), (15), and (16) to \(F=D_{B,W}^\pm\), using

\[
 \epsilon_{B,W}=\min\left\{1,\sum_{x\in W}m_B^+(x)\right\}.
 \tag{20}
\]

If the right side of (2) is an upper bound rather than the exact mean, each fixed-\(p\) Hölder estimate remains valid with that upper bound in place of \(\epsilon\). Choose the optimizing integer \(p\) using this upper bound itself. This proves the same explicit envelope without relying on its global monotonicity.

For every normalized source \(f\), with no support relation to \(W\) required,

\[
 E_{\nu_2}D_{B,W}^{\pm}\le
   \min\{1,4e\,\epsilon_{B,W}\log(e/\epsilon_{B,W})\},
 \tag{21}
\]

and (15)–(16) give the complete odd Taylor counterpart. The source can be macroscopic while \(W\) is microscopic or growing. The expected error is under the actual source-weighted overlap law, and the finite kernels inside the error still have the zero-field doubled-domain definition in (1).

For the two-color product kernel, the corresponding bound starts with \(\min(1,2\sum_Wm_B^+)\). The map \(\tau=\eta\sigma\) introduces no additional probabilistic factor. The same argument permits the free finite kernel as one comparison kernel: the grand monotone coupling brackets it between plus and minus, and the sitewise disagreement estimate remains valid.

Every weight considered here is absolutely continuous with respect to \(\nu\). Consequently the probability-one random-domain uniqueness event remains probability one under each of these laws, even when the source and the tilt vary with \(N\). This is not a common-rate assertion. It does not by itself compare field-tilted domain kernels, whose internal fields have changed.

## 7. A source-sensitive scalar kernel estimate

There is a related unweighted estimate that avoids the cardinality \(|W|\) when the observable is a bounded Lipschitz function of a smooth block field. Let \(f\ge0\) be supported in finite \(W\subset B\), with the original variance one. Given the complete overlap, couple the unique infinite doubled-domain states with the corresponding free finite states on \(S_\pm\cap B\) by the common monotone bracket. Write \(\sigma^B\) for the reconstructed finite-domain first replica and

\[
 X_B=\sum_{x\in W}f_x\sigma_x^B,
 \qquad b_B(f)=\sum_{x\in W}f_xm_B^+(x).
 \tag{22}
\]

For each site in its active color, the disagreement probability is at most \(p_{S_\pm,B}(x)\). Both colors together have mean at most \(2m_B^+(x)\). Since a spin disagreement has magnitude two,

\[
 \boxed{E|X-X_B|\le4b_B(f).}
 \tag{23}
\]

The marginal law of \(\sigma^B\) is not asserted to be an ordinary original-temperature free Ising model on \(B\). It is the actual overlap mixture of two free doubled-domain kernels. This distinction is essential.

For every \(1\)-Lipschitz bounded scalar test \(\varphi\), (23) gives

\[
 |E\varphi(X)-E\varphi(X_B)|\le4b_B(f).
 \tag{24}
\]

The comparison is at the original variance; \(X_B\) has not been standardized again. Conditional GKS on the fixed color graphs gives ordinary even moment domination for \(X_B\) by \(X\), after integrating the actual overlap. Thus \(E e^{tX_B}\le e^{t^2/2}\) as well. This can be seen by expanding the nonnegative-source even moments: the finite free color-domain correlations increase to the unique infinite free color-domain correlations, and the independent two-color product preserves the termwise inequalities. It follows that (23) also permits fixed bounded real-tilt scalar-law comparison after exponential truncation. This auxiliary extension is not needed for (21) and is left outside the main claimed source-weighted boundary theorem.

For a smooth compact source \(f_{N,x}=w(x/N)/\sqrt{v_N}\), where \(v_N\) is its actual unnormalized variance, \(b_B(f_N)\) is exactly the plus-boundary source mean divided by \(\sqrt{v_N}\). This identifies the genuine macroscopic quantity that (23) needs.

## 8. Concrete buffer choice and the obstruction to macroscopic Cauchy

### 8.1 A deterministic but noneffective buffer exists

Fix any sequence of finite observation sets \(W_N\subset\Lambda_{n_N}\), any normalized sources \(f_N\), and any positive target errors \(a_N\downarrow0\). Translation and domain inclusion imply

\[
 \sup_{x\in W_N}m_{\Lambda_{n_N+r}}^+(x)
 \le m_{\Lambda_r}^+(0).
 \tag{25}
\]

Define \(r_N\) to be the smallest integer \(r\ge n_N+1\) for which

\[
 m_{\Lambda_r}^+(0)\le a_N/\max(1,|W_N|).
 \tag{26}
\]

It exists by actual critical magnetization continuity. Then \(B_N=\Lambda_{n_N+r_N}\) has \(\epsilon_{B_N,W_N}\le a_N\), uniformly over every normalized source and bounded tilt. For example \(a_N=e^{-N^2}\) makes (21) and (16) bounded by \(C_ZN^2e^{-N^2+2Z\sqrt{1+N^2}}\), which is summable in \(N\). This is a concrete deterministic definition in terms of actual finite plus magnetizations. It supplies no effective upper bound on \(r_N\), no polynomial dilation, and no algorithm using a numerically assumed value of \(\beta_c\).

For the scalar estimate (23), replace \(|W_N|\) in (26) by \(4\|f_N\|_1\). Then \(E|X_N-X_{B_N,N}|\le a_N\). This uses the smaller actual source mass when applicable.

These rapidly accurate approximations do not prove the laws of \(X_N\) are Cauchy. The approximating variables still depend on the full actual overlap inside \(B_N\), and there is no comparison between the source profiles and overlap records at \(N\) and at \(N'\). One can approximate any nonconvergent sequence of laws arbitrarily accurately by finite observations. A rate for the approximation alone is not a transition estimate for the deterministic scale path.

### 8.2 Fixed dilation fails for the specific boundary-mean criterion

The exact relevant obstruction is already proved in the plain unit at the same repository snapshot, in `work/fixed-dilation-boundary-obstruction.md`, blob `a15204b0c2d0a716c2b4483eaa3aec4c3701cac2`. This branch read and reconstructed Sections 1–5. Suppose \(0\le w_{N,x}\le A\), \(\operatorname{supp}w_N\subset\Lambda_N\), and \(\sum_xw_{N,x}\ge\kappa N^3\). For every fixed integer \(L\ge2\) and every \(0<a<3/2\),

\[
 \boxed{\limsup_{N\to\infty} b_{\Lambda_{LN}}(f_N)^2
 \ge\frac{\kappa(1-2^{-a})}
 {27A\,2^a[16(L+1)]^{3-a}}>0.}
 \tag{27}
\]

Its elementary core is the separated-domain DLR estimate \(G((2R+2)e_1)\le m_{\Lambda_R}^+(0)^2\), with a necessary edge gap between the two domains. Together with \(v_N\le A(\sum w_N)\chi_{2N}\), it gives

\[
 b_{\Lambda_{LN}}(f_N)^2
 \ge\frac\kappa A\frac{N^3G((2(L+1)N+2)e_1)}{\chi_{2N}}.
\]

Critical bubble divergence and MMS imply \(\sup_r\chi_r/r^a=\infty\) for every \(a<3/2\). At successive records of that ratio, the annulus from \(m/2\) to \(m\) forces the numerator lower bound; \(N=\lfloor m/[8(L+1)]\rfloor\) yields precisely (27). No one-arm exponent is presumed.

Thus (23) cannot obtain full-sequence vanishing from its displayed boundary-mean upper bound at a fixed finite dilation. This does not prove that its actual coupling error, the actual color-fragment loss, or \(D_{B,W}\) stays positive. The criterion is sufficient, so nonvanishing of the criterion is not a lower bound on the error. The ordered limit \(\lim_{L\to\infty}\limsup_N b_{\Lambda_{LN}}(f_N)=0\) remains open and is compatible with (27).

### 8.3 What a genuine rate would and would not buy

For transparency, suppose an additional actual one-arm estimate \(m_{\Lambda_R}^+(0)\le CR^{-\alpha}\), \(\alpha>0\), were available. It is not imported here. For \(W_N\subset\Lambda_{N^\delta}\) and \(B_N=\Lambda_{2N^b}\), \(b>\delta\), (2) would give

\[
 \epsilon_{B_N,W_N}\le C N^{3\delta-\alpha b}.
 \tag{28}
\]

If \(\gamma=\alpha b-3\delta>0\), (16) becomes \(N^{-\gamma+o(1)}\), integrable against \(dN/N\). For the scalar source criterion, the already proved \(\chi_N\ge cN^{4/3}\) and usual block variance comparison give \(\|f_N\|_1\le C N^{5/6}\) for each fixed nonzero compact smooth shape. Then \(b_{B_N}(f_N)\le C N^{5/6-\alpha b}\); a sufficient exponent is \(\alpha b>5/6\). Both computations retain a buffer larger than the source and remain conditional on the unproved one-arm rate.

Even these integrable boundary approximations do not supply the missing comparison between neighboring scale laws. A separate renormalization or scale transition estimate would still be needed. If an independently valid boundary error were only \(\epsilon_N\asymp1/\log N\), (9) would give at best a budget of order \(\log\log N/\log N\), and (16) a budget of order \((\log N)^{-1+o(1)}\); neither displayed upper budget is integrable in logarithmic scale. This is a limitation of what these bounds prove, not a claim of divergence for the unknown actual error.

## 9. What the moment input alone can support

The logarithmic loss in the source-square transfer is natural for this argument. For a standard Gaussian \(Y\), let \(F_R=\mathbf1_{\{|Y|>R\}}\), with \(\epsilon_R=E F_R\). Direct integration gives

\[
 E[Y^2F_R]=2\big(R\varphi(R)+\overline\Phi(R)\big)
 \sim 2\epsilon_R\log(1/\epsilon_R),\qquad R\to\infty.
 \tag{29}
\]

Here \(\varphi\) and \(\overline\Phi\) are the standard Gaussian density and upper tail. Thus a uniform bound of the form \(C\epsilon\) cannot follow solely from the normalized Wick/subGaussian input and an arbitrary error statistic. For fixed \(z>0\), the complete weight has

\[
 \frac{E[Y\sinh(zY)F_R]}{E[Y\sinh(zY)]}
 \sim \frac{\varphi(R-z)}{z}
 \sim \epsilon_R\frac{R}{2z}e^{zR-z^2/2}.
 \tag{30}
\]

This displays the expected \(e^{c_z\sqrt{\log(1/\epsilon)}}\) transfer cost under the same information. These are scalar comparison examples, not actual Ising overlap laws and not counterexamples to a stronger estimate for the specific boundary error in (1). Their role is solely to locate the information boundary of the Hölder/normalized-moment method.

## 10. Verification and remaining claim

The new derivations are (8)–(19), their exact native application (21), and the explicit source-sensitive coupling/quantifier analysis (23)–(28). They are analytic consequences of the adopted overlap comparison and ordinary correct Wick domination. No finite enumeration or numerical scaling fit is needed for their constants. The two nontrivial borrowed mechanisms—actual overlap comparison/uniqueness and actual fixed-dilation obstruction—were read through their full proofs, not inferred from status labels.

The conclusion is a uniform original-source extension of the native overlap boundary theorem, with complete odd Taylor normalization preserved. A missing macroscopic error is not made small by renaming it a source average. There remains no proof here of a positive limiting fourth defect, an unmixed scale-law Cauchy property, a fixed pure-power amplitude, or special conformal covariance.
