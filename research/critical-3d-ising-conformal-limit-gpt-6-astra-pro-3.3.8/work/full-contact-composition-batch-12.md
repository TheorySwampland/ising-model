# Full periodic covariance loss from the classical spectral residue

Unit **Ising 3.3.8**, batch 12. Author: **root / Lacia**.
Date: 2026-10-11 UTC. Status: author composition, awaiting a separate
nonauthor review. This note leaves the frozen PC manuscript unchanged.

The period-seven comparison [PC](periodic-schur-comparison-batch-12.md)
keeps a relocation term of order \(N^3\). Its size can be determined
after explicitly adding the actual classical covariance limit proved
in unit 3. The entire covariance loss has a contact leading term,
with a coefficient different from the conditional residual coefficient.
This is a direct composition of stated results, not a new scale-selection
mechanism.

## 1. Exact inputs and normalization

Use PC1--PC13, PC16--PC17 and PC27--PC32, with the same prescribed
critical free nearest-neighbor state, star map, trace law and bounded
source-independent observable \(\Psi_s\). In particular
\[
 S=\{x:x_1+2x_2+3x_3=0\bmod7\},\qquad
 h(p)=\frac{1+2\sum_i\cos p_i}{7},\qquad
 1-h(p)=\frac{\mathcal E(p)}7,
 \tag{CP1}
\]
where \(\mathcal E(p)=2\sum_i(1-\cos p_i)\). The last identity is exact
on the whole torus. The spectral measure is \(g_c(p)\,dp/(2\pi)^3\),
with \(0\le g_c(p)\le C/\mathcal E(p)\). Write
\[
 M_N(f)=\sum_x f((x-c_0)/N)\sigma_x,\qquad
 U_N(f)=\sum_{s\in S}f((s-c_0)/N)\Psi_s,
\]
\[
 d_N(f)_x=f((x-c_0)/N)-f((c(x)-c_0)/N).
\]
Here \(f,g\) are any fixed real Schwartz functions, \(c_0\) is one fixed
real lattice-coordinate center, and \(N\to\infty\) ranges over all
positive real scales.

The additional adopted input is
\[
 H_N(q):=N^{-2}g_c(q/N)
   \ \longrightarrow\ \frac{L_c}{|q|^2}
       \quad\hbox{in distributions on every fixed compact set},
 \qquad L_c\ge0.
 \tag{CP2}
\]
For each compact set this definition is used only once it lies within
the rescaled principal torus. No assumption \(L_c>0\) is made.

CP2 is the Fourier form of the actual classical covariance limit in
unit 3's
[native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md),
the critical-axis/axis-to-bulk sections, and
[classical-field-limit.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md).
Their convention is \(G_c(x)\sim A_c/|x|\) in the sense
\(|x|G_c(x)\to A_c=L_c/(4\pi)\), including \(A_c=0\).
The Fourier transform of \(1/(4\pi|x|)\) is \(1/|q|^2\) with the present
normalized inverse transform. The actual rescaled distribution passage,
including periodic aliases for a Schwartz Fourier test, is also
reconstructed in the thermal manuscript's Section 4.

The Euclidean tangent and canonical-axis premises of that unit-3 result
are retained. This note is not a fresh complete verification of their
ancestry. PC alone does not assert CP2.

## 2. The relocation term has an explicit limit

For \(\widehat f(q)=\int f(u)e^{-iq\cdot u}\,du\), put
\[
 F_N(p)=\sum_x f((x-c_0)/N)e^{-ip\cdot x},\qquad
 G_N(p)=\sum_x g((x-c_0)/N)e^{-ip\cdot x}.
\]
The exact PC13 identity decomposes
\(\operatorname{Cov}(M_{d_N(f)},M_N(g))\) into the central contribution
\[
 I_N(f,g)=\int_{\mathbb T^3}
          (1-h(p))F_N(p)\overline{G_N(p)}g_c(p)\,
                         \frac{dp}{(2\pi)^3}
 \tag{CP3}
\]
and six shifted contributions with \(F_N(p-\kappa_j)\) and factor
\(-h(p)\), \(\kappa_j=2\pi j(1,2,3)/7\), \(j=1,\ldots,6\).

Each nonzero shift is negligible after division by \(N^3\).
Indeed zero and \(\kappa_j\) are a fixed positive torus distance apart,
so for every \(p\), at least one of \(G_N(p)\) and
\(F_N(p-\kappa_j)\) is \(O_m(N^{3-m})\) by PC14. The other is \(O(N^3)\).
The facts \(|h|\le1\) and \(\int g_c\,dp/(2\pi)^3=G_c(0)=1\)
give the uniform bound \(O_m(N^{6-m})=o(N^3)\), choosing \(m>3\).
All six aliases have been retained in this estimate.

To evaluate CP3, set \(q=Np\). On any fixed compact \(q\) set,
Poisson summation gives
\[
 N^{-3}F_N(q/N)\longrightarrow \widehat f(q),\qquad
 N^{-3}G_N(q/N)\longrightarrow \widehat g(q)
\]
uniformly. The common center contributes the phase
\(e^{-i(q/N)\cdot c_0}\), which cancels in the product; the remaining
Poisson aliases vanish rapidly. Also
\[
 N^2(1-h(q/N))=\frac{N^2\mathcal E(q/N)}7
       \longrightarrow \frac{|q|^2}7
\]
uniformly on compact sets. On the principal rescaled torus the infrared
bound gives \(0\le H_N(q)\le C|q|^{-2}\). Its mass on compact sets is
uniformly bounded in dimension three.

