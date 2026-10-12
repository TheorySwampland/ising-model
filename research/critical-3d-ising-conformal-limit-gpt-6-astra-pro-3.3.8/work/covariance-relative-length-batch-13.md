# Covariance endpoint convergence and relative information length

Unit **Ising 3.3.8**, batch 13. Author: **audit_scale**.
Date: 2026-10-12 UTC. Status: author manuscript, pending a complete
independent nonauthor review.

The principal estimate compares two actual smoothed Ising vector laws by
their covariance **endpoint difference** and the length of their scores
relative to their respective matching Gaussian densities. Its constants
are uniform in the two times and in the length of the intervening time
interval. Thus convergence of the covariance matrix, together with finite
relative information length, suffices; absolute integrability of the
covariance derivative is unnecessary. The limiting law may be
non-Gaussian.

The original critical free, zero-field, nearest-neighbor state on Z³
is the underlying measure in the application. No cross-scale length
bound or convergence of its normalized covariance is proved here. Two
separate calibration examples use a fixed zero-coupling Ising product
measure. They establish strictness of the analytic criterion and failure
of an energy-only replacement within that broader Ising class. They are
not counterexamples for the prescribed critical cubic field.

## 1. Actual vectors, fixed noise and the relative score

Use the setting and paid moment bounds of
[batch-12 JI, Sections 1 and 4](joint-dilation-information-batch-12.md).
Write E for expectation in one fixed original Ising measure. For a
finite m and real t at least t₀ let
\[
 X_{t,i}=\sum_xc_{i,t}(x)\sigma_x,\qquad
 V_{t,i}=\partial_tX_{t,i}
        =\sum_x\dot c_{i,t}(x)\sigma_x .
 \tag{RL1}
\]
The coefficient maps are locally C¹ into ℓ¹. Suppose a nonnegative
summable array r_t dominates every coefficient and every velocity
coefficient in absolute value, and
\[
 E\left(\sum_xr_t(x)\sigma_x\right)^2\le H_0,\qquad H_0\ge1.
 \tag{RL2}
\]
The array r_t need not be differentiable. JI4, obtained by ordinary
even-moment domination with this positive envelope, supplies uniform
sub-Gaussian bounds for the joint vector (X_t,V_t). In particular
\[
 E e^{\theta\cdot X_t}
 \le e^{H_0\|\theta\|_1^2/2},\qquad
 C_t=E[X_tX_t^{\mathsf T}]\ge0,\qquad
 \|C_t\|_{\rm op}\le mH_0 .
 \tag{RL3}
\]
No Lee--Yang statement is applied to a signed source in this manuscript.

Fix a positive definite matrix D with eigenvalues between d₋ and d₊,
where d₋ is strictly positive. Independently of the spins let
G_D have the centered Gaussian law of covariance D. Put
\[
 U_t=X_t+G_D,\quad
 p_t(y)=E\,k_D(y-X_t),\quad
 \Sigma_t=C_t+D,\quad
 \gamma_t(y)=k_{\Sigma_t}(y).
 \tag{RL4}
\]
Here k_A is the centered Gaussian density of covariance A. The underlying
spin measure and the diagnostic noise matrix do not depend on t.
The vector X_t and C_t may be degenerate. Only the added noise is
required to be nondegenerate.

At every time the actual score and the Gaussian score are
\[
 a_t(y)=
 \frac{E[k_D(y-X_t)V_t^{\mathsf T}D^{-1}(y-X_t)]}{p_t(y)},
\]
\[
 g_t(y)=\frac12\left\{
 y^{\mathsf T}\Sigma_t^{-1}\dot C_t\Sigma_t^{-1}y
 -\operatorname{tr}(\Sigma_t^{-1}\dot C_t)\right\},
\quad
 \dot C_t=E[V_tX_t^{\mathsf T}+X_tV_t^{\mathsf T}],
 \tag{RL5}
\]
\[
 r_t^{\rm rel}=a_t-g_t,\qquad
 {\cal R}_D(t)=\int p_t(y)\,r_t^{\rm rel}(y)^2\,dy,\qquad
 {\cal L}_{s,t}=\int_s^t\sqrt{{\cal R}_D(v)}\,dv .
 \tag{RL6}
\]
The positive envelope r_t and the relative score \(r_t^{\rm rel}\)
are different objects. All information quantities in RL5--RL6 are
computed under the actual common-configuration mixture RL4. In
particular no fresh spin law is substituted at an intermediate scale.

