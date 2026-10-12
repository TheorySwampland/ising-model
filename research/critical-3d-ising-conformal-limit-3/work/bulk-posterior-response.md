# The complete bulk posterior at every fixed strength

Date: 2026-10-12, from batch baseline `63a39a23`. The [entry](../ENTRY.md) was read in full. This note removes the small-strength restriction from the actual classical bulk-record theorem in [bulk-observation-response.md](bulk-observation-response.md). At each fixed finite strength, the complete native record converges relative to one fixed covariance-matched Gaussian reference in an \(L^r\) norm with \(r>1\). It also converges in a white-reference \(L^p\) norm for some \(p>1\), both relative entropies against the complete limiting record tend to zero, and the random posterior of every fixed finite classical source vector converges in every expected Wasserstein distance.

The strength remains fixed before the lattice limit. This is not a growing-strength estimate, an energy reconstruction theorem, or a selection of \(A_c>0\) versus \(A_c=0\).

## Provenance

All-strength covariance-matched continuation is inherited. The finite native cubic budget, positive Rényi estimate, Sobolev estimate, exact Mehler relation, and backward continuation are proved in [matched-sobolev-audit.md](../../critical-3d-ising-conformal-limit-2/msg/matched-sobolev-audit.md). The predecessor [bulk Hessian theorem](../../critical-3d-ising-conformal-limit-2/msg/bulk-hessian-control.md) already obtains all fixed finite strengths on its hypothetical strict-power Gaussian branch. Its [auxiliary-source argument](../../critical-3d-ising-conformal-limit-2/msg/source-filtering-anchor.md) already proves conditional-mean convergence by appending a native diagonal record.

The present use is the actual \(p=1\) classical endpoint, with the full real-scale theorem rather than a hypothetical Gaussian branch. The small-strength anchor is the complete white-space theorem in [bulk-observation-response.md](bulk-observation-response.md), including its inherited replica-overlap mechanism. No new all-degree Hessian estimate is needed. The additions are the continuation of that actual endpoint, its fixed common matched reference and white \(L^p\) consequence, and the full random-posterior upgrade obtained by removing auxiliary readout noise only after taking the lattice limit. The final section adds a direct positive/inverse white-density estimate through the exact Bayes innovation under both measures; it pays bidirectional entropy convergence without a Gaussian-limit assumption in the finite estimate.

## Unchanged experiment

Retain the bounded box \(D\), cell basis \(e_{N,x}=N^{3/2}\mathbf1_{Q_{N,x}}\), cell field \(\varphi_N=N^{1/2}\sigma_x\), and common white space \((\Omega,\gamma,W)\) from the preceding note. For every fixed \(0\le\theta<\infty\), the actual record is

\[
Y_{N,x}=\frac{\sqrt\theta}{N}\sigma_x+\xi_x,
\qquad x\in D_N.
\tag{1}
\]

Every microscopic coordinate is retained. Its common-white density is exactly

\[
L_{N,\theta}(W)
=E_\mu\exp\left\{
\sqrt\theta W(\varphi_N)-\frac{\theta|D_N|}{2N^2}
\right\}.
\tag{2}
\]

The original finite source vector and magnetic normalizer remain

\[
U_{N,i}=N^{-5/2}\sum_x f_i(x/N)\sigma_x,
\qquad
Z_N(t)=E_\mu e^{t\cdot U_N},
\qquad
d\mu_{N,t}=Z_N(t)^{-1}e^{t\cdot U_N}d\mu.
\tag{3}
\]

The tests are real, smooth, compactly supported, and need not be supported in \(D\). Write \(P_{N,\theta}=L_{N,\theta}\gamma\), and let \(P_{N,\theta,t}\) denote the output under (3).

On \(A_c>0\), let \(C\) be the Coulomb covariance operator on \(L^2(D)\), with kernel \(A_c/|x-y|\). Use

\[
C_N=\operatorname{Cov}(\varphi_N),\qquad
\|C_N-C\|_{\mathrm{HS}}\longrightarrow0,
\qquad
B_\theta=I+\theta C,
\qquad K_\theta=\theta C B_\theta^{-1}.
\tag{4}
\]

