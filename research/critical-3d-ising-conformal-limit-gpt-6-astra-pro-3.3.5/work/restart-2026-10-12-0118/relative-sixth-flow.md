# A relative sixth-energy flow and one positive-time eighth-energy fee

**Unit:** Ising 3.3.5. **Development:** 58. **Date:** 2026-10-12 UTC.
**Author:** /root/fixed_time_oct12. Root selected the fixed-strength question, required the original source cube and an explicit positive integral kernel, and supplies separate author intake. At this author freeze there is **no complete nonauthor review of this new manuscript**.

This manuscript removes the additive variance term from the **drift estimate** for the actual sixth source energy. Its replacement consists entirely of the current fourth and sixth source energies. The remaining seventh energy is kept, and actual-law parity and Poincare place it under one explicitly weighted **positive-time eighth energy**. A positive two-dimensional comparison system gives an all-finite-time Volterra inequality with the original fourth energy as its initial payment. This is a reduction of the fixed-strength task to a specified remaining fee, not a proof that the fee is bounded.

The zero-field input is Development 56's complete sixth bound, which uses neither H4Mon nor H6Mon. No monotonicity premise from the conditional eighth theorem of Development 55 enters. No sign of any mixed-field fourth, sixth or eighth cumulant is assumed. The original non-Gaussian conformal full-limit problem remains **OPEN**.

## 1. One finite source cube and the actual observation

Let \(\Lambda\) be a finite pair-Ising graph with finite couplings \(J_{xy}\ge0\), zero external field and free boundary. Keep
\[
 X_b=\sum_{x\in\Lambda}b_x\sigma_x,\qquad
 {\cal B}_w=\{b:0\le b_x\le w_x\},\qquad
 F_i=E_0(X_w\sigma_i),\qquad V=E_0X_w^2,
\]
and the original nonnegative rates \(q_i\), zero at unobserved vertices. Assume
\[
 q_iF_i\le\alpha w_i,\qquad \alpha\ge0.
 \tag{RF1}
\]
An unobserved coefficient of \(b\) remains in \(X_b\). A member of the cube need not satisfy a new adaptation inequality against itself.

Use the active tensor block \(I_*=\{i:q_i>0,\ F_i>0\}\), and put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A=\operatorname{Cov}_0(s),\qquad \rho=\|A\|_{\rm op}\le\alpha.
 \tag{RF2}
\]
The Schur argument is \(Af\le\alpha f\), where \(f_i=\sqrt{q_i}F_i>0\). A source-free positive-coupling component factors from every \(X_b\), and rate-zero slots vanish literally. Its original observations are not removed from the experiment. Thus the active restriction loses only zero source-tensor coordinates, also at every real field.

The actual record and its physical field are
\[
 z_t=t s+B_t,\qquad h_i(t)=\sqrt{q_i}(z_t)_i .
\]
Here \(B\) is independent Brownian noise on the original spin probability space. In the observation filtration the innovations diffusion has
\[
 dz_t=m(z_t)\,dt+d{\cal W}_t,\qquad
 m(z)=E_{\sqrt q z}s,\qquad
 L=\tfrac12\Delta_z+m(z)\cdot D_z,\qquad Dm=C_h=\operatorname{Cov}_h(s).
 \tag{RF3}
\]
The drift is time homogeneous because \(|s(\sigma)|^2=\sum_iq_i\) is constant. All energy expectations below use this one actual law started at zero.

For \(j\ge1\), define
\[
 U_{j,b}(h)=\kappa_{j+1,h}(X_b,s^{\otimes j}),\qquad
 E_{j+1,b}(t)=E_{\rm actual}\|U_{j,b}(h(t))\|_{\rm HS}^2,
\]
\[
 {\mathfrak F}_{j+1}(t)=\max_{b\in{\cal B}_w}E_{j+1,b}(t),\qquad
 T_0=\|U_{3,w}(0)\|_{\rm HS}^2.
 \tag{RF4}
\]
Every tensor norm is a sum over the complete ordered observation tuple, with all repeated physical positions. The maximum is **outside** the expectation. We use no expectation of a random source maximizer.

If \(I_*=\varnothing\), all these source energies vanish. If \(\alpha=0\), RF1 and the source-active definition imply this same case. If \(\rho=0\), then \(q_i=A_{ii}=0\) on the active block, so it is empty. We treat these cases directly before using a positive \(\alpha\) in Section 6. A nonempty active block gives \(T_0>0\), because
\[
 -\kappa_{4,0}(X_w,s_i,s_i,s_i)=2q_i^{3/2}F_i>0.
\]
No ratio with \(T_0\) or \(V\) is needed for the finite unnormalized inequalities.

## 2. Precisely retained analytic inputs

