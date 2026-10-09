# A uniform fifth-energy remainder and a wider original response window

Unit: **Ising 3.3.5**. Development 54 author checkpoint, not a canonical publication or an independent review. Authors: complex_strip_author, same_component_moment_check41, and root. All checks reported here are author-side. At assembly, FF53 is a separately handed-off author manuscript whose independent adoption remains pending; the source record distinguishes its status from the already reviewed SE50, BU51 and TF52 inputs.

The main increment is a dimension-independent, finite positive-time remainder for the original source cube. It pays the fifth-energy term left in FF53 by an initial sixth-energy cost proportional to the original fourth energy plus a uniform term proportional to the original variance. The actual PM source family then gives a response and calibrated-cubic window with cost \(T^4/J\). No fixed-positive-strength comparison uniform in \(J\), positive macroscopic fourth amplitude, tightness theorem, conformal covariance, or original conformal-limit conjunction is proved.

## 1. One original experiment and one original source cube

Let \(\Lambda\) be a finite ferromagnetic pair-Ising graph with finite nonnegative couplings and zero external field. Fix a nonnegative full source \(w\), an observation set \(I\), and rates \(q_i\ge0\), zero off \(I\). Write
\[
 X_b=\sum_{x\in\Lambda}b_x\sigma_x,\quad 0\le b\le w,\qquad
 F_i=E_0[X_w\sigma_i],\quad V=E_0X_w^2.
 \tag{FW1}
\]
Assume \(q_iF_i\le\alpha w_i\), for a fixed \(\alpha\ge0\). Every \(b\) below is evaluated in the same spin law, same observation experiment, and original \(V\). There is no new adaptation or normalization for \(b\).

