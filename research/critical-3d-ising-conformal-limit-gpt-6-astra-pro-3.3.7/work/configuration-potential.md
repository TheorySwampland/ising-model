# A discrete Ising potential operator and its critical killing obstruction

2026-10-08 UTC. Unit **Ising 3.3.7**, batch 002. Author: `information_flow`.

## Status

The independent starting question was whether the convex-spin Helffer–Sjöstrand mechanism could give an actual positive local elliptic representation of critical Ising correlations. Two exact finite-model results make the transfer boundary concrete.

1. Discrete spin derivatives of the genuine heat-bath semigroup intertwine with an explicitly constructed local operator on a marked spin configuration. Its off-diagonal coefficients are nonnegative, but its nominal killing rate is **negative on an explicit positive-probability local pattern at the three-dimensional critical coupling**.
2. A positive derivative of the original scalar Poisson solution repairs the killing by a Doob transform. The resulting killing lies in \((0,1]\) in each finite volume. The price is a global Poisson potential in the transformed transition rates. Its susceptibility-weighted mean diverges along critical free boxes; no uniform spatial homogenization estimate is obtained.

An independent finite-cube calculation also proves that the inverse spin covariance is not a nearest-neighbor operator, for **every** positive finite coupling on the free cube \(\{0,1\}^3\). This excludes a literal local inverse-covariance closure. It does not exclude an averaged random-environment representation or establish any off-diagonal sign theorem for general inverse Ising covariance.

These are exact discrete statements. No strictly convex continuous-spin formula is assumed for Ising, and no anomalous exponent, non-Gaussian continuum limit or conformal invariance is proved.

## 1. Actual model and external-object dictionary

Let \(V\) be a finite graph with finite ferromagnetic pair couplings \(J_{ij}=J_{ji}\ge0\), no self-couplings, and zero external field. Write \(\mu\) for its Ising measure. For a spin configuration \(\sigma\), set
\[
 m_i(\sigma)=\tanh\Big(\sum_{k\ne i}J_{ik}\sigma_k\Big),\qquad
 v_i=1-m_i^2>0,
\]
and let \(E_i\) denote conditional expectation with respect to all spins except \(i\). The rate-one-per-site heat-bath generator is
\[
 L=\sum_{i\in V}(E_i-I),\qquad P_t=e^{tL}.
 \tag{CP1}
\]
It is reversible for \(\mu\), irreducible, and exponentially convergent on this finite state space. Define the exact discrete derivative
\[
 \delta_i f(\sigma)=\frac{f(\sigma^{i,+})-f(\sigma^{i,-})}{2}.
 \tag{CP2}
\]
It is independent of \(\sigma_i\). A vector of such derivative coordinates is a function on
\[
 \widehat\Omega=\{(j,\eta):j\in V,\ \eta\in\{-1,1\}^{V\setminus\{j\}}\}.
 \tag{CP3}
\]
The marked site has no assigned spin.

| Ising quantity | Potential-theory object | Exact role |
|---|---|---|
| Heat-bath generator \(L\) | Scalar configuration-space Laplacian | \(-Lu=f-Ef\) is a finite Poisson equation |
| Discrete derivative \(\delta_j\) | Marked-coordinate derivative | Lives on \(\widehat\Omega\), not only on spatial sites |
| Ferromagnetic conditional influence | Positive transition coefficient | \(a_{ij}\ge0\) below |
| Correlation \(G(x,y)\) | Weighted marked-state Green occupation | Equation (CP12) |
| Derivative of Poisson potential | Positive Doob weight | Repairs negative local killing |
| Susceptibility \(\sum_yG(x,y)\) | Mean Poisson weight | Equation (CP17), with the actual conditional variance factor |

The marked configuration contains all unmarked spins. Eliminating this environment is a new mathematical operation, not a harmless change of notation.

## 2. Exact derivative intertwining

