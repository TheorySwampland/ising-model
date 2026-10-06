# Positive-tilt profile regularity and the centered radial response

Research date: 2026-10-06. This note connects the actual positive-source current multiplicity to the fixed-variance Gaussian scale flow. It proves a quantitative adjacent-root estimate for the complete positive-source ensemble, including its remaining local-score/exterior covariance, and then identifies the macroscopic signed quantity that is still needed for scalar full-sequence convergence. Every scale below is a real number. The conclusion concerns the prescribed critical infinite-volume free state, not a substitute family of finite-volume Gibbs measures.

The source-ensemble identities are proved in the companion `positive-tilt-source-multiplicity.md`. The arbitrary-field covariance bound of Ding–Song–Sun was fully audited in batch 10; only its entrywise statement is needed for the new profile estimate. The stronger positive-field Loewner theorem is consistent with this proof but is not necessary for it. The Gaussian heat identity and the exact two-pin residual decomposition are used only where explicitly indicated.

## 1. Normalization and the marked response

Write \(G(x-y)=\langle\sigma_x\sigma_y\rangle_0\) for the covariance of the specified zero-field critical state on \(\mathbb Z^3\). For \(N\ge1\), put

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad V_N=\langle(w_N\cdot\sigma)^2\rangle_0,\qquad b_N=V_N^{-1/2},\qquad f_N=b_Nw_N,\qquad Y_N=f_N\cdot\sigma.
\tag{PR1}
\]

Thus \(\langle Y_N^2\rangle_0=1\). Define

\[
\mathcal M_N(z)=\langle e^{zY_N}\rangle_0,\qquad \ell_{N,x}=(Gf_N)_x,\qquad m_{N,x}(z)=\frac{\langle\sigma_xe^{zY_N}\rangle_0}{\mathcal M_N(z)},
\tag{PR2}
\]

\[
\rho_{N,x}(z)=\frac{m_{N,x}(z)}{z\ell_{N,x}},\qquad \Omega_{N,x}(z)=\rho_{N,x}(z)^{-1}\quad(z>0).
\tag{PR3}
\]

The Gaussian source is strictly positive, so \(\ell_{N,x}>0\) for every site. At zero define both ratios to equal one, and extend them evenly to negative real \(z\). The companion source proof identifies \(\Omega_{N,x}(z)\) with the expected number of marked Taylor source labels in the component of the root \(x\), under the actual two-current positive-source ensemble. Repeated labels remain marked even if their source parity cancels.

For any nonzero nonnegative summable source \(g\), let \(s_g^2=\langle(g\cdot\sigma)^2\rangle_0\), \(\ell_x=(Gg)_x\), and let \(m_x(z)\) be its tilted magnetization. The positive Taylor expansion, the marked pairing inequality, and the root-multiplicity identity give

\[
e^{-z^2s_g^2/2}\le\frac{m_x(z)}{z\ell_x}\le1.
\tag{PR4}
\]

For clarity, the lower bound uses \(\langle\sigma_x\sinh(zg\cdot\sigma)\rangle_0\ge z\ell_x\) and \(\langle e^{zg\cdot\sigma}\rangle_0\le e^{z^2s_g^2/2}\). The upper bound follows because the root component has an odd, hence at least one, number of source labels. It can alternatively be obtained by integrating the positive-field covariance domination. In particular,

\[
e^{-z^2/2}\le\rho_{N,x}(z)\le1,\qquad 1\le\Omega_{N,x}(z)\le e^{z^2/2}.
\tag{PR5}
\]

All tilts here are of the fixed zero-field infinite-volume law by \(e^{h\cdot\sigma}\), with \(h\in\ell^1\). They do not require uniqueness of an independently constructed Gibbs state at a nonzero field. Finite free boxes with truncated fields pass to these tilts because their exponents are uniformly bounded at each fixed source and the sources converge in \(\ell^1\).

## 2. The field comparison with the necessary cancellation

Let \(C_h(u,x)=\operatorname{Cov}_h(\sigma_u,\sigma_x)\). For a nonnegative field \(h\), the zero-field and tilted two-point functions obey

\[
\boxed{0\le G(u-x)-C_h(u,x)\le m_u(h)m_x(h).}
\tag{PR6}
\]

Here and below this is an entrywise inequality. It is not a claim that \(G-C_h\preceq m(h)m(h)^{\mathsf T}\).