For the source vector, retain

\[
V_{ij}=\mathcal C(f_i,f_j),\qquad
u_i(x)=A_c\int\frac{f_i(y)}{|x-y|}\,dy\quad(x\in D),
\]

\[
m_{\theta,i}(W)=\sqrt\theta W(B_\theta^{-1}u_i),\qquad
(V_\theta)_{ij}=V_{ij}-\theta\langle u_i,B_\theta^{-1}u_j\rangle.
\tag{5}
\]

## Common Gaussian reference

At every finite strength the limiting Gaussian output \(Q_\theta\) is equivalent to white noise. Its normalized density is

\[
q_\theta(W)
=\det\nolimits_2(I-K_\theta)^{1/2}
\exp\{\tfrac12:WK_\theta W:\}.
\tag{6}
\]

Equivalently,

\[
q_\theta(W)
=\det\nolimits_2(I+\theta C)^{-1/2}
\exp\left\{
\tfrac12:WK_\theta W:
-\tfrac12\operatorname{Tr}[\theta^2C^2B_\theta^{-1}]
\right\}.
\tag{7}
\]

The trace correction is unchanged. Since \(\|K_\theta\|<1\), finite eigenprojections define a density martingale with a moment strictly above one. More explicitly, whenever

\[
1<p<1+(\theta\|C\|)^{-1},
\tag{8}
\]

with no upper restriction when \(\theta C=0\), direct Gaussian integration gives

\[
E_\gamma q_\theta^p
=\det\nolimits_2(I+\theta C)^{-(p-1)/2}
\det\nolimits_2(I-(p-1)\theta C)^{-1/2}<\infty.
\tag{9}
\]

The linear trace terms cancel in this product. Equation (9) pays normalization of (6) at every finite \(\theta\); \(q_\theta\) need not belong to white \(L^2\).

There is an exponent \(r_\theta>1\), independent of \(N\), for which

\[
\boxed{
\left\|\frac{dP_{N,\theta}}{dQ_\theta}-1\right\|_{L^{r_\theta}(Q_\theta)}
\longrightarrow0.
}
\tag{10}
\]

Consequently, for some \(p_\theta>1\),

\[
\boxed{
\|L_{N,\theta}-q_\theta\|_{L^{p_\theta}(\gamma)}
\longrightarrow0.
}
\tag{11}
\]

No optimal exponent is asserted. In particular, (11) does not assert white \(L^2\) convergence beyond its actual spectral threshold.

### Native continuation

Fix \(\theta>0\), absorb it into the signal \(X_N=\sqrt\theta\varphi_N\), and write

\[
K_N=\theta C_N,\qquad
R_{N,s}=I+sK_N,\qquad
Q_{N,s}=N(0,R_{N,s}).
\tag{12}
\]

These Gaussian laws are understood on the common white cylinder space, with unchanged independent white coordinates outside the finite cell span. Let \(h_{N,s}\) be the likelihood of \(\sqrt{s}X_N+W\) relative to \(Q_{N,s}\), expressed in its whitened coordinates.

The only uniform matrix budgets needed by the inherited continuation theorem are available directly from (4):

\[
\sup_N\|K_N\|<\infty,\qquad
\sup_N\operatorname{Tr}K_N^3
\le\sup_N\|K_N\|\|K_N\|_{\mathrm{HS}}^2<\infty.
\tag{13}
\]

At fixed \(N\), the actual posterior remains a ferromagnetic Ising law in signed site fields because \(\|X_N\|^2\) is deterministic. The finite native theorem therefore supplies, with one \(a>1\), uniform matched Rényi and \(W^{1,a}\) bounds for \(h_{N,s}\) at each of the finitely many fixed strengths used below. Hidden spins cause no change; fixed-support free-volume exhaustion is taken before the scale limit.

