# The optimal plane predictor under a bulk covariance limit

Ising **3.3.7**, batch **010**, 2026-10-09 UTC. Author: \(\mathtt{boundary\_screening010}\). The Fourier strengthening was jointly formed with the coordinator; its independent review must be by a noncontributor.

**Status.** Conditional on the exact full-real-mesh bulk two-point limit H2 in [boundary-screening](boundary-screening.md), the optimal linear prediction of every fixed smooth bulk spin source from **all** microscopic spins of the coordinate plane has the continuum Riesz prediction energy. Thus the upper variational bound left open in the earlier plane-rank calculation is paid under H2. This conclusion requires no Gaussian bulk law.

For a nonzero smooth source supported strictly above the plane, the exact original critical half-space product then identifies a strictly positive limiting nonlinear part of the microscopic boundary prediction. This is a theorem about the original conditional magnetization under the stated covariance hypothesis, not a proof that the bulk field is non-Gaussian. The whole microscopic boundary sigma-field still need not converge to the sigma-field of its smooth spin trace.

## 1. Model and main theorem

Use the unchanged original state, normalization and H2 from BS:
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\quad
 G(x)=E_\mu(\sigma_0\sigma_x),\quad
 U_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad \tfrac12<\Delta<1.
 \tag{LS1}
\]
All \(a>0\) are real. H2 states convergence of every compact smooth bulk two-point smear to the normalized Riesz kernel; it is an unproved part of the original target. Let
\[
 P=\{(0,z):z\in\mathbb Z^2\},\qquad
 \mathcal L=\overline{\operatorname{span}_{\mathbb R}
                          \{\sigma_{(0,z)}:z\in\mathbb Z^2\}}
                     ^{\,L^2(\mu)},\qquad
 L_a(f)=\|P_{\mathcal L}U_a(f)\|_2^2.
 \tag{LS2}
\]
This is the actual complete microscopic plane, with no noise or finite observation window. Equivalently \(L_a\) is the supremum of the usual finite covariance-inverse quadratic forms. At fixed \(a\), the bulk coefficients are in \(\ell^1\), so all these Hilbert projections are well defined.

Use \(\widehat f(k)=\int_{\mathbb R^3}e^{-ik\cdot x}f(x)\,dx\), with inverse factor \((2\pi)^{-3}\), and put
\[
 s=3-2\Delta\in(1,2),\qquad
 F(k)=B_\Delta |k|^{-s},\qquad
 B_\Delta=2^{3-2\Delta}\pi^{3/2}
                  \frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}.
 \tag{LS3}
\]
This is the Fourier density of \(|x|^{-2\Delta}\). For \(q\in\mathbb R^2\setminus\{0\}\), define
\[
 A(q)=\frac1{2\pi}\int_{\mathbb R}F(\omega,q)\,d\omega
      =A_\Delta |q|^{2\Delta-2},\qquad
 A_\Delta=2^{2-2\Delta}\pi
                  \frac{\Gamma(1-\Delta)}{\Gamma(\Delta)},
 \tag{LS4}
\]
\[
 B_f(q)=\frac1{2\pi}\int_{\mathbb R}
                      F(\omega,q)\widehat f(\omega,q)\,d\omega,
 \qquad
 L_\Delta(f)=\frac1{(2\pi)^2}\int_{\mathbb R^2}
                          \frac{|B_f(q)|^2}{A(q)}\,dq.
 \tag{LS5}
\]
The exceptional point \(q=0\) has no effect on the integrals.

**Theorem LS1.** Under H2, for every real \(f\in\mathcal S(\mathbb R^3)\),
\[
 \boxed{\ L_a(f)\longrightarrow L_\Delta(f)\quad(a\downarrow0).\ }
 \tag{LS6}
\]
The right side is the squared norm of the Riesz covariance projection onto the full linear plane trace. It is a covariance-Hilbert-space statement, whether or not the eventual bulk law is Gaussian.

