# A fourth-cumulant frame and a fixed-source energy envelope

Development 53 (FF), Ising 3.3.5, 2026-10-09 UTC. Author checkpoint; authors: complex_strip_author, root and same_component_moment_check41. All three contributed derivations and hand checks; none supplies an independent review vote. Proposed canonical destination: work/fourth-frame-source-envelope.md. BU51 and TF52 are explicitly identified development premises, not silently treated as independently adopted.

The first result is a dimension-independent operator bound for the pure fourth cumulant at every finite real field. Its output norm is the full Hilbert--Schmidt norm on three ordered observer slots. The proof uses the BU third matrix frame, the old PM third-cumulant drift, and a finite diffusion integration-by-parts identity proved below. The second result pays the complete source-leg term of the original fourth-energy flow by an auxiliary supremum over deterministic sources in the original coefficient cube. The supremum starts exactly at the original zero-field fourth energy. The fifth-energy supremum remains unpaid, so the original positive-time relative budget remains open.

## 1. The unchanged experiment and the two frames

Let \(\Lambda\) be a finite zero-field pair ferromagnet, with finite couplings \(J_{xy}\ge0\) and full source \(X_w=\sum_{x\in\Lambda}w_x\sigma_x\), \(w_x\ge0\). Fix the original observation set \(I\subseteq\Lambda\) and its prescribed rates \(q_i\ge0\), extended by zero off \(I\). Write
\[
 F_i=E_0X_w\sigma_i,\qquad V=E_0X_w^2,\qquad
 q_iF_i\le\alpha w_i,\quad \alpha\ge0.
\]
Keep the original source-active observer set \(I_*=\{i\in I:q_i>0,F_i>0\}\),
\[
 s_i=\sqrt{q_i}\sigma_i,\quad A=\operatorname{Cov}_0(s),\quad
 \rho=\|A\|_{\rm op}\le\alpha,\quad c=2+\sqrt{2/e}<3 .
 \tag{FF1}
\]
Every original source coefficient and every observation record is retained. The omitted tensor slots are identically zero: zero rates vanish literally, and a component with \(F_i=0\) contains no positive \(w\)-source and factors from every \(X_b\) with \(0\le b\le w\). The old BU1--4 source/Schur argument gives the displayed covariance norm.

At any finite real physical field \(h\), define operators with fixed, possibly signed input \(v\in\ell^2(I_*)\):
\[
 {\mathsf H}_h v=\kappa_{3,h}(v\cdot s,s,s),\qquad
 {\mathsf Q}_h v=\kappa_{4,h}(v\cdot s,s,s,s).
 \tag{FF2}
\]
The output norms are respectively \(\operatorname{HS}(I_*^2)\) and \(\operatorname{HS}(I_*^3)\). All sums use ordered labelled occurrences, including coincident physical sites.

The normalized BU11 matrix frame, multiplied on its input by \(v_i(h)=\operatorname{Var}_h\sigma_i\le1\), gives the first bound
\[
 \sup_h\|{\mathsf H}_h\|_{\ell^2\to\mathrm{HS}}\le
 M:=c\rho^{3/2}.
\]
The new bound proved in Sections 2--3 is
\[
 \boxed{\quad
 \sup_h\|{\mathsf Q}_h\|_{\ell^2\to\mathrm{HS}}
 \le 2\sqrt6\,e^{1/6}c\rho^2\le 6c\rho^2 .
 \quad}                                                        \tag{FF3}
\]
This assertion concerns one common field in every column of \(\mathsf Q\). It is not a frame bound for independently chosen fields in different columns.

## 2. A finite diffusion identity without a dimension factor

