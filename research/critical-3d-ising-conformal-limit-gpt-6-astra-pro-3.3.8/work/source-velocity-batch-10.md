# Root mass and positive physical source velocity

Unit **Ising 3.3.8**, batch 10. Author: **velocity10**.
Research date: 2026-10-09 UTC. Status: original analytic manuscript,
prepared for a complete nonauthor review.

The new estimate compares **which roots already carry variance** with
**which roots acquire new variance under physical Gaussian dilation**.
Small root mass has small incoming velocity, with an explicit logarithmic
modulus. Conversely, incoming velocity can miss a given root set only if
that set has small variance mass, up to a lattice-scale correction. The
argument uses the unchanged critical Ising state, source order from RD09,
and original two-point convolution bounds. It does not assume a closed
renormalization equation or an unknown critical exponent.

These estimates also replace RD09's growing inverse-root cost by a
logarithmic cost. In particular, a Gaussian degeneration of the Gaussian
block marginal propagates throughout every bounded physical scale ratio.
Neither a positive limiting fourth defect nor a unique full-sequence
field limit is proved.

## 1. Original model and precise inherited input

The complete repository AGENTS.md and unit ENTRY.md, input/problem.md,
and input/README.md were read. AGENTS2.md was not read. The model is
exactly the prescribed infinite-volume critical free zero-field
nearest-neighbor Ising state on \(\mathbb Z^3\), with unit couplings.
Write

\[
 G(x-y)=E_0\sigma_x\sigma_y\ge0,\qquad
 S_a=\sum_xa_x\sigma_x,\qquad V(a)=E_0S_a^2.
 \tag{SV1}
\]

For nonnegative summable \(a\), RD09 supplies the ordered, multiplicity
retaining factorization and source comparison

\[
 \begin{gathered}
 E_0e^{zS_a}=\prod_{j\ge1}(1+r_j(a)z^2),\qquad
 r_1(a)\ge r_2(a)\ge\cdots\ge0,\qquad
 \sum_jr_j(a)=V(a)/2,\\
 0\le a\le b\ \Longrightarrow\ r_j(a)\le r_j(b),\\
 \sum_j|r_j(a)-r_j(b)|
 \le\tfrac12\sqrt{V(a+b)V(|a-b|)}.
 \end{gathered}
 \tag{SV2}
\]

The identically zero source has all roots zero. No Gaussian exponential
occurs at a fixed bounded summable source; one can occur in a critical
limit. Scaling the source gives the exact identity
\(r_j(qa)=q^2r_j(a)\), \(q\ge0\). All arguments below change source
coefficients in this one Ising state, not its edge interactions.

Fix a real center \(c\), held fixed under every scale derivative, and set

\[
 \begin{gathered}
 t=\log L,\quad L\ge2,\quad
 g_t(x)=e^{-|x-c|^2/L^2},\quad
 d_t(x)=\partial_tg_t(x)=2|(x-c)/L|^2g_t(x),\\
 \Gamma_L^2=V(\psi(\cdot/L)),\quad
 X_{L,c}=S_{g_t}/\Gamma_L,\quad
 \lambda_j(t)=r_j(g_t)/\Gamma_L^2,\\
 v_t=E_0X_{L,c}^2,\quad S_1(t)=\sum_j\lambda_j(t)=v_t/2,\quad
 k_\Gamma(t)=\partial_t\log\Gamma_{e^t}.
 \end{gathered}
 \tag{SV3}
\]

The compact smooth nonnegative \(\psi\) is the already fixed reference
of this unit, positive on the unit cube. No scale-dependent replacement
of the field normalization is made. The inherited native-model estimates,
uniform in real \(L\ge2\) and real centers, are

\[
 \begin{gathered}
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 0<v_*\le v_t\le v^*<\infty,\qquad |k_\Gamma(t)|\le C_\psi,\\
 \sup_y\sum_xG(x-y)|f((x-c)/L)|
 \le C_s p_s(f)\chi_{\lfloor L\rfloor},\\
 V(f((\cdot-c)/L))
 \le C_s L^3\chi_{\lfloor L\rfloor}p_s(f)^2,
 \qquad p_s(f)=\sup_u(1+|u|_\infty)^s|f(u)|,\quad s>3.
 \end{gathered}
 \tag{SV4}
\]

