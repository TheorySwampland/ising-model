# Long-wave source response after exact local variance matching

Unit Ising 3.3.6, batch 15. Author: root / Lacia. Date: 2026-10-09 UTC. This is a new finite Gaussian-start response theorem and an ordered limit of its coefficients. The complete original Ising target remains open.

The credited Ising 3.3.7 radial-curvature theorem constructs an exact finite branch on which every individual continuous-spin variance is fixed. Its bounded-jet obstruction does not decide the behavior of that branch, whose second jets can grow. This note computes the remaining response after allowing the exact matching. A positive, explicitly evaluated long-wave curvature survives. For the unchanged positive Gaussian source of radius \(R\), its variance-normalized second response grows as \(R^2\), even though every single-site variance is stationary to all orders on the local matching branch.

The off-diagonal Gaussian curvature and the finite matching construction are credited RC inputs. The transitive response identity, its massive cubic momentum profile, and the positive Gaussian-source limit below are the new statements. No positive-time infinite-volume radial law, uniform Taylor remainder, original Ising Binder lower bound, or conformal limit is inferred.

## 1. Finite definition and credited input

Fix a finite connected vertex-transitive graph with a transitive automorphism group preserving
\[
 Q=D-J>0,\qquad J_{xy}=J_{yx}\ge0,\quad J_{xx}=0,\qquad G=Q^{-1}.
 \tag{RV1}
\]
The diagonal of \(Q\) is constant, as is \(g=G_{xx}>0\). Write \(\mathbf1\) for the constant vector and \(G\mathbf1=\chi\mathbf1\), with \(\chi>0\). Transitivity suffices in this section; commutativity of the full automorphism algebra is not assumed.

Consider the finite continuous-spin density near \(t=0\),
\[
 d\nu_t(\phi)\propto
 \exp\!\left[-\tfrac12\phi^TQ\phi+
       t\sum_x\log|\phi_x|-\tfrac12\sum_x\tau_x(t)\phi_x^2\right]d\phi,
 \qquad \tau_x(0)=0.
 \tag{RV2}
\]
All derivatives here are derivatives of actual normalized finite integrals. The complete credited RC proof justifies their differentiability on a sufficiently small two-sided interval. Let \(\mathsf C(t)=E_t\phi\phi^T\). The unique finite local variance-matching branch has
\[
 \mathsf C(t)_{xx}=g,\qquad \tau'_x(0)=g^{-1}.
 \tag{RV3}
\]
Its local uniqueness and transitive invariance force all \(\tau_x(t)\) to be equal near zero: applying any automorphism gives another solution with the same initial point, so uniqueness identifies the solutions. Denote their common second derivative by \(\eta\).

