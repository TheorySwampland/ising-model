# Native auxiliary quartic and its actual entropy cost

Date: 2026-10-12. This note examines a specific failed step in the proposed instability of a Gaussian critical limit. It retains the prescribed nearest-neighbor critical free Ising state. The auxiliary representation parameter changes no spin coupling or spin law. No Gaussian scaling premise is needed for the main calculation.

The exact Hubbard–Stratonovich lift and its conditional action are inherited from [Auxiliary chain response, AC5–AC6 and AC20](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/auxiliary-chain-response.md). The additions below are an explicit one-site marginal formula, the sign of the averaged native quartic coefficient, and an entropy expansion at the nominally relevant scaling. They show why the positive Taylor quartic at the origin cannot directly supply a positive native macroscopic quartic cost. They do not exclude a Gaussian candidate or prove the target scaling limit.

## Exact lift and a one-site formula

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\), write \(\beta=\beta_c\), and let \(A\) denote nearest-neighbor adjacency on \(\mathbb Z^3\). For any \(\lambda>6\beta\), put

\[
B_\lambda=\lambda I+\beta A,\qquad C_\lambda=B_\lambda^{-1},\qquad
\alpha_\lambda=\lambda+6\beta.
\tag{1}
\]

On an extension of the original probability space, take

\[
\phi=B_\lambda\sigma+\xi,\qquad \xi\sim N(0,B_\lambda)
\quad\hbox{independently of }\sigma,\qquad
\psi=C_\lambda\phi=\sigma+\eta,
\tag{2}
\]

where \(\eta\sim N(0,C_\lambda)\) is independent of \(\sigma\). Denote the law of \(\phi\) by \(\nu_\lambda\). Its conditional action on a finite set \(I\) is

\[
S_I(z)=\tfrac12z^{\mathsf T}(C_\lambda)_{II}z+
(c^{\rm out})^{\mathsf T}z-\sum_{x\in I}\log(2\cosh z_x).
\tag{3}
\]

In particular the local action has Taylor coefficient \(+1/12\) at order \(z_x^4\) about zero. This is not its coefficient after averaging over the actual background.

Let \(S=\sum_{y\sim0}\sigma_y\). The actual one-site DLR conditional law and the marginal Gaussian variance in (2) give

\[
\mu(\sigma_0=s\mid S)=\frac{e^{\beta Ss}}{2\cosh(\beta S)},
\qquad \phi_0\mid(\sigma_0,S)\sim N(\lambda\sigma_0+\beta S,\lambda).
\tag{4}
\]

Summing the two Gaussian densities exactly yields the marginal density

\[
\boxed{
p_\lambda(t)=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}}
\cosh t\;
E_\mu\!\left[\frac{\exp\{-(t-\beta S)^2/(2\lambda)\}}{\cosh(\beta S)}\right].}
\tag{5}
\]

Only \(|S|\le6\) is needed below. The distribution of \(S\) is always that of the same original Ising state and is independent of \(\lambda\).

## The averaged quartic has the opposite sign

Define

\[
q_\lambda=E_{\nu_\lambda}\operatorname{sech}^2\phi_0,
\qquad
a_{4,\lambda}=E_{\nu_\lambda}
\left[\frac{d^4}{dt^4}\log\cosh t\right]_{t=\phi_0},
\qquad
A_\beta=E_\mu\operatorname{sech}(\beta S)>0.
\tag{6}
\]

As \(\lambda\to\infty\), with \(\beta\) and the spin state fixed,

\[
\boxed{
q_\lambda=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}}
[\pi A_\beta+O_\beta(\lambda^{-1})],\qquad
a_{4,\lambda}=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}}
[\pi A_\beta+O_\beta(\lambda^{-1})].}
\tag{7}
\]

For a direct proof, write

\[
(\log\cosh)^{(4)}(t)=4\operatorname{sech}^2t-6\operatorname{sech}^4t.
\]

The two required integrals are

\[
\int_{\mathbb R}\cosh t\operatorname{sech}^2t\,dt=\pi,
\qquad
\int_{\mathbb R}\cosh t(\log\cosh)^{(4)}(t)\,dt
=4\pi-6(\pi/2)=\pi.
\tag{8}
\]

Insert (5). The error in replacing \(e^{-(t-\beta S)^2/(2\lambda)}\) by one is bounded in absolute value by \((t-\beta S)^2/(2\lambda)\). Multiplication by either absolute integrand in (8) remains integrable uniformly over \(|S|\le6\), because these integrands have exponentially decaying tails. This proves (7), including the error estimate.