For the analysis use \(I_*=\{i\in I:q_i>0,\ F_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), and
\[
 A=\operatorname{Cov}_0(s),\qquad \rho=\|A\|_{\mathrm{op}}\le\alpha .
 \tag{FW2}
\]
Throughout the finite estimates, \(A,C_h,m,z,\nabla_z\), and all displayed observation tensor slots are indexed by \(I_*\); write \(D=\nabla_z\). Original full-\(I\) vectors are extended as specified in Section 6.

The Schur test uses the positive vector \(f_i=\sqrt{q_i}F_i\): \(Af\le\alpha f\). An index with \(q_i=0\) has zero scaled tensor slots; this does not say that its physical spin covariance is zero. If \(F_i=0\), the component is independent of every positive full-source coefficient, so every cumulant containing one \(X_b\) and a slot in that component is zero at every real field. These observations remain in the original experiment. Their omission from the source tensors is an algebraic restriction, not a change of the observed record.

The actual continuous observation is
\[
 O_i(t)=t s_i+B_i(t),\qquad h_i(t)=\sqrt{q_i}\,O_i(t).
\]
Its innovations are Brownian in the observation filtration. In scaled field coordinates \(z=O\), the generator on posterior cumulants is
\[
 L=\tfrac12\Delta_z+m(z)\cdot\nabla_z,\qquad
 m(z)=E_hs,\qquad Dm=C_h=\operatorname{Cov}_h(s).
 \tag{FW3}
\]
All finite-field functions used here are smooth with bounded derivatives of each fixed order. The posterior at fixed \(t>0\) is the same one as the original output \(Y(t)=O(t)/\sqrt t\).

Define the full ordered source tensors
\[
 U_{j,b}(h)=\kappa_{j+1,h}(X_b,s^{\otimes j}),\quad
 E_{j+1,b}(t)=E_{\mathrm{actual}}\|U_{j,b}(h(t))\|_{\mathrm{HS}}^2,
 \quad \mathfrak F_{j+1}(t)=\max_{0\le b\le w}E_{j+1,b}(t).
 \tag{FW4}
\]
The maximum is outside the actual expectation. In particular
\(T_0=\|U_{3,w}(0)\|_{\mathrm{HS}}^2\) and \(J=T_0/(6V)\) when \(V>0\). Repeated physical sites are retained as labelled occurrences.

If \(V=0\), all sources vanish. If \(\rho=0\), all active source tensors vanish. These cases are treated directly before division by \(V,\rho\), or \(J\). Ratios with \(J\) below are asserted only when \(J>0\); the unnormalized bounds do not require this division.

## 2. A full-source Hilbert bound without an observation-count cost

We use two exact inputs from the existing BU/TF/FF chain. For every real field, \(0\preceq C_h\preceq\rho I\), and the pure third tensor, viewed as a map from one observation vector to a Hilbert--Schmidt two-tensor, satisfies
\[
 \|\kappa_{3,h}(s,s,\cdot)\|_{\ell^2\to\mathrm{HS}^2}
 \le c\rho^{3/2},\qquad c=2+\sqrt{2/e}<3.
 \tag{FW5}
\]
The covariance cap follows from entrywise DSS domination, symmetry and the original active Schur bound. We never use the generally unsupported Loewner assertion \(C_h\preceq A\).

Here is the Hilbert Duhamel estimate from the FF score proof in the exact form needed. If \(f\) is a finite-Hilbert-valued bounded smooth function, \(M=\sup_h\|f(h)\|\), and \(N=\sup_h\|Lf(h)\|\), then for every \(\tau>0\)
\[
 \sup_h\|Df(h)\|_{\mathrm{HS}}
 \le e^{\rho\tau}\left(\frac{M}{\sqrt\tau}
                         +2N\sqrt\tau\right).
 \tag{FW6}
\]
Indeed \(f=P_\tau f-\int_0^\tau P_uLf\,du\). The FF vector score covariance/Bessel estimate gives
\(\|DP_uf\|_{\mathrm{HS}}\le\sqrt{K_\rho(u)}M/u
\le e^{\rho u}M/\sqrt u\), where
\(K_\rho(u)=(e^{2\rho u}-1)/(2\rho)\).
Integrating \(u^{-1/2}\) gives FW6. This Hilbert estimate does not sum one scalar supremum over each input direction. The semigroup started at arbitrary \(h\) is only an analytic device for a uniform field bound; the actual experiment still starts at zero.

Set \(d=\sqrt{2e}\). At \(\tau=(2\rho)^{-1}\), FW6 becomes
\[
 \sup_h\|Df(h)\|_{\mathrm{HS}}
 \le d\sqrt\rho\,(M+N/\rho).
 \tag{FW7}
\]

For later contractions let \(P_m=\kappa_m(s^{\otimes m})\), with one input and \(m-1\) ordered output slots. The following uniform one-input bounds hold:
\[
 \|P_2\|\le\rho,\quad
 \|P_3\|\le c\rho^{3/2},\quad
 \|P_4\|\le6c\rho^2,\quad
 \|P_5\|\le44c\rho^{5/2},\quad
 \|P_6\|\le C_6\rho^3,\quad
 \|P_7\|\le C_7\rho^{7/2},\qquad
 C_6=d(264c+60c^2),\quad C_7=d(7C_6+1020c^2).
 \tag{FW8}
\]
The first three bounds are the covariance cap, BU11 and FF3. To prove the next three, fix a signed input vector \(v\) before differentiating. The old PM split identity gives
\[
 \|L(P_4v)\|\le(24c+3c^2)\rho^3\|v\|
                         \le33c\rho^3\|v\|.
\]
There are four covariance placements and three \(P_3P_3\) matchings. FW6 with \(\tau=(11\rho)^{-1}\) gives
\(12\sqrt{11}e^{1/11}c\rho^{5/2}\|v\|\le44c\rho^{5/2}\|v\|\).
For example \(e^{1/11}\le11/10\) verifies the last numerical inequality without approximation. For \(P_5v\), its five covariance placements and ten \(P_3P_4\) matchings give
\[
 \|L(P_5v)\|\le(220c+60c^2)\rho^{7/2}\|v\|.
\]
FW7 proves the stated \(C_6\) bound. For \(P_6v\), there are six covariance placements, fifteen \(P_3P_5\) matchings, and ten \(P_4P_4\) matchings. Their total bound is
\[
 \|L(P_6v)\|\le(6C_6+1020c^2)\rho^4\|v\|,
\]
since \(15\cdot44+10\cdot36=1020\). A further use of FW7 proves the \(C_7\) bound. Each matching contracts one index of a full source or input-contracted tensor against a one-input pure frame. All factors have the same field. No different-field frame, balanced two-input frame, pure full-HS norm, or dimension-dependent trace is substituted.

The useful source starting point retains the whole \(X_b\), including its unobserved part. DSS entrywise covariance domination and \(b\ge0\) imply
\[
 \operatorname{Var}_hX_b\le E_0X_b^2\le V.
\]
The joint covariance of \((X_b,s)\) is positive semidefinite, so
\[
 \|U_{1,b}(h)\|_2^2
 \le \rho\,\operatorname{Var}_hX_b\le\rho V.
 \tag{FW9}
\]
This is not a signed-source covariance order. It avoids writing \(X_b\) as an observation vector with squared norm \(\sum b_i^2/q_i\), which would lose the full-source normalization and may not even represent an unobserved source.

Here are explicit universal constants for the remaining source bounds. Define \(A_1=B_1=1\), and successively
\[
\begin{aligned}
 A_2&=d(A_1+B_1),& B_2&=2A_2+c,\\
 A_3&=d(A_2+B_2),& B_3&=3A_3+6c+3cA_2,\\
 A_4&=d(A_3+B_3),& B_4&=4A_4+44c+24cA_2+6cA_3,\\
 A_5&=d(A_4+B_4),&
 B_5&=5A_5+C_6+220cA_2+60cA_3+10cA_4,\\
 A_6&=d(A_5+B_5),&
 B_6&=6A_6+C_7+6C_6A_2+660cA_3+120cA_4+15cA_5,\\
 A_7&=d(A_6+B_6).
\end{aligned}
 \tag{FW10}
\]
Then, for every \(0\le b\le w\) and every real field,
\[
 \|U_{j,b}(h)\|_{\mathrm{HS}}\le A_j\rho^{j/2}\sqrt V
 \quad(1\le j\le7),\qquad
 \|LU_{j,b}(h)\|_{\mathrm{HS}}\le
 B_j\rho^{j/2+1}\sqrt V\quad(1\le j\le6).
 \tag{FW11}
\]

For completeness, the recursion is the old PM cumulant split formula applied to a source held fixed. If \(\star\) denotes one contracted observation index, with the indicated labelled placements left in order, its coefficients are
\[
\begin{aligned}
 LU_{1,b}&=-C U_{1,b},\\
 LU_{2,b}&=-\sum_2 C U_{2,b}-P_3\star U_{1,b},\\
 LU_{3,b}&=-\sum_3 C U_{3,b}-P_4\star U_{1,b}
                              -\sum_3P_3\star U_{2,b},\\
 LU_{4,b}&=-\sum_4 C U_{4,b}-P_5\star U_{1,b}
                              -\sum_4P_4\star U_{2,b}
                              -\sum_6P_3\star U_{3,b},\\
 LU_{5,b}&=-\sum_5 C U_{5,b}-P_6\star U_{1,b}
                              -\sum_5P_5\star U_{2,b}
                              -\sum_{10}P_4\star U_{3,b}
                              -\sum_{10}P_3\star U_{4,b},\\
 LU_{6,b}&=-\sum_6 C U_{6,b}-P_7\star U_{1,b}
                              -\sum_6P_6\star U_{2,b}
                              -\sum_{15}P_5\star U_{3,b}\\
          &\hspace{1em}-\sum_{20}P_4\star U_{4,b}
                              -\sum_{15}P_3\star U_{5,b}.
\end{aligned}
 \tag{FW12}
\]
For \(LU_j\), a source block containing \(r\) of the \(j\) observation occurrences has multiplicity \(\binom jr\), \(0\le r\le j-1\); the complementary block contains no source. Thus the last two equations have multiplicities \(5,1,5,10,10\) and \(6,1,6,15,20,15\), respectively, including all repetitions. Contracting a pure one-input frame against a source full-HS tensor is bounded by the product of the two displayed norms. FW9 starts the induction; FW12 gives \(B_j\), and FW7 gives \(A_{j+1}\). No additional adaptation for \(b\) enters this induction.

## 3. A positive-time fifth-energy bound using the actual martingale

The already reviewed SE50 result supplies, at zero field,
\[
 \|U_{5,w}(0)\|_{\mathrm{HS}}^2\le64\alpha^2T_0.
\]
Its proof also supplies entrywise nonnegativity of each zero-field sixth cumulant with a physical source occurrence. This sign comes from its paid fourth-cumulant deletion monotonicity argument. Consequently source linearity and \(0\le b\le w\) give
\[
 E_{6,b}(0)\le E_{6,w}(0)\le64\alpha^2T_0,\qquad
 U_{4,b}(0)=0.
 \tag{FW13}
\]
The last equality is spin-flip symmetry. We have used the original \(w\)-adaptation only in the original SE bound; we do not assume that \(b\) is adapted to \(q\).

Let
\[
 C_H=A_6^2+2A_5B_5,\qquad C_*=C_H+2B_4^2.
 \tag{FW14}
\]
For \(H_b=U_{5,b}\), the ordinary Hilbert carré-du-champ identity and FW11 give the uniform field bound
\[
 \left|L\|H_b\|_{\mathrm{HS}}^2\right|
 =\left|\|U_{6,b}\|_{\mathrm{HS}}^2+
                    2\langle H_b,LH_b\rangle\right|
 \le C_H\rho^6V.
 \tag{FW15}
\]
Hence finite actual Dynkin integration, at every \(u\ge0\), gives
\(E_{6,b}(u)\le64\alpha^2T_0+C_H\rho^6Vu\).
This is a uniform generator estimate, not a claimed uniform Taylor radius derived from an initial derivative.

Put \(W_b=U_{4,b}\). In the same original innovations filtration,
\[
 W_b(h(t))=\int_0^tU_{5,b}(h(u))\,d\widehat B_u
                      +\int_0^t LW_b(h(u))\,du .
 \tag{FW16}
\]
The Hilbert Itô isometry and FW15 bound the squared \(L^2\) norm of the first term by
\(64\alpha^2T_0t+(C_H/2)\rho^6Vt^2\).
Cauchy--Schwarz in time and FW11 bound the squared \(L^2\) norm of the second by \(B_4^2\rho^6Vt^2\). Using \(\|a+b\|^2\le2\|a\|^2+2\|b\|^2\), then taking the maximum over the same deterministic source cube, proves
\[
 \boxed{\quad
 \mathfrak F_5(t)\le128\alpha^2T_0t+C_*\rho^6Vt^2,
 \qquad t\ge0 .
 \quad}
 \tag{FW17}
\]
All constants are independent of the graph, its number of observations, \(b\), and \(t\). We have not replaced an actual expectation by a fresh noise law or moved a current-component mean outside its square.

The direct alternative \(L^2\|W_b\|^2\) is unnecessary here. FW15 uses only one application of the generator to the sixth-energy function and the proved one-input contractions. No assertion about impossibility of a balanced-frame estimate is made.

## 4. An intermediate source-cube bound with a \(t^3/J\) cost

For this same source cube FF53 gives
\[
 \mathfrak F_4(t)\le e^{\Lambda_{\alpha,\rho}(t)}
 \left[T_0+\int_0^t e^{-\Lambda_{\alpha,\rho}(u)}
                                \mathfrak F_5(u)\,du\right],
 \tag{FW18}
\]
where, for \(\rho>0\),
\[
\begin{split}
 K_\rho(t)&=\frac{e^{2\rho t}-1}{2\rho},\\
 \Psi_\rho(t)&=3\sqrt2\,c\left[
       \sqrt{e^{2\rho t}-1}-\arctan\sqrt{e^{2\rho t}-1}\right],\\
 \Lambda_{\alpha,\rho}(t)&=2\alpha t+\Psi_\rho(t)
                  +3c(e^{2\rho t}-1-2\rho t)\ge0.
\end{split}
 \tag{FW19}
\]
At \(\rho=0\), use the continuous formulas and the zero active tensors. The FF source-leg mean belongs to the original cube after division by \(\alpha\); it does not rely on mixed-field source order. Its centered source leg and pure triple cross term use actual Poincare bounds. These are precisely the hypotheses of FW18.

Substitute FW17 and use \(e^{-\Lambda}\le1\). This proves the finite positive-time bound
\[
 \boxed{\quad
 \mathfrak F_4(t)\le e^{\Lambda_{\alpha,\rho}(t)}
 \left[T_0(1+64\alpha^2t^2)
                      +\frac{C_*}{3}\rho^6Vt^3\right].
 \quad}
 \tag{FW20}
\]
For \(J>0\), its last cost after division by \(T_0\) is
\(C_*\rho^6t^3/(18J)\). The constants and the time range in FW20 are common to all finite models satisfying the original adaptation.

A preceding, weaker bound is useful for locating the increment. Since \(U_{4,b}\) is odd in the field and has zero actual mean, TF52 and FW11 alone give
\(\mathfrak F_5(t)\le K_\rho(t)A_5^2\rho^5V\). Inserting this into FW18 gives
\[
 \frac{\mathfrak F_4(t)}{T_0}
 \le e^{\Lambda_{\alpha,\rho}(t)}
 \left[1+\frac{A_5^2\rho^3}{24J}
           (e^{2\rho t}-1-2\rho t)\right].
 \tag{FW21}
\]
Its small-time cost is \(t^2/J\). FW17 adds the genuinely uniform initial sixth-energy payment and improves that cost to \(t^3/J\), with the explicitly paid relative term \(64\alpha^2t^2\). Neither argument sums a formal time Taylor series.

## 5. Actual oddness improves the remainder to \(t^4/J\)

Keep \(b\) fixed in the original cube. The tensors \(U_{6,b}=\kappa_7(X_b,s^{\otimes6})\) and \(LU_{4,b}\) are odd under global field flip. The first assertion is cumulant parity. For the second, \(U_{4,b}\) is odd, \(m\) is odd, and the generator \(L=\tfrac12\Delta+m\cdot\nabla\) preserves oddness. Their means therefore vanish in the even actual output law starting from the original zero-field spin state. This zero-mean assertion is not applied at the arbitrary biased starting points used only for the analytic field caps in Section 2.

The TF actual Poincare inequality, applied coordinatewise and summed in the full HS norm, now gives
\[
 E_{7,b}(u)\le K_\rho(u)A_7^2\rho^7V,\qquad
 E\|LU_{4,b}(h(u))\|_{\mathrm{HS}}^2
           \le K_\rho(u)(B_5+A_5)^2\rho^7V .
 \tag{FW22}
\]
For the second bound the precise commutator is
\[
 D(LU_{4,b})=L U_{5,b}+C_{\mathrm{new}}U_{5,b}.
\]
It follows by differentiating \(L\) once; \(C_{\mathrm{new}}\) acts only on the new derivative slot. Thus FW11 gives
\(\|D(LU_{4,b})\|_{\mathrm{HS}}\le(B_5+A_5)\rho^{7/2}\sqrt V\).
There is no sum over all five covariance slots in this commutator, no differentiation of a covariance inequality, and no balanced pure-tensor frame.

Use the actual Itô decomposition of \(H_b=U_{5,b}\) from its possibly nonzero initial value. The inequality
\(\|H_0+M+R_0\|^2\le2\|H_0\|^2+4\|M\|^2+4\|R_0\|^2\), where \(M\) and \(R_0\) are its martingale and integrated drift parts, the Itô isometry, FW13 and FW22 yield
\[
 E_{6,b}(u)\le128\alpha^2T_0
        +(2A_7^2+4B_5^2)\rho^7V e^{2\rho u}u^2 .
 \tag{FW23}
\]
Indeed the martingale has squared \(L^2\) norm at most
\(A_7^2\rho^7V\int_0^uK_\rho(v)\,dv
 \le(A_7^2/2)\rho^7V e^{2\rho u}u^2\);
the integrated drift \(LU_{5,b}\) has squared norm at most
\(B_5^2\rho^7Vu^2\). This uses only
\(K_\rho(v)\le v e^{2\rho v}\), valid at every finite time.

Return to FW16 for \(W_b=U_{4,b}\). Its martingale is paid with FW23 and its drift with the second estimate of FW22. Define
\[
 \mathcal D=\tfrac43A_7^2+\tfrac83B_5^2+(A_5+B_5)^2.
\]
The same two-times-squared-sum estimate proves
\[
 \boxed{\quad
 \mathfrak F_5(t)\le256\alpha^2T_0t+
                    \mathcal D\,\rho^7V e^{2\rho t}t^3,
 \qquad t\ge0 .
 \quad}
 \tag{FW24}
\]
In detail, \(2\int_0^t E_{6,b}(u)\,du\) contributes
\(256\alpha^2T_0t+(\tfrac43A_7^2+\tfrac83B_5^2)
 \rho^7V e^{2\rho t}t^3\).
The drift contributes at most
\(2t(B_5+A_5)^2\rho^7V\int_0^tK_\rho(u)\,du
 \le(B_5+A_5)^2\rho^7V e^{2\rho t}t^3\).
The source is fixed throughout each stochastic calculation, and only then is the maximum over \(b\) taken.

Inserting FW24 into the unchanged FF envelope FW18 gives
\[
 \boxed{\quad
 \mathfrak F_4(t)\le e^{\Lambda_{\alpha,\rho}(t)}
 \left[T_0(1+128\alpha^2t^2)+
       \frac{\mathcal D}{4}\rho^7V e^{2\rho t}t^4\right].
 \quad}
 \tag{FW25}
\]
Its relative additive term is
\(\mathcal D\rho^7 e^{2\rho t}t^4/(24J)\).
The finite-model statements FW22--25 hold for every finite \(t\ge0\); no restriction \(\rho t<1\) is imposed. Only the subsequent original PM terminal-source comparison retains \(0<T<1\).

## 6. The original PM source family and cumulative budget

In this section assume the original calibration \(\alpha=1\), so \(\rho\le1\), and \(0<T<1\). With \(f_i=E_0[X_ws_i]\), define the exact PM coefficients
\[
 b_T=(I+TA)^{-1}f,\qquad
 X_{T,u}=X_w-(T-u)\sum_{i\in I}(b_T)_i\sqrt{q_i}\sigma_i .
 \tag{FW26}
\]
The inverse in FW26 is taken on \(I_*\), and \(b_T\) is extended by zero on \(I\setminus I_*\) in the displayed sum. This equals the original full-\(I\) resolvent: zero-rate rows and columns vanish, while each positive-rate source-free component is an independent covariance block with \(f=b_T=0\).

PM17 proves \(0\le b_T\le f\) by its grouped resolvent expansion and
\[
 (1-T+u)w\le w_{T,u}\le w,\qquad 0\le u\le T,
\]
with the source unchanged off \(I\). Thus every deterministic \(X_{T,u}\) is already in the original cube used in FW20. It need not be separately adapted. Applying FW25 at each \(u\) does not differentiate a time-dependent source.

Keep the actual PM19 cumulative budget and original \(V\):
\[
 \overline{\mathcal Q}_4(T;I)
 =\frac{1}{2VT^3}\int_0^T u^2
       E_{\mathrm{actual}}\|\kappa_{4,h(u)}
                         (X_{T,u},s^{\otimes3})\|_{\mathrm{HS}}^2\,du.
 \tag{FW27}
\]
Since \(\Lambda_{1,\rho}\) is nondecreasing, integrating FW25 gives
\[
 \boxed{\quad
 \overline{\mathcal Q}_4(T;I)
 \le e^{\Lambda_{1,\rho}(T)}
       \left[J\left(1+\frac{384}{5}T^2\right)
                         +\frac{\mathcal D}{56}\rho^7e^{2\rho T}T^4\right].
 \quad}
 \tag{FW28}
\]
Here \(384/5\) is \(128\cdot3/5\), from the \(u^4\) integral. The additive \(1/56\) is \(1/(4\cdot2\cdot7)\), from the \(u^6\) integral and the original normalization; \(e^{2\rho u}\le e^{2\rho T}\). The original source occurs once inside each cumulant before the full tensor square and actual expectation.

## 7. Genuine free boxes, complete observation, and the wider \(R\) window

Use exactly the original critical free state \(\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), for every real \(R\ge1\):
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=E X_R^2,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R .
 \tag{FW29}
\]
First fix \(R,T,I\), and exhaust the spin graph by genuine free boxes \(H\) containing \(I\). Keep \(\lambda_R\) and the original rates in every box and take \(X_H=\sum_{x\in H}w_R(x)\sigma_x\). The already paid FD/CV comparison gives \(q_iF_{H,i}\le w_R(i)\) and \(\rho_H\le1\). Finite spin-marginal convergence and the summable full-source tail pass \(V_H,A_H,f_H,T_{0,H,I}\) and the finite resolvent.

