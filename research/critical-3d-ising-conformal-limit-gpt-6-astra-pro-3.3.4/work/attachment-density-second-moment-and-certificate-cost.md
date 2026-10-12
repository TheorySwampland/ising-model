# Attachment completion density: second moments and explicit certificate costs

Ising 3.3.4. AD2-v1 author candidate, 2026-10-12 UTC. Root proposed the samplewise attachment-density Cauchy--Schwarz inequality and the initial-cap-sector question; /root/explore_occupation checked the original probability, developed the weighted quotient and envelope form, interpolation, explicit MCE application and failure boundary. Both are proof contributors and supply no independent review vote. The separately frozen AGO-v2 remains unchanged and is under its own complete nonauthor review at this candidate's formation. Every use of its new moment bound below is a precisely identified dependency, not an invented completed review. Original problem OPEN.

## 1. The same original completed probability

Use the original critical free nearest-neighbor Ising state, real \(R\ge1\), Gaussian \(w_R(z)=e^{-|z|_2^2/(2R^2)}\), \(X_R=\sum_z w_R(z)\sigma_z\), \(V_R=EX_R^2\), \(\lambda_R=E(\sigma_0X_R)\) and \(c_R=EX_R^4/V_R^2\). The probability \(P=P_R^{\rm full}\) draws the original ordered generating pair with \(\pi_R(a,b)=w_aw_bG_0(a,b)/V_R\), independent integer currents of sources \((a\triangle b,\varnothing)\), and an independent original target pair with the same \(\pi_R\). All original ordinary completion data are retained.

This is exactly MCE1–3's original marked-current probability: both pair priors, both source sets, all complete counts and the ordinary completion agree. MCE appends the physical kernel \(K_G(N)\), \(N=N_1+N_2\), only afterward. Appending that probability kernel preserves the pre-color marginal \(P\). It does not replace it by proper \(Q\), independent-spin reference \(\eta\), a residual vacuum law, or a source-shifted continuation. A function of the original complete marks/currents/record has the same \(L^q\) norm before and after that extension.

Let \(F_k\) be a nonnegative measurable function of those **pre-color complete data**, with \(0\le F_k\le1\). It may depend on unread original currents and future ordinary completion; no prequery or record-only measurability is assumed. It does not depend on MCE's later physical colors, augmentation or Gaussian noise. All indexed functions are evaluated on the same original completed sample.

Retain the exact AGO/AEV/CCL objects
\[
 h_k^+=\mathbf1_{\mathscr I_+}h_k,\quad
 h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\quad
 \mathfrak a_k=m_k\omega_k/\varpi_k,\quad
 0\le\mathfrak t_k\le1,
 \quad
 \sum_kh_k^+\le Z_{0,R}:=\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}.
 \tag{AD2.1}
\]
Only supported actual heavy completions have nonzero fee terms. Divided terms are zero on their prescribed null branches before division. In particular the original supported-loss repair and stopped \(k<\nu\) convention remain intact.

Define the actual unnormalized completion density
\[
 j_F(\omega)=\sum_{k<\nu}
       h_k^+(\omega)\mathfrak a_k(\omega)
       \mathfrak t_k(\omega)F_k(\omega),\qquad
 \mathfrak m_F=E_Pj_F=\mathcal C(F)\le J_{0,R}^{\rm FJA}\le3 .
 \tag{AD2.2}
\]
This equality is the original physical attachment restoration, not a new choice of sampling law. The factor \(m_k\) already occurs once in \(\mathfrak a_k\); no additional \(m_k\), heavy probability or loss is inserted. The hit score \(\mathfrak t_k\) is retained. Consequently \(j_F\) is not the raw CCL occupation obtained after discarding that score.

## 2. Samplewise second moment with its initial-mass weight

Let \(f:\mathbb Z^3\to[0,\infty)\) be deterministic and assume \(F_k^2\le f(z_k)\). Put
\[
 B_\circ=\sum_{k<\nu}h_k^+\mathfrak t_k,\qquad
 Y_f=\sum_{k<\nu}h_k^+\mathfrak a_k^2\mathfrak t_k f(z_k),
 \qquad
 \kappa_f=E_PY_f=\mathcal C(\mathfrak a f(z_k)).
 \tag{AD2.3}
\]
The last equality follows from the same attachment formula by nonnegative truncation. In particular the squared \(m_k\) in \(Y_f\) is exactly the squared allocation cost; it has not been dropped or counted twice.

