# Exact bond subdivision and a quantitative local averaging theorem

Date: 2026-10-09, Asia/Shanghai. Author: root, Ising 3.3.10. Status: proved consequences of established Gaussian domination and critical-state uniqueness, with an exact ferromagnetic graph construction. The original conformal scaling-limit problem is not proved.

## 1. What this adds to the actual-deformation route

The first batch changed the embedding and calibrated the couplings on the same labelled graph. Here an edge is genuinely removed and replaced by two edges and a new Ising spin. The old spins retain exactly the original nearest-neighbor Gibbs law after the new spins are summed out. A local normalization of the new spin makes its conditional mean the barycentric interpolation of the two old spins.

The main quantitative conclusion, for this construction, is

$$
\left\|\Psi_a^{\rm dec}(f)-\Psi_a(f)\right\|_{L^p}
\le C_{p,f,\beta_c}|b_a|a^{-3/2},
\qquad 1\le p<\infty .
\tag{SD1}
$$

The two fields are coupled by the exact decorated Gibbs measure, and the new field is sampled at the actual positions of the added vertices. No presumed exponent, spin-field variance bound, or scaling-limit existence is used in (SD1). With the normalization in the problem, its right side is
$O(a^{3/2-\Delta_\sigma})$.

More generally, a local averaging kernel of lattice range $M_a$, bounded column sums, and physical range $aM_a\le1$ gives the bound
$C|b_a|M_a a^{-3/2}$. Thus a class of microscopic, and some mesoscopic, changes of the actual field representative is controlled. The range of this theorem and the missing finite conformal remeshing step are stated in Section 7.

The series-decimation identity and Gaussian domination are established methods, not new discoveries. The contribution here is their explicit combination with a barycentric spin calibration, arbitrary inhomogeneous local choices, the correct critical free state, all finite $L^p$ errors, and a distribution-valued coupling. A read-only source comparison with the Defect unit is recorded in Section 8.

## 2. Gaussian domination in the prescribed critical free state

Write $\mu=\mu_{\beta_c}^{\rm f}$ and set

$$
(\nabla_i h)(x)=h(x+e_i)-h(x),\qquad
L=\nabla^*\nabla,\qquad
\widehat L(k)=2\sum_{i=1}^3(1-\cos k_i).
\tag{SD2}
$$

Every unoriented nearest-neighbor edge is counted once in $\|\nabla h\|_2^2$. In this convention
$\exp(\beta\sum_e\sigma_x\sigma_y)$ is a constant times
$\exp[-\beta\|\nabla\sigma\|_2^2/2]$.
The constants below are obtained from this equality, rather than copied from a paper with a different ordered-edge convention.

### 2.1 Zero total charge on a torus, then in the free state

On an even periodic cubic torus, the classical Gaussian-domination theorem gives

$$
Z_L(h):=\sum_\sigma
\exp\left[-\frac{\beta}{2}
       \sum_e(\nabla\sigma(e)-\nabla h(e))^2\right]
\le Z_L(0).
\tag{SD3}
$$

Only gradient shifts are needed. Nearest-neighbor ferromagnetic couplings and the common even two-point single-spin measure meet the reflection-positivity hypotheses. This is the classical, not quantum, theorem; see [FILS78, Theorem 4.6 and its proof] below. Arbitrary edge shifts can also be handled by their Proposition 4.5, but that extension is not a dependency here.

For a finite real source $j$ with $\sum_xj_x=0$, solve
$L_Lh=tj/\beta$ on the mean-zero torus subspace. Expansion of the square in (SD3) gives

$$
\mathbb E_{L,\beta}\exp\left(t\sum_xj_x\sigma_x\right)
\le
\exp\left(\frac{t^2}{2\beta}
               \langle j,L_L^{-1}j\rangle\right).
\tag{SD4}
$$

At $\beta_c$ the nearest-neighbor three-dimensional Ising Gibbs state is unique and has zero magnetization by [ADS15, Corollaries 1.4--1.5 and Proposition B.1]. Consequently periodic finite-volume measures converge locally to the same state as the prescribed free boxes. This follows directly by compactness: any local subsequential limit is a Gibbs measure for the finite-range specification, and uniqueness identifies it. A bounded local function, including the exponential in (SD4), therefore has the specified free-state expectation in the limit.

