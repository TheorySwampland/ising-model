# Charged-leg response from a nonisolated Gram certificate

Research date: 2026-10-08. Three auxiliary charge shifts turn a sum of signed Gram overlaps into a positive ordinary two-point response. Their full Gram norms retain every incident feature and the exact vacuum normalizer. After the four original source sums and the original thermal window are restored, they give an explicit nonisolated lower certificate for the complete logarithmic response.

On the prescribed cooling staircase, the integral of this certificate is at least \(cR^{-6}\). It therefore captures at least \(cR^{-7}\) of the actual integrated logarithmic response, using the existing full-path source bound. This is a polynomial integrated capture result for the original law and path. It does not prove a polynomial lower bound at the critical endpoint, or a pointwise polynomial fraction throughout cooling.

## Original source and full Gram form

Keep the original four nonnegative smooth profiles with disjoint compact supports, all independent source sums, the collar \(W_R\), and the prescribed staircase. Write
\[
\rho_{i,R}(x)=\frac{f_i(x/R)}{\sum_yf_i(y/R)},\qquad
\omega_R(\boldsymbol x)=\prod_{i=1}^4\rho_{i,R}(x_i),\qquad
q_{\boldsymbol x}=\sum_{i=1}^4\mathbf1_{x_i},
\]
\[
\bar c_R(J)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)c_{q_{\boldsymbol x}}(J)
=\frac{D_R(J)}{2A_R}>0,\qquad
c_r(J)=\langle\cos(r\cdot\theta)\rangle_J^{\rm clk}.
\tag{1}
\]
Here \(D_R=-\operatorname{cum}(M_{1,R},M_{2,R},M_{3,R},M_{4,R})\) and \(A_R\) is the product of the original four source masses, fixed under every coupling change, as in [the original normalization](parity-response-control.md#original-quantity). Write \(S_{i,R}=\{x:f_i(x/R)>0\}\) for the finite source supports. The new scalar masses defined below are not the conditional parity kernel \(P_R(p,J)\).

Begin in a connected finite free graph containing the sources and probes, with positive ferromagnetic couplings; the free boxes on the original critical and cooled path satisfy this condition. For a fixed parity \(\epsilon\), use the actual kernel \(K_\epsilon(a,b)\), its normalizer \(W_\epsilon\), and uniform \(a,b\in X_\epsilon\) from the [common parity construction](charged-cut-parity-response.md#common-parity-kernel). Define the full averaged bilinear form
\[
\Gamma_J(U,V)=
\mathbb E_{\pi_J}\left[
\frac{\mathbb E_\epsilon[U(a)K_\epsilon(a,b)V(b)]}{W_\epsilon}
\right].
\tag{2}
\]
This form is symmetric and positive semidefinite, by the complete positive Gram expansion. No incident feature is fixed to zero or discarded. Since the kernel is pointwise positive,
\(\Gamma_J(U,U)\le\|U\|_\infty^2\). Thus Cauchy–Schwarz applies, including when the form has a kernel.

For an oriented physical edge \(e=uv\), put \(d_e=\mathbf1_u-\mathbf1_v\), \(g_e(\theta)=\cos(d_e\cdot\theta)\), and
\[
S_{r,e}(a)=
\sin\left(\frac{\pi r\cdot a}{4}\right)
\sin\left(\frac{\pi d_e\cdot a}{4}\right).
\]
The usual doubled-clock identity, valid for every integral charge vector \(r\), gives
\[
\Gamma_J(S_{r,e},S_{r,e})
=\frac12\operatorname{Cov}^{\rm clk}_J(\cos(r\cdot\theta),g_e)
=\frac14\partial_{J_e}c_r(J).
\tag{3}
\]
In particular every derivative in (3) is nonnegative. For \(r=q\), denote this norm by \(\mathscr R_{q,e}\); it is the actual averaged response Gram kernel already used in the original thermal derivative.

## A mixed-charge identity

Let \(q,r\) have the same parity at every vertex, and set
\(\alpha=(q+r)/2\), \(\zeta=(q-r)/2\). Then
\[
\boxed{
\Gamma_J(S_{q,e},S_{r,e})
=\frac14\left[
c_\zeta\,\partial_{J_e}c_\alpha
-c_\alpha\,\partial_{J_e}c_\zeta
\right].}
\tag{4}
\]

Here is the finite normalized calculation. Under the doubled-clock change of variables, write
\(\Theta=\pi(a+b)/4\), \(\Phi=\pi(a-b)/4\), modulo \(2\pi\). The two clock copies are independent under the normalized vacuum. The local covering ambiguity shifts both \(a\) and \(b\) by four. The product \(S_{q,e}(a)S_{r,e}(b)\) is invariant under that ambiguity precisely because \(q+r\) is even at each vertex, so it is a well-defined function of \(\Theta,\Phi\).

The two sine products become
\[
\begin{aligned}
&\sin(q\cdot(\Theta+\Phi)/2)\sin(r\cdot(\Theta-\Phi)/2)\\
&\qquad=\tfrac12\left[
\cos(\zeta\cdot\Theta+\alpha\cdot\Phi)
-\cos(\alpha\cdot\Theta+\zeta\cdot\Phi)\right],\\
&\sin(d_e\cdot(\Theta+\Phi)/2)\sin(d_e\cdot(\Theta-\Phi)/2)
=\tfrac12(g_e(\Phi)-g_e(\Theta)).
\end{aligned}
\]
Reflection of all clock angles makes the sine character means zero. Independence of the two copies therefore reduces their product expectation to
\[
\tfrac12\left[
c_\zeta\langle\cos(\alpha\cdot\theta)g_e\rangle
-c_\alpha\langle\cos(\zeta\cdot\theta)g_e\rangle\right].
\]
Finally \(\partial_{J_e}c_r=2\operatorname{Cov}^{\rm clk}(\cos(r\cdot\theta),g_e)\), because the clock interaction is \(2J_eg_e\). The two normalization terms cancel, proving (4). In particular, (4) uses the full vacuum normalization, not a deleted or outward reference.

## Three charged trials

For a fixed original tuple, abbreviate \(G_{ij}=\langle\sigma_{x_i}\sigma_{x_j}\rangle_J\), and for \(j=2,3,4\) choose
\[
r_j=q+2\mathbf1_{x_1}-2\mathbf1_{x_j},\qquad
\Psi_{q,e}=\sum_{j=2}^4S_{r_j,e},\qquad
p_q=G_{12}G_{13}G_{14}.
\tag{5}
\]
These are auxiliary trial vectors. The source observable in (1) remains \(q\), with its original weight \(\omega_R\). Each \(r_j\) has the same vertex-parity charge as \(q\). For the original source-excluding collar probes, every trial therefore retains all four source sites and the two distinct probe endpoints in the response charge sector.

For \(\{k,l\}=\{2,3,4\}\setminus\{j\}\), the charges in (4) are
\[
\alpha_j=2\mathbf1_{x_1}+\mathbf1_{x_k}+\mathbf1_{x_l},
\qquad
\zeta_j=-\mathbf1_{x_1}+\mathbf1_{x_j},
\qquad
c_{\alpha_j}=G_{1k}G_{1l},\quad c_{\zeta_j}=G_{1j}.
\tag{6}
\]
For the first identity, use
\(e^{i\theta_x}=e^{i\pi/4}(\sigma_x-i\tau_x)/\sqrt2\).
Then \(e^{2i\theta_x}=\sigma_x\tau_x\) and
\(\cos(\theta_y+\theta_z)=(\sigma_y\tau_z+\tau_y\sigma_z)/2\).
Independence of \(\sigma,\tau\) gives exactly \(G_{1k}G_{1l}\). The second identity is the usual clock bond character identity, also valid for a non-neighbor pair.

Equation (4) and summation over \(j\) now give
\[
\boxed{\begin{aligned}
\Gamma_J(S_{q,e},S_{r_j,e})
&=\frac14\left[
G_{1j}\partial_{J_e}(G_{1k}G_{1l})
-G_{1k}G_{1l}\partial_{J_e}G_{1j}\right],\\
\Gamma_J(S_{q,e},\Psi_{q,e})
&=\frac14\,\partial_{J_e}p_q
=\frac{p_q}{4}\sum_{j=2}^4\partial_{J_e}\log G_{1j}\ge0.
\end{aligned}}
\tag{7}
\]
The last divided form is used when the three propagators are positive, as they are in the actual original model. The preceding undivided identity holds without that condition. Each differentiated propagator occurs twice with a positive sign and once with a negative sign. Thus the sum removes the determinant cancellation before any lower bound is applied. Its sign is ordinary GKS.

Put \(N_{q,e}=\Gamma_J(\Psi_{q,e},\Psi_{q,e})\). The full Gram form gives two bounds:
\[
\boxed{
N_{q,e}\le9,\qquad
N_{q,e}\le3\sum_{j=2}^4
\Gamma_J(S_{r_j,e},S_{r_j,e})
=\frac34\partial_{J_e}a_q,\qquad
a_q=\sum_{j=2}^4c_{r_j}.}
\tag{8}
\]
The first uses \(|\Psi_{q,e}|\le3\). The second is the squared-norm inequality for a sum of three vectors, followed by (3). Hence
\[
\boxed{
\mathscr R_{q,e}\ge
\frac{(\partial_{J_e}p_q)^2}{16N_{q,e}}
\ge\frac{p_q^2}{144}
\left(\sum_{j=2}^4\partial_{J_e}\log G_{1j}\right)^2
}
\tag{9}
\]
when \(N_{q,e}>0\). If \(N_{q,e}=0\), Cauchy–Schwarz in (7) gives \(\partial_{J_e}p_q=0\), and the last inequality still holds. The first quotient may then be defined as zero.

This is an evaluated nonisolated overlap: its numerator is a positive ordinary leg response, rather than an unevaluated signed determinant. The norm and numerator both use the complete kernel in (2).

## Original weighted response inequality

Define two scalar masses, with every original source coordinate still independently summed:
\[
\mathfrak s_R(J)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
G_J(x_1,x_2)G_J(x_1,x_3)G_J(x_1,x_4),
\qquad
\mathfrak a_R(J)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\sum_{j=2}^4c_{r_j}(J).
\tag{10}
\]
In particular,
\(\mathfrak s_R=\sum_{x_1}\rho_{1,R}(x_1)
\prod_{j=2}^4[\sum_{x_j}\rho_{j,R}(x_j)G_J(x_1,x_j)]\).
No source coordinate has been identified with another or chosen adaptively.

For a finite nonnegative physical edge field \(b=(b_e)\), write
\(\mathcal D_b=\sum_eb_e\partial_{J_e}\). Use the direct sum of the Gram spaces in (2), with weights \(b_e\omega_R(\boldsymbol x)\), target vectors \(S_{q,e}\), and trial vectors \(\Psi_{q,e}\). Equations (3), (7), and (8) give respectively
\[
\|\text{target}\|^2=\frac14\mathcal D_b\bar c_R,\qquad
\langle\text{target},\text{trial}\rangle
=\frac14\mathcal D_b\mathfrak s_R,\qquad
\|\text{trial}\|^2\le\frac34\mathcal D_b\mathfrak a_R.
\]
Therefore
\[
\boxed{
(\mathcal D_b\mathfrak s_R)^2
\le3(\mathcal D_b\bar c_R)(\mathcal D_b\mathfrak a_R),
\qquad b_e\ge0.}
\tag{11}
\]
All three derivatives on the right or inside the square are nonnegative. The direct-sum weights only implement Cauchy–Schwarz for the original mixture; they do not define a new physical source law. Equation (11) is undivided and includes zero derivative cases.

For fixed sources and finite probe support, the left and right quantities in (3)–(11) are finite sums of bounded local clock or spin moments and their local-tilt derivatives. They pass through free exhaustion at fixed \(R\) and fixed coupling parameter. Their undivided forms pass first. The original limiting \(\bar c_R>0\) is divided out only afterward. No infinite Gram-label measure or pointwise convergence of conditional parity kernels is required.

Equivalently, the finitely many full Gram entries used at a fixed scale pass through these local identities as a positive semidefinite matrix. The direct-sum Cauchy–Schwarz argument is then an argument with that finite limiting matrix. It does not posit an additional infinite-volume Gram kernel.

## Critical spatial refinement

The actual trial norm is smaller than its bound by nine for the original separated source geometry. Let
\[
H_q=\langle\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}\rangle,\qquad
A_j=G_{1j}G_{kl},\quad
\{k,l\}=\{2,3,4\}\setminus\{j\}.
\]
The two-Ising clock expansion gives
\[
c_{r_j}=\frac{H_q-A_j+\sum_{h\ne j}A_h}{2},
\qquad
a_q=\frac{3H_q+\sum_{j=2}^4A_j}{2}
\le2\sum_{j=2}^4A_j.
\tag{12}
\]
Here \(H_q\le\sum_jA_j\) is the usual zero-field four-spin pairing inequality. In particular each \(c_{r_j}\le\sum_{h\ne j}A_h\). The critical inverse-distance upper bound and the fixed source separation imply \(c_{r_j},a_q\le CR^{-2}\), uniformly over original tuples and over the prescribed cooled backgrounds by GKS domination.

For completeness, a positive physical edge also gives
\(\partial_{J_e}c_r\le2(\coth J_e-G_e)c_r\) for every cosine character. Delete only that edge and put \(t=\tanh J_e\), \(\gamma=G_0(u,v)\). The normalized character mean has the form
\((a+bt+ct^2)/(1+\gamma t)^2\), with \(a,b,c\ge0\) by cosine product-to-sum positivity. The inequality \(t(a+bt+ct^2)'\le2(a+bt+ct^2)\) proves the bound, exactly as in [the local response comparison](clock-response-comparison.md#local-derivative). If the numerator vanishes at \(t>0\), all coefficients vanish and the undivided bound is still valid. Along the original path \(J_e\ge\beta_c/2\), so (8) and (12) give
\[
N_{q,e}\le CR^{-2}.
\tag{13}
\]

At criticality put
\[
\Lambda_{R,e}=
\sum_{j=2}^4\sum_{x_1,x_j}
\rho_{1,R}(x_1)\rho_{j,R}(x_j)
\partial_{J_e}\log G_c(x_1,x_j)\ge0.
\]
The standing critical lower estimate gives \(p_q\ge cR^{-6}\) uniformly over original tuples. Cauchy–Schwarz over the unchanged tuple weights in (7), and (13), yield
\[
\mathscr R_{R,e}:=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)\mathscr R_{q,e}
\ge cR^{-10}\Lambda_{R,e}^2.
\]
Since \(\bar c_R(0)\le CR^{-2}\), the original critical response consequently obeys
\[
\boxed{
\delta_R(0;W_R)
\ge cR^{-8}\sum_{e\in W_R}\Lambda_{R,e}^2
\ge cR^{-11}\left(\sum_{e\in W_R}\Lambda_{R,e}\right)^2.}
\tag{14}
\]
The final step uses \(|W_R|\le CR^3\). No polynomial lower bound for that critical two-leg response sum is assumed or obtained here. The integrated theorem below evaluates the new certificate through the existing same-path barrier instead.

## The unchanged thermal path

Use precisely the original physical and tangent coordinates
\[
J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\qquad
u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},\qquad
-\partial_uJ_e=b_e(u)=a(s)\mathbf1_{W_R}(e),
\quad a(s)=\tfrac12\sinh(2(\beta_c-s)).
\tag{15}
\]
All quantities in (1) and (10) now refer to that same background. Dots denote derivatives in \(u\). The source masses and tuple weights are fixed, and
\(-\dot{\bar c}_R\), \(-\dot{\mathfrak s}_R\), \(-\dot{\mathfrak a}_R\) are nonnegative. Define
\[
\boxed{
z_R(u)=
\begin{cases}
\displaystyle
\frac{\dot{\mathfrak s}_R(u)^2}
{3\bar c_R(u)[-\dot{\mathfrak a}_R(u)]},
&-\dot{\mathfrak a}_R(u)>0,\\[6pt]
0,&-\dot{\mathfrak a}_R(u)=0.
\end{cases}
\qquad
0\le z_R(u)\le
-\frac{\dot{\bar c}_R(u)}{\bar c_R(u)}
=\delta_R(u;W_R).}
\tag{16}
\]
Equation (11), with \(b=b(u)\), proves the inequality. When the denominator derivative vanishes, (11) forces \(\dot{\mathfrak s}_R=0\), which justifies the stated zero convention without dividing by zero. The source mean stays strictly positive on the entire original path. At fixed \(R\), all relevant finite-window moments and derivatives are continuous, so this nonnegative certificate is measurable and bounded above by the integrable actual response on a compact path interval.