**Proof.** Ding–Song–Sun gives \(C_h(u,x)\le G(u-x)\), including repeated marks. The second Griffiths inequality makes the uncentered two-point function nondecreasing as a nonnegative field is increased from zero. Consequently

\[
G(u-x)-C_h(u,x)=G(u-x)-\langle\sigma_u\sigma_x\rangle_h+m_u(h)m_x(h)\le m_u(h)m_x(h).
\]

Both comparisons hold first on finite free graphs and then for the summable-field tilt described above. Nonnegativity \(C_h(u,x)\ge0\), when used below, follows from FKG. This proves (PR6).

Consider a differentiable path of nonnegative sources \(g_s\), \(0\le s\le1\), with \(\delta g=\partial_sg_s\), and suppose \(s_{g_s}^2\le1\). Put \(\ell_{s,x}=(Gg_s)_x\) and \(\rho_{s,u}=m_{s,u}(z)/(z\ell_{s,u})\). Differentiation of the bounded tilt gives

\[
\partial_s\rho_{s,u}
=\frac{\sum_x\delta g_x\bigl(C_{zg_s}(u,x)-G(u-x)\bigr)+(1-\rho_{s,u})\partial_s\ell_{s,u}}{\ell_{s,u}}.
\tag{PR7}
\]

By (PR4), (PR6), and \(m_{s,x}(z)\le z\ell_{s,x}\),

\[
\boxed{
|\partial_s\rho_{s,u}|
\le z^2\sum_x|\delta g_x|\ell_{s,x}
+\frac{z^2}{2}\frac{|\partial_s\ell_{s,u}|}{\ell_{s,u}}.
}
\tag{PR8}
\]

Indeed \(1-\rho_{s,u}\le1-e^{-z^2/2}\le z^2/2\), and the first term in (PR7) is bounded by \(z^2\ell_{s,u}\sum_x|\delta g_x|\ell_{s,x}\). This step uses absolute coefficients in an entrywise comparison and retains the cancellation of the linear magnetization response. Since \(\rho_{s,u}\ge e^{-z^2/2}\), the same bound for \(\partial_s\Omega_{s,u}\) holds after multiplication by \(e^{z^2}\).

## 3. Translation of a Gaussian source

The retained native Gaussian and susceptibility estimates imply, uniformly for large real \(N\),

\[
V_N\asymp N^3\chi_N,\qquad V_{cN}/V_N\le C_c\quad(c\ge1\text{ fixed}),\qquad
\sup_x(Gw_{cN})_x\le C_c\chi_N,
\tag{PR9}
\]

where \(\chi_N=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G(x)\). The companion source proof gives the full Gaussian shell and Fourier argument. For any fixed \(A<\infty\), positivity also gives

\[
\ell_{N,u}\ge c_A b_N\chi_N\quad\text{if }|u|\le AN.
\tag{PR10}
\]

To see (PR10), retain the terms with \(\|x-u\|_\infty\le\lfloor N\rfloor\); on those terms \(w_N(x)\ge e^{-(A+\sqrt3)^2/2}\). Floors only change constants at large \(N\).

Let \(d\in\mathbb Z^3\), \(|d|\le N\), and use the convention \(T_df(x)=f(x+d)\). The fundamental theorem of calculus and elementary Gaussian bounds give

\[
|T_df_N(x)-f_N(x)|\le C\frac{|d|}{N}b_Nw_{2N}(x).
\tag{PR11}
\]

For example, along the segment \(x+sd\),

\[
|d\cdot\nabla w_N(x+sd)|\le\frac{|d|}{N}\frac{|x+sd|}{N}e^{-|x+sd|^2/(2N^2)}\le C\frac{|d|}{N}e^{-|x|^2/(8N^2)}.
\]

The constant is independent of \(x,d,N\) under \(|d|\le N\).

Set \(g_s=(1-s)f_N+sT_df_N\). Translation invariance and the triangle inequality for the covariance seminorm give \(s_{g_s}\le1\). With \(\delta g=T_df_N-f_N\), (PR9)–(PR11) show

\[
\sum_x|\delta g_x|\ell_{s,x}
\le C\frac{|d|}{N}\langle b_Nw_{2N}\cdot\sigma,g_s\cdot\sigma\rangle_0
\le C\frac{|d|}{N},
\tag{PR12}
\]

\[
|\partial_s\ell_{s,u}|\le C\frac{|d|}{N}b_N(Gw_{2N})_u\le C\frac{|d|}{N}b_N\chi_N.
\tag{PR13}
\]