The proof below pays four distinct issues: a true critical spectral density, uniform spectral control including directions near axes, sampling aliases, and domination of the inverse-covariance quotient. Weak convergence of covariance operators alone would not justify LS6.

## 2. A subcritical spectral bound from the original spatial envelope

The complete BS proof and its complete independent review were read. In particular its corollary BS2, which also credits the older envelope argument, gives
\[
 G(x)\le C(1+|x|)^{-2\Delta}.
 \tag{LS7}
\]
Fix \(\beta_0=\beta_c/2>0\). For \(\beta_0\le\beta<\beta_c\), the subcritical two-point function is summable and has the continuous nonnegative torus density
\[
 g_\beta(p)=\sum_{x\in\mathbb Z^3}G_\beta(x)e^{-ip\cdot x},
 \quad p\in\mathbb T^3=[-\pi,\pi]^3,\qquad
 G_\beta(x)=\frac1{(2\pi)^3}\int_{\mathbb T^3}
                        e^{ip\cdot x}g_\beta(p)\,dp.
 \tag{LS8}
\]
The usual subcritical summability/sharpness input and the Fourier monotonicity are used only below \(\beta_c\). GKS gives \(0\le G_\beta(x)\le G(x)\). Constants in this section are uniform over \(\beta\in[\beta_0,\beta_c)\).

The classical inputs from ADC Sections 5.2--5.3 are:

- \(g_\beta\) is invariant under coordinate sign changes and permutations and decreases in each \(|p_i|\).
- The infrared bound gives \(g_\beta(p)\le C/\mathscr E(p)\), with \(\mathscr E(p)=2\sum_i(1-\cos p_i)\).
- In the small-momentum range used here, Corollary 5.5 gives
  \[
  g_\beta(p)\ge g_\beta(\|p\|_1,0,0)-C,
  \qquad \|p\|_1\le1.
  \tag{LS9}
  \]
  The additive constant is the bounded \(C/\beta\) term on this fixed interval. Only this small-momentum subdomain is used; no interpretation of a coordinate beyond the first Brillouin zone is needed.

**Lemma LS2.** Under LS7,
\[
 0\le g_\beta(p)\le C|p|^{-s},
 \qquad p\in\mathbb T^3\setminus\{0\},
 \tag{LS10}
\]
uniformly in the above subcritical interval.

**Proof.** First bound the spectral mass near zero. For \(0<r\le1\), let
\[
 \Psi_r(p)=\sum_{m\in\mathbb Z^3}
                        e^{-|p+2\pi m|^2/r^2}.
 \tag{LS11}
\]
On \(|p|\le r\), \(\Psi_r(p)\ge e^{-1}\). Its Fourier coefficients are
\[
 \frac1{(2\pi)^3}\int_{\mathbb T^3}
       \Psi_r(p)e^{-ip\cdot x}\,dp
 =\frac{r^3}{8\pi^{3/2}}e^{-r^2|x|^2/4}\ge0.
 \tag{LS12}
\]
Using LS7 and \(G_\beta\le G\),
\[
 \frac1{(2\pi)^3}\int_{\mathbb T^3}
                          g_\beta(p)\Psi_r(p)\,dp
 =\frac{r^3}{8\pi^{3/2}}\sum_x
                    G_\beta(x)e^{-r^2|x|^2/4}
 \le C r^{2\Delta}.
 \tag{LS13}
\]
The last sum is bounded by \(C r^{2\Delta-3}\), by lattice annuli or comparison with the integral of
\((1+|x|)^{-2\Delta}e^{-r^2|x|^2/4}\). Thus
\[
 \int_{|p|\le r}g_\beta(p)\,dp\le C r^{2\Delta}.
 \tag{LS14}
\]