Let \(v>0\) be any parameter within that path. Cauchy–Schwarz in time, setting both factors to zero where \(-\dot{\mathfrak a}_R=0\), proves
\[
\boxed{
\begin{aligned}
\int_0^v z_R(u)\,du
&\ge
\frac{[\mathfrak s_R(0)-\mathfrak s_R(v)]^2}
{3\int_0^v\bar c_R(u)[-\dot{\mathfrak a}_R(u)]\,du}\\
&\ge
\frac{[\mathfrak s_R(0)-\mathfrak s_R(v)]^2}
{3\bar c_R(0)[\mathfrak a_R(0)-\mathfrak a_R(v)]}.
\end{aligned}}
\tag{17}
\]
These quotients are used when the numerator is positive. In that case (11) implies that the denominator is positive as well. When the scalar star mass has no drop, the undivided Cauchy–Schwarz inequality supplies the trivial lower bound zero. The second line uses only monotonicity \(\bar c_R(u)\le\bar c_R(0)\). There is no factor \(|W_R|v\) in this estimate: the integrated trial norm is paid by its actual shifted-clock mass loss.

## Polynomial capture on the original staircase

The critical propagator envelopes on the original separated supports imply
\[
\mathfrak s_R(0)\ge cR^{-6},\qquad
0<\bar c_R(0)\le CR^{-2},\qquad
0\le\mathfrak a_R(0)\le CR^{-2}.
\tag{18}
\]
The first is the product of three inverse-square lower estimates, averaged with weights summing to one. For \(\bar c_R\), the clock identity
\(c_q=(\sum_jA_j-H_q)/2\) and \(H_q\ge0\) give the upper bound from the inverse-distance estimates. The final bound follows from (12). No lower critical propagator estimate is asserted at cooled parameters.