The last two bounds are CR22--CR24, with their finite-block proof read
directly. They apply also to a source bounded by a displayed positive
Schwartz envelope, by \(G\ge0\). The bound on \(k_\Gamma\) is CR35,
obtained by differentiating the actual smooth reference variance.
The step function \(\chi_{\lfloor L\rfloor}\) is never differentiated.

RD26--RD31 give one common full-measure set of times on which

\[
 \begin{gathered}
 b_j(t)=\frac{\partial_t r_j(g_t)}{\Gamma_L^2}\ge0,\qquad
 \sum_jb_j(t)=B(t)
 =\frac{\partial_tV(g_t)}{2\Gamma_L^2}
 =\frac{\operatorname{Cov}_0(S_{g_t},S_{d_t})}{\Gamma_L^2}>0,\\
 \lambda_j'=b_j-2k_\Gamma\lambda_j,\qquad
 B(t)\le B^*<\infty,\\
 \Pi_t=\frac1{S_1(t)}\sum_j\lambda_j(t)\delta_{\lambda_j(t)},\qquad
 \Omega_t=\frac1{B(t)}\sum_jb_j(t)\delta_{\lambda_j(t)}.
 \end{gathered}
 \tag{SV5}
\]

Both probabilities live on \([0,K]\), \(K=v^*/2\). The probability
\(\Pi_t\) is weakly continuous, and \(\Omega_t\) has the unique
weakly continuous extension to every real time constructed in RD09.
Its finite-scale atom at zero vanishes. A new uniform lower bound for
\(B\) will follow below; RD09 only needed its positivity on compact
time intervals.

The complete RD09 proof and complete nonauthor review were read.
Section 9 records exact predecessor identities and actual reading scope.

## 2. A root-set functional and simultaneous derivative

For any fixed sequence \(w=(w_j)_{j\ge1}\), \(0\le w_j\le1\), define

\[
 F_w(a)=\sum_jw_jr_j(a),\qquad
 m_w(t)=F_w(g_t)/\Gamma_L^2=\sum_jw_j\lambda_j(t),\qquad
 b_w(t)=\sum_jw_jb_j(t).
 \tag{SV6}
\]

The weights refer to the same ordered root indices throughout a scale
increment. In a pointwise application they may be chosen after the time
is fixed, and then frozen during that increment. Source order and the
exact total root budget give, for \(0\le a\le b\),

\[
 0\le F_w(b)-F_w(a)\le\tfrac12[V(b)-V(a)],\qquad
 F_w(qa)=q^2F_w(a).
 \tag{SV7}
\]

These statements allow arbitrary root subsets, by taking indicator
weights. No claim that \(F_w\) is convex or differentiable in every
multivariate source direction is needed.

There is one common full-measure set of \(t\) on which

\[
 \partial_tF_w(g_t)=\Gamma_L^2b_w(t)
 \quad\hbox{simultaneously for every }0\le w\le1.
 \tag{SV8}
\]

To see the simultaneous assertion explicitly, the nonnegative difference
quotients of the bare ordered roots converge coordinatewise at the
common RD differentiability times, and their sums converge to
\(V'(t)/2=\sum_jr_j'(t)\). They therefore converge in \(\ell^1\):
retain a finite number of coordinates, and bound both remaining positive
tails by the difference between total and finite sums. This also applies
to the left difference quotients. Pairing with any sequence of weights
bounded by one is consequently justified on the same set of times.
Equivalently, RD27 identifies the full vector-valued absolutely
continuous derivative without a missing root tail.

At those times the derivative can be evaluated along the positive linear
source increment \(g_t+h d_t\), \(h\downarrow0\). Indeed, uniformly in
\(t\ge\log2\), \(c\), and sufficiently small \(|h|\),

