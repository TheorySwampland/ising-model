# A uniform signed fold bound would control the original energy susceptibility

Unit **Ising 3.3.7**; batch **021**; 2026-10-12 UTC.
Author: **audit_response**. Mathematical contributors: **audit_response** and **root / Lacia**.
**Author manuscript v1; complete noncontributor review pending. The complete original problem remains OPEN.**

## 1. The question and the necessary interface

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the prescribed zero-field, unit-nearest-neighbor critical Ising state on \(\mathbb Z^3\), with \(0<\beta_c<\infty\). Write
\[
 \Pi=\{x_1=0\},\qquad \mathbb H=\{x_1>0\},\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\quad
 r_x=\frac{\sigma_x+\sigma_{\theta x}}2.
 \tag{FQE1}
\]
These are the two sectors of one physical configuration. In particular \(q_xr_x=0\). The agreement variable \(r\) is called \(t\) in CC and FE.

For a finite list of distinct upper vertices, let \(q,r\) be the resulting column vectors and \(K^q=E_\mu qq^{\mathsf T}\), \(K^r=E_\mu rr^{\mathsf T}\). Reflection gives \(E_\mu q_i r_j=0\), and spin flip centers each vector. The hypothetical statement being tested is:
\[
 \begin{split}
 {\mathsf U}(C):\quad&
 E_\mu(q^{\mathsf T}Hr)^2
 \le C\,\operatorname{tr}(H^{\mathsf T}K^qHK^r)\\
 &\text{for every finite upper list and every real matrix }H,
 \quad\text{with one finite constant }C.
 \end{split}
 \tag{FQE2}
\]
Using a common list loses no generality: different finite \(q\)- and \(r\)-supports can be embedded in their union, with unused coefficients zero. The trace on the right is the variance in independent centered vectors with the indicated covariances. It is not an independence assertion about the physical sectors.

The earlier [FPO020](folded-product-domination-obstruction.md) disproves \({\mathsf U}(1)\). The present manuscript does **not** prove or disprove \({\mathsf U}(C)\) for all larger constants. It establishes two precise necessary interfaces:

- In the limit of two reflected, mutually distant copies of any fixed block, the issue reduces exactly to an upper bound on the original block's signed quadratic-form variance, or equivalently on a contraction of its actual fourth cumulant.
- If one constant works for the original finite-distance fold, then every finitely supported weighted nearest-neighbor energy has variance bounded by a constant times the squared Euclidean norm of its edge weights. In particular the original critical energy covariance is summable.

The second implication uses the classical finite-torus infrared bound and the original physical critical uniqueness input. It does not use H2, an exponent hypothesis, a scaling limit, or a Gaussian premise. It does not assert that the resulting energy estimate is already true or false for this model.

## 2. The original state and the fixed-block separation limit

The adopted original critical input is [FE4](folded-boundary-exhaustion.md):
\[
 m^+_{\Omega_n}(z):=
 \langle\sigma_z\rangle^+_{\Omega_n,\beta_c}\longrightarrow0
 \quad\text{for every fixed }z,\qquad
 \Omega_n=[-n,n]^3\cap\mathbb Z^3.
 \tag{FQE3}
\]
It comes from Aizenman--Duminil-Copin--Sidoravicius, Theorem 1.2 and Corollaries 1.4--1.5, with the finite-plus-volume convention recorded in FE. The monotone infinite plus/minus coupling then has zero disagreement probability at every site. A countable union shows that its two configurations agree everywhere almost surely. Every original Gibbs state lies stochastically between these extremes, by finite-set DLR and ferromagnetic boundary comparison. Thus the physical Gibbs state is unique. Its specification symmetries imply translation, coordinate, reflection, and spin-flip invariance of \(\mu\).

