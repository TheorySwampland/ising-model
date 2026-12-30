# Independent vertex dilution: all moments, critical normalization and a zero field limit

**Ising 3.3.7 / batch 028 / IDF. Author v1, 2026-10-12 UTC. Mathematical contributors: root, peer032 and audit_response. Peer032 wrote this object; root proposed its comparison, critical shell and field targets; audit_response supplied primary-source and formation checks described in §11. No new independent review or author acceptance is pre-recorded. Original problem OPEN.**

The experiment here first samples an external iid vertex set and then samples its own normalized canonical free Ising state. For every fixed retention probability below one, its complete Gaussian-source reading, normalized by the original critical full-lattice variance, tends to zero in every finite \(L^p\), with rate \(O_q(R^{-1/2})\). With the original fixed coefficient \(c a^{3-\Delta}\), its entire random distribution tends to zero in probability in the strong tempered-distribution topology whenever \(\Delta<3/2\), with all Schwartz mixed moments. Neither conclusion assumes H2, the Gaussian branch G, or a small critical fourth cumulant.

The six-half-edge construction and normalized tangent comparison originate in unit 3.3.10's IID2. We prove their all-even extension below, credit the existing Wick and CDG inputs, and retain every environment's actual variance. The exact annealed fourth-cumulant identity then specifies when the already known Gaussian-mixture conclusion reduces to a single Gaussian. These are conclusions about the specified external experiment; the original critical field and the actual FCS compensated exterior are different laws.

## 1. Actual laws, masks and a measurable common experiment

Let \(E\) be the unordered nearest-neighbor edges of \(\mathbb Z^3\). The interaction coefficient of each present edge is \(\beta\), without another factor of two. The finite free, zero-field probability is
\[
 \mu_{\Lambda,J}^{\mathrm f}(\sigma)
 =\frac{\exp\{\sum_{\{x,y\}\in E(\Lambda)}J_{\{x,y\}}\sigma_x\sigma_y\}}
 {\sum_{\tau\in\{-1,1\}^{\Lambda}}
       \exp\{\sum_{\{x,y\}\in E(\Lambda)}J_{\{x,y\}}\tau_x\tau_y\}}.
 \tag{IDF1}
\]
Write \(\mu_\beta^{\mathrm f}\) for the canonical increasing free-exhaustion limit when every \(J_e=\beta\), and \(\mu_*=\mu_{\beta_c}^{\mathrm f}\) for the original prescribed critical state. Here \(\beta_c\) is the original ferromagnetic critical parameter, equivalently the threshold of positive plus-state magnetization. We use \(0<\beta_c<\infty\) for this model and do not need equality of its critical free and plus states.

Let \(\lambda_q\) be the product law of retention indicators \(\eta_x\in\{0,1\}\), with success probability \(q\in[0,1]\), and \(D=\{x:\eta_x=1\}\). Conditional on \(\eta\), use the canonical free state with
\[
 J_e^\eta=\beta\eta_x\eta_y,\qquad
 U_{w,D}=\sum_x w_x\eta_x\sigma_x,\qquad
 \mathbb P_{\beta,q}(d\eta,d\sigma)
       =\lambda_q(d\eta)\mu_{J^\eta}^{\mathrm f}(d\sigma).
 \tag{IDF2}
\]
Equivalently the observed spins have the induced-graph canonical free law on \(D\); the zero-source deleted spins are isolated and integrate out. Each conditional Gibbs law is normalized before the environment is averaged. In particular, this is not a ratio of averaged partition functions and not the restriction of a sampled original critical configuration to an independent set.

For any fixed countable nonnegative coupling field, finite even spin products increase along free exhaustions by GKS and remain bounded by one; odd products vanish. Finite Walsh inversion gives consistent limiting cylinder probabilities. For \(J^\eta\), each approximating probability is measurable in finitely many retention indicators, so the limiting kernel in IDF2 is measurable. This supplies the actual joint law, including disconnected or infinite induced domains, without a uniqueness assertion about every Gibbs state of those domains.

At a fixed \(q\), one can sample this single pair \((\eta,\sigma)\) and define every source scale and every positive real mesh on it. We write \(\mathbb E_{\beta,q}\) for this joint expectation and \(\mathbb E_{\lambda_q}\) for the environment expectation. Every conditional and annealed source is centered by spin-flip symmetry.

## 2. The all-even iid comparison, with repeated activity retained

Fix \(0\le\beta\le\beta_c\), a deterministic \(w\in\ell^1_+(\mathbb Z^3)\), and an integer \(k\ge1\). Introduce independent half-edge indicators \(H_{x,y}\) on every ordered nearest-neighbor pair, each with success probability \(q^{1/6}\), and set
\[
 \eta_x=\prod_{y\sim x}H_{x,y},\qquad
 B_{\{x,y\}}=H_{x,y}H_{y,x}.
 \tag{IDF3}
\]
Distinct vertex products use disjoint groups of six variables, so their law is exactly \(\lambda_q\). Distinct edge products use disjoint pairs, so the \(B_e\) are iid with success probability \(p=q^{1/3}\). The two collections are coupled; independence between them is not asserted. Every induced edge of \(D\) is a retained \(B\)-edge. Sampling all six original half edges even at finite-box boundary vertices is essential.