The Hellinger convention in this note is
\[
 {\sf H}(p,q)=\|\sqrt p-\sqrt q\|_{L^2(dy)}.
 \tag{RL7}
\]
Its maximum for probability densities is \(\sqrt2\). With total
variation defined as half the L¹ difference,
\(\|p-q\|_{\rm TV}\le{\sf H}(p,q)\).

## 2. Uniform exponential moment and a fixed reference measure

Set
\[
 S=m(H_0+d_+),\quad
 \lambda=\frac1{4S},\quad
 \kappa=\frac{d_-}{2},\quad
 M=d_++mH_0,\quad
 \phi_*(y)=k_{\kappa I}(y).
 \tag{RL8}
\]
The coordinate sub-Gaussian bound and a union bound imply
\[
 {\mathbb P}(|U_t|>R)\le2m e^{-R^2/(2S)}.
\]
Integration of this tail gives, uniformly in t,
\[
 E e^{\lambda|U_t|^2}\le 1+2m=:K_{\exp}.
 \tag{RL9}
\]
For example the identity
\(Ee^{\lambda Z}=1+\int_0^\infty\lambda e^{\lambda z}
{\mathbb P}(Z>z)\,dz\), with \(Z=|U_t|^2\), gives this
constant because \(1/(2S)=2\lambda\).

Every \(\Sigma_t\) lies in the same compact matrix interval
\([d_-I,MI]\). Since \(\kappa I\le\Sigma_t\),
\[
 \frac{\phi_*(y)}{\gamma_t(y)}
 =\frac{\det(\Sigma_t)^{1/2}}{\kappa^{m/2}}
 \exp\left\{-\frac12y^{\mathsf T}
       (\kappa^{-1}I-\Sigma_t^{-1})y\right\}
 \le K_*:=\left(\frac M\kappa\right)^{m/2}.
 \tag{RL10}
\]
The reference \(\phi_*\) is fixed for the entire time interval, however
long. This comparison does not assert that p_t is comparable to its
matching Gaussian on all of space.

Define the relative square-root density
\[
 u_t(y)=\sqrt{\frac{p_t(y)}{\gamma_t(y)}}.
 \tag{RL11}
\]
The strictly positive Gaussian convolution and RL1 give pointwise C¹
differentiability. Direct differentiation, retaining the derivative of
the moving Gaussian, yields
\[
 \partial_tu_t=\frac12r_t^{\rm rel}u_t,\qquad
 \|\partial_tu_t\|_{L^2(\phi_*dy)}^2
 =\frac14\int\frac{\phi_*}{\gamma_t}
                  p_t(r_t^{\rm rel})^2dy
 \le\frac{K_*}{4}{\cal R}_D(t).
 \tag{RL12}
\]
Thus, with
\(\eta_{s,t}=\|u_t-u_s\|_{L^2(\phi_*dy)}\),
\[
 \eta_{s,t}\le\frac{\sqrt{K_*}}2{\cal L}_{s,t}.
 \tag{RL13}
\]
To justify the time integration, first use the pointwise fundamental
theorem on a compact interval and Minkowski's inequality. The right
side is locally finite: conditional Jensen in RL5 bounds
\(\int p_ta_t^2\le E[V_t^{\mathsf T}D^{-1}V_t]\), while the
uniform fourth moments and bounded \(\dot C_t\) bound
\(\int p_tg_t^2\). This also proves local absolute continuity into the
fixed L² space. Approximation by shorter compact intervals covers an
infinite value of RL6 trivially. Neither a derivative of r_t nor an
interval-length-dependent comparison constant enters RL12--RL13.

## 3. Endpoint covariance comparison