For a fixed finite mean-zero $j$, Fourier sums give

$$
\langle j,L_L^{-1}j\rangle\longrightarrow
\mathfrak E(j):=
\int_{[-\pi,\pi]^3}
\frac{|\widehat j(k)|^2}{\widehat L(k)}
\frac{dk}{(2\pi)^3}.
\tag{SD5}
$$

Indeed $\widehat j(0)=0$ and
$|\widehat j(k)|\le C_j|k|$ near zero. The bounded integrand has an ordinary Riemann limit after a small ball is removed, and the small-ball contribution is uniformly negligible. This proves (SD4) in $\mu$ with $\mathfrak E(j)$.

### 2.2 Removing the zero-charge restriction without introducing a mass

In three dimensions $\mathfrak E(j)$ is finite for every finite real $j$, including $\sum j\ne0$. This fact alone does not justify discarding the torus zero mode; the following compensation argument does.

Let $\rho_R=|\Lambda_R|^{-1}1_{\Lambda_R}$ for a lattice cube of side comparable to $R$, and put
$j_R=j-(\sum j)\rho_R$. Its total charge is zero. The Fourier estimate

$$
\mathfrak E(q)\le C\left[
      \varepsilon\|q\|_1^2+\varepsilon^{-2}\|q\|_2^2
                         \right],\qquad 0<\varepsilon\le1,
\tag{SD6}
$$

holds for every finitely supported real $q$. Split the integral into $|k|\le\varepsilon$ and its complement; use $|\widehat q|\le\|q\|_1$ on the first part, $\widehat L(k)\ge c|k|^2$, and Parseval on the second. In particular,

$$
\mathfrak E(\rho_R)\le C/R.
\tag{SD7}
$$

The critical free state equals the plus state and is mixing by [ADS15, Proposition A.1 and critical uniqueness]. Hence
$\rho_R\cdot\sigma\to0$ in $L^2(\mu)$: split its variance into pairs at distance at most a fixed $D$ and the remaining pairs, and then use $G(z)\to0$ on the latter. Its absolute value is at most one, so convergence also holds in every finite $L^p$.

Cauchy--Schwarz for the nonnegative quadratic form $\mathfrak E$ and (SD7) imply $\mathfrak E(j_R)\to\mathfrak E(j)$. For fixed $j,t$, the exponentials of $t j_R\cdot\sigma$ are uniformly bounded because $\|j_R\|_1\le2\|j\|_1$. They converge in probability to the exponential of $t j\cdot\sigma$. Passing in the already proved zero-charge inequality yields

$$
\boxed{\quad
\mathbb E_\mu e^{t\,j\cdot\sigma}
\le \exp\left[\frac{t^2}{2\beta_c}\mathfrak E(j)\right]
\quad(t\in\mathbb R).
\quad}
\tag{SD8}
$$

This step uses the actual zero critical magnetization. It is not a claim about a low-temperature symmetric mixture with a nonzero constant mode.

The resulting sub-Gaussian tail gives, for every finite $p\ge1$,

$$
\|j\cdot\sigma\|_p\le C_p\beta_c^{-1/2}\mathfrak E(j)^{1/2}.
\tag{SD9}
$$

Sources in $\ell^1$ with finite right side follow by truncation; at fixed $a$ all Schwartz lattice sums in this note are absolutely summable. The tail implication uses all real $t$ in (SD8), not an invalid coefficient-by-coefficient comparison of two moment-generating functions.

### 2.3 Two useful consequences with their different scales

For a finitely supported oriented edge flow $B$, the source of
$\sum_eB_e\nabla\sigma(e)$ is $\nabla^*B$. Its minimum-energy flow is the gradient projection of $B$, whence

$$
\mathfrak E(\nabla^*B)\le\sum_eB_e^2,\qquad
\left\|\sum_eB_e\nabla\sigma(e)\right\|_p
\le C_{p,\beta_c}\|B\|_2.
\tag{SD10}
$$

The same assertion follows first on tori from orthogonal projection, then by the preceding limit. This is a bound for linear spin differences. It is not a statement that a reflection-odd composite is a bounded transfer-matrix commutator.