Choose one \(0<r<1\) such that \(r^2\theta\|C\|<1\). The preceding white theorem applies at strength \(r^2\theta\). Gaussian Hilbert–Schmidt continuity also gives \(Q_{N,r^2}\to Q_{r^2\theta}\) in total variation. Hence

\[
\|h_{N,r^2}-1\|_{L^1(\gamma)}\longrightarrow0.
\tag{14}
\]

Interpolation with the inherited positive Rényi bound upgrades (14) to one common \(L^b\) norm, \(b>1\), chosen below its uniform exponent. After whitening, the exact Gaussian degradation identity is

\[
h_{N,r^2}=\mathcal P_{T_N(r)}h_{N,1},\qquad
T_N(r)=r(I+K_N)^{1/2}(I+r^2K_N)^{-1/2}.
\tag{15}
\]

Every eigenvalue of \(T_N(r)\) lies in \([r,1)\). Thus \(S_N(r)=rT_N(r)^{-1}\) is a commuting positive contraction and

\[
\mathcal P_{rI}h_{N,1}
=\mathcal P_{S_N(r)}h_{N,r^2}\longrightarrow1
\quad\text{in }L^b(\gamma).
\tag{16}
\]

The uniform native Sobolev bound and the inherited backward OU continuation now give

\[
\|h_{N,1}-1\|_{L^b(\gamma)}\longrightarrow0.
\tag{17}
\]

This invokes the dimension-independent continuation theorem with a paid complete-record anchor. It does not infer full likelihood convergence from finitely many record coordinates or finitely many Hermite degrees.

### Reference passage

Let \(Q_{N,\theta}=Q_{N,1}\) and \(B_{N,\theta}=I+\theta C_N\). The relative covariance perturbation

\[
S_N=B_\theta^{-1/2}(B_{N,\theta}-B_\theta)B_\theta^{-1/2}
\tag{18}
\]

converges to zero in Hilbert–Schmidt and operator norm. Gaussian integration therefore gives

\[
\frac{dQ_{N,\theta}}{dQ_\theta}\longrightarrow1
\quad\text{in every fixed finite }L^q(Q_\theta).
\tag{19}
\]

For each fixed \(q\), the requisite positive precision holds for all sufficiently large \(N\). Its moment is a regularized determinant continuous at \(S_N=0\). Equivalently, the finite-projection entropy formula is bounded by \(C\|S_N\|_{\mathrm{HS}}^2\), which already proves total-variation continuity used in (14).

Write \(\widehat h_N=dP_{N,\theta}/dQ_{N,\theta}\), the unwhitened counterpart of \(h_{N,1}\); thus their corresponding matched norms agree. For \(1<s<b\), Hölder applied to

\[
\frac{dP_{N,\theta}}{dQ_\theta}-1
=(\widehat h_N-1)\frac{dQ_{N,\theta}}{dQ_\theta}
+\left(\frac{dQ_{N,\theta}}{dQ_\theta}-1\right)
\]

uses (17) for \(\widehat h_N\) under \(Q_{N,\theta}\), and (19), to prove (10). Finally,

\[
\int|L_{N,\theta}-q_\theta|^p\,d\gamma
=E_{Q_\theta}\left[
\left|\frac{dP_{N,\theta}}{dQ_\theta}-1\right|^p
q_\theta^{p-1}\right].
\tag{20}
\]

Choose \(p>1\) sufficiently close to one and apply Hölder using (9) and (10). This proves (11), with every reference density and normalizer retained.

## Random posterior law

Let \(\Pi_{N,\theta,t}(W)\) be the conditional law of the unchanged vector \(U_N\) under (3), given the complete record (1). At every fixed finite \(\theta\), every \(1\le p<\infty\), and every compact \(T\subset\mathbb R^k\),

\[
\boxed{
\sup_{t\in T}E_{P_{N,\theta,t}}
W_p^p\left(
\Pi_{N,\theta,t}(W),
N(m_\theta(W)+V_\theta t,V_\theta)
\right)\longrightarrow0.
}
\tag{21}
\]

In particular, both the random posterior mean and the random posterior covariance converge in every finite \(L^p\) under their actual output laws. For sources supported in \(D\), the limiting covariance is

