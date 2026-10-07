# Local energy bound for the line vector

Research date: 2026-10-08. The object throughout is the actual straight critical twist and its vector \(V\) defined in [vector-response.md](vector-response.md). This note obtains quantitative estimates from the local transfer structure, then separates them from the small-energy estimate supplied by [critical-modulus.md](critical-modulus.md).

## Result

Write

\[
\beta=\beta_c,\qquad s=\sinh(2\beta),\qquad
v=\frac{s}{q},\qquad
K_4=e^{32\beta}\coth^4\beta,\qquad
\delta=\frac14\operatorname{sech}^2(6\beta).
\tag{1}
\]

For either vector component, let \(C(n)=\mu_\eta(V_i(0)V_i(n))\) and \(\rho\) be its positive longitudinal spectral measure. The following bounds hold for the actual infinite signed state:

\[
\boxed{C(0)=\frac{v^2}{2},\qquad
\int_{[0,1]}\lambda^{-1}\,d\rho(\lambda)\le K_4C(0).}
\tag{2}
\]

The value of the integrand at zero is \(+\infty\), so (2) proves \(\rho(\{0\})=0\). In particular,

\[
\boxed{\frac{C(0)}{K_4}\le C(1)\le(1-\delta)C(0),\qquad
C(n)\ge C(0)K_4^{-n}\quad(n\ge0).}
\tag{3}
\]

At least half the spectral mass lies in \((1/(2K_4),1)\). These constants are independent of transverse width. They are deliberately nonoptimal.

This settles the previously open local question of whether the nonzero total measure could be concentrated entirely at \(\lambda=0\). It cannot: every longitudinal separation has a strictly positive correlation. This is control of large transfer energy and local randomness, not a lower bound on arbitrarily small energy. It is compatible with a mass gap or with any of several power laws.

The later [spatial-folding theorem](replica-localization.md) now supplies \(C(n)=O(n^{-2})\), finite susceptibility, and inverse-gap moments of order below two for the actual vector. The comparisons and calibration below describe why the local transfer bounds and the earlier inverse-distance estimate alone did not give that conclusion. The remaining inverse-gap endpoint is now order two, not the first moment.

For small energy, the separate critical comparison proves \(C(n)\le4K_{\rm IR}v^2/n\) and finite fractional inverse-gap moments for every exponent below one. Neither that result nor (2) proves

\[
\int(1-\lambda)^{-1}\,d\rho(\lambda)=\sum_{n\ge0}C(n)<\infty.
\tag{4}
\]

A concrete local Ising calibration below shows why even the combined \(O(n^{-1})\), symmetry, local randomness, and transfer structure can leave this endpoint divergent.

## Exact contact sum rule

Label the four primal spins around the frustrated plaquette by \(\sigma_a,\sigma_b,\sigma_c,\sigma_d\), and put \(P_4=\sigma_a\sigma_b\sigma_c\sigma_d\). The explicit vector formula in the geometry note gives

\[
V_x^2=\frac{v^2}{2}(1+P_4),\qquad
V_y^2=\frac{v^2}{2}(1-P_4).
\tag{5}
\]

Consequently,

\[
V_x^2+V_y^2=v^2,\qquad V_xV_y=0
\tag{6}
\]

pointwise. The vector takes only the values

\[
(v,0),\quad(-v,0),\quad(0,v),\quad(0,-v).
\tag{7}
\]

The proved transverse gauge-compensated square symmetry acts transitively on these four values. Each therefore has probability \(1/4\). In particular,

\[
\mu_\eta(V_i)=0,\qquad
\mu_\eta(V_i^2)=v^2/2,\qquad
\mu_\eta(|V_i|)=v/2,\qquad
\mu_\eta(P_4)=0.
\tag{8}
\]

This proves the exact variance in (2); a rare-configuration finite-energy estimate is unnecessary for this observable.

There is also a simple normalization constraint. Let \(X_d=\eta_{e_d}\sigma_{\partial e_d}\) for the four sides. Their product is \(-1\), so \(\sum_dX_d\) is either \(2\) or \(-2\). Symmetry makes their expectations equal to a common \(a\), hence \(|a|\le1/2\). Since \(q=\cosh(2\beta)-s a\),

\[
\cosh(2\beta)-\frac{s}{2}\le q
\le\cosh(2\beta)+\frac{s}{2}.
\tag{9}
\]

This uses only the frustrated plaquette and the exact transverse symmetry. The stronger \(q<1\) control from the segment-shift construction is discussed below.

## Inverse transfer estimate