DSS covariance domination, ferromagnetic association and the original Schur cap give
\[
 0\le (C_h)_{ij}\le A_{ij}\quad\hbox{entrywise},\qquad
 0\preceq C_h\preceq\rho I .
 \tag{RF5}
\]
The second assertion follows by testing the first on absolute values of a signed vector and using that each \(C_h\) is a covariance matrix. It is not the unsupported Loewner assertion \(C_h\preceq A\).

Let \(P_m(h)=\kappa_{m,h}(s^{\otimes m})\), regarded as a map from one input in \(\ell^2(I_*)\) to \(m-1\) ordered output slots. The previously proved BU/FF/FW one-input frames give, at every finite real field,
\[
 \begin{split}
 \|P_3(h)\|&\le c\rho^{3/2},&
 \|P_4(h)\|&\le6c\rho^2,\\
 \|P_5(h)\|&\le44c\rho^{5/2},&
 \|P_6(h)\|&\le C_6\rho^3,
 \end{split}
\qquad
 c=2+\sqrt{2/e},\quad
 C_6=\sqrt{2e}\,(264c+60c^2).
 \tag{RF6}
\]
Their input may be signed or a realized random vector, because the bounds hold for every vector at each fixed field. A frame always shares its field with the tensor it contracts. These are one-input operator bounds, not full-HS bounds for the pure tensors, and no balanced or different-field higher frame is inserted.

For orientation, BU11 supplies the pure third frame after multiplication of its input columns by the root variance, at most one. FF's Hilbert score/Duhamel proof gives the fourth frame. FW8 obtains the next two by applying that same Duhamel estimate to \(P_4v\) and \(P_5v\), with the signed input \(v\) fixed before differentiating. The drift bounds are
\[
 \|L(P_4v)\|\le(24c+3c^2)\rho^3\|v\|\le33c\rho^3\|v\|,
\]
\[
 \|L(P_5v)\|\le(220c+60c^2)\rho^{7/2}\|v\|.
\]
The first has four covariance placements and three \(P_3P_3\) matchings; the second has five covariance placements and ten \(P_3P_4\) matchings. The old Hilbert inequality
\[
 \sup_h\|Df(h)\|_{\rm HS}
 \le e^{\rho\tau}
 \left(\frac{\sup_h\|f(h)\|}{\sqrt\tau}
              +2\sqrt\tau\,\sup_h\|Lf(h)\|\right)
\]
at \(\tau=(11\rho)^{-1}\) and \(\tau=(2\rho)^{-1}\), respectively, gives exactly RF6. This recalls the input and its contractions; it does not count those earlier frame proofs as new results.

The actual transition-law Poincare bound is
\[
 E\|Y(z_t)-EY(z_t)\|^2
 \le K_\rho(t)\,E\|D_zY(z_t)\|_{\rm HS}^2,\qquad
 K_\rho(t)=\frac{e^{2\rho t}-1}{2\rho},\quad K_0(t)=t,
 \tag{RF7}
\]
for any finite-Hilbert-valued bounded smooth function used below. TF gives its finite proof: the derivative flow of RF3 has norm at most \(e^{\rho u}\); the backward-semigroup martingale started at the deterministic point zero gives the scalar variance bound; summing the output coordinates gives RF7. There is no input-dimension factor. RF7 holds for every finite time, without a condition \(\rho t<1\).

Finally the newly repaired zero-field input is
\[
 {\mathfrak F}_4(0)=T_0,\qquad
 {\mathfrak F}_6(0)\le(28\alpha^2+36\rho^2)T_0\le64\alpha^2T_0.
 \tag{RF8}
\]
The first equality is the ordinary physical fourth sign and source linearity. The second is R6-25 of Development 56, including its independent physical sixth sign, full source cube and repeated pins. The proof here uses none of the former H4Mon route to that estimate.

## 3. A same-source centered covariance estimate

Fix one deterministic \(b\in{\cal B}_w\) throughout this section, and write
\[
 r_b(h)=U_{1,b}(h)=\operatorname{Cov}_h(X_b,s),\qquad
 \bar r_b(t)=E_{\rm actual}r_b(h(t)).
\]
Global spin flip makes \(U_{2,b}\), \(U_{4,b}\), and \(U_{6,b}\) odd functions of the field. The actual record law is even, so these three tensors have zero actual mean. Since \(D_zU_{j,b}=U_{j+1,b}\), RF7 gives
\[
 E_{3,b}(t)\le K_\rho(t)E_{4,b}(t),\qquad
 E_{5,b}(t)\le K_\rho(t)E_{6,b}(t),\qquad
 E_{7,b}(t)\le K_\rho(t)E_{8,b}(t).
 \tag{RF9}
\]
These estimates first concern the **same** fixed source on both sides. Only after proving them may one maximize over the cube:
\[
 {\mathfrak F}_3\le K_\rho{\mathfrak F}_4,\qquad
 {\mathfrak F}_5\le K_\rho{\mathfrak F}_6,\qquad
 {\mathfrak F}_7\le K_\rho{\mathfrak F}_8.
 \tag{RF10}
\]