Consequently, for every sufficiently large fixed \(\lambda\),

\[
\boxed{
E_{\nu_\lambda}\left[\frac{d^4}{dt^4}(-\log\cosh t)\right]_{t=\phi_0}
=-a_{4,\lambda}<0.}
\tag{9}
\]

The coefficient \(+1/12\) at zero and the strictly negative averaged coefficient \(-a_{4,\lambda}/24\) thus occur in an exact representation of the very same nearest-neighbor critical spin law. The large-\(\lambda\) limit in (7) is used only to select one fixed representation having this sign; no auxiliary parameter is varied with the observation scale.

## A macroscopic translation with the original normalizer

For any finitely supported real \(v\), let \(T_{tv}\phi=\phi+tv\). The finite conditional action (3) gives an exact normalized change of variables. In particular its relative entropy is

\[
\boxed{
D((T_{tv})_\#\nu_\lambda\Vert\nu_\lambda)
=\tfrac12t^2\langle v,C_\lambda v\rangle
-\sum_xE_{\nu_\lambda}[\log\cosh(\phi_x+tv_x)-\log\cosh\phi_x].}
\tag{10}
\]

Indeed the entropy is the expectation of \(S_I(\phi_I+tv)-S_I(\phi_I)\), conditional on the unchanged exterior, and then averaged in the original law. The linear quadratic-action term vanishes because \(E\phi_x=0\). The exterior term is retained in this derivation. There is no replacement of the spin partition function, normalization, or reference state.

Spin-flip symmetry and the bounded sixth derivative of \(\log\cosh\) give, for fixed \(t\),

\[
D((T_{tv})_\#\nu_\lambda\Vert\nu_\lambda)
=\frac{t^2}{2}[\langle v,C_\lambda v\rangle-q_\lambda\|v\|_2^2]
-\frac{a_{4,\lambda}t^4}{24}\sum_xv_x^4
+O_{\lambda,t}\!\left(\sum_x|v_x|^6\right).
\tag{11}
\]

Choose the fixed \(\lambda\) in (9) large enough that also

\[
\delta_\lambda:=\alpha_\lambda^{-1}-q_\lambda>0;
\tag{12}
\]

this follows immediately from (7). The stronger fact that (12) holds at every admissible \(\lambda\) is already in the cited AC17–AC19 and is not needed here.

Fix \(0\ne f\in C_c^\infty(\mathbb R^3)\), \(p=2\Delta\in(1,3/2)\), and take

\[
v_{N,x}=N^{-\Delta}f(x/N).
\tag{13}
\]

Exponential summability and reflection symmetry of \(C_\lambda\), whose row sum is \(\alpha_\lambda^{-1}\), imply

\[
\langle v_N,C_\lambda v_N\rangle
=\alpha_\lambda^{-1}\sum_xv_{N,x}^2+O_f(N^{1-p}).
\tag{14}
\]

One proof expands \(f((x+z)/N)\) through its first derivative, which cancels in the sum over \(z\) by reflection symmetry, and bounds the second-order remainder using \(\sum_z|C_\lambda(0,z)||z|^2<\infty\). The nonzero first factor \(f(x/N)\) restricts the \(x\)-sum to \(O_f(N^3)\) sites. Thus no pointwise expansion of the random microscopic field is used.

The smooth compact Riemann sums have errors smaller than any power of \(N^{-1}\), for example by Poisson summation. Since \(N^{1-p}\to0\) and \(\sum_x|v_{N,x}|^6=O(N^{3-3p})\to0\), (11) becomes

\[
\boxed{
\begin{aligned}
D((T_{tv_N})_\#\nu_\lambda\Vert\nu_\lambda)
={}&\frac{\delta_\lambda t^2}{2}N^{3-p}\int f^2
-\frac{a_{4,\lambda}t^4}{24}N^{3-2p}\int f^4+o(1).
\end{aligned}}
\tag{15}
\]

This is an actual entropy calculation in the fixed model at the power where the formal quartic is relevant. Its quartic correction diverges with a **negative** sign, while its positive quadratic term is of strictly larger order. Entropy remains nonnegative. Discarding the quadratic term would discard part of the actual normalization cost.

The shift is macroscopic at the original proposed field normalization. For a real Schwartz test \(g\), define the auxiliary observation

\[
Y_N(g)=cN^{\Delta-3}\sum_x\psi_xg(x/N),\qquad
\Phi_N(g)=cN^{\Delta-3}\sum_x\sigma_xg(x/N).
\]

Then (2) gives

\[
\|Y_N(g)-\Phi_N(g)\|_2=O_g(N^{\Delta-3/2})\longrightarrow0,
\]

and the exact shift changes it by the deterministic amount

\[
Y_N(g;T_{tv_N}\phi)-Y_N(g;\phi)
=ctN^{-3}\sum_xg(x/N)(C_\lambda f_N)_x
\longrightarrow\frac{ct}{\alpha_\lambda}\int gf.
\tag{16}
\]

Thus (15) is not explained by a shift too small to be visible in the proposed scaling field. It is a large microscopic information cost of one particular implementation of a visible translation.

## What the calculation does and does not convert

The original magnetic source normalizer has a different exact identity. For every finitely supported source \(h\), conditional independence of the spins given \(\phi\) gives

\[
\boxed{
E_\mu e^{\sum_xh_x\sigma_x}
=E_{\nu_\lambda}\exp\left\{\sum_x[
\log\cosh(\phi_x+h_x)-\log\cosh\phi_x]\right\}.}
\tag{17}
\]

Equivalently, completing the translation in (3) gives

\[
E_\mu e^{h\cdot\sigma}
=e^{-\frac12\langle h,C_\lambda h\rangle}
E_{\nu_\lambda}e^{h\cdot\psi}.
\tag{18}
\]

Equation (18) also follows directly from the independent Gaussian noise in (2). For a fixed macroscopic source, the entries of \(h\) in (17)–(18) have order \(N^{\Delta-3}\). They are different from the visible-translation amplitudes \(N^{-\Delta}\) in (13). Replacing one by the other would change both the observable deformation and its normalization.

The complete fourth coefficient of the original source normalizer can also be written exactly. Set \(\ell(t)=\log\cosh t\) and, under the original auxiliary law, define

\[
L_j(h)=\sum_xh_x^j\ell^{(j)}(\phi_x),\qquad 1\le j\le4.
\tag{19}
\]

Four derivatives of the logarithm of (17), with \(h\) replaced by \(th\), give

\[
\boxed{
\begin{aligned}
\kappa_{4,\mu}(h\cdot\sigma)
={}&a_{4,\lambda}\sum_xh_x^4
+4\operatorname{Cov}(L_1,L_3)+3\operatorname{Var}(L_2)\\
&+6\kappa(L_1,L_1,L_2)+\kappa_4(L_1).
\end{aligned}}
\tag{20}
\]

Here every covariance and cumulant on the right uses \(\nu_\lambda\). All sums are finite and the derivatives of \(\ell\) appearing here are bounded, so the differentiation requires no limit or exponential-integrability assumption. The coefficients follow either by expanding the logarithm through order four or by the fourth law of total cumulance for the conditionally independent Bernoulli spins. In particular

\[
\kappa(L_1,L_1,L_2)
=E[L_1^2L_2]-E[L_1^2]E[L_2],
\]

because spin-flip symmetry makes \(EL_1=0\).

For nonnegative \(h\), the original Lebowitz inequality therefore forces the concrete cancellation budget

\[
\boxed{
4\operatorname{Cov}(L_1,L_3)+3\operatorname{Var}(L_2)
+6\kappa(L_1,L_1,L_2)+\kappa_4(L_1)
\le-a_{4,\lambda}\sum_xh_x^4.}
\tag{21}
\]

For \(h=v_N\ge0\) from (13), the right side has negative order \(N^{3-2p}\). Thus the connected auxiliary terms in the *actual source normalizer* necessarily cancel a growing positive contribution of the averaged log-cosh fourth derivative. There is no need to posit such a cancellation phenomenologically. Equation (20) locates it exactly; (21) does not split the four terms or give a lower bound on the remaining original fourth deficit.

The failed step is therefore precise: a proof cannot take the positive coefficient in the Taylor expansion of \(-\log\cosh z\) at \(z=0\), multiply it by \(N^{3-2p}\), and interpret the result as a positive quartic entropy cost under the actual critical law. The native expectation has the opposite sign in (9), and the exact visible-translation entropy retains the larger cost in (15). Nor is this entropy a lower bound on the least cost among all changes of microscopic law with a prescribed macroscopic effect.

An effective quartic lower estimate after integrating the microscopic background could still rule out a Gaussian limit. It would need to control the resulting connected and conditional terms, with the actual magnetic normalizer (17) retained. Neither the bare onsite coefficient, formal relevance, the mesoscopic response already proved in [Mesoscopic fusion](mesoscopic-fusion.md), nor the singularity of a separate positive replica tilt supplies that estimate. No conclusion here refutes the fixed-model target or any of its quantifiers.