Fix \(i\ne j\). From a state \((j,\eta)\), evaluate the conditional mean at \(i\) with the missing \(j\)-spin inserted as \(\pm1\), and put
\[
 \bar m_{ij}=\frac{m_i(\eta^{j,+})+m_i(\eta^{j,-})}{2},\qquad
 a_{ij}=\frac{m_i(\eta^{j,+})-m_i(\eta^{j,-})}{2}\ge0.
 \tag{CP4}
\]
These quantities do not depend on the current \(i\)-spin. They are local in the neighbors of \(i\). If \(J_{ij}=0\), then \(a_{ij}=0\).

Let \(\bar E_{ij}\) resample the existing \(i\)-spin with mean \(\bar m_{ij}\), keeping the mark at \(j\). Let \(T_j u_i\) move the mark from \(j\) to \(i\), delete the old \(i\)-spin, and assign the formerly missing \(j\)-spin an independent fair sign. Thus \(T_j\) averages the two possible new \(j\)-spins.

**Proposition 1.** On all marked-state functions define
\[
 (Au)_j=\sum_{i\ne j}(\bar E_{ij}u_j-u_j)-u_j
       +\sum_{i\ne j}a_{ij}T_j u_i.
 \tag{CP5}
\]
Then
\[
 \boxed{\delta L=A\delta,\qquad \delta P_t=e^{tA}\delta.}
 \tag{CP6}
\]
Every off-diagonal matrix element of \(A\) is nonnegative.

**Proof.** Hold all spins except \(i,j\) fixed and write the exact four-value expansion
\[
 f=A_0+B\sigma_i+C\sigma_j+D\sigma_i\sigma_j.
\]
Here \(A_0,B,C,D\) depend on the other spins. Direct calculation gives
\[
 \delta_jE_i f=C+D\bar m_{ij}+B a_{ij}
              =\bar E_{ij}\delta_jf+a_{ij}T_j\delta_i f.
 \tag{CP7}
\]
For \(i=j\), \(\delta_jE_jf=0\). Summing \(\delta_j(E_i-I)f\) yields (CP5). Intertwining of the exponentials follows from the finite matrix power series. Both resampling kernels have nonnegative coefficients, and \(a_{ij}\ge0\) by monotonicity of \(\tanh\). \(\square\)

Introduce the genuine Markov generator
\[
 (\mathcal Lu)_j=\sum_{i\ne j}(\bar E_{ij}u_j-u_j)
       +\sum_{i\ne j}a_{ij}(T_j u_i-u_j)
\]
and the potential
\[
 k_j=1-\sum_{i\ne j}a_{ij},\qquad A=\mathcal L-k.
 \tag{CP8}
\]
The mark jumps only along an original interaction edge. Environment updates are also local before any change of measure. Finite-state Feynman–Kac gives
\[
 (e^{tA}u)(s)
 =E_s^{\mathcal L}\!\left[
 e^{-\int_0^t k(S_r)\,dr}u(S_t)\right].
 \tag{CP9}
\]
The exponential weight is positive even when \(k\) is negative. It is then not the survival probability of ordinary killing. No reversibility assertion for \(\mathcal L\) on \(\widehat\Omega\) is made.

## 3. Correlation representation and a positive repair

For arbitrary finite observables, conditional covariance on one binary spin gives
\[
 -E[fLg]=\sum_i E[v_i\delta_if\,\delta_i g].
 \tag{CP10}
\]
Integrating \(-dE[fP_tg]/dt\), using finite-state ergodicity, yields
\[
 \operatorname{Cov}(f,g)
 =\int_0^\infty\sum_iE[v_i\delta_if\,\delta_iP_tg]\,dt.
 \tag{CP11}
\]
For \(b_y(j,\eta)=\mathbf1_{\{j=y\}}\), this specializes to
\[
 \boxed{G(x,y)=\int_0^\infty
 E_\mu\big[v_x(e^{tA}b_y)(x,\sigma_{\ne x})\big]\,dt.}
 \tag{CP12}
\]
The integrand is nonnegative, by (CP9). This is an actual finite-Ising correlation formula, not a Gaussian covariance assumption.