\[
(V_\theta)_{ij}
=\langle f_i,C(I+\theta C)^{-1}f_j\rangle.
\tag{22}
\]

The proof below strengthens the inherited auxiliary-source transfer from a conditional mean to a conditional probability law.

### Native auxiliary record

First take \(t=0\). Choose a bounded box \(B\) containing the source supports with a positive buffer. For one fixed \(0<\lambda<\infty\), append independent observations

\[
Z_{N,x}=\frac{\sqrt\lambda}{N}\sigma_x+\eta_x,
\qquad x\in B_N.
\tag{23}
\]

At a site observed twice, the deterministic orthogonal rotation

\[
\frac{\sqrt\theta Y_{N,x}+\sqrt\lambda Z_{N,x}}{\sqrt{\theta+\lambda}},
\qquad
\frac{-\sqrt\lambda Y_{N,x}+\sqrt\theta Z_{N,x}}{\sqrt{\theta+\lambda}}
\tag{24}
\]

gives one native observation with strength \(\theta+\lambda\) and one independent parameter-free standard Gaussian. Thus the full combined experiment is exactly a diagonal native record on \(D\cup B\), with a fixed bounded nonnegative amplitude multiplier. All observations remain present under this rotation.

The continuation proof applies to this multiplier without change. Its small-strength anchor uses the same replica identity with a nonnegative diagonal amplitude; the repeated-label Wick determinant bound remains valid. Its covariance converges in Hilbert–Schmidt norm by the same Coulomb envelope and cell approximation. Bounded region cutoffs are obtained from smooth tests by covariance approximation. Therefore the joint complete output in (1), (23) converges in total variation to its complete covariance-matched Gaussian.

From (23) form the finite readout

\[
R_{N,i}=\lambda^{-1/2}\sum_{x\in B_N}N^{-3/2}f_i(x/N)Z_{N,x}
=U_{N,i}+\lambda^{-1/2}\zeta_{N,i},
\tag{25}
\]

where \(\zeta_N\) is independent of the spins and the original record, with covariance

\[
(H_N)_{ij}=N^{-3}\sum_x f_i(x/N)f_j(x/N)
\longrightarrow H_{ij}=\int f_if_j.
\tag{26}
\]

Under the joint matched Gaussian, \(R_N\mid Y_N\) is Gaussian with mean and covariance

\[
\ell_{N,i}(W)=\sqrt\theta W(B_{N,\theta}^{-1}u_{N,i}),\qquad
V_{N,\theta}+\lambda^{-1}H_N,
\tag{27}
\]

where \(u_{N,i}=E[\varphi_NU_{N,i}]\), \(V_N=E[U_NU_N^{\mathsf T}]\), and

\[
(V_{N,\theta})_{ij}
=(V_N)_{ij}-\theta\langle u_{N,i},B_{N,\theta}^{-1}u_{N,j}\rangle.
\tag{28}
\]

These are the exact lattice covariances, with the original source coefficients.

If two joint laws differ by total variation \(\delta\), their conditional kernels differ in expected total variation, averaged under the first marginal, by at most \(2\delta\). Apply this elementary disintegration bound to \((Y_N,R_N)\). Every required higher moment is uniform: source moments follow from the original signed-envelope Wick bound, the auxiliary noise has bounded covariance, and the centered linear function \(\ell_N(Y_N)\) has uniform exponential moments from the native output log-Sobolev bound. Truncation then upgrades the conditional total-variation convergence to

\[
E_{P_{N,\theta}}
W_p^p\left(
\mathcal L(R_N\mid Y_N),
N(\ell_N,V_{N,\theta}+\lambda^{-1}H_N)
\right)\longrightarrow0
\tag{29}
\]

for every finite \(p\), at this fixed \(\lambda\).

The coupling in (25) gives

\[
E_{P_{N,\theta}}W_p^p\bigl(
\mathcal L(U_N\mid Y_N),\mathcal L(R_N\mid Y_N)
\bigr)
\le\lambda^{-p/2}E|\zeta_N|^p.
\tag{30}
\]

