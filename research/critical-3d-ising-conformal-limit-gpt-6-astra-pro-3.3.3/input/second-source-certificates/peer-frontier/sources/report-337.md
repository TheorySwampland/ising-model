# Batch 008 — A radial phase boundary returning to Ising, and the current geometry of the matching gap

**Unit:** Ising 3.3.7  
**Date:** 2026-10-09 UTC  
**Status:** Four complete manuscripts have complete nonauthor PASS records at their frozen identities. The complete original non-Gaussian conformal-limit problem remains **OPEN**.

The principal advance is an actual thermodynamic statement for the continuous radial family. Its magnetic phase boundary converges to the critical coupling of the original nearest-neighbor Ising model, through every real value of the pinning parameter tending to infinity. The missing subcritical direction follows from a sharp one-site comparison with a Gaussian plus a Bernoulli sign. The comparison is proved by noncentral Gamma mixed moments and survives all real parameters, despite the previously proved failure of scalar Lee–Yang zeros away from even integers.

A separate branch connects the finite Wick-matching coefficient gap to the original nearest-neighbor double-current connectivity probability, with a proved \(2/3\) factor and an explicit volume cost. An exact walk and loop lift also gives local current convergence without that outer-volume cost. The massive-curvature branch resolves the logarithmic spatial response, including its positive resolvent representation and the distinction between rescaled and fixed lattice momentum.

These are four complete manuscripts, [RP](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-phase.md), [GW](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/gaussian-wells.md), [WC](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/matching-currents.md), and [MC](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/massive-curvature.md). This report explains their interfaces and limits. Exact source and artifact identities are in [source-008](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/input/source-008.json) and [manifest-008](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/manifest-008.json); the separate [synthesis review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/batch008-review.md) checks the final assembly. No finite enumeration is used as evidence for an infinite-volume theorem.

## 1. The complete original goal and the actual starting state