\[
 |g_{t+h}-g_t-hd_t|
 \le C h^2 H((\cdot-c)/L)
 \tag{SV9}
\]

for one fixed positive Schwartz profile \(H\). This follows by twice
differentiating \(e^{-e^{-2h}|u|^2}\) on a small fixed \(h\)-interval.
The absolute covariance bound in SV2 and SV4 makes the corresponding
root-vector difference \(O(h^2\Gamma_L^2)\). Thus

\[
 b_w(t)=\lim_{h\downarrow0}
 \frac{F_w(g_t+h d_t)-F_w(g_t)}{h\Gamma_L^2}
 \tag{SV10}
\]

simultaneously for all these weights. In particular, no derivative of a
root label through a collision is asserted outside its legitimate
almost-everywhere set.

## 3. Upper velocity paid by the Gaussian tail

### Theorem SV1: small root mass has logarithmically small velocity

There are constants \(C,M\), with \(M>eK\), uniform over times, centers
and weights, such that on the common full-measure set,

\[
 \boxed{
 0\le b_w(t)\le C m_w(t)\log\frac{M}{m_w(t)}.}
 \tag{SV11}
\]

The right side is defined to be zero at \(m_w=0\).

**Proof.** For \(R\ge1\), write \(u=(x-c)/L\) and choose

\[
 A_R=2R^2,\qquad e_R(x)=2|u|^2e^{-|u|^2}1_{\{|u|>R\}}.
 \qquad d_t\le A_R g_t+e_R.
 \tag{SV12}
\]

For \(h>0\), apply source order first and the total covariance budget
only to the last, tail increment:

\[
 \begin{aligned}
 F_w(g_t+h d_t)-F_w(g_t)
 &\le[(1+A_Rh)^2-1]F_w(g_t)\\
 &\quad+\tfrac12\{V((1+A_Rh)g_t+h e_R)
                         -V((1+A_Rh)g_t)\}.
 \end{aligned}
 \tag{SV13}
\]

After division by \(h\Gamma_L^2\) and use of SV10,

\[
 b_w\le4R^2m_w+
       \Gamma_L^{-2}\operatorname{Cov}_0(S_{g_t},S_{e_R}).
 \tag{SV14}
\]

The non-smooth cutoff causes no issue: pointwise

\[
 e_R(x)\le C e^{-R^2/4}e^{-|u|^2/2}.
 \tag{SV15}
\]

For example, split \(e^{-|u|^2}\) into factors with exponents
\(1/4,1/4,1/2\), use \(|u|>R\) for the first, and bound
\(2|u|^2e^{-|u|^2/4}\) for the second. Positivity, covariance
Cauchy--Schwarz and SV4 therefore give

\[
 b_w\le4R^2m_w+C_0e^{-R^2/4}.
 \tag{SV16}
\]

For \(m_w>0\), choose \(R^2=4\log(M/m_w)\), increasing the fixed
\(M\) if necessary. The bound becomes SV11. If \(m_w=0\), let
\(R\to\infty\). Every root index and the entire infinite root tail
are covered by the same constants. \(\square\)

The estimate is stronger than the absolute velocity budget
\(b_w\le B^*\). It still permits logarithmically large relative
velocity for a very small group of roots. A pointwise bound on
\(d_t/g_t\) independent of position would incorrectly remove this
logarithm for the Gaussian source.

## 4. Reverse velocity paid by the source's small ball

### Theorem SV2: incoming velocity cannot uniformly miss a macroscopic root set

There are constants \(c_0,C_0>0\), uniform over scales, centers and
weights, such that

\[
 \boxed{
 b_w(t)\ge c_0\bigl(m_w(t)-C_0L^{-3}\bigr)_+^{5/3}}
 \tag{SV17}
\]

on the common full-measure set. Consequently

\[
 \boxed{0<B_*\le B(t)\le B^*<\infty\qquad(L\ge2)}
 \tag{SV18}
\]

for every real scale and center.