Fix a real offset field \(h^0\) for this analytic lemma and put
\[
 m(z)=E_{h^0+\sqrt q\,z}s,\qquad C(z)=Dm(z)=\operatorname{Cov}_{h^0+\sqrt q\,z}(s).
\]
The already paid all-real-field covariance bound gives
\(0\preceq C(z)\preceq\rho I\). It does not assert \(C(z)\preceq A\).
The finite drift \(m\) is bounded and smooth, with globally bounded derivatives and Lipschitz constant \(\rho\). Let
\[
 dZ_u=m(Z_u)\,du+dB_u,\qquad Z_0=z,\qquad
 L=\tfrac12\Delta+m\cdot\nabla,\qquad P_uf(z)=E_zf(Z_u).
 \tag{FF4}
\]
With \(h^0=0,z=0\), this is exactly the original innovations diffusion of TF/PM: the physical record is \(z_t=ts+B_t^{\rm signal}\), and \(|s(\sigma)|^2=\sum_iq_i\) is constant. Other starting points and offsets in this section only prove a uniform field estimate. Every energy expectation in Sections 4--5 uses the original zero-field spin-plus-noise law.

The derivative flow \(J_u=D_zZ_u\) obeys
\(\dot J_u=C(Z_u)J_u\), so \(\|J_u\|_{\rm op}\le e^{\rho u}\).
For \(\tau>0\), define the centered score
\[
 \xi_\tau=\frac1\tau\int_0^\tau J_u^{\mathsf T}\,dB_u,\qquad
 E_z\xi_\tau=0,\qquad
 \operatorname{Cov}_z(\xi_\tau)\preceq
 \frac{K_\rho(\tau)}{\tau^2}I,\quad
 K_\rho(\tau)=\frac{e^{2\rho\tau}-1}{2\rho}.
 \tag{FF5}
\]
The covariance bound follows from Ito isometry on each signed direction and the bound for \(J_u\). Set \(K_0(\tau)=\tau\).

For a bounded smooth finite-Hilbert-valued function \(f\) with bounded derivatives, the following derivative formula is enough:
\[
 D P_\tau f(z)=E_z[f(Z_\tau)\otimes\xi_\tau].
 \tag{FF6}
\]
Here the tensor is the operator sending \(v\) to
\(E_z[f(Z_\tau)\langle\xi_\tau,v\rangle]\).
To verify FF6 without invoking an additional stochastic differentiation theorem, fix a deterministic \(v\). Multiply the backward-semigroup martingale \(P_{\tau-u}f(Z_u)\) by \(\int_0^u\langle J_rv,dB_r\rangle\). Ito's product rule and expectation give
\[
 E_z\!\left[f(Z_\tau)\int_0^\tau\langle J_uv,dB_u\rangle\right]
 =\int_0^\tau E_z[D P_{\tau-u}f(Z_u)J_uv]\,du
 =\tau D P_\tau f(z)v .
\]
The last equality is the derivative of \(P_uP_{\tau-u}f=P_\tau f\) through the flow at time \(u\). All integrands are square integrable in this finite system. The score contains \(J_u\), not its inverse, and no future-dependent stochastic integrand is introduced.

The Hilbert--Schmidt consequence is
\[
 \boxed{\quad
 \|D P_\tau f(z)\|_{\rm HS}^2
 \le \frac{K_\rho(\tau)}{\tau^2}
       E_z\|f(Z_\tau)-P_\tau f(z)\|^2
 \le\frac{K_\rho(\tau)}{\tau^2}\|f\|_\infty^2 .
 \quad}                                                        \tag{FF7}
\]
For completeness, choose an orthonormal basis in the output Hilbert space. For each scalar output coordinate \(g\), the score covariance bound gives
\(\|E(g\xi_\tau)\|_2^2\le[K_\rho(\tau)/\tau^2]E g^2\), by testing a unit input vector and Cauchy--Schwarz. Sum over output coordinates, after centering \(f\). This produces \(E\|f-Ef\|^2\), not an input- or output-dimension multiple of \(\|f\|_\infty^2\). These are standard diffusion integration-by-parts and Hilbert-space covariance steps; their complete finite proof is supplied here.

## 3. Pay the pure fourth frame using the old third drift