The exact PM fixed-window argument then passes FW28. Each finite-window output density is a finite Gaussian mixture with uniformly bounded possible signal means; bounded source moments have a common Gaussian times exponential-linear envelope. Conditional cumulants and their squares converge, and dominated convergence in the record and \(u\in[0,T]\) passes the whole integral. No derivative of an infinite partition function is taken. The result uses the original infinite-state \(V_R\) and \(J_{3,I}(R)\), not a truncated replacement for either.

Next fix \(R,T\) and let \(I_n\uparrow\mathbb Z^3\) in one product-noise realization. The old PM21 passage gives
\[
 \frac{N_R(T)}{T^3V_R}
 \le \frac{e^{T^2/2}}{(1-T)^2}
             \liminf_n\overline{\mathcal Q}_{4,R}(T;I_n).
 \tag{FW30}
\]
Every finite-window right side in FW28 is bounded by its displayed function with \(\rho=1\), and \(J_{3,I_n}(R)\uparrow J_3(R)\). Hence
\[
 \boxed{\quad
 \frac{N_R(T)}{T^3V_R}
 \le H(T)\left[J_3(R)\left(1+\frac{384}{5}T^2\right)
                                  +\frac{\mathcal D}{56}e^{2T}T^4\right],
 \quad
 H(T)=\frac{\exp\{T^2/2+\Lambda_{1,1}(T)\}}{(1-T)^2}.
 \quad}
 \tag{FW31}
\]
This retains PM's lower limit of window-dependent cumulative budgets. It neither identifies that lower limit with a full-record tensor nor exchanges it with the time integral. No infinite-dimensional innovations SDE or infinite source-cube maximizer is needed.