The entire ENTRY, problem, and input README were read at intake. The fixed target is the free, zero-field, unit nearest-neighbor critical Ising state on \(\mathbb Z^3\). It asks for fixed constants \(c>0\), \(\Delta_\sigma\in(1/2,1)\) such that
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
converges without subsequence extraction for all positive real meshes, in \(\mathcal S'(\mathbb R^3)\) and in every finite mixed moment of real Schwartz tests. The limit must be non-Gaussian and satisfy the full scalar OS axioms, including clustering. Its off-diagonal kernels must be smooth, have
\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and transform under every admissible Möbius map, including special conformal maps.

Neither a converging auxiliary phase boundary nor a variance-normalized fourth-deficit interface replaces this goal. No exponent, fixed amplitude, or conformal field is selected in this batch.

Intake used main **2b63a3ed6ada2947a7ee7d42574695effad34a52**, tree **84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d**. Its complete nontruncated recursive tree had **10,103 non-tree entries**, and all **168** previously published own-unit files matched the local snapshot. The two pre-existing unsubmitted cache files were retained. The first preparation refresh was **b164e266d392246fd218569641383471a3b31665**, tree **12c22773552fcc67abf57d73a62d6fc1d0dd86e0**: seven additional commits, **10,434 non-tree entries**, and **348** changed non-tree paths, all outside this unit. GitHub's compare response stopped at 300 file records; the 348-path count comes from comparing the two complete trees, not that truncated file list.

The preceding [batch 007](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-007.md) supplied the exact finite matching representation and identified its missing coefficient gap, a uniform local hard endpoint, and a logarithmically costly second covariance response. This batch pursues three mathematical connections beyond those formulas: noncentral Gamma order, local pairing combinatorics and current loop measures, and complete Bernstein resolvents. All adopted peer material is treated as equal-status research with explicit proof and source checks.

## 2. A model dictionary: three paths that must stay distinct

For a finite containing set \(H\), let \(A_H\) be its induced nearest-neighbor adjacency matrix and \(J_H=\beta A_H\). Every displayed edge in the Gibbs exponent below is counted once. The actual GC radial family used by RP and GW is
\[
 d\nu_{t,\beta,H,h}(\phi)
 \ \propto\
 \prod_{x\in H}|\phi_x|^t
 \exp\!\left[
 -\frac{t+6\beta}{2}\sum_{x\in H}\phi_x^2
 +\beta\!\sum_{\{x,y\}\subset H,\ x\sim y}\phi_x\phi_y
 +h\sum_{x\in H}\phi_x
 \right]d\phi ,
 \qquad t>0.
 \tag{B8.1}
\]
The diagonal is retained at the boundary. Thus this is the zero-exterior quadratic specification, not the graph-degree Laplacian. Its hard-radius sign law at fixed \(H\) is exactly the original free Ising law with coupling \(\beta\).

For WC, set \(\beta=\beta_c\). The Gaussian covariance used to build its copy graph is a reference inverse precision, not the actual positive-\(t\) covariance. WC covers both GC and the previously reviewed PT path. The labeled copy construction requires \(t=2n\), whereas the native radial current formula and its final fixed-edge convergence hold for all sufficiently large real \(t\).

MC has another parameter: \(Q_{m,H}=\beta_c((6+m^2)I-A_H)\), with \(m>0\). Its radial first jet is matched to the reference Gaussian variance and its second jet is chosen separately. MC studies two finite radial derivatives, followed by the volume limit at fixed \(m\), and then \(m\downarrow0\). These coefficient limits are not the same trajectory as the positive-\(t\) GC phase family in B8.1. The diagonal mass still leaves the finite hard Ising endpoint unchanged.

For a positive nonzero source \(b\), WC uses the actual radial variance
\[
 V_{t,H}(b)=E_{\nu_{t,H}}(b\cdot\phi)^2,\qquad
 D_{t,H}(b)=3-\frac{E_{\nu_{t,H}}(b\cdot\phi)^4}{V_{t,H}(b)^2}.
 \tag{B8.2}
\]
The original Ising quantities \(V^I_H(b),D^I_H(b)\) use that original Ising law's own variance. These normalizations cannot be silently interchanged in intermediate estimates.

## 3. RP: Constructing the radial thermodynamics before comparing its phase

### 3.1 Exhaustion, moments, and the magnetic pressure

RP proves the actual positive-\(t\) thermodynamic construction for B8.1. GKS positivity for the even one-site measure and the interaction expansion gives monotone nonnegative monomial moments as zero-exterior boxes increase. Uniform moment control follows from the exact one-site Ward identity
\[
 (t+6\beta)E\phi_x^{2r}
 =(t+2r-1)E\phi_x^{2r-2}
 +\beta\sum_{y\sim x}E(\phi_x^{2r-1}\phi_y)
 +hE\phi_x^{2r-1}.
 \tag{B8.3}
\]
At zero field this yields
\[
 \sup_{H,x}E\phi_x^{2r}
 \le t^{-r}\prod_{j=1}^r(t+2j-1).
\]
There is an explicit uniform extension for \(h\) in a fixed bounded interval. In particular, the limiting local moment sequence determines the local law and supplies exponential-square integrability. RP passes the actual finite conditional kernels to the limit, obtaining a DLR state; it does not infer uniqueness of all Gibbs states from uniqueness of this exhaustion.

At \(h\ge0\), write the resulting translation-invariant magnetization as \(m(t,\beta,h)\), and set
\[
 m_{\rm sp}(t,\beta)=\lim_{h\downarrow0}m(t,\beta,h).
\]
RP proves the boundary comparison for the pressure and, crucially,
\[
 m_{\rm sp}(t,\beta)=p'_{t,\beta}(0+).
 \tag{B8.4}
\]
This equality does not assume nonzero-field Lee–Yang uniqueness. Its proof uses GKS exhaustion, uniform moments to control the cost of cut edges, convexity, and the relation between finite average magnetization and the prescribed state.

This matters for GW: finite zero-field susceptibility by itself would not justify excluding an unexamined first-order magnetic branch in this non-Lee–Yang family. The all-field pressure bound in Section 4 supplies the needed argument.

### 3.2 A nonempty ordered phase and a well-defined boundary

A scalar ODE and a quantile contraction give a uniqueness statement in the class of Gibbs states with uniformly bounded first moments when \(\beta<1/6\), together with exponential decay. The contraction coefficient is
\[
 \frac{6\beta(t+1)}{t+6\beta}<1.
\]
The precise state class is part of the claim.

For the other side, RP applies the original Fröhlich–Simon–Spencer Gaussian-domination argument only after compactly truncating the one-site radius. The untruncated Gaussian tail does not possess every \(e^{A\phi^2}\) moment required in the printed assumptions. The cutoff is removed first at fixed torus, with actual moment domination, and the volume limit is taken afterwards. On even periodic tori, the Ward identity and infrared bound give
\[
 1+\frac1{t|H|}\le E\phi_0^2\le1+\frac1t,\qquad
 \liminf E\left(\frac1{|H|}\sum_H\phi_x\right)^2
 \ge1-\frac{g_3}{\beta},
\]
where
\[
 g_3=\int_{[-\pi,\pi]^3}
 \frac{dk}{(2\pi)^3\,2\sum_{j=1}^3(1-\cos k_j)}.
\]
The uniform fourth moment and a finite magnetization event then imply
\(m_{\rm sp}(t,\beta)\ge\sqrt{1-g_3/\beta}\) for \(\beta>g_3\), using pressure convexity.

Rescale the field to the fixed a priori law \(|y|^t e^{-y^2/2}\). Its pair coupling is \(\beta/(t+6\beta)\), strictly increasing in \(\beta\). This proves that the set where \(m_{\rm sp}>0\) is an upper interval and defines
\[
 \beta_{\rm sp}(t)=\inf\{\beta:m_{\rm sp}(t,\beta)>0\},
 \qquad \frac16\le\beta_{\rm sp}(t)\le g_3.
 \tag{B8.5}
\]
The magnitude of the unrescaled magnetization is not claimed to be monotone in \(\beta\); positivity of that magnetization is what the rescaling preserves.

### 3.3 The sharp Bernoulli lower comparison

Let
\[
 \rho_{t,q}(dx)=Z_{t,q}^{-1}|x|^t e^{-qx^2/2}\,dx,\qquad
 c_t=\frac{t+1}{q}.
\]
The square has the Gamma law with shape \((t+1)/2\) and scale \(2/q\). Its centered moment generating function has nonnegative coefficients after the linear term is removed. RP uses that fact to prove the complete Wells mixed-moment criterion, including unequal odd indices and the unbounded-tail limit:
\[
 \operatorname{Law}(\sqrt{c_t}\,\varepsilon)\preceq_{\rm W}\rho_{t,q},
 \qquad \varepsilon\in\{-1,1\}\text{ symmetric}.
 \tag{B8.6}
\]
The radius is optimal within constant-radius Bernoulli lower comparisons, by the variance condition.

At \(q=t+6\beta\), this gives all finite nonnegative monomial comparisons and
\[
 m_{\rm sp}(t,\beta)\ge
 \sqrt{c_t}\,m_I^+(\beta c_t).
 \tag{B8.7}
\]
Consequently, for all sufficiently large \(t\),
\[
 \beta_{\rm sp}(t)\le
 \frac{\beta_c t}{t+1-6\beta_c},
 \qquad
 \limsup_{t\to\infty}\beta_{\rm sp}(t)\le\beta_c.
 \tag{B8.8}
\]
No numerical value of \(\beta_c\) is used.

RP also proves return to the original critical local sign law. For the specified exhaustion it retains the improved \(O(|\Lambda_R|/t)\) radial error plus the original Ising boundary magnetization sum. For any translation-invariant zero-field radial DLR state with finite second moment, a separate conditional-radius proof gives the weaker but state-uniform \(O(|\Lambda_{R+1}|/\sqrt t)\) error plus the same boundary influence. The latter yields
\[
 m_{\rm sp}(t,\beta_c)\longrightarrow0.
\]
This statement alone does not exclude positive magnetization at every finite \(t\), and by itself does not prove the lower limit of B8.8.

**Complete proof and review:** [RP1–RP45](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-phase.md), [nonauthor RP review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-radial-phase.md).

## 4. GW: An exact Gaussian–Bernoulli upper comparison closes the missing side

### 4.1 The one-site theorem

Write \(\lambda_{a,q}\) for the law of \(a\varepsilon+q^{-1/2}Z\), where \(Z\) is standard Gaussian and independent of \(\varepsilon\). For every real \(t\ge0\), \(q>0\), the full one-site Wells order is characterized by
\[
 \boxed{\quad
 \rho_{t,q}\preceq_{\rm W}\lambda_{a,q}
 \quad\Longleftrightarrow\quad qa^2\ge t .
 \quad}
 \tag{B8.9}
\]
The order means that independent \(X\) from the upper measure and \(Y\) from the lower measure obey
\(E(X+Y)^n(X-Y)^m\ge0\) for every pair of nonnegative integers. At the minimal amplitude \(a^2=t/q\), both laws have variance \((t+1)/q\). Combining RP and GW gives the exact comparison sandwich
\[
 \operatorname{Law}\!\left(\sqrt{\frac{t+1}{q}}\varepsilon\right)
 \preceq_{\rm W}\rho_{t,q}
 \preceq_{\rm W}
 \operatorname{Law}\!\left(\sqrt{\frac t q}\varepsilon+\frac Z{\sqrt q}\right).
 \tag{B8.10}
\]
The added Gaussian is retained in the upper bound; treating it as zero would fail the full order.

The proof is not an appeal to just the first few moments. Set \(U=X^2,V=Y^2\), \(c=2/q\), \(\alpha=1/2\), \(\theta=qa^2/2\), and \(b_0=(t+1)/2\). Then
\[
 Ee^{zU}=(1-cz)^{-\alpha}
          \exp\!\left[\frac{\theta cz}{1-cz}\right],
 \qquad
 Ee^{zV}=(1-cz)^{-b_0}.
\]
Assume now that \(\theta\ge t/2\), equivalently \(qa^2\ge t\). The essential cone is
\[
 E(U-V)^r(U+V)^\ell(UV)^p\ge0,
 \qquad r,\ell,p\in\mathbb N_0.
 \tag{B8.11}
\]
For the noncentral factor \(f_\alpha\), differentiation yields a positive finite mixture
\[
 f_\alpha^{(p)}(z)
 =c^p\sum_{j=0}^p
 \binom pj(\alpha+j)_{p-j}\theta^j f_{\alpha+p+j}(z).
\]
After tilting by \((UV)^p\), the joint log-MGF coefficient of total degree \(n\) with \(k\) copies of the difference variable has the sign of
\[
 \frac{\alpha+p+j+(-1)^k(b_0+p)}{n}+\theta.
\]
For odd \(k\) this is \((j-t/2)/n+\theta\ge0\); for even \(k\) it is nonnegative as well. Exponentiating and mixing proves B8.11 at every order. The remaining odd-odd Wells expressions reduce to this cone; the other parity cases are automatic. Necessity in B8.9 is already the \(n=m=1\) variance condition.

The ordinary two-replica interaction expansion then transfers the order to every finite ferromagnetic pair model with row sum below \(q\). GW explicitly proves absolute integrability of that expansion for these unbounded measures. It does not borrow a compact-support comparison theorem without paying its tail assumption.

### 4.2 Integrating the comparison Gaussian produces a controlled Ising perturbation

Let \(J_H=\beta A_H\), \(q=t+6\beta\), and
\[
 \Sigma_H=(qI-J_H)^{-1},\qquad
 T_H=\sqrt{tq}\,\Sigma_H,\qquad
 K_H=tJ_H\Sigma_H .
\]
The diagonal of \(K_H\) is discarded in the Ising Hamiltonian. Completing the Gaussian square gives the upper model's exact source transform
\[
 E_{\rm upper}e^{z b\cdot\phi}
 =e^{z^2 b^T\Sigma_H b/2}
   M^I_{K_H}(zT_Hb).
 \tag{B8.12}
\]
This is a representation of the comparison model, not an identity for the radial law \(\rho_{t,q}\) itself.

The Neumann expansion has a reduced first nearest-neighbor term and positive higher-walk terms. In entrywise order,
\[
 K_H^{\rm off}\le J_H+\Delta_H,\qquad
 \sup_x\sum_y(\Delta_H)_{xy}
 \le d_{\beta,t}:=\frac{36\beta^2}{t+6\beta}.
 \tag{B8.13}
\]
The estimate is uniform in the containing set. Also
\(\|\Sigma_H\|\le1/t\) and \(\|T_H\|\le\sqrt{q/t}\), with corresponding row-sum bounds.

To pay B8.13 against the original model, GW proves a finite maximum-row susceptibility inequality. If an initial Ising interaction has covariance row sum at most \(C\), and a positive added coupling has row sum at most \(d\), then the upper right Dini derivative of the interpolated maximum obeys
\[
 D^+R(s)\le dR(s)^2,\qquad
 R(1)\le\frac{C}{1-dC}\quad(dC<1).
 \tag{B8.14}
\]
This uses the classical four-point current inequality; GW supplies its finite switching and pairing proof, including repeated labels. There is no translation-invariance assumption on the finite graph, and no hidden second copy of an unordered-edge sum.

### 4.3 The actual subcritical pressure bound

For every fixed original \(\beta<\beta_c\), the original Ising susceptibility
\[
 \chi_\beta=\sum_x\langle\sigma_0\sigma_x\rangle_\beta^+
\]
is finite by the sharpness theorem, with conventions checked against the primary source. Finite free correlations are bounded by this plus-state susceptibility. For
\(d_{\beta,t}\chi_\beta<1\), set
\[
 C_{\beta,t}=\frac{\chi_\beta}{1-d_{\beta,t}\chi_\beta},\qquad
 L_{\beta,t}=\frac1t+\frac{t+6\beta}{t}\,C_{\beta,t}.
\]
Combining the full Wells comparison, B8.12, and the Ising pairing inequality gives, uniformly in finite \(H\), for every real source vector \(b\) and every complex \(z\),
\[
 \left|E_{\nu_{t,\beta,H,0}}e^{z b\cdot\phi}\right|
 \le\exp\!\left(\frac{|z|^2L_{\beta,t}\|b\|_2^2}{2}\right).
 \tag{B8.15}
\]
Signed \(b\) is handled by coefficientwise GKS even-moment positivity before the upper comparison; an entrywise positive-source inequality is not mistaken for a signed quadratic-form order.

In particular,
\[
 0\le p_{t,\beta}(h)-p_{t,\beta}(0)
 \le \frac12 L_{\beta,t}h^2.
 \tag{B8.16}
\]
RP's independently proved magnetic-pressure identity B8.4 now gives
\(m_{\rm sp}(t,\beta)=0\) for all sufficiently large real \(t\). The positivity set is an upper interval by RP, hence
\[
 \liminf_{t\to\infty}\beta_{\rm sp}(t)\ge\beta_c.
\]
Together with B8.8,
\[
 \boxed{\ \beta_{\rm sp}(t)\longrightarrow\beta_c
           \quad(t\to\infty,\ t\in\mathbb R).\ }
 \tag{B8.17}
\]
This is an actual phase-boundary conclusion for B8.1. It does not assert continuity of every radial transition, uniqueness of its critical state, or a critical exponent.

### 4.4 A quantitative strict-subcritical susceptibility limit

Let \(\chi_{\rm rad}(t,\beta)\) denote the susceptibility of RP's zero-field exhaustion. For the same fixed \(\beta<\beta_c\), let \(c_t=(t+1)/(t+6\beta)\). The lower comparison, the ordinary Ising temperature perturbation version of B8.14, and the upper model's entrywise covariance yield
\[
 \frac{c_t\chi_\beta}
 {1+6\beta(1-c_t)_+\chi_\beta}
 \ \le\ \chi_{\rm rad}(t,\beta)\
 \le\
 \frac1t+\frac{t+6\beta}{t}
       \frac{\chi_\beta}
       {1-36\beta^2\chi_\beta/(t+6\beta)}.
 \tag{B8.18}
\]
Both bounds approach the same original \(\chi_\beta\). Therefore
\[
 \boxed{\ \chi_{\rm rad}(t,\beta)=\chi_\beta+O_\beta(t^{-1})
 \quad\text{for each fixed }\beta<\beta_c.\ }
 \tag{B8.19}
\]
The constants are not uniform as \(\beta\uparrow\beta_c\). The decisive budget is \(\chi_\beta/t\); applying it at the original critical coupling would remove its hypothesis.

**Complete proof and review:** [GW1–GW38](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/gaussian-wells.md), [separate nonauthor GW review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-gaussian-wells.md). RP's review alone does not certify this new upper-comparison argument.

## 5. WC: The matching gap becomes an original-current connection probability

### 5.1 The exact folded law and its global cost

At \(t=2n\), each site has \(t\) distinct Gaussian copies. If the reference covariance is \(C\), write
\[
 K_{xy}=\frac{tC_{xy}}{\sqrt{C_{xx}C_{yy}}},
 \qquad
 \alpha_x=\frac{\sqrt t(Cb)_x}{\sqrt{C_{xx}}}.
\]
After removing internal same-site pairs, a folded configuration with edge counts \(m\), monomer counts \(u\), and even local degree \(r_x=d_m(x)+u_x\) has the exact weight
\[
 \prod_{x<y}\frac{K_{xy}^{m_{xy}}}{m_{xy}!}
 \prod_x\frac{(z\alpha_x)^{u_x}}{u_x!}
 \prod_x f_n(r_x),\qquad
 f_n(r)=\frac{(n)_{r/2}^{\rm falling}}{n^{r/2}},
 \tag{B8.20}
\]
up to the explicit source-free same-site normalization. If \(r>2n\), the factor is zero, and
\(1-f_n(r)\le r(r-2)/(4t)\).

The folded interaction has entrywise total error \(O(|H|/t)\) from the original nearest-neighbor coupling for both GC and PT. Factorial moment bounds for sourceless currents, combined with the loss bound for the factors \(f_n\), give
\[
 d_{\rm TV}(\text{folded vacuum current},
            \text{original Ising vacuum current})
 \le\min\{1,C_{\beta_c}|H|/t\}.
 \tag{B8.21}
\]

For two marked sources, normalization must also be paid. WC adds a ghost current with field proportional to the source and uses the actual radial variance to choose its scale. The event of exactly two ghost monomers has a positive probability bounded below uniformly in \(H,t,b\). Conditioning on that event produces the normalized ordered two-source law. This avoids dividing an absolute error by a potentially vanishing fixed-endpoint two-point function.

The resulting marked comparison has the same \(C_{\beta_c}|H|/t\) cost, uniformly over every nonzero positive source \(b\). Positivity is a hypothesis, not a convenience that can be removed by linearity.

### 5.2 Internal ports, trajectories, and the \(2/3\) factor

Overlay two colored matchings. At a site with even red and blue external-port counts \(r,s\), condition on their external copy-label sets being disjoint. Put \(D=r+s=2m\), \(N=t-D\). Under this condition a specified induced port pairing \(\pi\), with \(c_\pi\) cross-color pairs, has exact count
\[
 N!\,[z^{N-c_\pi}](1-z^2)^{-m-1/2}.
 \tag{B8.22}
\]
The label-collision error and this coefficient formula show that the internal pairing approaches the uniform pairing of all external ports, with TV error at most
\(\min\{1,CD^2/t\}\). With two red and two blue ports and the same disjoint-label condition, the exact cross probability is
\[
 \frac{2(t-4)}{3(t-3)}\longrightarrow\frac23.
\]
A vertex with many ports is paired; it is not automatically declared one connected junction.

After averaging the admissible endpoint color partitions, a GF(2) edge-coloring count proves that crossed terminal trajectories have probability
\[
 \frac23\,\mathbf P^{b,b}_{J_H}(\mathcal C_4),
\]
where \(\mathcal C_4\) means that all four ordered source occurrences are connected in the union of two original Ising currents. Repeated terminal labels are included through parity and occurrence bookkeeping. This identity is not claimed conditionally on an arbitrary fixed coloring of the currents.

If the matching polynomial is \(a_0+a_1z^2+a_2z^4+\cdots\), WC proves
\[
 \left|
 \frac{a_1^2-2a_0a_2}{a_1^2}
 -\frac23\,\mathbf P^{b,b}_{J_H}(\mathcal C_4)
 \right|
 \le\min\{1,C_{\beta_c}|H|/t\}.
 \tag{B8.23}
\]
The previously reviewed exact Gaussian-fraction formula and the classical original-current fourth-cumulant identity then give
\[
 \boxed{\quad
 |D_{t,H}(b)-D^I_H(b)|
 \le3\min\{1,C_{\beta_c}|H|/t\}.
 \quad}
 \tag{B8.24}
\]
The constants are uniform over positive \(b\). This pays a growing-box variance-normalized fourth-deficit endpoint whenever the even \(t\) is much larger than \(|H|\). It does not produce a positive value for that deficit.

### 5.3 An exact physical-edge lift requires both walks and loops

A dense covariance edge of the copy graph can be expanded into a nearest-neighbor walk. Let \(Q=\operatorname{diag}(q_x)-J\) and \(T=\operatorname{diag}(q_x)^{-1/2}J\operatorname{diag}(q_x)^{-1/2}\). Each covariance edge is expanded using its normalized Neumann-walk weights; zero-length walks are retained when appropriate. Independently add a rooted oriented loop soup with intensity
\[
 \frac1{2\ell}\prod_{\text{steps of a loop}}T_{xy}.
\]
The determinant factor supplied by those loops is necessary. Without it, the field's covariance-normalization determinant is missing.

WC verifies by a full edge-variable generating function that the total physical-edge multiplicities have exactly the native radial current law
\[
 \mathbf1_{\{\partial k=\varnothing\}}
 \prod_e\frac{J_e^{k_e}}{k_e!}
 \prod_x E_{\rho_{t,q_x}}|\phi_x|^{d_k(x)}
\]
after normalization. These native vertex weights involve rising Gamma moments; they are different from the falling-capacity factors in B8.20.

If \(S\) is fixed and all edges incident to \(S\) are observed, the probability that a length-at-least-two lifted edge affects that observation is at most \(C|S|/t\). The independent-loop contribution is \(O(|S|/t^2)\). The proof counts visits using both row and column walk sums and pays the pair-deleted Wick ratio through a conditional inverse-square radius moment. Hence
\[
 d_{\rm TV}\bigl(
 \text{raw folded current}|_S,\,
 \text{native lifted current}|_S
 \bigr)\le\min\{1,C_{\beta_c}|S|/t\}.
 \tag{B8.25}
\]
There is no factor of the containing volume in this estimate.

For the native radial current, all sufficiently large real \(t\) are allowed. The local hard-endpoint result, together with uniform exponential-square integrability for the unbounded edge insertions, proves that along any joint \(t\to\infty,H\uparrow\mathbb Z^3\), its law on a fixed finite edge set converges in TV to the original free critical Ising current. There is no required rate relation between \(t\) and \(H\) for this fixed-edge statement.

A macroscopic connection event does not belong to a fixed finite edge set. Thus B8.25 cannot replace the \(|H|/t\) payment in B8.23–B8.24 or prove convergence of critical long connections by itself.

### 5.4 The remaining native amplitude

Take the actual positive source
\[
 b_{H,N}(x)=\mathbf1_H(x)e^{-|x|^2/(2N^2)},\qquad N\ge1\text{ real}.
\]
WC identifies the next unresolved estimate as
\[
 \boxed{\quad
 \liminf_{N\to\infty}\liminf_{H\uparrow\mathbb Z^3}
 \mathbf P^{b_{H,N},b_{H,N}}_{J_H}(\mathcal C_4)>0 .
 \quad}
 \tag{B8.26}
\]
At fixed \(N\), the outer-volume limit of this probability is \(D_N/2\) for the original variance-one Gaussian Ising source. This follows from the finite cumulant identity and the source/moment volume limit; no unproved infinite-connectivity continuity theorem is substituted. The remaining positive lower bound is precisely the original-model content still missing from this route.

**Complete proof and review:** [WC1–WC45](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/matching-currents.md), [complete nonauthor WC review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-matching-currents.md).

## 6. MC: A logarithmic nonlocal coefficient with a positive resolvent density

Let
\[
 G_m(z)=\frac1{\beta_c}\int_{[-\pi,\pi]^3}
       \frac{e^{ik\cdot z}}{q(k)+m^2}\frac{dk}{(2\pi)^3},
 \quad q(k)=2\sum_j(1-\cos k_j),\quad g_m=G_m(0),\quad g=G_0(0).
\]
The positive off-diagonal kernel of the matrix \(M\) in the finite RC formula is displayed below; the precision curvature itself has off-diagonal kernel \(-w_m\):
\[
 w_m(z)=\frac2{g_m}
 \left[\frac{\arcsin(G_m(z)/g_m)}
              {\sqrt{1-(G_m(z)/g_m)^2}}
       -\frac{G_m(z)}{g_m}\right],\qquad z\ne0 .
\]
MC proves a mass-uniform lattice Yukawa estimate and extracts its cube:
\[
 \left|G_m(z)-\frac{e^{-m|z|}}{4\pi\beta_c|z|}\right|
 \le C|z|^{-2},\qquad
 w_m(z)=\frac{e^{-3m|z|}}{48\pi^3\beta_c^3g_m^4|z|^3}
          +e_m(z),\quad |e_m(z)|\le C|z|^{-4}.
 \tag{B8.27}
\]
The remainder converges in \(\ell^1\) as \(m\downarrow0\). Consequently the local row-sum jet has a genuine finite part,
\[
 \eta_m^{\rm row}=a_\beta\log(1/m)+b_\beta+o(1),
 \qquad a_\beta=\frac1{12\pi^2\beta_c^3g^4},
\]
with \(b_\beta\) given by explicitly convergent lattice sums and integrals.

For the row-subtracted symbol \(\psi_m(k)=\sum_{z\ne0}w_m(z)(1-\cos(k\cdot z))\),
\[
 \sup_{|\xi|\le R}|\psi_m(m\xi)-a_\beta I(|\xi|)|\le C_Rm,
 \quad
 I(u)=\frac12\log(1+u^2/9)-1+\frac3u\arctan(u/3),\quad I(0)=0.
 \tag{B8.28}
\]
Its spectral structure is explicit:
\[
 F(s):=I(\sqrt s)
 =\int_9^\infty\frac{s}{s+r}
          \frac{1-3/\sqrt r}{2r}\,dr .
 \tag{B8.29}
\]
The associated Lévy density is completely monotone, proving that \(F\) is a complete Bernstein function. The same positive resolvent formula directly gives finite-dimensional operator monotonicity. These are properties of the limiting curvature coefficient, not a Källén–Lehmann theorem for an interacting scaling field.

For each fixed nonzero lattice momentum,
\[
 \psi_m(k)=a_\beta\log(1/m)+b(k)+o(1).
\]
Thus no scalar local second jet can keep both the zero and that fixed nonzero momentum coefficients bounded as \(m\downarrow0\). Rescaled momentum in B8.28 and fixed lattice momentum are different limits.

The full-momentum covariance integral also yields the finite difference
\[
 \eta_m^{\rm row}-\eta_m^{\rm var}\longrightarrow a_\beta\log(4/3),
 \qquad
 P^{(2)}_{m,\eta_m^{\rm var}}(m\xi)
 \longrightarrow a_\beta[I(|\xi|)-\log(4/3)].
 \tag{B8.30}
\]
**This matched multiplier and the \(\log(4/3)\) difference were already proved in Ising 3.3.6 B15's RV manuscript.** MC's author and its nonauthor reviewer independently obtained and then fully read that immutable proof and its complete review, checked the opposite symbol convention, and credited the overlap. The result is retained as a checked independent derivation, not counted as a new discovery. Relative to that specific RV manuscript, the additional MC statements are the uniform spatial remainder and \(O_R(m)\) crossover rate, the explicit local finite part, the fixed-lattice-momentum obstruction, and the positive resolvent representation. No literature-wide priority claim is made.

MC also identifies why a compact-momentum calculation would be insufficient: the \(\ell^1\) spatial error must first be integrated in the original momentum variable, contributing \(O(m\log(1/m))\). The tempting rescaled majorant \(|\xi|/(1+|\xi|^2)^2\) is not integrable in dimension three. The leading logarithmic term has a separate integrable majorant.

All these conclusions have the order
\[
 \text{finite radial derivatives}\ \longrightarrow\
 H\uparrow\mathbb Z^3\text{ at fixed }m>0\
 \longrightarrow\ m\downarrow0.
\]
No uniform positive-parameter Taylor remainder, critical intermediate Gibbs law, or exchange with hard pinning has been proved.

**Complete proof and review:** [MC1–MC36](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/massive-curvature.md), [complete nonauthor MC review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-massive-curvature.md). The checked equal-status peer is [RV at the intake commit](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-radial-matched-source.md), with its [complete review](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch15-radial-matched-source-review.md).

## 7. What was tested, repaired, stopped, or not adopted

The useful candidate selection was driven by the actual missing estimates.

- **A crude high-temperature contraction could not locate the Ising boundary.** RP's exact contraction stops at \(\beta<1/6\). It constructs a phase region but cannot approach every original \(\beta<\beta_c\). GW instead pays a small added interaction against the actual finite \(\chi_\beta\), and uses the pressure to remove the first-order ambiguity.
- **Lower Wells comparison alone was insufficient.** It proved only B8.8. The smallness of \(m_{\rm sp}(t,\beta_c)\) was also insufficient. GW supplies the missing eventual absence at each fixed strictly subcritical original coupling.
- **A naive one-dimensional difference-moment argument was insufficient.** Wells order needs unequal odd mixed indices. GW retains the power-tilted noncentral Gamma mixture and the full three-factor cone B8.11.
- **Direct rare-endpoint conditioning was not used.** A TV error divided by a far-separated two-point function can lose uniformity. WC's ghost two-monomer event has a uniform positive probability after actual variance normalization. A root-suggested alternative source-flip/coth estimate was not used in the final proof.
- **Dense covariance edges were not treated as physical edges.** WC uses explicit nearest-neighbor walks and an independent loop factor. Its finite check includes four exact cases witnessing failure when that loop factor is omitted.
- **Coefficient positivity did not become an amplitude lower bound.** Neither the uniform port-pairing limit nor the vanishing explicit Gaussian variance fraction supplies B8.26.
- **Scalar subtraction did not become full covariance matching.** MC's positive nonlocal coefficient survives and has a fixed-momentum obstruction. No positive-time statement is inferred from its sign.
- **Continuous-coordinate Lee–Yang was not restored.** The prior exact non-even-parameter obstruction remains. The GW comparison succeeds through the mixed-moment order without claiming that the radial law itself has only imaginary zeros.

There was one mathematical-manuscript typography repair: RP10 had two missing ASCII plus signs in its Ward formula. Exactly those two bytes were restored. The author handoff preserves the complete original frozen text, old and new identities, and the exact reversible difference; the independent reviewer confirmed that no other mathematical bytes changed. Its checker and output were not rerun or edited.

There was one new-checker environment failure. The first GW invocation finished all scalar assertions and then raised ModuleNotFoundError on importing Sympy in the matrix stage. Its complete source, traceback, and initial source identity are preserved in [gaussian_wells-first-run.json](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/gaussian_wells-first-run.json). No mathematical assertion failed. The scalar count of **16,221** is reconstructed from the preserved fixed loop ranges and the observed post-scalar traceback; it was not printed before the failure. The dependency was replaced by exact standard-library Fraction elimination, and only the remaining **102** matrix and budget cases were resumed. The unchanged scalar prefix was hash-verified. Thus the final **16,323** cases were completed in two invocations with nonoverlapping mathematical stages, not by rerunning the scalar checks.

MC, RP and WC each executed their new exact checker once. Independent reviewers statically read code and saved outputs and checked artifact identities; they did not rerun those mathematical programs. The new scripts calibrate finite algebra, not thermodynamic conclusions. No old checker, broad numerical scan, critical-coupling fit, or exponent fit was executed.

## 8. Sources, credit, and complete nonauthor review

The primary comparisons have classical antecedents, credited in the manuscripts.

| Source or dependency | What was actually used and checked |
| --- | --- |
| Fröhlich–Simon–Spencer, [original scan](https://math.caltech.edu/SimonPapers/65.pdf) | RP's actual finite Gaussian domination and infrared estimate. The adopted theorem and proof sections, including the moment assumptions and constants, were read; the nonauthor reviewer also checked the scan images. Compact truncation is supplied in RP before applying the theorem. |
| Madrid–Simon–Wells, [arXiv:2201.10128](https://arxiv.org/abs/2201.10128) | The full mixed-moment Wells criterion and comparison framework. Relevant sections and proof assumptions were read. RP and GW supply their own Gamma/noncentral-Gamma positivity and unbounded-tail transfers. |
| Duminil-Copin–Tassion, [arXiv:1502.03050](https://arxiv.org/abs/1502.03050) | The original Ising sharpness statement, especially finiteness of plus susceptibility at every fixed \(\beta<\beta_c\), and the adopted finite-susceptibility argument. The local coupling convention is checked. No critical exponent is assumed. |
| Lawler's walk/loop notes and Lupu–Werner's current-loop paper | WC's context for the determinant and path/loop connection. Author and reviewer read the specified original definition and proof sections; the exact radial lift in WC is proved directly by the full generating function. No infinite-volume loop-cluster theorem is silently imported. |
| Deng–Schilling, [arXiv:1606.04610v2](https://arxiv.org/abs/1606.04610) | Only the definition of a complete Bernstein function through its completely monotone Lévy density. MC proves the explicit representation and the needed operator consequence directly. |
| Previously reviewed own RC, RE, RM, GC and PT manuscripts | Their actual finite formulas, specified local endpoint statements, and quantitative restrictions. The complete used manuscripts or the exact adopted proof sections and corresponding reviews were read as recorded in the individual handoffs. Prior conclusions were not revalidated without a new issue. |
| Ising 3.3.6 B15 RV and its complete review | Complete immutable proof and review were read by MC's author and nonauthor reviewer; the exact matched-symbol overlap is disclosed in Section 6. Peer Gaussian-source conclusions are not added to MC's theorem list. |

The source ledger distinguishes every reader's actual scope. Root fully read the new four mathematical manuscripts for assembly, but is a contributor or author across these branches and supplies no independent PASS vote. Root fully read the three initial peer reports from 3.3.9 B09, 3.3.8 B08, and 3.3.6 B15 for orientation. Apart from the separately checked RV comparison, those reports' underlying new proofs were not adopted. Later incoming commit metadata was used for concurrency awareness, not as mathematical premises.

The review assignments are independent of the relevant manuscript's authorship:

| Manuscript | Author and disclosed contribution | Complete nonauthor review |
| --- | --- | --- |
| RP1–RP45 | radial_phase008; earlier one-site/Ward discussion with root is disclosed | massive_curvature008, [RP review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-radial-phase.md) |
| GW1–GW38 | root; radial_phase008 independently checked the candidate algebra and flagged the pressure issue while it was being developed | massive_curvature008, [separate GW review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-gaussian-wells.md) |
| WC1–WC45 | matching_currents008; root's parallel contribution to the folded-first then walk/loop strategy is disclosed | radial_phase008, [WC review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-matching-currents.md) |
| MC1–MC36 | massive_curvature008; initial mechanism discussion with root is disclosed | matching_currents008, [MC review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/review-massive-curvature.md) |

A fresh researcher, batch008_audit, was not involved in forming these proofs and reviews the final report, ledger, manifest and index as a separate synthesis task. Reviewing an author's handoff or receiving a PASS message is not counted as an additional independent mathematical certification. These are internal nonauthor analytic reviews, not external peer review.

Frozen author headings that say “awaiting review” remain as historical author-freeze states. Final adoption is bound by the actual separate reviews and exact artifact hashes; the author manuscripts are not rewritten merely to update their headers.

## 9. Research allocation after this batch

The main priority is now B8.26 in the original critical double-current law. WC supplies a paid bridge from the matching polynomial, so further finite enumeration of the already proved \(2/3\) factor would not address the missing mechanism. A useful next estimate would control the probability that two source-biased current connections join at the source scale, with constants that remain positive as the real scale grows. Any exploration through trajectory intersection, capacity, or a multi-scale decomposition must retain the original current law and its source bias.

The radial phase route now has a legitimate thermodynamic family and a boundary returning to \(\beta_c\). Its next task is a critical-scale estimate along or near \(\beta_{\rm sp}(t)\), not another proof of fixed-cylinder endpoint convergence. In particular, B8.19 ceases to pay as the original susceptibility diverges. A successful refinement must replace that cost with a spatial estimate and then control normalized fourth moments or the signed fourth-response integral. Phase-boundary convergence alone does not identify the critical intermediate field.

The MC coefficient calculation suggests a formal joint regime with radial parameter of order \(m\), since the unperturbed small-momentum precision is \(O(m^2)\) while the second response has a nonzero \(O(1)\) crossover. It remains a candidate. Its concrete missing theorem is a positive-parameter construction and a uniform remainder in that regime. The divergence of local jets and the distinction between row and variance subtraction must be retained.

The earlier dynamic, FK compensation, finite-source, and Ward/contact routes remain available in their recorded scopes. They are not discarded by these new radial comparisons, and they are not silently combined as if their configuration laws agreed. Fresh effort should buy an original-model spatial or scale estimate, not duplicate already settled finite algebra.

## 10. Full-goal status and publication boundary

| Original requirement | Contribution of this batch | Remaining obligation |
| --- | --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and fixed \(c>0\) | The original coupling is recovered at the auxiliary magnetic phase boundary | Neither exponent nor pure-power amplitude is selected |
| No-subsequence law convergence on all real meshes in \(\mathcal S'\) | Genuine radial thermodynamics and joint fixed-edge current return | No critical spin-field law convergence theorem |
| Every real Schwartz mixed moment | All-source subcritical Gaussian bounds, and positive-source finite critical fourth-deficit transfer | No full critical mixed-moment limit |
| Non-Gaussianity | Exact original-current interface B8.23–B8.26 | A scale-uniform positive original fourth-deficit gap is unproved |
| Full OS axioms, including clustering | Carefully scoped finite reflection/infrared input and positive coefficient resolvent | No full critical field with all OS properties constructed |
| Smooth off-diagonal kernels and normalized power two-point function | Explicit auxiliary Gaussian-curvature crossover | No original limiting kernels or normalized exponent |
| Full Möbius covariance, including special conformal maps | No new conformal identification theorem | Entire required conformal covariance remains open |

Publication is restricted to the declared own-unit files. The preparation tree and exact predecessor identities are recorded in the manifest. At mutation time, the selected files must be overlaid on the then-current complete main tree; every undeclared non-tree path, type, mode and blob is preserved. Main advances only by a non-force expected-parent update. The resulting complete tree and every published UTF-8 file must be read back. Concurrent paths and the two pre-existing local caches remain untouched.

The user-authorized AI Forum is used only after rereading its README and only for a substantive update linking the actual published results. Its real comment and publication identities belong in the subsequent publication receipt, not in an invented pre-publication claim.

