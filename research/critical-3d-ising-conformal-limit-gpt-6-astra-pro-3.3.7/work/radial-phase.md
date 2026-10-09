# Thermodynamic radial states, a phase boundary, and a canonical Ising comparison

Unit **Ising 3.3.7**, batch **008**. Date **2026-10-09 UTC**. Author: **radial_phase008**. Complete derivation for nonauthor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

This note constructs genuine infinite-volume states for the unmodified logarithmic radial family at every positive pinning strength. It proves a high-temperature uniqueness region and a low-temperature symmetry-breaking region, both uniform in that strength. A further connection with Wells comparison gives an explicit, asymptotically sharp **one-sided** comparison of its magnetic transition point with the original Ising critical inverse temperature.

The model remains the original nearest-neighbor interaction throughout. The field normalization used to compare different inverse temperatures is stated explicitly. No Lee–Yang or GHS theorem for the continuous radial family is used. Its critical boundary is defined, but neither continuity at that boundary nor a critical interpolation with controlled four-point response is proved.

## 1. The exact finite model and the statements

Fix \(t>0\), \(\beta\ge0\), and put
\[
 q=t+6\beta.
 \tag{RP1}
\]
For a finite \(H\subset\mathbb Z^3\) and a real uniform field \(h\), define
\[
 d\nu^0_{t,\beta,h,H}(\phi)
 =Z_{t,\beta,h,H}^{-1}
 \prod_{x\in H}|\phi_x|^t
 \exp\left[
 -\frac q2\sum_{x\in H}\phi_x^2
 +\beta\sum_{\substack{\{x,y\}\subset H\\x\sim y}}\phi_x\phi_y
 +h\sum_{x\in H}\phi_x
 \right]d\phi .
 \tag{RP2}
\]
The superscript zero denotes a zero continuous exterior. The diagonal is \(q\) at boundary sites as well. At \(h=0,\beta=\beta_c\), this is exactly the GC radial family, with Gaussian precision \(\beta_c(L_{\rm lat})_{HH}\); at infinite pinning its sign law is the finite **free-boundary Ising** law. It is not a degree-adjusted free Gaussian Laplacian.

On the even torus \(T_L=(\mathbb Z/L\mathbb Z)^3\), \(L\ge4\), use the same density with the periodic nearest-neighbor edges. It can be written
\[
 d\nu^{\rm per}_{t,\beta,h,L}(\phi)\ \propto\
 \prod_x|\phi_x|^t
 \exp\left[
 -\frac t2\sum_x\phi_x^2
 -\frac\beta2\sum_{\{x,y\}}(\phi_x-\phi_y)^2
 +h\sum_x\phi_x\right]d\phi .
 \tag{RP3}
\]
All unordered edges are counted once. The lattice Laplacian has Fourier symbol
\[
 \epsilon(p)=2\sum_{j=1}^3(1-\cos p_j),\qquad
 \mathfrak g_3=\int_{[-\pi,\pi]^3}
 \frac{dp}{(2\pi)^3\,\epsilon(p)}<\infty .
 \tag{RP4}
\]
No numerical value of \(\beta_c\) or \(\mathfrak g_3\) is needed.

The results below are:

1. The zero-exterior measures have a unique local limit along every exhaustion, for every fixed \(t>0,\beta\ge0,h\ge0\), with all local polynomial moments. These are translation-invariant Gibbs measures. The zero-field limit is spin-flip invariant. Positive-field limits followed by \(h\downarrow0\) define a possibly magnetized zero-field Gibbs state.
2. Periodic states satisfy the exact Ward identity and its consequence
   \[
   tE\phi_0^2+\beta E[\phi_0L_{\rm lat}\phi_0]=t+1,
   \qquad
   1+\frac1{t|T_L|}\le E\phi_0^2\le1+\frac1t .
   \tag{RP5}
   \]
   Their infinite-volume limit points have long-range order at least
   \((1-\mathfrak g_3/\beta)_+\). The zero-field magnetic branch satisfies
   \[
   m_{\rm sp}(t,\beta)\ge
   \sqrt{(1-\mathfrak g_3/\beta)_+}.
   \tag{RP6}
   \]
   Formula RP6 is asserted for \(\beta>0\); the \(\beta=0\) magnetization is zero.
3. If \(\beta<1/6\), the Gibbs state is unique among states with uniformly bounded first moments. The constructed states belong to this class. Correlations decay exponentially and their susceptibility has the explicit bound RP22 below.
4. A magnetic phase boundary \(\beta_{\rm sp}(t)\) is well defined and
   \[
   \frac16\le\beta_{\rm sp}(t)\le\mathfrak g_3.
   \tag{RP7}
   \]
   No choice of the behavior exactly at \(\beta_{\rm sp}(t)\) is built into this definition.
5. The radial single-site measure has an optimal Bernoulli lower comparison of squared radius \((t+1)/q\). Consequently, when \(t+1>6\beta_c\),
   \[
   \beta_{\rm sp}(t)\le
   \frac{\beta_c\,t}{t+1-6\beta_c},
   \qquad
   \limsup_{t\to\infty}\beta_{\rm sp}(t)\le\beta_c .
   \tag{RP8}
   \]
   The corresponding lower limit is not proved in this note.

## 2. Normalization, moment bounds, and the singularity at zero

The quadratic form in RP2 has lower bound
\[
 q\sum_x\phi_x^2-2\beta\sum_{\{x,y\}}\phi_x\phi_y
 \ge t\sum_x\phi_x^2 .
 \tag{RP9}
\]
The same holds while any edges are removed or their strengths are reduced. Thus all finite integrals, polynomial insertions, and bounded-parameter field derivatives are integrable. The factor \(|\phi_x|^t\) is locally integrable. The torus at \(t=0\) has a zero-mode divergence and is deliberately excluded.