On a finite free box, expand \((\sum_xw_x\eta_x\sigma_x)^{2k}\) over ordered physical labels. Its coefficients contain all factors \(\prod_{j=1}^{2k}\eta_{x_j}\). Even if a physical vertex occurs twice and its spin factors cancel, its activity factor remains \(\eta_x\), not one. First increase the couplings from the induced graph to the \(B\)-edge graph while retaining those masks; GKS increases every even spin-product expectation. Then increase the nonnegative source to the complete \(w\) on the box; first GKS makes every coefficient expectation nonnegative. Thus, pathwise in the half-edge sample,
\[
 \mu_{\beta,D\cap\Lambda}^{\mathrm f}
       U_{w,D\cap\Lambda}^{2k}
 \le
 \mu_{\beta B,E(\Lambda)}^{\mathrm f}
       \left(\sum_{x\in\Lambda}w_x\sigma_x\right)^{2k}.
 \tag{IDF4}
\]
This comparison includes all diagonal and repeated-label terms. It does not discard an isolated-site contribution on the right.

For the remaining bond average, let \(F=(\sum_{x\in\Lambda}w_x\sigma_x)^{2k}\) in a fixed finite graph. Remove a single edge \(e=\{i,j\}\), leaving all other interactions fixed, and denote the resulting normalized expectation by \(\mu_0\). Put
\[
 A=\mu_0F,\qquad B=\mu_0(F\sigma_i\sigma_j),\qquad
 r=\mu_0(\sigma_i\sigma_j).
 \tag{IDF5}
\]
GKS gives \(r\ge0\) and \(B-Ar=\operatorname{Cov}_{\mu_0}(F,\sigma_i\sigma_j)\ge0\). Indeed \(F\) is a nonnegative sum of spin monomials, and second GKS applies to each monomial after any coincident physical spins are reduced; constant monomials have zero covariance.

For the edge tangent \(t=\tanh J_e\), the normalized finite Gibbs formula gives
\[
 \mu_tF=\frac{A+tB}{1+tr},\qquad
 \frac{d}{dt}\mu_tF=\frac{B-Ar}{(1+tr)^2},\qquad
 \frac{d^2}{dt^2}\mu_tF
       =-\frac{2r(B-Ar)}{(1+tr)^3}\le0.
 \tag{IDF6}
\]
The factor \(\cosh J_e\) cancels within this one sample's numerator and denominator. This is separate concavity in \(t\), not joint concavity for arbitrarily correlated interactions.

The \(B\)-edge tangents are independent with means \(p\tanh\beta\). Conditional Jensen, one coordinate at a time, therefore bounds the averaged moment by its homogeneous value at
\[
 \beta_{\mathrm{eff}}(\beta,q)
       =\operatorname{atanh}(q^{1/3}\tanh\beta).
 \tag{IDF7}
\]
All intermediate tangent coordinates remain nonnegative and less than one, so IDF6 applies at each step. Independence is used only after IDF4 has removed the vertex mask and reduced the problem to the independent bond field.

Passing the fixed-source free limits as justified in §3 proves
\[
 \boxed{\quad
 \mathbb E_{\beta,q}U_{w,D}^{2k}
 \le \mu_{\beta_{\mathrm{eff}}}^{\mathrm f}U_w^{2k}
 \le (2k-1)!!\,V_{\beta_{\mathrm{eff}}}(w)^k,\qquad
 V_\gamma(w)=\mu_\gamma^{\mathrm f}U_w^2 .
 \quad}
 \tag{IDF8}
\]
The last inequality is the existing zero-field ferromagnetic Wick bound, with repeated labeled sites included. It follows by summing the nonnegative labeled pairing remainder in Defect WI, equivalently CDG6–9. It is an adopted input, not a consequence of the scalar Jensen calculation alone. The case \(k=1\) is the credited IID2 upper bound. At \(q=0\) the left side is zero while the homogeneous endpoint is the independent-spin law; at \(\beta=0\) the deleted and full independent-spin moments likewise need not be equal. At \(q=1\) the iid comparison is equality before the Wick bound.

## 3. Fixed-source limits and legitimate absolute-coefficient bounds

For a fixed \(\ell^1\) source of absolute mass \(W\), deleting a tail of absolute mass \(b\) changes its degree-\(n\) power by at most
\[
 \left|X^n-X_{\mathrm{tr}}^n\right|
       \le nW^{n-1}b.
 \tag{IDF9}
\]
This is the elementary factorization of a difference of powers, since both sums have absolute value at most \(W\). At fixed finite support, free-exhaustion convergence of each spin product passes every moment in IDF4–6. IDF9 then removes the source truncation uniformly in the environment and comparison graph. Moments are bounded by \(W^{2k}\), so dominated convergence passes their environment averages. These operations occur at fixed \(w\), fixed \(k\), and fixed \(R\) or \(a\) for moving sources; the scaling limit is taken afterwards.