The same independent-noise coupling compares the two Gaussians with covariances \(V_{N,\theta}\) and \(V_{N,\theta}+\lambda^{-1}H_N\). The Wasserstein triangle inequality, (29), and (30) imply

\[
\limsup_{N\to\infty}
E_{P_{N,\theta}}W_p^p\bigl(
\Pi_{N,\theta,0},N(\ell_N,V_{N,\theta})
\bigr)
\le C_p\lambda^{-p/2}.
\tag{31}
\]

Only now let \(\lambda\to\infty\). No theorem has been applied with a lattice-dependent auxiliary strength.

Covariance convergence on a box containing \(D\cup B\) gives \(u_{N,i}\to u_i\) in \(L^2(D)\), \(V_N\to V\), and \(V_{N,\theta}\to V_\theta\). The output concentration bound makes the linear readout converge as well:

\[
\ell_N-m_\theta\longrightarrow0
\quad\text{in every finite }L^p(P_{N,\theta}).
\tag{32}
\]

Thus (31) proves (21) at \(t=0\), including a singular limiting covariance if one occurs.

### Original magnetic tilt

Put \(a_N(t,W)=E_\mu[e^{t\cdot U_N}\mid Y_N]\). The just-proved posterior convergence, its higher moments, and the uniform source exponential bounds imply

\[
a_N(t,W)\longrightarrow
a(t,W):=\exp\{t\cdot m_\theta(W)+\tfrac12t^{\mathsf T}V_\theta t\}
\tag{33}
\]

in every finite \(L^p(P_{N,\theta})\), uniformly on compact \(t\)-sets. For example, use a conditional Wasserstein coupling, truncate the two source variables at radius \(R\), and use the common higher exponential moments for the tails. The same bounds give equicontinuity in \(t\), so finite parameter nets make the convergence uniform.

Exact Bayes retains both normalizers:

\[
\frac{dP_{N,\theta,t}}{dP_{N,\theta}}
=\frac{a_N(t)}{Z_N(t)},\qquad
\Pi_{N,\theta,t}(e^{s\cdot u})
=\frac{a_N(t+s)}{a_N(t)}.
\tag{34}
\]

The denominator cancels when the second error is integrated against the actual tilted output. Since \(Z_N(t)\to e^{t^{\mathsf T}Vt/2}\), (33) gives the limiting posterior MGF

\[
\exp\{s\cdot(m_\theta+V_\theta t)
+\tfrac12s^{\mathsf T}V_\theta s\}.
\tag{35}
\]

Conditional Jensen under the original tilted spin law supplies all higher exponential moments. The same conditional-MGF and moment-determinacy argument as in the preceding small-strength theorem therefore gives (21), uniformly on compact tilt sets. In particular,

\[
\frac{dP_{N,\theta,t}}{dP_{N,\theta}}
\longrightarrow
\exp\{t\cdot m_\theta
-\tfrac12t^{\mathsf T}(V-V_\theta)t\}
\tag{36}
\]

in every finite \(L^p(P_{N,\theta})\). Equations (11), (33), and uniform exponential tails also give total-variation convergence of the source-tilted output to the normalized density \(q_\theta a(t)e^{-t^{\mathsf T}Vt/2}\) on the same white space.

## Limit order and remaining response

The conclusion holds along all real \(N\to\infty\). The original strength \(\theta\), region, source family, and compact magnetic parameter set are fixed first. The auxiliary parameter \(\lambda\) is fixed throughout each use of likelihood convergence and is sent to infinity only in the separate upper bound (31). No prescribed diverging sequence \(\theta_N\) or \(\lambda_N\) is covered.

On \(A_c=0\), the preceding small-strength theorem already has no finite-strength restriction: \(C=V=u_i=0\). It gives the corresponding zero-source posterior and white output directly. Thus the result remains compatible with both amplitude alternatives.