**Proof.** For \(0<\rho\le1\), let
\(q_\rho(x)=g_t(x)1_{\{|(x-c)/L|\le\rho\}}\). Since
\(d_t\ge2\rho^2(g_t-q_\rho)\),

\[
 (1+2\rho^2h)g_t\le g_t+h d_t+2\rho^2h q_\rho,
 \qquad h>0.
 \tag{SV19}
\]

Apply SV7 to the final increment by \(q_\rho\), and then SV10. This
gives the exact directional inequality

\[
 b_w(t)\ge4\rho^2m_w(t)
 -2\rho^2\Gamma_L^{-2}
                  \operatorname{Cov}_0(S_{g_t},S_{q_\rho}).
 \tag{SV20}
\]

The number of sites in the ball is at most \(C(\rho L+1)^3\),
uniformly in its real center. The uniform row bound CR22 in SV4 gives

\[
 \begin{aligned}
 \operatorname{Cov}_0(S_{g_t},S_{q_\rho})
 &=\sum_{y:\,|y-c|\le\rho L}g_t(y)
                         \sum_xg_t(x)G(x-y)\\
 &\le C(\rho L+1)^3\chi_{\lfloor L\rfloor},
 \end{aligned}
\]

and therefore

\[
 \Gamma_L^{-2}\operatorname{Cov}_0(S_{g_t},S_{q_\rho})
 \le C_1(\rho^3+L^{-3}).
 \tag{SV21}
\]

No assumed radial monotonicity or pointwise critical power of \(G\)
enters this bound. In particular, it remains valid when the ball is
smaller than one lattice spacing; the \(L^{-3}\) term must then be kept.

Combine SV20--SV21. Put
\(m_0=(m_w-C_0L^{-3})_+\), choosing \(C_0\ge C_1\). If \(m_0>0\),
choose \(\rho^3=m_0/C_2\) with a fixed \(C_2\) large enough that
\(\rho\le1\) and the \(\rho^3\) error uses at most half the positive
term. This is possible uniformly because \(m_w\le K\). It gives
\(b_w\ge c_0m_0^{5/3}\). If \(m_0=0\), use \(b_w\ge0\).
The exponent \(5/3\) is the sum of the root-mass power one and the
radial derivative's power two divided by spatial dimension three.

For SV18, take all \(w_j=1\). Then \(m_w=S_1\ge v_*/2\), so SV17
gives a positive constant lower bound for sufficiently large \(L\),
initially almost everywhere and then everywhere by continuity of \(B\).
On the remaining compact scale interval, \(B\) is continuous, strictly
positive by RD28's on-site contribution, and periodic in the center.
Compactness of the scale interval times \([0,1]^3\) gives the remaining
positive minimum. The upper bound is inherited from RD28/SV4. \(\square\)

## 5. Quantitative comparison of the two root probabilities

### Theorem SV3: root variance and incoming variance have controlled measure classes

At every real \(L\ge2\), every real center, and for every Borel function
\(f:[0,K]\to[0,1]\),

\[
 \boxed{
 c\bigl(\Pi_t(f)-CL^{-3}\bigr)_+^{5/3}
 \le\Omega_t(f)
 \le C\,\Pi_t(f)\log\frac{e}{\Pi_t(f)}.}
 \tag{SV22}
\]

The continuous value at \(\Pi_t(f)=0\) is understood. In particular,
\(\Omega_t\ll\Pi_t\) at every finite scale, and the density
\(\varrho_t=d\Omega_t/d\Pi_t\) satisfies for constants independent
of scale and center

\[
 \boxed{\int e^{a\varrho_t}\,d\Pi_t\le C_a}
 \tag{SV23}
\]

for one \(a>0\). The reverse absolute continuity is asserted here
for critical limiting pairs, not from the finite-scale inequality with
its nonzero lattice correction.

If \(L_n\to\infty\) and, along any simultaneous subsequence,