For a deterministic complex profile \(v\in\ell^1(\mathbb Z^3;\mathbb C)\), expand \(k\) copies of its masked spin sum and \(k\) copies of its conjugate. Conditional even spin correlations are nonnegative. Taking absolute values of coefficients after this expectation expansion, then applying IDF8, gives
\[
 \mathbb E_{\beta,q}
       \left|\sum_xv_x\eta_x\sigma_x\right|^{2k}
 \le \mathbb E_{\beta,q}U_{|v|,D}^{2k}
 \le (2k-1)!!\,V_{\beta_{\mathrm{eff}}}(|v|)^k.
 \tag{IDF10}
\]
All sums are absolutely convergent at fixed profile. This also covers real signed profiles. It does not use a false pointwise bound by the spin sum with absolute source coefficients.

Odd conditional moments of every real source vanish. Consequently the absolutely convergent entire series, again first at fixed source, satisfies
\[
 \left|\mathbb E_{\beta,q}e^{zU_{v,D}}-1\right|
 \le \exp\!\left\{\frac{|z|^2}{2}
                    V_{\beta_{\mathrm{eff}}}(|v|)\right\}-1
 \quad(z\in\mathbb C,\ v\text{ real}).
 \tag{IDF11}
\]
The coefficient identity \((2k-1)!!/(2k)!=1/(2^k k!)\) sums the bound. The entire-transform statement does not require analytic continuation from real parameters.

## 4. Critical free shell mass from the primary sharpness theorem

Let \(G_\beta^{\mathrm f}(x)=\mu_\beta^{\mathrm f}(\sigma_0\sigma_x)\), \(G_\beta^+(x)\) be the plus-state two-point function, and \(\chi_\beta^{\mathrm f}=\sum_xG_\beta^{\mathrm f}(x)\). We use Duminil-Copin–Tassion, [A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf), Theorem 2.1(2) and the complete Lemma 2.7. For a finite \(S\ni0\), define
\[
 \phi_\beta(S)
 =\tanh\beta
   \sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
          \mu_{S,\beta}^{\mathrm f}(\sigma_0\sigma_x).
 \tag{IDF12}
\]
The lemma supplies, for every \(\beta>0\) and \(z\notin S\),
\[
 G_\beta^+(z)
 \le \tanh\beta
   \sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
       \mu_{S,\beta}^{\mathrm f}(\sigma_0\sigma_x)
       G_\beta^+(z-y).
 \tag{IDF13}
\]
Its inner factor has finite-volume free boundary conditions; its last factor and left side are the plus state. The primary proof uses the normalized backbone decomposition, first exits from \(S\), and the two-spin factor \(\tanh(\beta J_{xy})\). We do not replace its plus-state quantities by free-state quantities inside that lemma.

For completeness, its needed finite criterion gives the following direct implication. Define
\[
 \chi_n^+(\beta)
   =\sup_{\substack{A\subset\mathbb Z^3\\ |A|\le n}}
                  \sum_{z\in A}G_\beta^+(z)
   \le n.
 \]
Summing IDF13 for \(z\in A\setminus S\), bounding the terms inside \(S\) by \(|S|\), and translating the last factor gives
\[
 \chi_n^+(\beta)\le |S|+\phi_\beta(S)\chi_n^+(\beta).
 \quad
 \phi_\beta(S)<1\ \Longrightarrow\
 \chi_\beta^+\le\frac{|S|}{1-\phi_\beta(S)}<\infty.
 \tag{IDF14}
\]
The finite bound \(\chi_n^+\le n\) justifies the rearrangement before \(n\to\infty\).

If \(\phi_{\beta_c}(S)<1\), the finite-graph expectations and finite nearest-neighbor boundary sum in IDF12 are continuous in \(\beta\). Hence the same strict inequality holds at some \(\beta'>\beta_c\). But the definition of \(\beta_c\) and GKS imply \(m^+(\beta')>0\); FKG then gives \(G_{\beta'}^+(z)\ge m^+(\beta')^2\) for every \(z\), contradicting IDF14. Thus \(\phi_{\beta_c}(S)\ge1\).

Use the graph-distance ball \(B_n=\{x:|x|_1\le n\}\), \(n\ge1\). An edge leaving \(B_n\) starts on its exact \(n\)-shell, every vertex has at most six such edges, and finite free correlations are bounded by the infinite free correlations. Therefore
\[
 \boxed{\quad
 \sum_{|x|_1=n}G_{\beta_c}^{\mathrm f}(x)
       \ge \frac1{6\tanh\beta_c}\quad(n\ge1),
 \qquad \chi_{\beta_c}^{\mathrm f}=\infty .
 \quad}
 \tag{IDF15}
\]
The disjoint shells prove the last assertion. This argument does not use any critical plus/free identification or critical magnetization continuity.

