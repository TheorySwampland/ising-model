# Gaussian overlap observation and response curvature

Written 2026-10-02. Full sitewise Gaussian observations preserve the conditional overlap-color inequality. Their continuous response integrates to the fourth defect and has a negative initial slope controlled by the bubble sum. Its initial curvature is nonnegative and is also bounded at the bubble scale. A uniform continuation through an interval of that scale remains unproved. On the hypothetical selected Coulomb branch, the exact response must collapse despite both initial derivative bounds; its rescaled third derivative must become arbitrarily negative somewhere in every fixed initial interval.

This observation contains one noisy coordinate for every site in the observation set. It is different from the fixed scalar observation in the [replica-overlap channel](replica-overlap-channel.md). None of the conditional inequalities below is asserted after an arbitrary coarsening.

The later [continuum information theorem](continuum-overlap-information.md) controls the entire noisy product observation for independent Coulomb Gaussian fields. Its even and odd prediction variances have orders \(\tau^2\) and \(\tau\). Combining that theorem with the microscopic identities below proves a necessary positive excess of microscopic even-target prediction variance on the hypothetical selector. It does not identify the full microscopic experiment with the continuum one or exclude the branch.

The [path information theorem](overlap-path-information.md) proves a universal inverse-bubble even-information upper bound for path observations, using an arbitrary-target comparison of binary symmetric channels with perfect random reveals. The [full source occupation theorem](current-source-occupation.md) separately controls source-component potential tails on the actual quadratic selector and identifies the exact retained deleted-background likelihood. Neither result supplies the required positive-time estimate for full cubic-lattice observation.

## Finite observation

