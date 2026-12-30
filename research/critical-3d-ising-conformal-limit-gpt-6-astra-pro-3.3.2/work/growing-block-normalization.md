# Growing local supports: projection bounds and macroscopic convolution

This note continues the actual-model local odd projection theorem. It does not repeat its proof. The model is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). The fixed-local theorem and its independent review are in [local odd-field projection](local-odd-field-projection.md), Sections 4 and 10, and its [independent review](review-local-odd-field-projection.md).

## 1. Scope of the new conclusions

For symmetric linear block averages, the local projection error vanishes with an explicit bound when the block radius is \(o(N)\). On the normalized reference probe its \(L^2\) size is, uniformly over all integer radii, bounded above and below by constant multiples of \(\min\{1,(R/N)^2\}\). If the block radius is asymptotic to a positive multiple of the observation scale \(N\), the same error therefore has variance bounded away from zero. These conclusions concern the actual critical lattice and every positive real observation scale. They require no critical exponent, homogeneous covariance, or unique limiting field.

Thus a diagonal argument cannot turn the fixed-local projection theorem into an identity for a macroscopic block. At a macroscopic radius a block is a continuum convolution of the field. That convolution remains visible in every normalized covariance tangent.

For block majority, the coefficient constant used in the proved GKS moment comparison is exponentially large in the block volume, even after division by the local spin-projection coefficient. This is a proved limitation of that particular absolute-coefficient estimate. The subsequent [convex-moment comparison](lipschitz-local-odd-moment-comparison.md) supplies polynomial constants, so exponential loss is no longer needed for the majority moment bound.

## 2. Notation and the native covariance bounds used here

Fix a nonnegative \(\psi\in C_c^\infty(\mathbb R^3)\) with \(\psi\ge1\) on \([0,1]^3\). Write

\[
V_\psi(N)=\operatorname{Var}\Big(\sum_x\sigma_x\psi(x/N)\Big),\quad
b_N=V_\psi(N)^{-1/2},\quad
X_N(f)=b_N\sum_x\sigma_xf(x/N),
\tag{2.1}
\]

for every real \(N>0\). Put \(G(x)=\langle\sigma_0\sigma_x\rangle\), \(q(n)=G(ne_1)\), and \(\chi_M=\sum_{|x|_\infty\le M}G(x)\).

The elementary one-test block comparison and the ordinary Ising pairing inequality give, for every \(s>3\),

\[
Q_N^+(f):=b_N^2\sum_{x,y}|f(x/N)||f(y/N)|G(x-y)
\le C_s p_s(f)^2,
\quad p_s(f)=\sup_u(1+|u|)^s|f(u)|,
\tag{2.2}
\]

\[
\mathbf E|X_N(f)|^{2m}\le(2m-1)!!\,[Q_N^+(f)]^m.
\tag{2.3}
\]

These bounds are uniform for \(N\ge2\). The absolute value of a test is used only in a lattice sum. The proofs were inspected in the read-only baseline [the pinned compactness proof](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/compactness-route.md), equations (1)–(5). The normalization and positivity also give

\[
V_\psi(N)\ge c_\psi N^3\chi_{\lfloor N/4\rfloor},
\tag{2.4}
\]

by counting pairs in the cube on which \(\psi\ge1\). Each displacement of size at most \(N/4\) occurs for at least \(cN^3\) pairs.

One further native input is the critical sliding infrared inequality

\[
\chi_L\le C(L/K)^2\chi_K\qquad(L\ge K\ge1),
\tag{2.5}
\]

which is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/abs/1912.07973v4), including its explicitly stated critical endpoint. Its nearest-neighbor Griffiths–Simon scope includes the prescribed model. MMS gives \(q(L)\le C\chi_L/L^3\).

These facts imply an elementary tail bound for compact positive probes. In particular, for the same \(\psi\) and \(|h|_\infty\) sufficiently large,

\[
0\le\mathbf E[X_N(\psi)X_N(\tau_h\psi)]\le C_\psi/|h|_\infty,
\tag{2.6}
\]

uniformly for large \(N\). Here \((\tau_h\psi)(u)=\psi(u-h)\). Indeed, every contributing separation has size at least \(cN|h|_\infty\). The two test sums have product at most \(C_\psi N^6\). With \(L\asymp N|h|_\infty\), (2.4), MMS, and (2.5) bound the covariance by