Integration by parts with \(\phi_x^{2r-1}\), \(r\ge1\), gives
\[
 qE\phi_x^{2r}
 =(t+2r-1)E\phi_x^{2r-2}
 +\sum_{y\sim x}J_{xy}E[\phi_x^{2r-1}\phi_y]
 +h_xE\phi_x^{2r-1}.
 \tag{RP10}
\]
Here \(0\le J_{xy}\le\beta\) and \(|h_x|\le H_0\) are also allowed. At zero, the boundary term is \(O(|\phi_x|^{t+2r-1})\), which vanishes. No integration of \(1/\phi_x\) on its own, and no square integrability of a singular score, is used.

Let \(M_{2r}=\max_x E|\phi_x|^{2r}\). Young's inequality gives
\[
 |a|^{2r-1}|b|\le
 \frac{2r-1}{2r}|a|^{2r}+\frac1{2r}|b|^{2r}.
 \tag{RP11}
\]
Choose a site attaining \(M_{2r}\) in RP10. At zero field this proves
\[
 M_{2r}\le
 t^{-r}\prod_{j=1}^r(t+2j-1).
 \tag{RP12}
\]
It applies on every finite containing graph, including periodic graphs, independently of its volume. For bounded fields use
\[
 H_0|a|^{2r-1}
 \le\frac t2|a|^{2r}+\frac{H_0^2}{2t}|a|^{2r-2}.
 \]
Then
\[
 M_{2r}\le
 (2/t)^r\prod_{j=1}^r
 \left(t+2j-1+\frac{H_0^2}{2t}\right).
 \tag{RP13}
\]
The second-moment version can be sharpened to
\[
 \sqrt{M_2}\le
 \frac{H_0+\sqrt{H_0^2+4t(t+1)}}{2t}.
 \tag{RP14}
\]
All these constants remain valid while varying edges in the interpolation used for pressure comparisons below.

The product in RP12 implies a uniform bound on \(E e^{a\phi_x^2}\) for every \(a<t/2\); RP13 implies one for every \(a<t/4\). This follows by inserting the moments into the exponential series, whose successive-term ratio tends respectively to \(2a/t\) and \(4a/t\). On any fixed finite set, Hölder gives a corresponding joint exponential-square bound with a possibly smaller \(a\). Thus all local moment limits determine a unique local law, and polynomial moments are uniformly integrable.

## 3. GKS positivity and a full thermodynamic limit

We give the elementary doubled-variable argument in the precise unbounded class needed here. The method is classical Ginibre positivity, recalled with proof in [MSW, Section 2]. It is different from FKG association of all increasing observables and from GHS or Lee–Yang assertions.

Let \(\rho\) be any even one-site measure for which the finite interaction and its absolute-value expansion are integrable. For two independent \(\rho\)-variables \(x,y\), put \(u=x+y,v=x-y\). Every moment \(E u^a v^b\) is nonnegative: it vanishes if \(b\) is odd by interchange of \(x,y\), and if \(a+b\) is odd by simultaneous sign reversal; the remaining case has an even, nonnegative integrand.

For a multiindex \(A\), the expression \(x^A-y^A\) is a polynomial in the variables \(u_i,v_i\) with nonnegative coefficients:
\[
 x^A-y^A
 =2^{1-|A|}
 \sum_{\substack{B\le A\\|B|\ {\rm odd}}}
 \binom AB u^{A-B}v^B .
 \tag{RP15}
\]
The doubled interaction has
\[
 \beta\sum_{\{i,j\}}(x_ix_j+y_iy_j)
 +\sum_i h_i(x_i+y_i)
 =\frac\beta2\sum_{\{i,j\}}(u_iu_j+v_iv_j)
 +\sum_i h_i u_i.
 \]
Its exponential has nonnegative expansion coefficients when \(h_i\ge0\). Expanding two factors of RP15 therefore proves
\[
 E\phi^A\ge0,\qquad
 \operatorname{Cov}(\phi^A,\phi^B)\ge0 .
 \tag{RP16}
\]
The first inequality follows directly by the ordinary interaction expansion. For the second, the doubled integral of
\((x^A-y^A)(x^B-y^B)\) equals twice the partition-function square times the covariance. For the radial measure all expansions are absolutely integrable: after taking absolute values, RP9 still controls the \(x\) and \(y\) Gaussian tails. Polynomial factors do not change that conclusion.

Hold \(t,\beta\), and hence \(q\), fixed. Adding new vertices initially adds an independent one-site product; turning on the missing nonnegative edges increases every monomial expectation by RP16. At a uniform field \(h\ge0\), each local monomial expectation is therefore a nondecreasing net in the finite containing set. RP12–RP13 and Hölder bound that net. Every local moment has a finite limit. The exponential-square bound gives tightness, moment determinacy, and all local moment convergence, so no subsequence is needed.

Call the resulting state \(\nu^0_{t,\beta,h}\). Cofinality of the exhausting sets makes it translation invariant. For \(h=0\) it is spin-flip invariant. Negative fields can be defined by spin reversal.

For completeness these limits satisfy the actual continuous-spin DLR specification. A finite-set conditional kernel depends only on finitely many neighboring exterior coordinates. Its expectation of a bounded continuous function is bounded and continuous in those coordinates: restrict exterior coordinates to a compact set and use RP9 to dominate the finite integrals. The DLR identities in the finite approximants thus pass to the limit against bounded continuous exterior cylinder functions. A monotone-class extension gives the full finite-set DLR identities. The singularity of the one-site density at zero does not spoil this continuity. In particular each coordinate of an infinite-volume state obtained here has a density and no atom at zero.

At fixed \(t,\beta\), every monomial expectation is also nondecreasing in \(h\ge0\). Letting \(h\downarrow0\), using RP13 uniformly for \(0\le h\le1\), constructs another zero-field Gibbs state
\[
 \nu^{\uparrow}_{t,\beta}
 =\lim_{h\downarrow0}\nu^0_{t,\beta,h},\qquad
 m_{\rm sp}(t,\beta)=E_{\nu^\uparrow_{t,\beta}}\phi_0\ge0.
 \tag{RP17}
\]
Its spin reversal is a second Gibbs state whenever \(m_{\rm sp}>0\). We do not need to declare either state extremal or identify the zero-field free state with their symmetric mixture.