\[
       (\Pi_{L_n,c_n},\Omega_{L_n,c_n})
          \ \Longrightarrow\ (\Pi_\infty,\Omega_\infty),
 \tag{SV24}
\]

then all real center sequences \(c_n\) are permitted, and

\[
 \boxed{
 c\Pi_\infty(f)^{5/3}\le\Omega_\infty(f)
 \le C\Pi_\infty(f)\log\frac{e}{\Pi_\infty(f)}.}
 \tag{SV25}
\]

Thus \(\Pi_\infty\) and \(\Omega_\infty\) are mutually absolutely
continuous and have the same closed support. Their zero atoms vanish
together, and

\[
 \boxed{\Omega_\infty=\delta_0
                  \quad\Longleftrightarrow\quad\Pi_\infty=\delta_0.}
 \tag{SV26}
\]

**Proof.** On the common differentiability set, choose the weights in
SV6 to be \(w_j=f(\lambda_j(t))\), frozen during the derivative.
Then \(m_w=S_1\Pi_t(f)\) and \(b_w=B\Omega_t(f)\). Bounds SV11,
SV17 and SV18, together with the upper and lower bounds on \(S_1\),
give SV22 there.

For a continuous \(f\), both probabilities in SV5 are weakly continuous
in time. Approximate any exceptional time by times in the common
full-measure set. The functions of their integrals in SV22 are
continuous, including at zero. This proves the claim at every time.
For a general Borel \(f\in[0,1]\), approximate it in
\(L^1(\Pi_t+\Omega_t)\) by continuous functions taking values in
\([0,1]\); regularity of finite Borel measures on the compact interval
supplies such an approximation. Passing the two integrals proves SV22
for every such \(f\). This passage also allows repeated roots and an
exceptional time at which individual root velocities were not defined.

Take indicators to obtain \(\Omega_t\ll\Pi_t\). For
\(A_u=\{\varrho_t>u\}\), if \(p=\Pi_t(A_u)>0\),

\[
       up\le\Omega_t(A_u)\le Cp\log(e/p),
       \qquad p\le e^{1-u/C}.
 \tag{SV27}
\]

Integrating this tail bound against \(a e^{au}du\), for
\(0<a<1/C\), proves SV23. For instance \(a=1/(2C)\) gives the
safe bound \(1+e\). This is exponential integrability of the density
under the root variance probability; it is not a statement of bounded
pointwise density.

For SV25 first take continuous \(f\) and pass SV22 through SV24;
the lattice correction tends to zero. Then use the same continuous
approximation under \(\Pi_\infty+\Omega_\infty\). Applying the lower
and upper bounds to indicators proves equivalence of measure classes,
the closed-support statement, the zero-atom statement, and SV26.
\(\square\)

There is also a quantitative reverse-density consequence. If
\(h=d\Pi_\infty/d\Omega_\infty\), then

\[
 \Omega_\infty(h>u)\le C u^{-5/2}\quad(u>0),\qquad
 \int h^q\,d\Omega_\infty\le C_q\quad(1\le q<5/2).
 \tag{SV28}
\]

Indeed SV25 implies \(\Pi_\infty(A)\le C\Omega_\infty(A)^{3/5}\).
Apply this to \(A=\{h>u\}\) and integrate the resulting tail bound.
This includes a uniform second-moment bound for the reverse density.
No equality \(\Pi_\infty=\Omega_\infty\) is inferred; their densities
can be nonconstant.

## 6. Nonlinear physical-scale persistence

### Theorem SV4: logarithmic relative velocity and bounded-ratio propagation

For every fixed root-index weight sequence \(0\le w\le1\), the mass
\(m_w(t)\) is locally absolutely continuous. Unless it is identically
zero, it obeys almost everywhere

\[
 -2C_\psi m_w\le m_w'
 \le C m_w\log(M/m_w),\qquad
 |m_w'|\le C m_w\log(M/m_w).
 \tag{SV29}
\]

Consequently, after enlarging the uniform constants if necessary,
for every \(h\ge0\),

