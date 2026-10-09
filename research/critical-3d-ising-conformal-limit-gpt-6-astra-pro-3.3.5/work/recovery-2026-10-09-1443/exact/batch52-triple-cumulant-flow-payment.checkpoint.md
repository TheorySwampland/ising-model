# A finite positive-time payment for the triple-cumulant contraction

Development 52 (TF), Ising 3.3.5, 2026-10-09 UTC. Unfrozen author checkpoint. Authors: complex_strip_author, root and same_component_moment_check41; all contributed hand derivations and checks, and none is an independent reviewer. Proposed canonical destination: work/triple-cumulant-flow-payment.md.

This short note bounds the three-cumulant times three-cumulant term in the old PM28 energy flow by a dimension-independent multiple of the same current fourth energy, at every finite time. It keeps the fixed original source and actual Gaussian output law. A standard diffusion-gradient argument supplies an all-time output Poincare bound, improving the old short-time constant in this application. The fifth-energy and source-leg terms remain explicit and unpaid. The input BU11 is newly frozen development 51 and is still awaiting its complete independent review; no adoption or review vote for BU51 is asserted here.

## 1. Fixed original experiment

Use the finite zero-field pair ferromagnet, whole nonnegative source \(X=\sum_xw_x\sigma_x\), original \(F_i=E_0X\sigma_i\), \(V=E_0X^2\), and prescribed \(q_i\ge0\) of BU1--4. Assume \(q_iF_i\le\alpha w_i\). On the effective set \(I_*=\{i:q_i>0,F_i>0\}\), put \(s_i=\sqrt{q_i}\sigma_i\), \(A=\operatorname{Cov}_0(s)\), \(\rho=\|A\|_{\rm op}\le\alpha\), and \(c=2+\sqrt{2/e}\). Source-free and zero-rate original records are retained; only their identically zero source tensor slots are omitted.

Under the original Brownian observation \(z_t=ts+B_t\), the physical posterior field is \(h_i(t)=\sqrt{q_i}(z_t)_i\). At that same field define
\[
 \Theta_{ab}=\kappa_{3,h}(X,s_a,s_b),\quad
 U_{abc}=\kappa_{4,h}(X,s_a,s_b,s_c),\quad
 W_{abci}=\kappa_{5,h}(X,s_a,s_b,s_c,s_i),
\]
\[
 T_{i,bc}=\kappa_{3,h}(s_i,s_b,s_c),\quad
 C_{ai}=\operatorname{Cov}_h(s_a,s_i),\quad
 r_i=\operatorname{Cov}_h(X,s_i).
 \tag{TF1}
\]
All index sums are ordered and retain repeated physical occurrences. Set
\(\mathcal E_4(t)=E_{\rm actual}\|U_t\|_{\rm HS}^2\),
\(\mathcal E_5(t)=E_{\rm actual}\|W_t\|_{\rm HS}^2\), and
\(T_0=\mathcal E_4(0)=6VJ_I\) when \(V>0\). No moving source is inserted into these definitions.

## 2. A matrix frame and the actual diffusion

At a real field let \(v_i=\operatorname{Var}_h\sigma_i\), and use the normalized matrix \(M_i\) of BU8--11. The map \(T:\ell^2(I_*)\to\operatorname{HS}(I_*^2)\) has columns
\[
 T_i=\sqrt{q_i}v_iM_i.
\]
BU11 bounds the columns \(\sqrt{q_i}M_i\) as an operator by \(c\rho^{3/2}\). Multiplication of its input by the diagonal \(0<v_i\le1\) therefore proves
\[
 \|T\|_{\ell^2\to\mathrm{HS}}\le c\rho^{3/2},\qquad
 S_{abc}:=\sum_i\Theta_{ai}T_{i,bc},\quad
 \|S\|_{\rm HS}\le c\rho^{3/2}\|\Theta\|_{\rm HS}.
 \tag{TF2}
\]
The second assertion applies the operator to each row of \(\Theta\) and sums the row squares. It uses neither a sign of a third cumulant nor a source-order comparison. The matrices and tensors in TF2 all belong to one common actual posterior; the different-past sum in BU28 is not identified with this quantity.