Apply RF7 first to \(r_b\), and then use the first same-source inequality in RF9. This yields the stronger centered source-leg estimate
\[
 \boxed{\quad
 E\|r_b-\bar r_b\|_2^2
 \le K_\rho(t)E_{3,b}(t)
 \le K_\rho(t)^2E_{4,b}(t).
 \quad}
 \tag{RF11}
\]
The mean is the mean for this very \(b\). We do not replace it by the mean covariance of \(X_w\), nor move a source maximizer inside either expectation.

For this fixed \(b,t\), define a deterministic full physical source array
\[
 d_i(t,b)=\sqrt{q_i}\,\bar r_{b,i}(t)
      =q_iE\operatorname{Cov}_{h(t)}(X_b,\sigma_i),
\]
extended by zero off the active observation block. RF5, source nonnegativity and RF1 imply
\[
 0\le d_i(t,b)\le q_iF_i\le\alpha w_i.
 \tag{RF12}
\]
For \(\alpha>0\), \(d(t,b)/\alpha\) belongs to the original cube. At the realized field,
\[
 P_{j+1}(h(t))\,\bar r_b(t)
       =\kappa_{j+1,h(t)}(X_{d(t,b)},s^{\otimes j})
       =U_{j,d(t,b)}(h(t)).
 \tag{RF13}
\]
This is a pointwise multilinear identity. We do not differentiate \(d(t,b)\), regard it as a random source, or form a new experiment. Consequently
\[
 E\|P_{j+1}(h(t))\bar r_b(t)\|^2
 \le\alpha^2{\mathfrak F}_{j+1}(t).
 \tag{RF14}
\]
This is the cube payment for the deterministic mean source leg, valid in particular at \(j=3,5\).

## 4. Complete sixth-energy drift

The fixed-source cumulant split identity in PM26, with the source-containing block distinguished, gives
\[
 \begin{split}
 L U_{5,b}={}&-\sum_{5}C\,U_{5,b}-P_6\star r_b\\
 &-\sum_{5}P_5\star U_{2,b}
  -\sum_{10}P_4\star U_{3,b}
  -\sum_{10}P_3\star U_{4,b}.
 \end{split}
 \tag{RF15}
\]
The star contracts one observation occurrence. All other occurrences remain free. The multiplicities \(5,1,5,10,10\) are \(\binom5r\), \(r=4,0,1,2,3\). They remain correct under every physical collision because the split uses labelled occurrences.

The actual Hilbert square identity is
\[
 E_{6,b}'(t)=E_{7,b}(t)
       +2E\langle U_{5,b},LU_{5,b}\rangle.
 \tag{RF16}
\]
The complete covariance-slot contribution is nonpositive: each of the five terms is the quadratic form of \(C_h\succeq0\) on one tensor slot, summed over every other slot. Dropping it does not drop the positive \(E_{7,b}\).

Split the source leg in RF15 at the same-source mean from Section 3. Equations RF14 and Cauchy--Schwarz give
\[
 2|E\langle U_{5,b},P_6\bar r_b\rangle|
 \le2\alpha\sqrt{E_{6,b}{\mathfrak F}_6}.
 \tag{RF17}
\]
For its centered part, use the one-input \(P_6\) frame and RF11:
\[
 2E|\langle U_{5,b},P_6(r_b-\bar r_b)\rangle|
 \le2C_6\rho^3K_\rho(t)\sqrt{E_{6,b}E_{4,b}} .
 \tag{RF18}
\]
Every object inside this inner product has the same realized field. No fourth, sixth or source-Gram sign is required.

The three remaining groups in RF15 are bounded as follows:
\[
 \begin{split}
 2\sum_{5}E|\langle U_{5,b},P_5\star U_{2,b}\rangle|
 &\le440c\rho^{5/2}\sqrt{K_\rho(t)}
                        \sqrt{E_{6,b}E_{4,b}},\\
 2\sum_{10}E|\langle U_{5,b},P_4\star U_{3,b}\rangle|
 &\le120c\rho^2\sqrt{E_{6,b}E_{4,b}},\\
 2\sum_{10}E|\langle U_{5,b},P_3\star U_{4,b}\rangle|
 &\le20c\rho^{3/2}\sqrt{K_\rho(t)}\,E_{6,b}.
 \end{split}
 \tag{RF19}
\]
For example, fix every uncontracted slot of \(U_{2,b}\), apply the \(P_5\) one-input frame to its remaining input vector, and sum the output squares. This bounds the complete contracted tensor by \(44c\rho^{5/2}\|U_{2,b}\|\). Actual Cauchy--Schwarz and the first RF9 then prove the first line. The last line uses the second RF9 with the same \(b\). The numerical factors are \(2\cdot5\cdot44=440\), \(2\cdot10\cdot6=120\), and \(2\cdot10=20\).