\[
C\frac{N^3}{\chi_{\lfloor N/4\rfloor}}
\frac{\chi_L}{L^3}
\le C\frac{N^3}{\chi_{\lfloor N/4\rfloor}}
\frac{(L/N)^2\chi_{\lfloor N/4\rfloor}}{L^3}
\le C'N/L.
\]

No claim of an asymptotic power law was used in this estimate.

## 3. Linear symmetric blocks: exact convolution and a microscopic rate

Let

\[
B_R=[-R,R]^3\cap\mathbb Z^3,\qquad m_R=(2R+1)^3,
\qquad F_R=\frac1{m_R}\sum_{z\in B_R}\sigma_z
\tag{3.1}
\]

for integers \(R\ge0\). The fixed-local projection theorem gives \(L(F_R)=1\) for every fixed \(R\), simply because \(L(\sigma_z)=1\).

For varying \(R,N\), reindexing the absolutely convergent lattice sum gives the exact identity

\[
b_N\sum_x(\tau_xF_R-\sigma_x)f(x/N)
=X_N(T_{R,N}f-f),
\tag{3.2}
\]

where

\[
(T_{R,N}f)(u)=\frac1{m_R}\sum_{z\in B_R}f(u-z/N).
\tag{3.3}
\]

**Microscopic-block theorem.** For every finite \(p\ge1\), every \(s>3\), and every real Schwartz \(f\),

\[
\boxed{
\left\|b_N\sum_x(\tau_xF_R-\sigma_x)f(x/N)\right\|_{L^p}
\le C_{p,s}\,(R/N)^2\,p_{s,2}(f)
}
\tag{3.4}
\]

whenever \(N\ge2\) and \(1\le R\le N\), where

\[
p_{s,2}(f)=\max_{|\alpha|\le2}\sup_u(1+|u|)^s|\partial^\alpha f(u)|.
\]