If an arbitrary, possibly rough, lattice source satisfies

$$
|j_x|\le A(1+|ax|)^{-N},\qquad N>3,\quad 0<a\le1,
\tag{SD11}
$$

then $\|j\|_1\le C_NAa^{-3}$ and
$\|j\|_2^2\le C_NA^2a^{-3}$. Use $\varepsilon=a$ in (SD6) to obtain

$$
\|j\cdot\sigma\|_p\le C_{p,N,\beta_c}A a^{-5/2}.
\tag{SD12}
$$

This is the usual Gaussian infrared scale, not the unknown improved Ising normalization. It will only be applied to an error source with an extra factor $aM$.

## 3. Uniform control of local averaging

Let $A=(A_{xy})_{x,y\in\mathbb Z^3}$ be deterministic and possibly depend on $a$. Assume

$$
A_{xy}\ge0,\qquad
\sum_yA_{xy}=1,\qquad
\sup_y\sum_xA_{xy}\le\kappa,\qquad
A_{xy}=0\ \hbox{if }|x-y|_\infty>M ,
\tag{SD13}
$$

where $M\ge1$ is an integer. No translation invariance or regularity of $A$ is assumed. These conditions concern an averaging operator on the original spin law; they are not by themselves an assertion that every such operator is realizable by pairwise Ising couplings.

### Lemma 3.1: a finite-range energy comparison

For every finitely supported real $h$,

$$
\sum_{x,y}A_{xy}(h_y-h_x)^2
\le C(1+\kappa)M^2\sum_e|\nabla h(e)|^2.
\tag{SD14}
$$

Proof. Partition $\mathbb Z^3$ into disjoint cubes $Q$ of side $M$, and denote the mean of $h$ on $Q$ by $h_Q$. For an allowed pair $(x,y)$, the cubes $Q_x,Q_y$ are among a fixed finite set of neighboring cubes. Decompose

$$
h_y-h_x=(h_y-h_{Q_y})+(h_{Q_y}-h_{Q_x})+(h_{Q_x}-h_x)
$$

and square with a factor three. Row sums one and column sums at most $\kappa$ bound the two endpoint contributions by
$(1+\kappa)\sum_Q\sum_{x\in Q}|h_x-h_Q|^2$.
The discrete cube Poincare inequality bounds this by
$C(1+\kappa)M^2\sum_e|\nabla h(e)|^2$.

For two neighboring cubes $Q,R$, their total transition weight is at most $|Q|=M^3$. Put both in the enlarged connected cube $Q^*$ of side $3M$. Comparing each cube mean with $h_{Q^*}$, and applying Poincare on $Q^*$, gives

$$
|h_Q-h_R|^2
\le CM^{-1}\sum_{e\subset Q^*}|\nabla h(e)|^2.
$$

Multiplication by $M^3$, summation over the bounded number of neighboring cubes, and bounded overlap of the enlarged cubes finish the proof. The argument also works on tori whose side is a sufficiently large even multiple of $M$. Boundary cubes do not introduce a new constant.

### Proposition 3.2: averaging error in every finite $L^p$

For a finitely supported real $f_x$, let $q=(A^T-I)f$. Its total charge is zero. The dual bound

$$
\begin{aligned}
|\langle q,h\rangle|^2
&=\left|\sum_{x,y}f_xA_{xy}(h_y-h_x)\right|^2\\
&\le \|f\|_2^2\sum_{x,y}A_{xy}(h_y-h_x)^2
\end{aligned}
$$

and (SD14) give

$$
\mathfrak E((A^T-I)f)
\le C(1+\kappa)M^2\|f\|_2^2.
\tag{SD15}
$$

Here the exact infinite-lattice variational identity is
$$
\mathfrak E(q)^{1/2}
=\sup_{\substack{h\in c_c(\mathbb Z^3)\\ \|\nabla h\|_2>0}}
   \frac{|\langle q,h\rangle|}{\|\nabla h\|_2}.
$$
The upper bound follows from Fourier Cauchy--Schwarz. For the reverse bound, use
$h_\varepsilon=(L+\varepsilon)^{-1}q\in\ell^2$, approximate it in $\ell^2$ by finitely supported functions, and note that $\nabla$ is bounded from $\ell^2$ to edge $\ell^2$. Then let $\varepsilon\downarrow0$; the numerator and the squared gradient norm tend to $\mathfrak E(q)$ by their Fourier formulas. This proves the identity and (SD15) without periodizing an arbitrary inhomogeneous averaging kernel.