If \(|u|,|u+d|\le AN\), translation identifies the endpoint values of \(\ell_{s,u}\) with \(\ell_{N,u}\) and \(\ell_{N,u+d}\). Their convex combination is at least \(c_A b_N\chi_N\). Thus the last quotient in (PR8) is at most \(C_A|d|/N\).

Translation invariance of the tilted expectation gives \(m_{u}(z;T_df_N)=m_{u+d}(z;f_N)\), with exactly the same convention for \(\ell\). Integrating (PR8) now proves the following result.

**Theorem 1 (relative profile regularity).** For every finite \(A,Z\), there is \(C_{A,Z}\) such that, at all sufficiently large real \(N\), all \(|u|,|v|\le AN\) with \(|v-u|\le N\), and \(0\le z\le Z\),

\[
\boxed{
|\rho_{N,v}(z)-\rho_{N,u}(z)|+|\Omega_{N,v}(z)-\Omega_{N,u}(z)|
\le C_{A,Z}z^2\frac{|v-u|}{N}.
}
\tag{PR14}
\]

The case \(z=0\) is its continuous extension. No susceptibility exponent lower bound is required for this estimate. Both the normalization and the marked magnetization denominator have been retained throughout.

## 4. Integrable local-score response after the complete source average

Use the companion positive-source two-current ensemble \(\mathcal Q_{u,N}^{z}\). For an edge \(e=\{u,v\}\) of the original lattice, its bounded sourced-current parity multiplier is

\[
\Psi_e=\bigl(\tanh\beta_c\bigr)^{1-2(n_1(e)\bmod2)},\qquad r_{N,z}=m_{N,v}(z)/m_{N,u}(z).
\tag{PR15}
\]

Let \(W\) be a lattice cube of radius \(R\ge2\) containing this edge in its interior. The variable \(\widehat K_W\) counts all Taylor labels connected to the wired set \(W\) after internal edges of \(W\) are deleted. Labels already in \(W\) are counted. The companion proof establishes the exact identity

\[
\Omega_{N,v}-\Omega_{N,u}
=r_{N,z}^{-1}\operatorname{Cov}_{\mathcal Q_{u,N}^{z}}(\Psi_e,\widehat K_W)
+\mathbb E_{\mathcal Q_{u,N}^{z}}M_W^{\mathrm{nr}}-\mathbb E_{\mathcal Q_{v,N}^{z}}M_W^{\mathrm{nr}},
\tag{PR16}
\]

and the uniform nonroot bound

\[
0\le\mathbb E_{\mathcal Q_{a,N}^{z}}M_W^{\mathrm{nr}}
\le Cz^2\left(\frac{R^2\chi_N}{N^3}+\frac{R^3}{N^3}\right),\qquad a\in\{u,v\}.
\tag{PR17}
\]

The Gaussian supremum estimate in (PR9) makes (PR17) uniform also for cubes centered at moving roots in a fixed macroscopic region. The signed difference of the two expectations is bounded in absolute value by their common upper bound. Combining (PR14), (PR16), and (PR17) gives

\[
\boxed{
\left|r_{N,z}^{-1}\operatorname{Cov}_{\mathcal Q_{u,N}^{z}}(\Psi_e,\widehat K_W)\right|
\le C_{A,Z}z^2\left(\frac1N+\frac{R^2\chi_N}{N^3}+\frac{R^3}{N^3}\right).
}
\tag{PR18}
\]

In particular take \(R_N=\max\{2,\lfloor N^\alpha\rfloor\}\) with any fixed \(0<\alpha<1/2\). The infrared bound \(\chi_N\le CN^2\) implies

\[
\sup_{\substack{e\text{ in }\{|x|\le AN\}\\0<z\le Z}}
\frac{\left|r_{N,z}^{-1}\operatorname{Cov}(\Psi_e,\widehat K_{W_N})\right|}{z^2}
\le C_{A,Z}\bigl(N^{-1}+N^{2\alpha-1}+N^{3\alpha-3}\bigr).
\tag{PR19}
\]

Every term on the right is integrable in \(dN/N\). Thus the particular covariance in (PR18), after the complete positive-source average, has a quantitative integrable bound. This is stronger than the endpoint status of the companion construction by itself. It is not an estimate for a fixed arbitrary remote odd source set, and not a mixing theorem for every local/exterior observable. With the Gaussian source, \(\widehat K_W\) includes random labels in \(W\); its current-count part is exterior, while its full label record is not strictly spatially separated.