Fix s and t, and write
\[
 \delta=\|C_t-C_s\|_{\rm op}.
\]
On the compact matrix interval in Section 2, the resolvent identity
and differentiation of log determinant along the straight matrix
segment give
\[
 \|\Sigma_t^{-1}-\Sigma_s^{-1}\|_{\rm op}
      \le d_-^{-2}\delta,\qquad
 |\log\det\Sigma_t-\log\det\Sigma_s|
      \le m d_-^{-1}\delta.
\]
Consequently, for
\(b=\max\{m/(4d_-),\,1/(4d_-^2)\}\),
\[
 h_{s,t}(y):=\frac12\log\frac{\gamma_t(y)}{\gamma_s(y)}
 \quad\hbox{satisfies}\quad
 |h_{s,t}(y)|\le b\delta(1+|y|^2).
 \tag{RL14}
\]
These are endpoint bounds; no integration of \(\dot C\) is used.

Choose
\[
 \delta_0=\min\left\{1,\frac{\lambda}{4b}\right\}.
 \tag{RL15}
\]
For \(\delta\le\delta_0\), the elementary inequality
\(|e^h-1|\le |h|e^{|h|}\) and RL9 imply
\[
 \begin{aligned}
 &\|u_s(\sqrt{\gamma_t}-\sqrt{\gamma_s})\|_{L^2(dy)}^2\\
 &\quad=
 E_{p_s}\left[\left(
          \sqrt{\gamma_t(U_s)/\gamma_s(U_s)}-1\right)^2\right]\\
 &\quad\le b^2\delta^2 e^{2b\delta}
 E_{p_s}[(1+|U_s|^2)^2e^{2b\delta|U_s|^2}]
 \le K_{\rm cov}^2\delta^2 .
 \end{aligned}
 \tag{RL16}
\]
The last constant is uniform because \(2b\delta\le\lambda/2\);
the polynomial is absorbed by the remaining half of the exponential
moment in RL9. Notice that the expectation in this line is under p_s,
not under \(\gamma_s\).

The possibly unnormalized hybrid density
\[
 \widetilde p_{s,t}(y)=p_s(y)\frac{\gamma_t(y)}{\gamma_s(y)}
                     =\gamma_t(y)u_s(y)^2
 \tag{RL17}
\]
has a uniform tail in this same endpoint regime:
\[
 \int_{|y|>R}\widetilde p_{s,t}(y)\,dy
 \le e^{2b\delta}E_{p_s}
       [e^{2b\delta|U_s|^2}{\bf1}_{\{|U_s|>R\}}]
 \le K_{\rm hyb}e^{-\lambda R^2/2}.
 \tag{RL18}
\]
Indeed subtracting the exponent \(2b\delta\le\lambda/2\)
from \(\lambda\) leaves at least \(\lambda/2\). No normalization
or probability-law interpretation of the hybrid is needed. This tail
is the measure-change step that permits the use of u_s with
\(\gamma_t\) below.

## 4. The uniform two-time theorem

**Theorem 1.** Under RL1--RL3, with D fixed as above, there is a finite K
depending only on m, H₀, d₋ and d₊ such that for every s at most t,
\[
 \boxed{
 {\sf H}(p_t,p_s)
 \le K\|C_t-C_s\|_{\rm op}
       +K\eta_{s,t}^{\,\alpha}
 \le K\left\{\|C_t-C_s\|_{\rm op}
                 +{\cal L}_{s,t}^{\,\alpha}\right\},\qquad
 \alpha=\frac{\lambda\kappa}{1+\lambda\kappa}\in(0,1).
 }
 \tag{RL19}
\]
The constants do not depend on s, t, t−s, or the particular covariance
path between the endpoints. The first inequality also retains any
signed cancellation already present in \(u_t-u_s\).

