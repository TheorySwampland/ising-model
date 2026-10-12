# Full Gaussian response already present in the fresh terminal reference

Ising 3.3.3; 2026-10-11 UTC. FFB-v1, a new analytic author candidate by root. This argument was derived after selected_spin_route supplied its separate fresh terminal-pool Gaussian upper-bound route. It is a disclosed current proof contribution to that comparison, not an independent review. No verdict is claimed. The original non-Gaussian conformal-limit problem remains OPEN.

## 1. The common record base and the explicitly fresh extension

Fix an original real radius \(R\ge1\), the actual critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\), and exactly
\[
 w(z)=e^{-|z|^2/(2R^2)},\quad W=\sum_z w(z),\quad
 V=E_G\Big(\sum_z w(z)\sigma_z\Big)^2,\quad
 \lambda=\sum_z w(z)G(0,z),\quad
 \delta=-\kappa_{4,G}(M_w)/(2V^2).
 \tag{FFB1}
\]
The original ordinary NS record, original ordered generating and independently marked target priors, physical repetitions, queried integer answers and original future are unchanged. Let \(\Lambda\) be a genuine finite selected measure on that completed base, before any fresh spins or Gaussian noises are sampled. Its projection has density \(0\le j\le B<\infty\) against the complete original record law \(P\). Put \(m=\Lambda(1)\le B\). Extra selected indices or auxiliary variables can remain in the base; their projection has the same domination.

For a completed record \(\beta\), let \(H_\beta\) be its actual terminal graph, with all vertices and the full original source retained. Define
\[
 V_\beta=E_{H_\beta}M_w^2,\qquad
 v_\beta=V_\beta/V=1-\ell_\beta\in[0,1],\qquad
 d_\ell=\int\ell_\beta\,d\Lambda
       \le\min\{m,B\delta\}.
 \tag{FFB2}
\]
The last inequality is NPF5's separate nonnegative loss budget \(E_P\ell_\beta\le\delta\), followed by actual projected-density domination. There is no padding factor \(p^{-1}\) in this particular bound. The independent original target prior is integrated only after that domination. A random variable chosen using newly sampled fresh spins or noises is not an admissible unchanged \(j\).

Now define a separate reference extension: conditional on this same selected record, draw two independent free zero-field spins on \(H_\beta\). Denote their magnetizations by \(M_1,M_2\) and set \(U=M_1M_2/V\), using the original \(V\). The resulting unnormalized measure is denoted \(\Lambda^{\mathrm{fr}}\). This is exactly a declared fresh reference. It is not the actual natural physical-spin kernel on the original graph with exposed positive counts restored. No claim identifies these two extensions.

## 2. Fresh moments retain the actual remaining variance

Conditional independence of the two fresh replicas and the zero-field fourth-moment ceiling give
\[
 E_{\mathrm{fr}}[U\mid\beta]=0,\qquad
 E_{\mathrm{fr}}[U^2\mid\beta]=v_\beta^2,\qquad
 E_{H_\beta}M_w^4\le3V_\beta^2.
 \tag{FFB3}
\]
The last inequality is the ordinary finite ferromagnetic nonnegative-source Wick/Lebowitz bound used in SSG. It is applied to the actual free \(H_\beta\) spin law, not to a law selected by its spins. Introduce
\[
 u_2^{\mathrm{fr}}=\int U^2\,d\Lambda^{\mathrm{fr}}
                  =\int v_\beta^2\,d\Lambda,\qquad
 u_6^{\mathrm{fr}}=\int
       U^2\,\frac{M_1^2+M_2^2}{2V}\,d\Lambda^{\mathrm{fr}}.
 \tag{FFB4}
\]
The subscript 6 refers to total spin degree six, not to \(\int U^6\). Given \(\beta\), the latter integrand has mean
\[
 \frac{E_{H_\beta}M_w^4\,V_\beta}{V^3}
 \le3v_\beta^3\le3v_\beta^2.
 \quad\text{Thus}\quad
 u_6^{\mathrm{fr}}\le3u_2^{\mathrm{fr}}.
 \tag{FFB5}
\]
For \(m>0\), Jensen on the normalized record measure, followed by FFB2, proves
\[
 u_2^{\mathrm{fr}}
 \ge m(1-d_\ell/m)^2
 \ge m(1-B\delta/m)_+^2.
 \tag{FFB6}
\]
The second inequality uses monotonicity only on \(d_\ell/m\in[0,1]\); if \(B\delta/m\ge1\), it asserts the zero lower bound. If \(m=0\), all the unnormalized objects vanish and no division by \(m\) is used.

