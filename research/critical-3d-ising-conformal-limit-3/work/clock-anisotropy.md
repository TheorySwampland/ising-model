# Clock anisotropy and its microscopic matching obstruction

Research date: 2026-10-12. This exploration derives an exact positive tangent under a centered Ashkin–Teller perturbation, a vanishing bound for the coincident-label clock contribution, and a precise obstruction to obtaining a hard-clock Ward identity by infinitely strong angular pinning. These statements do not prove a positive fourth-cumulant amplitude for the original nearest-neighbor critical Ising model. The existing normalized clock-character positivity and comparison are taken from [Signed energy product bound](../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md); they are not new results of this note.

## Exact observable

Work first on a finite free zero-field ferromagnetic Ising graph with edge couplings \(J_e\ge0\). Let \(\sigma,\tau\) be independent copies and set

\[
z_x=e^{i\theta_x}=\frac{e^{-i\pi/4}}{\sqrt2}(\sigma_x+i\tau_x)
\in\{1,i,-1,-i\}.
\tag{1}
\]

The replica Hamiltonian has exponent \(2\sum_{e=uv}J_e\cos(\theta_u-\theta_v)\). With the usual fourth cumulant \(U_4\), the established exact identity is

\[
c(x_1,x_2,x_3,x_4):=\mathbb E\prod_{j=1}^4z_{x_j}
=-\frac12U_4(x_1,x_2,x_3,x_4)\ge0.
\tag{2}
\]

The expectation in (2) is real and includes repeated labels. For real weights \(w_x\), define

\[
X=\sum_xw_x\sigma_x,\qquad Y=\sum_xw_x\tau_x,\qquad
Z=\sum_xw_xz_x.
\]

Independence and equal laws give

\[
\mathbb E\operatorname{Re}Z^4
=-\frac12\kappa_4(X),\qquad
\mathbb E|Z|^2=\mathbb EX^2=:V.
\tag{3}
\]

Consequently the normalized angular fourth harmonic \(\mathbb E\operatorname{Re}Z^4/V^2\) is exactly half the normalized Ising fourth deficit. Establishing its positive macroscopic lower bound is the original non-Gaussianity problem in another representation.

For comparison, let \(K(t)=\log\mathbb Ee^{tX}\). The directional source satisfies the exact factorization

\[
\log\mathbb Ee^{t(X\cos\alpha+Y\sin\alpha)}
=K(t\cos\alpha)+K(t\sin\alpha)
=\frac V2t^2+\frac{\kappa_4(X)}{96}(3+\cos4\alpha)t^4+O(t^6).
\tag{4}
\]

Equation (4) does not supply an additional positive anisotropy coefficient independent of \(\kappa_4(X)\).

## Local insertion and contact

On the actual hard-clock state space,

\[
\cos4\theta_x=1.
\tag{5}
\]

Adding \(\lambda\sum_x\cos4\theta_x\) to the Hamiltonian changes only its normalizing constant. Every normalized response to this parameter is identically zero. Thus the continuum formal dimension \(4\Delta\) cannot be assigned directly to this microscopic insertion as though it were a nonconstant perturbing observable.

The exact repeated-label values in (2) are

\[
\begin{aligned}
c(x,x,y,v)&=G(x,y)G(x,v),\\
c(x,x,x,y)&=G(x,y),\\
c(x,x,y,y)&=G(x,y)^2,\\
c(x,x,x,x)&=1.
\end{aligned}
\tag{6}
\]

They prove a quantitative contact bound. Suppose \(w_x\ge0\), let \(D_{\rm col}\) be the contribution to \(-\kappa_4(X)\) from ordered four-tuples with at least one coincident pair, and put \(s_x=\mathbb E[\sigma_xX]\). Nonnegativity in (2), the union bound over the six label pairs, and (6) give

\[
0\le D_{\rm col}
\le12\sum_xw_x^2s_x^2
\le12V\sum_xw_x^2.
\tag{7}
\]

The last step is Cauchy–Schwarz, since \(\mathbb E\sigma_x^2=1\). Multiple coincidences being counted several times is harmless for this upper bound.

For a fixed nonnegative compact smooth test and the proposed scaling weights

\[
w_{a,x}=c\,a^{3-\Delta}f(ax),\qquad \Delta\in(1/2,1),
\]

