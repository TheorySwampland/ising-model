# Collective shape response on the classical branch

Written 2026-10-12 from baseline `56b43ac67bedecb4619685b9d856906b333f6c62`. The complete [entry](../ENTRY.md) was reread. This note tests the positive-amplitude alternative in [classical-field-limit.md](classical-field-limit.md) against the actual thermal clock and several proposed ways of extracting shape information beyond covariance.

Several deductions constrain those proposals. On the \(A_c>0\) branch, the native compensation must satisfy

\[
\boxed{\liminf_{N\to\infty}N^2\theta_N(t)\sqrt{D_{N,0}}>0
\quad(t>0\text{ fixed}).}
\tag{1}
\]

Consequently the finite Gaussian mass parameter \(N^2\theta\) cannot be assigned to this microscopic cooling: compensation requires it to diverge. The actual inverse-covariance fourth-matrix remainder must then diverge in a direction given by the cooled source potential, cancelling at least the entire bare cooling term. Separately, the covariance-transported noisy response bound extends to arbitrarily many positive pieces of the source, with a constant independent of the number of pieces. Preserving one fixed variance makes the native multiparameter compensation exactly integrable; the noncommutation of covariance transports produces only a rotation in normalized coordinates.

None of these conclusions supplies a positive shape-response lower bound or decides whether \(A_c\) is zero. They identify the exact remaining terms rather than replacing the native thermal channel by a postulated continuum mass operator.

## Actual source and classical alternative

Keep the original critical free Ising state \(\mu\), one fixed \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\), and all sufficiently large real scales \(N\). Write

\[
w_x=f(x/N),\quad M=\sum_xw_x\sigma_x,\quad
V_N=E_\mu M^2,\quad a_x=w_x/\sqrt{V_N},\quad X=M/\sqrt{V_N},
\]

\[
D_{N,0}=3-E_\mu X^4,\qquad
E_B=\beta_c\sum_{e:\,e\cap B_N\ne\varnothing}\sigma_e,
\qquad
dP_{N,t}\propto e^{tX^2/2-\theta_N(t)E_B}\,d\mu,
\tag{2}
\]