Constants also depend on the fixed normalization test. In particular, the residual vanishes in every finite \(L^p\) along every choice \(R_N=o(N)\). It converges in law to zero in strong \(\mathcal S'\) as well.

**Proof.** The symmetric cube has zero first moment, so Taylor's formula gives

\[
T_{R,N}f(u)-f(u)
=\frac1{m_R}\sum_{z\in B_R}
\int_0^1(1-t)(z/N\cdot\nabla)^2f(u-tz/N)\,dt.
\tag{3.5}
\]

The average of \(|z|_2^2\) is \(R(R+1)\le2R^2\). For \(R/N\le1\), bounded translation changes \(p_s\) by a constant depending only on \(s\). Thus

\[
p_s(T_{R,N}f-f)\le C_s(R/N)^2p_{s,2}(f).
\tag{3.6}
\]

Choose an even integer \(2m\ge p\), apply (2.2)–(2.3) to (3.2), and take the \(2m\)-th root. This proves (3.4). The same seminorm bound gives equicontinuity of the residual characteristic functionals; their pointwise convergence to one gives strong-dual distribution convergence by the same Schwartz-space Lévy theorem used in the original compactness proof. \(\square\)

The estimate used only translation, block symmetry, and the common covariance bound. It proves that a microscopic convolution approaches the identity. It provides no comparison between \(X_N\) and \(X_{\lambda N}\), and no restriction on the unknown normalizer ratio \(b_{\lambda N}/b_N\).

## 4. Macroscopic blocks: a native positive lower bound for the residual variance

**Macroscopic-block theorem.** Fix \(\theta>0\) and the Gaussian test \(f(u)=e^{-|u|_2^2/2}\). Let \(R_N\) be any integer-valued choice satisfying \(R_N/N\to\theta\) as positive real \(N\to\infty\). Then

\[
\boxed{
\liminf_{N\to\infty}
\operatorname{Var}\left[
b_N\sum_x(\tau_xF_{R_N}-\sigma_x)f(x/N)
\right]>0.
}
\tag{4.1}
\]

This is an existence statement for a positive lower constant depending on \(\theta\), \(f\), and \(\psi\). No numerical value, convergence rate, or existence of a variance limit is asserted.

**Proof.** As \(R_N/N\to\theta\), the discrete averaging operators converge in every Schwartz seminorm to

\[
(T_\theta f)(u)=\frac1{(2\theta)^3}
\int_{[-\theta,\theta]^3}f(u-v)\,dv.
\tag{4.2}
\]

This follows by Riemann sums, including all derivatives, uniformly with the Schwartz weights since all shifts lie in a fixed compact set.

The normalized laws \(X_N\) are tight, and all fixed mixed moments pass to every convergent subsequence by (2.2)–(2.3). Their limiting covariance \(Q\) is translation invariant, positive, and satisfies \(Q(\psi,\psi)=1\). To check translation invariance for a real vector \(h\), choose \(k_N\in\mathbb Z^3\) with \(k_N/N\to h\). The lattice covariance is exactly invariant under simultaneous test translations by \(k_N/N\); convergence of these translated tests in Schwartz space and (2.2) pass this identity to \(Q\). These are the elementary compactness conclusions; uniqueness and radiality are not used.

The covariance envelope makes \(Q\) a continuous positive bilinear form on Schwartz space. Its translation invariance therefore defines a positive tempered covariance distribution, and the Bochner–Schwartz theorem represents it by a positive tempered spectral measure \(\nu\). This measure cannot be supported only at \(0\). Such support would give a constant covariance kernel and hence \(Q(\psi,\tau_h\psi)=Q(\psi,\psi)=1\) for every \(h\). Passing (2.6) to the covariance limit contradicts this for large \(|h|\). Thus

\[
\nu(\mathbb R^3\setminus\{0\})>0.
\tag{4.3}
\]

The Fourier multiplier of \(T_\theta\) is

\[
\widehat K_\theta(p)=\prod_{j=1}^3\frac{\sin(\theta p_j)}{\theta p_j},
\tag{4.4}
\]

with the factors defined as one at zero. For every \(p\ne0\), at least one factor has modulus strictly below one, so \(\widehat K_\theta(p)\ne1\). The Gaussian Fourier transform is nonzero everywhere. Consequently every covariance tangent satisfies

\[
Q(T_\theta f-f,T_\theta f-f)
=\int|\widehat K_\theta(p)-1|^2|\widehat f(p)|^2\,d\nu(p)>0,
\tag{4.5}
\]

with the harmless Fourier normalization incorporated into \(\nu\).

If (4.1) failed, there would be a sequence \(N_j\to\infty\) along which its variance tends to zero. Extract a convergent law subsequence of \(X_{N_j}\). The Schwartz convergence \(T_{R_{N_j},N_j}f-f\to T_\theta f-f\), the common covariance bound, and moment convergence make that variance tend to (4.5), a contradiction. This proves the positive lower limit without selecting a preferred tangent. \(\square\)

The full-family positive lower limit is stronger than an example based on a conjectured CFT limit: it follows from the actual normalized lattice compactness and the native sliding infrared bound. In particular, the fixed-local projection theorem cannot hold uniformly up to supports of order \(N\). Linear positive block weights already refute that proposed extension.

### A direct finite-scale strengthening: matching upper and lower radius dependence

The following Hilbert-space argument avoids tangents and strengthens the macroscopic conclusion. For the reference probe \(\psi\), there are constants \(0<c_\psi\le C_\psi<\infty\) and \(N_0\) such that

\[
\boxed{
c_\psi\min\{1,(R/N)^2\}
\le \|X_N(T_{R,N}\psi-\psi)\|_2
\le C_\psi\min\{1,(R/N)^2\}
}
\tag{4.6}
\]

for every real \(N\ge N_0\) and integer \(R\ge1\). The constants come from the fixed test and the native covariance bounds; no numerical value is claimed.

To prove the lower bound, first consider any stationary centered real Hilbert-space field \(Y_z\), \(z\in\mathbb Z^3\), with \(V=\|Y_0\|_2^2>0\). Write

\[
\overline Y_R=|B_R|^{-1}\sum_{z\in B_R}Y_z,\qquad
d(u)=\|Y_u-Y_0\|_2^2.
\]

For \(|u|_\infty\le R\), the overlap \(I=B_R\cap(B_R+u)\) has cardinality at least \(|B_R|/8\). For each \(z\in I\), the Hilbert triangle inequality squared and stationarity give

\[
d(u)\le2d(z)+2d(z-u).
\]

Average over \(I\), use \(z,z-u\in B_R\), and obtain

\[
d(u)\le32\,|B_R|^{-1}\sum_{z\in B_R}d(z).
\tag{4.7}
\]

For a nonzero \(H\in\mathbb Z^3\), decompose \(H\) into \(q=\lceil|H|_\infty/R\rceil\) integer increments of sup norm at most \(R\). Applying the unsquared Hilbert triangle inequality along this path and then (4.7) gives

\[
d(H)\le32q^2\,|B_R|^{-1}\sum_{z\in B_R}d(z).
\tag{4.8}
\]

Let \(D(H)=V-\langle Y_0,Y_H\rangle=d(H)/2\). The averaged increment energy equals

\[
|B_R|^{-1}\sum_zd(z)
=2\langle Y_0,Y_0-\overline Y_R\rangle.
\]

Cauchy–Schwarz in (4.8) therefore proves the exact comparison

\[
\boxed{
\|\overline Y_R-Y_0\|_2^2
\ge
\frac{D(H)^2}{1024\,\lceil|H|_\infty/R\rceil^4\,V}.
}
\tag{4.9}
\]

Now set \(Y_z=X_N(\tau_{z/N}\psi)\), whose stationarity follows from exact lattice translation invariance. Its variance is \(V=1\). Choose a fixed sufficiently large \(h\) so that (2.6) gives covariance at most \(1/2\), and let \(H_N=\lceil hN\rceil e_1\). For all large \(N\), \(D(H_N)\ge1/2\), while

\[
\lceil|H_N|_\infty/R\rceil
\le (h+2)\max\{1,N/R\}.
\]

Equation (4.9) proves the lower half of (4.6). For \(R\le N\), the upper half is (3.4) on \(\psi\). For \(R\ge N\), Minkowski and stationarity give \(\|\overline Y_R-Y_0\|_2\le2\). This proves (4.6) for all radii.

The same two-sided order holds in every fixed finite \(L^p\), with constants allowed to depend on \(p\). For \(p\ge2\), the lower bound follows from \(L^p\ge L^2\); the upper bound follows from (3.4) below \(R=N\), and from Minkowski plus (2.3) above it. For \(1\le p<2\), use the resulting \(L^4\) upper bound and \(\|Z\|_2\le\|Z\|_1^{1/3}\|Z\|_4^{2/3}\) to get the \(L^1\) lower bound, then monotonicity of \(L^p\) norms.

There is also a coarse large-radius asymptotic. For the same stationary field, (2.6) and Cauchy–Schwarz imply

\[
0\le\langle Y_0,Y_z\rangle
\le C_\psi\min\{1,N/(1+|z|_\infty)\}.
\tag{4.10}
\]

Summing this bound over a cube gives, for \(R\ge N\),

\[
\operatorname{Var}(\overline Y_R)\le C_\psi N/R,
\qquad
0\le\operatorname{Cov}(Y_0,\overline Y_R)\le C_\psi N/R.
\]

Indeed the displacement sum up to radius \(2R\) is at most \(CN R^2\), and each displacement occurs in at most \(|B_R|\) pairs. Consequently

\[
\left|\operatorname{Var}(\overline Y_R-Y_0)-1\right|
\le C_\psi N/R.
\tag{4.11}
\]

In particular, when \(R/N\to\infty\), the residual variance tends to one. This is a statement about smoothing the already normalized field at one observation scale, not about the unknown scalar relation between two observation scales.

## 5. What a qualitative diagonal argument does and does not yield

Let \(H_j\) be any sequence of fixed local odd observables with \(L(H_j)\ne0\), for instance majority on cubes of increasing radius. Apply the fixed-local theorem separately to \(H_j/L(H_j)\). For each \(j\), its residual tends to zero as \(N\to\infty\) in every finite \(L^p\) on every Schwartz test.

A diagonal construction can be made valid simultaneously for all Schwartz tests; a countable-test argument alone would not suffice when the local moment constants grow. Fix one \(s>3\) and put \(K_j=H_j/L(H_j)-\sigma_0\). The near/far covariance proof of the fixed-local theorem gives

\[
\operatorname{Var}\left[b_N\sum_x\tau_xK_j f(x/N)\right]
\le\eta_j(N)p_s(f)^2,
\qquad \eta_j(N)\longrightarrow0.
\tag{5.1}
\]

The scalar \(\eta_j(N)\) is independent of \(f\). Explicitly, for each displacement cutoff \(K\), the near part is bounded by

\[
C_s\frac{\sum_{|z|_\infty\le K}|\langle K_j\tau_zK_j\rangle|}
{\chi_{\lfloor N/4\rfloor}}\,p_s(f)^2,
\]

using discrete Cauchy–Schwarz for the shifted lattice test sum; the far part is bounded by \(C_s\sup_{|z|_\infty>K}|\langle K_j\tau_zK_j\rangle|/G(z)\) times \(p_s(f)^2\). Take the infimum of these bounds over \(K\). The divergence of \(\chi_N\) and the fixed-local covariance cancellation prove (5.1).

For each fixed \(j\), the proved local-odd GKS moment estimate also bounds every even \(L^q\) norm by \(C_qD_{K_j}p_s(f)\), uniformly in \(N\), with finite \(D_{K_j}\). Interpolation with (5.1) therefore permits a threshold \(N_j\) such that, for all \(N\ge N_j\), every Schwartz \(f\), and every integer \(1\le m\le j\),

\[
\left\|b_N\sum_x\tau_xK_jf(x/N)\right\|_{2m}
\le j^{-1}p_s(f).
\tag{5.2}
\]

These thresholds compensate for the possibly large \(D_{K_j}\); no uniform bound on those constants is presumed. Increase them if necessary so they are strictly increasing and \(N_j\ge j[1+\mathrm{diam}(\operatorname{supp}H_j)]\). Setting \(H(N)=H_j/L(H_j)\) for \(N_j\le N<N_{j+1}\) then gives vanishing residual in every finite \(L^p\) on every Schwartz test, with support diameter \(o(N)\). The common covariance seminorm in (5.2) also proves convergence of that residual to zero in law in strong \(\mathcal S'\).

This construction is legitimate, but its thresholds depend on the unquantified current mixing and projection errors. It does not ensure any prescribed relation such as \(\mathrm{diam}(\operatorname{supp}H(N))\ge N^\alpha\), and it cannot yield a support comparable with \(N\). The latter proposal is contradicted by Section 4 for the much simpler linear blocks.

Uniform moment bounds do not repair the quantifier gap. Even scalar error arrays taking values in \([0,1]\), such as

\[
e(R,N)=\min\{1,R/\log\log(N+e^e)\},
\]

vanish for every fixed \(R\) while staying one on every \(R=N^\alpha\), \(\alpha>0\), for sufficiently large \(N\). This is only a logical example about a proposed use of fixed-parameter convergence, not a claim about Ising asymptotics.

Moreover, approximating \(X_N\) by a varying block observable gives no limit unless the block observable has an independent convergence argument. The diagonal choice does not remove the unknown \(X_N\) family from the problem.

## 6. Exact growth of the coefficient bound for block majority

For an odd number \(m=2k+1\) of spins, let

\[
\operatorname{Maj}_m(\sigma)=\operatorname{sgn}(\sigma_1+\cdots+\sigma_m).
\]

Its Fourier–Walsh expansion is an identity of Boolean functions; its coefficients do not depend on the Ising measure. Symmetry makes the coefficient depend only on the odd degree \(j=2s+1\), and the exact value is

\[
\widehat{\operatorname{Maj}}(A)
=(-1)^s a_k\frac{\binom{k}{s}}{\binom{2k}{2s}},
\quad |A|=2s+1,
\quad a_k=\frac{\binom{2k}{k}}{2^{2k}}.
\tag{6.1}
\]

For a direct derivation, average first over one spin in \(A\). The discrete derivative of majority is the indicator that the other \(2k\) spins sum to zero. Its probability under the uniform Boolean measure is \(a_k\). Conditional on that event, exactly \(k\) of those spins are positive and \(k\) negative. The generating polynomial \((1+t)^k(1-t)^k=(1-t^2)^k\) gives the expected product of any \(2s\) of them, namely \((-1)^s\binom{k}{s}/\binom{2k}{2s}\). This proves (6.1).

The exact sum of absolute coefficients is

\[
\begin{aligned}
A_m&:=\sum_{A\text{ odd}}|\widehat{\operatorname{Maj}}(A)|\\
&=a_k(2k+1)\sum_{s=0}^k\frac{\binom{k}{s}}{2s+1}
=a_k(2k+1)\int_0^1(1+t^2)^k\,dt.
\end{aligned}
\tag{6.2}
\]

Stirling's formula gives \(a_k\sim(\pi k)^{-1/2}\). The substitution \(u=k(1-t)\) and dominated convergence give \(\int_0^1(1+t^2)^kdt\sim2^k/k\). Thus

\[
\boxed{A_m\sim\frac{2^{k+1}}{\sqrt{\pi k}}
\sim\frac{2^{m/2+1}}{\sqrt{\pi m}}.}
\tag{6.3}
\]

Now take majority on the actual cube \(B_R\), with \(m=m_R=(2R+1)^3\), and use the origin as its anchor. The proved local-odd moment estimate uses

\[
D_H=\sum_{A\text{ odd}}\frac{|c_A|}{g(A\triangle\{0\})}.
\tag{6.4}
\]

Every even correlation is at most one, so \(D_{\operatorname{Maj}_{B_R}}\ge A_m\). There is also a geometric upper bound. Choose a nearest-neighbor spanning tree of the cube. Every even subset of its vertices is the boundary of a subset of the tree edges, of size at most \(m-1\). Repeated GKS, translation invariance, and cubic symmetry therefore give

\[
g(B)\ge q(1)^{m-1}
\qquad(B\subset B_R,\ |B|\text{ even}).
\tag{6.5}
\]

Consequently

\[
\boxed{A_m\le D_{\operatorname{Maj}_{B_R}}
\le q(1)^{-(m-1)}A_m.}
\tag{6.6}
\]

The coefficient method is therefore exponentially large in the block volume even before using any asymptotics of the actual critical correlations.

### Dividing by the spin-projection amplitude does not make this coefficient bound uniform

The majority projection is strictly positive and has the elementary bounds

\[
0<\frac1m\le L(\operatorname{Maj}_{B_R})\le m.
\tag{6.7}
\]

For the upper bound, condition on a remote spin \(\sigma_x=\pm1\) and use the monotone coupling of the two conditional ferromagnetic measures. The majority difference between the coupled configurations is at most the sum of their coordinate differences. Spin-flip symmetry then gives

\[
0\le\langle\operatorname{Maj}_{B_R}\sigma_x\rangle
\le\sum_{z\in B_R}G(x-z).
\]

Divide by \(G(x)\) and use the already proved fixed-translation ratio limit to obtain the upper bound in (6.7).

For the lower bound, fix \(z\in B_R\). Conditional FKG after conditioning on \(\sigma_z\) gives

\[
\langle\operatorname{Maj}_{B_R}\sigma_x\rangle
\ge\langle\operatorname{Maj}_{B_R}\sigma_z\rangle G(x-z).
\tag{6.8}
\]

Here the covariance decomposition conditioned on \(\sigma_z\), together with spin-flip symmetry, identifies its first term as the product on the right, while the conditional covariance is nonnegative. Summing \(\langle\operatorname{Maj}_{B_R}\sigma_z\rangle\) over \(z\in B_R\) gives \(\mathbf E|M_{B_R}|\ge1\). At least one term is at least \(1/m\). Taking the far-field limit proves (6.7). Pairing and interpolation also give the stronger but still coarse bound \(L(\operatorname{Maj}_{B_R})\ge\sqrt{\operatorname{Var}M_{B_R}/3}/m\).

Combining (6.3), (6.6), and (6.7),

\[
\boxed{
\frac{A_m}{m}
\le D_{\operatorname{Maj}_{B_R}/L(\operatorname{Maj}_{B_R})}
\le m\,q(1)^{-(m-1)}A_m.
}
\tag{6.9}
\]

In particular, the coefficient-based normalized moment constant cannot stay bounded as the block grows. This conclusion concerns the constant in the proved parity-toggle estimate. Majority itself is bounded by one, and its Fourier expansion has substantial signed cancellations. The subsequent [FKG convex-order proof](lipschitz-local-odd-moment-comparison.md) gives such a smaller bound: the coordinate-oscillation sum is m, and after projection normalization it is at most m². Equations (6.6)–(6.9) remain correct for their specified coefficient constant; they are superseded for moment control by that polynomial estimate.

## 7. Consequence for the scalar normalization route

The fixed-local projection theorem supplies robust microscopic amplitude matching. A diagonal choice extends it to some arbitrarily slowly growing supports. For linear symmetric blocks, the valid relative-support range is quantitatively explicit: radius \(o(N)\), with an \(O((R/N)^2)\) error. On the normalized reference probe this order is sharp: the error has two-sided size \(\min\{1,(R/N)^2\}\). At radius \(\theta N\), the field retains an unavoidable convolution error, and Section 4 proves that error is nonzero for the prescribed lattice.

A renormalization argument must therefore keep the macroscopic convolution or blocking transformation as part of the state map. It cannot replace that transformation by the fixed-local spin projection. For nonlinear block majority, the absolute-coefficient method above loses an exponential factor in block volume, but the companion FKG argument removes this loss and gives polynomial constants. The local IIC convergence theorem still supplies no quantitative growing-support covariance-cancellation rate.

No regular-variation theorem or pure-power amplitude is obtained in this pass. The gained information is a precise valid diagonal regime, a rigorous actual-model obstruction outside that regime, and an explicit diagnosis of the majority route’s earlier coefficient bound. These determine what a further block estimate would have to change.