Take a finite free ferromagnetic Ising graph at zero field, independent replicas \(\sigma,\sigma'\), and nonnegative weights \(w_x\). Put

\[
\begin{gathered}
\rho_x=\sigma_x\sigma'_x,\quad M=\sum_xw_x\sigma_x,\quad M'=\sum_xw_x\sigma'_x,\\
A=(M+M')^2/4,\qquad B=(M-M')^2/4,\\
F_z=\mathbb E[M\sigma_z],\quad G_{zu}=\mathbb E[\sigma_z\sigma_u],\quad
K_{zu}=\operatorname{Cov}(M^2,\sigma_z\sigma_u).
\end{gathered}
\tag{1}
\]

Fix \(D\subset V\). With mutually independent standard Brownian motions, independent of the replicas, observe

\[
Y_z(t)=t\rho_z+W_z^{\mathrm{obs}}(t),\qquad z\in D.
\tag{2}
\]

At each positive time this is equivalent to observing \(\sqrt t\,\rho_z+Z_z\) at every site. The complete observation path through time \(t\) has the same posterior for the replicas as its endpoint \(Y(t)\). Write \(\langle\cdot\rangle_t\) for that posterior. Its density relative to the original two-replica law is proportional to \(\exp(\sum_{z\in D}Y_z(t)\rho_z)\); the quadratic likelihood term is the constant \(-t|D|/2\).

The [overlap-color law](overlap-reveal-response.md#conditional-fkg-for-overlap-colors) is log-supermodular. Unary exponential tilts preserve this property. Given all colors, the two rotated spin systems remain independent, while their squared-probe conditional means are increasing and decreasing, respectively. Consequently, almost surely,

\[
\operatorname{Cov}_t(A,B)\le0,\qquad
c_{A,z}(t):=\operatorname{Cov}_t(A,\rho_z)\ge0,\qquad
c_{B,z}(t):=\operatorname{Cov}_t(B,\rho_z)\le0.
\tag{3}
\]

Define the nonnegative response

\[
S_D(t)=-\sum_{z\in D}\mathbb E[c_{A,z}(t)c_{B,z}(t)].
\tag{4}
\]

All expectations include the observation noise. The innovation processes \(dI_z=dY_z-\langle\rho_z\rangle_tdt\) are standard Brownian motions in the observation filtration. For any bounded function \(T\) of the replicas, finite-state Bayes filtering gives

\[
d\langle T\rangle_t=\sum_{z\in D}\operatorname{Cov}_t(T,\rho_z)\,dI_z.
\tag{5}
\]

The finite observed marginal and bounded probe make these annealed response functions \(C^\infty\) for \(t\ge0\), with right derivatives at zero. One way to see the endpoint regularity is to use the Gaussian heat kernel in the natural variable \(Y\): the finite exponential sums defining posterior moments have a strictly positive denominator on real arguments, and every posterior cumulant of the bounded variables is bounded. Repeated Itô differentiation therefore produces bounded finite sums of conditional cumulants, giving continuous one-sided derivatives of every fixed order.

Thus the derivative of \(\operatorname{Cov}(\langle A\rangle_t,\langle B\rangle_t)\) is \(-S_D(t)\). Total covariance, (3), and \(\operatorname{Cov}(A,B)=\kappa_4(M)/8\) give

\[
\boxed{\quad
-\kappa_4(M)\ge8\int_0^T S_D(t)\,dt,\qquad T\ge0.
\quad}
\tag{6}
\]

If \(D=V\), equality holds as \(T\to\infty\): the observations recover every color, and the conditional covariance of \(A,B\) given those colors is zero. This is a full microscopic observation identity, not a finite-dimensional limiting-channel assertion.

## Initial slope

Let \(\kappa_t\) denote posterior joint cumulants. Itô's formula applied to (5) gives, for bounded \(U,V\),

\[
d\operatorname{Cov}_t(U,V)
=\sum_{u\in D}\kappa_t(U,V,\rho_u)\,dI_u
-\sum_{u\in D}\operatorname{Cov}_t(U,\rho_u)
\operatorname{Cov}_t(V,\rho_u)\,dt.
\tag{7}
\]

Using (7) on each product in (4), and writing \(C_{zu}(t)=\operatorname{Cov}_t(\rho_z,\rho_u)\), yields the exact positive-time formula

\[
\begin{aligned}
S_D'(t)=\sum_{z,u\in D}\mathbb E\bigl[
&-\kappa_t(A,\rho_z,\rho_u)\kappa_t(B,\rho_z,\rho_u)\\
&+c_{A,u}(t)C_{zu}(t)c_{B,z}(t)
+c_{B,u}(t)C_{zu}(t)c_{A,z}(t)\bigr].
\end{aligned}
\tag{8}
\]

At zero time, replica expansion gives

\[
c_{A,z}(0)=F_z^2/2,\quad c_{B,z}(0)=-F_z^2/2,
\quad C_{zu}(0)=G_{zu}^2,
\quad \kappa_0(A,\rho_z,\rho_u)=\kappa_0(B,\rho_z,\rho_u)=G_{zu}K_{zu}/2.
\tag{9}
\]

These formulas include \(z=u\), where \(G_{zz}=1\) and \(K_{zz}=0\). Therefore

\[
\boxed{\quad
S_D(0)=\frac14\sum_{z\in D}F_z^4,\qquad
S_D'(0)=-\sum_{z,u\in D}G_{zu}^2
\left(\frac12F_z^2F_u^2+\frac14K_{zu}^2\right).
\quad}
\tag{10}
\]

Set \(\mathcal B_D=\max_{z\in D}\sum_{u\in D}G_{zu}^2\). The Griffiths and Lebowitz inequalities give \(0\le K_{zu}\le2F_zF_u\). Using \(2F_z^2F_u^2\le F_z^4+F_u^4\) in (10) proves

\[
\boxed{\qquad -6\mathcal B_DS_D(0)\le S_D'(0)\le0.\qquad}
\tag{11}
\]

There is no finite-energy denominator. Equation (8) does not prove the same bound at positive time: posterior third cumulants no longer have the common zero-time form in (9).

## Initial curvature

Put \(E=A+B=(M^2+M'^2)/2\), \(O=A-B=MM'\), and \(V_T(t)=\operatorname{Var}(\langle T\rangle_t)\). Then

\[
S_D(t)=\frac14\bigl(V_O'(t)-V_E'(t)\bigr).
\tag{12}
\]

For a general target \(T\), abbreviate

\[
\begin{gathered}
c_i=\kappa_t(T,\rho_i),\quad K^T_{ij}=\kappa_t(T,\rho_i,\rho_j),\quad
L^T_{ijk}=\kappa_t(T,\rho_i,\rho_j,\rho_k),\\
C_{ij}=\kappa_t(\rho_i,\rho_j),\qquad
H_{ijk}=\kappa_t(\rho_i,\rho_j,\rho_k).
\end{gathered}
\tag{13}
\]

All indices in this section range over \(D\). The matrices are symmetric; norms of tensors are sums of squared entries. Differentiating (5) twice more gives

\[
\boxed{
V_T'''(t)=\mathbb E\left[
\|L^T\|^2-6\operatorname{Tr}((K^T)^2C)
-6\sum_{i,j,k}c_kH_{ijk}K^T_{ij}
+6c^{\mathsf T}C^2c
\right].
}
\tag{14}
\]

For a direct verification, (7) gives \(V_T''=\mathbb E[\|K^T\|^2-2c^{\mathsf T}Cc]\). The drift of \(K^T_{ij}\) is \(-\sum_k(c_kH_{ijk}+C_{ik}K^T_{jk}+C_{jk}K^T_{ik})\), and its diffusion coefficient is \(L^T_{ijk}\). Hence the derivative of \(\mathbb E\|K^T\|^2\) is \(\mathbb E[\|L^T\|^2-2cHK^T-4\operatorname{Tr}((K^T)^2C)]\). The derivative of \(\mathbb E[c^{\mathsf T}Cc]\) is \(\mathbb E[-3c^{\mathsf T}C^2c+\operatorname{Tr}((K^T)^2C)+2cHK^T]\). Combining these identities proves (14).

At zero time, global color inversion makes \(E\) even and \(O\) odd. Thus \(c^E=L^E=K^O=H=0\). Write

\[
f_i=F_i^2,\qquad C_{ij}=G_{ij}^2,\qquad J_{ij}=G_{ij}K_{ij},\qquad
Q_{ijk}=\kappa_0(O,\rho_i,\rho_j,\rho_k).
\tag{15}
\]

Equations (12)–(14) prove the exact identity

\[
\boxed{\quad
S_D''(0)=\frac14\left[\|Q\|^2+6f^{\mathsf T}C^2f+6\operatorname{Tr}(J^2C)\right]\ge0.
\quad}
\tag{16}
\]

The last trace is nonnegative because \(C\) is a covariance matrix and \(\operatorname{Tr}(J^2C)=\operatorname{Tr}(JCJ)\). The nonnegative initial curvature follows from parity for this difference of prediction variances; it does not establish convexity at positive times.

There is also a uniform upper bound. Put \(a=F_iG_{jk}\), \(b=F_jG_{ik}\), \(c=F_kG_{ij}\), and \(W=\mathbb E[M\sigma_i\sigma_j\sigma_k]\). The four-spin switching identity, summed with the nonnegative probe weights, gives

\[
0\le U:=a+b+c-W\le2\min(a,b,c),\qquad
Q_{ijk}=W^2-a^2-b^2-c^2.
\tag{17}
\]

The switching bound includes repeated labels. The endpoints of the displayed interval for \(U\) show \(|Q_{ijk}|\le2(ab+ac+bc)\). Cauchy–Schwarz and symmetry of the three indices consequently give

\[
\|Q\|^2\le36f^{\mathsf T}C^2f
\le36\mathcal B_D^2\sum_iF_i^4.
\tag{18}
\]

For the trace term, \(0\le J_{ij}\le2F_iF_jG_{ij}\), so

\[
\operatorname{Tr}(J^2C)
\le4\sum_{i,j,k}F_iF_j^2F_kG_{ij}G_{jk}G_{ki}^2
\le4\mathcal B_D^2\sum_iF_i^4.
\tag{19}
\]

For the second inequality, use \(F_iF_k\le(F_i^2+F_k^2)/2\), exchange \(i,k\) in one term, and then use \(F_i^2F_j^2\le(F_i^4+F_j^4)/2\). The coefficient of a fixed \(F_i^4\) is bounded by \(\sum_kG_{ki}^2\sum_jG_{ij}G_{jk}\le\mathcal B_D^2\). The coefficient of a fixed \(F_j^4\) is \(g_j^{\mathsf T}Cg_j\le\mathcal B_D\|g_j\|_2^2\le\mathcal B_D^2\), where \((g_j)_i=G_{ij}\). Here the spectral norm of the symmetric nonnegative matrix \(C\) is at most its maximum row sum \(\mathcal B_D\).

Substituting (18)–(19) into (16) gives

\[
\boxed{\qquad 0\le S_D''(0)\le66\mathcal B_D^2S_D(0).\qquad}
\tag{20}
\]

This is a second derivative at zero. Neither (14) nor the proof of (20) controls the third derivative on a growing observation set at positive time.

## Positive source likelihood

The [positive current construction](overlap-pin-current.md#the-two-source-experiments) also applies to this channel. For a current union \(n\), let its components be \(C\), and set \(y_C=\sum_{z\in C\cap D}y_z\). Relative to the reference Gaussian law \(N(0,tI_D)\), the observation likelihood after fair component coloring is

\[
\ell_{n,t}(y)=e^{-t|D|/2}\prod_C\cosh(y_C).
\tag{21}
\]

In the two source-color experiments, replace the \(\cosh(y_C)\) factor on the marked source component by \(e^{y_C}\) or \(e^{-y_C}\). All weights are positive. Their average describes the changed source geometry; their difference describes the forced source color. The posterior source identities and the difference between odd source-color information and even source-geometry information follow exactly as in the pin calculation, with integration over the Gaussian reference replacing summation over pin patterns. Positivity of (21) alone does not bound that cancellation uniformly in \(t\mathcal B_D\).

## Selected Coulomb branch

Use the normalized broad probe \(M_N\), observation cube \(D_N\), and bubble \(B_N\) from [the revelation note](overlap-reveal-response.md#infinite-volume-normalization-and-a-sufficient-estimate). At each fixed \(N\), finite free-box exhaustion passes (6), (10), (11), and (20) to the prescribed critical state. Indeed, the observed color set and the probe support are finite. Bayes numerators are finite sums over their patterns, the likelihood is positive, and the squared probes are bounded at fixed \(N\); bounded conditional moments and Gaussian tails justify passing the observation integrals. No convergence of the auxiliary current geometry is required.

Call the resulting response \(S_N(t)\). On the actual quadratic selector,

\[
S_N(0)\ge c\frac{\chi_N^2}{N^3},\qquad
B_N\asymp\frac{\chi_N^2}{N^3},\qquad
-\kappa_4(M_N)\longrightarrow0.
\tag{22}
\]

The observation-cube row sum satisfies \(\mathcal B_{D_N}\le B_N\), so (11) and (20) apply with \(B_N\) on their right sides.

Thus, with \(r_N(s)=S_N(s/B_N)/S_N(0)\), for every fixed \(\alpha>0\),

\[
\int_0^\alpha r_N(s)\,ds\longrightarrow0,\qquad
r_N\ge0,\qquad r_N(0)=1,\qquad
-6\le r_N'(0)\le0,\qquad 0\le r_N''(0)\le66.
\tag{23}
\]

Consequently,

\[
\boxed{\qquad
\min_{0\le s\le\alpha}r_N'''(s)\longrightarrow-\infty
\quad\text{for every fixed }\alpha>0.
\qquad}
\tag{24}
\]

Otherwise a subsequence would have \(r_N'''\ge-K\) on such an interval. Taylor's formula and the initial signs in (23) would imply \(r_N(s)\ge1-6s-Ks^3/6\), which is positive on a fixed initial interval and contradicts (23). In particular, convexity of \(S_N\), or a uniform lower bound on its rescaled third derivative over an inverse-bubble interval, would exclude the quadratic branch. Neither assertion is proved here.

## A limitation of global convexity

Global convexity of \(S_D(t)\) cannot hold for every finite free ferromagnetic graph and nonnegative probe. The following growing-star argument also rules out universal monotonic decrease of \(S_D\). It does not give a counterexample on the prescribed nearest-neighbor critical lattice, or at times uniformly bounded by a constant times the inverse bubble.

Take a star with center \(0\) and \(m\) leaves, equal edge coupling \(\beta\), and \(u=\tanh\beta\in(0,1)\). Independent edge-spin increments on a tree show that its overlap field has a fair center and conditionally independent leaves with

\[
\mathbb E[\rho_j\mid\rho_0]=r\rho_0,\qquad r=u^2,
\qquad \mathcal B_{V}=1+mr.
\tag{25}
\]

The center has the maximum row sum because a leaf row sum is \(1+r+(m-1)r^2\). Use the single-spin probe \(M=\sigma_1\) and observe every vertex. Then \(A=(1+\rho_1)/2\), \(B=(1-\rho_1)/2\), and \(S_m(t)=V_m'(t)/4\), where \(V_m(t)=\mathbb E[\langle\rho_1\rangle_t^2]\).

Couple the stars by adding leaves. At each fixed \(t>0\), the observations at leaves \(j\ge2\) are conditionally independent and identically distributed given \(\rho_0\), with mean \(tr\rho_0\). Their empirical mean identifies \(\rho_0\) almost surely. Conditional on the center, these additional observations are independent of \((\rho_1,Y_1(t))\). The \(L^2\) martingale convergence theorem therefore gives

\[
V_m(t)\longrightarrow v_r(t):=
\mathbb E_r\left[\mathbb E_r[X\mid tX+W(t)]^2\right],\qquad t>0,
\tag{26}
\]

where \(X\in\{-1,1\}\) has mean \(r\) and \(W\) is independent standard Brownian motion. The negative-center case contributes the same second moment by sign symmetry. No exchange of differentiation with the growing-star limit is used.

For this scalar experiment, put \(q_t=\mathbb E_r[X\mid tX+W(t)]\). Its filtering equation is \(dq_t=(1-q_t^2)dI_t\). Applying Itô's formula to \(q_t^2\) and then to \((1-q_t^2)^2\) gives

\[
v_r''(0)=(1-r^2)^2(6r^2-2)>0
\quad\text{if }r^2>1/3.
\tag{27}
\]

For example, \(u=4/5\) satisfies this condition. Continuity makes \(v_r\) strictly convex on a sufficiently small positive interval. A strict three-point violation of concavity there passes, by (26), to \(V_m\) for every sufficiently large finite \(m\). Thus some \(V_m''\), and hence some \(S_m'\), is positive.

On the other hand, each \(S_m\) is nonnegative and \(\int_0^\infty S_m(t)\,dt=1/4\), since \(V_m(0)=0\) and complete observation eventually recovers \(\rho_1\). A differentiable convex nonnegative integrable function cannot have a positive derivative. Consequently these finite-star responses are not globally convex. Their vertex degree grows with \(m\); the times used in the strict three-point comparison stay positive as \(m\to\infty\), whereas \(\mathcal B_V^{-1}\to0\). The argument leaves stability on an initial inverse-bubble interval open.

## Review

Three independent complete written reviews passed equations (1)–(24), including the posterior-cumulant drift, the tensor constants 36 and 4 giving the curvature bound 66, the full-observation FKG restriction, the positive current likelihood, free-box exhaustion, and the third-derivative collapse constraint. Separate derivation checks also passed the initial slope and curvature identities. A further complete review passed the growing-star limitation (25)–(27), the endpoint smoothness explanation, and the explicit observation-cube row-sum comparison. The required estimate over an inverse-bubble interval remains open.