For \(0<\gamma<\beta_c\), Theorem 2.1(2) gives finite \(\chi_\gamma^+\). GKS, first in a positive field and then in the zero-field limit, gives \(0\le G_\gamma^{\mathrm f}\le G_\gamma^+\), hence
\[
 \chi_\gamma^{\mathrm f}<\infty\quad(0<\gamma<\beta_c),
 \qquad \chi_0^{\mathrm f}=1.
 \tag{IDF16}
\]
No rate for this susceptibility as \(\gamma\uparrow\beta_c\) is claimed.

## 5. The full Gaussian source and its original variance

From now on the conditional induced model in IDF2 has \(\beta=\beta_c\). For every real \(R\ge1\), retain the complete deterministic source and original normalizer
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 N_R=\sum_xw_R(x)^2,\quad
 K_R(z)=\sum_xw_R(x)w_R(x+z),\quad
 V_R=\mu_*U_{w_R}^2=\sum_zG_{\beta_c}^{\mathrm f}(z)K_R(z).
 \tag{IDF17}
\]
All quantities are finite at each \(R\), and \(V_R\ge N_R>0\). The source is not cut at a radius depending on \(R\). Its infinite-source limits are those in §3.

By the elementary decreasing-Gaussian integral comparison,
\[
 N_R
 =\left(\sum_{n\in\mathbb Z}e^{-n^2/R^2}\right)^3
 \le(1+\sqrt\pi R)^3
 \le(1+\sqrt\pi)^3R^3.
 \tag{IDF18}
\]
If \(|z|_1\le\lfloor R\rfloor\), sum in \(K_R(z)\) only over \(|x|_\infty\le\lfloor R\rfloor\). There \(|x|^2\le3R^2\) and \(|x+z|^2\le12R^2\), so every product is at least \(e^{-15/2}\). There are at least \(R^3\) such vertices. Consequently, with the explicit positive constant
\[
 \gamma_0=\frac{e^{-15/2}}{(1+\sqrt\pi)^3},
 \qquad
 \frac{K_R(z)}{N_R}\ge\gamma_0
       \quad(|z|_1\le\lfloor R\rfloor).
 \]
Summing IDF15 over \(1\le n\le\lfloor R\rfloor\), and using \(\lfloor R\rfloor\ge R/2\), proves
\[
 \boxed{\quad
 \frac{V_R}{N_R}
       \ge\frac{\gamma_0 R}{12\tanh\beta_c}
       \qquad(R\ge1).
 \quad}
 \tag{IDF19}
\]
This lower bound holds at every positive real \(R\ge1\); it is not a Riemann-sum assertion along integer scales.

For fixed \(0\le q<1\), abbreviate
\[
 \beta_q=\operatorname{atanh}(q^{1/3}\tanh\beta_c)<\beta_c,\qquad
 a_R(q)=\frac{V_{\beta_q}(w_R)}{V_R},\qquad
 C_\beta=\frac{12\tanh\beta_c}{\gamma_0}.
 \]
Cauchy–Schwarz gives \(K_R(z)\le N_R\). The nonnegative two-point function and IDF16 then give \(V_{\beta_q}(w_R)\le\chi_{\beta_q}^{\mathrm f}N_R\). Coupling monotonicity also gives \(a_R(q)\le1\). Thus
\[
 \boxed{\quad
 0<a_R(q)\le
       \min\!\left\{1,\frac{C_\beta\chi_{\beta_q}^{\mathrm f}}R\right\}.
 \quad}
 \tag{IDF20}
\]
The right side uses the original free susceptibility at the strictly lower homogeneous coefficient, not a doubled folded coefficient or an effective temperature inferred from an unnormalized law.

## 6. All moments, entire transforms and the necessary retention boundary

In the actual joint law define
\[
 X_R=\frac{U_{w_R,D}}{\sqrt{V_R}},\qquad
 s_R(\eta)=\mu_{J^\eta}^{\mathrm f}X_R^2\in[0,1].
 \tag{IDF21}
\]
The range follows by coupling and nonnegative source monotonicity against the full critical reference. Applying IDF8 and conditional Jensen yields, for every integer \(k\ge1\),
\[
 \boxed{\quad
 \mathbb E_{\beta_c,q}|X_R|^{2k}
       \le(2k-1)!!\,a_R(q)^k,\qquad
 \mathbb E_{\lambda_q}s_R^k
       \le(2k-1)!!\,a_R(q)^k.
 \quad}
 \tag{IDF22}
\]
For the second inequality, \(s_R^k\le\mu_{J^\eta}^{\mathrm f}|X_R|^{2k}\) pointwise. It does not assert concentration merely from a bound on \(\mathbb E s_R\).

For every finite \(p\ge1\), choose an integer \(k\) with \(2k\ge p\). Lyapunov's inequality and IDF20–22 show
\[
 \|X_R\|_{L^p(\mathbb P_{\beta_c,q})}
 \le[(2k-1)!!]^{1/(2k)}\sqrt{a_R(q)}
 \le C_{p,q}R^{-1/2}.
 \tag{IDF23}
\]
Here \(q<1\) is fixed. The same exponent gives \(\|s_R\|_{L^k(\lambda_q)}=O_{k,q}(R^{-1})\). The constants need not stay bounded as \(q\uparrow1\).