It remains important not to presume \(-A\) invertible on arbitrary marked sections merely because it intertwines gradients. The following construction proves exactly that property.

**Proposition 2.** Let \(M=\sum_{i\in V}\sigma_i\), whose mean is zero, and first solve the **scalar** Poisson equation
\[
 u=\int_0^\infty P_tM\,dt=(-L)^{-1}M,
 \qquad h=\delta u.
 \tag{CP13}
\]
Then \(h(s)\ge1\) on every marked state, \(Ah=-\mathbf1\), and, with \(H=\operatorname{diag}h\),
\[
 H^{-1}AH=\mathcal L^h-\operatorname{diag}(1/h),
 \tag{CP14}
\]
where \(\mathcal L^h\) is a finite conservative Markov generator. Its off-diagonal rates are
\[
 q^h(s,s')=A(s,s')\frac{h(s')}{h(s)},\qquad s\ne s'.
 \tag{CP15}
\]
Thus the new killing is strictly positive and at most one. In particular \(A\) is exponentially stable on **all** marked sections and \((-A)^{-1}\) has nonnegative entries.

**Proof.** The scalar integral in (CP13) converges uniformly because the original finite heat-bath chain is irreducible and \(EM=0\). Coupling two copies by the same update sites and uniforms preserves their order: all conditional plus probabilities increase with the other spins. Hence \(P_tM\) is increasing and \(\delta_jP_tM\ge0\). At \(t=0\), every such derivative equals one, so continuity and finiteness of the state space give \(h>0\). Applying (CP6) to \(-Lu=M\) gives \(Ah=-\delta M=-\mathbf1\).

At a state where \(h\) attains its minimum, \(\mathcal Lh\ge0\). From \(-1=Ah=\mathcal Lh-kh\), one obtains \(k h\ge1\). Since \(k\le1\), this implies \(\min h\ge1\). The transformed off-diagonal coefficients (CP15) are nonnegative. The row-sum identity is
\(H^{-1}AH\mathbf1=-1/h\), which proves (CP14) by assigning the conservative diagonal to \(\mathcal L^h\).

On a finite state space the minimum new killing is \(1/\max h>0\). The transformed semigroup is bounded by \(e^{-t/\max h}\) in the sup norm. Similarity gives exponential stability of \(A\) and its positive Green integral. The proof has not assumed marked-space invertibility in constructing \(h\). \(\square\)

The repaired version of (CP12) is explicitly
\[
 G(x,y)=E_\mu\!\left[
 v_x h(x,\sigma_{\ne x})
 E^{\mathcal L^h}_{(x,\sigma_{\ne x})}
 \int_0^\infty
 e^{-\int_0^t h(S_r)^{-1}dr}
 \frac{\mathbf1_{\{\operatorname{mark}(S_t)=y\}}}{h(S_t)}\,dt
 \right].
 \tag{CP16}
\]
All weights are positive. Nevertheless the rates in (CP15) contain the full Poisson solution; their locality as functions of the environment is not proved.

Summing (CP12) over \(y\), or applying (CP11) to \(\sigma_x,M\), gives the particularly useful exact normalization
\[
 \boxed{\chi_V(x):=\sum_{y\in V}G_V(x,y)
 =E_{\mu_V}[v_xh_x].}
 \tag{CP17}
\]
The mean of \(h\) without \(v_x\) is not silently substituted for susceptibility. For nearest-neighbor boxes, \(\operatorname{sech}^2(6\beta)\le v_x\le1\), so these two means are comparable with constants independent of volume.

Along increasing free boxes at \(\beta_c\), \(\chi_V(0)\uparrow\infty\). Here the critical-susceptibility theorem [DT, Proposition 2.2] is stated for the plus state, and [ADS] critical uniqueness identifies it with the prescribed free state; free correlation monotonicity then supplies the box passage. Therefore \(E h_0\to\infty\), and a volume-uniform upper bound on \(h\), or a positive volume-uniform lower bound on the repaired killing, is impossible. This **does not** imply pointwise or in-probability divergence of \(h_0\), nor that \(E[1/h_0]\to0\).

## 4. A local negative killing pattern at the actual critical coupling

Take a finite induced cubic box containing \([-2,2]^3\), with all couplings \(\beta>0\), and mark the origin. Let
\[
 (v_1,\ldots,v_6)=(e_1,e_2,e_3,-e_1,-e_2,-e_3),\qquad v_7=v_1.
\]
Set \(\sigma_{v_r+v_{r+1}}=-1\) for \(r=1,\ldots,6\), and set all other sites at graph distance two from the origin to \(+1\). Spins outside that shell are irrelevant to the calculation.

Each neighbor \(i\) of the mark has five other neighbors. Its axial neighbor \(2i\) is positive, and exactly two of its four off-axis neighbors are negative. Consequently
\[
 \sum_{z\sim i,\ z\ne0}\sigma_z=1,
 \quad a_{i0}=\tfrac12\tanh(2\beta),
 \quad \boxed{k_0=1-3\tanh(2\beta).}
 \tag{CP18}
\]
This is negative whenever \(\beta>\tfrac12\operatorname{arctanh}(1/3)\).

For completeness, the elementary lower bound \(\tanh\beta_c\ge1/5\) is sufficient to place the original three-dimensional critical point strictly in this region. A direct high-temperature path bound gives
\(G_{V,\beta}(0,x)\le\sum_{\gamma:0\to x\ \mathrm{SAW}}(\tanh\beta)^{|\gamma|}\). There are at most \(6\cdot5^{n-1}\) length-\(n\) paths from the origin. For \(5\tanh\beta<1\), the boundary sum in the finite-set susceptibility criterion of [DT, definition preceding Theorem 2.1's proof] tends to zero on growing graph balls, so \(\beta<\beta_c\). Equivalently, the same path bound yields the usual high-temperature uniqueness lower bound.

At \(\beta_c\),
\[
 \tanh(2\beta_c)\ge\frac{2/5}{1+1/25}=\frac5{13},
 \qquad k_0\le-\frac2{13}.
 \tag{CP19}
\]
Every specified finite pattern has positive probability in the actual Ising state. More quantitatively, each single-site conditional sign probability is at least \((1+e^{12\beta_c})^{-1}\), so imposing this 18-site shell has a positive lower bound independent of the containing free box.

Since \(A\mathbf1=-k\), at these states
\[
 (e^{tA}\mathbf1)(s)=1-tk(s)+O(t^2)>1
\]
for sufficiently small \(t>0\). Thus the exact derivative semigroup in the original marked coordinates is not sub-Markov. A representation with the same generator and nonnegative ordinary killing is impossible. The positive transform of Proposition 2 changes the coordinates and carries the extra global weight explicitly.

## 5. The finite cube excludes a literal nearest-neighbor precision

This is a separate static obstruction, obtained before the marked-generator calculation. Take the free Ising graph \(V=\{0,1\}^3\), and put \(t=\tanh\beta\in(0,1)\). By symmetry its covariance \(C\) depends only on Hamming distance. Write \(c_0=1\) and \(c_d=P_d/Z\), where the exact edge-subset expansion gives
\[
 \begin{aligned}
 Z&=1+6t^4+16t^6+9t^8,\\
 P_1&=t+2t^3+12t^5+14t^7+3t^9,\\
 P_2&=2t^2+6t^4+14t^6+10t^8,\\
 P_3&=6t^3+6t^5+18t^7+2t^9.
 \end{aligned}
 \tag{CP20}
\]
Indeed, expanding \(\prod_{ij}(1+t\sigma_i\sigma_j)\) and summing spins retains precisely the edge subsets with the requested parity boundary. There are 12 edges, so all coefficients are independently reproducible by the supplied 4096-subset calculation.

The cube characters diagonalize \(C\). Its four distinct eigenvalues are \(N_s/Z\), where
\[
 \begin{aligned}
 N_0&=Z+3P_1+3P_2+P_3,&
 N_1&=Z+P_1-P_2-P_3,\\
 N_2&=Z-P_1-P_2+P_3,&
 N_3&=Z-3P_1+3P_2-P_3.
 \end{aligned}
 \tag{CP21}
\]
All \(N_s>0\): the Ising measure has full support, so the covariance of the coordinate spins is strictly positive definite. For sites at distance two or three, diagonalization and polynomial multiplication give
\[
 \boxed{
 \begin{aligned}
 (C^{-1})_{d=2}
 &=-\frac{8Zt^8(1-t^2)^6(1+3t^2+7t^4+5t^6)}{N_0N_1N_2N_3}<0,\\
 (C^{-1})_{d=3}
 &=-\frac{8Zt^9(1-t^2)^6(1+t^2+3t^4+11t^6)}{N_0N_1N_2N_3}<0.
 \end{aligned}}
 \tag{CP22}
\]
For example, the distance-two entry before factorization is
\(\tfrac Z8(N_0^{-1}-N_1^{-1}-N_2^{-1}+N_3^{-1})\); the distance-three coefficients are \((1,-3,3,-1)\). These formulas prove strict nonlocality for every \(\beta>0\), including \(\beta=\beta_c\) when that coupling is placed on this finite graph.

At \(t=1/3\), in lexicographic vertex order the first rows are
\[
 C_{0,\cdot}=(1,19/45,19/45,13/45,19/45,13/45,13/45,157/675),
\]
\[
 (C^{-1})_{0,\cdot}
 =\frac1{117762304}
 (178149375,-47577375,-47577375,-131625,
 -47577375,-131625,-131625,-35775).
 \tag{CP23}
\]
The off-edge entries remain negative; this example does **not** refute an M-matrix sign property. Its sole conclusion is that the inverse of this actual finite Ising covariance cannot itself be a nearest-neighbor matrix. Averaging local Green kernels over environments, or eliminating latent coordinates by a Schur complement, can also create nonlocal precision, and is not ruled out.

## 6. A solvable calibration and the missing transfer

On the infinite homogeneous one-dimensional chain, each neighbor of the mark has only one other neighbor. Formula (CP4) gives the environment-independent rate
\(a_{ij}=\tfrac12\gamma\), with \(\gamma=\tanh(2\beta)\), and \(k=1-\gamma>0\). Constant-in-environment sections therefore close under \(A\), giving the ordinary killed nearest-neighbor walk operator
\[
 (Au)_j=-u_j+\tfrac\gamma2(u_{j-1}+u_{j+1}).
 \tag{CP24}
\]
This is the algebraic closure behind the classical one-dimensional Glauber solution. Writing \(t=\tanh\beta\), one has
\(Ev_0=(1-t^2)/(1+t^2)=\sqrt{1-\gamma^2}\). The Green kernel of \(-A\) is \(t^{|x-y|}/\sqrt{1-\gamma^2}\), as is checked by its second-order recurrence and its value at the source. Equation (CP12) then recovers \(G(x,y)=t^{|x-y|}\). This check isolates why the three-dimensional formula requires an evolving environment rather than assuming the one-dimensional closure persists.

The natural remaining question is quantitative: can the genuine marked-state semigroup, or a positive transform of it, be estimated uniformly on the spatial and temporal scales relevant to the original critical field? The propositions leave three specific missing inputs.

- A thermodynamic construction and quantitative bound for the relevant marked-state Green integrals with growing positive source, rather than just finite scalar Poisson inverses.
- Control of the spatial transition-rate ratios \(h(s')/h(s)\), their environment dependence, and their correlation with killing and the endpoint factor in (CP16). The exact mean constraint (CP17) cannot supply these controls.
- An actual identification with a stationary random-conductance model, or a replacement homogenization theorem for this coupled marked environment. Positivity of individual rates is insufficient to assert such an identification.

For strictly convex continuous gradient fields, genuine Helffer–Sjöstrand conductances are \(V''(\phi_y-\phi_x)\); positivity and stochastic-homogenization hypotheses are explicit in [AT, Assumption 5.1 and equations (5.8)–(5.9)]. The local Ising operator above has a different environment and a sign-changing potential. Importing a uniformly elliptic zero-killing representation would discard exactly the obstruction in (CP18)–(CP19). Conversely, adding enough homogenization hypotheses to force ordinary diffusive Green decay would point toward a Gaussian free-field exponent; those hypotheses cannot be silently treated as evidence for the requested anomalous exponent.

## 7. Comparison, verification and source

The initial candidate and the marked-generator derivation were formed independently of peer proofs. Subsequent targeted comparison read Sections 1–5 of Ising 3.3.2, `work/positive-potential-resolvents-and-markov-boundary.md`, at commit `3af321246c5c24f3961748deda8c5d8b2675df69`, blob `f76aaa45a78d21e7945bff08bfd359a4f76eae20`. That note already establishes a generic symmetric M-matrix positive-potential transform and explicitly warns that Markov positivity does not enforce locality. The Doob-transform mechanism is credited as general and inherited, with no novelty claim for it. Its symmetric precision construction is not used as a hypothesis here: Proposition 2 starts with the actual scalar Ising Poisson solution and derives stability of the generally nonsymmetric marked operator. The exact cube and critical local negative-killing pattern were independently computed here.

The same peer note gives separate failures for positive block compression and for mixed-field MTP2 covariance. Neither is a zero-field counterexample to a general inverse-M sign conjecture. The present cube calculation does not resolve that conjecture either.

The [reproducible check](../check/configuration_potential.py), run with `uv run python check/configuration_potential.py`, uses Python standard-library rational arithmetic only. Its [result](../check/configuration_potential.json) verifies the derivative intertwining on **every** function of a three-leaf star, positivity and row sums of the transformed generator, the covariance Poisson formula, the 18-site critical pattern, the cube's edge-subset coefficient list, both polynomial factorizations in (CP22), and an independent direct-spin inversion at \(t=1/3\). The full proofs above do not depend on numerical precision.

Primary source scope:

- **[AT]** S. Andres and P. A. Taylor, *Local Limit Theorems for the Random Conductance Model and Applications to the Ginzburg–Landau \(\nabla\phi\) Interface Model*, J. Stat. Phys. 182, 35 (2021), [original article](https://doi.org/10.1007/s10955-021-02705-5). Assumption 1.1, Theorem 1.2, Assumption 5.1, and equations (5.8)–(5.9) were directly inspected to identify what the random-conductance/convex-field transfer really assumes. None of its scaling theorem is applied to Ising here.
- **[DT]** H. Duminil-Copin and V. Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, arXiv:1502.03050v3, [original PDF](https://arxiv.org/pdf/1502.03050). The Ising finite-set criterion preceding the proof of Theorem 2.1 and Proposition 2.2 were inspected. The latter states divergence of the critical plus-state susceptibility; the free-state identification uses [ADS].
- **[ADS]** M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model’s Spontaneous Magnetization*, CMP 334 (2015), 719–742, [original author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf). The same already-inspected critical-continuity input as in batch 001 is used only to identify the specified critical free and plus states.

No proof here identifies the original full scaling limit, fixes its normalization, bounds the fourth deficit away from zero, or establishes OS or Möbius covariance. The retained contribution is the exact discrete operator, its explicit critical sign obstruction, and the correctly normalized positive repair.