Periodic measures have local subsequential limits by RP12–RP13. They are translation-invariant Gibbs states by the same DLR argument. At zero field they are spin-flip invariant. All local polynomial moments pass along a converging subsequence.

## 4. A real-field one-site estimate without GHS

For the precision-one one-site law
\[
 d\rho_t(x)\propto |x|^t e^{-x^2/2}\,dx,\qquad
 M_t(s)=E_{\rho_t}e^{sX},
 \]
the same integration by parts with \(x\) yields
\[
 M_t''(s)=sM_t'(s)+(t+1)M_t(s).
 \tag{RP18}
\]
Write \(m_t(s)=M_t'(s)/M_t(s)\). Then
\[
 \operatorname{Var}_s X=m_t'(s)
 =t+1+s m_t(s)-m_t(s)^2 .
 \tag{RP19}
\]
For \(s\ge0\),
\[
 M_t(s)=e^{s^2/2}
 \frac{E|Z+s|^t}{E|Z|^t},\qquad Z\sim N(0,1).
 \]
The variable \(|Z+s|\) increases in the usual one-dimensional stochastic order as \(s\) increases on \([0,\infty)\). Indeed, for \(r\ge0\), differentiating
\(\Pr(|Z+s|>r)\) gives
\(\varphi(r-s)-\varphi(r+s)\ge0\), where \(\varphi\) is the standard normal density. Since \(r^t\) is increasing, \(E|Z+s|^t\) is nondecreasing. The Gaussian convolution makes it differentiable even when \(0<t<1\). Hence \(m_t(s)\ge s\ge0\).

Substitution in RP19, and spin reversal for \(s<0\), prove
\[
 0\le\operatorname{Var}_s X\le t+1
 \quad\text{for every real }s.
 \tag{RP20}
\]
The constant is exact at \(s=0\). This is a real-field variance estimate; it asserts no sign for \(m_t''\) and no location of complex zeros.

After changing precision from one to \(q\), tilted one-site means are Lipschitz with constant
\[
 c=\frac{t+1}{q}.
 \]
The tilt \(e^{s x}\) has monotone likelihood ratio, so its one-dimensional laws are stochastically ordered in \(s\). Their quantile coupling has Wasserstein distance of order one equal to their mean difference. Consequently changing one neighbor coordinate by \(\delta\) changes the conditional one-site law by at most \(c\beta|\delta|\) in that distance.

## 5. High temperature, uniqueness, and correlation decay

Let
\[
 a=\frac{\beta(t+1)}{t+6\beta},\qquad
 \alpha=6a.
 \tag{RP21}
\]
For \(t>0\), the inequality \(\alpha<1\) is equivalent to \(\beta<1/6\). We provide the finite coupling argument instead of importing a uniqueness theorem for an unspecified single-site class.

Compare two finite Gibbs laws with the same interactions, possibly different boundary coordinates or fields. Couple random-scan one-site heat-bath updates by the quantile coupling just described. There is a stationary joint coupling with the correct marginals: begin with any coupling of those Gibbs laws, whose marginals remain fixed under every update; the Cesàro averages are tight, and their weak limit is stationary because the coupled transition kernel is Feller. Integrability of the first coordinate differences follows from the fixed marginals.

Let \(u_x\) be the expected absolute coordinate difference in this stationary coupling. The update at \(x\) and RP20 give
\[
 u_x\le a\sum_{\substack{y\sim x\\y\in H}}u_y
 +a\sum_{\substack{y\sim x\\y\notin H}}
      |\eta_y-\eta'_y|
 +c|h_x-h'_x|.
 \]
Put \(A_{xy}=a\mathbf1_{x\sim y}\) on \(H\). Since its row sums are at most \(\alpha<1\), iteration gives \(u\le(I-A)^{-1}b\), where \(b\) is the boundary/field term. The discarded \(A^nu\) tends to zero in every finite box.

For two infinite-volume Gibbs states with
\(\sup_x E|\phi_x|\le M\), condition both on their exteriors to a large box and apply this comparison. Average over an arbitrary coupling of the exteriors. The expected boundary difference is at most \(2M\). Every path from a fixed interior site to the exterior has length at least its distance to the complement, so the bound tends to zero at least as a constant times \(\alpha^{\operatorname{dist}(x,H^c)}\). The same estimate for finitely many coordinates proves equality on bounded Lipschitz cylinder functions, hence equality of the two states. This is the claimed uniqueness class. The states constructed in Section 3 have uniformly bounded moments and belong to it.

For correlations, vary only the field at \(y\) in a finite zero-exterior box. Differentiating the finite mean at \(x\), using the field comparison, gives
\[
 |\operatorname{Cov}(\phi_x,\phi_y)|
 \le c(I-A)^{-1}_{xy}
 \le\frac{c\,\alpha^{|x-y|_1}}{1-\alpha}.
 \]
At zero field the covariance is nonnegative by RP16. Pass to the thermodynamic limit and sum the nonnegative matrix-series bound, rather than the coarser pointwise geometric bound. This proves
\[
 \boxed{
 0\le E\phi_0\phi_x\le
 \frac{t+1}{t(1-6\beta)}
 \alpha^{|x|_1},\qquad
 \chi_t(\beta):=\sum_xE\phi_0\phi_x
 \le\frac{t+1}{t(1-6\beta)} .}
 \tag{RP22}
\]
The equality \(c/(1-\alpha)=(t+1)/[t(1-6\beta)]\) uses the actual diagonal \(q=t+6\beta\). At \(\beta=0\), the off-site bound is understood directly from independence.

Uniqueness identifies \(\nu^\uparrow_{t,\beta}\) with the spin-flip invariant zero-field state, so \(m_{\rm sp}(t,\beta)=0\) for \(\beta<1/6\).

## 6. Gaussian domination with the correct single-site hypothesis

The adopted original source is Fröhlich–Simon–Spencer [FSS], Section 2, Theorems 2.1–2.3 and the complete proof through Lemma 2.4 and the transfer-matrix argument. In the source's nearest-neighbor, unordered-edge convention, its consequence for a scalar periodic model is
\[
 E e^{(\phi,f)}
 \le \exp\left(\frac1{2\beta}(f,L_{T_L}^{-1}f)\right),
 \qquad \sum_x f_x=0.
 \tag{RP23}
\]
The inverse is on the orthogonal complement of constants. Equivalently,
\[
 E|\,|T_L|^{-1/2}\sum_xe^{ip\cdot x}\phi_x|^2
 \le\frac1{\beta\epsilon(p)},\qquad p\ne0 .
 \tag{RP24}
\]
The Fourier normalization and the factor in RP24 also follow by taking second derivatives of RP23. They agree with the Gaussian model with precision \(mI+\beta L\) as \(m\downarrow0\).

There is a necessary integrability repair. The single-site measure in FSS is assumed to integrate \(e^{A x^2}\) for every \(A\). The radial density \(|x|^t e^{-qx^2/2}\) does **not** have that property. Apply the theorem first to
\[
 \mathbf1_{|x|\le B}|x|^t e^{-qx^2/2}\,dx .
 \]
This has compact support, and all FSS hypotheses hold, including identical single-site distributions on the torus. For each fixed finite torus, let \(B\to\infty\). RP9, including a linear source, dominates the finite integrals and all second-moment insertions. Thus RP23–RP24 pass to the actual radial law. This is a fixed-volume cutoff limit, taken before the subsequent thermodynamic limit; it requires no uniform cutoff error in the volume.

For clarity, FSS proves a stronger bond-gradient generating-function bound. Its proof uses the positive-definite kernel \(\exp[-\beta(s-s')^2/2]\), a Cauchy–Schwarz inequality for the corresponding bilinear form, and trace Hölder applied successively in the lattice directions. None of these steps imposes the Lee–Yang property on the one-site measure. The source permits a field through its one-site measure, but only its zero-field version is needed for RP24 here.

The present law is also reflection positive on even tori: after splitting at a bond reflection, each cross interaction expands \(e^{\beta\phi_x\phi_{\theta x}}\) as a sum of reflected squares with nonnegative coefficients, while the identical one-site measures and within-half interactions form the two factors. Absolute convergence follows from RP9, or by cutoff and passage to the limit. This is a distinct statement from RP16 and RP20; reflection positivity alone without the Gaussian-domination argument is not substituted for RP24.

## 7. The Ward identity resolves the finite zero mode

Take \(h=0\) on \(T_L\), write \(V=|T_L|\), and let
\[
 \widehat\phi(p)=V^{-1/2}\sum_xe^{ip\cdot x}\phi_x,\qquad
 C_L(p)=E|\widehat\phi(p)|^2.
 \]
For this infrared argument assume \(\beta>0\). At \(\beta=0\), RP5 follows directly from the independent one-site second moment \((t+1)/t\).
Translation invariance and RP10 with \(r=1\) give the exact Ward identity
\[
 tE\phi_0^2+\beta E[\phi_0L_{T_L}\phi_0]=t+1 .
 \tag{RP25}
\]
Parseval and RP24 give
\[
 \beta E[\phi_0L_{T_L}\phi_0]
 =\frac\beta V\sum_{p\ne0}\epsilon(p)C_L(p)
 \le\frac{V-1}{V}.
 \tag{RP26}
\]
The left side is nonnegative. Substitution proves both sides of RP5, including the finite correction \(1/(tV)\).

The spatial average \(M_L=V^{-1}\sum_x\phi_x\) therefore satisfies
\[
 \boxed{
 E M_L^2\ge
 1+\frac1{tV}
 -\frac1{\beta V}\sum_{p\ne0}\frac1{\epsilon(p)} .}
 \tag{RP27}
\]
No estimate at \(p=0\) has been assumed. The \(V-1\) nonzero modes in RP26 are exactly what leaves the displayed finite correction.

In dimension three,
\[
 \frac1V\sum_{p\ne0}\epsilon(p)^{-1}\longrightarrow\mathfrak g_3.
 \tag{RP28}
\]
Here is the needed control of the singular Riemann sum. On the momentum cube,
\(\epsilon(p)\ge c|p|^2\). For nonzero grid vectors \(p=2\pi n/L\) with
\(|p|\le\delta\), the sum divided by \(V\) is at most
\[
 C L^{-1}\sum_{0<|n|\le C\delta L}|n|^{-2}\le C'\delta .
 \]
The last bound follows by grouping integer vectors in shells \(j\le|n|<j+1\), of cardinality at most \(C(j+1)^2\). Away from zero the ordinary Riemann sums converge. This proves RP28 and also uniform integrability near zero.

## 8. Long-range order in periodic limit points

Fix \(t>0,\beta>0\) and a local limit point of the zero-field periodic laws. Its two-point function is represented by the limit of the positive measures
\[
 \omega_L=\frac1V\sum_p C_L(p)\delta_p
 \]
on the momentum torus. To see this without a choice of Fourier convention, its Fourier coefficient at any fixed lattice vector \(x\) is exactly \(E\phi_0\phi_x\). The moment bounds give compactness, and these coefficients determine the limiting finite measure.

By RP24 and the singular-sum estimate used in RP28, the contribution from nonzero modes has no singular part and has a density bounded by
\[
 0\le r(p)\le \frac1{\beta\epsilon(p)}
 \]
relative to \(dp/(2\pi)^3\). Any remaining mass is an atom at zero. Since \(E\phi_0^2\ge1\) in the limit, the atom has mass
\[
 a_{t,\beta}\ge1-\mathfrak g_3/\beta.
 \tag{RP29}
\]
The density is integrable, so the Riemann–Lebesgue lemma gives the actual pointwise long-range limit
\[
 E\phi_0\phi_x\longrightarrow a_{t,\beta}
 \quad\text{as }|x|\to\infty .
 \tag{RP30}
\]
In particular, if \(\beta>\mathfrak g_3\), the centered, spin-flip invariant periodic limit is not translation ergodic: the variance of the limiting spatial average is positive. No assertion identifying this periodic state with the zero-field zero-exterior state is made.

## 9. Pressure and spontaneous magnetization, without a Lee–Yang step

Let \(p_{t,\beta}(h)\) be the limit of \(|H|^{-1}\log Z_{t,\beta,h,H}\) along cubic boxes, with the unnormalized one-site density used in RP2. This pressure exists and is the same for free and periodic boxes.

Here are the needed details. Changing an internal edge of strength \(J\) changes \(\log Z\) at rate \(E\phi_x\phi_y\), whose absolute value is bounded by RP14. Cutting a box into subboxes therefore changes \(\log Z\) by at most a constant times the number of cut edges. Tiling a large cube by cubes of side \(\ell\), with the leftover sites in slabs of vanishing relative volume, bounds the difference between the pressure of the large cube and that of the \(\ell\)-cube by \(C/\ell+o(1)\). The leftover contribution is controlled by cutting its incident edges and using its finite one-site partition function. Applying this for arbitrarily large \(\ell\) proves the Cauchy criterion for the pressure. Adding the periodic wrapping edges changes only \(O(L^2)\) edges and hence has no effect on the limit. These bounds hold locally uniformly in the field.

The pressure is even and convex in \(h\). Its finite free-box derivative is the average magnetization. At \(h\ge0\), this average converges to \(m_{t,\beta}(h)=E_{\nu^0_{t,\beta,h}}\phi_0\). Indeed every finite-box site mean is bounded above by its infinite-volume limit. For sites whose distance from the boundary exceeds a fixed \(\ell\), volume monotonicity bounds it below by the centered \(\ell\)-box mean. The fraction of the remaining sites tends to zero, and RP14 controls their contribution. Send the large box to infinity and then \(\ell\to\infty\).

Elementary convexity therefore gives
\[
 p'_{t,\beta,-}(h)\le m_{t,\beta}(h)\le p'_{t,\beta,+}(h).
 \]
Letting \(h\downarrow0\), both one-sided derivatives tend to \(p'_{t,\beta,+}(0)\), so
\[
 m_{\rm sp}(t,\beta)=p'_{t,\beta,+}(0).
 \tag{RP31}
\]
This identification uses no differentiability at nonzero field and no uniqueness theorem there.

Now let \(\delta=1-\mathfrak g_3/\beta>0\). By RP27–RP28,
\(\liminf_L EM_L^2\ge\delta\). Jensen and RP12 give
\[
 EM_L^4\le E\phi_0^4\le\frac{(t+1)(t+3)}{t^2}.
 \]
For every \(0<b<\sqrt\delta\), Cauchy–Schwarz yields
\[
 \Pr(|M_L|>b)
 \ge \frac{(EM_L^2-b^2)^2}{EM_L^4}
 \]
whenever the numerator's unsquared difference is positive. Thus for all sufficiently large \(L\), spin reversal gives \(\Pr(M_L>b)\ge c_{b,t,\beta}>0\). For any \(h>0\),
\[
 \frac{Z^{\rm per}_{t,\beta,h,L}}
      {Z^{\rm per}_{t,\beta,0,L}}
 =Ee^{hVM_L}\ge c_{b,t,\beta}e^{hVb}.
 \]
Take logarithms, divide by \(V\), and pass to the pressure limit:
\(p(h)-p(0)\ge hb\). Then RP31 and \(b\uparrow\sqrt\delta\) prove RP6.

This pressure argument supplies the step from zero-field long-range order to a magnetized Gibbs branch. It does not import the separate Lee–Yang argument used for certain examples in FSS.

## 10. Fixed single-site reference and a genuine magnetic boundary

Changing \(\beta\) in RP2 changes both the edge coefficient and its diagonal. A direct assertion that every original-coordinate correlation increases with \(\beta\) would be unjustified. Instead set
\[
 y_x=\sqrt q\,\phi_x,\qquad
 k=\frac{\beta}{t+6\beta},\qquad
 \ell=\frac h{\sqrt q}.
 \tag{RP32}
\]
The one-site law becomes the fixed law \(\rho_t(dy)\propto|y|^t e^{-y^2/2}dy\), and the pair coefficient is \(k\in[0,1/6)\). For each fixed \(t>0\), the map \(\beta\mapsto k\) is strictly increasing, with inverse
\[
 \beta=\frac{tk}{1-6k}.
 \]
The GKS proof gives monotonicity in \(k\) and in the nonnegative reference field \(\ell\). Thus the spontaneous reference magnetization
\(\widetilde m_{\rm sp}(t,k)\) is nondecreasing in \(k\), and
\[
 m_{\rm sp}(t,\beta)
 =q^{-1/2}\widetilde m_{\rm sp}(t,k).
 \tag{RP33}
\]
Although the left side need not itself be monotone under this rescaling, its positivity set is an upper interval. Define
\[
 \beta_{\rm sp}(t)
 =\inf\{\beta\ge0:m_{\rm sp}(t,\beta)>0\}.
 \tag{RP34}
\]
Section 5 makes this set empty below \(1/6\); RP6 makes it nonempty above \(\mathfrak g_3\). This proves RP7, and shows \(m_{\rm sp}=0\) strictly below this boundary and \(m_{\rm sp}>0\) strictly above it. Behavior at the boundary is unspecified.

Neither equality of the magnetic boundary with a susceptibility threshold nor a power law at this boundary follows from its definition. We have not proved continuity, uniqueness, or a scaling limit at \(\beta_{\rm sp}(t)\).

## 11. Gamma squares give a canonical Wells comparison

This is an additional connection to the original Ising model. Let
\[
 d\rho_{t,q}(x)\propto |x|^t e^{-qx^2/2}\,dx,\qquad
 S^2=\frac{t+1}{q}.
 \tag{RP35}
\]
Then \(Y=X^2\) is Gamma with shape \(a=(t+1)/2\) and scale \(2/q\). Its centered moment generating function near zero is
\[
 E e^{z(Y-S^2)}
 =\exp\left[
 a\sum_{j=2}^\infty\frac{(2z/q)^j}{j}
 \right].
 \tag{RP36}
\]
Every Taylor coefficient on the right is nonnegative. Therefore
\[
 E(X^2-S^2)^n\ge0\quad(n\ge0);
 \qquad E(X^2-S^2)=0 .
 \tag{RP37}
\]

We next prove, in this unbounded setting, the Wells comparison criterion actually needed. Let \(Y_S\) take values \(\pm S\) with equal probabilities, independently of \(X\). For all integers \(m,n\ge0\),
\[
 E[(X+Y_S)^m(X-Y_S)^n]\ge0 .
 \tag{RP38}
\]
If \(m+n\) is odd, the expectation vanishes by simultaneous sign reversal. If \(m,n\) are both even, the integrand is nonnegative. If both are odd, interchange \(m,n\) using \(Y_S\mapsto-Y_S\), and assume \(n=m+2j\). Averaging over \(Y_S\) gives
\[
 E[(X^2-S^2)^m Q_j(X^2)],
 \quad
 Q_j(u)=\frac{(\sqrt u+S)^{2j}+(\sqrt u-S)^{2j}}2.
 \]
This is a polynomial in \(u\ge0\) with nonnegative coefficients, hence is nonnegative and nondecreasing. Since
\((u-S^2)^m[Q_j(u)-Q_j(S^2)]\ge0\), RP37 gives
\[
 E[(X^2-S^2)^m Q_j(X^2)]
 \ge Q_j(S^2)E(X^2-S^2)^m\ge0.
 \]
This proves RP38.

The mechanism is precisely the Wells criterion proved in [MSW, Theorem 3.1 and its proof, equations (3.5)–(3.8)]. Its theorem is formally stated for compactly supported measures; the preceding direct calculation proves the required criterion for the present Gamma-square law, without asserting that compact-support hypothesis away.

Use two fields, the first with product law \(\rho_{t,q}\) and the second with product Bernoulli law at radius \(S\). The doubled interaction and RP15 again have nonnegative coefficients in \(u=x+y,v=x-y\), and now RP38 gives nonnegative single-site integrals. The integral of \(x^A-y^A\) against the doubled interacting density is
\[
 Z_\rho Z_S\big(E_\rho\phi^A-E_S y^A\big).
 \]
It is nonnegative, hence all monomial expectations of the continuous law dominate those of this Bernoulli model, at the same nonnegative pair couplings and nonnegative fields.

The expansion is valid for our unbounded first field. Its absolute-value integrand is bounded by a polynomial times
\[
 \prod_x|x_x|^t
 \exp\left[-\frac t2\sum_xx_x^2+H_0\sum_x|x_x|\right]
 \]
times a finite constant from the bounded Bernoulli coordinates. This follows from RP9. Thus termwise integration and the doubled comparison are justified in every finite graph.

The radius \(S\) in RP35 is optimal among constant Bernoulli lower comparisons that hold for all nonnegative couplings: at zero coupling, comparing the monomial \(x^2\) forces \(S^2\le EX^2\), and equality is attained here. This optimality concerns the one-site comparison criterion, not the actual phase boundary.

## 12. Consequences at the original nearest-neighbor interaction

Apply Section 11 with \(q=t+6\beta\). For every finite \(H\), nonnegative uniform \(h\), and multiindex \(A\),
\[
 E_{\nu^0_{t,\beta,h,H}}\phi^A
 \ge
 S^{|A|}
 \left\langle\sigma^A\right\rangle^{{\rm f}}_
 {H,\,\beta S^2,\,hS},
 \qquad S^2=\frac{t+1}{t+6\beta}.
 \tag{RP39}
\]
On the right the Ising convention is energy
\(\beta S^2\sum_{\{x,y\}}\sigma_x\sigma_y+hS\sum_x\sigma_x\): its magnetic field is the coefficient in the exponent. Send \(H\uparrow\mathbb Z^3\), then \(h\downarrow0\). The original Ising field limit equals the plus-state magnetization \(m_{\rm I}^+\), with the conventions recalled in [ADCS, equations (1.1)–(1.4)]. This gives
\[
 \boxed{
 m_{\rm sp}(t,\beta)\ge
 \sqrt{\frac{t+1}{t+6\beta}}\,
 m_{\rm I}^+\left(
   \frac{\beta(t+1)}{t+6\beta}\right).}
 \tag{RP40}
\]
The usual defining Ising transition property is \(m_{\rm I}^+(\gamma)>0\) for \(\gamma>\beta_c\). If \(t+1>6\beta_c\), the argument in RP40 exceeds \(\beta_c\) whenever
\[
 \beta>\frac{\beta_c t}{t+1-6\beta_c}.
 \]
Taking the infimum in RP34 proves RP8. No assertion about equality at the comparison threshold is needed.

This is a genuine one-sided control of a thermodynamic transition curve. It improves a fixed-cylinder endpoint statement by showing that, for every fixed \(\beta>\beta_c\), the radial model is magnetized for every sufficiently large \(t\). It does not give the corresponding eventual absence of magnetization at every fixed \(\beta<\beta_c\).

## 13. Return to the prescribed critical state after the thermodynamic limit

For the zero-field zero-exterior state constructed in Section 3, the reviewed RE20 estimate passes to the thermodynamic limit at each fixed \(t\ge1\):
\[
 \left\|
 \operatorname{Law}_{\nu^0_{t,\beta_c,0}}(\operatorname{sign}\phi_K)
 -\mu_{\beta_c}^{\rm f}|_K
 \right\|_{\rm TV}
 \le
 C_{\beta_c}\frac{|\Lambda_R|}{t}
 +\sum_{x\in K}
 \langle\sigma_x\rangle^+_{\Lambda_R,\beta_c},
 \quad K\subset\Lambda_R .
 \tag{RP41}
\]
Indeed all finite sign cylinders pass under local weak convergence because the limiting continuous state has no coordinate atom at zero. Finite sign spaces turn convergence of their probabilities into total variation convergence.

First fix \(K,R\), let \(t\to\infty\), and then let \(R\to\infty\). The inherited, reviewed critical continuity theorem makes the second term vanish. Thus the actual infinite-volume radial states return to the specified critical free Ising state on every fixed sign cylinder.

The continuous coordinates also converge on every fixed set, with all local polynomial moments. GC39 gives
\(E(|\phi_x|-1)^2\le C_{\beta_c}/t\), uniformly in the finite containing set and \(t\ge1\), and hence in the constructed thermodynamic state. The uniform higher moments RP12 for \(t\ge1\) upgrade this to convergence of every fixed polynomial product to its sign counterpart by Hölder and interpolation. Combining with RP41 proves the claim.

This order of limits now involves a Gibbs state independently constructed for every \(t>0\). It still fixes the observed set before pinning is removed. It does not pay the growth of the original critical Schwartz source and does not interchange a critical scaling limit with the hard endpoint.

## 14. A boundary-independent critical hard-limit statement

There is also a useful statement for the magnetized branch, without identifying it with the free state at finite \(t\). Let \(\mu_t\) be any translation-invariant zero-field Gibbs state of RP2 at \(\beta=\beta_c\), having a finite second moment. This includes \(\nu^\uparrow_{t,\beta_c}\) and periodic limit points. For \(t\ge1\), its one-site conditional radial law, conditional on the other coordinates and the sign at the site, is
\[
 r^t e^{-qr^2/2+br}\,dr,\qquad
 |b|\le\beta_c\sum_{y\sim x}|\phi_y|,
 \quad q=t+6\beta_c .
 \]
The actually reviewed GC36–GC38 argument gives variance at most \(q^{-1}\), radial mean Lipschitz in \(b\) with constant \(q^{-1}\), and zero-tilt mean between \(\sqrt{t/q}\) and \(\sqrt{(t+1)/q}\).

Let \(M=\|\phi_0\|_2<\infty\). Conditional centering and Minkowski, averaged in the state, give
\[
 M\le q^{-1/2}+m(0)+(6\beta_c/q)M .
 \]
Solving this inequality first, and then applying it around radius one, yields
\[
 E_{\mu_t}(|\phi_0|-1)^2\le C_{\beta_c}/t
 \tag{RP42}
\]
with a constant independent of the particular state. No boundedness of a conditional moment under an entire infinite sign configuration is assumed; the estimate uses only the one-site conditioning just stated and the unconditional \(M\).

Condition on all radii and on the signs outside a fixed \(\Lambda_R\). The finite DLR law of its signs has exactly the Ising couplings \(\beta_c r_xr_y\), including crossing edges. Comparing these finitely many couplings with \(\beta_c\), averaging RP42 and using Cauchy–Schwarz on \(r_xr_y-1\), gives the GC35-type bound
\[
 \left\|
 \operatorname{Law}_{\mu_t}(\operatorname{sign}\phi_K)
 -\mu_{\beta_c}^{\rm f}|_K
 \right\|_{\rm TV}
 \le C_{\beta_c}|\Lambda_{R+1}|t^{-1/2}
 +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R,\beta_c}.
 \tag{RP43}
\]
The comparison with the critical state uses the same finite plus/minus monotone coupling as GC35. Taking \(t\to\infty\) and then \(R\to\infty\) proves a fixed-cylinder hard limit independent of which such radial Gibbs state is selected.

In particular,
\[
 \lim_{t\to\infty}m_{\rm sp}(t,\beta_c)=0.
 \tag{RP44}
\]
To see this, use
\(|E\phi_0-E\operatorname{sign}\phi_0|
\le E||\phi_0|-1|\), RP42, and RP43 at \(K=\{0\}\). This is compatible with \(\beta_{\rm sp}(t)<\beta_c\) and magnetizations that tend to zero. It does not prove \(\liminf_t\beta_{\rm sp}(t)\ge\beta_c\).

## 15. Failure records, limits, and next estimates

### Finite or local endpoint convergence does not determine the transition point

RP41 and RP43 concern fixed cylinders, and RP44 concerns the value of the order parameter at the fixed original critical coupling. They allow positive but vanishing magnetization on a subcritical interval depending on \(t\). The missing converse to RP8 is the following concrete stability statement:
\[
 \text{for each fixed }\beta<\beta_c,\quad
 m_{\rm sp}(t,\beta)=0
 \text{ for every sufficiently large }t.
 \tag{RP45}
\]
The high-temperature proof gives this only for \(\beta<1/6\). No inference from local hard convergence or convergence of convex pressures supplies RP45 automatically; analytic finite-volume pressures themselves can converge to a pressure with a cusp.

### A bounded Bernoulli upper comparison is impossible

For every finite \(t,q\), \(\rho_{t,q}\) has unbounded support. If it were Ising dominated by Bernoulli spins of a finite radius \(B\), the zero-coupling even moments would satisfy \(EX^{2n}\le B^{2n}\) for every \(n\). But
\[
 EX^{2n}=q^{-n}\prod_{j=1}^n(t+2j-1)
 \]
has \(2n\)-th root tending to infinity. Thus the lower Wells comparison cannot be completed to a finite-radius Bernoulli sandwich. Truncation alone changes the model and needs a uniform error estimate for the magnetic phase criterion.

### The identities do not construct a critical interpolation

The family RP2 exists at every positive \(t\), and RP34 defines a magnetic boundary. We have not proved that the selected boundary has zero magnetization, a diverging correlation length, or a unique critical state. We have not constructed a scale-dependent counterterm that follows this boundary and controls a normalized four-point response. The earlier RC second-curvature obstruction is not bypassed by merely naming a phase boundary.

### Positivity statements retain different meanings

RP16 is GKS positivity for monomials. RP20 is a one-site real-field variance bound. RP23–RP24 are gradient-source Gaussian domination and its infrared consequence. The reflection argument is reflection positivity. None is a general GHS inequality or a Lee–Yang theorem. The reviewed RZ classification already excludes a universal imaginary-axis-zero assertion along non-even-integer pinning parameters. The present proofs are independent of such an assertion.

### Contribution to the complete target

The new results establish actual thermodynamic auxiliary states at the original nearest-neighbor interaction, a nontrivial magnetic phase boundary, its explicit one-sided hard-limit comparison with \(\beta_c\), and fixed-cylinder return to the prescribed original state. They do not establish original Ising non-Gaussian scaling, a fixed pure-power normalization, full real-mesh convergence and all Schwartz mixed moments, the complete OS and clustering package, or smooth off-diagonal kernels with full Möbius covariance.

The next phase estimate is RP45. The next field-theory estimate remains a scale-uniform, signed four-point response along an actually critical or quantitatively controlled tuning. Either requires information beyond the one-site and infrared estimates proved here.

## 16. Sources, actual reading, attribution, and verification

The repository guide, this unit's ENTRY, and the complete input/problem and input/README were read. AGENTS2 and other units were not read or modified for this branch.

**Own adopted proof scope.** The actual GC density, finite endpoint, uniform radial conditioning, local sign comparison, generated endpoint interactions and failure discussion were read in GC23–GC44, together with the corresponding radial and endpoint portions of its nonauthor review. The actual PT definition and restrictions were read, including its retained boundary diagonal, containing-set-dependent correction and endpoint bounds, with the corresponding review sections. No PT finite-box coefficient is being called the same family as RP2. The actual RE13–RE22 proof and its review sections on changed-edge kernels and the critical boundary passage were read for RP41. The RZ scalar definitions, classification statement and actual model/restriction section were read as an already-reviewed warning; none of its zero classification is a premise of the proofs above.

**[FSS].** J. Fröhlich, B. Simon, T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics 50 (1976), 79–95. Primary author-hosted scan: <https://math.caltech.edu/SimonPapers/65.pdf>. Actual reading: Section 2, printed pages 81–84, all statements and the full Gaussian-domination proof including Lemma 2.4 and the trace argument; Section 3's spectral long-range-order argument through printed page 87. The scan's opening page has the shorter page range 79–85, while the file contains the longer article. The adopted single-site hypothesis is recorded and repaired by cutoff in Section 6. The passage in FSS that invokes Lee–Yang for particular models is not adopted.

**[MSW].** J. Madrid, B. Simon, D. R. Wells, *Comparison of Ising Models Under Change of Apriori Measure*, arXiv:2201.10128v1, 25 January 2022, manuscript date 26 January 2022. Primary: <https://arxiv.org/pdf/2201.10128v1>. Actual reading: the framework and complete Ginibre/Wells algebra in Section 2; Theorem 3.1, Lemma 3.2 and the complete proof of the Bernoulli comparison criterion in Section 3; the transition-comparison discussion and Proposition 4.1 in Section 4. Later sphere/spin examples and their majorization proofs are not adopted. The theorem's compact-support boundary and the present integrability extension are stated explicitly. The Gamma-square canonical comparison was derived for the present radial measure using RP36–RP38.

**[ADCS].** M. Aizenman, H. Duminil-Copin, V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3, 29 June 2014. Primary: <https://arxiv.org/pdf/1311.1937v3>. Actual fresh reading: opening definitions and equations (1.1)–(1.4), assumptions C1–C4, the critical-temperature convention, Theorem 1.2 and Corollaries 1.4–1.5. They match the original Ising state and the previously reviewed critical-continuity input. The full historical current proof was not newly rerun or claimed as freshly read. No estimate of its critical-continuity rate is used. The infrared constant of the present continuous-spin theorem is taken from RP23 in the FSS convention and derived again by differentiation; it is not inferred from differently normalized displays.

**Attribution.** Root proposed examining the Gaussian-domination/Ward route as this branch's starting question. The one-site ODE, shifted-normal stochastic monotonicity, the uniform \(\beta<1/6\) condition, and the higher moment integration-by-parts estimate were independently reached by this author and root before root's message supplying that derivation was received; that convergence and root's subsequent construction cautions are recorded here. This author is responsible for the full thermodynamic and pressure arguments, the non-Lee–Yang passage to a magnetic state, the parameter-rescaling definition, the Gamma/Wells comparison, its tail repair, and the phase-boundary limitations. A nonauthor reviewer must not count either contributing party as independent for the shared high-temperature argument.

The new [exact checker](../check/radial_phase.py) was executed once, at **2026-10-09T07:51:07.723269+00:00**, under Python 3.12.14; its [saved output](../check/radial_phase.json) is **PASS**. It checks 255 centered-Gamma direct/cumulant equalities, 15 canonical first-moment zeros, 2295 mixed Wells coefficients (including 540 odd/odd cases), 65 one-site ODE coefficients, 16 doubled-monomial identities, 12 higher-Ward edge identities, 30 temperature/contraction identities and 11 formal comparison-threshold equalities. These are finite algebraic checks. They do not prove the all-order or thermodynamic assertions, do not approximate \(\beta_c\), and do not replace a nonauthor proof review. No old checker was run; this new checker is not rerun merely for review.