Fix \(v\) once and write \(H_v(z)={\mathsf H}_{h^0+\sqrt qz}v\), \(C=C(z)\). The \(k=3\) case of old PM26 gives the exact matrix equation
\[
 L H_v=-C H_v-H_v C-{\mathsf H}_{h^0+\sqrt qz}(Cv).
 \tag{FF8}
\]
The three terms are the three singleton-versus-pair splits by occurrence labels. The last term is a pointwise linear contraction at the indicated field; \(Cv\) is not differentiated as a new observable. The same identity can be obtained by differentiating
\(\Delta\log Z=\sum_iq_i-|\nabla\log Z|^2\) three times. Thus no higher-cumulant sign or omitted trace is being assumed.

The old frame and covariance cap give
\[
 \sup_z\|H_v(z)\|_{\rm HS}\le M\|v\|_2,\qquad
 \sup_z\|L H_v(z)\|_{\rm HS}\le3\rho M\|v\|_2.
 \tag{FF9}
\]
Dynkin's formula yields
\[
 H_v=P_\tau H_v-\int_0^\tau P_u L H_v\,du .
\]
All derivatives of these finite cumulants are bounded for each fixed model. Apply FF7 to both terms and differentiate this identity. The integrable estimate near zero is \(u^{-1/2}\), so passage of the derivative under the integral is justified. Since \(K_\rho(u)\le u e^{2\rho u}\), it follows that
\[
 \begin{split}
 \|D H_v(z)\|_{\rm HS}
 &\le\frac{\sqrt{K_\rho(\tau)}}{\tau}M\|v\|_2
       +3\rho M\|v\|_2\int_0^\tau
                         \frac{\sqrt{K_\rho(u)}}u\,du\\
 &\le M e^{\rho\tau}
                  (\tau^{-1/2}+6\rho\tau^{1/2})\|v\|_2 .
 \end{split}                                                   \tag{FF10}
\]
The derivative \(D H_v\), with its two matrix slots and new derivative slot, is exactly \({\mathsf Q}_h v\) in the full ordered HS norm. For \(\rho>0\), choose the analytic smoothing parameter \(\tau=1/(6\rho)\). This proves FF3 because \(2\sqrt6e^{1/6}<6\); for example \(e^{1/6}\le6/5\) and \(\sqrt6<5/2\) suffice. This \(\tau\) is not the observation time \(t\). If \(\rho=0\), the effective observer is empty and all these operators are zero.

The argument uses the Ising third-drift equation in addition to a bounded frame. It does not differentiate a numerical bound for \(\mathsf H\), nor convert an injective analytic norm into an HS norm. The generic analytic counterexamples in old ET15 therefore remain outside its assumptions.

## 4. The actual source-leg fluctuation

Return to the original zero-field experiment, fixed \(w,q,I_*\), and actual observation time \(t\ge0\). For each fixed deterministic \(b\) with \(0\le b\le w\), put
\[
 X_b=\sum_xb_x\sigma_x,\quad
 r_b=\operatorname{Cov}_h(X_b,s),\quad
 \Theta_b=\kappa_{3,h}(X_b,s,s),\quad
 U_b=\kappa_{4,h}(X_b,s,s,s),\quad
 W_b=\kappa_{5,h}(X_b,s,s,s,s),
\]
\[
 E_{4,b}(t)=E_{\rm actual}\|U_b\|_{\rm HS}^2,\qquad
 E_{5,b}(t)=E_{\rm actual}\|W_b\|_{\rm HS}^2,\qquad
 \bar r_b(t)=E_{\rm actual}r_b .
 \tag{FF11}
\]
All fields on one line are the same realized \(h(t)\). The fixed source \(b\) need not satisfy a new adaptation inequality against itself. It is evaluated in the original experiment.