Here is the exact credited curvature formula in the conventions needed below. Put
\[
 B(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r
       =\frac23r^3+O(r^5),\qquad
 w_{xy}=\frac2g B(G_{xy}/g)\quad(x\ne y),
\]
\[
 M_{xy}=w_{xy}\quad(x\ne y),\qquad
 M_{xx}=-\frac2g\sum_{y\ne x}(G_{xy}/g)B(G_{xy}/g).
 \tag{RV4}
\]
For distinct vertices, \(0<G_{xy}/g<1\), so \(w_{xy}>0\). Then
\[
 \mathsf C'(0)=0,\qquad
 \mathsf C''(0)=G(M-\eta I)G.
 \tag{RV5}
\]
The hypotheses are finite positive Gaussian precision, a ferromagnetic off-diagonal part, and the stationary first jet. This is not a statement about an Ising covariance at positive \(t\).

The exact source for RV2–RV5 is the full [RC manuscript](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-curvature.md), RC1–RC17, with its complete [nonauthor review](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/radial-curvature-review.md). Both actual full texts were read. Their exact bytes and read scopes are archived in [the root intake](../input/batch15-root-peer-intake.json). No Gaussian covariance identity is imported from a summary alone.

## 2. A strict finite susceptibility gap

Let \(m_0\) be the common row sum of \(M\), and \(h=(G^2)_{xx}\), also independent of \(x\). Taking the diagonal of RV5 and using RV3 gives
\[
 \eta=\frac{(GMG)_{xx}}{h}
      =\frac{\operatorname{tr}(G^2M)}{\operatorname{tr}(G^2)}.
 \tag{RV6}
\]
The second equality follows by summing the identical diagonal equations and cyclically permuting a finite trace. It does not require \(G\) to commute with \(M\).

Define
\[
 a=m_0-\eta
 =\frac{\operatorname{tr}[G^2(m_0I-M)]}{\operatorname{tr}(G^2)}.
 \tag{RV7}
\]
The matrix \(m_0I-M\) is the weighted graph Laplacian with weights \(w_{xy}\). Thus
\[
 \boxed{\quad
 a=\frac{\displaystyle\sum_{\{x,y\}}w_{xy}
                     \|Ge_x-Ge_y\|_2^2}
              {\operatorname{tr}(G^2)}>0.
 \quad}
 \tag{RV8}
\]
Every unordered pair is counted once. The equality follows by writing the Laplacian as \(\sum_{\{x,y\}}w_{xy}(e_x-e_y)(e_x-e_y)^T\). Strict positivity uses an interacting connected graph with at least two vertices: an edge has positive weight, and the two columns of the invertible matrix \(G\) cannot agree. A single isolated coordinate has \(a=0\), consistently with exact scalar variance matching.

For the susceptibility
\[
 \chi(t)=|V|^{-1}\operatorname{Var}_t\!\left(\sum_x\phi_x\right),
 \qquad \chi(0)=\chi,
\]
RV5 and the common row sums give
\[
 \boxed{\qquad \chi'(0)=0,\qquad \chi''(0)=\chi^2a>0.\qquad}
 \tag{RV9}
\]
This is a strict response after *exact* local variance matching. Boundedness of \(\eta\) is not an assumption.

On a finite abelian torus, write \(G(z)=G_{0z}\), \(w(z)=w_{0z}\), and \(H=G*G\), with convolution over the torus. The common diagonal of \(M\) is denoted \(m_d\). Then RV6–RV7 become
\[
 \eta=m_d+\sum_{z\ne0}w(z)\frac{H(z)}{H(0)},\qquad
 \boxed{\quad a=\sum_{z\ne0}w(z)
                \left(1-\frac{H(z)}{H(0)}\right).\quad}
 \tag{RV10}
\]
Here \(H(z)\ge0\) and \(H(z)\le H(0)\) by Cauchy–Schwarz. Invertibility makes the latter inequality strict for a nonzero torus translation: equality would make two rows of \(G\) identical. Formula RV10 supplies a positive real-space object whose small-mass limit can be evaluated without diagonalizing two noncommuting matrices.

The credited RC construction extends the exact finite matching branch, after leaving its small interval, to a positive radial pinning path with \(\tau_x(t)-t\) bounded and a finite Ising hard endpoint. This observation will be used only for the finite-model dictionary. It does not assert variance matching throughout the extension or a matching interval uniform in graph size.

## 3. Massive cubic coefficients and order of limits

From now on \(\beta>0\) is fixed; it may be set equal to the exact original \(\beta_c\). For an integer side length \(L\ge5\), take the nearest-neighbor torus \(T_L=(\mathbb Z/L\mathbb Z)^3\), and put
\[
 Q_{\mu,L}=\beta(L_{\rm lat,T_L}+\mu^2I),\qquad 0<\mu\le1.
 \tag{RV11}
\]
The torus Laplacian has diagonal six and off-diagonal minus one on its six distinct neighbors. The actual pair coupling at the finite hard endpoint is exactly \(\beta\). The mass in RV11 is diagonal and is constant when radii are one, so it does not change those endpoint pair couplings. These are auxiliary periodic finite models; no periodic-to-free critical scaling theorem is assumed here.

At each fixed \((\mu,L)\), use the exact finite local matching branch RV3. Its susceptibility at zero is
\[
 \chi_{\mu,L}(0)=\frac1{\beta\mu^2}.
 \tag{RV12}
\]
We first let \(L\to\infty\) at fixed positive \(\mu\), and only in the *derivative coefficients*. Define on \(\mathbb Z^3\)
\[
 q(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 G_\mu(z)=\frac1\beta\int_{[-\pi,\pi]^3}
       \frac{e^{ik\cdot z}}{\mu^2+q(k)}\,\frac{dk}{(2\pi)^3},
\]
\[
 g_\mu=G_\mu(0),\quad H_\mu=G_\mu*G_\mu,\quad
 w_\mu(z)=\frac2{g_\mu}B(G_\mu(z)/g_\mu)\ (z\ne0),\quad
 g=\lim_{\mu\downarrow0}g_\mu\in(0,\infty).
 \tag{RV13}
\]
The symbol \(g\) in the rest of the note is the massless *Gaussian* on-site Green function at coupling \(\beta\). It is not the physical critical Ising two-point function.

For fixed positive \(\mu\), all kernels and sums used below decay exponentially and are absolutely summable. Periodization gives
\[
 G_{\mu,L}(z)=\sum_{n\in\mathbb Z^3}G_\mu(z+Ln),\qquad
 H_{\mu,L}(z)=\sum_{n\in\mathbb Z^3}H_\mu(z+Ln).
 \tag{RV14}
\]
Thus RV10 and every fixed absolutely summable source contraction have thermodynamic limits at fixed \(\mu\). In particular,
\[
 a_\mu=\sum_{z\ne0}w_\mu(z)
         \left(1-\frac{H_\mu(z)}{H_\mu(0)}\right),\qquad
 \eta_\mu=m_{d,\mu}+
       \sum_{z\ne0}w_\mu(z)\frac{H_\mu(z)}{H_\mu(0)}.
 \tag{RV15}
\]
These are limits of finite matching jets and finite covariance derivatives. They do not define a positive-\(t\) infinite-volume matching branch.

The Fourier multiplier of the matched precision correction, with the sign convention of RV5, is
\[
 \mathcal M_\mu(k)
 =\widehat M_\mu(k)-\eta_\mu
 =\sum_{z\ne0}w_\mu(z)
       \left(\cos(k\cdot z)-\frac{H_\mu(z)}{H_\mu(0)}\right).
 \tag{RV16}
\]
The diagonal term \(m_{d,\mu}\) has canceled *exactly*. Replacing this weighted subtraction by a bounded diagonal or an unweighted row subtraction would give a different coefficient.

## 4. Elementary Green estimates needed for the scaling limit

The following bounds and limits are proved here to keep the coefficient calculation independent of an unexamined continuum or renormalization theorem. Constants may depend on \(\beta\) but not on \(0<\mu\le1\).

For \(z\ne0\), with \(r=|z|\),
\[
 \begin{split}
 &0<G_\mu(z)\le \frac{C e^{-c\mu r}}{1+r},\qquad
 c\mu^{-1}\le H_\mu(0)\le C\mu^{-1},\\
 &0\le1-\frac{H_\mu(z)}{H_\mu(0)}
      \le C\min\{1,\mu r\},\\
 &0<w_\mu(z)\le\frac{C e^{-c\mu r}}{(1+r)^3}.
 \end{split}
 \tag{RV17}
\]
If \(\mu z_\mu\to x\ne0\), then
\[
 \mu^{-1}G_\mu(z_\mu)\longrightarrow
       \frac{e^{-|x|}}{4\pi\beta|x|},\qquad
 \mu H_\mu(z_\mu)\longrightarrow
       \frac{e^{-|x|}}{8\pi\beta^2},\qquad
 \mu H_\mu(0)\longrightarrow\frac1{8\pi\beta^2}.
 \tag{RV18}
\]

### 4.1 Heat kernel, decay, and local scaling

Let \(p_s(z)\) be the continuous-time walk kernel with generator \(-L_{\rm lat}\). Its Fourier multiplier is \(e^{-s q(k)}\). Exponential tilting of the three independent Poisson differences gives, for \(r=|z|>0\),
\[
 p_s(z)\le C(1+s)^{-3/2}
       \exp[-c\min\{r^2/s,r\}].
 \tag{RV19}
\]
Here is a direct justification of the prefactor as well as the exponent. Shift the Fourier contour by \(i\xi\), with \(\xi\) parallel to \(z\), pointing so that its real factor is
\(\exp[-\xi\cdot z+2s\sum_j(\cosh\xi_j-1)]\). The absolute integral of the tilted characteristic function is at most
\[
 (2\pi)^{-3}\int
    \exp[-2s\sum_j\cosh\xi_j(1-\cos k_j)]\,dk
 \le C(1+s)^{-3/2}.
\]
Take \(|\xi|=c_0\min\{r/s,1\}\), with one sufficiently small constant \(c_0>0\). The inequality \(\sum_j(\cosh\xi_j-1)\le C|\xi|^2\) on that fixed bounded range proves RV19. The periodic Fourier integrand is entire in each coordinate, so the contour shift has no boundary term.

The positive semigroup representations are
\[
 G_\mu(z)=\beta^{-1}\int_0^\infty e^{-\mu^2s}p_s(z)\,ds,\qquad
 H_\mu(z)=\beta^{-2}\int_0^\infty s e^{-\mu^2s}p_s(z)\,ds.
 \tag{RV20}
\]
The second follows either by convolution and the semigroup property or by the Fourier multiplier. For \(s<r\), RV19 gives \(Ce^{-cr}\) after integration for the first formula. For \(s\ge r\), keep half of both \(\mu^2s\) and \(cr^2/s\), use \(\mu^2s+cr^2/s\ge c'\mu r\), and integrate \(s^{-3/2}e^{-c r^2/(2s)}\). This proves the first RV17 bound. The same argument for the second formula gives \(H_\mu(z)\le C\mu^{-1}e^{-c\mu r}\); this extra bound justifies the fixed-mass periodizations in RV14. The on-site case is bounded directly by RV20 and \(p_s(0)\le C(1+s)^{-3/2}\).

For \(s>0\) fixed, Fourier rescaling and \(q(\mu k)/\mu^2\to|k|^2\) give
\[
 \mu^{-3}p_{s/\mu^2}(z_\mu)
 \longrightarrow (4\pi s)^{-3/2}e^{-|x|^2/(4s)}
 \quad\text{when }\mu z_\mu\to x.
 \tag{RV21}
\]
The bound \(q(k)\ge c|k|^2\) on the Brillouin cube supplies an integrable Gaussian majorant after rescaling. Thus this limit follows by ordinary dominated convergence in the Fourier integral.

Substitute \(s/\mu^2\) in RV20. For \(x\ne0\), the interval \(s<\mu^2|z_\mu|\) has an exponentially small contribution by the \(e^{-c|z_\mu|}\) part of RV19. On the remaining interval the majorant is \(Cs^{-3/2}e^{-c|x|^2/s}e^{-s}\) for \(G\), and \(Cs^{-1/2}e^{-c|x|^2/s}e^{-s}\) for \(H\). At \(x=0\), the latter \(Cs^{-1/2}e^{-s}\) majorant still applies. Evaluating the resulting elementary Gaussian integrals proves RV18. In particular the values are \(e^{-|x|}/(4\pi\beta|x|)\) and \(e^{-|x|}/(8\pi\beta^2)\), with no undetermined continuum normalization.

### 4.2 The matched subtraction near the origin

The Fourier expression for \(H_\mu(0)\), together with \(q(k)\asymp |k|^2\), gives the two-sided \(\mu^{-1}\) bound in RV17. The same representation gives
\[
 H_\mu(0)-H_\mu(z)
 =\beta^{-2}\int
     \frac{1-\cos(k\cdot z)}{(\mu^2+q(k))^2}
       \frac{dk}{(2\pi)^3}\le C r,\qquad r\ge1.
 \tag{RV22}
\]
To check the last bound, split radial momentum at \(r^{-1}\), use
\(1-\cos(k\cdot z)\le C r^2|k|^2\) below that radius and \(1-\cos\le2\) above it, and enlarge the cube to a fixed ball. The two bounds are
\[
 C r^2\int_0^{1/r}\frac{u^4}{(\mu^2+u^2)^2}\,du\le Cr,\qquad
 C\int_{1/r}^{C_0}\frac{u^2}{(\mu^2+u^2)^2}\,du\le Cr.
\]
Positivity of \(H_\mu(z)\) and Cauchy–Schwarz also give \(0\le H_\mu(z)\le H_\mu(0)\). Dividing RV22 by the lower on-site bound proves the middle line of RV17.

Finally \(g_\mu\to g\in(0,\infty)\) follows by domination by \(q(k)^{-1}\), integrable in three dimensions. Distinct correlations stay uniformly below one. Indeed the finite Gaussian conditioning bound, passed at fixed mass to the thermodynamic limit, gives
\[
 g_\mu\left(1-(G_\mu(z)/g_\mu)^2\right)
 \ge [\beta(6+\mu^2)]^{-1}\ge(7\beta)^{-1}.
\]
Together with \(g_\mu\le g\), this bounds the correlations by one fixed \(r_*<1\). The continuous quotient \(B(r)/r^3\) is bounded on \([0,r_*]\), so the first Green bound gives the final line of RV17. Its cubic coefficient in RV4 and RV18 give, on every compact annulus \(0<|x|<\infty\),
\[
 \mu^{-3}w_\mu(z_\mu)\longrightarrow
       \frac{e^{-3|x|}}{48\pi^3\beta^3g^4|x|^3}.
 \tag{RV23}
\]
All these limits hold uniformly on compact annuli by the same dominated arguments, or by the sequential criterion on a compact set.

## 5. The complete long-wave multiplier

Put
\[
 \Gamma=\frac1{12\pi^2\beta^3g^4},\qquad
 \mathcal H(r)=\log(4/3)+1-\frac12\log(1+r^2/9)
                         -\frac3r\arctan(r/3),
 \quad \mathcal H(0)=\log(4/3).
 \tag{RV24}
\]

**Theorem 1.** Locally uniformly for \(p\in\mathbb R^3\),
\[
 \boxed{\qquad
 \mathcal M_\mu(\mu p)\longrightarrow\Gamma\mathcal H(|p|).
 \qquad}
 \tag{RV25}
\]
In particular,
\[
 a_\mu\longrightarrow\Gamma\log(4/3)>0,\qquad
 \boxed{\quad
 \lim_{\mu\downarrow0}\mu^2
       \lim_{L\to\infty}
       \frac{\chi_{\mu,L}''(0)}{\chi_{\mu,L}(0)}
 =\frac{\log(4/3)}{12\pi^2(\beta g)^4}>0.
 \quad}
 \tag{RV26}
\]

**Proof.** In RV16 the absolute bracket is bounded, for \(p\) in a fixed compact set, by
\[
 \left(1-\frac{H_\mu(z)}{H_\mu(0)}\right)
      +1-\cos(\mu p\cdot z)
 \le C_p\min\{1,\mu|z|\}.
\]
The contribution of \(0<\mu|z|\le\varepsilon\) is at most \(C_p\varepsilon\) by RV17 and shell counting. The contribution of \(\mu|z|\ge A\) tends uniformly to zero as \(A\to\infty\), by the exponential bound in RV17. On the remaining compact annulus, RV18 and RV23 permit Riemann summation. Thus the limit is
\[
 \frac1{48\pi^3\beta^3g^4}
 \int_{\mathbb R^3}\frac{e^{-3|x|}}{|x|^3}
          [\cos(p\cdot x)-e^{-|x|}]\,dx.
 \tag{RV27}
\]
The combined integrand is integrable near zero; neither of its two terms is separately integrable there. Keeping their difference is essential.

Angular integration makes RV27 equal to
\[
 \Gamma\int_0^\infty \frac{e^{-3s}}s
       \left[\frac{\sin(|p|s)}{|p|s}-e^{-s}\right]ds.
\]
Its value at zero is \(\Gamma\log(4/3)\), using
\(\int_0^\infty(e^{-3s}-e^{-4s})\,ds/s=\log(4/3)\), obtainable by integrating \(\int_3^4 e^{-us}\,du\) first. For \(r\ge0\), use
\(\sin(rs)/(rs)=\int_0^1\cos(rvs)\,dv\). Differentiating the convergent cosine difference with respect to \(rv\) and integrating back from zero gives
\[
 \int_0^\infty\frac{e^{-3s}}s
       \left[1-\frac{\sin(rs)}{rs}\right]ds
 =\frac12\int_0^1\log(1+r^2v^2/9)\,dv
 =\frac12\log(1+r^2/9)-1+\frac3r\arctan(r/3).
 \tag{RV28}
\]
This proves RV25. At \(p=0\), RV16 is \(a_\mu\); combine its limit with RV9 and RV12 to obtain RV26. All limiting operations have retained the prescribed order. \(\square\)

Two useful global bounds follow from the same proof:
\[
 \log(4/3)-r^2/54\le\mathcal H(r)\le\log(4/3),\qquad
 |\mathcal M_\mu(\mu p)|\le C(1+|p|^2).
 \tag{RV29}
\]
For the first, use \(0\le\log(1+x)\le x\) in the first expression of RV28. For the second, RV17 gives \(a_\mu\le C\), while
\[
 |\mathcal M_\mu(\mu p)-a_\mu|
 \le\frac{\mu^2|p|^2}{2}\sum_{z\ne0}w_\mu(z)|z|^2
 \le C|p|^2.
\]
The final shell sum is bounded by \(C\mu^{-2}\). This estimate holds for every \(p\), not only on a compact set, and will justify a growing-source contraction.

## 6. The original positive Gaussian profile

For every real \(R\ge1\), set \(\mu=R^{-1}\) and retain exactly the positive weights
\[
 b_R(x)=e^{-|x|^2/(2R^2)}.
 \tag{RV30}
\]
On \(T_L\), use their periodization \(b_{R,L}(\bar x)=\sum_{n\in\mathbb Z^3}b_R(x+Ln)\). Define on its actual local variance-matching branch
\[
 V_{R,L}(t)=\operatorname{Var}_t\left(\sum_{\bar x\in T_L}
                                  b_{R,L}(\bar x)\phi_{\bar x}\right).
\]
This source is finite and positive at each finite torus. At fixed \(R\), its thermodynamic zero-time coefficients exist by RV14–RV17 and are
\[
 V_R=\int\frac{|\widehat b_R(k)|^2}{\beta(\mu^2+q(k))}
                       \frac{dk}{(2\pi)^3},\qquad
 V_R''=\int\frac{|\widehat b_R(k)|^2\mathcal M_\mu(k)}
                         {\beta^2(\mu^2+q(k))^2}
                       \frac{dk}{(2\pi)^3}.
 \tag{RV31}
\]
The notation \(V_R''\) means \(\lim_{L\to\infty}V_{R,L}''(0)\), not differentiation of an asserted positive-time infinite-volume function. Also \(V_{R,L}'(0)=0\) exactly.

Put
\[
 I_1=\int_{\mathbb R^3}\frac{e^{-|p|^2}}{1+|p|^2}\,dp,\qquad
 I_2=\int_{\mathbb R^3}\frac{e^{-|p|^2}}{(1+|p|^2)^2}\,dp.
\]
Both are strictly positive and finite.

**Theorem 2.** Along all real \(R\to\infty\),
\[
 \boxed{\quad
 \lim_{R\to\infty} R^{-2}\lim_{L\to\infty}
       \frac{V_{R,L}''(0)}{V_{R,L}(0)}
 =c_{\rm G}
 =\frac1{12\pi^2(\beta g)^4}
   \frac{\displaystyle\int_{\mathbb R^3}
       \frac{e^{-|p|^2}\mathcal H(|p|)}{(1+|p|^2)^2}\,dp}{I_1}
 >0.
 \quad}
 \tag{RV32}
\]
In particular its constant obeys the explicit positive bounds
\[
 \frac{[\log(4/3)-1/36]I_2}
        {12\pi^2(\beta g)^4I_1}
 \le c_{\rm G}\le
 \frac{\log(4/3)I_2}{12\pi^2(\beta g)^4I_1}.
 \tag{RV33}
\]

**Proof.** Poisson summation for a Gaussian gives
\[
 \widehat b_R(k)=(2\pi)^{3/2}R^3
       \sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2}.
\]
On the Brillouin cube and for \(R\ge1\), this is bounded by
\(CR^3e^{-cR^2|k|^2}\). After \(k=p/R\), it converges, divided by \(R^3\), to \((2\pi)^{3/2}e^{-|p|^2/2}\). The bounds
\(R^2q(p/R)\asymp|p|^2\) on the rescaled cube and RV29 supply Gaussian integrable majorants for both integrals in RV31. Therefore RV25 and dominated convergence give
\[
 R^{-5}V_R\longrightarrow\beta^{-1}I_1,\qquad
 R^{-7}V_R''\longrightarrow
       \beta^{-2}\Gamma
       \int_{\mathbb R^3}
         \frac{e^{-|p|^2}\mathcal H(|p|)}{(1+|p|^2)^2}\,dp.
 \tag{RV34}
\]
The Fourier measure factor \((2\pi)^{-3}\) is canceled by the square of the Gaussian Fourier constant. There is no hidden lattice-volume or source-normalization factor.

For the sign, integration of the divergence of
\(p\,e^{-|p|^2}(1+|p|^2)^{-2}\) gives
\[
 2\int\frac{|p|^2e^{-|p|^2}}{(1+|p|^2)^2}\,dp
 =3I_2-4\int\frac{|p|^2e^{-|p|^2}}{(1+|p|^2)^3}\,dp
 \le3I_2.
\]
Use the lower RV29 bound in the numerator of RV32 to obtain
\([\log(4/3)-1/36]I_2\). This is strictly positive: for example \(\log(4/3)\ge1/4>1/36\) by integrating \(1/u\) on \([1,4/3]\). The upper RV29 bound gives the other side of RV33. Dividing the two limits in RV34 proves the theorem. No quadrature or numerical estimate of \(\beta_c\) is used. \(\square\)

Multiplying the source by any deterministic amplitude depending on \(R\), but not on the interpolation parameter \(t\), leaves the relative derivative RV32 unchanged. In particular a fixed pure-power prefactor cannot cancel this coefficient. This observation is about this auxiliary derivative; it supplies neither a physical spin normalization nor an anomalous dimension.

## 7. What is established and what remains unpaid

The exact variance-matching jets have been fully allowed in RV6, RV15 and RV16. The positive susceptibility response RV9 and the \(R^2\) positive Gaussian-source response RV32 therefore survive a tuning stronger than the bounded-jet class considered in the inherited cubic obstruction. The complete subtracted multiplier is computed, including its coefficient and its dependence on momentum. It is positive at sufficiently small momentum and eventually negative at large rescaled momentum; no positive-semidefinite claim is made for the full matched covariance derivative.

All local continuous variances are fixed on each actual finite matching branch. That does not fix the susceptibility or the positive macroscopic source. At the level of second derivatives, local variance matching and critical long-wave tuning are distinct conditions. At \(\beta=\beta_c\), the finite radial hard endpoint still has the original nearest-neighbor Ising coupling value, but this does not join the Gaussian-start derivative to a proved original critical fourth-amplitude estimate.

The order of limits is finite differentiation, then \(L\to\infty\) at a fixed strictly positive auxiliary mass, then that mass to zero, with \(R=\mu^{-1}\) for RV32. No positive-\(t\) thermodynamic matching law is constructed. The exact finite matching interval can shrink, and its Taylor remainder is not uniform. Thus the curvature divergence rules out a uniform relative \(C^2\) bound for these coefficient limits, but does not prove a divergence at a fixed positive \(t\), or justify selecting \(t\asymp R^{-1}\) in a finite Taylor expansion.

The matched subtraction is essential. Dropping it leaves a different divergent object; replacing it with an unweighted row sum would remove the zero-mode coefficient and change the source contraction. Fixing the entire covariance through local second jets is already ruled out by the credited RC off-diagonal formula. This note does not repeat that stronger impossible requirement; it assesses the valid finite matching branch that RC actually constructs.

The original target still requires the specified critical free Gibbs state, a single fixed exponent and constant, the full all-real-mesh field and all Schwartz mixed moments, non-Gaussianity, complete OS including clustering, and admissible Möbius covariance. None follows from these auxiliary curvature identities. The useful new obligation is a control of the long-wave response and its parameter remainder under a suitable critical adjustment; local variance matching alone does not pay that obligation.

## 8. Sources, provenance, and verification boundary

The complete root AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were read; AGENTS2 was not read. All other units and preexisting mathematical files remain read-only.

The full frozen RC manuscript and its full independent review were read at commit 96ba7624f113684ccb593facf70e3261f019304d. RC1–RC17 supply RV2–RV5, the local IFT construction, and its finite endpoint extension. The supplied derivations of the logarithmic Gaussian score, its distinct-site marked contractions, coincident-site cancellation, and invertible covariance-square matching map were checked for these uses. The new proof retains their original authorship. The RC main has SHA256 510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40, Git blob 37ff7629ee6bbc59519d5ad415e3f85471929c98; its complete review has SHA256 5cd8bb571aff6572db978362d289c875852e0307cbee0e2b32712419f2e17ccc, Git blob dd4cf469f6120cab4dd5ab89e02a8353851fbee3. Exact archived strings reproduce those blob identities.

The full peer radial endpoint proof and review were read for the interpretation of local return and its source-volume costs. They are not theorem premises here. Only explicitly recorded portions of the peer batch summary were read. No unexamined primary theorem, critical exponent, precise Ising asymptotic, or continuum renormalization formula is adopted. The new massive Green estimates, limiting profile, and its source contraction are proved above from Fourier and semigroup integrals. There is no novelty assertion relative to the entire literature.

[The development record](../msg/batch15-root-development.md) preserves the independently formed target and the pre-review candidate. No numerical checker or parameter sweep was run for this branch. The analytic normalization, matched subtraction, ultraviolet cancellation, small-mass limit and positive source contraction are the concrete objects for a complete nonparticipant review.
