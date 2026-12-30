# Lee–Yang coordinates for full-sequence field convergence

Research record, 2026-10-06. This is a conditional reduction and an unconditional finite-scale comparison, not a proof of the required three-dimensional Ising scaling limit. All other research units remain read-only.

## 1. Scope and verified inputs

The exact target is the infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\), with a fixed constant \(c>0\), a fixed exponent \(\Delta\in(1/2,1)\), and

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_xf(ax).
\]

The requested limit is along every \(a\downarrow0\), with every mixed Schwartz moment, a non-Gaussian law, the OS axioms, and the full Möbius covariance on separated finite-image configurations. This note addresses fixed pure-power normalization and full-sequence law convergence. It does not establish non-Gaussianity, the exponent, or conformal covariance.

The read snapshot is commit \(\mathtt{f0b3f4bdf6165b10c6b543626709258e0f2dc13d}\). Relevant independently examined notes in the first unit are:

* [The exact problem](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/input/problem.md).
* [One-test compactness](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/compactness-route.md): a bounded positive-test variance controls a common Schwartz covariance seminorm and all Ising moments; variance normalization gives tightness and uniform integrability.
* [Normalization flow](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md) and [scale drift](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/scale-drift.md): normalized covariance uniqueness forces regular variation; constant amplitude remains an additional requirement. The present note does not repeat the two-geometric-sequence theorem.
* [Source-weight comparison](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/source-weight-zero-comparison.md) and [local Lee–Yang response](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md): finite-support positive-source products and positive source-response velocities.