IDF11, with this fixed original normalizer, also gives the full complex-plane estimate
\[
 \boxed{\quad
 \left|\mathbb E_{\beta_c,q}e^{zX_R}-1\right|
       \le e^{|z|^2a_R(q)/2}-1
       \quad(z\in\mathbb C).
 \quad}
 \tag{IDF24}
\]
It is locally uniform in \(z\), and tends to zero for fixed \(q<1\). No fourth-deficit hypothesis has been used in IDF19–24.

If \(q_R\) varies, the same bounds hold separately at each \(R\). For any \(q_0<1\) they are uniform whenever \(q_R\le q_0\), because GKS bounds \(\chi_{\beta_{q_R}}^{\mathrm f}\) by \(\chi_{\beta_{q_0}}^{\mathrm f}\). Therefore
\[
 \liminf_{R\to\infty}\mathbb E_{\lambda_{q_R}}s_R>0
       \quad\Longrightarrow\quad q_R\longrightarrow1.
 \tag{IDF25}
\]
Otherwise a sequence \(R_j\to\infty\) would retain \(q_{R_j}\le q_0<1\), contradicting IDF20 and IDF22 at \(k=1\). A mere positive limsup does not give this conclusion. No rate for \(1-q_R\), sufficiency of \(q_R\to1\), or theorem about normalization by each domain's intrinsic variance follows.

## 7. The fixed-coefficient iid field and a uniform lattice estimate

Fix \(0\le q<1\), a constant \(c>0\), and \(\Delta<3/2\). On the single joint law in §1, for every real \(a>0\) define the actual random distribution
\[
 \Psi_a=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}
                 \eta_x\sigma_x\,\delta_{ax}.
 \tag{IDF26}
\]
For each Schwartz test the sum is absolutely convergent for every configuration. This is the original pure-power coefficient, applied to the specified induced-free experiment; it is not the original \(\mu_*\) field sampled without dilution. The original proposed range \(1/2<\Delta<1\) lies strictly within the present range, but no original scaling dimension is established here.

Choose the deterministic smooth weight
\[
 \varrho(u)=(1+|u|^2)^{-2},\qquad P(u)=\varrho(u)^{-1}=(1+|u|^2)^2.
 \]
Although \(\varrho\) is not Schwartz, \(\sum_x\varrho(ax)<\infty\) for each \(a>0\), so its lattice source and all following atomic pairings are defined by \(\ell^1\) sums. For \(0<a\le1\), tile space by cubes \(C_{a,x}=ax+[-a/2,a/2)^3\). If \(u\in C_{a,x}\), then
\[
 1+|u|^2
 \le 1+2|ax|^2+2|u-ax|^2
 \le \tfrac52(1+|ax|^2).
 \]
It follows that
\[
 \boxed{\quad
 a^3\sum_x\varrho(ax)^2
 \le C_\varrho:=(5/2)^4\int_{\mathbb R^3}(1+|u|^2)^{-4}\,du<\infty
       \quad(0<a\le1).
 \quad}
 \tag{IDF27}
\]
The restriction \(a\le1\) is explicit; the left side would not have a uniform bound for arbitrarily large \(a\). Every positive real mesh approaching zero is included.

For any real or complex fixed Schwartz function \(f\), let \(M_f=\sup_u |f(u)|/\varrho(u)<\infty\). Nonnegative-kernel Cauchy–Schwarz, or summing translations of the source, gives for every nonnegative \(\ell^2\cap\ell^1\) profile \(v\)
\[
 V_{\beta_q}(v)
       =\sum_zG_{\beta_q}^{\mathrm f}(z)\sum_xv_xv_{x+z}
       \le\chi_{\beta_q}^{\mathrm f}\sum_xv_x^2.
 \tag{IDF28}
\]
IDF10, IDF27 and IDF28 consequently bound the \(2k\)-th absolute moment of \(\Psi_a(f)\) by
\[
 \mathbb E_{\beta_c,q}|\Psi_a(f)|^{2k}
 \le (2k-1)!!\,
       [c^2\chi_{\beta_q}^{\mathrm f}M_f^2 C_\varrho
          a^{3-2\Delta}]^k .
 \tag{IDF29}
\]
This is a comparison of expectations with absolute source coefficients; it is not a pointwise signed-spin estimate.

## 8. A measurable negative-Sobolev proof of strong \(\mathcal S'\) collapse