Here is the needed separation argument with its quantifiers. For a finite physical cube \(V\), a real function \(F\) supported on a finite \(I\subset V\), and the full one-spin oscillations
\[
 \delta_iF=\sup_{\eta,\eta':\,\eta_j=\eta'_j\ (j\ne i)}
                  |F(\eta)-F(\eta')|,
\]
the finite plus/minus grand coupling bounds any two boundary kernels by
\[
 \sup_{\omega,\omega'}
 |\gamma_V^\omega F-\gamma_V^{\omega'}F|
 \le \sum_{i\in I}\delta_iF\,m_V^+(i).
 \tag{FQE4}
\]
Indeed both middle configurations can be coupled between the same ordered extreme configurations, by common monotone single-site updates. A discrepancy at \(i\) is possible only when the extreme spins differ, an event of probability \(m_V^+(i)\). A telescoping spin-flip bound gives FQE4. This is a finite Gibbs coupling argument, not a computational procedure.

If \(J\) is any bounded function of spins outside \(V\), the physical DLR equation gives
\[
 |\operatorname{Cov}_\mu(F,J)|
 \le \|J\|_\infty\sum_{i\in I}\delta_iF\,m_V^+(i).
 \tag{FQE5}
\]
The conditional expectation \(\gamma_V^{\sigma_{V^c}}F\) and its average \(\mu F\) belong to the same expectation interval of boundary kernels. Their difference is bounded by its width in FQE4. Multiply by \(J\) and average. This proves FQE5 without requiring either \(F\) or \(J\) to be increasing.

Fix distinct sites \(\Lambda=(z_1,\ldots,z_m)\) once and for all. For integer \(R\) sufficiently large put \(x_i^R=Re_1+z_i\), \(s_i^R=\sigma_{x_i^R}\), and \(t_i^R=\sigma_{\theta x_i^R}\). The translated cube \(V_R=Re_1+\Omega_{\lfloor R/2\rfloor}\) contains the upper list and excludes its reflected list. For any fixed functions of the two lists, FQE5 bounds their covariance by a finite sum of \(m^+_{\Omega_{\lfloor R/2\rfloor}}(z_i)\), which tends to zero by FQE3. Each marginal is the original block law \(\mu_\Lambda\), by translation and reflection. Consequently
\[
 (s^R,t^R)\ \Longrightarrow\ (s,t),\qquad
 s,t\text{ independent with common law }\mu_\Lambda.
 \tag{FQE6}
\]
The state is already the infinite original state before \(R\) grows. The block is fixed throughout this limit. Because its spin space is finite, all moments of these fixed block observables converge. There is no quantitative rate or simultaneous block-size/distance assertion. For these lists write \(q^R=(s^R-t^R)/2\), \(r^R=(s^R+t^R)/2\), and \(Z_R(H)=(q^R)^{\mathsf T}Hr^R\).

Write \(G=G_\Lambda=(\mu(\sigma_{z_i}\sigma_{z_j}))_{ij}\). It is strictly positive definite, with a useful support-independent lower bound. For a finite real vector \(u\), condition on every spin except the even-parity sites in its support. The remaining sites have no interactions with one another. The finite-set DLR law makes their spins independent conditionally, and each conditional variance is at least \(\operatorname{sech}^2(6\beta_c)\). Total variance gives the corresponding lower bound times the squared norm of the even part of \(u\). Conditioning instead on every spin except its finite odd-parity support gives the other lower bound. Taking the larger bound yields
\[
 u^{\mathsf T}Gu\ge c_0\|u\|_2^2,\qquad
 c_0=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{FQE7}
\]
Only finite subsets are resampled here; no assertion about conditional independence of an infinite sublattice is needed.

The cross-block covariance \(X_R=(E_\mu s_i^Rt_j^R)_{ij}\) is symmetric by reflection and tends to zero by FQE6. The within-block covariance is \(G\) on both sides. Thus the finite-distance covariances satisfy exactly
\[
 K_R^q=\tfrac12(G-X_R),\qquad
 K_R^r=\tfrac12(G+X_R),\qquad X_R\longrightarrow0.
 \tag{FQE8}
\]

## 3. The exact arbitrary-matrix limit and its fourth cumulant

For a real \(m\)-by-\(m\) matrix \(H\), set
\[
 P=\tfrac12(H+H^{\mathsf T}),\qquad
 A=\tfrac12(H-H^{\mathsf T}),\qquad
 \|H\|_G^2=\operatorname{tr}(H^{\mathsf T}GHG).
 \tag{FQE9}
\]
Here \(P\) is symmetric and \(A\) antisymmetric. In the independent-block limit of FQE6, direct expansion gives
\[
 Z_\infty(H):=\tfrac14(s-t)^{\mathsf T}H(s+t)
 =\tfrac14(s^{\mathsf T}Ps-t^{\mathsf T}Pt)
   +\tfrac12s^{\mathsf T}At.
 \tag{FQE10}
\]
The two summands are centered and orthogonal in \(L^2(\mu_\Lambda\otimes\mu_\Lambda)\). In their cross expectation, one term contains a single factor of the independent centered vector \(t\), and the other a single factor of \(s\); each vanishes. Independence also gives \(E(s^{\mathsf T}At)^2=\operatorname{tr}(A^{\mathsf T}GAG)\). Therefore
\[
 \lim_{R\to\infty}E_\mu Z_R(H)^2
 =\tfrac18\operatorname{Var}_\mu(\sigma_\Lambda^{\mathsf T}P\sigma_\Lambda)
   +\tfrac14\|A\|_G^2.
 \tag{FQE11}
\]
Symmetric and antisymmetric matrices are orthogonal for \(\|\cdot\|_G\): \(GPG\) is symmetric, so its trace against \(A\) is zero. FQE8 consequently gives the independent-covariance reference
\[
 \lim_{R\to\infty}\operatorname{tr}(H^{\mathsf T}K_R^qHK_R^r)
 =\tfrac14\|H\|_G^2
 =\tfrac14\bigl(\|P\|_G^2+\|A\|_G^2\bigr).
 \tag{FQE12}
\]
The orthogonality in FQE11 is an assertion about the independent-block limit. No corresponding orthogonality of its two random summands is asserted at finite \(R\).

Define the actual original fourth cumulant, including repeated labels, by
\[
 \kappa_{ijkl}
 =E_\mu(\sigma_i\sigma_j\sigma_k\sigma_l)
       -G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk},\qquad
 \kappa[P,P]=\sum_{i,j,k,l}P_{ij}P_{kl}\kappa_{ijkl}.
 \tag{FQE13}
\]
Here block labels are abbreviated by \(i,j,k,l\). Expanding the variance and using symmetry of \(P\) gives exactly
\[
 \operatorname{Var}_\mu(\sigma_\Lambda^{\mathsf T}P\sigma_\Lambda)
 =2\|P\|_G^2+\kappa[P,P].
 \tag{FQE14}
\]
Thus actual minus reference in the distant-block limit is
\[
 E Z_\infty(H)^2-\tfrac14\|H\|_G^2
 =\tfrac18\kappa[P,P].
 \tag{FQE15}
\]
These are original Ising cumulants; no Gaussian moment replacement has been made. In particular every antisymmetric \(H\) saturates the reference exactly in this limit.

**Theorem FQE-A.** If \({\mathsf U}(C)\) holds, then \(C\ge1\) and, for every finite original block and every real symmetric \(P\),
\[
 \operatorname{Var}_\mu(\sigma_\Lambda^{\mathsf T}P\sigma_\Lambda)
 \le2C\|P\|_G^2,
 \quad\text{equivalently}\quad
 \kappa[P,P]\le2(C-1)\|P\|_G^2.
 \tag{FQE16}
\]
Indeed fix the block and \(H\) first, apply FQE2 at each sufficiently large finite integer \(R\), and then use FQE11--12. Taking \(H=P\) proves FQE16. Taking a nonzero antisymmetric \(H\) on a block of at least two sites, and using FQE7, proves \(C\ge1\).

Conversely, for the collection of independent-block limits only, FQE16 for all blocks together with \(C\ge1\) implies the comparison for every \(H=P+A\), by FQE11--12. The best constant for precisely that collection is therefore
\[
 C_{\mathrm{far}}
 =\max\left\{1,
   \sup_{\substack{\Lambda\ \mathrm{finite}\\P=P^{\mathsf T}\ne0}}
   \frac{\operatorname{Var}_\mu(\sigma_\Lambda^{\mathsf T}P\sigma_\Lambda)}
        {2\|P\|_{G_\Lambda}^2}\right\},
 \tag{FQE17}
\]
with a possibly infinite supremum. FQE7 makes every displayed denominator positive. This is not a converse for the physical finite-distance fold. In particular this manuscript does not identify the optimal constant in FQE2 with \(C_{\mathrm{far}}\).

## 4. Diagonal freedom and a finite calibration

For any real diagonal \(D=\operatorname{diag}(d_i)\), the pointwise equalities \(q_ir_i=0\) and \(\sigma_i^2=1\) show that adding \(D\) to \(H\) leaves \(Z_R(H)\) unchanged at every distance, and adding \(D\) to \(P\) changes its original quadratic form only by the constant \(\sum_i d_i\). Its variance is unchanged. The reference does change; in the distant limit,
\[
 \|P+D\|_G^2
 =\|P\|_G^2+2\sum_i d_i(GPG)_{ii}
                  +\sum_{i,j}d_id_jG_{ij}^2.
 \tag{FQE18}
\]
This follows by expanding the finite trace. It is why a diagonal modification can lower the reference without lowering the actual variance.

For an explicit check, let the original block consist of two nearest neighbors and let \(g=\mu(\sigma_0\sigma_{e_1})\). GKS comparison with the isolated edge and one-site finite energy give
\[
 0<\tanh\beta_c\le g
 \le1-\frac{2}{1+e^{12\beta_c}}<1.
 \tag{FQE19}
\]
The upper bound follows by conditioning off \(0\): the sign opposite to the fixed neighboring spin has conditional probability at least \((1+e^{12\beta_c})^{-1}\). These are the same bounds used in FPO13.

For \(G=\left(\begin{smallmatrix}1&g\\g&1\end{smallmatrix}\right)\) and \(P_d=\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\), the actual limiting variance is \((1-g^2)/2\), since \(\sigma^{\mathsf T}P_d\sigma=2d+2\sigma_1\sigma_2\). The reference is
\[
 \tfrac14\|P_d\|_G^2
 =\tfrac12\bigl((d+g)^2+(1+dg)^2\bigr)
 =\frac{1+g^2}{2}\left(d+\frac{2g}{1+g^2}\right)^2
   +\frac{(1-g^2)^2}{2(1+g^2)}.
 \tag{FQE20}
\]
Thus this two-site family alone forces
\[
 C_{\mathrm{far}}\ge\frac{1+g^2}{1-g^2}.
 \tag{FQE21}
\]
All algebra is displayed in FQE20; no optimization program is used. The lower bound is finite. For any fixed \(C\) strictly below it, the minimizing fixed \(d=-2g/(1+g^2)\) also gives a violation of FQE2 at every sufficiently large finite integer \(R\), by the strictly positive limiting difference. This does not give a violation for arbitrary larger \(C\), or divergence of the supremum in FQE17.

## 5. The finite-torus infrared estimate on finite edge sources

Let \(T_N=(\mathbb Z/(2N\mathbb Z))^3\) be the even-side nearest-neighbor torus at the same \(\beta_c\), with zero field, and let \(G_N\) be its spin covariance. The classical finite-torus infrared bound supplies a finite constant \(K_{\mathrm{IR}}\), independent of \(N\), such that
\[
 0\le\widehat G_N(p)\le
 \frac{K_{\mathrm{IR}}}{\mathscr E(p)}
 \quad(p\ne0),\qquad
 \mathscr E(p)=\sum_{j=1}^3|1-e^{-ip_j}|^2
              =2\sum_{j=1}^3(1-\cos p_j).
 \tag{FQE22}
\]
We use the unnormalized Fourier transform \(\widehat f(p)=\sum_{x\in T_N}f(x)e^{-ip\cdot x}\), with the Parseval factor \(|T_N|^{-1}\). The numerical value of \(K_{\mathrm{IR}}\) is left in this normalization; only its finiteness at the fixed positive \(\beta_c\) is used. The original source scope is ADC, §5.2, especially (5.7)--(5.9). There is no asserted bound on \(\widehat G_N(0)\).

Fix a finite collection \(\mathcal E\) of distinct physical nearest-neighbor edges, and orient each edge as \(e=(x,x+e_j)\) with \(j\in\{1,2,3\}\). Let \(B\) have columns \(b_e=\delta_x-\delta_{x+e_j}\), on the finite set of their endpoints. Choose \(N\) large enough that this entire edge set embeds without identifications in the torus. For a real edge vector \(a=(a_e)\), set \(a_j(x)=a_{(x,x+e_j)}\) on its chosen edges and zero elsewhere. Then
\[
 \widehat{Ba}(p)=\sum_{j=1}^3(1-e^{-ip_j})\widehat a_j(p),
 \qquad \widehat{Ba}(0)=0,\qquad
 |\widehat{Ba}(p)|^2\le\mathscr E(p)
                              \sum_j|\widehat a_j(p)|^2.
 \tag{FQE23}
\]
The last inequality is finite-dimensional Cauchy--Schwarz at each frequency. Fourier diagonalization of the torus covariance, followed by FQE22--23 and Parseval, yields
\[
 \begin{split}
 a^{\mathsf T}B^{\mathsf T}G_NBa
 &=|T_N|^{-1}\sum_p\widehat G_N(p)|\widehat{Ba}(p)|^2\\
 &\le K_{\mathrm{IR}}|T_N|^{-1}
                   \sum_{p\ne0}\sum_j|\widehat a_j(p)|^2
 \le K_{\mathrm{IR}}\sum_{e\in\mathcal E}a_e^2.
 \end{split}
 \tag{FQE24}
\]
The zero-frequency summand is exactly zero before any limit. No infinite-volume spectral density, pointwise convergence of critical Fourier transforms, or absence of a possible zero atom is needed.

Keep \(\mathcal E\) fixed and let \(N\to\infty\). Any local weak limit of the torus laws satisfies the original finite-set DLR identities: test them against a fixed exterior cylinder function, and for sufficiently large tori all the involved local couplings coincide with the lattice couplings. Passage to the local limit gives these identities; a monotone-class argument extends from exterior cylinders. The physical uniqueness proved after FQE3 therefore identifies every subsequential limit with \(\mu\), so all the finite covariance entries in FQE24 converge. This also agrees with ADC Proposition 5.2, items 1--2 and its explicit critical-temperature qualification. Its subcritical-only Fourier pointwise limit, item 3, is not used.

Writing \(G\) now for the original covariance restricted to the edge endpoints, we have proved the unconditional, finite-edge matrix bound
\[
 M_{\mathcal E}:=B^{\mathsf T}GB
   =\operatorname{Cov}_\mu((\sigma_x-\sigma_y)_{e=\{x,y\}\in\mathcal E}),
 \qquad 0\preceq M_{\mathcal E}\preceq K_{\mathrm{IR}}I.
 \tag{FQE25}
\]
This is a principal finite collection of gradient observables in the original state. It is not the covariance of an Ising model with all other edges deleted.

## 6. What uniform fold domination would require of energy

For \(P=BB^{\mathsf T}\), the positive graph Laplacian of the chosen finite edge set, finite matrix cyclicity and FQE25 give
\[
 \begin{split}
 \operatorname{tr}(PGPG)
 &=\operatorname{tr}(M_{\mathcal E}^2)
 \le K_{\mathrm{IR}}\operatorname{tr}M_{\mathcal E}\\
 &=2K_{\mathrm{IR}}(1-g)|\mathcal E|.
 \end{split}
 \tag{FQE26}
\]
The last equality uses the original isotropic nearest-neighbor expectation \(g\), so each diagonal entry of \(M_{\mathcal E}\) is \(2(1-g)\). All traces here are finite. There is no trace of an unbounded whole-space covariance operator.

The corresponding random quadratic form is exactly
\[
 \sigma^{\mathsf T}P\sigma
 =\sum_{\{x,y\}\in\mathcal E}(\sigma_x-\sigma_y)^2
 =2|\mathcal E|-2U_{\mathcal E},\qquad
 U_{\mathcal E}=\sum_{\{x,y\}\in\mathcal E}\sigma_x\sigma_y.
 \tag{FQE27}
\]
Thus its diagonal entries change only the constant, while its trace norm incorporates the gradient cancellation. If \({\mathsf U}(C)\) holds, Theorem FQE-A and FQE26--27 imply
\[
 \operatorname{Var}_\mu U_{\mathcal E}
 \le C K_{\mathrm{IR}}(1-g)|\mathcal E|.
 \tag{FQE28}
\]
Replacing \(P\) by the negative Laplacian gives the same variance and trace. No boundary correction is suppressed in FQE27: \(\mathcal E\) is exactly the finite list being observed, and all its endpoint spins retain the original infinite-state law.

There is a useful stronger formulation with arbitrary real edge weights. Set \(D_a=\operatorname{diag}(a_e)\), \(P_a=BD_aB^{\mathsf T}\), and \(U_a=\sum_ea_e\sigma_x\sigma_y\). Then
\[
 \sigma^{\mathsf T}P_a\sigma=2\sum_ea_e-2U_a,\qquad
 \operatorname{tr}(P_aGP_aG)
 =a^{\mathsf T}(M_{\mathcal E}\circ M_{\mathcal E})a,
 \tag{FQE29}
\]
where \(\circ\) denotes entrywise product. The first equality is the same spin-square identity; the second expands \(\operatorname{tr}(D_aM_{\mathcal E}D_aM_{\mathcal E})\). FQE16 therefore implies the finite energy covariance matrix order
\[
 \operatorname{Cov}_\mu((\sigma_x\sigma_y)_{e\in\mathcal E})
 \preceq \tfrac C2(M_{\mathcal E}\circ M_{\mathcal E})
 \preceq C K_{\mathrm{IR}}(1-g)I.
 \tag{FQE30}
\]
For the second order, the entrywise product of two positive semidefinite matrices is positive semidefinite: represent their entries by Gram vectors and take the tensor-product Gram vectors. Apply this fact to \(K_{\mathrm{IR}}I-M_{\mathcal E}\) and \(M_{\mathcal E}\). It gives
\[
 M_{\mathcal E}\circ M_{\mathcal E}
 \preceq K_{\mathrm{IR}}\operatorname{diag}M_{\mathcal E}
 =2K_{\mathrm{IR}}(1-g)I.
\]
This proves every sign and factor in FQE30 without assuming that the entries of \(M_{\mathcal E}\) are nonnegative. In particular, under the hypothesis, \(\operatorname{Var}_\mu U_a\le C K_{\mathrm{IR}}(1-g)\sum_ea_e^2\).

## 7. The energy covariance summability consequence and its limit order

Use every positive coordinate orientation once, and define
\[
 e_j(x)=\sigma_x\sigma_{x+e_j},\qquad
 \epsilon_x=\sum_{j=1}^3e_j(x),\qquad
 c_{jk}(z)=\operatorname{Cov}_\mu(e_j(0),e_k(z)),\qquad
 c(z)=\sum_{j,k=1}^3c_{jk}(z).
 \tag{FQE31}
\]
Each \(c_{jk}(z)\) is nonnegative by GKS, including overlapping edges and repeated spin labels. Also \(c(z)=\operatorname{Cov}_\mu(\epsilon_0,\epsilon_z)\), by bilinearity.

Let \(V_L=[-L,L]^3\cap\mathbb Z^3\), and let \(\mathcal E_L\) consist of all edges \((x,x+e_j)\) with \(x\in V_L\) and \(j=1,2,3\). These are distinct physical edges, \(|\mathcal E_L|=3|V_L|\), and their far endpoint may lie one step outside \(V_L\). This exact convention makes \(U_{\mathcal E_L}=\sum_{x\in V_L}\epsilon_x\), without an omitted boundary term. Translation invariance and pair counting give
\[
 \frac{\operatorname{Var}_\mu U_{\mathcal E_L}}{|V_L|}
 =\sum_{z\in\mathbb Z^3}w_L(z)c(z),\qquad
 w_L(z)=\frac{|V_L\cap(V_L-z)|}{|V_L|}.
 \tag{FQE32}
\]
For each \(L\) the sum is finite; \(0\le w_L(z)\le1\), and \(w_L(z)\to1\) for every fixed \(z\).

**Theorem FQE-B.** If \({\mathsf U}(C)\) holds, then
\[
 \chi_\epsilon:=
 \sum_{z\in\mathbb Z^3}\sum_{j,k=1}^3
      \operatorname{Cov}_\mu(e_j(0),e_k(z))
 \le 3C K_{\mathrm{IR}}(1-g)<\infty.
 \tag{FQE33}
\]
To prove it, FQE28 bounds the left side of FQE32 by \(3C K_{\mathrm{IR}}(1-g)\). Fix any finite set of displacements \(F\) first. Nonnegativity allows restriction to \(F\); then let \(L\to\infty\), obtaining \(\sum_{z\in F}c(z)\le3C K_{\mathrm{IR}}(1-g)\). Finally increase \(F\) to the whole lattice. This monotone finite-sum passage proves FQE33. In particular every fixed orientation-pair covariance is summable as well.

Only after this summability has been established does dominated convergence in FQE32 give
\[
 \lim_{L\to\infty}
 \frac{\operatorname{Var}_\mu U_{\mathcal E_L}}{|V_L|}
 =\chi_\epsilon.
 \tag{FQE34}
\]
The order is: fixed original block and \(R\to\infty\) for FQE16; fixed finite edge set and torus size \(N\to\infty\) for FQE25; fixed displacement truncation and \(L\to\infty\), followed by increasing that truncation, for FQE33. There is no exchange of growing supports with an unquantified clustering error.

The susceptibility in FQE33 is defined by covariances in the original infinite critical state. It is a precise specific-heat-type requirement. This manuscript does not identify it without further argument with a limit of temperature derivatives for a chosen finite-volume boundary condition, and does not assume that it diverges in three dimensions. Conversely, its boundedness alone would not prove FQE16 for arbitrary signed quadratic kernels, still less FQE2 for the finite-distance fold.

## 8. What the previously used correlation bounds actually supply

The classical entrywise GKS/Lebowitz input, already used in CC27, is
\[
 0\le C_{ij,kl}:=
   \operatorname{Cov}_\mu(\sigma_i\sigma_j,\sigma_k\sigma_l)
 \le G_{ik}G_{jl}+G_{il}G_{jk}.
 \tag{FQE35}
\]
It applies to any fixed original labels; its finite-volume form passes to the original cylinder limit. Repeated labels can be reduced using \(\sigma_i^2=1\). Multiplying by nonnegative coefficient products is legitimate. For a real symmetric \(P\), replacing coefficients by their absolute values gives the valid, different inequality
\[
 \operatorname{Var}_\mu(\sigma^{\mathsf T}P\sigma)
 \le 2\operatorname{tr}(|P|G|P|G).
 \tag{FQE36}
\]
Here \(|P|\) is entrywise absolute value, not the positive square root of \(P^{\mathsf T}P\). FQE36 follows by first using \(C_{ij,kl}\ge0\) to bound the signed sum by the absolute-coefficient sum, then using the upper bound in FQE35. It does not replace \(|P|\) by \(P\) in the trace.

Finite energy pays nondegeneracy, but the immediate estimate it yields with FQE36 has a support-dependent constant:
\[
 \operatorname{Var}_\mu(\sigma^{\mathsf T}P\sigma)
 \le 2\left(\frac{\|G_\Lambda\|_{\mathrm{op}}}{c_0}\right)^2
                      \|P\|_{G_\Lambda}^2.
 \tag{FQE37}
\]
Indeed \(\operatorname{tr}(|P|G|P|G)\le\|G\|_{\mathrm{op}}^2\|P\|_{\mathrm F}^2\), whereas FQE7 implies \(\|P\|_G^2\ge c_0^2\|P\|_{\mathrm F}^2\). The bound \(\|G_\Lambda\|_{\mathrm{op}}\le\operatorname{tr}G_\Lambda=|\Lambda|\) makes this finite for each block, but does not pay a constant uniform over block supports. No support-uniform spectral norm bound for \(G_\Lambda\) is assumed.

In particular a Laplacian uses negative off-diagonal coefficients and positive diagonal coefficients. Its actual quadratic variance is unchanged by the diagonal contribution, while the signed gradient trace in FQE26 cancels low frequencies. The absolute-coefficient expression in FQE36 has not made that cancellation. The additional requirement is exactly the signed fourth-form upper bound FQE16, with FQE33 as one of its consequences. This identifies what is still to be proved by this proposed route; it is not a theorem that no further use of GKS, Lebowitz, DSS, or finite energy could ever prove it.

The constant-one FPO obstruction, the necessary energy interface here, and a legitimate special collision-kernel estimate are distinct assertions. None gives a positive macroscopic plane-response floor, an identification of a microscopic product with a continuum composite field, or a contradiction to a Gaussian scaling premise. The original non-Gaussian conformal-limit problem remains OPEN.

## 9. Sources, bounded comparison, and formation

| Source and exact binding | Actual reading and adopted scope |
| --- | --- |
| [FPO020](folded-product-domination-obstruction.md), author blob **8ec41c4143ed843ff67edec48c243e3d3f9c810a** | The complete 241-line frozen author manuscript was read again for this note. Its completed separate review and actual author acceptance were already read in batch 020. The source is bound by its local frozen blob, without a claim about a then-unread publication commit. The current fixed-block argument extends its explicitly proved fixed-pair DLR separation; the earlier constant-one counterexample is credited. Its old review is not an independent review of this manuscript. |
| [FE016](folded-boundary-exhaustion.md), blob **472d046e9bea742c81ca75decdf775766e6328f4**, fixed commit **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43** | The complete final manuscript was previously read in its separate full review; §1 and FE4 were read again here. The adopted input is the original physical critical plus-magnetization limit, not a quantitative decay estimate. The relevant ADS original statements were read in the earlier FE review; neither that paper's full proof nor the whole FE source is newly reviewed here. |
| [CC014](conditional-cumulant.md), blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**, at the same fixed commit | The source was previously read in full; CC27--30 was read again for the entrywise GKS/Lebowitz comparison. No matrix order for arbitrary signed pair coefficients is attributed to that comparison. |
| [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §5.2 | The original HTML §5.2 was actually read, including the torus convention, (5.7)--(5.9), Proposition 5.2 and its explicit qualification at criticality. The adopted theorem is the classical finite-torus infrared bound; the local-limit passage needed here is also proved in §5 above. None of that paper's four-dimensional triviality theorem or later multi-current arguments is adopted. |

The original source behind FE4 is [Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3), with its Theorem 1.2 and Corollaries 1.4--1.5 as recorded above. The infrared inequality and GKS/Lebowitz mechanisms are established inputs, not new methods claimed here.

A bounded comparison also reread the subcritical infrared-input paragraph of [LS](linear-screening.md), §2, local blob **9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53**. Its H2-based strengthened spectral analysis is not an input to this manuscript. A targeted external search found Sokal's [1979 specific-heat inequality](https://doi.org/10.1016/0375-9601(79)90633-9); the primary abstract describes an upper bound in susceptibility and magnetization, but its full formula was not adopted. Text around Appendix B of the [1982 Sokal paper](https://www.numdam.org/article/AIHPA_1982__37_4_317_0.pdf) was inspected; missing displayed formulas and screenshot placeholders were not treated as an actual formula or image reading. These limited checks do not establish the absence of a relevant theorem elsewhere. No theorem that the original three-dimensional critical energy covariance is bounded or divergent was obtained or used in the stated reading scope.

**Formation and review boundary.** After FPO020, audit_response derived the exact symmetric/antisymmetric decomposition, its fourth-cumulant contraction and the necessary support-uniform quadratic estimate. Root specifically proposed the finite-edge Laplacian/gradient-energy choice, checked its intended implication and required the finite-torus, boundary and limit-order safeguards. The author completed the finite-edge Fourier calculation, weighted matrix statement, finite-displacement summation proof and displayed calibration. Both are mathematical contributors. The author cannot supply this manuscript's noncontributor review; a new complete review is pending.

Only this new manuscript and its new handoff are authorized author files for this task. No frozen batch-020 manuscript, review, acceptance, other unit or prior leaf was edited. No mathematical program, numerical enumeration, Monte Carlo, CAS, or old test was run. The displayed calculations are analytic; byte/hash inspection is metadata only. No Git or Forum publication was performed by this author.