Keep the finite system and all rates fixed. In PM's actual observation filtration,
\[
 dz_t=m(z_t)\,dt+d\mathcal W_t,\quad z_0=0,\qquad
 m(z)=E_{\sqrt q\,z}s,\quad Dm(z)=C_{\sqrt q\,z},
 \qquad 0\preceq Dm(z)\preceq\rho I.
\]
Here \(\mathcal W_t\) is the innovations Brownian motion, distinct from the tensor \(W\) in TF1. The drift is time homogeneous because \(|s(\sigma)|^2=\sum_iq_i\) is constant, so PM3's likelihood has no spin-dependent time correction. It is bounded and smooth in this fixed finite system, and globally Lipschitz with constant \(\rho\). This uses the already paid covariance-operator cap, not a Loewner comparison \(C_h\preceq A\).

The globally Lipschitz drift identifies the actual process from zero with this unique Markov diffusion. Let \(P_u\) be its transition semigroup, also defined from an arbitrary deterministic initial point for the gradient calculation only. Its derivative flow \(J_u\) solves \(\dot J_u=C(z_u)J_u\), whence \(\|J_u\|_{\rm op}\le e^{\rho u}\); no commutation of covariances at different times is needed. For a smooth bounded function \(f\) with bounded gradient, differentiation of the flow followed by Cauchy--Schwarz gives
\[
 |\nabla P_u f|^2\le e^{2\rho u}P_u|\nabla f|^2.
\]
The backward-semigroup martingale \(P_{t-u}f(z_u)\), started from the deterministic point zero, therefore gives
\[
 \operatorname{Var}_{\rm actual}f(z_t)
 =\int_0^tP_u|\nabla P_{t-u}f|^2(0)\,du
 \le K_\rho(t)\,E_{\rm actual}|\nabla f(z_t)|^2,\qquad
 K_\rho(t)=\frac{e^{2\rho t}-1}{2\rho}.
\]
At \(\rho=0\), set \(K_0(t)=t\). This is a finite-time variance identity for the actual transition law, not the invariant Langevin diffusion used in old PF7. The bounded drift, its bounded derivative, and the finite-dimensional Brownian flow justify differentiation and Ito's formula; smooth cutoffs give the same inequality for the bounded finite cumulants used here. No infinite-volume or limiting-time statement is required. The general gradient/variance method is standard; its all-time constant for this specific actual law is the application being made.

Spin-flip symmetry makes every \(\Theta_{ab}(z)\) odd and the actual law of \(z_t\) even, so \(E\Theta_{ab}(z_t)=0\). Also \(\partial_{z_i}\Theta_{ab}=U_{abi}\). Applying the preceding variance bound entry by entry and summing yields, for every finite \(t\ge0\),
\[
 E_{\rm actual}\|\Theta_t\|_{\rm HS}^2
       \le K_\rho(t)\,\mathcal E_4(t).
 \tag{TF3}
\]
The parity and derivative step is exactly the old PM13--14 mechanism with the fixed source \(X\); the constant has changed. The law remains the original spin-plus-noise law.

Combining TF2--3 with Cauchy--Schwarz under the actual output law gives the new contraction payment
\[
 \boxed{\quad
 6E_{\rm actual}|\langle U_t,S_t\rangle|
 \le b_\rho(t)\,\mathcal E_4(t),\qquad
 b_\rho(t)=6c\rho^{3/2}\sqrt{K_\rho(t)} .
 \quad}
 \tag{TF4}
\]
Thus in particular the absolute value of \(6E\langle U,S\rangle\) obeys this bound. All constants are independent of the graph, source support and number of observations.

## 3. The residual in the original energy identity

For notation only, at each realized field form
\[
 Y_h=\sum_i r_i(h)s_i
      =\sum_iq_i\operatorname{Cov}_h(X,\sigma_i)\sigma_i,
\]
\[
 (C_1U)_{abc}=\sum_iC_{ai}U_{ibc},\qquad
 \mathscr R(t)=\mathcal E_5(t)
       -6E\langle U_t,C_1U_t\rangle
       -2E\langle U_t,\kappa_{4,h(t)}(Y_{h(t)},s,s,s)\rangle.
 \tag{TF5}
\]
The source \(Y_h\) on this line just denotes a contraction: its coefficients are held fixed when forming that cumulant. It is not substituted for the experiment's fixed source, differentiated as a new observable or treated as a deterministic initial source. Its nonnegative coefficients satisfy \(q_i\operatorname{Cov}_h(X,\sigma_i)\le\alpha w_i\), but this does not sign its fourth-tensor inner product with \(U\).