\[
 \boxed{
 e^{-2C_\psi h}m_w(t)
 \le m_w(t+h)
 \le M\left(\frac{m_w(t)}M\right)^{e^{-Ch}}.}
 \tag{SV30}
\]

**Proof.** The locally absolutely continuous vector derivative in SV8
and the smooth reference give
\(m_w'=b_w-2k_\Gamma m_w\). Positivity supplies the lower bound, and
SV11 supplies the upper bound. Choose \(M>eK\) and absorb the bounded
normalizer contribution into \(C m_w\log(M/m_w)\).
For \(y(t)=\log(M/m_w(t))\ge1\), the upper inequality gives
\(y'\ge-Cy\). Integration gives the upper bound in SV30. The lower
bound follows by integrating \(m_w'\ge-2C_\psi m_w\).
A zero mass remains zero under the limiting upper bound and the
lower bound in the reverse direction. \(\square\)

For an individual nonzero root this also gives, on \(0\le h\le\log2\),

\[
 \boxed{
 \left|\log\frac{\lambda_j(t+h)}{\lambda_j(t)}\right|
 \le C h\log\frac{M}{\lambda_j(t)}.}
 \tag{SV31}
\]

For example, integrate \(|y'|\le Cy\), giving
\(|y(t+h)-y(t)|\le(e^{Ch}-1)y(t)\), and absorb the bounded interval
factor. This statement retains the root's actual smallness, rather than
dividing an absolute velocity estimate by it.

MR14/RD4's original critical floor
\(\lambda_1(L,c)\ge cL^{-5/3}\) therefore improves RD41 to

\[
 \boxed{
 \left|\log\frac{\lambda_1(M,c)}{\lambda_1(L,c)}\right|
 \le C(1+\log L)\log(M/L),\qquad 2\le L\le M\le2L.}
 \tag{SV32}
\]

This is a logarithmic growing cost, not a scale-independent relative
Lipschitz constant. The critical susceptibility floor is used only in
this last simplification, not in SV11, SV17 or SV30.

For each fixed \(b>1\), SV30 and its backward one-sided bound give
constants \(C_b<\infty\) and \(\eta_b>0\) such that

\[
 \boxed{
 \sup_{L/b\le M\le bL}\lambda_1(M,c)
 \le C_b\lambda_1(L,c)^{\eta_b},\qquad L\ge2b.}
 \tag{SV33}
\]

One can take \(\eta_b=e^{-C\log b}\), with a corresponding \(C_b\).
The same assertion holds for every fixed root-set mass \(m_w\),
uniformly in its weights.

Since

\[
 12\lambda_1(t)^2\le\delta(t):=-\kappa_4(X_{L,c})
 =12\sum_j\lambda_j(t)^2\le6v^*\lambda_1(t),
 \tag{SV34}
\]

the following new propagation statement concerns the original source:

\[
 \delta(L_n,c_n)\to0\quad\Longrightarrow\quad
 \sup_{L_n/b\le M\le bL_n}\delta(M,c_n)\to0
 \quad\hbox{for every fixed }b>1.
 \tag{SV35}
\]

Within each interval its center is fixed; the uniform constants allow
different real centers for different \(n\). At these scales the
normalized scalar law becomes close to its centered Gaussian law with
the **actual retained variance** \(v_{M,c_n}\): on every fixed complex
disk, the product logarithm differs from \(v_{M,c_n}z^2/2\) by
\(O_A(\delta(M,c_n))\) once \(\lambda_1\) is small. This follows
by summing \(|\log(1+\lambda z^2)-\lambda z^2|
\le C_A\lambda^2\), valid when \(A^2\lambda_1\le1/2\).
The variance need not converge to the same number throughout the
interval. No Gaussian conclusion for all joint field marginals follows
solely from the scalar statement SV35.

## 7. A faithful response certificate, with its unpaid lower floor

For fixed \(u>0\), keep RD31's exact original response

\[
 \mathcal R_t(u)=\int\frac{\Omega_t(d\lambda)}{1+u\lambda},\qquad
 1-\mathcal R_t(u)
 =\Omega_t\left(\frac{u\lambda}{1+u\lambda}\right).
 \tag{SV36}
\]

Under \(\Pi_t\), the same test has integral bounded above and below
by constants depending only on \(u,K,v_*,v^*\) times \(\delta(t)\):

\[
 \frac{u}{1+uK}\frac{\delta(t)}{6v_t}
 \le\Pi_t\left(\frac{u\lambda}{1+u\lambda}\right)
 \le u\frac{\delta(t)}{6v_t}.
 \tag{SV37}
\]

Thus SV22 yields, after choosing fixed constants large enough,

\[
 \boxed{
 c_u(\delta(t)-C_uL^{-3})_+^{5/3}
 \le1-\mathcal R_t(u)
 \le C_u\delta(t)\log\frac{C_u}{\delta(t)}.}
 \tag{SV38}
\]

In particular, along any sequence of physical scales tending to infinity,

\[
 \boxed{
 \mathcal R_t(u)\to1\quad\Longleftrightarrow\quad\delta(t)\to0.}
 \tag{SV39}
\]

Uniformly positive eventual lower bounds for the fourth defect and for
the response deficit are likewise equivalent. This is a quantitative
faithfulness statement for RD09's proposed native response certificate.
It does **not** prove either lower bound. The finite-scale critical
floor \(\delta\ge cL^{-5/3}\) absorbs the lattice correction for large
\(L\), but leaves a vanishing lower bound in SV38.

For completeness, the upper root-set estimate also controls all fixed
root power sums \(S_m(t)=\sum_j\lambda_j(t)^m\), \(m\ge2\):

\[
 0\le S_m'+2m k_\Gamma S_m
 =m\sum_j\lambda_j^{m-1}b_j
 \le C_m S_m\log\frac{M_m}{S_m}.
 \tag{SV40}
\]

To prove it at a fixed time, use the weights
\(w_j=(\lambda_j/\lambda_1)^{m-1}\) in SV11, and then bound
\(\lambda_1\le K\). Weighted differentiation is legitimate by the
locally summable derivative from RD29. Constants can be enlarged so
the logarithm remains positive on the bounded range of \(S_m\).
For \(m=2\), this gives a logarithmic upper control on the exact
fourth-defect production in RD36. The previous MC35/MD19 four-mark
centroid identity already supplies a stronger specialized positive
lower production than a crude application of SV17 to this one moment;
that older lower estimate is not counted as new here and is not a
premise of the root-set theorem.

## 8. Failure boundary and next native estimate

1. **No bounded velocity density was obtained.** The Gaussian ratio
   \(d_t/g_t=2|u|^2\) is unbounded. Cutting it at radius \(R\) costs
   an original covariance tail of order \(e^{-cR^2}\). Optimizing this
   cost against a root mass \(m\) gives \(m\log(M/m)\), with no
   evidence here for replacing it by \(Cm\). The theorem proves
   exponential integrability of the density instead.

2. **The reverse finite-scale error was retained.** When \(c\) is a
   lattice site, \(d_t(c)=0\). A ball of radius below one lattice
   spacing can still contain that site. The site count is
   \(C(\rho L+1)^3\), not \(C(\rho L)^3\). Dropping the resulting
   \(L^{-3}\) term would be an unsupported finite-scale assertion.

3. **Equivalent measure classes do not identify a stationary law.**
   SV25 permits a nonconstant density between \(\Pi_\infty\) and
   \(\Omega_\infty\). Neither equality of these probabilities nor
   a closed equation for their time evolution is proved. Gaussian
   concentration remains allowed, now simultaneously in both measures.

4. **The general source mechanism allows a Gaussian limit in another
   model.** At \(\beta=0\), independent lattice spins with the same
   Gaussian sources have \(\Gamma_L^2\asymp L^3\), and the largest
   normalized root is \(O(L^{-3})\): the product over sites is
   \(\prod_x\cosh(zg_t(x)/\Gamma_L)\), whose root parameters are
   \(4g_t(x)^2/[\pi^2(2k+1)^2\Gamma_L^2]\). The upper and reverse
   source-set arguments use only premises valid also there, and allow
   \(\Pi,\Omega\to\delta_0\). This is not the prescribed critical
   model and does not satisfy its \(\chi_L\ge cL^{4/3}\) input.
   It only demonstrates that the general comparison mechanism itself
   contains no scale-independent non-Gaussian floor.

5. **A hyperbolicity shortcut was not adopted.** A search for a
   convexity or norm theorem for the first zero in positive source
   weights did not supply an applicable checked theorem. RD09's signed
   zero-free-component counterexample already forbids using global
   signed-space convexity. No positive-cone assertion is made in either
   direction here, and no unretrieved coupling-monotonicity theorem
   enters the proof.

The most direct continuation target is an original estimate separating
the two possibilities now faithfully paired by SV39: a uniform response
deficit, or a mechanism forcing the root variance probability to retain
mass away from zero. A complementary target is an estimate on the
*signed* difference between new-root variance and the rescaling term,
strong enough to make a centered scale integral Cauchy. SV11 and SV17
control positive allocation; they do not pay that signed cancellation.

Fixed pure-power normalization with one exponent and one constant,
full real-mesh and Schwartz mixed-moment convergence, full-sequence
uniqueness, non-Gaussian field law, scalar OS including clustering,
smooth separated Schwinger kernels, and every finite-image Möbius
transformation remain the original unproved obligations.

## 9. Source identity and reproducibility

The direct premises are frozen own-unit results; no peer-unit theorem
is newly adopted in this branch.

| Source | Actual read and adopted scope | SHA-256 |
| --- | --- | --- |
| [RD09](root-dilation-batch-09.md) | Complete 785 LF; an initially truncated combined display was restored by direct lines 470--785. Adopt RD2, RD8, RD14--RD15, RD26--RD36 and the fixed reference convention. | `08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582` |
| [RD09 nonauthor review](../msg/review-root-dilation-batch-09.md) | Complete 389 LF, including root collisions, infinite derivative mass and every-real-scale extension. | `5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75` |
| [CR08](capacity-record-batch-08.md) | Direct lines 251--352 and 487--536: CR19--CR24 and CR35, including translated row and signed covariance proofs. Query results are not premises. | `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b` |
| [CR08 nonauthor review](../msg/review-capacity-record-batch-08.md) | Complete 289 LF; the source's finite-block and smooth physical-scale checks are adopted. | `f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f` |
| [MR07](magnetic-root-measure-batch-07.md) | Direct lines 1--197; the fixed-source product, reference comparison and critical finite-scale first-root/fourth-defect floor are used. Thermodynamic transform results are not premises. | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` |
| [MR07 nonauthor review](../msg/review-magnetic-root-measure-batch-07.md) | Direct lines 1--170, covering accepted identity and the complete adopted fixed-source/floor check. No complete new read of its remaining thermodynamic review is claimed. | `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21` |
| [MC05](magnetic-center-virial-batch-05.md), [MD06](magnetic-dissipation-batch-06.md) | Only direct MC lines 547--586 and MD lines 199--245, to identify the existing specialized fourth-production identity and avoid counting it as new. Neither is a premise of SV11--SV40. | Exact metadata retained in the attempt record. |

RD09's finite Lee--Yang source order ultimately uses David Ruelle,
*Characterization of Lee--Yang polynomials*, Annals of Mathematics 171
(2010), 589--603, DOI `10.4007/annals.2010.171.589`. That primary scope
and its direct finite-disk proof were already reconstructed in the
accepted RD09 review read here. No new external theorem or new full
reading of that paper is claimed in this branch.

The [attempt record](../msg/velocity-attempts-batch-10.md) retains the
search scope, stopped alternative, exact file identities, and the
author freeze. No mathematical program was executed and no old checker
was rerun. File identity checks use `uv run python`. A complete nonauthor
review is required before treating this manuscript as an accepted batch
result.