Define the explicit nonnegative coefficients
\[
 \begin{split}
 g_4(t)&=2\alpha+6c\rho^{3/2}\sqrt{K_\rho(t)}
                         +12c\rho^2K_\rho(t),\\
 g_6(t)&=2\alpha+20c\rho^{3/2}\sqrt{K_\rho(t)},\\
 b_6(t)&=2C_6\rho^3K_\rho(t)
       +440c\rho^{5/2}\sqrt{K_\rho(t)}
       +120c\rho^2 .
 \end{split}
 \tag{RF20}
\]
The symbol \(b_6(t)\) is a scalar coefficient, not a member of the source cube.

For every fixed \(b\), RF16--19 give
\[
 \begin{split}
 E_{6,b}'(t)\le{}&E_{7,b}(t)
       +20c\rho^{3/2}\sqrt{K_\rho(t)}\,E_{6,b}(t)\\
 &+2\alpha\sqrt{E_{6,b}(t){\mathfrak F}_6(t)}
       +b_6(t)\sqrt{E_{6,b}(t)E_{4,b}(t)} .
 \end{split}
 \tag{RF21}
\]
No term proportional to \(V\) appears.

## 5. Taking the maxima and retaining the fourth-energy equation

In a fixed finite graph, the maps \((b,t)\mapsto E_{j+1,b}(t)\) and their time derivatives are jointly continuous on \({\cal B}_w\) times any compact time interval. Cumulants are linear in \(b\), finite spin variables are bounded, and each required finite derivative has a uniform bound on this compact cube. The same actual Brownian construction is used for every source. Thus the maxima in RF4 are continuous and locally Lipschitz.

Here is the upper right Dini step. Choose \(h_n\downarrow0\) realizing \(D^+{\mathfrak F}_{j+1}(t)\) and a maximizer \(b_n\) at \(t+h_n\). By compactness a subsequence tends to a maximizer \(b_*\) at \(t\). Then
\[
 \frac{{\mathfrak F}_{j+1}(t+h_n)-{\mathfrak F}_{j+1}(t)}{h_n}
 \le\frac1{h_n}\int_t^{t+h_n}\partial_uE_{j+1,b_n}(u)\,du
 \longrightarrow \partial_tE_{j+1,b_*}(t).
\]
This differentiates the fixed-source energy and **never** a path of maximizing sources. Applying RF21 gives the first new flow:
\[
 \boxed{\quad
 D^+{\mathfrak F}_6(t)
 \le{\mathfrak F}_7(t)+g_6(t){\mathfrak F}_6(t)
       +b_6(t)\sqrt{{\mathfrak F}_6(t){\mathfrak F}_4(t)} .
 \quad}
 \tag{RF22}
\]

For completeness, the fourth equation can be recovered using exactly the same objects. The split is
\[
 LU_{3,b}=-\sum_3CU_{3,b}-P_4\star r_b-\sum_3P_3\star U_{2,b}.
\]
The covariance slots are dissipative. RF14 with \(j=3\) pays the mean source leg by \(2\alpha{\mathfrak F}_4\); RF11 and the \(P_4\) frame pay its centered part by \(12c\rho^2K_\rho E_{4,b}\); RF9 and the \(P_3\) frame pay the last group by \(6c\rho^{3/2}\sqrt{K_\rho}E_{4,b}\). Taking the same Dini maximum recovers FF18:
\[
 D^+{\mathfrak F}_4(t)\le{\mathfrak F}_5(t)+g_4(t){\mathfrak F}_4(t).
 \tag{RF23}
\]
This fourth equation and its source-leg mechanism are credited to FF, rather than counted again as a new result.

Now insert the actual odd-energy inequalities RF10:
\[
 \boxed{\begin{split}
 D^+{\mathfrak F}_4&\le g_4{\mathfrak F}_4
                                  +K_\rho{\mathfrak F}_6,\\
 D^+{\mathfrak F}_6&\le g_6{\mathfrak F}_6
       +b_6\sqrt{{\mathfrak F}_6{\mathfrak F}_4}
                                  +K_\rho{\mathfrak F}_8 .
 \end{split}}
 \tag{RF24}
\]
This pair holds for every finite \(t\ge0\). The full positive-time eighth energy has not been dropped or bounded by its initial value.

The powers have a direct rescaling check. Under \(q\mapsto a q\), \(a>0\), with \(w\) fixed, time \(t\) becomes \(at\), \(\alpha,\rho\) multiply by \(a\), \(E_{m,b}\) multiplies by \(a^{m-1}\), and \(K_{a\rho}(t)=a^{-1}K_\rho(at)\). Thus \(g_4,g_6\) have rate degree one and \(b_6\) has rate degree two. Every term in each line of RF24 has the same degree. This is an algebraic check, not a change of the experiment used in the proof.

## 6. A positive comparison system and an explicit Volterra kernel