For every finite set of initial query indices, Cauchy--Schwarz applied with measure weights \(h_k^+\mathfrak t_k\) gives the following inequality. Increasing the horizon proves its countable version:
\[
 \boxed{\quad j_F^2\le B_\circ Y_f\le Z_{0,R}Y_f.\quad}
 \tag{AD2.4}
\]
All sums are nonnegative. When \(Z_{0,R}=0\), every loss term is zero and \(j_F=Y_f=0\) by the supported zero convention. Set the quotient \(0/0\) to zero on that event. Therefore, whenever \(\kappa_f<\infty\),
\[
 \boxed{\quad
 E_P\frac{j_F^2}{Z_{0,R}}\le\kappa_f,\qquad
 \|j_F\|_{L^2(P)}^2\le\Lambda\kappa_f .
 \quad}
 \tag{AD2.5}
\]
Finiteness proves \(j_F<\infty\) almost surely. No lifetime integrability or independence between different query terms was assumed; all cross terms are handled by the finite-sum inequality before the limit. Actual heavy and second-answer mixtures are already present in the restored full \(P\); none is refactored into an auxiliary law.

AGO15–16 supply the following concrete envelope costs:
\[
 \begin{array}{c|c|c}
 \text{allowed }F_k & f(z) & \kappa_f\le K(f)\\ \hline
 F_k\le\sqrt{w_R(z_k)} & w_R(z)
    & K_R=2\Delta c_R\lambda_R,\quad\Delta=6\\
 F_k\le\mathbf1_{\{|z_k|_2\le sR\}} & e^{s^2/2}w_R(z)
    & e^{s^2/2}K_R\\
 F_k\le\mathbf1_{\{z_k\in D\}} & \mathbf1_D(z)
    & K_D=\dfrac{6\Delta}{V_R}\sum_{z\in D}F_R(z)^2
 \end{array}
 \tag{AD2.6}
\]
Here \(D\) is finite and deterministic; \(F_R(z)=E(X_R\sigma_z)\), distinct from the score \(F_k\). Thus the first row gives \(\|j_F\|_2\le\sqrt{\Lambda K_R}\); the spatial row gives \(e^{s^2/4}\sqrt{\Lambda K_R}\). None removes the spatial weight or supplies a full-space finite \(K(1)\). AD2.4–5 are general consequences of the exact attachment whenever \(\kappa_f\) is finite; the stated natural-\(\lambda_R\) costs depend on the identified AGO result.

## 3. Initial sectors, interpolation and normalized densities

For any pre-color event \(E\) on which \(Z_{0,R}\le B\), leave the original probability unchanged and define \(j_{F,E}=\mathbf1_Ej_F\). Then
\[
 \boxed{\quad
 E_Pj_{F,E}^2
 \le B\,\mathcal C(\mathfrak a f\,\mathbf1_E)
 \le B\kappa_f .
 \quad}
 \tag{AD2.7}
\]
In particular \(E=\{Z_{0,R}\le B\}\) gives the requested initial-mass sector. This is a restricted density under \(P\), not \(P\) conditioned on the event and renormalized without its probability.

For every fixed \(1\le q\le2\), ordinary interpolation on this probability gives
\[
 \boxed{\quad
 \|j_F\|_q
 \le \mathfrak m_F^{\,2/q-1}
             (\Lambda\kappa_f)^{\,1-1/q}.
 \quad}
 \tag{AD2.8}
\]
For \(1<q<2\), write \(j_F^q=j_F^{\,2-q}(j_F^2)^{q-1}\) and use Hölder with exponents \(1/(2-q)\) and \(1/(q-1)\); the endpoints are its already proved first and second moments. The identical formula for \(j_{F,E}\) uses its actual mass \(\mathfrak m_{F,E}\) and \(B\kappa_f\). A zero mass makes the density and every selected integral zero; zero-to-zero endpoint powers need not be evaluated.

