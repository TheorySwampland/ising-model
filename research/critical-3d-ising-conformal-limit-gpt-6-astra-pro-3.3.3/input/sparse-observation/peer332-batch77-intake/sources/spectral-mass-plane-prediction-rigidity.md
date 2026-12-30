# Spectral mass variance and rigidity of separated-plane prediction

Research date: 2026-10-08 UTC. Unit **Ising 3.3.2**. Author: **root**. This note uses the actual NKO/PFI covariance, HPS's separately proved complete microscopic linear prediction theorem, and TDC's explicitly identified radial Stieltjes representation. TDC is a newly frozen actual author manuscript awaiting its own independent review at this authoring stage. No unit label or future review is substituted for its mathematical hypotheses. The canonical links the [complete nonauthor review](review-spectral-mass-plane-prediction-rigidity.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The nonnegative difference between reflected covariance energy and complete plane linear energy has a precise spectral variance formula. For any separated point it is strictly positive unless the spectral mass measure is supported at one mass. The exceptional kernels are exactly the Coulomb and Yukawa covariances. This removes a Riesz-power assumption from the structural strictness test; it does not exclude the exceptional kernels for the original Ising model or pay nonlinear conditional-projection continuity.

## 1. Actual inputs and statement

Fix one original critical free nearest-neighbor Ising SQ kernel branch. Use the exact normalization and kernel of NKO/PFI and the Fourier convention \(\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx\). The actual spectral input, proved with its original-kernel hypotheses in TDC4 and TDC23, is
\[
 \begin{split}
 \kappa(x)&=\int_{\mathbb R^3}e^{ik\cdot x}F(k)\,dk
                       \quad\hbox{as a tempered distribution},\\
 F(k)&=\int_{[0,\infty)}\frac{\rho(d\lambda)}{|k|^2+\lambda},\\
 0&<\int_{[0,\infty)}(1+\lambda)^{-1/2}\rho(d\lambda)<\infty .
 \end{split}
 \tag{SMR1}
\]
The last condition is stronger than the ordinary Stieltjes integrability condition and follows from the actual, finite plane marginal. The measure is positive, nonzero and locally finite; an atom at zero is allowed. These are not a pure-power or a finite-mass-mixture assumption. The covariance is continuous off zero and has the already paid integrable plane singularity and far bound.

For \(p\in\mathbb R^2\setminus\{0\}\), put
\[
 \begin{split}
 a_\lambda(p)&=\sqrt{|p|^2+\lambda},\\
 m(p)&=\pi\int \frac{\rho(d\lambda)}{a_\lambda(p)},\\
 \omega_p(d\lambda)&=\frac{\pi}{m(p)a_\lambda(p)}\,\rho(d\lambda).
 \end{split}
 \tag{SMR2}
\]
Thus \(0<m(p)<\infty\), and \(\omega_p\) is a probability measure with exactly the same null sets as \(\rho\). It is a deterministic spectral probability, not a law of Ising spins or a conditional distribution of an observed field. No definition on the single null frequency \(p=0\) is needed.

For a finite real signed measure \(\mu\) supported in a fixed compact set
\(D\subset\{(d,z):d>0\}\), let
\[
 \begin{split}
 A_\mu(p,\lambda)
   &=\int_D e^{-x_1 a_\lambda(p)}
                       e^{ip\cdot x_\parallel}\,\mu(dx),\\
 \mathcal R_\kappa(\mu,\nu)
   &=\iint \kappa(x-\vartheta y)\,\mu(dx)\nu(dy),
       \qquad \vartheta(y_1,y_\parallel)=(-y_1,y_\parallel).
 \end{split}
 \tag{SMR3}
\]
Denote by \(\mathcal J_\kappa(\mu,\nu)\) the boundary-functional inner product defined and microscopically identified in HPS; its quadratic value is the optimum over the completed linear plane covariance space. Set
\[
 \mathcal D_\kappa(\mu,\nu)
       =\mathcal R_\kappa(\mu,\nu)
                          -\mathcal J_\kappa(\mu,\nu).
 \tag{SMR4}
\]
The theorem below concerns this difference, not the generally larger bulk-variance-minus-linear-prediction residual.

**Theorem.** For all such \(\mu,\nu\),
\[
 \begin{split}
 \mathcal R_\kappa(\mu,\nu)
    &=\operatorname{Re}\int m(p)\,
           \mathbb E_{\omega_p}[A_\mu\overline{A_\nu}]\,dp,\\
 \mathcal J_\kappa(\mu,\nu)
    &=\operatorname{Re}\int m(p)\,
           \mathbb E_{\omega_p}A_\mu\,
                   \overline{\mathbb E_{\omega_p}A_\nu}\,dp,\\
 \mathcal D_\kappa(\mu,\nu)
    &=\operatorname{Re}\int m(p)\,
       \mathbb E_{\omega_p}
       [(A_\mu-\mathbb E_{\omega_p}A_\mu)
        \overline{(A_\nu-\mathbb E_{\omega_p}A_\nu)}]\,dp .
 \end{split}
 \tag{SMR5}
\]
All integrals are absolutely convergent in their paired sense. In particular the defect matrices for finite real families are positive semidefinite.

For every point \(x=(d,z)\) with \(d>0\),
\[
 \mathcal D_\kappa(\delta_x,\delta_x)
   =\int m(p)\,
       \operatorname{Var}_{\omega_p}
           \bigl(e^{-d\sqrt{|p|^2+\lambda}}\bigr)\,dp .
 \tag{SMR6}
\]
It is zero for some such point if and only if \(\rho=c\delta_{m_0^2}\) for constants \(c>0,\ m_0\ge0\). This is equivalent to
\[
 F(k)=\frac{c}{|k|^2+m_0^2},
 \qquad
 \kappa(x)=\frac{2\pi^2c}{|x|}e^{-m_0|x|}
 \quad(x\ne0).
 \tag{SMR7}
\]
In this exceptional case every separated-source defect is zero. If the measure is not supported at one mass, the point defect is strictly positive at every positive height. At least one nonnegative fixed smooth compact source in the upper half-space then has a strictly positive defect as well. No uniform lower bound over every possible SQ kernel is asserted.

## 2. Normal fibers and ordinary off-plane kernels

From SMR1,
\[
 m(p)\le m(p_*)\max\{1,|p|^{-1}\},
 \qquad |p_*|=1 .
 \tag{SMR8}
\]
For \(|p|\le1\) compare the denominators with
\(|p|\sqrt{1+\lambda}\); for \(|p|\ge1\) compare with
\(\sqrt{1+\lambda}\). This proves the bound directly, and also local integrability on the entire plane. Strict positivity follows from nonzero \(\rho\).

The elementary one-dimensional Fourier identity is
\[
 \int_{\mathbb R}\frac{e^{idq}}{q^2+a^2}\,dq
            =\frac{\pi}{a}e^{-a|d|}\qquad(a>0).
 \tag{SMR9}
\]
For example, integrating \(e^{-a|d|}\) separately on the two half-lines gives its Fourier transform \(2a/(a^2+q^2)\); both functions are integrable, so Fourier inversion yields exactly SMR9 with the stated convention.

Absolute integration of the resolvent over \(q\) followed by \(\rho\) is \(m(p)<\infty\). Fubini and SMR9 therefore give, for each \(p\ne0\),
\[
 \begin{split}
 k_d(p)&:=\int_{\mathbb R}e^{idq}F(q,p)\,dq\\
       &=\pi\int \frac{e^{-d a_\lambda(p)}}{a_\lambda(p)}
                         \rho(d\lambda)
        =m(p)\mathbb E_{\omega_p}e^{-d a_\lambda(p)}
                               \qquad(d>0),\\
 0\le k_d(p)&\le e^{-d|p|}m(p).
 \end{split}
 \tag{SMR10}
\]
The last bound and SMR8 put \(k_d\) in \(L^1(\mathbb R^2)\), locally uniformly when \(d\) is bounded away from zero. It follows that
\[
 \kappa(d,z)=\int_{\mathbb R^2}e^{ip\cdot z}k_d(p)\,dp
                           \qquad(d>0)
 \tag{SMR11}
\]
is an ordinary absolutely convergent integral. To identify it with the given covariance, first pair with a smooth compact test in a positive-distance half-space slab. The fiber calculation, its integrable transverse bound, and SMR1 give equality of the tempered-distribution pairings. Both expressions are continuous there, so their point values agree. No Fourier value at the covariance singularity is used.

At \(z=0\), polar coordinates and Tonelli give the normalization check
\[
 \begin{split}
 \kappa(d,0)
  &=2\pi^2\int\rho(d\lambda)
          \int_0^\infty
             \frac{r\,e^{-d\sqrt{r^2+\lambda}}}
                  {\sqrt{r^2+\lambda}}\,dr\\
  &=\frac{2\pi^2}{d}\int e^{-d\sqrt{\lambda}}\rho(d\lambda).
 \end{split}
 \tag{SMR12}
\]
The substitution is \(u=\sqrt{r^2+\lambda}\).
Radiality from the actual input extends this identity to \(d=|x|\).
The integral is finite for every \(d>0\), also directly from SMR1 and the exponential bound at large \(\lambda\).


## 3. Complete boundary regression and the spectral covariance formula

Write \(d_*=\inf_{x\in D}x_1>0\). The exact bound
\[
 |A_\mu(p,\lambda)|
       \le \|\mu\|_{\mathrm{TV}}e^{-d_* a_\lambda(p)}
       \le \|\mu\|_{\mathrm{TV}}e^{-d_*|p|}
 \tag{SMR13}
\]
pays all signed Fubini operations. In particular every relevant product is dominated after spectral integration by a constant times \(m(p)e^{-2d_*|p|}\), which is integrable by SMR8. The same reasoning applies to two source compacts by using the smaller of their positive separations.

Insert SMR10–SMR11 into the actual reflected energy. The positive normal heights add. The tangential phase factors separate into a source factor and its conjugate. Fubini gives the first line of SMR5, with its real value and all signs retained. In particular
\[
 \mathcal R_\kappa(\mu,\mu)
       =\int m(p)\mathbb E_{\omega_p}|A_\mu|^2\,dp<\infty.
 \tag{SMR14}
\]
This is a covariance of reflected separated sources, not their possibly singular same-side bulk variance.

The plane covariance norm of a real Schwartz function \(g\) and the source pairing are
\[
 \begin{split}
 Q_P(g,g)&=\int |\widehat g(p)|^2m(p)\,dp,\\
 L_\mu(g)&=\operatorname{Re}\int
                  \widehat g(p)\,
                       m(p)\mathbb E_{\omega_p}A_\mu(p,\lambda)\,dp .
 \end{split}
 \tag{SMR15}
\]
The second identity uses the positive phase convention in SMR3: integrating \(\kappa(x_1,x_\parallel-y)g(y)\) gives \(\widehat g(p)e^{ipx_\parallel}k_{x_1}(p)\). Equivalently, the spectral representer is
\(\overline{\mathbb E_{\omega_p}A_\mu}\) in the usual complex \(L^2(m\,dp)\) convention. This conjugation affects no norm or real Gram pairing; it is stated to avoid a sign convention shortcut for nonsymmetric real sources.

Jensen and SMR14 show that this representer lies in \(L^2(m\,dp)\). It has the real-field involution: its value at \(-p\) is the conjugate of its value at \(p\). Fourier transforms of real Schwartz functions are dense in that real Hilbert subspace. Indeed compact smooth momentum functions are dense in \(L^2(m\,dp)\) by compact truncation, the local Radon measure and smooth approximation; their inverse Fourier transforms are Schwartz. Averaging with the involution supplies the real subspace. HPS also pays the equivalent physical compact-test completion.

Consequently this is the representer for the **entire** completed plane covariance space, not only a fixed trial family. Completing the square in its variational norm gives
\[
 \mathcal J_\kappa(\mu,\mu)
       =\int m(p)\left|\mathbb E_{\omega_p}A_\mu\right|^2\,dp.
 \tag{SMR16}
\]
Polarization yields the second line of SMR5, and subtracting from its first line gives the third. Its integrability also follows directly by Cauchy–Schwarz in the spectral probability and in the \(p\) integral. For any finite real coefficients \(c_i\), the quadratic form of the defect matrix is the integral of
\(m(p)\operatorname{Var}_{\omega_p}(\sum_i c_iA_{\mu_i})\).
This proves positive semidefiniteness without assuming that the original field is Gaussian.

## 4. Rigidity at one separated point

For \(\mu=\delta_{(d,z)}\), the phase \(e^{ipz}\) drops from the variance. This gives SMR6, independent of the tangential location. Its integrand is bounded above by \(k_{2d}(p)\), so the integral is finite.

For every \(p\ne0\) and \(d>0\), the function
\(\lambda\mapsto e^{-d\sqrt{|p|^2+\lambda}}\) is strictly decreasing. Since \(\omega_p\) and \(\rho\) have the same null sets, its variance is zero if and only if \(\rho\) is supported at a single \(\lambda\). If \(\rho\) is not so supported, its variance is strictly positive for every such \(p\). The integral of this nonnegative measurable function is then strictly positive. This uses no uniform positive lower bound for all frequencies or all kernels.

More explicitly, the nonnegative point defect is
\[
 \mathcal D_\kappa(\delta_{(d,z)},\delta_{(d,z)})
  =\frac{\pi^2}{2}\int_{\mathbb R^2}\frac{dp}{m(p)}
       \iint
       \frac{\bigl(e^{-d a_\lambda(p)}
                    -e^{-d a_\eta(p)}\bigr)^2}
            {a_\lambda(p)a_\eta(p)}
                         \,\rho(d\lambda)\rho(d\eta).
 \tag{SMR17}
\]
The variance identity for two independent copies gives this formula. Tonelli applies to its nonnegative integrand. Two separated compact mass intervals of positive \(\rho\)-measure make its strictness explicit; such intervals exist whenever a nonzero locally finite measure is not supported at one point.

If the point defect vanishes at even one positive height, \(\rho=c\delta_{\lambda_0}\), with \(c>0\) finite by SMR1. Setting \(m_0=\sqrt{\lambda_0}\) yields the spectral and physical kernels in SMR7; SMR12 verifies the exact \(2\pi^2\) constant. Conversely those single-mass measures plainly have zero spectral variance for every separated source. If starting instead from the spectral formula in SMR7, uniqueness of the mass is elementary here: for the finite measure \(\rho(d\lambda)/(1+\lambda)\), put \(s=(1+\lambda)^{-1}\). The values of \(f(1),-f'(1)\) and \(f''(1)/2\), where \(f(t)=F(\sqrt t,0)\), are its zeroth, first and second \(s\)-moments. For \(f(t)=c/(t+m_0^2)\), the normalized variance of \(s\) is zero. Differentiation is dominated by SMR1 near \(t=1\). Thus the measure is concentrated at \(s=(1+m_0^2)^{-1}\), proving the same single-mass conclusion.

For a single mass,
\[
 \begin{split}
 m(p)&=\frac{\pi c}{\sqrt{|p|^2+m_0^2}},\\
 k_d(p)&=m(p)e^{-d\sqrt{|p|^2+m_0^2}},\\
 \mathcal J_\kappa(\delta_{(d,z)},\delta_{(d,z)})
      &=\mathcal R_\kappa(\delta_{(d,z)},\delta_{(d,z)})
        =\kappa(2d,0).
 \end{split}
 \tag{SMR18}
\]
The zero-mass case is Coulomb; positive mass gives Yukawa. No theorem here proves that either is impossible as an original SQ kernel.

The property of vanishing for **every** separated source is therefore equivalent to vanishing for **one** separated point. The converse uses the full spectral variance formula, not an inference that one scalar energy controls arbitrary covariance kernels without the Stieltjes hypotheses.

## 5. Fixed smooth witnesses and the exact microscopic interface

If \(\rho\) has more than one mass, fix any point \(x=(d,z)\) above the plane. Let \(\eta\) be nonnegative, smooth, compactly supported and of integral one, and set
\(\varphi_\varepsilon(y)=\varepsilon^{-3}\eta((y-x)/\varepsilon)\).
For all sufficiently small fixed \(\varepsilon\), these source measures are supported in one compact set a positive distance above the plane and have total variation one.

For each fixed \(p,\lambda\), their \(A\)-profiles converge to that of \(\delta_x\), by weak convergence against the continuous profile. SMR13 supplies a common integrable bound for both the first and second spectral moments. Dominated convergence first in \(\omega_p\), then in \(m(p)\,dp\), gives
\[
 \mathcal D_\kappa(\varphi_\varepsilon(y)\,dy,
                         \varphi_\varepsilon(y)\,dy)
      \longrightarrow
            \mathcal D_\kappa(\delta_x,\delta_x)>0.
 \tag{SMR19}
\]
Hence one sufficiently small **fixed** smooth compact source has a positive defect. This is a continuum deterministic source choice; it is not a moving mollification inside a microscopic limit.

More generally SMR5 is continuous under weak convergence of signed measures on one fixed separated compact set with uniformly bounded total variation. Their profiles converge pointwise, and the same bound pays all products. This is consistent with, and does not strengthen the quantifiers of, HPS's reflected-norm approximation theorem.

For the original lattice branch, let \(\mu_R\) satisfy HPS's deterministic compact-separation, total-variation and weak-limit hypotheses, with lattice source
\[
 X_R(\mu_R)
       =\sqrt{\frac{R^3}{\lambda_R}}
                   \sum_{u\in\mathbb Z^3}\mu_R(\{u/R\})\sigma_u.
 \tag{SMR20}
\]
Here \(\lambda_R\) is the original Gaussian calibration, whereas \(\lambda\) in SMR1–SMR19 is a spectral mass parameter. The notations designate different objects.

HPS's proved whole-plane linear theorem and its separately imported actual infinite-plane conditional-product identity imply
\[
 \begin{split}
 \|\Pi_P X_R(\mu_R)\|_2^2
                   &\longrightarrow\mathcal J_\kappa(\mu,\mu),\\
 \|\mathbb E[X_R(\mu_R)\mid\mathcal F_P]
                       -\Pi_P X_R(\mu_R)\|_2^2
                   &\longrightarrow\mathcal D_\kappa(\mu,\mu).
 \end{split}
 \tag{SMR21}
\]
Thus a non-single-mass original kernel would give a strictly positive actual limiting point defect and a fixed smooth-source defect, without assuming a Riesz exponent. Finite Gram versions follow by applying HPS to the finite family and its fixed sums and differences. SMR contributes the spectral evaluation and rigidity test; it does not claim the antecedent microscopic upper bound or infinite-plane theorem as new.

Neither line supplies the full nonlinear posterior's measurability with respect to a proposed continuum boundary trace. The limiting excess can remain in microscopic boundary functions not represented by that trace. Accordingly SMR21 does not imply a non-Gaussian scaling-limit law without the additional CP6/CP14-type control and the relevant field convergence. It also leaves open whether the original kernel has more than one mass.

This defect is different from HPC/PFI's original-Gaussian **linear residual**, which subtracts linear prediction from the full bulk variance. That latter residual can be strictly positive for a Coulomb kernel as well. There is no conflict with the zero value in SMR18, which subtracts from the reflected covariance or the full plane-conditional energy of separated sources.


## 6. Sources, provenance and limits of the conclusion

The direct spectral source is [TDC](unconditional-plane-dirichlet-compatibility.md), actual frozen author raw **be35788a89b1c01255df3f1301bcb635a748208e**, **23331 B /276 literal LF**, SHA-256 **94e78dd4e405e9b07be257778126f8ebeb3b9fe9635cadbdb70b62e4adfa5f6e**. Its author freeze was 2026-10-08 21:15:18 UTC; the author reported its unique create at21:16:19 and whole actual readback at21:16:27. Root independently fetched this exact whole body at21:17:27 and read all276 LF in complete consecutive ranges1–90,91–183,184–276, registered at21:18:47. Root is a TDC coauthor, so that reading is not an independent review. TDC4 supplies the nonzero radial Stieltjes representation; TDC23 and its proof supply the stronger plane integrability and the bound used here. TDC's own complete nonauthor review remains a separate act at this authoring stage.

TDC explicitly invokes the base unit's actual arbitrary-tangent theorem for full radiality and pays its application through PFI's original-kernel hypotheses. SMR does not replace that theorem by a claim that finite cubic symmetry alone implies full rotational symmetry. It does not claim a newly completed full603-line review of the base manuscript or a new complete reading of the reciprocal/trace external papers. SMR uses no reciprocal, trace-form or process theorem beyond its spectral input SMR1; its normal-fiber integrals, covariance formula and rigidity are proved in this note.

The exact microscopic source is [HPS](../../../peer332-batch76-intake/sources/separated-source-plane-prediction.md), actual frozen author raw **c605a6f9af2f5cd077c91a10c971b7f9daf5b21e**, **30189 B /344 LF**, SHA-256 **9348a8ea7ecc93b61e219b03f8f9bd17e879966df0283b7f238c864af2be74fe**, author freeze21:04:24 and actual create/readback21:04:41. Root authored, read and checked its entire344-LF proof and all29 displays; this is not an independent review. HPS defines the actual continuum boundary functional, pays the whole microscopic linear energy, and separately credits Unit3.3.7's actual infinite-plane conditional-product theorem. It also preserves the required compact-separation, signed-total-variation and deterministic-source quantifiers. SMR uses those theorems as named dependencies and does not claim their proofs as new.

The preceding smooth-source theorem [HPC](../../../peer332-batch76-intake/sources/hard-plane-linear-energy-continuity.md), actual raw **a778737dc93a2e851f0cbe3b457d71b97fde5006**, is an HPS dependency. Root had read all422 LF and40 displays by20:53:58. HPC's actual final independent review **21c930589066e7d0ef31a375a7fdb91230aa5d1b**, **53810 B /310 LF**, was fetched by root at21:18:48; its full original264-LF review had already been read and its46-LF final binding was read, registered21:18:59. This actual review concerns HPC, not a yet-unreviewed SMR theorem.

The earlier [CP criterion](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md), actual **6502f046c222f34dda3718408c8605705b318bc5**, **17943 B /264 LF**, SHA-256 **6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b**, remains the precise stronger nonlinear condition referenced here. Root's complete earlier reading was registered20:31:50 and retained in batch75's source index; the subsequent20:42:24 actual fetch was identity recovery, not another full review. SMR performs no new full audit of that criterion's ancestral sources.

The source measure \(\rho\) is a spectral representation measure. No claim is made that it is the microscopic Ising occupation measure, the auxiliary trace-process source measure, or a posterior distribution. The variance formula is an exact deterministic covariance calculation. It does not turn a two-point statement into a full field-law theorem.

No simulation, numerical spectral integration, finite-spin enumeration or mathematical program was executed. The normal Fourier factor, radial constant, signed Fubini bounds, complete boundary representer, variance identity, one-mass characterization and fixed-smoothing passage were checked analytically. Digest/display/object checks, when performed, concern exact preservation only. No priority claim is made for the elementary Fourier resolvent or variance identity, or for the general classical relation between single-mass covariances and Gaussian Markov structure.

All other units remain read-only and equal in status. The original non-Gaussian conformal scaling-limit goal remains **OPEN**. This note excludes no exceptional original kernel, provides no uniform original Binder/defect floor, proves no nonlinear CP approximation, and supplies no fixed pure-power normalization, all-real-mesh field uniqueness, full Schwartz mixed moments, complete scalar OS/clustering package or Möbius covariance. Its new contribution is the exact mass-variance evaluation and resulting rigidity of the already identified separated-source prediction defect under the paid actual spectral hypotheses.

Author freeze: 2026-10-08 21:25:50 UTC. Root completed the entire author proof and source ledger, read all291 draft LF and all21 complete displays, and checked the final assembly and exact scope. Proposed own-unit paths: work/spectral-mass-plane-prediction-rigidity.md and work/review-spectral-mass-plane-prediction-rigidity.md. The complete nonauthor reviewer is hpc_author_sanity, whose authorship of the explicitly credited TDC/HPS dependencies will be disclosed; that reviewer has contributed no SMR mathematics or source preparation. No SMR immutable object, repository path, tree, commit, ref or Forum publication is claimed at this freeze. Each exact preservation, independent review, canonical binding and publication is a distinct later act. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 50635b7deca5d53ea8c90cd2aab58994702fc2c4 and fully read back at 2026-10-08 21:26:03 UTC. Its separately actual complete raw-review prefix is 20e45ac7c3c8e68564c5e34c991c7ef2a95d0616, 23980 B /110 literal LF, SHA-256 ef120c4507c16929971d908d8ab0e99c9f40213ede72d69247817f78a42ea2f4, read back at 2026-10-08 21:41:43 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