For the last input, the edge deletion/Rayleigh proof, singular-value propagation, erasure of the finite source support, and termwise derivative domination have been rederived. A synopsis appears in Section 7. The primary finite-graph Lee–Yang input was checked against Srivastava–Szegedy, [arXiv:1407.5991v1, Theorem 2 and Lemma 3](https://arxiv.org/html/1407.5991v1). No coupling monotonicity of higher cumulants is used.

The improvement over an \(\ell^1\) zero-mass variation budget is to preserve mass escaping to arbitrarily high zeros as a Gaussian variance contribution. That escape is compatible even with a non-Gaussian limiting law. After variance cancellation, the exact analytic response has a quadratic zero weight. The resulting convergence criterion requires a strictly weaker scale estimate than the full \(\ell^1\) budget.

## 2. Scalar product and compact spectral coordinates

For a nonzero finite-support weight \(w\ge0\), write

\[
S_w=\sum_xw_x\sigma_x,\qquad V_w=\mathbb ES_w^2,\qquad
M_w(z)=\mathbb E e^{zS_w/\sqrt{V_w}}.
\]

If \(\rho_j(w)>0\) are the ordered positive imaginary zero distances of the unnormalized mgf, counted with multiplicity, set

\[
p_j(w)=\frac{2}{V_w\rho_j(w)^2}.
\]

The weighted Lee–Yang theorem, boundedness of \(S_w\), and paired Hadamard factorization give

\[
p_1\ge p_2\ge\cdots>0,\qquad
\sum_jp_j=1,\qquad
M_w(z)=\prod_{j\ge1}\left(1+\frac{p_jz^2}{2}\right).
\tag{2.1}
\]

Boundedness makes the unnormalized mgf of exponential type. Pairing its zeros removes the genus-one exponential factors; spin-flip symmetry removes the remaining linear exponential. Comparing the coefficient of \(z^2\) gives the sum identity. In particular,

\[
|M_w(z)|\le e^{|z|^2/2}.
\tag{2.2}
\]

The root masses obey \(p_j\le1/j\). Their natural compactification consists of decreasing sequences \(p_j\ge0\) with \(\sum_jp_j\le1\), with missing mass

\[
g=1-\sum_jp_j.
\]

The associated entire function is

\[
M_p(z)=e^{gz^2/2}\prod_{j\ge1}\left(1+\frac{p_jz^2}{2}\right).
\tag{2.3}
\]

Only limits arising from actual laws are claimed to be mgfs. Arbitrary sequences in this larger compact parameter space need not yield positive-definite characteristic functions. The coefficient \(g\) describes a Gaussian factor in the entire-function representation; an independent Gaussian summand is not claimed unless the residual product is itself a characteristic function.

### Uniform finite-zero approximation

For any sequence as above, define

\[
T_J(p;z)=
\exp\left[\frac{z^2}{2}\left(1-\sum_{j\le J}p_j\right)\right]
\prod_{j\le J}\left(1+\frac{p_jz^2}{2}\right).
\]

Then, for every \(z\in\mathbb C\),

\[
\boxed{
|M_p(z)-T_J(p;z)|
\le \frac{|z|^4}{8}e^{|z|^2/2}\sum_{j>J}p_j^2
\le\frac{|z|^4e^{|z|^2/2}}{8(J+1)}.
}
\tag{2.4}
\]

Proof: replace each tail factor \(1+u_j\), \(u_j=p_jz^2/2\), by \(e^{u_j}\). The elementary estimate

\[
|e^u-1-u|\le \frac12|u|^2e^{|u|}
\]

and telescoping the product bound the accumulated error by \(e^{|z|^2/2}\sum_{j>J}|u_j|^2/2\). Infinite products follow by compact uniform convergence. Finally,

\[
\sum_{j>J}p_j^2\le p_{J+1}\sum_{j>J}p_j\le\frac1{J+1}.
\]

The approximation is analytic; no probability law for \(T_J\) is required.

For \(J\ge1\), the universal tail constant can be sharpened. With \(x=p_{J+1}\),

\[
\sum_{j>J}p_j^2\le x(1-Jx)\le\frac1{4J},
\qquad
|M_p(z)-T_J(p;z)|\le\frac{|z|^4e^{|z|^2/2}}{32J}.
\tag{2.4a}
\]

The squared-tail constant is sharp in the abstract parameter space, attained by \(2J\) equal masses \(1/(2J)\); no claim is made that these extremal parameters are actual Ising mgfs.

### Scalar convergence theorem

For any sequence of normalized positive-source Ising observables, the following are equivalent:

1. Their scalar laws converge.
2. Their entire mgfs converge locally uniformly.
3. Every ordered coordinate \(p_j\) converges.
4. The spectral probabilities
   \[
   \nu_p=g\delta_0+\sum_jp_j\delta_{p_j}
   \tag{2.5}
   \]
   converge weakly on \([0,1]\).

All scalar moments then converge. At finite lattice scale \(g=0\); a limiting \(g>0\) is permitted.

Equivalently, the squared root-mass sequences \((p_j^2)_j\) converge in \(\ell^1\). Coordinatewise convergence implies this because every squared tail has sum at most \(1/(J+1)\); the converse is immediate. The normalized law therefore has compact coordinates in the \(\ell^1\) space of squared masses, even when the unsquared masses are not \(\ell^1\)-Cauchy.

Proof:

* The product bound gives a uniform exponential moment bound, so scalar weak convergence implies all moments and locally uniform mgf convergence. Conversely, mgf convergence near zero gives characteristic convergence, or tightness plus identification.
* Coordinatewise convergence and (2.4) give locally uniform entire convergence, by first fixing \(J\) and then sending \(J\to\infty\).
* Any sequence of decreasing \(p\)'s has a coordinatewise convergent subsequence. If two possible coordinate limits produced the same entire mgf, their nonzero coordinates would be identical: the zeros of (2.3) are exactly \(\pm i\sqrt{2/p_j}\), with multiplicities, and its Gaussian factor has no zeros. Thus scalar convergence forces a unique coordinate limit.
* For a Lipschitz \(h\) with \(h(0)=0\),
  \[
  \int h\,d\nu_p=\sum_jp_jh(p_j),\qquad
  \left|\sum_{j>J}p_jh(p_j)\right|
  \le\frac{\operatorname{Lip}(h)}{J+1}.
  \]
  Hence coordinate convergence implies weak spectral convergence. Conversely, compactness of the coordinate space and injectivity of (2.5) give coordinate convergence: an atom at \(x>0\) has mass equal to \(x\) times the multiplicity of that coordinate, while the remaining mass is at zero.

There is also a global entire-function comparison, stronger than merely identifying limits:

\[
\boxed{
|M_p(z)-M_q(z)|
\le\frac{|z|^4}{8}e^{|z|^2/2}
\sum_j|p_j^2-q_j^2|.
}
\tag{2.6a}
\]

To prove it, interpolate \(p_j(s)=(1-s)p_j+s q_j\) and \(g(s)=1-\sum_jp_j(s)\). Differentiating \(e^{g(s)z^2/2}\prod_j(1+p_j(s)z^2/2)\), the variance cancellation gives

\[
-\frac{z^4}{4}\sum_j(q_j-p_j)p_j(s)
e^{g(s)z^2/2}\prod_{i\ne j}(1+p_i(s)z^2/2).
\]

Bound the product by \(e^{|z|^2/2}\) and integrate \(p_j(s)\) over \(s\in[0,1]\). The resulting sum is \(\frac12\sum_j|q_j-p_j|(p_j+q_j)=\frac12\sum_j|p_j^2-q_j^2|\), proving the displayed bound. The interpolation is used analytically, without assuming an intermediate probability law.

The same metric also directly controls spectral transport:
\[
W_1(\nu_p,\nu_q)\le\sum_j|p_j^2-q_j^2|.
\tag{2.6b}
\]
For a one-Lipschitz function h with h(0)=0 and x≥y≥0, the triangle inequality gives |xh(x)−yh(y)|≤(x−y)x+y(x−y)=x²−y². Pair the coordinates, sum, and apply Wasserstein duality. The constant one is sharp when q has no positive coordinates. The [addenda review](review-lee-yang-addenda.md) includes a strict-inequality example and an independent check.

For real \(r\), the transform has the exact representation

\[
\log M_p(r)=\int_{[0,1]}F_r(x)\,d\nu_p(x),\qquad
F_r(x)=\frac{\log(1+r^2x/2)}x,\quad F_r(0)=\frac{r^2}2.
\tag{2.6}
\]

Writing \(F_r(x)=\int_0^{r^2/2}(1+tx)^{-1}\,dt\) shows

\[
\operatorname{Lip}(F_r)\le \frac{r^4}8.
\]

Therefore two actual normalized laws in this class satisfy

\[
|\log M_p(r)-\log M_q(r)|
\le\frac{r^4}8W_1(\nu_p,\nu_q).
\tag{2.7}
\]

All normalized cumulants are encoded by spectral moments:

\[
\kappa_2=1,\qquad
\kappa_{2n}=
(-1)^{n-1}\frac{(2n)!}{n2^n}
\int x^{n-1}\,d\nu_p(x),\quad n\ge2.
\tag{2.8}
\]

Thus the fourth deficit is

\[
B:=3-\mathbb EX^4=3\int x\,d\nu_p(x).
\tag{2.9}
\]

The scalar limit is Gaussian exactly when \(\nu_p=\delta_0\). Non-Gaussianity is equivalent to at least one surviving positive root mass, but that condition alone does not determine the remaining scalar law.

## 3. Why total variation of all root masses is too strong

Let \(0<\alpha<1\), and let all spins below be independent symmetric Ising spins. Put

\[
X_N=\sqrt\alpha\,\sigma_0+
\sqrt{\frac{1-\alpha}{N}}\sum_{i=1}^N\sigma_i.
\tag{3.1}
\]

This is a zero-field ferromagnetic example with zero couplings, not the specified critical cubic model. Its mgf is exactly

\[
M_N(z)=
\cosh(\sqrt\alpha\,z)
\cosh\left(\sqrt{\frac{1-\alpha}{N}}\,z\right)^N
\longrightarrow
\cosh(\sqrt\alpha\,z)e^{(1-\alpha)z^2/2}.
\tag{3.2}
\]

The limit is the sum of an independent \(\sqrt\alpha\,\sigma_0\) and Gaussian of variance \(1-\alpha\). It is non-Gaussian, with fourth deficit \(2\alpha^2>0\).

The fixed spin contributes root masses

\[
a_j=\frac{8\alpha}{\pi^2(2j-1)^2},\qquad \sum_ja_j=\alpha.
\]

The \(N\) small spins contribute \(N\) copies of

\[
b_{N,j}=\frac{8(1-\alpha)}{N\pi^2(2j-1)^2}.
\]

The combined ordered coordinate sequence has total mass one for every \(N\), while every fixed coordinate converges to the corresponding fixed-spin coordinate and the limiting sum is only \(\alpha\). It cannot converge in \(\ell^1\). Any path with finite \(\ell^1\) total variation would be \(\ell^1\)-Cauchy, so such a budget cannot hold along a path attaining these marginals.

In contrast,

\[
\nu_\infty=(1-\alpha)\delta_0+\sum_ja_j\delta_{a_j},
\]

and

\[
\boxed{
W_1(\nu_N,\nu_\infty)
=\sum_{j\ge1}N b_{N,j}^2
=\frac{2(1-\alpha)^2}{3N}.
}
\tag{3.3}
\]

The first equality follows because \(\nu_N\) is obtained by moving the Gaussian mass at zero to positive locations while leaving the fixed-spin component unchanged. Such stochastic ordering on the line makes \(W_1\) equal to the difference of means. The last equality uses \(\sum_{j\ge1}(2j-1)^{-4}=\pi^4/96\).

Thus retaining Gaussian variance in the zero-state compactification is relevant even when the target limiting law is interacting in the weak sense of being non-Gaussian. No comparison-field conclusion is transferred to critical \(\mathbb Z^3\).

## 4. Exact geometric response with a quadratic spectral weight

Write \(t=\log(1/a)\), \(A f=-x\cdot\nabla f\), and for a fixed nonzero \(f\in C_c^\infty\), \(f\ge0\), let

\[
w_x(t)=f(e^{-t}x),\qquad
V_f(t)=w(t)^{\mathsf T}Gw(t),\qquad
k_f(t)=\frac12\partial_t\log V_f(t).
\]

Choose \(T_f\) sufficiently large that the positive open set of \(f\) contains sampled lattice points for all \(t\ge T_f\). Then \(w(t)\ne0\) and \(V_f(t)>0\) on this tail. All asymptotic formulas and integrals for this probe are restricted to \(t\ge T_f\). On every compact interval within the tail the support is contained in one finite set. The real zero derivative theorem gives

\[
a_{j,x}=\frac{F_x(\rho_jw)}
{w\cdot\nabla F(\rho_jw)}>0,\qquad
-\partial_t\log\rho_j=\ell_j:=\sum_x\dot w_xa_{j,x},
\]

and the barycenter

\[
\sum_jp_ja_{j,x}=\frac{(Gw)_x}{V_f}.
\]

Consequently

\[
\boxed{
\partial_t p_j=2p_j(\ell_j-k_f),\qquad
k_f=\sum_jp_j\ell_j.
}
\tag{4.1}
\]

Although every \(a_{j,x}\) is positive, \(\ell_j\) can have either sign for a general nonnegative test. A determining family must allow such tests; restricting to origin-centered monotone radial tests would not determine the full field.

Define

\[
L_f(t)=
\frac{\sum_x|\dot w_x(t)|(Gw(t))_x}{V_f(t)}.
\]

Positivity and the barycenter give

\[
\sum_jp_j|\ell_j|\le L_f(t),\qquad |k_f(t)|\le L_f(t).
\tag{4.2}
\]

For each fixed \(f\), \(L_f(t)\) is uniformly bounded at large \(t\). To see this without a critical exponent, use a fixed smooth nonnegative majorant of \(|Af|\) in the numerator and the one-test covariance bound. The denominator \(V_f/V_\psi\) is uniformly bounded below: \(f\) is bounded below on some fixed cube, and finitely many lattice translates of a subcube cover the support of the reference bump \(\psi\). Nonnegative covariances and the triangle inequality for the \(L^2\) norms of translated block sums give \(V_\psi\le C_f V_f\). This is exact lattice stationarity; no continuum translation invariance is assumed.

Put

\[
J_f(t)=\sum_jp_j(t)^2|\ell_j(t)-k_f(t)|.
\tag{4.3}
\]

This budget is exactly one quarter of the instantaneous \(\ell^1\) variation of the squared root masses:

\[
\sum_j|\partial_t(p_j^2)|=4J_f(t).
\tag{4.3a}
\]

Differentiating the product and using \(\sum_j\dot p_j=0\) yields the exact identity

\[
\boxed{
\partial_t M_{f,t}(z)=
-\frac{z^4}{2}
\sum_jp_j^2(\ell_j-k_f)
\prod_{i\ne j}\left(1+\frac{p_i z^2}{2}\right).
}
\tag{4.4}
\]

Indeed, the first derivative is \((z^2/2)\sum_j\dot p_jP_{-j}\). Subtracting \(P\sum_j\dot p_j=0\) replaces \(P_{-j}\) by \(-p_jz^2P_{-j}/2\), giving (4.4). Formula (4.2) dominates all relevant differentiated sums. Thus, for every complex \(z\),

\[
|\partial_tM_{f,t}(z)|
\le\frac{|z|^4}{2}e^{|z|^2/2}J_f(t).
\tag{4.5}
\]

For a \(C^1\), one-Lipschitz \(h\) with \(h(0)=0\),

\[
\partial_t\int h\,d\nu_f
=
2\sum_jp_j(\ell_j-k_f)
[h(p_j)+p_jh'(p_j)].
\]

Since \(|h(p)+ph'(p)|\le2p\),

\[
\boxed{
W_1(\nu_f(t_2),\nu_f(t_1))
\le4\int_{t_1}^{t_2}J_f(t)\,dt.
}
\tag{4.6}
\]

Lipschitz tests follow by approximation, or by absolute continuity of their compositions with the root coordinates. Therefore \(\int^\infty J_f(t)\,dt<\infty\) suffices for normalized scalar law convergence, and controls its entire mgf error by (4.5).

This is a weaker spectral weight than the earlier \(\sum_jp_j|\ell_j-k_f|\) budget. It remains a sufficient condition, not a necessary one: signed cancellations in (4.4) can be stronger.

### Only a growing finite set of roots needs new control

Ordering and (4.2) imply the unconditional tail estimate

\[
\boxed{
\sum_{j>J}p_j^2|\ell_j-k_f|
\le\frac{L_f(t)+|k_f(t)|}{J+1}
\le\frac{2L_f(t)}{J+1}.
}
\tag{4.7}
\]

For a radial nonincreasing origin-centered test, all \(\dot w_x\ge0\), hence \(L_f=k_f\), but that specialization is unnecessary.

Choose \(J(t)=\lceil(1+t)^{1+\varepsilon}\rceil\), \(\varepsilon>0\). The tail in (4.7) is integrable. Therefore the sole remaining scalar shape estimate in this sufficient criterion is

\[
\int^\infty
\sum_{j\le J(t)}p_j^2|\ell_j-k_f|\,dt<\infty.
\tag{4.8}
\]

This is an estimate on a slowly growing set of low ordered Lee–Yang zeros, with all omitted zeros controlled uniformly. Neither (4.8) nor convergence of every fixed low root has been proved for the critical three-dimensional model.

## 5. From positive probes to the whole field

Fix a nonnegative compact plateau bump \(\psi\), and define

\[
X_t(f)=V_\psi(t)^{-1/2}\sum_x\sigma_xf(e^{-t}x).
\]

The one-test argument supplies tightness in \(\mathcal S'\), a common Schwartz covariance seminorm, and all mixed moment bounds.

Construct a countable cone \(\mathcal C\) of nonnegative compact smooth tests as follows. Start with a countable rational vector subspace of real \(C_c^\infty\) functions that is dense in the Schwartz topology. For each generator \(g\), choose \(\eta\in C_c^\infty\), \(\eta\ge|g|\), and include \(\eta\) and \(\eta+g\), together with \(\psi\). Close under finite nonnegative rational sums. The real span of \(\mathcal C\) is dense in \(\mathcal S\).

For \(f\in\mathcal C\setminus\{0\}\), let

\[
v_f(t)=\frac{V_f(t)}{V_\psi(t)}.
\]

For each such \(f\), choose \(T_f\) as in Section 4. Then \(0<c_f\le v_f(t)\le C_f<\infty\) for \(t\ge T_f\), by the block comparison there.

**Whole-field criterion.** The full variance-normalized field \(X_t\) converges, with every mixed Schwartz moment, if and only if both conditions hold:

* \(v_f(t)\) converges for every \(f\in\mathcal C\setminus\{0\}\).
* For each such \(f\), every ordered coordinate \(p_j^f(t)\) converges.

Necessity follows from field convergence, uniform integrability, the positive variance bounds, and the scalar convergence theorem.

For sufficiency, the two conditions and Section 2 give convergence of every scalar moment of \(X_t(f)\), for every \(f\in\mathcal C\). The exact polarization identity

\[
\mathbb E\prod_{i=1}^nX_t(f_i)
=
\frac1{n!}
\sum_{B\subset\{1,\ldots,n\}}
(-1)^{n-|B|}
\mathbb E
X_t\left(\sum_{i\in B}f_i\right)^n
\tag{5.1}
\]

therefore gives all joint moments of cone tests. Every argument on the right is nonnegative, so no weighted Lee–Yang theorem for signed sources is being presumed. Multilinearity and the uniform moment estimates extend the unique moment limits to all Schwartz tests.

Every subsequence admits a field-law subsequence. Its moments must be the same unique limits. The Ising pairing bound gives exponential moments for every signed Schwartz probe by a nonnegative envelope, so the scalar moment problems are determinate. The same holds for all finite linear combinations of probes, identifying all finite-dimensional laws and hence the field law. Therefore all subsequences have one limit, giving full convergence. Uniform integrability supplies all requested mixed moment limits.

This is more than convergence of a fourth cumulant or a first zero. All fixed root coordinates are necessary in the scalar criterion; the collection of positive sources is what recovers joint laws.

**Non-Gaussian-anchor strengthening.** Close the cone additionally under integer translations in one coordinate direction; it remains countable and determining. The [fourth-moment reconstruction theorem](fourth-moment-variance-reconstruction.md), Sections 4–5, proves that if every standardized source shape converges and one limiting shape is non-Gaussian, all the relative variance limits above follow automatically. It uses only lattice moment inequalities and the native separated cross-covariance estimate. This removes the independent relative-variance condition in that case; the general criterion above also covers the case where every standardized source limit is Gaussian.

## 6. Fixed pure powers: the separate scalar amplitude

Let \(\kappa=3-\Delta\) be a candidate exponent. Define

\[
A_\psi(t)=e^{-2\kappa t}V_\psi(t).
\]

Under the whole-field conditions of Section 5, the fixed pure-power field

\[
e^{-\kappa t}\sum_x\sigma_xf(e^{-t}x)
=\sqrt{A_\psi(t)}\,X_t(f)
\]

has a finite nonzero full limit exactly when

\[
A_\psi(t)\longrightarrow A_\psi^\infty\in(0,\infty).
\tag{6.1}
\]

Sufficiency follows from multiplication by a convergent deterministic scalar. For necessity, the positive-test second moment is exactly \(A_\psi(t)\); the Ising compactness converse and fourth moment bound force uniform integrability under law convergence. A zero limiting variance forces the entire field to vanish by the one-test envelope, so a nonzero limit requires a positive finite limit.

The drift identities are

\[
\partial_t\log A_\psi=2(k_\psi-\kappa),\qquad
\partial_t\log v_f=2(k_f-k_\psi).
\tag{6.2}
\]

Consequently the following three estimates would prove the first two principal target clauses:

\[
\begin{aligned}
&\int^\infty(k_\psi(t)-\kappa)\,dt
&&\text{converges to a finite real number},\\
&\int^\infty(k_f(t)-k_\psi(t))\,dt
&&\text{converges for every }f\in\mathcal C\setminus\{0\},\\
&\int^\infty
\sum_{j\le\lceil(1+t)^{1+\varepsilon}\rceil}
(p_j^f(t))^2|\ell_j^f(t)-k_f(t)|\,dt
&&<\infty\quad\text{for every such }f.
\end{aligned}
\tag{6.3}
\]

Absolute integrability in the first two rows is sufficient but is not necessary; the relevant integrals are signed. The third row is likewise sufficient, and can be replaced by actual convergence of every fixed root coordinate. The contribution from all omitted roots is already summable by (4.7).

Each probe-dependent improper integral starts at its own sufficiently large \(T_f\); its value is unaffected for convergence purposes by changing this finite lower limit. No normalized root state is presumed to exist at a coarse mesh for which the sampled source vanishes.

The first row is the constant-amplitude problem. The second is convergence of relative covariance normalizations. The third is the full non-Gaussian shape problem, retaining all higher moments. No row follows from an exponent window, tightness, a unique two-point candidate, endpoint exclusion, or positivity of raw zero velocities.

With the additional closure and one non-Gaussian anchor described in Section 5, the second row is a consequence of the third row and need not be proved separately. The same anchor theorem then forces regular variation and identifies the exponent in its scaling cocycle. The first row still asks for the additional finite nonzero amplitude; it is not supplied by regular variation.

If these conditions held and at least one limiting \(\nu_f\) were not \(\delta_0\), Section 2 would also supply a non-Gaussian witness. Euclidean and Möbius covariance would still require their own established implication or proof. This note supplies no strict bound on \(\Delta\) and no special conformal Ward identity.

## 7. Audit of the source derivative input

For clarity, the exact Ising information used in Section 4 can be checked without importing higher-cumulant coupling monotonicity.

For a finite graph, let \(F(\theta)=\mathbb E e^{i\sum\theta_x\sigma_x}\), real on real \(\theta\). Under the Möbius change \(z_x=(1+it_x)/(1-it_x)\), the multivariate Lee–Yang theorem implies real stability of

\[
P(t)=\mathbb E\prod_x(1+it_x\sigma_x).
\]

A real bivariate stable multiaffine polynomial \(a+bs+ct+dst\) has \(bc-ad\ge0\), as follows by solving its root in \(s\) for \(\operatorname{Im}t>0\). Specialization to real values and \(t_x=\tan\theta_x\) therefore give

\[
H_xH_y-HH_{xy}\ge0
\]

for every zero-field Ising characteristic function \(H\).

Delete an edge \(xy\) of strength \(J>0\), retaining the original normalizing partition function for the deleted-edge function \(H\). Then

\[
F=\cosh J\,H-\sinh J\,H_{xy}.
\]

Inverting this relation and inserting it into the preceding Rayleigh inequality gives

\[
F^2+F_x^2+F_y^2+F_{xy}^2
\le2\coth(2J)(F_xF_y-FF_{xy}).
\tag{7.1}
\]

All terms are bounded local expectations when the field support is finite, so (7.1) passes to the infinite free state.

For \(R_x=(F^2+F_x^2)^{1/2}\), the matrix
\[
\begin{pmatrix}F&F_x\\F_y&F_{xy}\end{pmatrix}
\]
has singular-value ratio at most \(\coth J\), by (7.1). Hence

\[
R_y(\theta+\delta e_x)\le\coth J\,R_x(\theta),\qquad
R_x(\theta+\delta e_x)=R_x(\theta).
\]

Erase the phases while following a finite nearest-neighbor walk through their support. The final amplitude is one, so \(R_x\ge(\tanh J)^m>0\), where \(m\) is the walk length. Thus at every real zero all \(F_x\) are nonzero, and (7.1) forces a common sign throughout the connected lattice.

Implicit differentiation gives \(a_{j,x}>0\) and the zero velocity. Fixing an anchor with \(w_y>0\), the edge ratio bound gives

\[
a_{j,x}\le(\coth J)^{d(x,y)}/w_y
\]

uniformly in the root index. On compact source/time intervals this dominates derivatives of the summable inverse-square zero masses. Differentiating \(2\sum_j\rho_j^{-2}=V_w\) proves the barycenter, hence (4.1)–(4.2).

The constants deteriorate with source diameter. This audit establishes the exact formulas, but supplies no new macroscopic decay for the centered velocities. That decay is precisely the open quantity in (6.3).

## 8. What remains worth attacking

The new finite-root approximation and tail estimate remove the need to control arbitrary large-index zeros in total variation. A useful next Ising-specific calculation is now sharply posed: bound the centered source responses of the first \(\lceil(1+t)^{1+\varepsilon}\rceil\) ordered roots for a determining family of positive probes. With a persistent non-Gaussian anchor, the separate relative variance drifts are recovered by the fourth-moment theorem; without that anchor they retain the role stated in Section 5.

The existing first-zero covariance cone, even if extended to the cubic lattice, would control only one of these coordinates and does not automatically imply (4.8). The exact centering by \(k_f\), and the possibility of distinct responses at different zeros, must remain in the calculation. A finite-dimensional low-root dissipation identity or a convergent signed resolvent in (4.4) would be substantially stronger than raw-source monotonicity.

At present, neither the amplitude integral nor this low-root convergence has been proved. The original problem is open within this research unit.