Assume now that the active block is nonempty, so \(\alpha>0\). Set
\[
 Z_0(t)={\mathfrak F}_4(t),\qquad
 Z_1(t)=\frac{{\mathfrak F}_6(t)}{64\alpha^2},\qquad
 k(t)=64\alpha^2K_\rho(t),\qquad
 \delta(t)=\frac{b_6(t)}{16\alpha}.
\]
The elementary inequality \(2\sqrt{Z_0Z_1}\le Z_0+Z_1\) gives from RF24
\[
 D^+\binom{Z_0}{Z_1}
 \le M(t)\binom{Z_0}{Z_1}
       +\binom{0}{K_\rho(t){\mathfrak F}_8(t)/(64\alpha^2)},
 \qquad
 M(t)=\begin{pmatrix}
          g_4(t)&k(t)\\
          \delta(t)&g_6(t)+\delta(t)
       \end{pmatrix}.
 \tag{RF25}
\]
The two initial coordinates are at most \(T_0\), by RF8. Division by \(\alpha\) is used only after the zero case has been removed.

Let \(\Phi(t,u)\), \(0\le u\le t\), be the fundamental matrix
\[
 \partial_t\Phi(t,u)=M(t)\Phi(t,u),\qquad \Phi(u,u)=I.
 \tag{RF26}
\]
Its entries are nonnegative: the off-diagonal entries of \(M\) are nonnegative, and the linear system preserves the positive cone. Its coefficients are continuous on every compact time interval. Ordinary linear-system variation of constants and local Lipschitz continuity of \(Z\) therefore give
\[
 \boxed{\quad
 {\mathfrak F}_4(t)
 \le T_0\{\Phi_{11}(t,0)+\Phi_{12}(t,0)\}
       +\frac1{64\alpha^2}\int_0^t
          \Phi_{12}(t,u)K_\rho(u){\mathfrak F}_8(u)\,du .
 \quad}
 \tag{RF27}
\]
One can justify comparison directly a.e.: the locally Lipschitz vector \(Z\) has a derivative a.e.; RF25 holds there; write its derivative as \(MZ\) plus the displayed forcing **minus** its nonnegative componentwise slack, and use the nonnegative propagator. This avoids an unjustified derivative of a maximum. The same argument with \({\mathfrak F}_7\) in place of \(K_\rho{\mathfrak F}_8\) gives a sharper preceding kernel formula.

Here is a scalar, completely specified upper kernel. Put
\[
 \begin{split}
 H_\rho(t)&=\int_0^tK_\rho(v)\,dv
    =\frac{e^{2\rho t}-1-2\rho t}{4\rho^2},
       \qquad H_0(t)=t^2/2,\\
 \ell(t)&=\delta(t)+\max\{g_4(t),\,k(t)+g_6(t)\},\qquad
 \Gamma(t)=\int_0^t\ell(v)\,dv .
 \end{split}
 \tag{RF28}
\]
The column sums of \(M(t)\) are at most \(\ell(t)\). Thus
\(e^{-\Gamma(t)+\Gamma(u)}\Phi(t,u)\) is nonnegative with column sums at most one. Applied to the second unit vector, its first coordinate starts at zero and has derivative at most \(k(t)\): its diagonal coefficient \(g_4-\ell\) is nonpositive, and its second coordinate is at most one. Hence
\[
 \Phi_{11}(t,u)\le e^{\Gamma(t)-\Gamma(u)},\qquad
 0\le\Phi_{12}(t,u)
 \le64\alpha^2 e^{\Gamma(t)-\Gamma(u)}
                        [H_\rho(t)-H_\rho(u)] .
 \tag{RF29}
\]
Substitution in RF27 proves the promised explicit bound:
\[
 \boxed{\begin{split}
 {\mathfrak F}_4(t)\le{}&
 e^{\Gamma(t)}[1+64\alpha^2H_\rho(t)]T_0\\
 &+\int_0^t e^{\Gamma(t)-\Gamma(u)}
        [H_\rho(t)-H_\rho(u)]K_\rho(u)
                         {\mathfrak F}_8(u)\,du .
 \end{split}}
 \tag{RF30}
\]
The normalization \(64\alpha^2\) cancels exactly from the forcing kernel. Every coefficient is finite for each finite time and depends only on \(t,\alpha,\rho\), not the graph size, source support, number of observations, \(V\), or \(T_0\). The deterministic coefficient of \(T_0\) tends to one as \(t\downarrow0\). No optimality of these positive-time constants is asserted.

Equation RF30 is a genuine positive-time estimate obtained from differential identities and a finite two-dimensional linear system. It is not a truncated or summed Taylor series in observation time, and does not use any all-order convergence assertion.

## 7. The exact remaining cumulative fee