**Proof.** First suppose \(\delta\le\delta_0\). Decompose exactly
\[
 \sqrt{p_t}-\sqrt{p_s}
   =\sqrt{\gamma_t}(u_t-u_s)
        +u_s(\sqrt{\gamma_t}-\sqrt{\gamma_s}).
 \tag{RL20}
\]
The second term is at most \(K_{\rm cov}\delta\) by RL16.
For the first term, on \(|y|\le R\) the Gaussian formula gives
\[
 \frac{\gamma_t(y)}{\phi_*(y)}
 =\frac{\kappa^{m/2}}{\det(\Sigma_t)^{1/2}}
   e^{y^{\mathsf T}(\kappa^{-1}I-\Sigma_t^{-1})y/2}
 \le e^{R^2/(2\kappa)}.
\]
The determinant prefactor is at most one, since
\(\Sigma_t\ge d_-I>\kappa I\). Hence the central L² norm is at most
\[
 e^{R^2/(4\kappa)}\eta_{s,t}.
 \tag{RL21}
\]
Outside this ball use \(\gamma_tu_t^2=p_t\) and
\(\gamma_tu_s^2=\widetilde p_{s,t}\), then the triangle inequality,
RL9 and RL18. The complementary L² norm is at most
\[
 \left(\int_{|y|>R}p_t\right)^{1/2}
 +\left(\int_{|y|>R}\widetilde p_{s,t}\right)^{1/2}
 \le K e^{-\lambda R^2/4}.
 \tag{RL22}
\]
In particular the unnormalized hybrid is explicitly paid; replacing
it by p_s without its ratio would be invalid.

For \(0<\eta_{s,t}\le1\), choose
\[
 R^2=
 \frac{\log(1/\eta_{s,t})}{1/(4\kappa)+\lambda/4}.
\]
RL21 and RL22 are then bounded by a constant times
\(\eta_{s,t}^{\lambda\kappa/(1+\lambda\kappa)}\).
If \(\eta_{s,t}=0\), let R tend to infinity in the same estimates.
If \(\eta_{s,t}>1\), the universal bound
\({\sf H}\le\sqrt2\) pays the claimed inequality directly.
This proves the first bound for small \(\delta\).

If \(\delta>\delta_0\), the same universal Hellinger bound is at most
\((\sqrt2/\delta_0)\delta\). Thus increasing K proves the first
bound for all endpoints. RL13 proves the second. All constants were
chosen from the uniform parameter interval, completing the proof. ∎

The Hölder exponent here is deliberately explicit; no optimality is
claimed. The new estimate is an endpoint comparison and not a claimed
smallness estimate for the actual original-model quantity
\({\cal L}_{s,t}\). The exact \(\dot C_t\) remains in RL5 and hence
in the residual. It has not been dropped from the physical score.

## 5. A strictly weaker sufficient convergence input

**Corollary 2.** In the same setting, suppose
\[
 C_t\longrightarrow C_\infty,\qquad
 \int_{t_0}^{\infty}\sqrt{{\cal R}_D(t)}\,dt<\infty.
 \tag{RL23}
\]
Then the unsmoothed laws of X_t converge as every real t tends to
infinity, and every fixed mixed moment converges to that of the same
limit.

**Proof.** Given large T, both terms in RL19 tend to zero uniformly
over \(t\ge s\ge T\). Thus the positive square roots \(\sqrt{p_t}\)
are Cauchy in L². Their limit is nonnegative and has norm one, so it
is the square root of a probability density and Hellinger, hence total
variation, convergence follows. RL3 makes the unsmoothed laws tight.
Every subsequential weak limit convolved with \(N(0,D)\) is the same
smoothed limit. The Gaussian characteristic factor
\(e^{-\xi^{\mathsf T}D\xi/2}\) never vanishes, so those unsmoothed
limits are equal. Tightness and uniqueness of subsequential limits
give convergence for every real time. The uniform exponential
moment bounds for X_t imply uniform integrability of every
fixed polynomial, yielding the mixed moments. ∎

The old sufficient input
[JI37--JI38](joint-dilation-information-batch-12.md) is equivalent,
up to constants, to finite full Fisher length:
\[
 \int\sqrt{{\cal J}_D(t)}\,dt<\infty
 \quad\Longleftrightarrow\quad
 \int\{\sqrt{{\cal R}_D(t)}+\|\dot C_t\|_{\rm F}\}\,dt<\infty.
 \tag{RL24}
\]
RL23 removes the second integral and instead asks for convergence of
its matrix primitive. Section 6 shows this increases the class of
admissible paths, including paths with a non-Gaussian joint limit.