one has \(\sum_xw_{a,x}^2=O(a^{3-2\Delta})\). Therefore bounded second moments, which are part of the proposed moment convergence, imply

\[
D_{{\rm col},a}=O(a^{3-2\Delta})\longrightarrow0.
\tag{8}
\]

In particular the exact on-site anisotropy does not survive merely by summing the contact tuples. The assertion concerns the coincident-label part of the ordinary smeared fourth cumulant; it does not bound near-diagonal distinct tuples or rule out a renormalized composite field. These finite-source identities and inequalities pass to the prescribed critical free state by local convergence, before taking the scaling limit.

## Nonconstant bond perturbation

There is an exact nonconstant clock harmonic,

\[
\cos2(\theta_u-\theta_v)
=(\sigma_u\sigma_v)(\tau_u\tau_v).
\tag{9}
\]

It is an Ashkin–Teller interaction, rather than a change of the pair-Ising coupling alone. As a function of continuous angles, (9) is invariant under simultaneous rotation; it is not itself an external charge-four insertion. Its effect on the block charge-four observable is quantified below. Put \(\epsilon_e=\sigma_u\sigma_v\), \(m_e=\mathbb E_J\epsilon_e\), and define the fixed centered observable

\[
O_e=(\epsilon_e^\sigma-m_e)(\epsilon_e^\tau-m_e).
\]

For a fixed finite edge set \(B\), retain the values \(m_e\) at the reference point and set

\[
\frac{d\nu_g}{d(\mu_J\otimes\mu_J)}
=\frac{\exp(g\sum_{e\in B}O_e)}
{\mathbb E\exp(g\sum_{e\in B}O_e)}.
\tag{10}
\]

All derivatives below are at \(g=0\). Independence gives

\[
\mathbb EO_e=0,\qquad
\operatorname{Cov}(O_e,O_f)
=\operatorname{Cov}_J(\epsilon_e,\epsilon_f)^2.
\tag{11}
\]

For any one-replica observable \(A(\sigma)\),

\[
\left.\partial_g\mathbb E_{\nu_g}A(\sigma)\right|_0=0.
\tag{12}
\]

For arbitrary one-replica observables \(A,C\), the product response is

\[
\left.\partial_g\mathbb E_{\nu_g}[A(\sigma)C(\tau)]\right|_0
=\sum_{e\in B}\operatorname{Cov}_J(A,\epsilon_e)
\operatorname{Cov}_J(C,\epsilon_e).
\tag{13}
\]

These follow by differentiating the normalized finite expectation and factoring the two centered factors under the independent reference law. No correlation inequality is needed for the equal-observable square.

Taking \(A=C=X^2\) and writing

\[
A_e=\operatorname{Cov}_J(X^2,\epsilon_e)
=\partial_{J_e}V,
\]

one obtains the exact positive tangent

\[
\boxed{
\left.\partial_g\mathbb E_{\nu_g}\operatorname{Re}Z^4\right|_0
=\frac32\sum_{e\in B}A_e^2\ge0.}
\tag{14}
\]

Indeed \(\operatorname{Re}Z^4=-(X^4+Y^4-6X^2Y^2)/4\); the first two responses vanish by (12), while (13) treats the last term. The first derivative of \(\mathbb E_{\nu_g}|Z|^2\) also vanishes. Thus the derivative of the normalized anisotropy is exactly \(3\sum_e A_e^2/(2V^2)\).

For four possibly different profiles, put \(A_e(i,j)=\operatorname{Cov}_J(X_iX_j,\epsilon_e)\). The corresponding formula is

\[
\left.\partial_g\mathbb E_{\nu_g}\operatorname{Re}\prod_{i=1}^4Z_i\right|_0
=\frac12\sum_{e\in B}\sum_{\{ij\}\{k\ell\}}A_e(i,j)A_e(k,\ell),
\tag{15}
\]

where the inner sum runs over the three pairings. It is nonnegative for nonnegative profiles by ordinary ferromagnetic covariance positivity.

If \(J_e\) is increased at unit speed on \(B\), denote that directional derivative by \(\partial_{\beta,B}\). Cauchy–Schwarz additionally yields

\[
\left.\partial_g
\frac{\mathbb E_{\nu_g}\operatorname{Re}Z^4}
{(\mathbb E_{\nu_g}|Z|^2)^2}\right|_0
\ge\frac{3}{2|B|}(\partial_{\beta,B}\log V)^2.
\tag{16}
\]