For the original calibration use \(\alpha=1\) and the common covariance cap \(\rho\le1\). All nonnegative coefficients in RF20, RF25 and RF28 are bounded by those obtained using \(\alpha=\rho=1\); \(K_\rho\) and \(H_\rho\) increase with \(\rho\), as their integral formulas show. In this section write \(K=K_1\), \(H=H_1\), and \(\Gamma=\Gamma_{1,1}\). These common upper coefficients can be used in every finite free box and observation window.

Fix \(0<T<1\). The original PM terminal-dependent deterministic source is
\[
 b_T^{\rm lin}=(I+TA)^{-1}f,\qquad
 X_{T,u}=X_w-(T-u)\sum_i(b_T^{\rm lin})_is_i,\qquad 0\le u\le T.
\]
The superscript merely distinguishes the linear coefficient vector from a physical cube source. PM17 proves that its physical coefficients lie between \((1-T+u)w\) and \(w\), including the unchanged unobserved source. Thus each \(X_{T,u}\) belongs to the original deterministic cube. Applying RF30 at each fixed \(u\) does not differentiate this time-dependent source.

Keep the original PM normalization
\[
 \overline{\mathcal Q}_4(T;I)
 =\frac1{2VT^3}\int_0^T u^2
       E_{\rm actual}\|\kappa_{4,h(u)}
                         (X_{T,u},s^{\otimes3})\|_{\rm HS}^2\,du,
 \qquad J_I=\frac{T_0}{6V},
 \tag{RF31}
\]
when \(V>0\). Define
\[
 \begin{split}
 A_*(T)&=\frac3{T^3}\int_0^T
           u^2 e^{\Gamma(u)}[1+64H(u)]\,du,\\
 W_T(v)&=\frac{3K(v)}{T^3}\int_v^T
            u^2e^{\Gamma(u)-\Gamma(v)}[H(u)-H(v)]\,du,
                 \qquad 0\le v\le T .
 \end{split}
 \tag{RF32}
\]
The kernel \(W_T\) is explicitly specified, continuous, nonnegative, and zero at both endpoints. Fubini--Tonelli on the nonnegative RF30 forcing gives
\[
 \boxed{\quad
 \overline{\mathcal Q}_4(T;I)
 \le A_*(T)J_I
       +\frac1{6V}\int_0^T W_T(v){\mathfrak F}_8(v)\,dv .
 \quad}
 \tag{RF33}
\]
The second term is the one remaining fee in this reduction. It uses the complete seven-free-index eighth source tensor in the same actual posterior experiment, maximized only over deterministic sources \(0\le b\le w\). It is not an initial eighth tensor, a different root-current law, or an absolute \(V\) payment.

For a transparent size bound, \(K(v)\le v e^{2T}\),
\(H(u)-H(v)\le e^{2T}(u^2-v^2)/2\), and
\(e^{\Gamma(u)-\Gamma(v)}\le e^{\Gamma(T)}\), so
\[
 0\le W_T(v)\le e^{\Gamma(T)+4T}
       \left(\frac{3vT^2}{10}-\frac{v^3}{2}
                               +\frac{v^6}{5T^3}\right).
 \tag{RF34}
\]
The polynomial in parentheses is nonnegative on \(0\le v\le T\), directly from its representation
\[
 \frac{3v}{2T^3}\int_v^T u^2(u^2-v^2)\,du.
\]
Its integral is \(3T^4/56\), since
\(3/20-1/8+1/35=3/56\). Hence
\[
 \int_0^T W_T(v)\,dv
 \le\frac3{56}e^{\Gamma(T)+4T}T^4,\qquad
 1\le A_*(T)\le e^{\Gamma(T)}[1+64H(T)],\qquad
 A_*(T)\longrightarrow1\quad(T\downarrow0).
 \tag{RF35}
\]
The upper bound for \(A_*\) uses monotonicity of its nonnegative deterministic factors and the normalized weight \(3u^2/T^3\). No numerical integration or program is used.

If a separate proof established
\({\mathfrak F}_8(v)\le M T_0\) for all \(0\le v\le T\), RF33--35 would give
\[
 \overline{\mathcal Q}_4(T;I)
 \le J_I\left[A_*(T)+\frac{3M}{56}e^{\Gamma(T)+4T}T^4\right].
 \tag{RF36}
\]
This is only a sufficient hypothesis; the weaker weighted fee in RF33 is what the reduction actually needs. Neither hypothesis is proved here. In particular Development 55's conditional bound at \(v=0\), even if all its premises were available, cannot be substituted for this positive-time input.

## 8. Fixed real lattice scales and the original conditional criterion

Keep, at each fixed real \(R\ge1\), the prescribed infinite critical free state and
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 \lambda_R=(G*w_R)_0,\quad
 q_{R,i}=w_R(i)/\lambda_R,\quad V_R=E_0X_R^2.
 \tag{RF37}