There is also a limit to what this bound controls. Multiplying the available nonroot error by \(N\), as needed to identify a macroscopic spatial derivative, gives an upper bound containing \(R^2\chi_N/N^2\). The retained bounds do not make this tend to zero when \(R\to\infty\). Similarly, summing the adjacent-root bound over order \(N\) edges allows an order-one variation of \(\Omega\). The result establishes local response regularity and a particular averaged decorrelation, while retaining the macroscopic response.

## 5. The exact normalized radial flow

Let \(t=\log N\), put \(k_N=\tfrac12\partial_t\log V_N\), and define a probability measure on lattice sites and a dimensionless radial coordinate by

\[
\mu_N(x)=f_N(x)\ell_{N,x},\qquad q_N(x)=|x|^2/N^2.
\tag{PR20}
\]

Positivity gives \(\mu_N\ge0\), and its sum is \(\langle Y_N^2\rangle_0=1\). Direct differentiation of \(V_N\) gives

\[
\partial_t f_N(x)=(q_N(x)-k_N)f_N(x),\qquad \mathbb E_{\mu_N}q_N=k_N.
\tag{PR21}
\]

The Gaussian and fixed-factor variance bounds justify differentiating the summable source on compact \(N\)-intervals. They also give all fixed radial moments uniformly for large \(N\): for each integer \(j\ge0\), \(q_N^jw_N\le C_jw_{\sqrt2N}\), followed by covariance Cauchy–Schwarz in (PR9).

Differentiating the actual tilted expectation, with its own variance normalization, now yields the exact identity

\[
\boxed{
\partial_t\log\mathcal M_N(z)
=z\sum_x(q_N(x)-k_N)f_N(x)m_{N,x}(z)
=z^2\operatorname{Cov}_{\mu_N}\bigl(q_N,\rho_{N,\cdot}(z)\bigr).
}
\tag{PR22}
\]

No averaging of lattice centers, heat approximation, or discarded normalization derivative enters (PR22). It is valid at every fixed real \(z\) and \(N>0\). The sign of the covariance in (PR22) is not determined by the local profile estimate (PR14).

Define the normalized fourth-response profile

\[
a_N(x)=\frac{-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)}{\ell_{N,x}}
=3-\frac{\langle\sigma_xY_N^3\rangle_0}{\ell_{N,x}}.
\tag{PR23}
\]

The marked pairing gives \(a_N(x)\ge0\). The second Griffiths inequality, applied to \(\sigma_x\sigma_u\) and \(\sigma_v\sigma_w\) and summed with nonnegative source coefficients, gives \(\langle\sigma_xY_N^3\rangle_0\ge\ell_{N,x}\langle Y_N^2\rangle_0=\ell_{N,x}\). Thus \(0\le a_N(x)\le2\), including repeated spin labels. Multilinearity gives

\[
\mathbb E_{\mu_N}a_N=B_N,\qquad B_N=-\kappa_4(Y_N,Y_N,Y_N,Y_N)=3-\langle Y_N^4\rangle_0.
\tag{PR24}
\]

For each fixed source, the expansion at zero is

\[
\rho_{N,x}(z)=1-\frac{a_N(x)}6z^2+O(z^4),\qquad
\Omega_{N,x}(z)=1+\frac{a_N(x)}6z^2+O(z^4).
\tag{PR25}
\]

These remainders are uniform in \(N,x\) on a fixed sufficiently small complex disk. Indeed the entire marked numerator

\[
\frac{\langle\sigma_x\sinh(zY_N)\rangle_0}{z\ell_{N,x}}
=\sum_{n\ge0}\frac{\langle\sigma_xY_N^{2n+1}\rangle_0}{\ell_{N,x}(2n+1)!}z^{2n}
\tag{PR26}
\]

has constant coefficient one and coefficients between zero and \(1/(2^nn!)\). The same Gaussian coefficient bound applies to \(\mathcal M_N\). On \(|z|\le r\) with \(e^{r^2/2}-1<1\), both series differ from one by less than one, so their ratios have uniform analytic bounds on a smaller disk. This proves the claimed uniform expansion and justifies its use under \(\mu_N\), whose radial moments are bounded.

Either expand (PR22), or directly differentiate the fourth cumulant using (PR21), to obtain

\[
\boxed{\partial_t B_N=4\operatorname{Cov}_{\mu_N}(q_N,a_N).}
\tag{PR27}
\]