For $f\in\mathcal S(\mathbb R^3)$ and
$\Psi_a(f)=b_a\sum_x\sigma_x f(ax)$, (SD9) and (SD15) imply

$$
\boxed{\quad
\left\|b_a\sum_x f(ax)
       \left[\sum_yA_{xy}\sigma_y-\sigma_x\right]\right\|_p
\le C_{p,f,\beta_c}\sqrt{1+\kappa}\,
             |b_a|M a^{-3/2}.
\quad}
\tag{SD16}
$$

Truncation of $f$ is harmless because $A$ has bounded finite range at each fixed $a$ and the original sums are absolutely convergent. The theorem concerns a signed difference. Bounding each field separately by the Gaussian infrared scale would lose precisely the useful factor $aM$.

## 4. Adding a bounded local probabilistic representative

Suppose, on a coupling with the same $\sigma\sim\mu$, that the random variables $\zeta_x$ are independent conditional on all $\sigma$, satisfy $|\zeta_x|\le C_0$, and

$$
\mathbb E[\zeta_x\mid\sigma]=\sum_yA_{xy}\sigma_y
\tag{SD17}
$$

for an averaging kernel (SD13). The conditional independence is a hypothesis of this general theorem. It will follow from an exact Gibbs factorization in Section 5.

Choose deterministic physical positions $z_x$ with
$|z_x-ax|_\infty\le aM$ and $aM\le1$. Define the actual-position field

$$
\Psi_a^\zeta(f)=b_a\sum_x\zeta_x f(z_x).
\tag{SD18}
$$

### Theorem 4.1

For every fixed $p<\infty$ and real Schwartz $f$,

$$
\|\Psi_a^\zeta(f)-\Psi_a(f)\|_p
\le C_{p,\beta_c,C_0,\kappa}
       |b_a|M a^{-3/2}\,p_8(f),
\tag{SD19}
$$

where one may use the continuous Schwartz seminorm

$$
p_8(f)=\sup_u (1+|u|)^8
           \left(|f(u)|+\sum_i|\partial_i f(u)|\right).
$$

Proof. Write $f_x=f(ax)$ and $\delta_x=f(z_x)-f_x$. The error is the sum of

$$
\begin{split}
N&=b_a\sum_x f(z_x)
       \left(\zeta_x-\mathbb E[\zeta_x\mid\sigma]\right),\\
D&=b_a\sum_x f_x
       \left(\sum_yA_{xy}\sigma_y-\sigma_x\right),\\
R&=b_a\sum_{x,y}\delta_xA_{xy}\sigma_y.
\end{split}
\tag{SD20}
$$

Conditional Hoeffding bounds give
$\mathbb E[e^{tN}\mid\sigma]\le
\exp[C_0^2t^2b_a^2\sum_xf(z_x)^2/2]$.
The uniformly bounded physical displacement gives
$\sum_xf(z_x)^2\le Cp_8(f)^2a^{-3}$.
Thus $\|N\|_p\le C|b_a|a^{-3/2}p_8(f)$.

The term $D$ is (SD16). For $R$, the mean-value theorem and $aM\le1$ imply
$|\delta_x|\le CaM p_8(f)(1+|ax|)^{-8}$.
Since $A$ has range $M$ and bounded column sums,

$$
\left|\sum_xA_{xy}\delta_x\right|
\le C\kappa aM p_8(f)(1+|ay|)^{-8}.
$$

Use the full signed-source estimate (SD12), with
$A=C\kappa aM p_8(f)$, to obtain
$\|R\|_p\le C|b_a|M a^{-3/2}p_8(f)$. This proves the theorem.

The use of full Gaussian domination here is essential to the stated unconditional $L^p$ error. A second-moment infrared bound alone would not justify the same assertion at every order for a signed, microscopically rough source.

### Distribution-valued error and mixed moments