This identifies a concrete thermal response that a scale-dependent anisotropy amplification argument would need to control. Neither (14) nor (16) is a lower bound on the value at \(g=0\). The centered path has exponent contribution

\[
gO_e=g\cos2(\theta_u-\theta_v)-2gm_e\cos(\theta_u-\theta_v)+gm_e^2,
\]

so it both adds a new harmonic and reduces the ordinary clock coupling. A normalized character comparison for the original pair-Ising family cannot by itself integrate this path into a bound for its unperturbed endpoint.

There is also an exact microscopic fusion remainder. With \(s_u=\mathbb E[\sigma_uX]\),

\[
A_e=2s_us_v-Q_e,\qquad
Q_e=-\kappa_4(X,X,\sigma_u,\sigma_v)\ge0,
\qquad 0\le A_e\le2s_us_v
\tag{17}
\]

for nonnegative profiles. Formula (17) follows by expanding the four-point cumulant; the two bounds use GKS and fourth-cumulant negativity. Gaussian convergence of four fixed smooth spin smearings does not identify \(Q_e\) when the last two insertions are neighboring microscopic spins. A uniform estimate in precisely this fusion regime would be additional input.

For clarity, put \(a=N^{-1}\), use the normalized block \(X_N=cN^{\Delta-3}\sum_x f(x/N)\sigma_x\), and take a set \(B_N\) of \(O(N^3)\) ordinary bonds in a fixed rescaled region. Define the exact candidate matching coefficient

\[
b_{N,e}=N^{2\Delta}\operatorname{Cov}(X_N^2,\epsilon_e).
\]

Then (14) reads

\[
N^{4\Delta-3}
\left.\partial_g\mathbb E_{\nu_g}\operatorname{Re}Z_N^4\right|_0
=\frac32N^{-3}\sum_{e\in B_N}b_{N,e}^2.
\tag{17a}
\]

A positive lower limit of the right side is a precise additional research target for the proposed \(N^{3-4\Delta}\) growth. Where \(s_us_v>0\), an equivalent local diagnostic is

\[
\lambda_{N,e}=\frac{\operatorname{Cov}(X_N^2,\epsilon_e)}{2s_us_v}
=1-\frac{Q_e}{2s_us_v}\in[0,1].
\tag{17b}
\]

Even if two-point regularity identifies \(s_u\) at order \(N^{-\Delta}\), one still needs a nonvanishing weighted spatial mean of \(\lambda_{N,e}^2\). This is the microscopic-energy to continuum-square matching condition. Fixed-test spin Gaussianity and two-point convergence alone do not identify that mixed response. The centered perturbation preserves every one-replica expectation only to first order at \(g=0\), while it changes two-replica mixed expectations at that same order; no finite-\(g\) marginal preservation is claimed.

## Failure of an infinitesimal hard-clock Ward argument

Consider a finite collection of continuous angles and a smooth periodic interaction \(V(\theta)\). Introduce the soft pinning measure

\[
d\mu_\lambda(\theta)\propto
\exp\left(V(\theta)+\lambda\sum_x\cos4\theta_x\right)\prod_xd\theta_x.
\]

Periodic integration by parts gives, for every smooth periodic \(F\),

\[
4\lambda\mathbb E_\lambda[F\sin4\theta_x]
=\mathbb E_\lambda[\partial_xF+F\partial_xV].
\tag{18}
\]

Finite-dimensional Laplace concentration sends this measure to the hard-clock law with weights \(e^{V}\). All pinning maxima have the same Hessian, so no extra state-dependent prefactor occurs. Hence the right side of (18) tends to

\[
\mathbb E_{\rm clk}
[(\partial_xF)|_{\rm clk}+F|_{\rm clk}(\partial_xV)|_{\rm clk}].
\tag{19}
\]

The limit depends on an extension of \(F\) away from the clock support. Explicitly, choose \(F=\sin4\theta_x\), whose restriction is identically zero. Equation (18) gives

\[
\lambda\mathbb E_\lambda\sin^2(4\theta_x)\longrightarrow1,
\qquad
\mathbb E_\lambda(4\lambda\sin4\theta_x)^2\sim16\lambda.
\tag{20}
\]