For the direct verification, \(-4\kappa_4(\partial_tY_N,Y_N,Y_N,Y_N)=4\sum_x(q_N(x)-k_N)\mu_N(x)a_N(x)\). This is an exact signed radial formula. Moreover, dividing (PR14) by \(z^2\) and sending \(z\downarrow0\) in (PR25) proves

\[
|a_N(v)-a_N(u)|\le C_A\frac{|v-u|}{N}
\tag{PR28}
\]

in the same macroscopic region. Smooth spatial variation of this bounded response profile still permits a nonzero radial covariance.

## 6. Relation to the surviving two-pin energy

To specify the energy variable, set \(X_N(a)=b_N\sum_x w_N(x-a)\sigma_x\), \(K_N=N^2|\nabla_aX_N(0)|^2\), and \(d_N=-\operatorname{Cov}_0(K_N,Y_N^2)\). The retained native Gaussian heat calculation gives

\[
\partial_t B_N=4c_NB_N-12d_N+e_N,\qquad c_N=3-k_N,\qquad |e_N|\le Ce^{-cN}.
\tag{PR29}
\]

The companion `gaussian-pinning-residual.md` proves an exact positive decomposition \(d_N=P_N+R_N\). Here \(P_N\) is the full two-mark Gram projection, and \(R_N\) is the positive weighted difference of opposite-pin and aligned-pin conditional gradient variances. It also proves \(P_N\asymp\chi_N/N^3\) and \(P_N/B_N\in L^1(dN/N)\). The retained native Binder lower bound makes \(e_N/B_N\) integrable as well. Combining (PR27) and (PR29) therefore gives

\[
\boxed{
\frac{\operatorname{Cov}_{\mu_N}(q_N,a_N)}{B_N}
=c_N-3\frac{R_N}{B_N}+\varepsilon_N,
\qquad \varepsilon\in L^1(dN/N).
}
\tag{PR30}
\]

The exact error is \(\varepsilon_N=-3P_N/B_N+e_N/(4B_N)\). This relates the root-source profile to the same surviving critical response isolated by the pinning decomposition. The local covariance estimate (PR18) does not eliminate \(R_N\), or supply the sign or convergent integral of the radial covariance on the left.

## 7. The remaining scalar convergence condition

Fix any sequence of distinct positive \(z_j\) tending to zero. By (PR22), convergence of the improper integrals

\[
\int_{\log N_0}^{\infty}
\operatorname{Cov}_{\mu_{e^t}}\bigl(q_{e^t},\rho_{e^t,\cdot}(z_j)\bigr)\,dt
\quad\text{for every }j
\tag{PR31}
\]

is necessary and sufficient for the full family of normalized scalar laws \(Y_N\), \(N\to\infty\), to converge in distribution. In that case all scalar moments also converge.

**Proof.** The sub-Gaussian bound \(\mathcal M_N(z)\le e^{z^2/2}\) on real \(z\) gives tightness, uniform integrability of every power, and uniform exponential moments. It also bounds the entire functions on every complex disk by \(e^{|z|^2/2}\), so every sequence of scales has a locally uniformly convergent entire subsequence. Integrating (PR22) makes (PR31) equivalent to the existence of a limit for each \(\log\mathcal M_N(z_j)\), and hence for \(\mathcal M_N(z_j)\). Any two entire subsequential limits then agree at the \(z_j\) and at their accumulation point zero, so the analytic identity theorem makes them identical. Their restrictions to the imaginary axis determine the same probability law. Tightness then proves convergence for all real scales, and uniform integrability gives moment convergence. Conversely, distributional convergence together with the same exponential-moment control yields convergence of \(\mathcal M_N(z_j)\), and the integrated identity gives (PR31). No interchange of an infinite-time integral and a formal Taylor series is used.

Absolute integrability would be a sufficient stronger condition, but (PR31) only asks for convergence of the signed integrals. The new source-covariance estimate in Section 4 does not establish them: it controls adjacent lattice roots and a particular current observable, whereas (PR31) concerns a macroscopic radial covariance with the variance centering retained.

Even a proof of (PR31) for this Gaussian scalar would leave the original problem's full joint field law, fixed pure-power amplitude, non-Gaussianity, and conformal/OS requirements to be supplied. In particular the variance flow still requires a single exponent \(\kappa\) and convergence of the centered primitive \(\int(k_N-\kappa)\,d\log N\) to obtain a finite nonzero pure-power amplitude. No result in this note proves that primitive converges.