At \(A_c>0\), the finite-strength observation threshold has now been removed from the complete random-posterior theorem. What remains for the original problem is an estimate about the actual energy crossover or the free-boundary bulk correction that survives this Gaussian posterior description. No uniform strengthening toward microscopic decoding, no positive energy-shape response, no vanishing of the free correction \(R\), and no selection of the critical amplitude are proved here.

## Direct positive and inverse white-density budget

The all-strength matched continuation above has a direct supplementary integrability estimate. It uses the original posterior and the original white reference throughout. No Gaussian-limit hypothesis is required for this finite estimate.

Let \(X=A\sigma\in\mathbb R^d\), where \(A\) is diagonal and nonnegative, under a zero-field pair-ferromagnetic law, possibly with hidden spins. Write
\[
K=E[XX^{\mathsf T}],\qquad
c=\|K\|_{\rm op},\qquad H^2=\operatorname{tr}K^2.
\]
For the continuous record \(Y_t=tX+W_t\), its likelihood against Brownian reference is
\[
L_t(Y)=E\exp\{X\cdot Y_t-t\|X\|^2/2\}.
\tag{WI1}
\]
It depends only on the endpoint; after division of \(Y_T\) by \(\sqrt T\), it is exactly the white-reference likelihood of \(\sqrt T X+Z\). At each record the actual posterior is the same Ising graph in real site fields. Let \(m_t\) and \(\Sigma_t\) be its conditional mean and covariance. The inherited signed-field covariance inequality and FKG give
\[
0\le(\Sigma_t)_{ij}\le K_{ij},\qquad
\|\Sigma_t\|_{\rm op}\le c,\qquad
\operatorname{tr}\Sigma_t^2\le H^2.
\tag{WI2}
\]
The operator bound follows by replacing a test vector by its coordinatewise absolute value. It is not a Loewner comparison \(\Sigma_t\preceq K\).

Under the true output law \(P\), the innovation \(B_t\) is Brownian and
\[
dm_t=\Sigma_t\,dB_t,
\qquad
\log L_T=\int_0^T m_t\cdot dB_t+
\frac12\int_0^T\|m_t\|^2dt.
\tag{WI3}
\]
Under the white reference \(\gamma\), the same posterior function satisfies
\[
dm_t=\Sigma_t\,dW_t-\Sigma_tm_t\,dt,
\qquad
\log L_T=\int_0^T m_t\cdot dW_t-
\frac12\int_0^T\|m_t\|^2dt.
\tag{WI4}
\]
These identities follow from the normalized finite Bayes likelihood. In particular the reference drift in (WI4) is retained. Since \(\Sigma_t\succeq0\), this drift contributes a nonpositive term to every radial even moment.

In both laws, \(m_0=0\), and Itô's formula gives, for \(k\ge1\),
\[
\frac d{dt}E\|m_t\|^{2k}
\le k[H^2+2(k-1)c^2]E\|m_t\|^{2k-2}.
\]
Induction therefore yields
\[
E\|m_t\|^{2k}
\le t^k\prod_{j=0}^{k-1}(H^2+2jc^2),
\qquad
E e^{a\|m_t\|^2}
\le(1-2ac^2t)^{-H^2/(2c^2)}
\tag{WI5}
\]
when \(2ac^2t<1\). The case \(c=0\) is deterministic and has \(L_t=1\). With \(I_T=\int_0^T\|m_t\|^2dt\), Jensen's inequality gives
\[
E e^{aI_T}
\le(1-2ac^2T^2)^{-H^2/(2c^2)}.
\tag{WI6}
\]

For \(q>0\), split either \(L_T^q\) under \(P\), or \(L_T^{-q}\) under \(\gamma\), into the square root of a stochastic exponential with integrand \(\pm2qm_t\) and an exponential of \((q^2+q/2)I_T\). Cauchy--Schwarz and (WI6) imply
\[
\boxed{
E_\gamma L_T^{1+q}=E_P L_T^q
\le[1-2c^2T^2(q+2q^2)]^{-H^2/(4c^2)},
}
\tag{WI7}
\]
\[
\boxed{
E_\gamma L_T^{-q}
\le[1-2c^2T^2(q+2q^2)]^{-H^2/(4c^2)}
}
\tag{WI8}
\]
provided \(2c^2T^2(q+2q^2)<1\). In a finite experiment all signals are bounded, so the stochastic exponentials are genuine martingales. Alternatively one may stop them and then use Fatou. The bounds depend on \(c,H,T\), not on the number of spins or observed coordinates. Fixed observed-set free-volume exhaustion passes them to the prescribed infinite critical state.