If \(\mathfrak m_F>0\), the normalized density \(\widehat j_F=j_F/\mathfrak m_F\) satisfies
\[
 \|\widehat j_F\|_q
 \le\left(\frac{\Lambda\kappa_f}{\mathfrak m_F^2}\right)^{1-1/q}.
 \tag{AD2.9}
\]
Uniform normalized conclusions still need an actual positive mass lower bound. No \(L^q\), \(q>2\), or \(L^\infty\) bound follows here. The first-moment cap \(E_P\xi\le3\) is not a uniform-integrability assertion.

For a precise initial-tail statement, AGO's actual support gives
\(B_\circ\le Z_{0,R}\mathbf1_{\mathsf H_L}\), where
\(\mathsf H_L=\{(K_a\cup K_b)\cap B_L\ne\varnothing\}\).
Thus AD2.4 and Cauchy on the original probability give
\[
 E_P[j_F\mathbf1_{\{Z_{0,R}>B\}}]
 \le\sqrt{\kappa_f\,M_{L,>B}},\qquad
 M_{L,>B}=E_P[Z_{0,R}\mathbf1_{\mathsf H_L}
                          \mathbf1_{\{Z_{0,R}>B\}}].
 \tag{AD2.10}
\]
This retains the required tail cost; its uniform decay is not proved. As an elementary calibration, on a probability space take \(P(E_n)=1/n\), \(Z_n=j_n=n\mathbf1_{E_n}\), and \(\Lambda_n=n\). Then \(EZ_n=Ej_n=1\) and \(E(j_n^2/Z_n)=1\) with the zero convention, yet \(E[j_n\mathbf1_{\{Z_n>B\}}]=1\) for every \(n>B\). Even the weighted second-moment statement plus a bounded first moment does not pay the initial tail uniformly. This is an analytic probability calibration, not an Ising or NS realization.

## 4. Actual MCE application with the norm paid

In the identical original \(P\), use MCE's
\[
 X_N=\frac{C_N}{V_R},\quad
 C_N=\sum_{K\in\mathcal C(N)}\left(\sum_{z\in K}w_R(z)\right)^2,
 \qquad d_R=E_PX_N,\qquad
 Y_N=\frac{E[(M_w^1)^2\mid\text{pre-color data}]}{V_R}.
 \tag{AD2.11}
\]
These are complete positive-support components, including isolated sites; no queried count is deleted. The physical conditional expectation in \(Y_N\) uses MCE's appended \(K_G(N)\). The density \(j_F\) is measurable before that kernel, so it meets MCE's actual pre-color \(L^q(P)\) condition. Its norm is now bounded by AD2.8, with the displayed cost rather than a fixed constant.