The estimate is useful beyond this vector. On a finite transverse set \(W\), retain the transfer notation

\[
T=D^{1/2}BD^{1/2},\qquad T\psi=\Lambda\psi,\qquad
\|\psi\|_2=1,\qquad P=T/\Lambda
\tag{10}
\]

from [line-spectral.md](line-spectral.md). The longitudinal coupling is \(\beta>0\), every transverse coupling has magnitude at most \(\beta\), and \(B\) is the tensor product of the two-spin longitudinal kernels.

Let \(F\) be a real diagonal multiplication operator depending on the spins in \(A\subset W\). Set \(m=|A|\), and let \(E_A\) be the number of transverse edges with at least one endpoint in \(A\). Define

\[
K_A=e^{2\beta(E_A+m)}\coth^m\beta.
\tag{11}
\]

**Local inverse estimate.** With \(\pi(s)=\psi(s)^2\),

\[
\left|\frac{(P^{-1}F\psi)(s)}{\psi(s)}\right|
\le K_A\|F\|_\infty,
\tag{12}
\]

and consequently

\[
0\le\langle F\psi,P^{-1}F\psi\rangle
\le K_A\|F\|_\infty\,\pi(|F|).
\tag{13}
\]

**Proof.** Since \(F\) commutes with the diagonal \(D\), the Perron equation yields the exact cancellation

\[
\begin{aligned}
P^{-1}F\psi
&=\Lambda D^{-1/2}B^{-1}FD^{-1/2}\psi\\
&=D^{-1/2}(B^{-1}FB)D^{1/2}\psi.
\end{aligned}
\tag{14}
\]

The operator \(L=B^{-1}FB\) acts only on \(A\). For the single-site matrix

\[
b=\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix},
\]

the maximum absolute row sums are \(\|b\|_\infty=2\cosh\beta\) and \(\|b^{-1}\|_\infty=(2\sinh\beta)^{-1}\). Tensor factorization therefore gives

\[
\|L\|_\infty\le\coth^m\beta\,\|F\|_\infty.
\tag{15}
\]

If configurations \(s,t\) differ only in \(A\), then

\[
\sqrt{D(t)/D(s)}\le e^{\beta E_A}.
\tag{16}
\]

The Perron equation written componentwise has a sum with positive summands. Since \(B(t,r)/B(s,r)\le e^{2\beta m}\) for every \(r\), it also implies

\[
\frac{\psi(t)}{\psi(s)}
\le e^{\beta E_A+2\beta m}.
\tag{17}
\]

Combining (14)–(17), and summing the absolute row of \(L\), proves (12). Multiplying it by \(|F(s)|\psi(s)^2\) and summing proves the upper bound in (13); positivity follows from \(P>0\). This proof uses positive transfer entries and bounded local couplings. It does not use a width-dependent minimum eigenvalue.

For a centered observable \(F-\pi(F)\), the same argument applies directly. Equivalently, since \(P^{-1}\psi=\psi\), centering subtracts exactly \(\pi(F)^2\) from the uncentered inverse quadratic form.

## Passage to the vector measure

The finite strip spectral measure of a centered local \(F\) satisfies

\[
\int\lambda^{-1}\,d\rho_{F,W}
=\langle (F-\pi(F))\psi,P^{-1}(F-\pi(F))\psi\rangle.
\tag{18}
\]

All constants in (11) depend only on the fixed local support. The full width limit and weak convergence of the spectral measures were proved in the spectral note. The local means and absolute first moments also converge. Applying weak convergence to the bounded continuous functions \(\min\{R,\lambda^{-1}\}\), defined to equal \(R\) at zero, and then letting \(R\to\infty\), gives

\[
\int\lambda^{-1}\,d\rho_F
\le K_A\|F-\mu_\eta(F)\|_\infty
\mu_\eta(|F-\mu_\eta(F)|).
\tag{19}
\]

There is no inverse-limit assumption here; bounded truncation followed by monotone convergence is sufficient.

For \(F=V_i\), the support consists of the four plaquette spins. It has \(m=4\) and at most \(E_A=12\) transverse incident edges, giving \(K_A\le K_4\). The exact values in (8) turn the right side of (19) into \(K_4v^2/2=K_4C(0)\), proving (2).

One can also see the finite-width control without assuming transverse symmetry of the approximant. Pointwise, \(|V_i|=V_i^2/v\). Formula (13) bounds the uncentered inverse moment by \(K_4\pi(V_i^2)\); after centering, the bound is

\[
K_4\operatorname{Var}_{\pi}(V_i)
+(K_4-1)\pi(V_i)^2.
\tag{20}
\]