Put $\epsilon_a=|b_a|M_a a^{-3/2}$ and retain uniform $C_0,\kappa$. If $\epsilon_a\to0$ and $aM_a\le1$, the difference in (SD19) converges to zero as a random tempered distribution, not just separately at each test.

For completeness, use a real Hermite basis $e_\nu$ of $L^2(\mathbb R^3)$, whose oscillator eigenvalues are comparable to $1+|\nu|$. Weighted Sobolev embedding gives
$p_8(e_\nu)\le C(1+|\nu|)^{s_0}$ for some fixed $s_0$. For $s>s_0+3/2$, (SD19) at $p=2$ yields

$$
\mathbb E\sum_\nu (1+|\nu|)^{-2s}
  |(\Psi_a^\zeta-\Psi_a)(e_\nu)|^2
\le C\epsilon_a^2
   \sum_\nu(1+|\nu|)^{-2(s-s_0)}
\longrightarrow0.
\tag{SD21}
$$

The series is summable in three dimensions. It defines a fixed Hilbert space continuously embedded in $\mathcal S'$. Every field here is already tempered at fixed $a$, since its site values are bounded and its sampling positions stay at bounded physical distance from $ax$. Thus (SD21) is a coupling in a fixed distribution topology. Any original field subsequential law, and any original full-mesh law if it exists, is unchanged by this replacement.

For transfer of products of fields, additionally assume uniform moments of the original smears at the finitely many orders used. The first batch's single nonnegative bump variance hypothesis supplies all these moments on the same, possibly sparse, mesh set. The triangle inequality and (SD19) give the same moment bounds for the new fields. A telescoping product identity and Holder then imply

$$
\left|\mathbb E\prod_{r=1}^n\Psi_a^\zeta(f_r)
       -\mathbb E\prod_{r=1}^n\Psi_a(f_r)\right|
\le C_{\mathbf f,n}\epsilon_a .
\tag{SD22}
$$

No new subsequence, exponent, or amplitude is chosen in this transfer. The uniform-moment hypothesis is not needed for the single error (SD19) or (SD21); it is needed to multiply that error by the other fields.

## 5. An exact ferromagnetic Ising realization with a changed graph

Replace every edge $\{x,x+e_1\}$ by a two-edge path
$x-\tau_x-(x+e_1)$, retaining the original $e_2,e_3$ edges. Different new vertices have no mutual edges. Let the two new dimensionless couplings be $K_{1,x},K_{2,x}>0$ and impose

$$
u_x=\tanh K_{1,x},\qquad
v_x=\tanh K_{2,x},\qquad
u_xv_x=t:=\tanh\beta_c .
\tag{SD23}
$$

For each fixed pair of old spins,

$$
\sum_{\tau=\pm1}
e^{K_1\sigma_x\tau+K_2\tau\sigma_y}
 =
2\cosh K_1\cosh K_2(1+t\sigma_x\sigma_y)
 =
\frac{2\cosh K_1\cosh K_2}{\cosh\beta_c}
e^{\beta_c\sigma_x\sigma_y}.
\tag{SD24}
$$

Thus the marginal law of all original vertices is exactly the original nearest-neighbor law. This holds in every finite free box if precisely its internal $e_1$ edges are replaced; no outside edge is introduced. Conditional on the old spins, the new spins are independent. Taking the free outer-box limit therefore gives a canonical decorated law whose original marginal is exactly $\mu_{\beta_c}^{\rm f}$.

At an edge with endpoints $x,y=x+e_1$,

$$
\begin{split}
\mathbb E[\tau_x\mid\sigma]
 &=A_x\sigma_x+B_x\sigma_y,\\
A_x&=\frac{u_x(1-v_x^2)}{1-t^2},\qquad
B_x=\frac{v_x(1-u_x^2)}{1-t^2},\\
q_x&:=A_x+B_x=\frac{u_x+v_x}{1+t}>0 .
\end{split}
\tag{SD25}
$$

This follows by solving the two cases $\sigma_x=\sigma_y$ and
$\sigma_x=-\sigma_y$, or by expanding $\tanh(K_1\sigma_x+K_2\sigma_y)$.
Both coefficients are nonnegative.

### Barycentric calibration

For an arbitrary choice $\theta_x\in(0,1)$, define