For a discrete fixed physical scale ratio b₀>1, let
\(t_n=t_0+n\log b_0\), and write
\(\ell_n=\int_{t_n}^{t_{n+1}}\sqrt{{\cal R}_D(t)}\,dt\).
If \(\sum_n\ell_n<\infty\) and \(C_{t_n}\) is Cauchy, then
RL19 gives a unique unsmoothed limit along this discrete grid. For
the all-real-time conclusion it suffices additionally that
\[
 \sup_{t\in[t_n,t_{n+1}]}
       \|C_t-C_{t_n}\|_{\rm op}\longrightarrow0.
 \tag{RL25}
\]
The residual length inside a late band is at most \(\ell_n\to0\).
Theorem 1 applied inside that band and to arbitrary grid endpoints
then proves the all-real conclusion. Grid covariance convergence
alone would not supply RL25.

For the actual normalized field
\[
 X_{t,i}=A_{e^t}^{-1}\sum_xf_i(x/e^t)\sigma_x,\qquad
 A_L^2=E\left(\sum_x e^{-|x/L|^2}\sigma_x\right)^2,
 \tag{RL26}
\]
every fixed finite real Schwartz list satisfies RL1--RL3 by the
already proved JI29--JI33 tile envelope and normalization derivative
bound. Therefore Theorem 1 is an unconditional comparison for these
actual vectors. RL23, or its stated grid version, remains an additional
unpaid hypothesis for the prescribed model.

If RL23 holds for every finite prefix of a countable Schwartz-dense
determining family, the existing normalized strong-S′ tightness and
uniform Schwartz moment bounds combine with Corollary 2 to give a
unique normalized field and all real Schwartz mixed moments. This
uses exactly the field-level passage already described in JI38; no
uniformity in a growing m or vanishing D is asserted. A family
containing the reference Gaussian supplies a variance-one nonzero
witness. Pure-power normalization, non-Gaussianity of that same
field and full Möbius covariance remain separate requirements.

## 6. Strictness on one fixed Ising product space

This section constructs a calibration in the zero-coupling, zero-field
Ising product measure. This is a genuine fixed Ising probability
space and a locally C¹ path of finite linear spin sources. Its
couplings, geometry and source path are not those of RL26.