Use Fourier transform \(\widehat u(\xi)=\int e^{-i\xi\cdot v}\,u(dv)\) for finite measures, and the convention
\[
 \|u\|_{H^{-2}}^2
  =(2\pi)^{-3}\int_{\mathbb R^3}
             (1+|\xi|^2)^{-2}|\widehat u(\xi)|^2\,d\xi,\qquad
 I_2=(2\pi)^{-3}\int_{\mathbb R^3}(1+|\xi|^2)^{-2}\,d\xi<\infty .
 \tag{IDF30}
\]
The weighted field \(Y_a=\varrho\Psi_a\) is a finite signed measure for every configuration, hence belongs to \(H^{-2}\): its Fourier transform is bounded by its total variation, and \(I_2\) is finite in dimension three. The space \(H^{-2}\) is a separable Hilbert space.

Measurability is concrete. Finite partial sums of \(Y_a\) are measurable \(H^{-2}\)-valued functions of the countable spins and indicators. Since \(\|\delta_u\|_{H^{-2}}=\sqrt{I_2}\), their tails are bounded in norm by \(c a^{3-\Delta}\sqrt{I_2}\sum_{\text{tail}}\varrho(ax)\), tending to zero deterministically at fixed \(a\). Thus \(Y_a\) is strongly measurable. Moreover \(u\mapsto\delta_u\) is continuous in \(H^{-2}\), by dominated convergence in IDF30. On every compact interval of positive \(a\), the same atomic series converges uniformly in norm using the summable polynomial tail. This gives a jointly measurable \((a,\eta,\sigma)\mapsto Y_a\) and a continuous \(a\mapsto Y_a\) on \((0,\infty)\) for each configuration. It does not assert an almost-sure limit at zero.

At fixed \(\xi\), the Fourier coefficients have modulus \(c a^{3-\Delta}\varrho(ax)\). Define
\[
 b_a=c^2\chi_{\beta_q}^{\mathrm f}a^{6-2\Delta}
             \sum_x\varrho(ax)^2
       \le c^2\chi_{\beta_q}^{\mathrm f}C_\varrho a^{3-2\Delta}.
 \]
Expansion with \(k\) conjugate pairs, followed by IDF10 and IDF28, proves
\[
 \mathbb E_{\beta_c,q}|\widehat Y_a(\xi)|^{2k}
       \le(2k-1)!!\,b_a^k
       \quad(\xi\in\mathbb R^3,\ k\ge1).
 \tag{IDF31}
\]
In particular the complex phase bound is justified after expectation expansion; the spins have not been assumed independent or pointwise positive.

Normalize the Fourier weight in IDF30 by its finite mass \(I_2\). Jensen followed by Tonelli gives
\[
 \begin{aligned}
 \mathbb E_{\beta_c,q}\|Y_a\|_{H^{-2}}^{2k}
 &\le I_2^{\,k-1}(2\pi)^{-3}
       \int(1+|\xi|^2)^{-2}
                    \mathbb E_{\beta_c,q}|\widehat Y_a(\xi)|^{2k}\,d\xi\\
 &\le (2k-1)!!\,I_2^k b_a^k .
 \end{aligned}
 \tag{IDF32}
\]
All integrands in this step are nonnegative; each fixed-configuration norm is already finite, so no undefined difference of infinite expressions occurs. For any finite \(p\ge1\), choosing \(2k\ge p\) yields
\[
 \|Y_a\|_{L^p(\mathbb P_{\beta_c,q};H^{-2})}
       \le C_{p,q,c,\Delta}\,a^{3/2-\Delta}\longrightarrow0.
 \tag{IDF33}
\]
The same proof would work with any \(H^{-s}\), \(s>3/2\), replacing \(I_2\) by \(I_s\); no fractional regularity theorem is needed for the chosen \(s=2\).