The second term tends to zero. The normalization \(q\) in \(V_i\) is held fixed at its infinite-state value throughout this construction.

Cauchy–Schwarz in the measure \(\rho\) gives

\[
C(0)^2\le
\left(\int\lambda\,d\rho\right)
\left(\int\lambda^{-1}\,d\rho\right),
\tag{21}
\]

so \(C(1)\ge C(0)/K_4\). Jensen's inequality in the probability measure \(\rho/C(0)\) then gives \(C(n)\ge C(0)K_4^{-n}\). Finally,

\[
\rho([0,\varepsilon])\le\varepsilon K_4C(0)
\tag{22}
\]

puts at least half the mass above \(1/(2K_4)\). The already proved absence of an atom at \(1\) allows the upper endpoint of that interval to be excluded.

## Local Dirichlet form

Local conditional randomness gives a complementary upper bound on \(C(1)\). Choose one plaquette corner spin \(\tau\) in slice \(1\), and condition on every other spin. The observable \(V_i(1)\) is affine in \(\tau\), with coefficient of absolute value \(v/2\), while \(V_i(0)\) is measurable in the conditioning. The local field of \(\tau\) has absolute value at most \(6\beta\), irrespective of signs. Thus

\[
\operatorname{Var}(\tau\mid\text{all other spins})
\ge\operatorname{sech}^2(6\beta),
\]

\[
\mu_\eta\!\left((V_i(1)-V_i(0))^2
\mid\text{all other spins}\right)
\ge\frac{v^2}{4}\operatorname{sech}^2(6\beta).
\tag{23}
\]

Stationarity and (8) imply

\[
\boxed{\int(1-\lambda)\,d\rho
=C(0)-C(1)
\ge\frac{v^2}{8}\operatorname{sech}^2(6\beta)
=\delta C(0).}
\tag{24}
\]

This proves the remaining bound in (3). It is a positive lower bound for the local Dirichlet form. It is not a Poincaré inequality for the entire transfer space and does not bound the spectrum away from \(1\).

The elementary commutator identity has the same limitation. With \(H=I-P\) and \(H\psi=0\),

\[
\frac12\langle\psi,[F,[H,F]]\psi\rangle
=\langle F\psi,HF\psi\rangle
=\int(1-\lambda)\,d\rho_F.
\tag{25}
\]

It measures a positive power of the energy gap, which suppresses the small-energy part. A bound on (25) alone is not a bound on the inverse-gap integral (4).

## Single-flip consequence

The [segment-shift result](line-shift.md) supplies the separate actual-model inequality

\[
H_2:=\mu_\eta(Q_d(0)Q_d(1))\le1.
\tag{26}
\]

The measure representing \(H_N\) is a segment-transfer measure, not the vector measure \(\rho\). Only the displayed inequality is needed here.

For \(Q_d=\cosh(2\beta)-sX_d\), use \(a=\mu_\eta(X_d)\) from (9). The centered two-valued observable has

\[
\operatorname{Var}(Q_d)=s^2(1-a^2),\quad
\|Q_d-q\|_\infty=s(1+|a|),\quad
\mu_\eta(|Q_d-q|)=s(1-a^2).
\tag{27}
\]

Its two-site support has \(m=2\), \(E_A\le7\), so put \(K_2=e^{18\beta}\coth^2\beta\). Combining (19), (21), and \(|a|\le1/2\) gives the actual local lower bound

\[
\operatorname{Cov}(Q_d(0),Q_d(1))
\ge\frac{s^2(1-|a|)}{K_2}
\ge\frac{s^2}{2K_2}.
\tag{28}
\]

Since \(H_2=q^2+\operatorname{Cov}(Q_d(0),Q_d(1))\), (26) proves

\[
\boxed{q\le\sqrt{1-\frac{s^2}{2K_2}}<1.}
\tag{29}
\]

This provides an independent local-noise route from the segment bound to strict suppression of a single bulge. The segment note obtains its own stronger strict estimate directly from a finite-support singular-value calculation. Neither argument identifies the vector spectrum with the segment spectrum or transfers the latter's low-energy support to \(\rho\).

## Actual small-energy control

The critical comparison note supplies a different ingredient, Newman's covariance domination together with the homogeneous pointwise infrared estimate. In the current notation its result is

\[
0\le C(n)\le\frac{4K_{\rm IR}v^2}{n}
=\frac{8K_{\rm IR}C(0)}n,\qquad n\ge1.
\tag{30}
\]