Let \(\sigma_0\) be one fair spin. Choose pairwise disjoint finite
blocks \(B_n\), disjoint from 0, with \(N_n=4^n\) sites, and put
\[
 Z_n=N_n^{-1/2}\sum_{x\in B_n}\sigma_x .
 \tag{RL27}
\]
The Z_n are independent and have variance one. Let
\(h(u)=3u^2-2u^3\) for \(0\le u\le1\); h is increasing,
\(h(0)=0,h(1)=1\), and its derivative vanishes at both endpoints.
For \(n\ge1,\ n\le t\le n+1\), put
\[
 \theta(t)=\frac\pi2h(t-n),\qquad
 a_n=1+\frac{(-1)^n}{n+2},\qquad
 a(t)=(1-h(t-n))a_n+h(t-n)a_{n+1},
\]
\[
 Y_t=\cos\theta(t)\,Z_n+\sin\theta(t)\,Z_{n+1},
 \qquad X_t=(\sigma_0,\ a(t)Y_t).
 \tag{RL28}
\]
At a joining time the two formulas give the same surviving block
and zero source derivative. Thus the coefficient map is locally C¹
into ℓ¹. At each time only two finite blocks and the fixed spin
occur. The positive coefficient-plus-velocity envelope has uniformly
bounded variance in this product measure. Both a and its derivative
are uniformly bounded, as is \(\theta'\).

Independence gives
\[
 C_t=\operatorname{diag}(1,a(t)^2)\longrightarrow I.
 \tag{RL29}
\]
Nevertheless a is monotone between its successive endpoint values,
and
\[
 \int_1^\infty\|\dot C_t\|_{\rm op}\,dt
 =\sum_{n\ge1}|a_{n+1}^2-a_n^2|=\infty .
 \tag{RL30}
\]
Indeed
\(|a_{n+1}-a_n|=1/(n+2)+1/(n+3)\), while \(a_{n+1}+a_n\)
is bounded below by a positive constant.

Fix diagonal noise \(D=\operatorname{diag}(v_1,v_2)\) with both
entries positive. The smoothed density is the product of a fixed
smoothed Rademacher density and the smoothed law of \(a(t)Y_t\).
The corresponding matching Gaussian likewise factorizes. The first
coordinate contributes zero to both time scores, so
\[
 {\cal R}_D(t)={\cal R}_{v_2}^{(2)}(t).
 \tag{RL31}
\]
This identity is important: the envelope for the whole vector has
a nonvanishing fourth defect because of \(\sigma_0\).

For the second coordinate alone write \(X_t^{(2)}=\sum c_x\sigma_x\)
and choose \(r_x=|c_x|+|\dot c_x|\). In the n-th band,
the coefficient sizes on its two blocks are bounded by
\(K N_n^{-1/2}\) and \(K N_{n+1}^{-1/2}\), respectively.
For independent fair spins their envelope variance and fourth defect
are exactly
\[
 H_t^{(2)}=\sum_xr_x^2\le K,\qquad
 \Delta_t^{(2)}
 =3(H_t^{(2)})^2-E\left(\sum_xr_x\sigma_x\right)^4
 =2\sum_xr_x^4\le K4^{-n}.
 \tag{RL32}
\]
Apply the already proved scalar case of JI17 to this second
coordinate. Its proof needs only the finite zero-field ferromagnetic
moment/positive-source facts and therefore applies to these
independent-spin sources. The uniform variance envelope and fixed
positive noise give
\[
 {\cal R}_D(t)\le K16^{-n},\qquad
 \int_1^\infty\sqrt{{\cal R}_D(t)}\,dt<\infty.
 \tag{RL33}
\]
The full-vector defect is never used as a vanishing quantity.

For completeness the limit in this example can be identified
directly. For fixed real z and sufficiently large n, the Taylor
formula \(\log\cos x=-x^2/2+O(x^4)\) gives uniformly in the band
\[
 \log E e^{izY_t}
 =N_n\log\cos(z\cos\theta/\sqrt{N_n})
  +N_{n+1}\log\cos(z\sin\theta/\sqrt{N_{n+1}})
 =-\frac{z^2}{2}+O_z(4^{-n}).
 \tag{RL34}
\]
Together with \(a(t)\to1\) and independence of \(\sigma_0\), this
proves \(X_t\Rightarrow(\sigma_0,G)\), with G a standard Gaussian
independent of \(\sigma_0\). This joint limit is non-Gaussian; its
first marginal has fourth cumulant −2.

The full Fisher length actually diverges, not merely its displayed
sufficient upper bound. Let \({\cal J}_D=\int p_ta_t^2\).
Differentiation of the second observed-coordinate variance gives
\[
 2a(t)a'(t)
 =E_{p_t}[(U_{t,2}^2-EU_{t,2}^2)a_t(U_t)].
 \tag{RL35}
\]
The fourth moments of \(U_{t,2}\) are uniformly bounded. Hence
Cauchy--Schwarz yields
\(\sqrt{{\cal J}_D(t)}\ge c|2a(t)a'(t)|\).
RL30 now gives
\[
 \int_1^\infty\sqrt{{\cal J}_D(t)}\,dt=\infty.
 \tag{RL36}
\]
Thus RL23 applies to a non-Gaussian limiting vector on one actual
Ising space where the older full-length criterion fails.

## 7. Finite relative energy and small adjacent increments do not suffice

A second product-Ising calibration shows why replacing relative
length by relative energy needs additional structure.
On one fixed space let \(\sigma_1,\sigma_2\) be independent fair
spins. For \(t\ge0\), set
\[
 \vartheta(t)=\log(t+e),\qquad
 X_t=\cos\vartheta(t)\sigma_1+\sin\vartheta(t)\sigma_2.
 \tag{RL37}
\]
Here \(C_t=1\) exactly, the positive source/velocity envelope is
uniformly bounded, and
\(EV_t^2=\vartheta'(t)^2=(t+e)^{-2}\).
For every fixed scalar noise variance v>0 the matching Gaussian is
constant, so g=0 and the relative and full Fisher informations agree.
Conditional Jensen in the actual mixture gives
\[
 0\le{\cal R}_v(t)={\cal J}_v(t)
 \le \frac{EV_t^2}{v}=\frac1{v(t+e)^2}.
 \tag{RL38}
\]
Thus \({\cal R}_v(t)\to0\) and
\(\int_0^\infty{\cal R}_v(t)\,dt<\infty\).

There is nevertheless no limiting law. At angles \(k\pi/2\)
the distribution is a fair sign, with fourth moment 1. At angles
\(k\pi/2+\pi/4\) it is that of
\((\sigma_1+\sigma_2)/\sqrt2\), with fourth moment 2. Each type occurs
at times tending to infinity. The two laws and their fixed Gaussian
convolutions are distinct. Consequently the family is not Cauchy
even after smoothing.

This also excludes a bare square-summability rule on a fixed physical
ratio grid. Let \(t_n=n\log b_0\) for fixed \(b_0>1\). The elementary
full-score Hellinger estimate and RL38 give
\[
 {\sf H}(p_{t_{n+1}},p_{t_n})
 \le\frac1{2\sqrt v}
    \log\frac{t_{n+1}+e}{t_n+e}
 =O_{b_0,v}(n^{-1}),
\quad
 \sum_{n\ge1}{\sf H}(p_{t_{n+1}},p_{t_n})^2<\infty.
 \tag{RL39}
\]
For each of the preceding target angles choose the nearest grid
time. The time error is bounded by \(\log b_0/2\), while
\(\vartheta'(t)\to0\), so the angle error tends to zero. The grid
itself therefore still has the two different subsequential limits.
Writing the physical radius as \(L=e^t\), this is precisely a grid
with fixed successive radius ratio. No property of critical
three-dimensional spatial dilation is claimed for this calibration.

## 8. Remaining input and source boundary

The new proved content is the uniform endpoint estimate RL19 and its
measure-change proof, the strictly weaker input RL23, and the two
explicit same-Ising-space calibrations. The Gaussian score still
contains the complete covariance drift. No small fourth defect is
assumed in Theorem 1 or Corollary 2. In particular their conclusions
can retain the original non-Gaussian target rather than automatically
select a Gaussianizing branch.

The relevant new equal-status peer proofs were read at main
f6a7a55ef8675b83486f9123b1b1ed530279616f. The detailed
[read-only audit](../msg/read-only-audit-scale-batch-13.md) records
the actual proof scope: unit 3.3.1 P57 still has its hidden-first-current
physical fee; unit 3.3.3 SSG still needs selected response mass and
original cumulative dose; unit 3.3.6 NB pays finite positive-source
response with an explicit quadratic boundary budget but gives no
quantitative fixed-ratio radius control. None supplies RL23 or its
covariance premise. Their report statements are not substituted for
cross-scale proof.

The theorem uses the completed batch-12 JI1--JI4 moment/score setting,
JI17 only for the second-coordinate calibration, and the existing
JI37--JI38 criterion as the comparison it improves. This author formed
the present endpoint proof and examples after that audit. Parent root
proposed seeking an actual cross-scale or weaker Cauchy route and
approved this specific writing assignment, but supplied no proof step
of RL14--RL22. Formation and independent review are recorded
separately in [the attempt note](../msg/relative-length-attempt-batch-13.md).

The actual critical normalized covariance convergence and relative
length remain unpaid. No original pure power, fixed amplitude,
positive Binder limit, full-sequence non-Gaussian field, missing OS
condition, smooth separated hierarchy or finite-admissible Möbius
covariance is obtained solely from this estimate.

No numerical experiment, finite graph enumeration or formal checker
was used as mathematical evidence. Only the three newly assigned
batch-13 paths of this unit were written.