$$
u_x^2=
t\,\frac{1-(1-t)\theta_x}{t+(1-t)\theta_x},
\qquad
v_x=t/u_x .
\tag{SD26}
$$

Then $t<u_x,v_x<1$, so both couplings are finite and positive, and

$$
\frac{B_x}{q_x}=\theta_x,\qquad
\frac{A_x}{q_x}=1-\theta_x.
\tag{SD27}
$$

Indeed $B/q=t(1-u^2)/[(1-t)(u^2+t)]$, which solves to (SD26).
Set

$$
\zeta_x=\tau_x/q_x,\qquad
z_x=a(x+\theta_x e_1).
\tag{SD28}
$$

The added spin is placed at its barycentric point on the old edge and satisfies

$$
\mathbb E[\zeta_x\mid\sigma]
=(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1}.
\tag{SD29}
$$

The normalization is uniformly bounded even as $\theta_x$ approaches the endpoints:
$q_x\ge 2\sqrt t/(1+t)$ by $u_xv_x=t$.
For a uniformly bounded family of finite coupling tangents, restrict
$\theta_x$ to $[\varepsilon,1-\varepsilon]$; the field estimate itself only uses the displayed lower bound for $q_x$.

The averaging kernel has $M=1$ and column sums
$1-\theta_y+\theta_{y-e_1}\le2$.
Therefore Theorem 4.1 applies with a constant independent of all the choices $\theta_x$, including arbitrary microscopic inhomogeneity. This proves (SD1) for

$$
\Psi_a^{\rm dec}(f)
=b_a\sum_x\frac{\tau_x}{q_x}
           f\bigl(a(x+\theta_xe_1)\bigr).
\tag{SD30}
$$

This field uses one calibrated new spin per old cell. It is not the unweighted sum over every vertex of the enlarged graph; that different convention would have a different leading amplitude. An explicitly normalized average of several such representatives may also be used.

## 6. The actual local response along the constant-effective-coupling curve

Let a differentiable parameter $s$ vary $K_1,K_2$ subject to
$\tanh K_1\tanh K_2=t$. For the uniform response assertions in this section,
assume a common open $s$-interval on which all $\theta_x(s)$ belong to
$[\varepsilon,1-\varepsilon]$ and all $|\dot\theta_x(s)|\le B$, uniformly in
$x$ and $a$. The logarithmic derivative of a finite-volume joint density is

$$
\mathcal S_x
=\left(\tau_x-m_x^{\rm edge}\right)
       \left(\dot K_{1,x}\sigma_x+
             \dot K_{2,x}\sigma_{x+e_1}\right),
\qquad
m_x^{\rm edge}=A_x\sigma_x+B_x\sigma_{x+e_1}.
\tag{SD31}
$$

To see the centering, differentiate the conditional partition function in (SD24). Its endpoint-dependent part is constant in $s$; the derivative of its logarithm is consequently independent of the two old spins. Thus subtracting the global normalization is exactly subtracting the conditional mean, as in (SD31).

Every old-spin observable has zero response to this score, at every mesh and finite volume:

$$
\mathbb E[\mathcal S_x F(\sigma)]=0.
\tag{SD32}
$$

For the new observable, differentiate (SD29):

$$
\partial_s\mathbb E[\zeta_x\mid\sigma]
=\dot\theta_x(\sigma_{x+e_1}-\sigma_x).
\tag{SD33}
$$

The left side includes both the Gibbs score insertion and the explicit derivative of the operator normalization $1/q_x$. Omitting that explicit derivative would give the derivative of the uncalibrated amplitude as well.

The precise response statement concerns a fixed old-spin observable $F(\sigma)$, independent of $s$. Conditional expectation gives
$$
\begin{aligned}
\partial_s\mathbb E[\Psi_a^{\rm dec}(f)F]
=b_a\mathbb E F\sum_x\dot\theta_x\big[
 &(\sigma_{x+e_1}-\sigma_x)f(z_x)\\
 &+a((1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1})
            \partial_1f(z_x)\big].
