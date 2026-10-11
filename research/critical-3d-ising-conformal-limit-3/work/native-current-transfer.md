# Finite perturbation cost and simultaneous native-hole transfer

Date: 2026-10-12. Batch baseline: \(\texttt{da3e5bcf}\). The [entry](../ENTRY.md) was reread in full. This note gives two quantitative consequences for the original critical source, beyond the infinitesimal mesoscopic matching in [gram-response.md](gram-response.md).

First, a centered replica perturbation with response-normalized strength \(u\) has exact reverse relative entropy at least \(c u/\delta_N^2-C/\delta_N\). The proof uses finite magnetic tilts in the original state and does not assume a Gaussian field limit. Second, the original fourth defect controls an entire bounded-overlap family of mesoscopic probes around a native current component, including a probe chosen after observing that component. Its source-dependent deleted-domain normalizers are retained. The second result gives a concrete remaining geometric screening question; neither result proves a positive limiting defect.

## Original source and mesoscopic pair kernel

Let \(\mu\) be the prescribed infinite critical free Ising state on \(\mathbb Z^3\), and fix \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\). Write

\[
 w_x=f(x/N),\qquad M_N=\sum_xw_x\sigma_x,\qquad
 V_N=\mu M_N^2,\qquad
 a_x=\frac{w_x}{\sqrt{V_N}},\qquad X_N=\sum_xa_x\sigma_x,
 \qquad
 \delta_N=\frac{3-\mu X_N^4}{2}.
 \tag{1}
\]

The normalization \(V_N\) remains the original one throughout. The previously adopted susceptibility estimates give

\[
 V_N\asymp_f N^3\chi_N,\qquad
 \chi_R\le C(R/r)^2\chi_r\quad(R\ge r\ge1).
 \tag{2}
\]