The old complete CV lower bound is \(N_R(T)/(T^3V_R)\ge c(T)J_3(R)\), where
\[
 B(T)=(1+T)^3+2T^3,\qquad c(T)=(1-T)^2/B(T).
\]
Let \(\widetilde X_{R,T}=L_{R,T}-(1-T)T^{3/2}H_{R,T}/B(T)\) be the same deterministic, covariance-normal-ordered cubic estimator constructed in CV. The exact CV25 squared-error expansion, with FW31 substituted for its former FD upper bound, proves
\[
\begin{split}
 c(T)&\le\frac{N_R(T)}{T^3V_RJ_3(R)}
 \le H(T)\left[1+\frac{384}{5}T^2+
                              \frac{\mathcal D e^{2T}T^4}{56J_3(R)}\right],\\
 \frac{E|E[X_R\mid Y(T)]-\widetilde X_{R,T}|^2}
                   {T^3V_RJ_3(R)}
 &\le H(T)\left[1+\frac{384}{5}T^2+
                              \frac{\mathcal D e^{2T}T^4}{56J_3(R)}\right]-c(T).
\end{split}
 \tag{FW32}
\]
The cubic is the original complete \(L^2\) limit from CV27. Its variance bound and covariance with the nonlinear residual are retained under the actual output law. The new proof does not relabel it a Gaussian-chaos projection of that law.