## 3. The unchanged full Gaussian observation

For an arbitrary prescribed \(\alpha>0\), append independent standard Gaussian noises at all original lattice sites in both replicas:
\[
 s_z=\alpha w(z)/\lambda,\qquad
 Y_z^{(i)}=\sqrt{s_z}\sigma_z^{(i)}+\zeta_z^{(i)},\qquad
 T_i=\sum_z\sqrt{w(z)/W}\,Y_z^{(i)}
     =\frac{M_i}{\sqrt{\mathcal A}}+Z_i,\quad
 \mathcal A=\lambda W/\alpha .
 \tag{FFB7}
\]
Here \(Z_1,Z_2\) are independent standard Gaussians, independent of the complete base and fresh spins. The coefficient squares sum to one. This observation is over the entire original vertex set, not just the terminal pool \(E_\beta\). No record, source label, FK partition, hard spin or root color is added to the observed statistic. All coefficients and the dose profile are deterministic and remain the original ones.

For \(\psi=\tanh\), or separately \(\psi=\operatorname{sign}\), write \(g_\psi(t)=E\psi(t+Z)\). SSG's elementary scalar estimate is
\[
 \operatorname{sign}g_\psi(t)=\operatorname{sign}t,\qquad
 |g_\psi(t)|\ge c_\psi |t|/\sqrt{1+t^2},
 \tag{FFB8}
\]
with \(c_{\rm sign}=\sqrt{2/\pi}e^{-1/2}\) and
\(c_{\tanh}=P(|Z|\le1)\operatorname{sech}^2(2)>0\).
For completeness, on \(0\le t\le1\) the sign derivative is \(2\varphi(t)\ge c_{\rm sign}\). For tanh, differentiation gives \(g'(t)=E\operatorname{sech}^2(t+Z)\ge c_{\tanh}\) on that interval by restricting \(|Z|\le1\). Both functions are odd and increasing, so their values for \(t\ge1\) are at least the same respective constants; these two ranges imply FFB8. Gaussian convolution justifies the sign derivative and removes any value-at-zero ambiguity.

Use the bounded legal test
\[
 F_\psi(Y)=\tfrac12[1+\psi(T_1)\psi(T_2)],\qquad
 r_{\mathrm{fr,full}}=2\int U F_\psi(Y)\,d\Lambda^{\mathrm{fr}}.
 \tag{FFB9}
\]
Replica symmetry gives \(\int U\,d\Lambda^{\mathrm{fr}}=0\). Integrating the noises first and using FFB8 therefore yields
\[
 \begin{aligned}
 r_{\mathrm{fr,full}}
 &\ge c_\psi^2\int
  \frac{U^2}
  {\sqrt{(\mathcal A/V+M_1^2/V)(\mathcal A/V+M_2^2/V)}}
       \,d\Lambda^{\mathrm{fr}}\\
 &\ge c_\psi^2\int
  \frac{U^2}{\mathcal A/V+(M_1^2+M_2^2)/(2V)}
       \,d\Lambda^{\mathrm{fr}}\\
 &\ge \frac{c_\psi^2(u_2^{\mathrm{fr}})^2}
             {(\mathcal A/V)u_2^{\mathrm{fr}}+u_6^{\mathrm{fr}}}
 \ge\frac{c_\psi^2u_2^{\mathrm{fr}}}{\mathcal A/V+3}.
 \end{aligned}
 \tag{FFB10}
\]
The second step is the arithmetic-geometric mean inequality for two positive numbers. The third is Cauchy applied to \(|U|/\sqrt D\) and \(|U|\sqrt D\), with \(D=\mathcal A/V+(M_1^2+M_2^2)/(2V)>0\). If \(u_2^{\mathrm{fr}}=0\), the last assertion is just \(r\ge0\); the intermediate fraction with zero denominator is not formed. All integrals are finite at fixed summable source.

The exact original-source comparison in SSG is \(V\ge c_GW\lambda\) for all real \(R\ge1\), where
\[
 c_G=e^{-3/4}
       \left(\frac{\sqrt\pi-1}{1+\sqrt{2\pi}}\right)^3>0.
\]
It concerns the homogeneous original graph only; no such comparison is postulated on \(H_\beta\). It gives \(\mathcal A/V\le1/(c_G\alpha)\). FFB6 and FFB10 now prove
\[
 \boxed{
 r_{\mathrm{fr,full}}\ge
 \frac{c_\psi^2c_G\alpha}{1+3c_G\alpha}\,
          m(1-B\delta/m)_+^2,\qquad m>0.}
 \tag{FFB11}
\]
Thus the genuinely fresh reference also has a positive full-channel response whenever its actual remaining variance is sufficiently retained. No small-ball theorem, original scalar CLT, extra source dose or claimed field scaling limit is needed.

## 4. Prediction energy, vanishing intensity, and the comparison boundary

Under the normalized fresh extension, let \(\mathcal Y_{\rm all}\) be the full Gaussian observation sigma-field, without the record. Since \(|\psi(T_1)\psi(T_2)|\le1\), conditional expectation and Cauchy imply
\[
 \begin{aligned}
 mE_{\Lambda^{\mathrm{fr}}/m}
    [E_{\Lambda^{\mathrm{fr}}/m}(U\mid\mathcal Y_{\rm all})^2]
 &\ge r_{\mathrm{fr,full}}^2/m\\
 &\ge
 \frac{c_\psi^4c_G^2\alpha^2}
      {(1+3c_G\alpha)^2}\,m(1-B\delta/m)_+^4 .
 \end{aligned}
 \tag{FFB12}
\]
Giving the observer the record as additional information can only increase this energy. Conditional independence given \(\beta\) was used to compute moments, not to claim that the two fresh replicas remain independent after the record is hidden.

On any stipulated family with one fixed \(B>0\), \(\liminf m_R\ge b>0\), \(\delta_R\to0\), and \(0<\alpha_R\le\alpha_0<\infty\), eventually \(m_R\ge b/2\) and \(B\delta_R\le b/4\). FFB11–12 then give
\[
 r_{\mathrm{fr,full},R}\ge
 \frac{c_\psi^2c_Gb}{8(1+3c_G\alpha_0)}\,\alpha_R,
 \quad
 m_RE[E(U\mid\mathcal Y_{\rm all})^2]\ge
 \frac{c_\psi^4c_G^2b}{32(1+3c_G\alpha_0)^2}\,\alpha_R^2 .
 \tag{FFB13}
\]
No relation \(\delta_R=o(\alpha_R^2)\) is required. The constants are conservative. This is an implication on a given family; it constructs neither that family nor corridor coverage. For a zero-deficit LH minimum-hit lift, the existing source budget makes its mass zero, so no positive-mass specialization is made there.

NPF's fresh terminal-pool observation has a different information set. The new candidate under development by selected_spin_route concerns a Gaussian upper bound on that pool at the unchanged site dose. It is not an adopted premise of FFB1–13. If that upper bound is separately proved, its comparison with FFB12 will already give an energy separation entirely inside the same fresh reference kernel. Such a separation cannot by itself certify a difference between the actual natural physical kernel and the fresh kernel. Nor is it a native surplus or a Binder contradiction. An actual theorem comparing the required same observable with the required same observation/reference structure is still needed.

## 5. Fixed-scale construction, sources, and author boundary

The moment and test calculations start on finite free zero-field ferromagnetic graphs with nonnegative sources and supported completed records. For the intended countable application, use the existing original critical record law and its actual finite-edge-deleted free \(H_\beta\) spin laws. The fresh kernel is sampled after the genuine base selection; no discontinuous selection is passed through bare weak convergence or applied to the new spins.

For each fixed finite source, free-volume limits give the second/fourth moments. At fixed real \(R\), deterministic absolute source tails control every displayed magnetization moment. The Gaussian coefficient tails in FFB7 converge in \(L^2\); their independent noise sums have the stated normal law and the mean tails are bounded by the original summable source tail. Tanh is a bounded coordinatewise Lipschitz limit. For sign, conditional Gaussian noise gives a continuous density at zero, so the bounded tests converge in probability and in the required fixed-scale integrals. Source summability and \(j\le B\) give domination. The full source and full observation field are constructed before any family limit.

The old NPF main and its complete review were both actually read by root in full for this note: 136 LF and 67 LF. The complete SSG-v1 main (421 LF), complete current review (261 LF), request and contribution records had already been read in this current continuation. Their exact source identities, old roles and actual reading scopes accompany this new packet. FFB imports their stated loss, Gaussian-source and scalar-test inputs, not a new recursive proof certification of all ancestors.

Root derived FFB3–13 analytically after receiving the coauthor's distinct fresh-pool upper route. The equality of conditional fresh moments, the sharper \(u_6^{\mathrm{fr}}\le3u_2^{\mathrm{fr}}\), and their full-channel baseline are current root contributions. There is no claim of repository-wide novelty. A later Ursell-monotonicity literature lookup is unused here; no result from it is imported. No mathematical program, simulation, enumeration, received helper or numerical check was run. Only metadata and source displays are used. A complete current nonauthor review of every FFB1–13 formula and every unnumbered argument is still required.