The relative estimate in (2) is specifically [Aizenman–Duminil-Copin, Theorem 5.6, equations (5.23)–(5.24)](https://arxiv.org/html/1912.07973v4#S5.SS3), whose statement was reopened for this deduction. It holds for nearest-neighbor ferromagnets in every \(d>2\), every \(\beta\le\beta_c\), and all \(R\ge r\ge1\), with prefactor \(C(d)/\beta\). At the fixed \(\beta_c>0\) this is the constant in (2). The exponent two is not inferred from a pointwise infrared bound or from separate upper and lower susceptibility estimates.

Choose a cube \(U_N\) strictly inside a fixed positive plateau of \(f\). The unperturbed source potentials satisfy

\[
 F_u:=\mu(X_N\sigma_u)\asymp_f
 \frac{\chi_N}{\sqrt{V_N}}\quad(u\in U_N),\qquad
 a_u\ge c_f/\sqrt{V_N}\quad(u\in U_N).
 \tag{3}
\]

These are the original-state bounds proved in [the Gram response note](gram-response.md#native-critical-consequence). No such bound is assumed in a cooled or punctured graph.

For \(1\le r\le c_fN\), let \(b_{uv}=b_{vu}\ge0\) be deterministic weights on ordered distinct pairs in \(U_N\), with fixed constants

\[
 \max_{u,v}b_{uv}\le C_b r^{-3},\qquad
 c_bN^3\le\sum_{u,v}b_{uv}\le C_bN^3,\qquad
 \sup_u\sum_v b_{uv}\le C_b.
 \tag{4}
\]

The annular pair kernel in the Gram note is one example. Every sum below uses this same ordered-pair convention. Define

\[
 \epsilon_{uv}=\sigma_u\sigma_v,\qquad
 g_{uv}=\mu\epsilon_{uv},\qquad
 A_{uv}=\operatorname{Cov}_\mu(X_N^2,\epsilon_{uv}),\qquad
 T_{N,r}=\sum_{u,v}b_{uv}F_u^2F_v^2.
 \tag{5}
\]

Then \(T_{N,r}\asymp_{f,b}\chi_N^2/N^3\). On two independent original configurations \(\sigma,\tau\), set

\[
 \mathcal H_{N,r}=
 \sum_{u,v}b_{uv}
 (\epsilon_{uv}^{\sigma}-g_{uv})
 (\epsilon_{uv}^{\tau}-g_{uv}),\qquad
 L_{N,r}=\frac32\sum_{u,v}b_{uv}A_{uv}^2.
 \tag{6}
\]

The centering in (6) is fixed at the original state. In particular
\(E_{\mu\otimes\mu}\mathcal H_{N,r}=0\).
The exact response interpretation and the scalar-defect matching estimate are inherited from [the centered replica response](gram-response.md#original-pair-response-and-its-fisher-budget):

\[
 L_{N,r}=
 \left.\frac{d}{dz}
 E_z\operatorname{Re}
 \left[\frac{e^{-i\pi/4}}{\sqrt2}(X_N+iY_N)\right]^4
 \right|_{z=0},
 \qquad dP_z\propto e^{z\mathcal H_{N,r}}d(\mu\otimes\mu).
 \tag{7}
\]

Here \(Y_N\) is the second copy of \(X_N\). If
\(\epsilon_N:=\delta_N(N/r)^3\) is sufficiently small, that matching gives

\[
 L_{N,r}=6T_{N,r}[1+O_{f,b}(\epsilon_N)]>0.
 \tag{8}
\]

## Matching at finite magnetic strength

For \(t\ge0\), use the actual normalized one-replica magnetic law

\[
 \psi_N(t)=\log\mu e^{tX_N},\qquad
 d\mu_t=e^{tX_N-\psi_N(t)}d\mu,
 \tag{9}
\]

and abbreviate

\[
 m_u(t)=\mu_t\sigma_u,\qquad
 d_u(t)=tF_u-m_u(t),\qquad
 D_{uv}(t)=g_{uv}-\operatorname{Cov}_{\mu_t}(\sigma_u,\sigma_v),
 \qquad
 q_{uv}(t)=\mu_t\epsilon_{uv}-g_{uv}.
 \tag{10}
\]

The inherited GHS inequality and DSS covariance comparison give
\(d_u(t)\ge0\) and \(D_{uv}(t)\ge0\). The first follows by integrating
\(m_u'(s)\le m_u'(0)=F_u\) along the nonnegative source field. Their exact source contractions are

\[
 \sum_u a_ud_u(t)=t-\psi_N'(t),\qquad
 \sum_{u,v}a_ua_vD_{uv}(t)=1-\psi_N''(t).
 \tag{11}
\]

The positive-source Lee–Yang estimate already established in [the separator information note](separator-information.md#how-much-information-the-record-must-retain) says

\[
 0\le t-\psi_N'(t)\le\frac{\delta_Nt^3}{3},
 \qquad
 0\le1-\psi_N''(t)\le\delta_Nt^2.
 \tag{12}
\]

Both hold for all real \(t\ge0\); no small-field Taylor approximation is used.

Since
\(q_{uv}=m_um_v-D_{uv}\), positive-field GKS and (10) imply

\[
 0\le q_{uv}(t)\le t^2F_uF_v.
 \tag{13}
\]

Moreover,

\[
 t^2F_uF_v-m_um_v
 \le tF_ud_v+tF_vd_u.
 \tag{14}
\]

Use the bounded pair load in (4), the upper potential bound in (3), and
\(\sum_{u\in U_N}d_u\le C_f\sqrt{V_N}\sum_ua_ud_u\).
The total contribution of (14), weighted by \(b\), is at most
\(C_{f,b}\chi_Nt[t-\psi_N'(t)]\).
For the covariance drop, (3), the maximum pair weight, and nonnegativity give

\[
 \sum_{u,v}b_{uv}D_{uv}(t)
 \le C_{f,b}r^{-3}V_N
       \sum_{u,v}a_ua_vD_{uv}(t).
 \tag{15}
\]

Thus the entire finite-field error satisfies

\[
 \begin{aligned}
 0&\le\sum_{u,v}b_{uv}
       [t^2F_uF_v-q_{uv}(t)]\\
 &\le C_{f,b}\chi_Nt^2
       [\delta_Nt^2+\delta_N(N/r)^3].
 \end{aligned}
 \tag{16}
\]

This retains the microscopic covariance drops and pays their sum by the actual scalar source response. In particular it does not infer pointwise Gaussian matching for a neighboring spin pair.

Since every \(q_{uv}\) lies between zero and \(t^2F_uF_v\), the difference of their squares is at most
\(2t^2(\max_{U_N}F_u^2)\) times the difference in (16). Consequently

\[
 \boxed{\displaystyle
 0\le
 1-\frac{\sum_{u,v}b_{uv}q_{uv}(t)^2}
          {t^4T_{N,r}}
 \le C_{f,b}[\delta_Nt^2+\delta_N(N/r)^3]
 \quad(t>0).}
 \tag{17}
\]

This extends the infinitesimal mesoscopic match to the magnetic window
\(t=O(\delta_N^{-1/2})\), with an explicit error.

## Exact cost of the replica perturbation

For a finite \(z\ge0\), let

\[
 \Xi_{N,r}(z)=E_{\mu\otimes\mu}e^{z\mathcal H_{N,r}},
 \qquad
 dP_{N,r,z}
 =\frac{e^{z\mathcal H_{N,r}}}{\Xi_{N,r}(z)}
       d(\mu\otimes\mu),
 \qquad u=zL_{N,r}.
 \tag{18}
\]

The perturbation is a bounded finite-spin function at every fixed \(N\), so this normalizer is finite even when \(z\) grows with \(N\). No source or pair coefficient in (18) is updated after tilting.

There are positive constants \(\epsilon_0,\kappa,c,C\), depending only on \(f\), its chosen plateau, and the fixed constants in (4), such that

\[
 \boxed{\displaystyle
 \delta_N(N/r)^3\le\epsilon_0
 \quad\Longrightarrow\quad
 \mathcal K_{N,r}(z):=
 D(\mu\otimes\mu\Vert P_{N,r,z})
 =\log\Xi_{N,r}(z)
 \ge c\frac{u}{\delta_N^2}-\frac{C}{\delta_N}
 \quad(z\ge0).}
 \tag{19}
\]

To prove this, use \(\mu_t\otimes\mu_t\) from (9) as the variational trial law. Its exact perturbation expectation is

\[
 E_{\mu_t\otimes\mu_t}\mathcal H_{N,r}
 =\sum_{u,v}b_{uv}q_{uv}(t)^2.
 \tag{20}
\]

Its relative entropy, with both source normalizers retained, is

\[
 D(\mu_t\otimes\mu_t\Vert\mu\otimes\mu)
 =2[t\psi_N'(t)-\psi_N(t)]
 =2\int_0^t s\psi_N''(s)\,ds
 \le t^2.
 \tag{21}
\]

Choose \(\epsilon_0,\kappa\) so small that the right side of (17) is at most \(1/2\) whenever
\(\delta_Nt^2\le\kappa\) and
\(\delta_N(N/r)^3\le\epsilon_0\).
Together with (8), this gives
\(E_{\mu_t\otimes\mu_t}\mathcal H_{N,r}\ge c_0t^4L_{N,r}\).
Gibbs variation therefore proves the finite-strength inequality

\[
 \log\Xi_{N,r}(z)\ge c_0u t^4-t^2
 \quad\text{for }\delta_Nt^2\le\kappa.
 \tag{22}
\]

Set \(t^2=\kappa/\delta_N\). The source is nonzero and its finite-source fourth deficit is positive, so this is a finite admissible magnetic tilt. Equation (22) gives (19), with \(c=c_0\kappa^2\) and \(C=\kappa\). The reverse-entropy equality in (19) follows exactly from the original centering \(E\mathcal H_{N,r}=0\).

An explicit inverse version is

\[
 \delta_N\ge
 \frac{2cu}{C+\sqrt{C^2+4cu\,\mathcal K_{N,r}(z)}}.
 \tag{23}
\]

In particular, on any \(\delta_N\to0\) sequence with matched radii:

* A bounded exact reverse entropy requires \(u=O(\delta_N)\).
* Every fixed \(u>0\) makes the normalizer diverge, eventually at least as \(\exp(c_u/\delta_N^2)\).

These are cost statements for the actual finite perturbation. They neither estimate its fourth response at nonzero \(z\) by a linear approximation nor deduce total-variation singularity from normalizer divergence. The ratio \(\mathcal H_{N,r}/L_{N,r}\) has not been proved tight.

The earlier [mesoscopic fusion analysis](mesoscopic-fusion.md) obtained a positive-strength obstruction under a full Gaussian Riesz-field premise. Equations (17)–(22) instead use only the one original scalar defect and the native plateau estimates, and give an explicit finite-strength cost.

## A simultaneous native-hole budget

The second result starts with a finite free zero-field ferromagnetic graph \(H\). It will then pass to the prescribed critical law. Let \(w\ne0\) be a nonnegative source, \(M_w=\sum_xw_x\sigma_x\), \(V_w=EM_w^2\), and \(\delta_w=-\kappa_4(M_w)/(2V_w^2)\).

For a finite deterministic family of nonzero nonnegative sources \(v_i\), let \(V_i=EM_{v_i}^2\) and

\[
 \delta_i:=
 -\frac{\kappa_4(M_w,M_w,M_{v_i},M_{v_i})}{2V_wV_i}.
 \tag{24}
\]

Assume the pairwise overlap bound

\[
 \sum_i v_i(x)v_i(y)\le C_0w_xw_y
 \quad\text{for all }x,y.
 \tag{25}
\]

Then

\[
 \boxed{\displaystyle
 \sum_i V_i\delta_i\le C_0\delta_wV_w,\qquad
 V_i\ge V_*>0\ \forall i
 \ \Longrightarrow\
 \sum_i\delta_i\le
 \Delta:=C_0\delta_w\frac{V_w}{V_*}.}
 \tag{26}
\]

Indeed, let \(Q_w(x,y)=-\kappa_4(M_w,M_w,\sigma_x,\sigma_y)\ge0\). By (25),

\[
 \begin{aligned}
 2V_w\sum_iV_i\delta_i
 &=\sum_{x,y}Q_w(x,y)\sum_i v_i(x)v_i(y)\\
 &\le C_0\sum_{x,y}Q_w(x,y)w_xw_y
 =2C_0\delta_wV_w^2.
 \end{aligned}
 \tag{27}
\]

This controls the whole family directly, rather than bounding each source separately and paying its cardinality afterward.

### Actual current law and inherited conditional comparison

Sample ordered marks \((a,b)\) with probability
\(w_aw_bG_H(a,b)/V_w\), then one current with sources
\(\{a\}\mathbin\triangle\{b\}\). Retain its complete marked odd-component record \(\mathfrak r\), with vertex set \(S\), and call this unchanged law \(Q_w\). Repeated marks cancel only in parity and remain marked vertices.

Put \(D=H\setminus S\) and

\[
 V_{i,D}=E_D M_{v_i|D}^2,\qquad
 \ell_i(S)=1-\frac{V_{i,D}}{V_i}.
 \tag{28}
\]

When \(V_{i,D}>0\), the following are different actual laws of a complete marked component, including its two internal integer currents:

* \(A_{i,H}\): an independent sourced current and vacuum current, both on \(H\), with marks drawn with mass \(v_i(c)v_i(d)G_H(c,d)/V_i\).
* \(A_{i,D}\): both currents on \(D\), with marks drawn with mass \(v_i(c)v_i(d)G_D(c,d)/V_{i,D}\).
* \(\mathsf M_{i,S}\): a sourced current on \(D\), an independent vacuum current on \(H\), and the same deleted-domain mark law as \(A_{i,D}\).

For \(A_{i,H}\) and \(\mathsf M_{i,S}\), write their probabilities of hitting \(S\) as \(h_i(S)\) and \(e_i(S)\), respectively. If \(V_{i,D}=0\), assign \(A_{i,D}\) and \(\mathsf M_{i,S}\) one cemetery record, and put \(\ell_i=h_i=1\), \(e_i=0\).

The exact inherited conclusions are

\[
 \begin{aligned}
 \|\mathsf M_{i,S}-A_{i,D}\|_{\rm TV}&=e_i(S),
 &E_{Q_w}e_i&\le\delta_i,
 &E_{Q_w}\ell_i&\le\delta_i,\\
 \|A_{i,H}-A_{i,D}\|_{\rm TV}&=h_i(S),
 &E_{Q_w}h_i&\le2\delta_i-\delta_i^2\le2\delta_i.
 \end{aligned}
 \tag{29}
\]

The mixed comparison and loss bound are [the native-hole theorem, equations (7), (10), and (11)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md). The full-domain augmented comparison is [the native–augmented theorem, equations (9) and (11)](../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md). Both source files were read in full for this deduction.

For clarity, their normalizers and the direction of comparison can be seen directly in the complete-record factorization. Write
\(Z_U=\sum_{\partial n=\varnothing}\prod_eJ_e^{n_e}/n_e!\) and
\(r_U(K)=Z_{U\setminus K}/Z_U\).
For a legal inside record \(R\) with component \(K\subseteq D\), let \(I_i(R)\) be its internal raw weight, including its two \(v_i\)-coefficients. Then

\[
 \begin{aligned}
 A_{i,D}(R)&=\frac{I_i(R)}{V_{i,D}}r_D(K)^2,\\
 A_{i,H}(R)&=\frac{I_i(R)}{V_i}r_H(K)^2
 =(1-\ell_i)A_{i,D}(R)\,\alpha_S(K)^2,\\
 \mathsf M_{i,S}(R)&=A_{i,D}(R)\,\alpha_S(K),
 \qquad
 \alpha_S(K)=\frac{r_H(K)}{r_D(K)}.
 \end{aligned}
 \tag{30}
\]

The inherited even-partition comparison gives
\(0<\alpha_S(K)\le\prod_{e:K\leftrightarrow S}\operatorname{sech}J_e\le1\).
Consequently each full or mixed inside-record probability is at most the corresponding \(A_{i,D}\) probability. Their remaining mass consists of records hitting \(S\), proving the exact TV identities in (29).

The averaged bounds in (29) retain a second necessary factor. If \(\rho_i(S)\) is the original physical meeting probability conditional on the first native record, switching on nonmeeting gives

\[
 1-\rho_i(S)
 =(1-\ell_i)E_{A_{i,D}}
 \left[\alpha_S(K)
       \prod_{e:K\leftrightarrow S}\operatorname{sech}J_e\right],
 \qquad E_{Q_w}\rho_i=\delta_i.
 \tag{31}
\]

The hyperbolic factors are the zero probabilities of the independent even crossing counts. Equations (30)–(31) give \(e_i,\ell_i\le\rho_i\). Also \(1-h_i=(1-\ell_i)E\alpha_S^2\). The crossing product is at most one, so Cauchy–Schwarz gives
\(1-h_i\ge(1-\rho_i)^2/(1-\ell_i)\ge(1-\rho_i)^2\)
when \(\ell_i<1\); the cemetery case has \(h_i=\rho_i=1\). Hence
\(h_i\le2\rho_i-\rho_i^2\), yielding (29) after averaging. These steps do not replace a deleted covariance by \(G_H\), and they do not identify two independent augmented components with the original physical experiment.

### Selection after observing the native record

Let \(I=I(\mathfrak r)\) be any index chosen measurably from the first complete native record, before drawing the selected auxiliary currents. A further independent random seed is allowed. Keep the same \((\mathfrak r,I)\) on both sides of each comparison. Nonnegativity and (26)–(29) give

\[
 \boxed{\begin{aligned}
 E\ell_I(S)&\le\Delta,\\
 \|Q_w\mathsf M_{I,S}-Q_wA_{I,D}\|_{\rm TV}
 &=Ee_I(S)\le\Delta,\\
 \|Q_wA_{I,H}-Q_wA_{I,D}\|_{\rm TV}
 &=Eh_I(S)\le2\Delta.
 \end{aligned}}
 \tag{32}
\]

For example \(E h_I=\sum_iE[\mathbf1_{\{I=i\}}h_i]\le\sum_iEh_i\). Conditional on the first record, the full-domain probe is fresh with the selected source. With an adaptive \(I\), it is not unconditionally independent of that record, and its collision probability is not renamed as any one fixed-source physical defect.

### The entire independent probe family

More strongly, sample \(k\) independent \(A_{i,H}\) records for every \(i\), independently of the first native record. Compare with conditionally independent \(A_{i,D}\) records on its actual deleted graph. By the inside-record domination in (30), their conditional product total variation is exactly the probability that at least one full-domain probe hits \(S\):

\[
 \boxed{\displaystyle
 \left\|\bigotimes_i A_{i,H}^{\otimes k}
       -\bigotimes_i A_{i,D}^{\otimes k}\right\|_{\rm TV}
 =1-\prod_i(1-h_i(S))^k.}
 \tag{33}
\]

Indeed the first product measure is dominated by the second on the event that every component avoids \(S\); the second gives zero mass to its complement. The cemetery convention preserves this statement when a source is completely removed. Keeping the original first record and using (26)–(29) yields

\[
 \boxed{\displaystyle
 P\{\text{some full-domain probe meets }S\}
 =
 \left\|Q_w\bigotimes_i A_{i,H}^{\otimes k}
       -Q_w\bigotimes_i A_{i,D}^{\otimes k}\right\|_{\rm TV}
 \le2k\Delta.}
 \tag{34}
\]

The mixed-versus-deleted family has the same identity with \(h_i\) replaced by \(e_i\), and bound \(k\Delta\). Any common measurable observation protocol applied to these presampled families contracts total variation. Thus a protocol may select later indices using previously observed probe records; (34) already pays the full family. It does not authorize refreshing arbitrarily many unbudgeted probes or successively deleting their components from the graph.

## Mesoscopic implementation in the actual critical law

Choose a fixed nonnegative smooth function \(g\) supported in \(\Lambda_1\), positive on \(\Lambda_{1/2}\). Let \(z_i\) run over an \(r\)-spaced grid whose translated support cubes lie inside a fixed positive plateau of \(w_N\), and put

\[
 v_i(x)=g((x-z_i)/r).
 \tag{35}
\]

Each site lies in at most a fixed number \(B\) of support cubes. If \(w_N\ge a_*>0\) on their union, then

\[
 \sum_i v_i(x)v_i(y)
 \le B\left(\frac{\|g\|_\infty}{a_*}\right)^2
       w_N(x)w_N(y).
 \tag{36}
\]

The original translation-invariant variance satisfies uniformly over the centers

\[
 c_g r^3\chi_r\le V_i\le C_g r^3\chi_r.
 \tag{37}
\]

For the lower bound, restrict \(x\) to a central cube of radius \(r/4\) and \(y-x\) to a cube of the same radius, where both source coefficients are bounded below. This gives \(c r^3\chi_{r/4}\), and the fixed-ratio case of (2) completes it. The upper bound follows by summing the original correlation row on the support cube. These estimates use \(G\), only for the unpunctured reference variances \(V_i\); every \(V_{i,D}\) remains the actual punctured variance in (28).

Equations (2), (26), and (37) give the simultaneous budget

\[
 \boxed{\displaystyle
 \Delta_{N,r}
 \le C_{f,g}\delta_N
       \frac{N^3\chi_N}{r^3\chi_r}
 \le C_{f,g}\delta_N(N/r)^5.}
 \tag{38}
\]

There is no additional factor equal to the number \(O((N/r)^3)\) of grid cubes.

Along any hypothetical \(\delta_N\to0\) sequence, take

\[
 r_N=\left\lfloor c_0N\delta_N^\alpha\right\rfloor,
 \qquad 0<\alpha<1/5,
 \tag{39}
\]

with \(c_0>0\) small enough for the plateau geometry. The repeated-label bound \(\delta_N\ge c_fN^{-3}\), recalled in [the Gram note](gram-response.md#mesoscopic-endpoint-matching), ensures \(r_N\to\infty\); also \(r_N/N\to0\). Thus

\[
 \Delta_{N,r_N}=O_{f,g}(\delta_N^{1-5\alpha})\longrightarrow0.
 \tag{40}
\]

In particular a local probe can be selected from a grid cell visited or crossed by the observed native component, with any deterministic fallback if no such cell exists. Its source normalizer is still the one in (28)–(30). The probability or geometry of such a crossing is not assumed by this selection rule.

The whole family in (34) can also have an increasing number of copies per source. For example,
\(k_N=\lfloor\delta_N^{-(1-5\alpha)/2}\rfloor\)
has \(k_N\to\infty\) and \(k_N\Delta_{N,r_N}\to0\). With probability tending to one, all these genuinely independent full-domain augmented probes avoid the unchanged original native component. This is a necessary consequence of small defect, not an asserted geometric property independent of that premise.

The same radii satisfy the matching premise for the first result:
\(\delta_N(N/r_N)^3=O(\delta_N^{1-3\alpha})\to0\).
Thus both interfaces can be used at one deterministic mesoscopic scale chosen from the original source law.

All finite current identities are first applied after fixing \(N,r\), the finite source family, and \(k\). The two inherited native-hole sources establish complete-record convergence, finiteness, and the selected punctured free-state laws at that fixed choice. Their coefficient-one conditional identities then pass before taking \(N\to\infty\). Products involve finitely many records at each such fixed choice. No uniform conditioning probability over growing holes or uniqueness statement for arbitrary punctured Gibbs states is required.

## Remaining geometric transfer

Equation (34) supplies an exact original-law target. A positive lower probability that one member of the independent mesoscopic augmented family intersects the original native component, for a choice with \(k_N\Delta_{N,r_N}\to0\), would contradict a vanishing-defect branch. The adaptive selection and source normalizers are now paid at the stated scale.

No such lower probability has been proved. A connected native piece crossing a cube need only provide a thin path; neither mesoscopic pair matching nor the retained same-domain current visit bounds force one of these probe components to hit that path with a scale-independent probability. In particular this result does not turn the known intersection of two augmented components into an intersection with a native odd component.

On the perturbative side, (19) shows that a fixed response-normalized positive strength cannot simultaneously have bounded exact reverse entropy on that branch. It supplies no lower bound for the original deficit without an independent upper cost or a different transfer mechanism.

The source, original law, and normalization remain unchanged in both results. A positive non-Gaussian floor and the complete conformal-limit target remain unresolved.