A sharper comparison matches both denominator masses to the same scalar star mass before averaging. At criticality, for each original tuple and each \(j\),
\[
\frac{A_j}{p_q}
=\frac{G_{kl}}{G_{1k}G_{1l}}\le CR^3,
\]
using the inverse-distance upper bound in the numerator and the two inverse-square lower bounds in the denominator. Since \(c_q\le\frac12\sum_jA_j\) and \(a_q\le2\sum_jA_j\), the unchanged tuple average gives
\[
\boxed{
\bar c_R(0)\le CR^3\mathfrak s_R(0),\qquad
\mathfrak a_R(0)\le CR^3\mathfrak s_R(0).}
\tag{18a}
\]
This comparison uses no lower estimate for the actual four-source mean beyond its established positivity.

Take the exact staircase \(s_R\) from [the original vanishing-weakening construction](fourth-monotone-response.md#a-deterministic-vanishing-weakening), and put \(\tau_R=u(s_R)\). Its already proved same-window barrier, equation (14) there, gives
\[
\sup_{x_1\in S_{1,R},\,x_2\in S_{2,R}}
G_{J(s_R)}(x_1,x_2)\le CR^{-8}.
\]
Indeed its prefactor is \(CR^4\), while the unchanged staircase imposes \(\gamma R\mathfrak m(s_R)\ge12\log R\). The other two propagators are at most \(CR^{-1}\) each by critical domination and source separation. Thus
\[
\mathfrak s_R(\tau_R)\le CR^{-10},\qquad
\mathfrak s_R(0)-\mathfrak s_R(\tau_R)
\ge\tfrac12\mathfrak s_R(0)\ge cR^{-6}
\quad\text{for all sufficiently large }R.
\tag{19}
\]
Only the original source-1/source-2 barrier is needed. The four source sums, the physical shell, and \(s_R\) have not been changed to obtain this drop.

The positive drop in (19) forces
\(\mathfrak a_R(0)-\mathfrak a_R(\tau_R)>0\) by (11). Apply (17), bound that drop above by \(\mathfrak a_R(0)\), and use (18a) together with the relative drop in (19). The same \(\mathfrak s_R(0)^2\) cancels between numerator and denominator, proving the actual polynomial integrated certificate
\[
\boxed{
\int_0^{\tau_R}z_R(u)\,du\ge cR^{-6}.}
\tag{20}
\]
All integrations use the original same-parameter Gibbs and source quantities. In particular, no critical bound is substituted for a cooled lower propagator, and no choice of a favorable intermediate source tuple is made.

The already established source-fan bound gives
\(\eta_R(u)=\log(1/\bar c_R(u))\le CR+12\log R+C\) on this path. Hence the actual logarithmic loss is
\[
0<L_R(\tau_R)=\int_0^{\tau_R}\delta_R(u;W_R)\,du
=\eta_R(\tau_R)-\eta_R(0)\le CR
\]
for large \(R\). The positivity also follows from (20). Combining this bound with (16) and (20) yields
\[
\boxed{
cR^{-7}\le
\frac{\int_0^{\tau_R}z_R(u)\,du}
{\int_0^{\tau_R}\delta_R(u;W_R)\,du}
\le1.}
\tag{21}
\]
This polynomial integrated fraction distinguishes the charged-trial certificate from the exact isolated-tree ensemble, whose corresponding fraction is at most \(Ce^{-cR}\) by [the exact tree sector budget](parity-tree-sector-budget.md). The actual total logarithmic response already has a stronger lower bound than (20); the new result is that this explicit nonisolated certificate itself captures a polynomial amount and fraction.

## Scope and provenance

The trial vectors use the complete positive Gram form and retain its exact external normalizer. They do not select an isolated tree, constrain its other incident features to zero, or sum a family of scalar isolation estimates. Their charge shifts alter only auxiliary trial vectors; the physical source in every target norm remains the original independently weighted four-source observable.

Equations (9), (11), and (16) are actual finite and fixed-scale limiting response lower certificates. Equations (20)–(21) evaluate the integrated certificate on the prescribed staircase using its existing barrier. None moves that capture to \(u=0\), proves a positive continuum fourth amplitude, or bounds the leading energy term and the pair-covariance subtraction separately. The critical ordinary-leg response in (14) remains a separate endpoint question.

The [current support-bridge identity and finite cooling test](pair-current-bridge-response.md) identify that exact ordinary-leg sum with an actual infinite-current bridge count, approximate its critical original-weight average in an outer box with error \(CR^5/L\), and show that coefficient-one cooling transport fails on a finite cubic source-excluding complete cut; this finite test does not settle the original thick-collar endpoint question.

The subsequent [polynomial critical support-bridge floor](pair-critical-bridge-floor.md) proves \(\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-8}\) with these same source weights and the unchanged collar. Inserting it into (14) gives the actual critical endpoint bound \(\delta_R(0;W_R)\ge cR^{-27}\). This supplies the polynomial floor left unevaluated here; a nonzero continuum fourth amplitude remains unproved.

The bulk-bridge author derived the mixed-charge identity, the three-trial cancellation, the original-mixture inequality, the derivative trial-norm budget, and its integrated consequence. Compact checked the algebra and constants during development and proposed the integrated fraction (21). The collective-response branch checked the same-path mass drop and the time Cauchy–Schwarz factors, then proposed the matched-denominator improvement (18a), which the author reconstructed. These are development contributions, not nonparticipating manuscript reviews.

The complete [proof source](../msg/parity-charged-leg-certificate.md), including equations (1)–(21) and (18a), passed the research lead's [independent saved-file review](../msg/parity-charged-leg-certificate-review.md). The reviewer requested notation and scope qualifications without developing the derivation; the written review records that distinction. The present consolidation preserves the full proof, with a new title and destination-relative links. Its canonical transfer and two scoped pointers passed the [complete correspondence audit](../msg/parity-charged-leg-integration-review.md), which retains the distinction between development contributions and the independent proof review.