Insert a fixed smooth compact cutoff in CP3 after rescaling. The moving
test factor converges uniformly to
\(|q|^2\widehat f(q)\overline{\widehat g(q)}/7\).
The uniform local mass bound pays this difference, and CP2 evaluates
the fixed smooth test. The resulting cutoff limit is
\((L_c/7)\int \widehat f\overline{\widehat g}\) with that cutoff.

The cutoff can be removed uniformly in \(N\): CP1 and the infrared
bound imply \(0\le(1-h(p))g_c(p)\le C\) on the entire torus.
Moreover PC14 gives
\[
 |N^{-3}F_N(q/N)|+|N^{-3}G_N(q/N)|
       \le C_m(1+|q|)^{-m}
\]
on its principal rescaling. Their product has an integrable rapid
majorant. No pointwise convergence of \(H_N\) is required. Parseval
therefore yields
\[
 \boxed{N^{-3}\operatorname{Cov}(M_{d_N(f)},M_N(g))
             \longrightarrow\frac{L_c}{7}\int f(u)g(u)\,du.}
 \tag{CP4}
\]
The swapped cross covariance has the same limit.
PC16--PC17 give
\(\operatorname{Cov}(M_{d_N(f)},M_{d_N(g)})=O_{f,g}(N)=o(N^3)\).

## 3. The whole coefficient and its finite scale derivatives

Let
\[
 \gamma=\frac17\sum_{z\in S}E(R_0R_z),\qquad
 R_s=\sum_{x\in C_s}\{\sigma_x-E(\sigma_x\mid\sigma_S)\}.
\]
PC28--PC29 prove exponential summability, the strict lower bound
\(\gamma\ge(6/7)\operatorname{sech}^2(6\beta_c)>0\), and the conditional
residual covariance
\[
 K(\bar f_N,\bar g_N)=\gamma N^3\int fg+O_{f,g}(N).
\]
The exact total-covariance identity PC32, together with CP4, gives
\[
 \boxed{
 \operatorname{Cov}(M_N(f),M_N(g))
   -\operatorname{Cov}(U_N(f),U_N(g))
  =\left(\gamma+\frac{2L_c}{7}\right)N^3\int fg+o_{f,g}(N^3).
 }
 \tag{CP5}
\]
Thus the full coefficient is strictly positive on both possible
residue branches. On the branch \(L_c=0\) it equals \(\gamma\).
For \(L_c>0\), retaining only the conditional contact term misses the
explicit \(2L_c/7\) relocation contribution. PC32's original
\(O(N^3)\) bound and warning were correct at its narrower input scope.

There is a useful finite-derivative version. For fixed \(j\ge0\), with
\(D=N\partial_N\) and the center fixed, PC35 and Leibniz's rule express
the \(j\)-th derivative of the left side of CP5 as a finite sum of
the same bilinear differences for
\((\mathscr D^k f,\mathscr D^{j-k}g)\), where
\(\mathscr Df=-u\cdot\nabla f\). Apply CP5 separately to every pair.
Integration by parts gives
\[
 \int(\mathscr D f)g+f(\mathscr D g)=3\int fg,
\]
and hence the sum of the binomial-weighted integrals at order \(j\)
is \(3^j\int fg\). Therefore
\[
 D^j\{\operatorname{Cov}(M_N(f),M_N(g))
        -\operatorname{Cov}(U_N(f),U_N(g))\}
 =3^j\left(\gamma+\frac{2L_c}{7}\right)N^3\int fg+o_{f,g,j}(N^3).
 \tag{CP6}
\]
This argument does not differentiate an uncontrolled little-o remainder.

For the original Gaussian \(w(u)=e^{-|u|^2}\), write
\(A^2=\operatorname{Var}M_N(w)=V(N)\) and
\(B^2=\operatorname{Var}U_N(w)\), as in PC37.
The inherited \(V(N)\asymp N^3\chi_{\lceil N\rceil}\) with
\(\chi_n\to\infty\) and CP5 imply
\[
 \boxed{\frac{V(N)}{N^3}\log\frac{B(N)}{A(N)}
      \longrightarrow
    -\frac12\left(\gamma+\frac{2L_c}{7}\right)\int w(u)^2\,du.}
 \tag{CP7}
\]
This is the first correction to a one-step amplitude comparison.
It does not identify \(V(N)\), its fixed pure-power normalization,
or its physical signed drift.

## 4. Evidence and remaining boundary

Root read the full new PC proof, the specified canonical-density,
critical-axis and axis-to-bulk sections of the unit-3 momentum proof,
the complete classical-field-limit and homogeneous-thermal-window
manuscripts, and the complete new thermal proof. Only the critical
covariance part, not the thermal-window theorem, is needed for CP2.

Root proposed the coefficient in CP5. Before this note was written,
audit_geometry checked its low-frequency and alias mechanism;
audit_base supplied the exact global identity CP1 and the distributional
form of the compact-cutoff proof. These are **formation inputs**, not
independent reviews. A separate reviewer is to check this complete
composition after freezing; the review will not count as an additional
independent verification of the earlier PC or unit-3 ancestry.

The reference state, real meshes, sources and true nonlinear trace
observable are unchanged. No Gaussian law or independence of the
conditional residual, no Ising form of the induced trace action, no
iterated-map contraction, and no positive limiting fourth defect
follows from CP5. The anomalous pure power, full joint limit,
non-Gaussianity and the original OS/Möbius requirements remain open.