For \(0<r\le1\), take the positive cube
\(Q_r=[r/12,r/6]^3\). It lies in \(\{|p|<r,\ \|p\|_1\le r/2\}\). Coordinate monotonicity and LS9 imply for every \(p\in Q_r\)
\[
 g_\beta(r,0,0)
 \le g_\beta(\|p\|_1,0,0)
 \le g_\beta(p)+C.
 \tag{LS15}
\]
Averaging and applying LS14 gives
\(g_\beta(r,0,0)\le C r^{2\Delta-3}+C\le C' r^{-s}\).
For \(\|p\|_\infty\le1\), coordinate monotonicity gives
\(g_\beta(p)\le g_\beta(\|p\|_\infty,0,0)\), proving LS10 there by norm equivalence. Outside that cube, the infrared bound is uniformly bounded, and \(|p|^{-s}\) is bounded below by a positive constant on the remaining torus. Increasing \(C\) proves LS10 everywhere. \(\square\)

This lemma derives its improved spectral exponent from the explicitly assumed spatial envelope. It is not an unconditional improvement of the three-dimensional infrared exponent.

## 3. The actual critical density and its monotonic representative

**Lemma LS3.** There is an integrable nonnegative critical density \(g\) such that
\[
 G(x)=\frac1{(2\pi)^3}\int_{\mathbb T^3}e^{ip\cdot x}g(p)\,dp,
 \qquad 0\le g(p)\le C|p|^{-s}\quad\hbox{a.e.},
 \tag{LS16}
\]
and \(g\) has a representative which is coordinatewise decreasing on the open positive orthant. Coordinate reflections provide corresponding representatives on the other open orthants. No pointwise Fourier series at the critical point is assumed.

**Proof.** The integrable domination in LS10 gives uniform integrability, and even a uniform \(L^p\) bound for any fixed
\(1<p<3/s\). The subcritical measures \(g_\beta(p)\,dp/(2\pi)^3\) have mass \(G_\beta(0)=1\). Every weak density limit as \(\beta\uparrow\beta_c\) has Fourier coefficients \(G(x)\): finite free correlations are continuous in \(\beta\) and monotone in both \(\beta\) and the volume, giving the supremum interchange BS6. Fourier coefficients uniquely determine a finite measure on the torus, by density of trigonometric polynomials in continuous functions. Thus the density limit is unique and represents precisely the prescribed critical state. Domination excludes an atom or other singular part at \(p=0\).

For clarity, the monotonic representative can be obtained without asserting that \(g_\beta(p)\) has a full pointwise limit in \(\beta\). On every compact rectangle contained in the open positive orthant, the coordinatewise monotone functions \(g_\beta\) are uniformly bounded by LS10. Select a subsequence along which their values at every rational point converge, and call those rational limits \(h(r)\). At an interior point \(x\), define
\[
 h_+(x)=\sup_{\substack{r\ {\rm rational}\\r_i>x_i\ \forall i}}h(r),
 \qquad
 h_-(x)=\inf_{\substack{r\ {\rm rational}\\r_i<x_i\ \forall i}}h(r).
\]
The rational points here remain inside the positive orthant of the torus. Monotonicity gives
\[
 h_+(x)\le\liminf g_{\beta_n}(x)
       \le\limsup g_{\beta_n}(x)\le h_-(x),
 \qquad
 h_-(x+\epsilon\mathbf1)\le h_+(x)
\]
whenever \(x+\epsilon\mathbf1\) remains inside it. Both envelopes are coordinatewise decreasing. On every line parallel to \(\mathbf1=(1,1,1)\), a strict gap \(h_-(x)>h_+(x)\) therefore gives a right jump of the one-dimensional monotone function \(t\mapsto h_-(x+t\mathbf1)\). There are at most countably many such jumps on that line. Fubini in coordinates along and perpendicular to \(\mathbf1\) shows that the gap set has three-dimensional measure zero. Thus the subsequence converges almost everywhere to the monotone representative \(h_+\). A countable exhaustion handles points near the orthant boundary, and coordinate reflections cover the torus except its coordinate planes, a null set.

Domination by \(|p|^{-s}\in L^1(\mathbb T^3)\) then gives convergence in \(L^1\) along that subsequence. Its Fourier coefficients identify the limit with the unique critical density just constructed. This supplies the desired representative; its values on exceptional coordinate planes are immaterial. \(\square\)

## 4. Scaling the spectrum and controlling sampling aliases

Let
\[
 \mathbb T_a^3=[-\pi/a,\pi/a]^3,\qquad
 F_a(k)=c^2a^s g(ak)\,\mathbf1_{\mathbb T_a^3}(k).
 \tag{LS17}
\]
Then, almost everywhere on all of \(\mathbb R^3\),
\[
 0\le F_a(k)\le C|k|^{-s}.
 \tag{LS18}
\]
Define the actual sampled Fourier transform
\[
 \widehat f_a(k)=a^3\sum_{x\in\mathbb Z^3}
                              f(ax)e^{-ia k\cdot x}.
 \tag{LS19}
\]
It is periodic, but is used below only on \(\mathbb T_a^3\). Direct substitution into LS16 gives the exact identity
\[
 E[U_a(f)\overline{U_a(g)}]
 =\frac1{(2\pi)^3}\int_{\mathbb T_a^3}
             F_a(k)\widehat f_a(k)\overline{\widehat g_a(k)}\,dk.
 \tag{LS20}
\]
The sesquilinear form for complex tests is the extension of the real covariance by real and imaginary parts.

For every Schwartz \(f\), Poisson summation gives
\[
 \widehat f_a(k)=\sum_{m\in\mathbb Z^3}
                       \widehat f(k+2\pi m/a).
 \tag{LS21}
\]
The series and its derivatives converge absolutely. For \(0<a\le1\), \(k\in\mathbb T_a^3\) and \(m\ne0\), each shifted coordinate has absolute value at least that of the corresponding fundamental-domain coordinate. Moreover
\[
 |k+2\pi m/a|\ge \pi|m|/a.
\]
These two facts imply, for \(m\ne0\), that a Schwartz bound of order \(N+4\) is at most
\[
 C_{f,N}(1+|k|)^{-N}(1+|m|)^{-4}.
\]
The summability in \(m\), together with the unshifted term, gives
\[
 |\widehat f_a(k)|\le C_{f,N}(1+|k|)^{-N},
 \quad k\in\mathbb T_a^3,\quad 0<a\le1,
 \tag{LS22}
\]
for any fixed \(N\). The nonzero aliases also tend uniformly to zero on every fixed compact set. In particular \(\widehat f_a(k)\to\widehat f(k)\) pointwise.

**Lemma LS4.** The rescaled critical density satisfies
\[
 F_a\longrightarrow F=B_\Delta |k|^{-s}
 \quad\hbox{in distributions and almost everywhere}.
 \tag{LS23}
\]

**Proof.** BS3 has already extended H2 to all real Schwartz bulk tests, so LS20 can be tested with functions whose Fourier transforms are smooth and compactly supported. For all sufficiently small \(a\), LS21 has no nonzero aliases anywhere on the fundamental domain for such a test. Given any \(\psi\in C_c^\infty(\mathbb R^3)\), choose
\(\widehat f=\psi\) and a smooth compact \(\widehat g\) equal to one on its support. Complexification of H2 is legitimate as above. The covariance limit gives
\[
 \int F_a(k)\psi(k)\,dk\longrightarrow
             \int F(k)\psi(k)\,dk.
 \tag{LS24}
\]
The Riesz Fourier constant in LS3 follows directly from
\(|x|^{-2\Delta}=\Gamma(\Delta)^{-1}\int_0^\infty
 t^{\Delta-1}e^{-t|x|^2}\,dt\), the Gaussian Fourier integral, and a change of variable. Thus no unidentified normalization enters LS24.

The representative in Lemma LS3 makes \(F_a\) coordinatewise decreasing after reflecting each open orthant into the positive orthant, until its domain boundary, where it drops to zero. The same upper/lower rectangular-average squeeze used in BS14 upgrades distributional convergence to pointwise convergence at every point of these open orthants. The limit \(F\) is continuous there. The excluded coordinate planes form one fixed null set, independent of \(a\); this also supplies the almost-everywhere fiberwise convergence used below. This proves LS23. \(\square\)

## 5. The full microscopic projection formula

The following fact uses only stationary covariance, not Gaussianity. Suppose
\(X=\sum_x u_x\sigma_x\) with \(u\in\ell^1(\mathbb Z^3)\). Define
\[
 A^{\rm lat}(q)=\frac1{2\pi}\int_{-\pi}^{\pi}g(p,q)\,dp,\qquad
 B_u^{\rm lat}(q)=\frac1{2\pi}\int_{-\pi}^{\pi}
                       g(p,q)\widehat u(p,q)\,dp.
 \tag{LS25}
\]
Then
\[
 \|P_{\mathcal L}X\|_2^2
 =\frac1{(2\pi)^2}\int_{\mathbb T^2}
                \frac{|B_u^{\rm lat}(q)|^2}{A^{\rm lat}(q)}\,dq.
 \tag{LS26}
\]
The quotient is set to zero when \(A^{\rm lat}=0\); fiberwise Cauchy--Schwarz makes its numerator zero there.

**Proof.** A finite plane coefficient vector \(b_z\) has variance
\((2\pi)^{-2}\int A^{\rm lat}(q)|\widehat b(q)|^2\,dq\);
its covariance with \(X\) is the corresponding pairing with \(B_u^{\rm lat}\).
Trigonometric polynomials are dense in \(L^2(A^{\rm lat}(q)dq)\): the measure is finite, continuous functions are dense, and uniform trigonometric approximation applies. Hence the closed plane spin span is isometric to this weighted Fourier space, modulo zero-norm vectors.

Fiberwise Cauchy--Schwarz gives
\[
 \frac{|B_u^{\rm lat}(q)|^2}{A^{\rm lat}(q)}
 \le\frac1{2\pi}\int_{-\pi}^{\pi}
                       g(p,q)|\widehat u(p,q)|^2\,dp.
 \tag{LS27}
\]
The right side integrates to \(\operatorname{Var}X<\infty\), so
\(B_u^{\rm lat}/A^{\rm lat}\) is a legitimate representing vector in the weighted space. It satisfies all finite normal equations; taking the Hilbert completion proves LS26. Hermitian symmetry gives the same energy for the real span in LS2. Infinite \(\ell^1\) coefficients follow by uniform approximation of \(X\) and continuity of orthogonal projection. \(\square\)

For the source LS1, put
\[
 A_a(q)=\frac1{2\pi}\int_{\mathbb R}F_a(\omega,q)\,d\omega,\qquad
 B_{a,f}(q)=\frac1{2\pi}\int_{\mathbb R}
                         F_a(\omega,q)\widehat f_a(\omega,q)\,d\omega.
 \tag{LS28}
\]
The factors are zero outside the projected Brillouin zone. The change of variables in LS26 is exact:
\[
 A_a(q)=c^2a^{s-1}A^{\rm lat}(aq),\qquad
 B_u^{\rm lat}(aq)=c^{-1}a^{\Delta-2}B_{a,f}(q),
 \quad u_x=ca^{3-\Delta}f(ax).
\]
Consequently
\[
 \boxed{\quad
 L_a(f)=\frac1{(2\pi)^2}\int_{\mathbb R^2}
                         \frac{|B_{a,f}(q)|^2}{A_a(q)}\,dq .
 \quad}
 \tag{LS29}
\]
The \(a^{-2}\) in the quotient is canceled by the tangential change-of-variable factor \(a^2\). This pays the normalization of the microscopic projection rather than replacing it by a trial continuum formula.

## 6. Convergence of the quotient: proof of Theorem LS1

For almost every \(q\ne0\), LS18, LS22 and LS23 imply
\[
 A_a(q)\to A(q)>0,\qquad B_{a,f}(q)\to B_f(q).
 \tag{LS30}
\]
The normal domination for the first limit is
\((\omega^2+|q|^2)^{-s/2}\), integrable in \(\omega\) because \(s>1\). The same bound with LS22 handles the second limit. This is where \(\Delta<1\) is required in the spectral proof.

The potentially small inverse denominator is controlled before taking any limit. Fiberwise Cauchy--Schwarz gives
\[
 0\le\frac{|B_{a,f}(q)|^2}{A_a(q)}
 \le \frac1{2\pi}\int_{\mathbb R}
                  F_a(\omega,q)|\widehat f_a(\omega,q)|^2\,d\omega
 \le V_f(q),
 \tag{LS31}
\]
where, for any fixed sufficiently large \(N\), one may take
\[
 V_f(q)=C_{f,N}\int_{\mathbb R}
       (\omega^2+|q|^2)^{-s/2}
       (1+\sqrt{\omega^2+|q|^2})^{-2N}\,d\omega.
 \tag{LS32}
\]
This majorant is integrable over \(\mathbb R^2\). Indeed its integral is bounded by
\(C\int_{\mathbb R^3}|k|^{-s}(1+|k|)^{-2N}dk\), finite at zero since \(s<3\) and at infinity for \(2N>3-s\).

Thus LS30 identifies the pointwise limit of the quotient and LS31 controls both high tangential frequencies and the denominator. Dominated convergence in LS29 proves LS6. No unproved uniform inverse-covariance estimate, lower bound on a critical spectral density at zero, or exchange of a bare operator supremum with a limit has been used.

## 7. An explicit asymptotically optimal decoder

For \(f\in C_c^\infty(\{t>0\}\times\mathbb R^2;\mathbb R)\), define the inherited positive fractional Poisson kernel
\[
 p_t(z)=\frac{1-\Delta}{\pi}
                \frac{t^{2-2\Delta}}{(t^2+|z|^2)^{2-\Delta}},
 \qquad
 p_f(z)=\int_{t>0}\int_{\mathbb R^2}
                      f(t,w)p_t(z-w)\,dw\,dt.
 \tag{LS33}
\]
The covariance normal equation from plane-rank gives
\(\widehat p_f(q)=B_f(q)/A(q)\).
The function \(p_f\) is smooth and has decay \(O((1+|z|)^{-(4-2\Delta)})\). It may be signed when \(f\) is signed; all covariance tail estimates use absolute coefficients.

Let
\[
 Z_a(f)=c\,a^{2-\Delta}\sum_zp_f(az)\sigma_{(0,z)}.
 \tag{LS34}
\]
BS3 and its polynomial-tail extension imply
\[
 E[U_a(f)Z_a(f)]\to L_\Delta(f),\qquad
 E[Z_a(f)^2]\to L_\Delta(f).
 \tag{LS35}
\]
Since \(Z_a(f)\in\mathcal L\), Theorem LS1 now gives the stronger conclusion
\[
 \boxed{\quad
 \|P_{\mathcal L}U_a(f)-Z_a(f)\|_2^2
 =L_a(f)-2E[U_a(f)Z_a(f)]+E[Z_a(f)^2]
 \longrightarrow0 .
 \quad}
 \tag{LS36}
\]
The explicit decoder was already known. Its asymptotic optimality over the whole microscopic plane is the additional conclusion proved here. For a general Schwartz bulk \(f\), LS6 still applies without asserting the particular polynomial-tail formula LS33 at a boundary-intersecting source.

## 8. A macroscopic nonlinear boundary response in the original state

Let \(\mathcal B=\sigma(\sigma_{(0,z)}:z\in\mathbb Z^2)\), and let \(\theta(t,z)=(-t,z)\). The exact original critical half-space product, proved with the arbitrary signed boundary comparison and the critical free-state passage in the fully read [information-flow manuscript, IF1--IF3](information-flow.md), gives for real upper-half \(U_a(f)\)
\[
 \|M_a(f)\|_2^2=E[U_a(f)U_a(\theta f)],
 \qquad M_a(f)=E[U_a(f)\mid\mathcal B].
 \tag{LS37}
\]
This is the inherited infinite-plane theorem, not an automatic consequence of a finite-volume conditional independence. Its hypotheses match the present original critical state; the source has finite support at each fixed mesh.

Nested projection therefore gives exactly
\[
 \|M_a(f)-P_{\mathcal L}U_a(f)\|_2^2
 =E[U_a(f)U_a(\theta f)]-L_a(f).
 \tag{LS38}
\]
Combining H2 with Theorem LS1 proves
\[
 \boxed{\quad
 \|M_a(f)-P_{\mathcal L}U_a(f)\|_2^2
 \longrightarrow
 R_\Delta(f):=Q(f,\theta f)-L_\Delta(f).
 \quad}
 \tag{LS39}
\]

**Corollary LS5.** If \(f\ne0\) is real, smooth, compactly supported strictly above the plane, then
\[
 R_\Delta(f)>0.
 \tag{LS40}
\]
Thus H2 forces a nonvanishing nonlinear boundary-prediction component at the bulk scale in the original Ising model.

**Proof of strictness.** We give the precise continuous-rate argument, crediting the inherited plane-rank spectral formula. Write \(\rho=s/2=3/2-\Delta\in(1/2,1)\). At each \(q\ne0\), define the probability measure
\[
 \nu_q(dr)=Z_q^{-1}(r^2-|q|^2)^{-\rho}
                         \mathbf1_{\{r>|q|\}}\,dr,\qquad
 Z_q=\frac12|q|^{1-2\rho}
                  B(\rho-\tfrac12,1-\rho).
 \tag{LS41}
\]
The normal Fourier transform of \(F\) is
\[
 Q_q(t)=A(q)\int e^{-r|t|}\nu_q(dr).
 \tag{LS42}
\]
This follows from the elementary resolvent representation of
\((\omega^2+|q|^2)^{-\rho}\); it is the already reviewed plane-rank P12--P13, not a new representation.

Let \(\widehat f_t(q)=\int e^{-iq\cdot z}f(t,z)\,dz\), and set
\[
 H_f(q,r)=\int_0^\infty e^{-rt}\widehat f_t(q)\,dt.
 \tag{LS43}
\]
Tangential Fourier integration and LS42 give the exact nonnegative expression
\[
 R_\Delta(f)
 =\frac1{(2\pi)^2}\int_{\mathbb R^2}
           A(q)\left\{
             \int |H_f(q,r)|^2\nu_q(dr)
             -\left|\int H_f(q,r)\nu_q(dr)\right|^2
               \right\}\,dq.
 \tag{LS44}
\]
All terms are finite, since they are the reflected covariance and the bounded prediction energy already identified; alternatively the positive distance of the compact source from the plane supplies exponential decay in \(r\).

For every \(q\) for which \(t\mapsto\widehat f_t(q)\) is nonzero, the variance in braces is strictly positive. If it were zero, the analytic function \(r\mapsto H_f(q,r)\) would be constant on the continuous support \((|q|,\infty)\). It tends to zero as \(r\to\infty\), so the constant would be zero. The uniqueness of the Laplace transform of a compactly supported function, equivalently analytic continuation followed by Fourier uniqueness, would then give \(\widehat f_t(q)=0\) almost everywhere in \(t\), a contradiction. Because \(f\ne0\), tangential Plancherel shows that the set of such nonzero \(q\) has positive measure. Also \(A(q)>0\). Thus LS44 is strictly positive. \(\square\)

For unit-mass smooth mollifiers \(f_\epsilon\) approaching a point \((R,0)\) with support remaining above the plane, the old plane-rank constant supplies
\[
 R_\Delta(f_\epsilon)
 \longrightarrow
 \big[2^{-2\Delta}-(1-\Delta)\big]R^{-2\Delta}>0.
 \tag{LS45}
\]
Here the order is \(a\downarrow0\) at each fixed smooth \(f_\epsilon\), then \(\epsilon\downarrow0\). No optimal microscopic projection theorem for an unsmeared rescaled point spin is asserted.

## 9. The Gaussian branch still has an information-transfer gap

The conclusion LS39 is not a fourth-cumulant lower bound. Even if the bulk law were Gaussian, the microscopic conditional magnetization need not converge to a function of its smooth spin trace.

There is a precise description of what would have to remain hidden on such a branch. Suppose the additional bulk law convergence in BS4 holds and is Gaussian. Then the bulk and every fixed smooth trace family are jointly Gaussian by BS4. For \(f\) as in LS33, the variable \(T(p_f)\) is the Gaussian conditional mean of \(U=\Phi(f)\) on the full trace.

Let
\[
 N_a(f)=M_a(f)-P_{\mathcal L}U_a(f).
\]
For every fixed finite collection of real Schwartz plane tests \(h_1,\ldots,h_m\), and every fixed bounded continuous \(H:\mathbb R^m\to\mathbb R\),
\[
 E\!\left[N_a(f)\,
       H(T_{a,0}(h_1),\ldots,T_{a,0}(h_m))\right]\longrightarrow0,
 \qquad
 \|N_a(f)\|_2^2\longrightarrow R_\Delta(f)>0.
 \tag{LS46}
\]
Indeed, conditioning on the actual plane replaces \(M_a\) by \(U_a\) inside the displayed expectation. LS36 replaces the optimal linear predictor by \(Z_a(f)\) in \(L^2\). The joint convergence and the uniform moment envelope from BS pass the resulting expectation to
\[
 E[(U-T(p_f))H(T(h_1),\ldots,T(h_m))]=0
\]
by Gaussian regression. The polynomially decaying \(p_f\) can first be cut off and then recovered with the BS22 tail bound; no extra trace-law assumption is needed. The same conclusion holds for a fixed polynomial \(H\), using the higher moments already proved in BS4.

Thus on a hypothetical Gaussian bulk branch, a positive amount of original boundary-prediction energy would become asymptotically invisible to every fixed finite smooth trace observation. This is an explicit conditional information constraint. No estimate excluding this nonlinear information loss has been proved here.

## 10. Source, proof audit and continuation

The complete BS manuscript, complete BS independent review and both corresponding handoffs were read before adopting BS7, BS16, BS18--BS24 and the fixed-observable moment transfer. The earlier complete plane-rank manuscript, complete plane-projection review and complete information-flow manuscript were also read. The coordinator's Fourier seed overlaps the author's continuation and is recorded as a joint formation contribution; the coordinator cannot supply the independent review of this strengthening.

**Primary classical source.** Aizenman and Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), version 2021-06-17. The actual input is its subcritical Fourier representation/monotonicity, infrared domination and the small-momentum part of Corollary 5.5. Sections 5.2--5.3 through the proof of Corollary 5.5, including (5.16)--(5.22), and Appendix A.3 including the full finite transfer-matrix proof were freshly inspected. The critical density is constructed here; no absolutely convergent critical Fourier series or pointwise critical \(\beta\)-limit is imported.

There is a source precision issue which does not enter this proof. The Appendix's displayed (A.21) bounds the total mass for general \(v\) by \(\|v\|_2^2G_\beta(0)\). That bound is not used and is inconsistent with its own \(n=0\) covariance formula for a positive two-site \(v\). The correct mass needed for the main Section 5.3 representation is exactly the plane covariance quadratic form in (5.16). The finite transfer-matrix argument supplies positive spectral weights with that mass. The present proof uses the main subcritical monotonicity conclusions and pays its own integrated spectral bound LS13; it does not use the erroneous general-\(v\) mass estimate, an all-temperature uniqueness claim or an unproved arbitrary-source critical spectral representation.

No numerical experiment or mathematical checker was run. The finite Fourier identities, Gaussian theta-window estimate, critical limit, alias estimate and quotient convergence are analytic. A complete independent nonauthor review of this new strengthening remains a separate step.

The surviving question is now the nonlinear one: exclude the behavior quantified in LS46, or find a different original-model estimate which converts LS39 into a bulk connected-correlation lower bound. Neither full-mesh H2 nor the original non-Gaussian conformal-limit assertion has been proved.
