# Replica overlap and its sparse observation channel

Written 2026-10-02. Along the selected Coulomb sequence, the normalized product of two independent lattice replicas converges jointly with their spin fields to the product of two independent Coulomb fields. Independent sparse observations of the overlap add ordinary three-dimensional white noise, including in the law conditional on the sampling mask. This identifies a finite-probe observation channel at precisely the inverse-bubble pin density appearing in [the reveal response](overlap-reveal-response.md).

The conditional Ginibre inequality imposes an additional constraint: a hypothetical Coulomb selector must retain nonvanishing information about squared replica smears beyond a fixed, externally smoothed overlap observation. The result quantifies that residual information; it does not identify the full microscopic pin sigma-field with the limiting channel, establish positive-density reveal stability, or exclude the Coulomb branch.

The later [continuum information theorem](continuum-overlap-information.md) computes even and odd prediction orders for the entire noisy product field on a bounded region. Combined with the separate [sitewise Gaussian channel](soft-overlap-response.md), it forces a positive gap between microscopic and continuum optimal even-target prediction variances on the hypothetical selector. That result uses Gaussian site observations; it does not assert sufficiency of the Bernoulli pin experiment studied here.

## Setting

Use two independent copies \(\sigma,\sigma'\) of the prescribed critical free state. On the quadratic selector of [the Euclidean tangent theorem](euclidean-tangent-field.md#the-quadratic-upper-growth-branch), write

\[
\begin{gathered}
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
b_N=(N^3\chi_N)^{-1/2},\\
X_N(f)=b_N\sum_xf(x/N)\sigma_x,\qquad
X'_N(f)=b_N\sum_xf(x/N)\sigma'_x,\\
C(x)=\frac1{I_Q|x|},\qquad I_Q=\int_{[-1,1]^3}|x|^{-1}\,dx.
\end{gathered}
\tag{1}
\]

The established selector gives joint strong-\(\mathcal S'\) convergence, with all moments, to independent Coulomb fields \(\Phi,\Phi'\). Fix any \(a\in(3/2,2)\). At all sufficiently large selected scales,

\[
\frac{\chi_r}{\chi_N}\le C_a(r/N)^a\quad(1\le r\le N),
\qquad \chi_N\ge c_aN^a,\qquad
\chi_N\le CN^2,
\tag{2}
\]

and susceptibility ratios at fixed larger radii are uniformly bounded. This note retains that selector. It does not impose (2) on every Coulomb-convergent sequence.

Set \(\rho_x=\sigma_x\sigma'_x\), and define the overlap field

\[
\Psi_N(h)=\frac1{\chi_N}\sum_x h(x/N)\rho_x.
\tag{3}
\]

All tests are real Schwartz functions unless a compact support is explicitly required.

## Product field limit

There is a well-defined random tempered distribution \(\Psi=\Phi\Phi'\), where the product is defined by the \(L^2\) limit of simultaneous mollification of the two independent fields. Then

\[
\boxed{
(X_N,X'_N,\Psi_N)\ \Longrightarrow\ (\Phi,\Phi',\Phi\Phi')
\quad\text{in }(\mathcal S')^3,
}
\tag{4}
\]

with every mixed Schwartz moment. Its covariance is

\[
\boxed{
\mathbb E\Psi(h)\Psi(k)
=\iint h(x)k(y)C(x-y)^2\,dx\,dy
=\frac1{I_Q^2}\iint\frac{h(x)k(y)}{|x-y|^2}\,dx\,dy.
}
\tag{5}
\]

There is no factor two: the factors in the product are independent replicas. Odd moments vanish. At even order, the moment density is the square of the Coulomb Wick density, so this overlap field is not itself an Ising magnetization tangent.

### Ultraviolet estimate

MMS and (2) give, on an inner shell of radius \(r\),

\[
G(x)\le C_a\chi_N N^{-a}r^{a-3}.
\]

Since \(2a-3>0\), shell summation, with the origin treated separately, yields

\[
\boxed{
\frac{N^3}{\chi_N^2}
\sum_{|z|_\infty\le\varepsilon N}G(z)^2
\le C_a\bigl(\varepsilon^{2a-3}+N^{3-2a}\bigr)
\quad(0<\varepsilon\le1).
}
\tag{6}
\]

If \(\varepsilon N<1\), only the second term is needed. The same argument and fixed-radius susceptibility comparison bound the left side on every fixed macroscopic cube. This is the ultraviolet input that is unavailable at \(a=3/2\).

For clarity, use the piecewise constant field

\[
\varphi_N(x)=\sqrt{\frac{N^3}{\chi_N}}\,
\sigma_{\lfloor Nx\rfloor},
\qquad
C_N(x,y)=\mathbb E\varphi_N(x)\varphi_N(y).
\tag{7}
\]

Its distributional pairing differs from \(X_N(f)\) by replacing \(f(u/N)\) with its average on the corresponding lattice cell. That difference is \(O_f(N^{-1})\) in the common variance seminorm, and similarly in every fixed moment by pairing. Thus \(\varphi_N\) has the same spin-field limit. Define \(\varphi'_N\) from the independent replica.

Locally uniform separated covariance convergence identifies \(C_N(x,y)\to C(x-y)\) away from the diagonal. Estimate (6) controls its squared mass near that diagonal. Consequently, on every compact product set,

\[
C_N\longrightarrow C(x-y)\quad\text{in }L^2.
\tag{8}
\]

Boundary rounding changes only the constants in (6). The continuum kernel \(C\) is square integrable locally in three dimensions.

### Mollified product

Let \(\eta\) be a nonnegative even compact smooth mollifier, and put

\[
Q_N(h)=\int h\varphi_N\varphi'_N,
\qquad
Q_{N,\varepsilon}(h)
=\int h(x)(\varphi_N*\eta_\varepsilon)(x)
(\varphi'_N*\eta_\varepsilon)(x)\,dx.
\tag{9}
\]

For compact smooth \(h\), cell averaging and (6) give
\(\|Q_N(h)-\Psi_N(h)\|_2\to0\). Independence of the replicas gives the exact covariance calculation

\[
\begin{aligned}
\mathbb E|Q_N(h)-Q_{N,\varepsilon}(h)|^2
=\iint h(x)h(y)\bigl[&C_N(x,y)^2
-2(C_N*_{2}\eta_\varepsilon)(x,y)^2\\
&+(\eta_\varepsilon*_{1}C_N*_{2}\eta_\varepsilon)(x,y)^2\bigr]\,dx\,dy.
\end{aligned}
\tag{10}
\]

For fixed \(\varepsilon\), (8) passes each squared kernel to its continuum counterpart. Convolution is continuous in local \(L^2\) after enlarging the compact set. Sending \(\varepsilon\downarrow0\) then gives

\[
\lim_{\varepsilon\downarrow0}\limsup_N
\mathbb E|Q_N(h)-Q_{N,\varepsilon}(h)|^2=0.
\tag{11}
\]

The same calculation with \(C\) defines \(\int h(\Phi*\eta_\varepsilon)(\Phi'*\eta_\varepsilon)\) as an \(L^2\)-Cauchy family. Its limit is independent of the mollifier. At fixed \(\varepsilon\), the compact-test functional in (9) is continuous on the pair of distribution spaces. The spin-field convergence, followed by (11), therefore proves joint finite-probe convergence in (4) and identifies (5).

### Moment and Schwartz control

Let \(p_m=(2m-1)!!\). Squaring the Ising pairing inequality and applying \((\sum_{P=1}^{p_m}u_P)^2\le p_m\sum_Pu_P^2\) gives

\[
\boxed{
\mathbb E|\Psi_N(h)|^{2m}
\le p_m^2\,
\bigl[\mathbb E\Psi_N(|h|)^2\bigr]^m.
}
\tag{12}
\]

For signed \(h\), first take absolute values in the expanded moment. Repeated lattice sites are covered by the original pairing bound. The remaining pairing integrals factor, proving (12).

The overlap variance of every translated unit-cube envelope is uniformly bounded by (6) and the fixed-radius comparison. Partition space into such cubes and use covariance Cauchy–Schwarz. For a sufficiently large fixed \(L\),

\[
\sup_N\mathbb E\Psi_N(|h|)^2
\le C_L\left[\sup_x(1+|x|)^L|h(x)|\right]^2.
\tag{13}
\]

The same estimate makes the Schwartz tail outside a large cube vanish uniformly. Equation (12) upgrades that tail control to every fixed moment. These continuous-seminorm bounds give strong-\(\mathcal S'\) tightness by the criterion already used in [the compactness proof](compactness-route.md#one-test-compactness-criterion). They also give uniform integrability of every mixed moment with the two spin fields. Thus (4) extends from compact probes to all Schwartz probes and to the stated strong-dual law convergence.

For example, if \(h\ge0\) is nonzero and compact smooth, put \(T_h=\sqrt h\,C\sqrt h\) as an operator on \(L^2\). It is positive and Hilbert–Schmidt by (5). Finite-rank approximation of the independent Gaussian bilinear form gives

\[
\kappa_4(\Psi(h))=6\operatorname{Tr}(T_h^4)>0.
\tag{14}
\]

This non-Gaussianity of the replica product is fully consistent with Gaussianity of each spin-field factor. It supplies no non-Gaussian witness for the original spin field.

## Sparse overlap observation

Let \(B_{N,x}\) be independent Bernoulli variables, independent of both spin replicas, with parameter \(s_N\) such that

\[
\tau_N:=\frac{s_N\chi_N^2}{N^3}\longrightarrow\tau\in(0,\infty).
\tag{15}
\]

The selector implies \(s_N\to0\). For compact smooth overlap tests, put

\[
\Psi_N^s(h)=\frac1{s_N\chi_N}\sum_xB_{N,x}h(x/N)\rho_x,
\qquad E_N(h)=\Psi_N^s(h)-\Psi_N(h).
\tag{16}
\]

Then, jointly with every fixed finite collection from \((X_N,X'_N,\Psi_N)\),

\[
\boxed{
E_N\Longrightarrow\tau^{-1/2}W_3,
\qquad \Psi_N^s\Longrightarrow\Phi\Phi'+\tau^{-1/2}W_3,
}
\tag{17}
\]

with every mixed moment, where \(W_3\) is standard three-dimensional white noise independent of both Gaussian fields.

Given the entire spin replicas, the sampling noise is a sum of independent centered Bernoulli terms. Its covariance is deterministic:

\[
\mathbb E_B[E_N(h)E_N(k)\mid\sigma,\sigma']
=\frac{1-s_N}{s_N\chi_N^2}\sum_xh(x/N)k(x/N)
\longrightarrow\tau^{-1}\int hk.
\tag{18}
\]

The largest summand coefficient is at most

\[
\frac{C_h}{s_N\chi_N}
=\frac{C_h\chi_N}{\tau_NN^3}\longrightarrow0.
\tag{19}
\]

For every fixed order \(r\ge3\), the conditional cumulant is bounded by a constant times the \((r-2)\)-th power of (19) times the total variance. The characteristic-function remainder obeys the analogous third-moment estimate. Both vanish uniformly in the entire replicas. This proves a stable version of (17), against every uniformly bounded, possibly scale-dependent function of the two spin configurations. Conditional moment expansion and (12) prove all mixed-moment statements.

There is also convergence given the sampling mask. If \(V_N\) is any fixed finite vector from \((X_N,X'_N,\Psi_N,E_N)\), and \(V\) is its limit, then

\[
\boxed{
\mathbb E_{\sigma,\sigma'}[H(V_N)\mid B_N]
\longrightarrow\mathbb EH(V)
\quad\text{in }L^2(\mathbb P_B)
}
\tag{20}
\]

for every bounded continuous \(H\) and every polynomial \(H\).

To prove this, take two independent pairs of spin replicas sharing the same mask. The cross covariance of their sampling noises is the prefactor \(N^3(1-s_N)/(s_N\chi_N^2)\), tending to \(\tau^{-1}\), times

\[
Z_N(u)=N^{-3}\sum_xu(x/N)\sigma_x\sigma'_x\widetilde\sigma_x\widetilde\sigma'_x,
\qquad u=hk.
\]

It has mean zero, is deterministically bounded, and satisfies

\[
\mathbb EZ_N(u)^2
=N^{-6}\sum_{x,y}u(x/N)u(y/N)G(x-y)^4
\le C_u\frac{\chi_N^2}{N^6}\longrightarrow0.
\tag{21}
\]

Use \(G^4\le G^2\) and the fixed-radius version of (6). Deterministic boundedness upgrades this to every finite \(L^p\). The uniform higher Bernoulli cumulant estimate then makes the two shared-mask vectors converge to independent copies, including all moments. The first and second moments of the conditional expectation in (20) prove the claim.

Equation (20) concerns finitely many probes and says nothing about sufficiency for the sigma-field of every observed overlap spin.

## A necessary residual in microscopic prediction

Fix nonzero nonnegative compact smooth functions \(f,h\). Let a fixed bounded set \(D\) contain \(\operatorname{supp}h\), and observe every overlap spin with \(x/N\in D\) and \(B_{N,x}=1\), together with the mask. Denote that sigma-field by \(\mathcal P_N\). Define

\[
A_N=\left(\frac{X_N(f)+X'_N(f)}2\right)^2,
\qquad
D_N=\left(\frac{X_N(f)-X'_N(f)}2\right)^2.
\tag{22}
\]

The letter \(D_N\) here denotes the squared minus smear, not the spatial observation set. The [conditional-overlap Ginibre argument](overlap-reveal-response.md#exact-response-under-random-revelation) applies to every realized finite pin set. If

\[
F_N=\mathbb E[A_N\mid\mathcal P_N],\qquad
G_N=\mathbb E[D_N\mid\mathcal P_N],
\]

then

\[
\frac18\kappa_4(X_N(f))
\le\operatorname{Cov}(F_N,G_N)\le0.
\tag{23}
\]

Indeed, the full covariance is \(\kappa_4(X_N(f))/8\), and both the averaged conditional covariance and the covariance of the conditional means are nonpositive. The mask is independent of the two replicas, so averaging over masks preserves the inequalities. Moment convergence to the Coulomb field implies

\[
\operatorname{Cov}(F_N,G_N)\longrightarrow0.
\tag{24}
\]

To make a finite continuous observation without exact discrete encoding, add an independent standard Gaussian \(Z\) and fix \(\eta>0\). Put

\[
U_N=\Psi_N^s(h)+\eta Z,
\qquad \mathcal C_N=\sigma(B_N,U_N),
\qquad
\widehat F_N=\mathbb E[A_N\mid\mathcal C_N],\quad
\widehat G_N=\mathbb E[D_N\mid\mathcal C_N].
\tag{25}
\]

The larger sigma-field \(\sigma(\mathcal P_N,Z)\) contains \(\mathcal C_N\), and its predictors of \(A_N,D_N\) are still \(F_N,G_N\).

In the limit write

\[
\begin{gathered}
A=\left(\frac{\Phi(f)+\Phi'(f)}2\right)^2,\qquad
D=\left(\frac{\Phi(f)-\Phi'(f)}2\right)^2,\\
S=(\Phi\Phi')(h),\quad v=\|h\|_2^2,\quad
U_\tau=S+\sqrt{v/\tau+\eta^2}\,Z,\\
d=\operatorname{Cov}(A,S)=-\operatorname{Cov}(D,S)
=\frac12\int h(x)(C*f(x))^2\,dx>0.
\end{gathered}
\tag{26}
\]

Here \(A,D\) are independent, because the Gaussian plus and minus fields are independent. For all sufficiently small fixed \(\tau>0\), define

\[
q_\tau=-\operatorname{Cov}\bigl(\mathbb E[A\mid U_\tau],
\mathbb E[D\mid U_\tau]\bigr).
\]

Then

\[
\boxed{
q_\tau=\frac{d^2}{v}\tau+o(\tau)>0,
\qquad
\liminf_{N\to\infty}\mathbb E|F_N-\widehat F_N|^2\ge q_\tau,
\qquad
\liminf_{N\to\infty}\mathbb E|G_N-\widehat G_N|^2\ge q_\tau.
}
\tag{27}
\]

The limits have the order indicated: first the selected lattice limit at each fixed \(\tau\), then the expansion as \(\tau\downarrow0\). In particular, this hypothetical Gaussian branch must have microscopic pin information that the fixed externally smoothed scalar overlap observation does not retain.

### Regression continuity with external Gaussian noise

The conditional laws of \((A_N,D_N,\Psi_N^s(h))\) given the mask converge in probability with all polynomial moments, by (20). Convolution in the last coordinate with the fixed variance \(\eta^2\) makes the predictor covariance a continuous functional of these laws.

Here is the needed elementary justification. For a law of \((T,V)\), the density of \(V+\eta Z\) is \(p(u)=\mathbb E\gamma_\eta(u-V)>0\), and its prediction numerator is \(m_T(u)=\mathbb E[T\gamma_\eta(u-V)]\). Weak convergence and uniform integrability give locally uniform convergence of \(p\) and the numerators. Thus integrals of \(m_Tm_R/p\) converge on every compact interval. Their tails are controlled by conditional Cauchy–Schwarz and

\[
\int_{|u|>L}\frac{|m_T(u)|^2}{p(u)}\,du
\le\mathbb E[T^2\mathbf1_{\{|V+\eta Z|>L\}}].
\tag{28}
\]

Uniform higher moments make the right side vanish uniformly. Passing to almost-sure subsubsequences of the conditional laws proves the same convergence in probability over masks. Conditional predictor variances are bounded by the mask-independent second moments of \(A_N,D_N\), so expectations converge as well. Consequently,

\[
\operatorname{Cov}(\widehat F_N,\widehat G_N)
\longrightarrow
\operatorname{Cov}\bigl(\mathbb E[A\mid U_\tau],\mathbb E[D\mid U_\tau]\bigr).
\tag{29}
\]

The external Gaussian in (25) is material to this argument. Convergence of discrete probe laws alone does not guarantee convergence of their regression operators.

### Small-signal calculation and hidden residual

For centered random variables \(T,R\) and a centered scalar signal \(S\) of the present Gaussian-polynomial form, independent standard Gaussian observation noise gives

\[
\operatorname{Cov}\bigl(\mathbb E[T\mid\sqrt u S+Z],
\mathbb E[R\mid\sqrt u S+Z]\bigr)
=u\,\mathbb E[TS]\mathbb E[RS]+o(u)
\quad(u\downarrow0).
\tag{30}
\]

To check (30), relative to standard Gaussian density the prediction numerator is
\(\mathbb E[T\exp(\sqrt{u}\,zS-uS^2/2)]\). On \(|z|\le L_u\), with \(L_u\) a sufficiently large constant times \(\sqrt{\log(1/u)}\), its Taylor expansion is

\[
\sqrt{u}\,z\,\mathbb E[TS]+O\bigl(u(1+z^2)\bigr).
\]

The same expansion makes the denominator \(1+O(u(1+z^2))\) on this interval. It is also at least \(\exp(-u\mathbb ES^2/2)\) by Jensen and \(\mathbb ES=0\). The remainders are uniform there: these second Gaussian chaoses have finite exponential moments of their absolute values at sufficiently small parameter, including after multiplication by the needed polynomial factors. Outside this interval, (28), with \(V=\sqrt u S\), bounds the contribution by
\(\mathbb E[T^2\mathbf1_{\{|Z+\sqrt u S|>L_u\}}]\). Splitting between \(|Z|>L_u/2\) and \(|S|>L_u/(2\sqrt u)\), Gaussian and exponential tails make it \(o(u)\). The same holds for \(R\), proving (30).

Apply (30) with centered \(A,D\) and
\(u=(v/\tau+\eta^2)^{-1}=\tau/v+O(\tau^2)\). Equation (26) gives the first assertion of (27). Finally, orthogonal projection through \(\mathcal C_N\subset\sigma(\mathcal P_N,Z)\) gives

\[
\operatorname{Cov}(F_N-\widehat F_N,G_N-\widehat G_N)
=\operatorname{Cov}(F_N,G_N)-\operatorname{Cov}(\widehat F_N,\widehat G_N)
\longrightarrow q_\tau.
\tag{31}
\]

Flipping the entire second replica and the external Gaussian exchanges the plus/minus smears and sends the observed scalar to its negative. Thus the two residual variances in (31) are equal at every lattice scale. Cauchy–Schwarz bounds each from below by the absolute residual covariance. This proves (27).

### The hidden even source statistic

The residual can be identified more precisely using the [source-information identity](overlap-pin-current.md#exact-information-balance). Let \(S_N\) be the realized pin set inside the observation region, and put \(v_{f,N}=\mathbb E X_N(f)^2\). For this probe, let \(p_{S_N}\) be the original overlap-pattern law and \(q_{S_N}^0\) the average of the two source-color pattern laws defined there. Their scalar likelihood ratios are understood through free-box exhaustion at fixed \(N,S_N\). Then

\[
\begin{gathered}
\Lambda_N=\frac{q_{S_N}^0(\rho_{S_N})}{p_{S_N}(\rho_{S_N})},\qquad
\mathcal E_N=F_N+G_N
=\mathbb E\!\left[\frac{X_N(f)^2+X'_N(f)^2}{2}\,\middle|\,\mathcal P_N\right]
=v_{f,N}\Lambda_N,\\
\mathcal O_N=F_N-G_N
=\mathbb E[X_N(f)X'_N(f)\mid\mathcal P_N],\\
\widehat{\mathcal E}_N=\widehat F_N+\widehat G_N
=\mathbb E[\mathcal E_N\mid\mathcal C_N],\qquad
\widehat{\mathcal O}_N=\widehat F_N-\widehat G_N
=\mathbb E[\mathcal O_N\mid\mathcal C_N].
\end{gathered}
\tag{32}
\]

The likelihood ratio \(\Lambda_N\) is even under inversion of all observed overlap colors. It measures the source-induced change of current geometry, while \(\mathcal O_N\) is the odd source-color statistic. Expanding the difference of the two residual variances and applying (31) gives

\[
\boxed{
\begin{aligned}
&\operatorname{Var}(\mathcal E_N-\widehat{\mathcal E}_N)
-\operatorname{Var}(\mathcal O_N-\widehat{\mathcal O}_N)
\longrightarrow4q_\tau,\\
&\liminf_{N\to\infty}
v_{f,N}^2\,
\mathbb E\left|\Lambda_N-
\mathbb E[\Lambda_N\mid\mathcal C_N]\right|^2
\ge4q_\tau
=\frac{4d^2}{v}\tau+o(\tau)>0.
\end{aligned}
}
\tag{33}
\]

All variances and expectations include the sampling mask and the independent external Gaussian. The first line is exactly four times the residual covariance in (31); the second drops the nonnegative odd residual variance. Thus the hidden information necessarily includes an even source-geometry likelihood fluctuation of the stated size. This conclusion uses projection from the full microscopic pin data; it does not apply the conditional Ginibre inequality after coarsening to \(\mathcal C_N\).

## Scope and review

The product and sampling theorems describe joint finite observations under the hypothetical selected Coulomb branch. The conditional estimate (27) is a necessary microscopic information constraint on that branch. It concerns two replicas, random overlap pins, and squared bulk smears; it is different from the single-replica half-space regression theorem. It does not exclude Gaussian spin tangents or provide the uniform positive-density overlap-response estimate still missing in the non-Gaussian route.

Two independent complete written reviews passed the product, sampling, and externally smoothed regression arguments; a further complete reread included the even source-likelihood consequence (32)–(33). Checks covered the selected ultraviolet envelope, local covariance contraction, all Schwartz moments, strong-dual tightness, shared-mask conditioning, the independent observation noise, the small-signal expansion with exponential chaos tails, and every projection factor. Conditional Ginibre is used only with the full pin information. The reviews retained the distinction between a necessary hidden-information constraint and a contradiction or a microscopic sufficiency theorem.