It proves \(\rho([1-\varepsilon,1])\le32K_{\rm IR}v^2\varepsilon\) for \(0<\varepsilon\le1/2\), and finite \(\int(1-\lambda)^{-\alpha}\,d\rho\) for every \(0<\alpha<1\). Its finite-free extension and fixed-width end removal give width-independent versions as well. Thus a genuine power upper bound and fractional inverse-gap control are now available for the actual model; they do not come from (12) or reflection positivity alone.

Equations (2), (24), and (30) control distinct parts of the same measure. Together they give quantitative nondegeneracy, a nonzero microscopic Dirichlet form, and an upper small-energy tail. They still permit logarithmic divergence in (4), and they do not prove the displacement-scale \(n^{-4}\) behavior.

## Endpoint calibration with a local Ising vector

The following auxiliary construction tests the remaining inference, not the original cubic model. Take five independent critical square-lattice Ising fields \(\sigma,\tau,\eta_1,\eta_2,\eta_3\), all at \(K=\tfrac12\log(1+\sqrt2)\), and define at each site

\[
U=(\eta_1\eta_2\eta_3)
\left(\frac{\sigma+\tau}{2},\frac{\sigma-\tau}{2}\right).
\tag{31}
\]

This bounded local vector has exactly the four unit-axis values, each with probability \(1/4\), and is even under simultaneous reversal of every microscopic field. Reversals and interchange of the first two copies generate the standard internal \(D_4\) vector action. Positive longitudinal transfer follows from the same tensor-product construction, now for five planar Ising strips.

Write \(G(n)\) for the critical planar spin correlation along a lattice row. [Chelkak–Izyurov–Mahfouf, Theorem 1.1 and equation (1.4)](https://arxiv.org/pdf/2104.12858) give \(G(n)\sim a n^{-1/4}\), \(a>0\), by rescaling the fixed square lattice; their §2.3 specifies the critical free thermodynamic limit. Independence and the zero one-point means give the explicit vector correlation

\[
\mathbb E[U_i(0)U_j(n)]
=\frac{\delta_{ij}}2G(n)^4
\sim\frac{\delta_{ij}a^4}{2n}.
\tag{32}
\]

Local randomness is uniform. Each microscopic spin value, conditional on the others, has probability at least \(p=(1+e^{8K})^{-1}\). Exactly eight of the 32 local five-spin assignments produce each axis value in (31), so each vector value has conditional probability at least \(8p^5\) given all other microscopic spins.

The scalar spectral measure of (32) has total mass \(1/2\), no atom at \(1\), and an \(O(\varepsilon)\) endpoint bound. Nevertheless Tonelli's theorem and (32) give

\[
\int(1-\lambda)^{-1}\,d\rho_U(\lambda)
=\frac12\sum_{n\ge0}G(n)^4=\infty,
\qquad
\sum_{n=0}^N C_U(n)\sim\frac{a^4}{2}\log N.
\tag{33}
\]

Each finite-width strip has a finite inverse-gap integral, but these integrals cannot be bounded uniformly in width: such a bound would pass to every finite partial sum of the limiting correlations and contradict (33).

This is a local bounded-coupling Ising example with positive transfer, clustering, global spin-flip evenness, the same four-axis vector algebra, an internal \(D_4\) symmetry, and the same \(O(n^{-1})\) upper rate, yet a divergent first inverse-gap moment. It rules out deducing summability from those properties alone. It uses auxiliary planar copies, a different coupling, and an internal symmetry rather than the actual geometric twist action. It does not disprove summability or faster decay for the cubic twist vector.

## Dependency and review

The vector and spectral notes were read from the committed batch 1067d59; concurrent work later advanced the repository to 713d2ff2239603eeda2f7e7d6db992c04ad1352b. The critical-modulus and line-shift notes are explicit same-batch dependencies, read before adopting their displayed conclusions. No neighboring unit theorem is used.

The local inverse identity, constants, centering, width passage, exact contact sum, and single-flip consequence were independently checked by the inverse_transfer_audit agent. Its subsequent reading of the written proof through the Dirichlet section confirmed the constants, bounded truncation at zero, fixed normalization, and all stated spectral consequences. A separate low_energy_obstruction agent developed and checked the auxiliary planar construction and its source interface; the cited primary theorem was also opened directly by the author. The local Dirichlet calculation has its own short audit. Existing spectral and thermodynamic proofs were not rerun.

The new estimates concern a particular lattice observable. No continuum operator matching, conformal Ward identity, strict bulk fourth-cumulant lower bound, or completion of the original Ising scaling-limit problem is asserted.