\]
Fix a finite observation set \(I\) and finite terminal \(T\). The source cube is
\[
 {\cal B}_R=\{b\in\ell^1(\mathbb Z^3):0\le b_x\le w_R(x)\}.
\]
It is compact in \(\ell^1\): the tails are uniformly bounded by the summable \(w_R\), and its restrictions to each finite set lie in a compact finite cube. This proves total boundedness; closedness in \(\ell^1\) proves compactness.

Define \({\mathfrak F}_{8,R,I}(t)\) by the RF4 maximum over this compact cube, with the original infinite-state source and the actual finite record \(Y_I(t)\). It is a well-defined finite maximum. A fixed-order conditional cumulant with one source is linear in that source and is bounded by a constant times its deterministic sup norm; with \(I\) finite its complete tensor has finitely many entries. Thus its actual squared norm is continuous in \(b\) in \(\ell^1\), uniformly for \(t\) in a compact interval. We do not postulate an infinite-dimensional innovations equation or an infinite observed tensor on this line.

Here is the genuine free-box passage needed for RF33. Exhaust the spin graph by free boxes \(H_n\) containing \(I\), retain the original \(\lambda_R\) and rates, and use the complete box source \(w_R{\bf1}_{H_n}\). Domain correlation comparison gives \(F_i^{H_n}\le F_{R,i}\le\lambda_R\), hence the common \(\alpha=1,\rho\le1\). It applies to the whole box source cube.

For a fixed finite source set \(J\), the joint spin law on \(I\cup J\) converges on its finite state space. To include \(t=0\), express every fixed-time actual expectation using the standardized record
\[
 \xi_t=\sqrt t\,s+G,\qquad
 h_i=\sqrt t\sqrt{q_i}\,\xi_i,\qquad
 G\sim N(0,I_{|I|})\ \hbox{independent of the spin configuration}.
\]
For \(t>0\), this has exactly the original joint spin-record law after \(z_t=\sqrt t\,\xi_t\). At \(t=0\), \(G\) is independent of the spin and the field is zero, so every posterior moment is its prior moment and is constant in \(G\). This representation changes neither the experiment at a positive time nor its zero-time energy. It does not claim that the original degenerate \(z_0\) has a Lebesgue density, and it is used only for fixed-time expectations, without asserting a new time coupling.

Let \(\varphi\) be the standard Gaussian density in \(\mathbb R^{|I|}\), \(s(\varepsilon)_i=\sqrt{q_i}\varepsilon_i\), \(M=\sqrt{T\sum_{i\in I}q_i}\), and let \(\nu_{n,I}\) be the finite-box prior marginal on the observed signs. The density in this representation is
\[
 p_{n,t}(\xi)=\varphi(\xi)\sum_{\varepsilon}\nu_{n,I}(\varepsilon)
     e^{\sqrt t\,\xi\cdot s(\varepsilon)-t|s(\varepsilon)|^2/2},
 \qquad
 \varphi(\xi)e^{-M|\xi|-M^2/2}
 \le p_{n,t}(\xi)\le\varphi(\xi)e^{M|\xi|}.
\]
The same bounds hold for the limiting prior, uniformly for \(n\) and \(0\le t\le T\). In particular \(p_{n,0}=\varphi\); the upper envelope is integrable and the lower envelope is positive at each fixed \(\xi\). Conditional moments are ratios of the corresponding finite mixture numerators and this positive denominator. At each fixed \(\xi\) they converge uniformly in \(t\in[0,T]\) and in the compact finite source cube on \(J\), since the finite joint spin probabilities converge and the exponential factors are continuous on that compact parameter set. The conditional cumulants under consideration are uniformly bounded by the fixed-order moment-partition bound and \(\|X_b\|_\infty\le\sum_Jw_R\). Their squared tensor norms times the actual density are consequently bounded by a constant times \(\varphi(\xi)e^{M|\xi|}\), with the constant independent of \(n,t,b,\xi\). Applying dominated convergence to the pointwise supremum of the integrand differences over \(t,b\) proves that the actual fourth, sixth and eighth energies converge uniformly in \(t\in[0,T]\) and in the finite source cube on \(J\).

Removing the source restriction is uniform: for \(0\le b\le w_R\),
\[
 \|X_b-X_{b{\bf1}_J}\|_\infty
 \le\sum_{x\notin J}w_R(x)\longrightarrow0.
\]
One-source cumulant linearity, the finite moment-partition bounds and the finite observation tensor sum give a common energy error tending to zero, independently of \(b,t,n\) once \(J\subset H_n\). Therefore the cube maxima themselves converge uniformly on this fixed time interval. The prior fourth energy and \(V_{H_n}\) converge by the same bounded-source argument. The deterministic finite resolvent in the PM source also converges.