Multiplication by \(P=\varrho^{-1}\) is a continuous map from \(H^{-2}\) into the strong dual \(\mathcal S'\). Indeed, for every bounded set \(\mathcal B\subset\mathcal S\),
\[
 p_{\mathcal B}(P u)
 :=\sup_{f\in\mathcal B}|\langle u,Pf\rangle|
 \le \|u\|_{H^{-2}}\,
       \sup_{f\in\mathcal B}\|Pf\|_{H^2}
 =:C_{\mathcal B}\|u\|_{H^{-2}},
 \qquad C_{\mathcal B}<\infty .
 \tag{IDF34}
\]
The finiteness follows because multiplication by a fixed polynomial is continuous on Schwartz space and its inclusion into \(H^2\) is continuous. The ordinary distributional identity \(P Y_a=\Psi_a\) holds term by term in the absolutely convergent Schwartz pairing.

Hence \(\Psi_a\) is a measurable strong-\(\mathcal S'\) random element, and every seminorm \(p_{\mathcal B}(\Psi_a)\) tends to zero in each finite \(L^p\), with rate \(O(a^{3/2-\Delta})\). A finite intersection of seminorm neighborhoods is controlled by IDF34 and the one Hilbert norm. Markov's inequality therefore proves
\[
 \boxed{\quad
 \Psi_a\longrightarrow0
 \text{ in probability in strong }\mathcal S',
 \quad\mathcal L(\Psi_a)\Longrightarrow\delta_0,
 \quad a\downarrow0\text{ through all positive real meshes}.
 \quad}
 \tag{IDF35}
\]
There is one actual joint law for all these meshes at fixed \(q\). For every \(n\ge1\) and fixed real Schwartz tests \(f_1,\ldots,f_n\), Hölder applied to IDF29 or IDF34 gives the stronger absolute estimate
\[
 \mathbb E_{\beta_c,q}\prod_{j=1}^n|\Psi_a(f_j)|
       \le C_{n,\mathbf f,q,c,\Delta}\,
                    a^{n(3/2-\Delta)}\longrightarrow0.
 \tag{IDF36}
\]
Thus every nonconstant Schwartz mixed moment tends to the corresponding zero-field moment; degree zero remains one. The zero field is obtained under the designated external iid law, without H2, G, a fourth-deficit assumption, or an original critical rate. We make no conclusion at \(\Delta=3/2\) from these upper bounds.

## 9. The exact annealed fourth cumulant and the old CDG mixture input

Retain the complete \(w_R,V_R\) of IDF17 and define the original critical standardized fourth deficit
\[
 \varepsilon_R
 =\frac{-\kappa_{4,\mu_*}(U_{w_R})}{V_R^2}
 =3-\mu_*\left(U_{w_R}/\sqrt{V_R}\right)^4\ge0.
 \]
At each environment, with \(X_R,s_R\) as in IDF21, set
\[
 d_{4,R}(\eta)
   =3s_R(\eta)^2-\mu_{J^\eta}^{\mathrm f}X_R^4.
 \quad
 \boxed{\ 0\le d_{4,R}(\eta)\le\varepsilon_R\ } .
 \tag{IDF37}
\]
The first inequality is the labeled Wick bound. The upper bound is the existing CDG10 order-four contraction: the masked profile is pointwise between zero and \(w_R/\sqrt{V_R}\), and \(J^\eta\le\beta_c\) on the same original edges. Repeated activity remains in that profile. This conclusion is pointwise for every complete environment, not only a typical set.

Since all conditional means are zero, direct disintegration gives
\[
 \boxed{\quad
 \kappa_4^{\mathrm{ann}}(X_R)
 =3\,\operatorname{Var}_{\lambda_q}(s_R)
       -\mathbb E_{\lambda_q}d_{4,R},
 \qquad
 3\operatorname{Var}(s_R)-\varepsilon_R
       \le\kappa_4^{\mathrm{ann}}(X_R)
       \le3\operatorname{Var}(s_R).
 \quad}
 \tag{IDF38}
\]
Indeed the annealed second moment is \(\mathbb E s_R\), and the fourth is \(3\mathbb E s_R^2-\mathbb E d_{4,R}\). This is an exact finite-scale identity for the actual normalized mixture. An upper bound on its mean conditional variance alone does not remove the variance-of-variance term.

For the rest of this section only, suppose \(\varepsilon_R\to0\), and allow arbitrary deterministic \(q_R\in[0,1]\). This is a separate, unproved reference assumption; it is not required above. With reference variance one, CDG5 and CDG11–17 give, for every fixed \(T>0\),
\[
 \sup_{\eta,\ |z|\le T}
 \left|\mu_{J^\eta}^{\mathrm f}e^{zX_R}
                  -e^{z^2s_R(\eta)/2}\right|
 \le e^{T^2/2}\,\frac{T^4\varepsilon_R}{24}.
 \tag{IDF39}
\]
The transpose convention of the underlying entire Gaussian transform specializes here to \(z^2\), not \(|z|^2\). The latter only bounds its absolute error. CDG also gives the corresponding fixed-order moment errors by nonnegative coefficient bounds. The uniform estimate can be multiplied by any measurable bounded environment test before averaging.

The laws of \(s_R\) lie in the compact space of probabilities on \([0,1]\). If along a sequence they tend to \(\Pi\), IDF39 and continuity of \(s\mapsto e^{-t^2s/2}\) imply the annealed limit
\[
 \int_{[0,1]}N(0,s)\,\Pi(ds).
 \tag{IDF40}
\]
This genuine variance-mixture conclusion is the previously established CDG §7 application, included with that attribution; it is not a newly claimed general mixture theorem.

The following exact criterion records what is additionally needed for one Gaussian:
\[
 \boxed{\quad
 \mathcal L_{\mathbb P_{\beta_c,q_R}}(X_R)
       \Longrightarrow N(0,v)
 \ \Longleftrightarrow\
 \mathbb E_{\lambda_{q_R}}s_R\longrightarrow v
 \text{ and }\operatorname{Var}_{\lambda_{q_R}}(s_R)\longrightarrow0,
 \quad 0\le v\le1,
 \quad}
 \tag{IDF41}
\]
under the stated \(\varepsilon_R\to0\) assumption. For sufficiency, the right side gives \(s_R\to v\) in \(L^2\), and IDF39 at imaginary parameters gives the Gaussian characteristic function. For necessity, the Wick bound and \(s_R\le1\), or the original normalized positive envelope, give for every real \(t\)
\[
 \mathbb E_{\beta_c,q_R}e^{t|X_R|}
       \le2e^{t^2/2}.
 \tag{IDF42}
\]
This pays uniform integrability of both the second and fourth powers independently of \(R,q_R\). Weak convergence to \(N(0,v)\) therefore gives \(\mathbb E s_R\to v\) and \(\kappa_4^{\mathrm{ann}}(X_R)\to0\). IDF38 with \(0\le\mathbb E d_{4,R}\le\varepsilon_R\to0\) then forces \(\operatorname{Var}(s_R)\to0\). The degenerate \(v=0\) case is included.

For fixed \(q<1\), §6 already proves the \(v=0\) conclusion without any \(\varepsilon_R\) assumption. If a family has the positive limiting mean variance required for a nondegenerate limit, IDF25 forces \(q_R\to1\), still with no rate. Neither the relative conditional variance nor a separately assumed original Gaussian branch can turn the bound on \(\mathbb E s_R\) into a positive variance floor.

## 10. Exact source use and mathematical limits

The direct iid ancestor is [unit 3.3.10, IID main at fixed batch-28 pin](https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/iid-dilution-calibration.md), canonical blob 615582b90d2eca18aeb209d320f37ee351b6e65c, 20,454 B / 219 LF. Its complete [independent review](https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch28-iid-dilution-review.md) is blob e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8, 29,536 B / 320 LF. Its actual author reception is preserved in main LF219; it is not an author action performed by us. The present proof extends IID2's self-contained six-half-edge and tangent argument to every even degree; IID's IT thermal cost, NCO source law and interlacement claims are not premises.

The labeled Wick input and pointwise small-deficit comparison are adopted from [own CDG023](coupling-downward-gaussian-transfer.md), blob d79a0f9308011357501dc687887009c14515d17e, 27,397 B / 283 LF. CDG credits and actually audits Defect WI's full repeated-label pairing-remainder theorem and unit 3.3.2 CP's scalar positive integral. Those existing all-order results are not relabeled as new iid theorems. The new iid all-even comparison itself uses GKS and normalized finite Gibbs differentiation in addition to the credited final Wick upper bound.

The DCT primary source was read in its official IHES PDF text, dated January 20, 2018: general model, Ising Theorem 2.1 and \(\phi\), current conventions and backbone properties, and the complete Lemma 2.7 proof with its finite \(\chi_n\) conclusion. The operative unordered-pair current weight \((\beta J_{xy})^n/n!\) and the exact two-spin factor \(\tanh(\beta J_{xy})\) fix the coupling convention used in IDF12–16. No factor is inferred from ambiguous beta placement in a displayed extraction. The [stable arXiv v3 record](https://arxiv.org/abs/1502.03050v3) is a bibliographic locator; it is not silently identified byte-for-byte with the IHES version. Precise new and retained read ranges, source identities and the unavailable screenshot pixels are recorded in the [formation handoff](../msg/iid-dilution-field-collapse.md).

This source set proves statements about an independently chosen induced canonical free graph. It does not identify the actual conditional law of an original FCS environment. The true FCS exterior includes positive reflection-edge compensation; hidden folded sign laws use doubled couplings. Neither is obtained by putting a name on \(D\) in IDF2. In particular, the critical original-field normalization is retained as a reference and as a specified external-field coefficient, not reinterpreted as an intrinsic normalization of the diluted model.

The original fixed-pure-power, all-positive-real-mesh common non-Gaussian tempered field and all Schwartz mixed moments, full scalar OS including clustering, smooth separated kernels, unit Riesz normalization and full finite-image Möbius/SCT covariance remain OPEN. This zero limit of an external experiment proves none of those original claims and refutes none of their conjunction. No actual deletion-minus-rung-compensation response floor, positive original capacity floor, or new critical exponent is established.

## 11. Formation and audit status

Root proposed the exact annealed cumulant identity, the critical-free finite-\(\phi\) and shell route, the explicit Gaussian-overlap constant, the all-even iid extension and the weighted Sobolev field target. Peer032 checked the entire derivation, freshly read the adopted IID and CDG bodies and the required original DCT proof, paid the masked-label, complex-coefficient, free-limit, high-moment, common-law and strong-topology passages, and wrote the manuscript and handoff. Audit_response provided DCT source and short-consequence checks and independently checked parts of the all-even and Sobolev derivation during formation. These are three formation contributors; those checks are not this object's independent review.

Peer032's earlier independent CDG review and earlier authorship/review roles on other own-unit objects concern different manuscripts. They confer no independent vote on IDF. The separate 027 administrative scope was completed and frozen before this manuscript began; neither 028 formation nor its read sources is inserted into that scope or its manifest.

Only the two new IDF work/handoff paths are authorized for this formation. Existing main, review, source-intake, rule, shared and peer files remain read-only. All executable operations were document reading, retrieval, byte/hash or path handling; no mathematical program, simulation, numerical experiment, symbolic computation or formal checker was used. This author object will be fully read back and its exact identity reported before it is offered for a new complete noncontributor review. That review and any subsequent actual author acceptance remain pending.