The all-time actual-law Poincare inequality proved in TF, applied first to \(r_b\) and then to the odd tensor \(\Theta_b\), gives
\[
 E\|r_b-\bar r_b\|_2^2
 \le K_\rho(t)E\|\Theta_b\|_{\rm HS}^2
 \le K_\rho(t)^2 E_{4,b}(t).
 \tag{FF12}
\]
Indeed \(\nabla r_b=\Theta_b\), \(\nabla\Theta_b=U_b\), and the zero-field spin-flip symmetry makes \(E\Theta_b=0\). No source-order claim for squared fourth tensors is used.

The source-leg in old PM27--28 is \({\mathsf Q}_{h(t)}r_b\). FF3 and FF12 pay its fluctuation part:
\[
 \boxed{\quad
 2E|\langle U_b,{\mathsf Q}_{h(t)}(r_b-\bar r_b)\rangle|
 \le12c\rho^2K_\rho(t)E_{4,b}(t).
 \quad}                                                        \tag{FF13}
\]
The centered input can be signed; FF3 already allows signed inputs. The operator, input and fourth tensor here all share one actual output. Replacing them by fields from different reveal times would not be this estimate.

## 5. A deterministic source cube pays the remaining source leg

Define the compact coefficient cube and its two energy envelopes by
\[
 \mathcal B_w=\{b\in\mathbb R^\Lambda:0\le b_x\le w_x\},\qquad
 {\mathfrak F}_4(t)=\max_{b\in\mathcal B_w}E_{4,b}(t),\qquad
 {\mathfrak F}_5(t)=\max_{b\in\mathcal B_w}E_{5,b}(t).
 \tag{FF14}
\]
Every member shares the same original spin law, observations, rates and normalization \(V\). In particular no member is recalibrated using \(F_b\). The old zero-field negative-fourth kernel, linear in the nonnegative source, gives
\[
 {\mathfrak F}_4(0)=E_{4,w}(0)=T_0(w).
 \tag{FF15}
\]
This uses only the zero-field sign, with all repeated labels, as already used in SE5--7. It asserts no source-order comparison at positive time.

For fixed \(b,t\), the coefficients of the deterministic mean source satisfy
\[
 d_i(t,b):=\sqrt{q_i}\,\bar r_{b,i}(t)
          =q_i E\operatorname{Cov}_{h(t)}(X_b,\sigma_i),\qquad
 0\le d_i(t,b)\le q_iF_i\le\alpha w_i .
\]
Outside \(I_*\), either \(q_i=0\) or \(\operatorname{Cov}_h(X_b,\sigma_i)=0\), so \(d_i=0\); extend \(d\) to all of \(\Lambda\) in this way. Positivity is ferromagnetic association at every mixed field; the upper bound uses \(b\le w\) only for the linear covariance cap. When \(\alpha>0\), \(d/\alpha\) is one deterministic member of \(\mathcal B_w\). Consequently
\[
 {\mathsf Q}_{h(t)}\bar r_b(t)=\kappa_{4,h(t)}(X_d,s,s,s),\qquad
 E\|{\mathsf Q}_{h(t)}\bar r_b(t)\|_{\rm HS}^2
       \le\alpha^2{\mathfrak F}_4(t),
\]
\[
 2|E\langle U_b,{\mathsf Q}_{h(t)}\bar r_b(t)\rangle|
 \le2\alpha\sqrt{E_{4,b}(t){\mathfrak F}_4(t)}
 \le2\alpha{\mathfrak F}_4(t).
 \tag{FF16}
\]
The coefficients \(d(t,b)\) may depend deterministically on \(t\), but they are not differentiated and are not inserted into a new stochastic experiment. The maximum definition, rather than an unproved posterior source-order inequality, pays their energy.

Old PM28 remains an identity for each fixed \(b\). Drop its nonpositive covariance-slot contraction; pay its three pair-versus-pair terms by TF4 and its source leg by FF13/16. This gives
\[
 E_{4,b}'(t)\le E_{5,b}(t)
 +\{b_\rho(t)+12c\rho^2K_\rho(t)\}E_{4,b}(t)
 +2\alpha{\mathfrak F}_4(t),\qquad
 b_\rho(t)=6c\rho^{3/2}\sqrt{K_\rho(t)} .
 \tag{FF17}
\]
All frame and Poincare constants are built from the original \(w,q\), so FF17 is valid for every \(b\) in the one cube without new adaptation assumptions.