Suppose \(0<d_R\le1\), put \(\mathscr L_R=\log(e/d_R)\), and fix \(1<q\le2\), \(q'=q/(q-1)\). MCE11,15,23–24 and Hölder give
\[
 \boxed{\begin{aligned}
 G_F:=E_P[j_FX_N^2]
 &\le A_{2q'}^{1/q'}\,
 \mathfrak m_F^{\,2/q-1}
 (\Lambda\kappa_f)^{\,1-1/q}
 d_R^{1/q'}\mathscr L_R^{\,2-1/q'},\\
 H_F:=E_P[j_FX_NY_N]
 &\le D_{q'}^{1/q'}\,
 \mathfrak m_F^{\,2/q-1}
 (\Lambda\kappa_f)^{\,1-1/q}
 d_R^{1/q'}\mathscr L_R^{\,2-1/q'},
 \end{aligned}}
 \tag{AD2.12}
\]
with the original explicit constants
\[
 A_p=(4p)^{p-1}+3(4p)^pe^{-p},\qquad
 D_r=(32r)^{2r-1}+3\,4^{-r}(32r)^{2r}e^{-2r}.
\]
For example the first line is
\(\|j_F\|_q(E_PX_N^{2q'})^{1/q'}\);
substitution of MCE11 and AD2.8 gives every displayed exponent. The mixed line instead substitutes MCE23 with \(r=q'\). These are unnormalized selected integrals. Their normalized values require division by the actual positive \(\mathfrak m_F\).

At \(q=2\) the concrete bounds simplify to
\[
 \boxed{\quad
 G_F\le\sqrt{A_4\Lambda\kappa_f d_R}\,\mathscr L_R^{3/2},
 \qquad
 H_F\le\sqrt{D_2\Lambda\kappa_f d_R}\,\mathscr L_R^{3/2}.
 \quad}
 \tag{AD2.13}
\]
Initial \(Z_{0,R}\le B\) sectors replace \(\Lambda\) by \(B\), with their own density and mass. If \(d_R=0\), \(X_N=0\) almost surely and both selected integrals are zero. If \(d_R>1\), use MCE's global exponential/fourth moments with the same \(L^2\) density bound; no logarithmic formula is applied outside its range. For the zero-mass density the integral is zero regardless of these upper bounds.

MCE's raw pool certificate for an actually admissible pre-color \(0\le v_\beta\le w_R\) obeys
\[
 \frac1{V_R^2}E_P\!\left[
 j_F\left(\sum_K W_Kv_\beta(K)\right)^2\right]\le G_F.
 \tag{AD2.14}
\]
This follows because \(v_\beta(K)\le W_K\) on each original complete component. As in MCE, treating the pool as an actual observation requires its separate observation-measurability contract. No latent component is made observable by this algebraic upper bound. MCE27 also permits its stated ordinary conditional-average products in the mixed line of AD2.12; the density stays in the final common-\(P\) Hölder integral.

If the separately identified reviewed MCE5/MPC rate \(d_R\le C R^{-1/3}\) is adopted, MCE17 yields, for every sufficiently large real \(R\),
\[
 G_F+H_F
 \le C_q\,\mathfrak m_F^{\,2/q-1}
       (\Lambda K(f))^{\,1-1/q}
       R^{-1/(3q')}(\log R)^{2-1/q'} .
 \tag{AD2.15}
\]
Here \(q\) is fixed, and \(C_q\) may depend on it. The substitution uses eventual monotonicity of the entire function \(d^{1/q'}[\log(e/d)]^{2-1/q'}\); it does not bound the logarithm separately. Without that first-moment rate, AD2.12–13 still hold with actual \(d_R\).

## 5. What is and is not paid

The displayed \(L^2(P)\) norm is a concrete new cost for the original completion density that retains \(\mathfrak t\). Its \(L^q\), \(1<q\le2\), norm is sufficient to invoke MCE's matching original-law certificate theorem. In particular a sufficient unnormalized \(q=2\) balance is
\[
 \Lambda K(f)d_R[\log(e/d_R)]^3\longrightarrow0;
 \quad\text{the explicit MCE-rate sufficient condition is}\quad
 \Lambda K(f)=o(R^{1/3}/(\log R)^3).
 \tag{AD2.16}
\]
Neither is proved for the actual Gaussian choice \(K(f)=K_R\), the original cap or the spatial envelopes. Growth of those costs is retained. A fixed initial cap \(B\) replaces only \(\Lambda\); it does not make \(K_R\) bounded, pay the omitted initial tail, or supply selected positive mass. Letting \(q\) approach one with \(R\) is not justified by fixed-\(q\) constants.

These certificate bounds do not upper-bound the entire selected physical \(U^2\): CMS places that physical moment above the raw square certificate. Nor do they establish a native prediction surplus or a finite physical remainder domination by \(C_NA_N\). Such domination, the original source factors, valid observation protocol, actual normalization and Gaussian-strength denominators remain separate obligations. Raw CCL \(\Omega_R\) still lacks a second-moment theorem; its deleted hit score cannot be restored by renaming it \(j_F\).

All original fixed-power, full-real-mesh, mixed-Schwartz-moment, non-Gaussian, OS-clustering and full Möbius/SCT limit requirements remain OPEN. No mathematical software, simulation, enumeration or formal checker was used. This candidate is a subsequent author deduction with a pending AGO dependency, not an alteration of AGO or an independent review of it. Complete separate nonauthor review of this whole main, source ledger and limit/normalization boundaries is required before adoption.