For the cell observation in this note, take the coefficient vector \(X_x=\sigma_x/N\) and \(T=\theta\). Its matrix \(K\) is precisely the cell covariance \(C_N\) in its orthonormal cell basis. Coulomb domination bounds \(\|C_N\|_{\rm op}\) and \(\|C_N\|_{\rm HS}\) uniformly. Thus for every fixed finite \(\theta\), a common \(q>0\) makes (WI7)--(WI8) uniform in \(N\). Appending the orthogonal white complement does not change the density or these moments. The allowable \(q\) may shrink with \(\theta\); no growing-strength estimate is asserted.

In conjunction with the all-strength convergence \(L_N\to q_\theta\) in white \(L^1\), (WI7) gives convergence in white \(L^p\) for every \(1\le p<1+q\). The positive and inverse moments also give uniform bounds on all finite moments of \(|\log L_N|\), so \(\log L_N\to\log q_\theta\) in every finite white \(L^r\). Consequently
\[
D(P_N\Vert Q_\theta)\longrightarrow0,
\qquad D(Q_\theta\Vert P_N)\longrightarrow0.
\tag{WI9}
\]
For the first direction, use convergence of \(E_\gamma L_N\log L_N\) and Hölder against \(\log q_\theta\). For the second, use the convergence of \(\log L_N\) and the finite \(L^{1+\eta}(\gamma)\) moment of the limiting density. These are relative entropies between the genuine complete record laws in the common white space. They do not imply entropy convergence of the unobserved spin laws.

The same conclusion holds uniformly on every compact set of the original magnetic parameters. Indeed, for \(a_N(t)\) in (33), conditional Jensen gives, for every \(s>0\),
\[
a_N(t)^s\le E[e^{st\cdot U_N}\mid Y_N]\quad(s\ge1),
\qquad
a_N(t)^{-s}\le E[e^{-st\cdot U_N}\mid Y_N].
\tag{WI10}
\]
Choose \(1<v<1+q\) using (WI8). Change from white reference to the actual zero-source output and use Hölder:
\[
E_\gamma a_N(t)^{\pm s}
=E_{P_{N,\theta}}[L_{N,\theta}^{-1}a_N(t)^{\pm s}]
\le
(E_\gamma L_{N,\theta}^{1-v})^{1/v}
(E_{P_{N,\theta}}a_N(t)^{\pm sv'})^{1/v'}.
\tag{WI11}
\]
For the positive sign take \(sv'\ge1\); the remaining exponents follow by interpolation. The last factor is bounded by the unchanged source exponential moments, uniformly on compact \(t\)-sets. Thus \(a_N(t)\) has every fixed positive and inverse white moment. Equations (WI7)--(WI8), a further Hölder inequality, and \(1\le Z_N(t)\le C_T\) provide a common positive moment above one and a common inverse moment for the actual tilted density \(L_{N,\theta}a_N(t)/Z_N(t)\). Its already proved uniform white \(L^1\) convergence therefore upgrades the argument for (WI9) to
\[
\boxed{
\sup_{t\in T}\left\{
D(P_{N,\theta,t}\Vert Q_{\theta,t})+
D(Q_{\theta,t}\Vert P_{N,\theta,t})
\right\}\longrightarrow0,
}
\tag{WI12}
\]
where \(Q_{\theta,t}\) has the normalized density following (36). Its logarithm is the same fixed Hilbert--Schmidt Gaussian quadratic plus a finite Gaussian linear form, with all finite white moments uniformly on compact \(T\). This proves the uniform logarithmic passage used in (WI12).