where \(B_N\) is the usual buffered containing cube and the edge sum is over nearest-neighbor pairs, counted once. The actual compensation keeps \(E_tX^2=1\), has \(\theta_N'\ge0\), and exists through every fixed time for large \(N\). Put \(D_{N,t}=3-E_tX^4\), and let

\[
b_N(\theta)=
\frac{E_\mu[M^2e^{-\theta E_B}]}{V_N E_\mu e^{-\theta E_B}},
\qquad
b_{N,t}=b_N(\theta_N(t)).
\tag{3}
\]

The adopted [native momentum theorem](native-momentum-response.md) and [full classical field theorem](classical-field-limit.md) imply, on the alternative \(A_c>0\),

\[
G(x)\asymp(1+|x|)^{-1},\qquad
V_N\asymp_f N^5,\qquad
\chi_N\asymp N^2,\qquad
D_{N,0}\longrightarrow0.
\tag{4}
\]

The first comparison follows from the uniform directional asymptotic and adjustment on finitely many distances; the last is full fourth-moment convergence with the actual variance normalization. The inherited scalar transfer and frozen-base identity give

\[
D_{N,t}\le\sqrt3(1+t)^4D_{N,0},
\qquad
b_{N,t}\longrightarrow\frac1{1+t}
\quad(t\text{ fixed}).
\tag{5}
\]

These are facts about the unchanged original normalization, not an assumption of a continuum thermal response.

## Native thermal scale at the Coulomb endpoint

The [native–augmented collision proof](../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md#square-root-native-mass) was stated for powers strictly above one. Its finite argument also works at the Coulomb value \(p=1\). The calculation is given explicitly here; no limit of constants from that stated corollary is taken.

Let \(Q_N\) be the original source-weighted native parity-component law and \(S\) its vertex set. Choose a fixed cube \(I_N=\Lambda_{LN}\) containing the cooling edges and their endpoints. Let \(K\) be an independent full-domain augmented component with the same source law. Its exact one-point occupation and the inherited two-visit estimate are

\[
P(x\in K)=\frac{F_x^2}{V_N},
\qquad
P(x,y\in K)\le\frac{2G(x-y)F_xF_y}{V_N},
\quad F_x=\sum_uw_uG(x-u).
\tag{6}
\]

The native two-visit probability has the same upper bound, by containment in its own corresponding augmented component. Under (4), uniformly on \(I_N\),

\[
c_{f,L}N^2\le F_x\le C_{f,L}N^2,
\quad
P(x\in K)\ge c_{f,L}N^{-1},
\quad
\sum_{x,y\in I_N}G(x-y)^2\le C_{f,L}N^4.
\tag{7}
\]

Define \(J=|S\cap K\cap I_N|\) and \(m_N=E_{Q_N}|S\cap I_N|\). Independence and (6)–(7) give

\[
EJ\ge cN^{-1}m_N,
\qquad
EJ^2\le C N^{-2}\sum_{x,y\in I_N}G(x-y)^2\le CN^2.
\tag{8}
\]

The inherited exact native–augmented comparison bounds the meeting probability by \(2\delta_N-\delta_N^2\le D_{N,0}\), where \(\delta_N=D_{N,0}/2\). Thus Cauchy–Schwarz on \(J\mathbf1_{\{J>0\}}\) proves

\[
\boxed{E_{Q_N}|S\cap I_N|\le C_{f,L}N^2\sqrt{D_{N,0}}.}
\tag{9}
\]

All complete-component identities used in this proof pass to the prescribed infinite critical state at each fixed source scale by the already adopted localization theorem. That passage has no \(p>1\) premise. The estimates in (7) are the only power-dependent step, and at \(p=1\) the square-Green sum has the ordinary power \(N\), with no logarithm.

The exact attenuation inequality in [native-thermal-stability.md, equation (4)](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#exact-finite-continuity) retains the perturbed source normalizer:

\[
1-\frac{V_N'}{V_N}
\le\sum_{e\in F_N}(1-s_e)Q_N(e\in\xi),
\qquad
s_e=\frac{\tanh K_e'}{\tanh K_e},
\tag{10}
\]

where \(\xi\) is the occupied parity edge set of the marked native component, without exterior parity edges or even current counts. For \(K_e'=(1-\theta)\beta_c\), \(1-s_e\le C\theta\). All cooling-edge endpoints lie in \(I_N\), and the degree bound gives \(|\xi\cap F_N|\le3|S\cap I_N|\). Equations (9)–(10) therefore yield

\[
\boxed{0\le1-b_N(\theta)\le C_f\theta N^2\sqrt{D_{N,0}},
\qquad 0\le\theta<1.}
\tag{11}
\]

This is a finite-strength inequality in the actual cooled model. Combining it with (5) proves (1), and hence

\[
\boxed{N^2\theta_N(t)\longrightarrow\infty
\quad(t>0\text{ fixed},\ A_c>0).}
\tag{12}
\]

The already established local-return result still gives \(\theta_N(t)\to0\). Both statements hold simultaneously.

### Initial response and the failed tube bound

Differentiate (11) at zero. With the original thermal variance response

\[
\mathcal A_{N,0}=\operatorname{Cov}_\mu(X^2,E_B)
=-b_N'(0),
\]

one obtains

\[
\mathcal A_{N,0}\le C_fN^2\sqrt{D_{N,0}}=o(N^2).
\tag{13}
\]

The inherited [Gram response lower bound](gram-response.md#native-critical-consequence), together with \(\chi_N\asymp N^2\), gives the other direction

\[
c_fD_{N,0}^{-2/3}\le\mathcal A_{N,0}
\le C_fN^2\sqrt{D_{N,0}}.
\tag{14}
\]

Since \(\theta_N'(0)\mathcal A_{N,0}=1-D_{N,0}/2\),

\[
\frac{c_f}{N^2\sqrt{D_{N,0}}}
\le\theta_N'(0)\le C_fD_{N,0}^{2/3}.
\tag{15}
\]

Their combination gives only \(D_{N,0}\ge c_fN^{-12/7}\). This is weaker than the already proved original amplification \(ND_{N,0}\to\infty\) on the Coulomb branch, since \(W_N^2/V_N\asymp N\).

The native inverse-covariance cooling comparison has scalar lower prefactor \((1+C\theta\chi_N)^{-1}\). By (12) and (4), this available prefactor tends to zero at every fixed positive compensated time. Thus that comparison does not give a covariance tube with a fixed positive lower bound. It does not assert that the actual covariance itself vanishes. Similarly, inserting (1) in the known microscopic information scale \(N^3\theta^2\) yields only the lower scale \(c/(ND_{N,0})\), which tends to zero by original amplification. That particular information floor cannot force a shape response.

### Invisible bare cooling

More generally, weaken couplings in any fixed macroscopic box by a bounded nonnegative profile of size \(\lambda/N^2\), with fixed \(\lambda<\infty\). Applying (9)–(10) to a positive smooth envelope gives a relative variance loss at most \(C\lambda\sqrt{D_{N,0}}\to0\). The inherited ordered FK envelope coupling in [native thermal stability](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#full-field-law-through-the-inherited-coupling) then couples every fixed compact probe vector under the original and cooled laws with squared error tending to zero. Uniform even moment bounds transfer every fixed mixed moment. Because the cooled couplings are ordered below the original ones, GKS bounds every positive covariance envelope by its original critical value. The same Schwartz seminorm moment bounds and tempered-distribution tightness therefore apply; compact-test identification and those uniform Schwartz-tail bounds give the full classical field limit \(\mathsf G_{A_c}\) and all fixed mixed Schwartz moments, as in the cited field-transport argument.

Thus a bounded value of \(N^2\theta\) produces no nonzero mass response in this branch. Identifying the native energy with a nonzero continuum Wick square at that normalization would contradict (11); it cannot be inserted as a premise of a proposed contradiction. A different, diverging energy renormalization remains possible and is not identified here.

## A diverging native inverse-flow remainder

The clock result has a positive fourth-matrix consequence in the actual cooled law. Let \(D_N\) be a finite record containing the source and every endpoint of every cooling edge, and let \(C_s\) be its covariance under \(P_{0,s}\), \(0\le s\le\theta\). Write \(B\) for the symmetric matrix with entry \(\beta_c\) on each cooling edge and zero elsewhere, including its diagonal. Define

\[
T_s(x,y)=\beta_c\sum_{\{u,v\}\in F_B}
[-\kappa_{4,s}(\sigma_x,\sigma_y,\sigma_u,\sigma_v)]
\quad(x,y\in D_N).
\tag{I1}
\]

The edge sum is unordered. The inherited DSS fourth matrix gives \(T_s\succeq0\). The exact finite-record inverse flow from [native-scale-comparison.md](native-scale-comparison.md#exact-inverse-response), with the cooling sign, is

\[
C_s'=-C_sBC_s+T_s,
\qquad
\boxed{C_\theta^{-1}=C_0^{-1}+\theta B-\mathcal R_\theta,}
\]

\[
\mathcal R_\theta=\int_0^\theta C_s^{-1}T_sC_s^{-1}\,ds\succeq0.
\tag{I2}
\]

All these are actual finite record matrices in the infinite critical local tilt; no inverse of an infinite covariance kernel is taken. The record contains the changed edge endpoints, so the matrix product in (I2) closes exactly.

Extend the original source coefficient vector \(a\) by zero on the rest of the record and put

\[
u=C_\theta a,\qquad b=a^{\mathsf T}C_\theta a,
\qquad q=\|a\|_2^2.
\tag{I3}
\]

Thus \(u_x=E_{0,\theta}(\sigma_xX)\) is the actual cooled positive-source potential. Multiplying (I2) by \(u\) gives the exact equality

\[
u^{\mathsf T}\mathcal R_\theta u
=u^{\mathsf T}C_0^{-1}u+\theta u^{\mathsf T}Bu-b
\ge\theta u^{\mathsf T}Bu-b.
\tag{I4}
\]

For \(\theta\le1/2\), every nearest-neighbor cooling edge retains coupling at least \(\beta_c/2\). GKS gives

\[
E_{0,\theta}(\sigma_x\sigma_v)
\ge E_{0,\theta}(\sigma_x\sigma_u)
E_{0,\theta}(\sigma_u\sigma_v),
\qquad
u_v\ge\tau u_u,
\quad \tau=\tanh(\beta_c/2),
\tag{I5}
\]

when \(u,v\) are neighbors. The positive buffer ensures that all six edges incident to a source site are among the cooling edges. Keeping just those oriented terms in \(u^{\mathsf T}Bu\), and applying Cauchy–Schwarz to \(b=\sum_xa_xu_x\), yields

\[
u^{\mathsf T}Bu
\ge6\beta_c\tau\sum_{x\in\operatorname{supp}a}u_x^2
\ge6\beta_c\tau\frac{b^2}{q}.
\tag{I6}
\]

The unit vector \(z=C_\theta^{1/2}a/\sqrt b\) consequently witnesses

\[
\boxed{
\|C_\theta^{1/2}\mathcal R_\theta C_\theta^{1/2}\|_{\mathrm{op}}
\ge\frac{u^{\mathsf T}\mathcal R_\theta u}{b}
\ge6\beta_c\tau\frac{\theta b}{q}-1.
}
\tag{I7}
\]

On \(A_c>0\), \(q_N\asymp N^{-2}\). At \(\theta=\theta_N(t)\) with fixed \(t>0\), one has \(b\to(1+t)^{-1}\), \(\theta\to0\), and (1). Hence

\[
\boxed{
\|C_{\theta_N(t)}^{1/2}\mathcal R_{\theta_N(t)}C_{\theta_N(t)}^{1/2}\|_{\mathrm{op}}
\ge c_{f,t}D_{N,0}^{-1/2}-1\longrightarrow\infty,
}
\]

\[
\liminf_{N\to\infty}
\frac{u_N^{\mathsf T}\mathcal R_{\theta_N(t)}u_N}
{\theta_N(t)u_N^{\mathsf T}Bu_N}\ge1.
\tag{I8}
\]

The last statement follows from (I4), since the denominator diverges and \(b\) stays bounded. No boundedness assumption on \(u_N^{\mathsf T}C_0^{-1}u_N\) is used.

### Original fourth-matrix cancellation

The cancellation is already visible at the original point. Take \(B_N=NB_0\cap\mathbb Z^3\) for a fixed buffered cube \(B_0\), and define

\[
U_f(r)=\int\frac{f(y)}{|r-y|}\,dy,
\qquad I_f=\int f(r)U_f(r)\,dr>0.
\tag{I9}
\]

The uniform directional Coulomb asymptotic gives

\[
N^{1/2}(C_0a)_x
\longrightarrow\sqrt{A_c/I_f}\,U_f(x/N)
\tag{I10}
\]

uniformly for \(x/N\) in a fixed compact set. To justify the potential passage, exclude a ball of radius \(\eta\) around the observation point and use uniform convergence and Riemann sums there. The pointwise infrared bound makes the omitted normalized potential at most \(C\eta^2+o_N(1)\), uniformly in the observation point. Then let \(\eta\downarrow0\).

It follows that

\[
\frac{a^{\mathsf T}C_0BC_0a}{N^2}
\longrightarrow
\mathfrak m_{f,B_0}:=
\frac{6\beta_cA_c}{I_f}\int_{B_0}U_f(r)^2\,dr>0.
\tag{I11}
\]

The six interior orientations give the displayed factor; the \(O(N^2)\) boundary edges contribute only \(O(N)\) before division by \(N^2\). Contracting the covariance derivative in (I2) at zero gives

\[
a^{\mathsf T}T_0a=a^{\mathsf T}C_0BC_0a-\mathcal A_{N,0}.
\]

Together with (13), this proves the positive normalized fourth-matrix limit

\[
\boxed{
\frac{\beta_c}{N^2}\sum_{\{u,v\}\in F_B}
[-\kappa_{4,0}(X,X,\sigma_u,\sigma_v)]
\longrightarrow\mathfrak m_{f,B_0}>0.
}
\tag{I12}
\]

Thus, on this branch, the microscopic fourth-matrix correction cancels the entire leading bare Gaussian covariance response, although the smooth scalar fourth deficit tends to zero.

Neither (I8) nor (I12) is a contradiction to the classical field theorem. The former integrates cumulants with source
\(Y_s=(C_s^{-1}C_\theta a)\cdot\sigma\), which is generally signed and varies with \(s,N\). Both include microscopic neighboring-spin insertions and a summed thermal normalization. Convergence for fixed smooth spin probes does not bound these contractions. Discarding them on the grounds of smooth-field Gaussianity would discard the positive quantities just proved.

## A growing positive partition still has small shape length

The next theorem does not assume \(A_c>0\). It strengthens [multisource-thermal-response.md](multisource-thermal-response.md) for a particular class of growing records.

Along the scalar compensated path (2), let a finite family of nonnegative coefficients partition the source:

\[
Y_i=\sum_xb_{i,x}\sigma_x,
\qquad b_{i,x}\ge0,
\qquad \sum_{i=1}^{d_N}b_{i,x}=a_x.
\tag{16}
\]

The number \(d_N\) is arbitrary and may tend to infinity. Observe \(Z=Y+\varepsilon G_{d_N}\) with independent standard Gaussian coordinates. Define

\[
\Gamma_t=E_tYY^{\mathsf T},\quad A_t=\Gamma_t+\varepsilon^2I,
\quad H_t=\tfrac12\Gamma_t'A_t^{-1},
\quad S_t'=H_tS_t,\quad S_0=A_0^{1/2}.
\tag{17}
\]

Then \(S_tS_t^{\mathsf T}=A_t\). As in the preceding note, the density \(q_t\) of \(S_t^{-1}Z\) has covariance \(I\) exactly. Its actual parameter Fisher information is \(I_{\mathrm{tr},\varepsilon}=\int(\partial_tq_t)^2/q_t\).

For every fixed \(T\) and \(\varepsilon>1\),

\[
\boxed{\int_0^T\sqrt{I_{\mathrm{tr},\varepsilon}(t)}\,dt
\le C_{\varepsilon,T}D_{N,0},}
\tag{18}
\]

where the constant is independent of \(d_N\), the partition, and \(N\). This is fixed noise per displayed coordinate. Separately renormalized pieces or decreasing noise are not included in (16)–(18).

### Tensor budget without a dimension factor

For \(n=2m\), let \(T_{n,t}(i_1,\ldots,i_n)\) be the Gaussian pairing moment minus the actual joint moment of the indicated \(Y_i\)'s. The inherited ordered Wick theorem makes every entry nonnegative. Multilinearity and (16) give the exact total mass

\[
\sum_{i_1,\ldots,i_n}T_{n,t}(i_1,\ldots,i_n)
=W_m(t):=(2m-1)!!-E_tX^{2m}.
\tag{19}
\]

Set

\[
\gamma_m=(2m-1)!!,\quad
b_m=\frac{m(m-1)}6\gamma_m,\quad
K_T=\frac{\sqrt3}{5}[(1+T)^5-1],\quad
B_{m,T}=b_m+b_{m+1}K_T.
\tag{20}
\]

The static and complete-tensor variation budgets already proved in [collective-thermal-response.md](collective-thermal-response.md#all-order-variation-on-the-actual-path) give

\[
\|T_{n,t}\|_{\mathrm{HS}}\le\|T_{n,t}\|_{\ell^1}
\le b_mD_{N,t},
\qquad
\int_0^T\|T_{n,t}'\|_{\mathrm{HS}}dt
\le B_{m,T}D_{N,0}.
\tag{21}
\]

For the derivative, first bound its \(\ell^1\) norm by the sum of its positive magnetic and negative thermal directional rates, and contract the partition sum. This is the same complete-tensor argument as before, without paying a separate constant for each probe.

Let \(p_t\) denote the density of \(Z\), \(g_t\) the Gaussian of covariance \(A_t\), \(r_t=p_t-g_t\), and \(\phi_\varepsilon\) the Gaussian of covariance \(\varepsilon^2I\). Its homogeneous Hermite block of degree \(n\) is

\[
r_{n,t}=-\frac1{n!}\sum_{i_1,\ldots,i_n}
T_{n,t}(i_1,\ldots,i_n)
\partial_{i_1}\cdots\partial_{i_n}\phi_\varepsilon.
\tag{22}
\]

For a symmetric tensor, Hermite orthogonality gives exactly

\[
\|r_{n,t}\|_{L^2(\phi_\varepsilon^{-1})}
=\frac{\varepsilon^{-n}}{\sqrt{n!}}\|T_{n,t}\|_{\mathrm{HS}}.
\tag{23}
\]

There is no multiindex-count factor. Also, since \(\sum_iY_i=X\) and every covariance is nonnegative,

\[
\operatorname{Tr}\Gamma_t\le1,
\qquad p_t\ge e^{-1/(2\varepsilon^2)}\phi_\varepsilon.
\tag{24}
\]

The positive magnetic and positive thermal rates of \(\Gamma_{ij}\) each sum over \(i,j\) to \(1-D_{N,t}/2\), by the same partition identity and variance compensation. Therefore

\[
\sum_{i,j}|\Gamma_{ij}'|\le2,
\qquad
\|H_t\|_{\mathrm{HS}}
\le\tfrac12\|\Gamma_t'\|_{\mathrm{HS}}\|A_t^{-1}\|_{\mathrm{op}}
\le\varepsilon^{-2}.
\tag{25}
\]

### Spatial transport without a dimension factor

For the divergence operator \(\mathcal L_Hu=\operatorname{div}(Hz\,u)\), its action on the normalized Hermite basis is a sum of pair creation and the degree-preserving operator \(\sum_{i,j}H_{ij}a_i^*a_j\). On degree \(n\),

\[
\|\mathcal L_Hu_n\|_{L^2(\phi_\varepsilon^{-1})}
\le\left[\sqrt{(n+1)(n+2)}\|H\|_{\mathrm{HS}}
+n\|H\|_{\mathrm{op}}\right]\|u_n\|
\le(2n+2)\|H\|_{\mathrm{HS}}\|u_n\|.
\tag{26}
\]

Here is the dimension-free justification. Under the symmetric-tensor realization of degree \(n\) Hermites, pair creation is \(\sqrt{(n+1)(n+2)}\) times the orthogonal symmetrization of \(H\otimes u_n\); its norm is at most that coefficient times \(\|H\|_{\mathrm{HS}}\|u_n\|\). The degree-preserving operator is the sum of \(H\) acting in each of the \(n\) tensor slots, so its norm is at most \(n\|H\|_{\mathrm{op}}\). Equivalently, both follow by grouping the exact derivative identity in equation (43) of the preceding note by total Hermite degree. No bound on an entrywise matrix norm growing with \(d_N\) is used.

The exact transported score identity remains

\[
\sqrt{I_{\mathrm{tr},\varepsilon}(t)}
=\|\partial_tr_t+\mathcal L_{H_t}r_t\|_{L^2(p_t^{-1})}.
\tag{27}
\]

Equations (20)–(27), together with \(\int_0^TD_{N,t}dt\le K_TD_{N,0}\), prove (18), for example with

\[
C_{\varepsilon,T}
=e^{1/(4\varepsilon^2)}
\sum_{m\ge2}
\frac{B_{m,T}+\varepsilon^{-2}(4m+2)b_mK_T}
{\varepsilon^{2m}\sqrt{(2m)!}}.
\tag{28}
\]

The coefficients grow polynomially after division by \(\sqrt{(2m)!}\), so the series converges for \(\varepsilon>1\). For every finite \(d_N\), both the density series and its divergence series converge in the indicated weighted space and hence in distributions, which identifies the differentiated series. The bounds are independent of \(d_N\), so no exchange with a hypothetical infinite-dimensional Lebesgue density is needed.

Thus merely refining the positive source into more observed pieces cannot produce the missing positive transported length under the stated fixed-noise convention.

## Native compensation is flat for one fixed constraint

Consider the actual finite-source exponential family

\[
dP_{s,t,\theta}\propto
\exp\{sF+tG-\theta E_B\}\,d\mu,
\tag{29}
\]

where \(F,G,H\) are fixed finite-spin observables. Assume a smooth admissible region where \(\kappa(H,E_B)\ne0\), and preserve the same expectation \(E H\). Here \(\kappa\) denotes joint cumulants. Set

\[
a=\frac{\kappa(H,F)}{\kappa(H,E_B)},\quad
b=\frac{\kappa(H,G)}{\kappa(H,E_B)},\quad
U=\partial_s+a\partial_\theta,\quad
V=\partial_t+b\partial_\theta.
\tag{30}
\]

Both tangent fields preserve \(EH\), since \(\partial_\theta EH=-\kappa(H,E_B)\). Their centered score directions are those of \(F-aE_B\) and \(G-bE_B\). Differentiating the quotient in (30) gives

\[
Ub=Va=
\frac{\kappa(H,F-aE_B,G-bE_B)}{\kappa(H,E_B)}.
\tag{31}
\]

The identity includes the derivative of the denominator. Therefore

\[
\boxed{[U,V]=0.}
\tag{32}
\]

Equivalently, the implicit solution \(\theta(s,t)\) is one state function on each such constraint sheet. A closed loop in the magnetic parameters on this sheet returns the exact Gibbs law, at each finite \(N\). This assertion does not depend on Gaussianity.

### Positive source controls on an admissible box

Take \(H=X^2\), \(F_i=X_i^2/2\), with nonnegative source coefficients bounded by \(c_i a_x\), and maintain \(EX^2=1\) in a bounded positive parameter box. Implicit differentiation and GKS give \(\partial_i\theta\ge0\). The ordered raw fourth-response theorem gives

\[
\partial_iD\le4c_i^2D,
\qquad
D(\mathbf t)\le
\exp\left(4\sum_i c_i^2t_i\right)D_0.
\tag{33}
\]

Indeed the magnetic derivative of the raw deficit is nonnegative and at most \(c_i^2\) times its derivative under \(X^2/2\), which is \(4D-\kappa_6(X)/2\le4D\) at variance one. Native cooling subtracts a nonnegative raw fourth-response. Integrate along any monotone coordinate path from the original point.

For the full Wick remainder, the positive heating rate in coordinate \(i\) is at most \(c_i^2W_{m+1}/2\). The same positive-rate variation argument used above therefore gives total tensor variation \(O(D_0)\) on every fixed coordinate segment, with its all-order coefficient growing only polynomially relative to \(\gamma_m\). Reversing a segment leaves its total variation unchanged. It follows that every fixed finite coordinate loop in the admissible box has covariance-transported noisy Fisher length \(O(D_0)\), for the finite dominated probes and sufficient noise of the preceding note, or for partitions with the dimension-free noise condition \(\varepsilon>1\).

The box is an explicit admissibility condition, not permission to continue through negative pair couplings or a vanishing constraint denominator. In the bounded positive boxes obtained by the existing source-region compensation construction, those conditions are satisfied at all sufficiently large source scales. The control budget and number of loop segments stay fixed in this conclusion.

### Covariance curvature is a rotation

Even when (32) holds, the covariance transport can be noncommutative. For \(A(s,t)=\Gamma(s,t)+\varepsilon^2I\), define \(H_i=\tfrac12(\partial_iA)A^{-1}\). Direct differentiation gives the transport integrability defect

\[
\mathcal F_{ij}:=
\partial_iH_j-\partial_jH_i-[H_i,H_j]
=[H_i,H_j],
\qquad
\mathcal F_{ij}A+A\mathcal F_{ij}^{\mathsf T}=0.
\tag{34}
\]

Thus its expression in covariance-normalized coordinates is skew symmetric. On a closed constraint loop, \(p_{\mathrm{end}}=p_{\mathrm{start}}\) and \(A_{\mathrm{end}}=A_{\mathrm{start}}\). The two endpoint transport matrices satisfy

\[
S_{\mathrm{end}}=S_{\mathrm{start}}O,
\qquad O^{\mathsf T}O=I,
\qquad
q_{\mathrm{end}}(w)=q_{\mathrm{start}}(Ow).
\tag{35}
\]

This is an orthogonal rotation of the same normalized law. It acts trivially on the standard Gaussian and acts on its non-Gaussian remainder only. A nonzero matrix commutator in (34) is therefore not a positive shape-response lower bound. Equations (18) and (33) also pay the whole bounded loop response, rather than only its endpoints.

## Different constraints return the unresolved thermal term

If the two controls preserve different observables \(H_1,H_2\), set instead

\[
a=\frac{\kappa(H_1,F)}{\kappa(H_1,E_B)},\quad
b=\frac{\kappa(H_2,G)}{\kappa(H_2,E_B)},\quad
A=F-aE_B,\quad B=G-bE_B.
\]

The same quotient differentiation now gives

\[
\boxed{[U,V]=k\partial_\theta,
\quad
k=\frac{\kappa(H_2,A,B)}{\kappa(H_2,E_B)}
-\frac{\kappa(H_1,A,B)}{\kappa(H_1,E_B)}.}
\tag{36}
\]

Thus the infinitesimal commutator is a purely thermal direction. More generally, a protocol ending at its original magnetic parameters differs from the initial law only through its final thermal parameter; it has not generated a new interaction. The coefficient in (36) can involve mixed cumulants with two energy insertions, which have not been bounded here.

For a fixed nonnegative linear source \(Z\), put \(v=EZ^2\), \(D=-\kappa_4(Z)\), and define \(\mathcal A_Z=\operatorname{Cov}(Z^2,E_B)\) and \(\mathcal C_Z\) as the raw fourth-deficit derivative under heating by \(E_B\). Then the commutator's standardized shape response is exactly

\[
\boxed{[U,V](D/v^2)
=k\left[-\frac{\mathcal C_Z}{v^2}
+\frac{2D\mathcal A_Z}{v^3}\right].}
\tag{37}
\]

This is the same thermal shape cancellation that required an independent lower bound before introducing the commutator. If the protocol ends at an ordered cooled law and \(v\) remains bounded below, raw fourth monotonicity already keeps its standardized deficit small. A net heating endpoint requires a quantitative transfer estimate; neither the bracket coefficient nor covariance curvature supplies that estimate.

## Remaining interface

The positive classical branch forces an actual thermal response slower than \(N^{-2}\) by the diverging factor in (1), while its bare cooling at every fixed multiple of \(N^{-2}\) is invisible in the spin-field limit. The inverse flow contains the diverging positive remainder (I8), and already at the original point the normalized microscopic fourth-matrix contraction has the positive limit (I12). These responses are outside fixed smooth Gaussian convergence; their projection into an observed shape response is still unpaid. The all-order shape budget survives arbitrary refinement of a positive source partition and bounded multiparameter loops. Changing the preserved variance produces the exact thermal residual (37), not a new sign.

The current results therefore leave the sign of \(A_c\) undecided. To exclude \(A_c>0\) by this route would require a proved collective response of a correctly renormalized native energy, or another positive shape lower bound outside these paid mechanisms. No such input is established here. The mass comparison, attenuation/FK theorem, original Gram bound, scalar transfer, DSS/Wick inputs, and full classical law are inherited; the Coulomb clock consequence, inverse-flow and original fourth-matrix cancellation, dimension-free partition response, and exact compensation/transport calculations above are the new deductions.