This passes RF33, with its full time integral and its original full-source normalization, to
\[
 \boxed{\quad
 \overline{\mathcal Q}_{4,R}(T;I)
 \le A_*(T)J_{3,I}(R)
    +\frac1{6V_R}\int_0^T
             W_T(v){\mathfrak F}_{8,R,I}(v)\,dv .
 \quad}
 \tag{RF38}
\]
The passage first fixes \(R,T,I\). It supplies no uniform free-box convergence rate in \(R\) and does not identify a full-record eighth tensor.

Let \(I_n\uparrow\mathbb Z^3\) be one deterministic exhaustion and
\(T_{4,R}=6V_RJ_3(R)\). A concrete sufficient **unproved** condition, for each fixed \(0<\tau<1\), is
\[
 \boxed{\quad
 \liminf_{n\to\infty}\int_0^T
       W_T(v){\mathfrak F}_{8,R,I_n}(v)\,dv
 \le C_\tau T_{4,R},
 \qquad R\ge1,\quad 0<T\le\tau ,
 \quad}
 \tag{RF39}
\]
with finite \(C_\tau\) independent of \(R,T\). The source cube and record in every term are exactly those in RF37--38.

Since \(J_{3,I_n}(R)\uparrow J_3(R)\), RF38 and RF39 imply
\[
 \liminf_n\overline{\mathcal Q}_{4,R}(T;I_n)
 \le [A_*(T)+C_\tau]J_3(R)
 \le\{e^{\Gamma(\tau)}[1+64H(\tau)]+C_\tau\}J_3(R).
 \tag{RF40}
\]
The old PM21 passage then supplies its conditional fixed-strength response bound
\[
 N_R(T)\le
 \frac{e^{\tau^2/2}}{(1-\tau)^2}
 \{e^{\Gamma(\tau)}[1+64H(\tau)]+C_\tau\}
                     T^3V_RJ_3(R),\qquad 0<T\le\tau .
 \tag{RF41}
\]
The lower limit remains outside the weighted integral in RF39. We have not exchanged it with integration, replaced it by a smaller full-record tensor, or asserted exhaustion independence. RF39 is one sufficient route to the old PM22 criterion, not a necessary condition for every approach to the original conformal problem.

## 9. What advanced and what is still unpaid

FW54 controlled \(L\|U_{5,b}\|^2\) by an absolute multiple of \(V\), then used actual stochastic integration and parity. RF22 instead pays every non-noise drift term by the **current** \({\mathfrak F}_6\) and \({\mathfrak F}_4\). RF24--30 turn this into a positive-time coupled estimate with one explicit higher-energy forcing. RF33 and RF39 identify the exact original cumulative fee still required.

This is not a proof of RF39. Bounding its eighth energy merely by an existing uniform \(C V_R\) estimate returns an additive terminal \(T^4\) cost, and hence a \(T^4/J_3(R)\) term after relative normalization. Changing that absolute constant, or knowing finitely many additional zero-time derivatives, does not remove the fixed-strength gap.

The no-Taylor boundary is already concrete in this unit. The earlier single-observation spectral endpoint note proves that the actual one-observation budget \(f(tq)\), for every fixed \(q>0\), has all finite right derivatives at zero and a time Taylor series with **zero** convergence radius (B32.3--5). The present comparison solves a continuous two-dimensional ODE and integrates actual positive-time energies; it does not try to sum that divergent series or infer a radius from zero-time tensor constants.

We have made no estimate of the original \(\Pi_0\) posterior Hessian kernel, no comparison between that Gram-biased four-current law and another unit's proper-\(Q\) two-current law, no change of Gaussian observation strength to a current query clock, and no source truncation in the final fixed-scale statement. A fixed non-Gaussian amplitude, a fixed pure-power normalization, all-real-mesh law uniqueness, the full OS and smooth-kernel conditions, and special conformal covariance remain separate original requirements.

### Sources and author process

The accompanying source record binds the actual direct readings. The new proof uses PM's finite actual innovations/cumulant split and terminal-source interface; BU11's mixed-field third frame; TF's actual transition-law Poincare inequality; FF's Hilbert score/Duhamel argument and source-cube mean-leg method; FW8's fifth/sixth one-input frames; and R6-25's repaired initial sixth energy. The displayed higher frames and fourth equation retain those earlier attributions. Old frozen author statements about pending review are not rewritten into new review votes.

The two-component comparison, its explicit kernel, the new relative sixth drift and the precise weighted eighth-energy criterion are hand derivations in this manuscript. The fixed-window full-source-cube passage is supplied in Section 8. No new external primary theorem is adopted in this development, and no external paper's full proof is claimed newly audited.

All mathematics, numerical coefficients, integrals and rescaling checks were done by hand. Code was used only for reading or writing text, UTF-8, JSON, paths, line endings and hashes. No symbolic calculation, mathematical enumeration, simulation, numerical integration, proof-test program or legacy helper was run. Only the two authorized new Development 58 author paths are written. Root manages any eventual Git mutation; this author does not change a Git object or reference, another unit, a root guide, a human STATUS file, or an older frozen manuscript.