For an explicit original-scale sufficient condition retain the actual bubble
\[
 \mathcal B_R=\sum_z w_R(z)G(z)^2,\qquad
 \mathscr A_R=\lambda_R^2/\mathcal B_R^2\ge1 .
\]
The already paid RV15/RV19 bound is
\[
 J_3(R)\ge\frac{2}{3\,5^{3/2}\mathscr A_R}.
 \tag{FW33}
\]
Therefore every sequence \(R\to\infty\), \(0<T_R<1\), satisfying
\[
 T_R^4\mathscr A_R\longrightarrow0
 \tag{FW34}
\]
has \(T_R\to0\), \(T_R^4/J_3(R)\to0\), and, by FW32,
\[
 \frac{N_R(T_R)}{T_R^3V_RJ_3(R)}\longrightarrow1,\qquad
 \frac{E|E[X_R\mid Y(T_R)]-\widetilde X_{R,T_R}|^2}
      {T_R^3V_RJ_3(R)}\longrightarrow0.
 \tag{FW35}
\]
This is an actual original-response and estimator statement, not only a finite-graph classification.

RV22--23's already paid Hardy input gives
\(\mathscr A_R\le C R^3/\log(2+R)\) for real \(R\ge1\).
Thus a fully explicit sufficient window is
\[
 T_R^4R^3/\log(2+R)\longrightarrow0,
 \quad\text{equivalently}\quad
 T_R R^{3/4}/\{\log(2+R)\}^{1/4}\longrightarrow0.
 \tag{FW36}
\]
The preceding RV certificate used \(T_R\mathscr A_R\to0\), with the explicit sufficient rule \(T_RR^3/\log(2+R)\to0\). FW34 weakens that sufficient small-strength requirement. For example \(T_R=R^{-2}\) satisfies FW36 whereas the preceding explicit \(R\)-rule does not verify that sequence. This comparison does not assert a lower bound of order \(R^3/\log R\) on the actual \(\mathscr A_R\).