Old PM28, with exactly the tensors TF1, says
\[
 \mathcal E_4'(t)=\mathscr R(t)-6E\langle U_t,S_t\rangle.
 \tag{TF6}
\]
The factor six consists of the three \(2+2\) placements and the factor two from differentiating the square; their contractions agree by the symmetry of \(U\). The negative covariance-slot term is already inside \(\mathscr R\) and is nonpositive because \(C_h\succeq0\). TF4 therefore gives
\[
 \boxed{\ |\mathcal E_4'(t)-\mathscr R(t)|
                     \le b_\rho(t)\mathcal E_4(t),\quad t\ge0.\ }
 \tag{TF7}
\]
This pays this specific positive-time term by the current fourth energy. It does not assert that the remaining \(\mathscr R\) is nonpositive or controlled by that energy.

## 4. The finite cumulative coefficient and remaining gap

For every finite \(t\ge0\), elementary integration gives
\[
 \Psi_\rho(t)=\int_0^t b_\rho(u)\,du
 =3\sqrt2\,c\left\{\sqrt{e^{2\rho t}-1}
                 -\arctan\sqrt{e^{2\rho t}-1}\right\}<\infty.
 \tag{TF8}
\]
For \(\rho>0\), use \(v=\sqrt{e^{2\rho u}-1}\), so that the integral becomes
\(3\sqrt2c\int_0^{\sqrt{e^{2\rho t}-1}}v^2/(1+v^2)\,dv\).
At small positive \(\rho t\), \(\Psi_\rho(t)\sim4c(\rho t)^{3/2}\).
At \(\rho=0\), \(\Psi_0=0\). No expansion of the posterior energy in time is used.

Without assigning a sign to \(\mathscr R\), TF7 yields the exact comparison bounds
\[
 \frac d{dt}\{e^{-\Psi_\rho(t)}\mathcal E_4(t)\}
       \le e^{-\Psi_\rho(t)}\mathscr R(t),\qquad
 \frac d{dt}\{e^{\Psi_\rho(t)}\mathcal E_4(t)\}
       \ge e^{\Psi_\rho(t)}\mathscr R(t).
 \tag{TF9}
\]
For example their upper integral form is
\[
 \mathcal E_4(t)\le e^{\Psi_\rho(t)}
       \left\{T_0+\int_0^t e^{-\Psi_\rho(u)}\mathscr R(u)\,du\right\}.
 \tag{TF10}
\]
All fixed finite-model quantities in the braces are continuous and bounded on compact time intervals. The formulas hold at every finite time. If \(\rho=0\), the effective set is empty and every source tensor and contraction has its zero interpretation.

The new constant also improves the old PM13--14 output constant. For \(x=\rho t<1\),
\(\log[(1+x)/(1-x)]=2\int_0^x(1-u^2)^{-1}\,du\ge2x\), hence
\[
 K_\rho(t)\le\frac{t}{1-\rho t}\quad(0\le\rho t<1),\qquad
 \Psi_\rho(t)\le
 6c\{\arcsin\sqrt{\rho t}-\sqrt{\rho t(1-\rho t)}\}
 \le3\pi c\quad(0\le\rho t\le1).
 \tag{TF11}
\]
The cumulative comparison at \(\rho t=1\) follows by continuity, not by assigning a finite value to the old pointwise Poincare constant. Under the original calibration \(\alpha=1\), this is uniform on \(0\le t\le1\); on every larger fixed interval the explicit \(\Psi_1(t)\) is also finite.

The remaining integral in TF10 is not bounded here by \(T_0\). In particular TF10 does not imply \(\mathcal E_4(t)\le e^{\Psi_\rho(t)}T_0\). The positive fifth energy and the source-leg fourth contraction in TF5 remain jointly unpaid. Their known initial values or source-coefficient order do not supply a uniform positive-time sign or Gronwall bound. The result pays only one term of the original energy budget. No complete-observation limit, original-scale non-Gaussian amplitude or conformal-limit conclusion follows.

The source record credits old PM2--6/PM13--14/PM28 and PF7 separately from the new BU11 combination and the standard transition-semigroup application, records the still-pending BU51 independent review, and distinguishes all authors' checks from nonauthor review. The briefly considered random source transport is not used: its terminal inverse depends on future observations and supplies no fixed-source martingale argument here. All mathematics was derived by hand; only new batch52 scratch files are written, with no mathematical program, simulation, enumeration or old test.