Here is the passage to the envelope, with no derivative of a maximizing source. In a fixed finite model, \(f(b,t)=E_{4,b}(t)\) and \(\partial_tf(b,t)\) are jointly continuous on \(\mathcal B_w\) times every compact time interval: cumulants are linear in \(b\), all finite cumulants and their generator derivatives are bounded uniformly over this cube, and the original Brownian coupling is continuous. Hence \(\mathfrak F_4\) is continuous and locally Lipschitz. For a sequence \(h_n\downarrow0\) realizing its upper right Dini derivative, choose a maximizer \(b_n\) at \(t+h_n\). A compact subsequence converges to a maximizer \(b_*\) at \(t\), and
\[
 \frac{\mathfrak F_4(t+h_n)-\mathfrak F_4(t)}{h_n}
 \le\frac1{h_n}\int_t^{t+h_n}\partial_u f(b_n,u)\,du
 \longrightarrow\partial_t f(b_*,t).
\]
Taking the bound FF17 proves
\[
 \boxed{\quad
 D^+{\mathfrak F}_4(t)\le{\mathfrak F}_5(t)
 +\{b_\rho(t)+12c\rho^2K_\rho(t)+2\alpha\}{\mathfrak F}_4(t).
 \quad}                                                        \tag{FF18}
\]

For a useful exact integrated statement set
\[
 \Psi_\rho(t)=3\sqrt2c\{\sqrt{e^{2\rho t}-1}
                         -\arctan\sqrt{e^{2\rho t}-1}\},\qquad
 \Lambda_{\alpha,\rho}(t)=2\alpha t+\Psi_\rho(t)
                  +3c(e^{2\rho t}-1-2\rho t).
\]
These are finite for every finite \(t\), with the continuous zero-\(\rho\) interpretation. Since \(\Lambda'=b_\rho+12c\rho^2K_\rho+2\alpha\), local Lipschitz continuity and FF18 give
\[
 \boxed{\quad
 E_{4,w}(t)\le{\mathfrak F}_4(t)
 \le e^{\Lambda_{\alpha,\rho}(t)}
   \left[T_0(w)+\int_0^t e^{-\Lambda_{\alpha,\rho}(u)}
                              {\mathfrak F}_5(u)\,du\right].
 \quad}                                                        \tag{FF19}
\]
If \(\alpha=0\), or the effective observer is empty, all displayed source energies vanish; no division by \(\alpha\), \(\rho\), \(T_0\), or \(V\) is required. If \(V>0\), dividing the whole inequality by \(6V\) preserves the original normalization.

## 6. What is and is not paid

FF3 is a full-HS pure fourth frame at one common mixed field. FF13 is a relative-to-current-energy payment of the source-leg fluctuation. FF18--19 also absorb the deterministic mean source leg into an envelope whose initial value is exactly \(T_0(w)\). These estimates use the fixed original source cube and actual output law throughout. The elementary semigroup gradient identity and the old PM drift are credited as such; the new combination supplies the frame and envelope interface.

The positive quantity \(\mathfrak F_5\) in FF19 has no relative bound in this note. In particular it cannot be discarded, and FF19 is not a closed Gronwall bound by \(T_0(w)\). The known SE zero-time sixth-energy and curvature bounds do not provide a common positive-time control of this remaining integral. No source-order inequality at positive time, different-field fourth frame, complete-observation passage, original-scale non-Gaussian amplitude or conformal limit is asserted. The original three-dimensional question remains open.

The companion source record specifies the fresh bounded reads of PM/BU/RV/SE/ET, the development status of BU51 and TF52, the narrow routing searches and all author-side checks. No new external high-order sign theorem is used. All mathematics was by hand; no mathematical program, enumeration, simulation or old test was run, and only new batch53 scratch files are written.