No new pointwise infrared estimate or power-law susceptibility premise is introduced. The bubble in FW33 is the actual original Ising bubble.

## 8. Scope and remaining gap

The new paid chain is: full-source Hilbert bounds, the initial sixth-energy payment, actual odd-function Poincare estimates, two actual cumulant Itô decompositions, the existing source-cube envelope, and the unchanged PM/CV finite-window and complete-observation passages. Its final cost is \(T^4/J_3(R)\), with the \(T^3/J\) estimate retained as an intermediate bound and all constants independent of \(R\) and observation count.

At a prescribed fixed \(T>0\), the additive \(\mathcal D e^{2T}T^4/56\) in FW31 is still not proportional to \(J_3(R)\). Thus this manuscript does not prove PM22 or CV28 at fixed strength when \(J_3(R)\) may vanish. It does not infer any common positive-time relative interval from the SE zero-time constants \(64\) and \(148\), and it does not sum a potentially divergent time Taylor series. A macroscopic fourth-amplitude lower bound and the other original conformal-limit requirements remain separate gaps.

### Source map

The accompanying source JSON binds exact files and distinguishes new bounded readings from prior author readings, unsuccessful environment reads, author hand derivations, and independent-review status. Essential inputs are BU11, TF's actual semigroup Poincare bound, FF's Hilbert score/Duhamel proof and original source-cube envelope, SE's zero-field \(64\) bound and sixth-cumulant sign, PM17--21 and its old cumulant split identity, CV21/CV25--27, and RV15/RV19/RV22--23. No new external primary theorem, peer proof, numerical test, symbolic checker, or simulation is adopted in this development.