\end{aligned}
\tag{SD33a}
$$
For bounded $\dot\theta$ and $\theta$ in a compact subinterval of $(0,1)$,
(SD10) bounds the first sum in every finite $L^p$ by
$C|b_a|a^{-3/2}p_8(f)$. The second sum has an explicit factor $a$ and satisfies the same bound by (SD12), with one additional derivative of $f$ if needed for a uniform seminorm. Holder therefore gives
$|\partial_s\mathbb E[\Psi_a^{\rm dec}(f)F]|
\le C|b_a|a^{-3/2}\|F\|_{p'}$
for conjugate $p,p'>1$ and fixed $f$. The local formula is first a finite Gibbs identity. Its infinite-volume response is defined directly by the conditional product kernel over the fixed original law $\mu$: at fixed $a$, the derivatives have a uniform, absolutely summable Schwartz bound on the common $s$-interval. This justifies differentiation also for an $L^{p'}(\mu)$ old-spin observable that is not a cylinder function; no weak finite-volume convergence of such an observable is presumed.

This is a calibrated single-insertion response against original-spin probes. Products of such probes with uniformly bounded moments are allowed. It is not a pathwise differentiability statement for a coupling of the added spins, and does not assert a derivative bound for an arbitrary product of $s$-dependent decorated probes without its collision terms.

There is also a law-response bound that avoids a moment assumption. Suppose
$H(\sigma)$ is bounded and measurable, is independent of $s$, and $|H|\le1$; it may depend on $a$ and can be the characteristic multiplier of any collection of old fields. Then
$$
\left|\partial_s\mathbb E\left[
       H(\sigma)e^{i\Psi_a^{\rm dec}(f)}\right]\right|
\le C_f\left(|b_a|a^{-3/2}+b_a^2a^{-3}\right).
\tag{SD33b}
$$
To verify this without differentiating an error bound, put
$r_x=(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1}$ and
$c_x=b_af(z_x)$. The exact conditional characteristic factor is
$$
m_x=\mathbb E[e^{ic_x\zeta_x}\mid\sigma]
=\cos(c_x/q_x)+i q_xr_x\sin(c_x/q_x),\qquad |m_x|\le1.
$$
For $|b_a|$ sufficiently small, uniform bounds on $q_x^{-1}$,
$\dot q_x$, and $\dot\theta_x$ give
$$
|m_x-1|\le C|c_x|,\qquad
|\dot m_x-i\partial_s(c_xr_x)|
\le C(c_x^2+|c_x\dot c_x|).
$$
Differentiate the finite product $\prod_xm_x$. Replace the derivative of its
$x$-factor by $i\partial_s(c_xr_x)m_x$, at the cost of another
$C(c_x^2+|c_x\dot c_x|)$. All the remaining factors have modulus at most one. The leading sum is therefore
$i\,\partial_s\mathbb E[\Psi_a^{\rm dec}(f)\mid\sigma]\prod_xm_x$.
The $L^1$ estimate in (SD33a) controls it. The sum of the error terms is
$O(b_a^2a^{-3})$ by Schwartz summability and
$\dot c_x=b_aa\dot\theta_x\partial_1f(z_x)$.
The same domination justifies the infinite product and its derivative at fixed $a$. This proves (SD33b). Several new fields are covered by replacing $f$ with a fixed linear combination of their tests.

This is a conditional score at a newly inserted spin, not the dimension-three stress of the original graph. There is no identification of (SD31) with a symmetric original-lattice $Q_{ij}^a$, and no claim that it pays the dimension-four translation residual in the first batch.

## 7. Quantitative boundary of the result

For the normalization in the problem, Theorem 4.1 has

$$
\epsilon_a
=c\,a^{3/2-\Delta_\sigma}M_a .
\tag{SD34}
$$

A fixed number of local subdivision or averaging operations is therefore harmless. The general local averaging theorem also allows increasing range provided

$$
M_a=o(a^{\Delta_\sigma-3/2}),
\qquad
aM_a=o(a^{\Delta_\sigma-1/2}),
\tag{SD35}
$$

with uniformly bounded column sums and auxiliary amplitude. These are equivalent forms of $\epsilon_a\to0$, not additional independent conditions. The growing-range statement is for the general averaging/channel theorem; Section 5 supplies a genuine pairwise Ising realization at range one.