The bounded interaction derivative times \(\sin4\theta_x\) tends to zero, while \(\cos4\theta_x\to1\), proving (20). Thus the pinning torque has divergent second moment and does not supply a bounded limiting score on hard-clock observables.

More directly, replacing \(F\) by \(F+\sin4\theta_x H\) preserves its hard-clock restriction but changes (19) by \(4\mathbb E_{\rm clk}H\). For bounded nearest-neighbor couplings the one-site conditional potential is \(a\cos\theta_x+b\sin\theta_x\), with \(a,b\) in a fixed compact set. The one-dimensional Laplace estimate giving (20) is then uniform in the exterior configuration and volume.

The algebraic issue is immediate: an ordinary Leibniz derivation satisfying \(Dz=iz\) would have

\[
0=D1=D(z^4)=4z^3Dz=4i,
\]

a contradiction. A finite-difference generator may be defined, but its product-rule corrections cannot be discarded by calling it an infinitesimal angular symmetry. This is distinct from the earlier [Boolean Ward calculation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boolean-ward-consistency.md), which explicitly retains such corrections for its different spatial generators.

## Continuum composite threshold

A further obstruction remains even after postulating a Gaussian spin scaling limit. Let \(\Phi_1,\Phi_2\) be independent centered Gaussian generalized fields with covariance \(C(x-y)=|x-y|^{-p}\), where \(p=2\Delta\in(1,3/2)\), and set \(\Psi=e^{-i\pi/4}(\Phi_1+i\Phi_2)/\sqrt2\). Then

\[
\mathbb E\Psi\Psi=0,\qquad \mathbb E\Psi(x)\overline{\Psi(y)}=C(x-y).
\]

Let \(\rho\) be a nonnegative smooth compactly supported mollifier of integral one and \(\Psi_\varepsilon=\Psi*\rho_\varepsilon\). There are no internal contractions in \(\Psi_\varepsilon^4\). Wick pairing gives the exact formula

\[
\operatorname{Cov}(\operatorname{Re}\Psi_\varepsilon(x)^4,
\operatorname{Re}\Psi_\varepsilon(y)^4)
=12C_\varepsilon(x-y)^4,
\tag{21}
\]

where \(C_\varepsilon=C*\rho_\varepsilon*\widetilde\rho_\varepsilon\). For nonzero real compact smooth \(f\), write

\[
H_\varepsilon(f)=\int f(x)\operatorname{Re}\Psi_\varepsilon(x)^4\,dx,
\qquad
K=|\cdot|^{-p}*\rho*\widetilde\rho.
\]

Scaling and dominated convergence show

\[
\boxed{
\operatorname{Var}H_\varepsilon(f)
\sim12\varepsilon^{3-4p}
\left(\int f^2\right)\left(\int K^4\right).}
\tag{22}
\]

Indeed \(C_\varepsilon(h)=\varepsilon^{-p}K(h/\varepsilon)\); after \(y=x-\varepsilon u\), the remaining test factor is \(\int f(x)f(x-\varepsilon u)dx\to\int f^2\), bounded in absolute value by \(\|f\|_2^2\). The function \(K\) is bounded near zero because \(p<3\), and \(K(u)=O(|u|^{-p})\) at infinity. Thus \(K^4\) is integrable because \(4p>3\), and its integral is strictly positive.

The variance diverges throughout the interval under discussion. Hence the raw charge-four composite has no \(L^2\) limit under this mollification, even though its formal scaling dimension \(4\Delta=2p<3\) makes its coupling relevant by dimension counting. This does not rule out a renormalized field-theoretic perturbation or composite defined with additional prescriptions. It does prove that neither an ordinary finite-variance composite nor convergence of its microscopic approximation follows from the stipulated fixed-test spin moment convergence.

## Remaining input

The exact positive tangent (14) is a usable response identity. Turning formal relevance into a proof for the original model would still require a nonzero, quantitatively controlled microscopic matching to a continuum perturbation, control of the shrinking fusion scale in (17), and an estimate relating perturbative growth to the original \(g=0\) fourth deficit. Local hard-clock pinning, contact positivity, and the soft-clock Ward identity do not provide those inputs.

The Ashkin–Teller direction was suggested by the coordinating research agent. The soft-pinning identity and the derivation-algebra obstruction were developed by the delegated clock Ward probe. All displayed results are elementary finite-volume algebra or the explicitly conditional Gaussian calculation above; no independent review or literature-wide novelty claim is made.