A finite nontrivial conformal map moves generic points a physical distance of order one. Representing that displacement by an averaging kernel on the original spins would require range of order $a^{-1}$. The bound (SD34) then becomes $O(a^{1/2-\Delta_\sigma})$, which does not vanish in the requested interval. This is a failure of this estimate to cover the finite map, not a lower bound on its actual response.

Nor can the result simply be iterated $O(a^{-1})$ times and treated as a sum of independent errors. The successive core laws would have to remain the same homogeneous critical Ising law for the Gaussian-domination step to be reused in that form. The construction proves exact preservation only after decimating its specified auxiliary vertices back to the original core. It provides no theorem that a newly chosen deformed core is again the same cubic nearest-neighbor model.

The column and row normalization also have a physical meaning. (SD29) preserves a constant spin value after operator calibration. An uncalibrated new spin has leading amplitude $q_x$, and a macroscopic spatially varying $q_x$ changes the field weight. That is useful for defining a Weyl-source response, but it cannot by itself identify that response with a metric stress insertion. The [Weyl contact note](weyl-contact.md) records the analogous distinction for dangling auxiliary spins.

The useful advance is a controlled piece of actual graph remeshing with a precise normalization and error. The missing step remains a comparison across a finite physical deformation, or an original-model stress/trace estimate that supplies it. Full-mesh existence, the pure-power exponent, non-Gaussianity, and special conformal covariance remain open.

## 8. Sources, read scope, and verification

**[FILS78]** J. Frohlich, R. Israel, E. H. Lieb, B. Simon,
*Phase Transitions and Reflection Positivity. I. General Theory and Long Range Lattice Models*, Communications in Mathematical Physics 62 (1978), 1--34.
[Author-hosted primary PDF](https://math.caltech.edu/SimonPapers/93.pdf).
Actually checked: the shifted partition function and Gaussian-domination convention in Section 4, Eq. (4.11); Proposition 4.5; Theorem 4.6 and its classical proof on page 27. The quantum/Duhamel extension is not used. The needed nearest-neighbor reflection-positive case is classical. The complete-square constant in (SD4) is independently fixed by (SD2).

**[ADS15]** M. Aizenman, H. Duminil-Copin, V. Sidoravicius,
*Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, Communications in Mathematical Physics 334 (2015), 719--742;
[arXiv:1311.1937](https://arxiv.org/abs/1311.1937),
[author-hosted primary PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf).
Actually checked: the finite/free Gibbs-state definition in Section 1.1; Theorem 1.2; Corollaries 1.4--1.5 and the explicit nearest-neighbor applicability in Section 1.4; Proposition A.1 for mixing of the plus state; Proposition B.1 and its uniqueness/continuity conclusion. Only these established state properties are used, not a critical exponent or a scaling-limit theorem.

A secondary normalization cross-check was Biskup's lecture notes, Section 5.2, Theorem 5.6 and its reflection proof. The source dependency for Gaussian domination above is the original FILS paper, not that exposition. Failed first fetches of the www-prefixed Caltech PDF and an IHES copy were resolved by the author URL written above.

**Read-only repository comparison.** At
$78f6b73a64659dce9db4ea8d816ecd09305727e4$,
the Defect unit's
[energy-product-subdivision note](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-defect/msg/energy-product-subdivision.md)
already records the standard path-decimation identity and independence of different path interiors, in a different application to signed energy-product comparisons. Sections 5--6 above rederive their two-edge spin version. No signed energy-product theorem, K4 certificate, or broader graph comparison from that note is adopted.

The constant-effective-coupling algebra and conditional spin regressions are checked by the accompanying [finite check](../check/series_decoration.py). The Gaussian-domination input, compensation limit, Poincare estimate, and all infinite-volume/error assertions are analytic arguments; a finite check is not presented as their proof.

Independent review is complete: [reflection_stress](review-series-decoration.md) independently reconstructed the main theorem and the conditional mean response, while [weyl_contact](../msg/review-series-characteristic.md) separately checked SD33a--SD33b, including the common parameter interval and arbitrary bounded measurable old-spin multiplier. The reflection branch contributed to the discovery of SD33b and explicitly excludes that section from its independent-review claim. The reviews retain the initially identified gaps and confirm their implemented corrections. The [batch report](../output/batch-02.md) and [handoff](../msg/series-decoration.md) place this result beside the stress/Ward interfaces.
