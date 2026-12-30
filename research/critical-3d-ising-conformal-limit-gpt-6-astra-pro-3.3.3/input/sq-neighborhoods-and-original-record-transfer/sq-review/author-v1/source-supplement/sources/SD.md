# Positive density of response scales

**Unit:** Ising 3.3.7.  
**Batch:** 004.  
**Author:** root.  
**Status:** unconditional statements for the original infinite critical free state and its variance-normalized Gaussian source. The fourth-deficit gap and the full conformal-limit target remain open.

## 1. Connection and statement

The new connection is the selection of hyperbolic times in nonuniform dynamics. A positive average growth, together with an upper bound on each increment, produces a positive density of times whose entire past has controlled relative growth. Here time in that combinatorial argument is the logarithm of the spatial scale. The underlying Ising dynamics is still the original rate-one heat bath; it is not replaced by a hyperbolic system.

The running-maximum counting principle is classical Pliss selection. After forming the argument below, the complete relevant statement and proof of Alves–Bonatti–Viana, Lemma 3.1, were checked in the [author-hosted primary paper](https://cmup.fc.up.pt/cmup/jfalves/artigos/abv.pdf), printed pages 15–16. That paper credits Pliss. No SRB-measure or hyperbolicity theorem is used. Our contribution is the Gaussian smoothing that supplies bounded increments in the exact Ising state, the positive-density real-scale application, and its joint response localization.

Retain the definitions of [response-scales.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/response-scales.md):
\[
 G(z)=E_\mu[\sigma_0\sigma_z],\qquad
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad
 V_N=E_\mu\Big(\sum_xw_N(x)\sigma_x\Big)^2,
\]
\[
 a_{N,x}=w_N(x)/\sqrt{V_N},\qquad
 Y_N=\sum_xa_{N,x}\sigma_x,\qquad EY_N^2=1,\qquad N\ge1.
 \tag{SD1}
\]
Every real scale is included in these definitions. Let \(\mathbb Q_N\) be the original positive heat-bath joint law on configuration, source marks \(I,J\), and time \(\mathcal T\). Its already-proved marginals are
\[
 \mathbb Q_N(I=i,J=j)=a_{N,i}a_{N,j}G(i-j),
 \qquad
 \mathbb Q_N(\mathcal T>t)=\langle Y_N,P_tY_N\rangle.
 \tag{SD2}
\]
The marked law is the one in [semigroup-stein.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md); ordinary FK has the same mark marginal but a different configuration marginal.

### Theorem SD

For every \(0<\eta<1\), there is a deterministic measurable set
\(\mathcal E_\eta\subset[1,\infty)\), depending only on the actual two-point function, with
\[
 \liminf_{R\to\infty}
 \frac1{\log R}\int_1^R\mathbf1_{\mathcal E_\eta}(N)\frac{dN}{N}
 \ge\frac{1-\eta}{3-\eta}.
 \tag{SD3}
\]
This \(\eta\) is a freely chosen selection parameter, not a claimed anomalous dimension. There is \(C_\eta<\infty\) such that for \(N\in\mathcal E_\eta\), \(t\ge0\), and \(r\ge1\),
\[
 \mathbb Q_N(\mathcal T\le t)
 \le\min\left\{1,C_\eta
       \left(\frac{\lceil\sqrt{1+t}\rceil}{N}\right)^\eta\right\},
 \tag{SD4}
\]
\[
 \mathbb Q_N(|I-J|_\infty\le r)
 \le\min\{1,C_\eta(r/N)^\eta\}.
 \tag{SD5}
\]
In addition, for every real \(N\ge1\) and \(L\ge1\),
\[
 \mathbb Q_N\big(\max\{|I|_\infty,|J|_\infty\}>LN\big)
 \le C e^{-L^2/4}.
 \tag{SD6}
\]
The right side may be replaced by its minimum with one.

Let
\[
 \mathcal A_N(t,r,L)=
 \{\mathcal T>t,\ |I-J|_\infty>r,\
                  |I|_\infty\le LN,\ |J|_\infty\le LN\}.
\]
Writing \(D_N=3-EY_N^4\), and using the diagonal correction \(B_N\) of batch 002, one has
\[
 \left|D_N+
       3E_{\mathbb Q_N}\big[(Y_N^2-1)\mathbf1_{\mathcal A_N(t,r,L)}\big]\right|
 \le2B_N+3K_N\sqrt{q_N(t,r,L)},
 \tag{SD7}
\]
where \(0\le B_N\le C N^{-4}\), \(\sup_NK_N<\infty\), and, for \(N\in\mathcal E_\eta\),
\[
 q_N(t,r,L)=
 \min\left\{1,C_\eta\left[
 \left(\frac{\lceil\sqrt{1+t}\rceil}{N}\right)^\eta
 +(r/N)^\eta+e^{-L^2/4}\right]\right\}
 \tag{SD8}
\]
is an upper bound for the discarded probability.

Thus if \(t_N=o(N^2)\), \(r_N=o(N)\), \(r_N\ge1\), and \(L_N\to\infty\), the error in SD7 vanishes as \(N\to\infty\) through \(\mathcal E_\eta\). No negative bound for its retained joint expectation is supplied.

## 2. A smoothed susceptibility has bounded logarithmic increments

Define
\[
 \Xi(N)=\sum_{z\in\mathbb Z^3}
              e^{-|z|^2/(4N^2)}G(z),\qquad N>0.
 \tag{SD9}
\]
This is finite because \(0\le G(z)\le1\). It is nondecreasing in \(N\), by nonnegativity of \(G\).

The covariance sequence \(G\) is positive definite. Its spectral representation on the three-dimensional torus is
\[
 G(z)=\int_{[-\pi,\pi]^3}e^{ik\cdot z}\,\rho(dk),
 \qquad \rho\ge0,\quad \rho([-\pi,\pi]^3)=G(0)=1.
\]
The Gaussian series is absolutely summable, so it may be integrated term by term. Poisson summation gives
\[
 \widehat g_N(k)
 :=\sum_z e^{-|z|^2/(4N^2)}e^{ik\cdot z}
 =(2\sqrt\pi N)^3
       \sum_{m\in\mathbb Z^3}e^{-N^2|k+2\pi m|^2}.
\]
Each summand on the right is nonnegative. Replacing \(N\) by \(2N\) therefore gives the pointwise bound
\[
 0\le\widehat g_{2N}(k)\le8\widehat g_N(k).
\]
Integration against \(\rho\) proves the exact doubling bound
\[
 \boxed{\qquad 1\le\frac{\Xi(2N)}{\Xi(N)}\le8.\qquad}
 \tag{SD10}
\]
No summability of \(G\), continuum Fourier density, isotropic power law, or reflection-positivity estimate is required for this step.

For any real \(r\ge1\),
\[
 \chi_{\lfloor r\rfloor}
 =\sum_{|z|_\infty\le r}G(z)
 \le e^{3/4}\Xi(r).
 \tag{SD11}
\]
Conversely, the already-checked critical finite-set criterion and shell count in RS11–RS12 give
\[
 \Xi(N)\ge e^{-3/4}\chi_{\lfloor N\rfloor}
 \ge c_*N,\qquad N\ge1,
 \quad c_*=\frac{e^{-3/4}}{12\tanh\beta_c}>0.
 \tag{SD12}
\]
Here \(\lfloor N\rfloor\ge N/2\) for \(N\ge1\). The underlying critical finite-set theorem is Duminil-Copin–Tassion, [arXiv:1502.03050](https://arxiv.org/pdf/1502.03050), Section 2. Its complete adopted shell argument was independently reviewed in batch 003 and is not repeated as a new theorem here.

## 3. Exact Gaussian source comparison

For \(N\ge1\) and every real \(v\), elementary one-dimensional Gaussian sums satisfy
\[
 e^{-1}N\le
 \sum_{k\in\mathbb Z}e^{-(k+v)^2/N^2}
 \le(2+\sqrt\pi)N.
 \tag{SD13}
\]
For the lower bound, the interval \(|k+v|\le N\) contains at least \(2N-1\ge N\) integers, each contributing at least \(e^{-1}\). For the upper bound, unimodality bounds the sum by the integral plus two terms of size at most one. These bounds are uniform in the shift.

Completing the square yields
\[
 \sum_xw_N(x)w_N(x+z)
 =e^{-|z|^2/(4N^2)}
   \prod_{\ell=1}^3\sum_{k\in\mathbb Z}
             e^{-(k+z_\ell/2)^2/N^2}.
\]
Consequently, with fixed positive constants \(c,C\),
\[
 cN^3\Xi(N)\le V_N\le CN^3\Xi(N),\qquad
 \sum_xw_N(x)^2\le CN^3,
\]
\[
 \boxed{\quad
 \|a_N\|_{\ell^2}^2\le C/\Xi(N),\qquad
 \epsilon_N^2:=\|a_N\|_\infty^2
 \le C/[N^3\Xi(N)]\le CN^{-4}.
 \quad}
 \tag{SD14}
\]
All sums are positive, so the convolution and variance rearrangements use Tonelli. In particular this comparison applies to the infinite Gaussian source at each fixed real scale, not merely to a sharp finite box.

It also follows from SD10 and SD14 that
\[
 V_{\sqrt2N}/V_N\le C
 \qquad(N\ge1).
 \tag{SD15}
\]
Only the monotonicity \(\Xi(\sqrt2N)\le\Xi(2N)\) and the fixed doubling factor are used.

## 4. Counting record scales

Set
\[
 s_j=\log_2\Xi(2^j),\quad
 h_j=s_j-\eta j,\quad
 M_j=\max_{0\le i\le j}h_i,\qquad j\ge0.
\]
By SD10–SD12,
\[
 0\le s_j-s_{j-1}\le3,\qquad
 s_j\ge j+\log_2c_*.
 \tag{SD16}
\]
Choose the strict record set
\[
 \mathcal H_\eta=\{j\ge1:h_j>M_{j-1}\}.
\]
If \(j\notin\mathcal H_\eta\), the running maximum does not increase. If \(j\in\mathcal H_\eta\),
\[
 0<M_j-M_{j-1}\le h_j-h_{j-1}\le3-\eta.
\]
Thus, for every integer \(J\ge1\),
\[
 (3-\eta)\#(\mathcal H_\eta\cap[1,J])
 \ge M_J-M_0
 \ge(1-\eta)J+\log_2c_*-\log_2\Xi(1).
 \tag{SD17}
\]
This is the complete counting proof; no ergodic theorem or random choice of scale is involved.

At every chosen record \(j\), and every \(0\le i\le j\),
\[
 \frac{\Xi(2^i)}{\Xi(2^j)}
 \le2^{-\eta(j-i)}.
 \tag{SD18}
\]
Define
\[
 \mathcal E_\eta=\bigcup_{j\in\mathcal H_\eta}[2^j,2^{j+1}).
 \tag{SD19}
\]
Every complete interval contributes \(\log2\) to logarithmic measure. For \(2^J\le R<2^{J+1}\), counting the complete intervals with \(j\le J-1\) in SD17 and dividing by \(\log R\) proves SD3.

For \(N\in[2^j,2^{j+1})\) with \(j\in\mathcal H_\eta\), and \(1\le r\le2^j\), let \(i=\lceil\log_2r\rceil\). Then \(0\le i\le j\), so monotonicity and SD18 give
\[
 \frac{\Xi(r)}{\Xi(N)}
 \le\frac{\Xi(2^i)}{\Xi(2^j)}
 \le(2^i/2^j)^\eta
 \le(4r/N)^\eta.
\]
If \(2^j<r\le N\), the ratio is at most one, and \(r/N>1/2\) supplies the same conclusion. Hence
\[
 \boxed{\quad
 \frac{\Xi(r)}{\Xi(N)}
 \le4^\eta(r/N)^\eta
 \quad(N\in\mathcal E_\eta,\ 1\le r\le N).
 \quad}
 \tag{SD20}
\]
For example \(\eta=1/2\) supplies logarithmic lower density at least \(1/5\). Positive density does not mean bounded gaps, density one, or every sufficiently large scale.

## 5. Time and mark localization

The inherited local correction estimate, established in the same infinite state and already checked in batch 003, is
\[
 \langle Y_N,(I-P_t)Y_N\rangle
 \le C\chi_m(1+t/m^2)\|a_N\|_{\ell^2}^2,
 \qquad m\in\mathbb N,\ m\ge1.
\]
Its source is the equal-status [unit-2 dynamic-block-corrector](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md), blob ac8e8df0931bf1ad1326946cf841ab0552e9ba9e, through equations (3)–(18). The fixed-source \(\ell^1\) passage is RS8 in this unit; no new finite-volume dynamics limit is taken.

Choose \(m=\lceil\sqrt{1+t}\rceil\). Combining SD2, SD11, SD14 and \(1+t/m^2\le2\) gives
\[
 \mathbb Q_N(\mathcal T\le t)\le C\Xi(m)/\Xi(N).
 \tag{SD21}
\]
For \(m\le N\), use SD20. For \(m>N\), the probability bound by one gives SD4 after enlarging \(C_\eta\).

For the spatial marks, Cauchy–Schwarz for the translated coefficient sequences gives
\[
 \begin{aligned}
 \mathbb Q_N(|I-J|_\infty\le r)
 &=\sum_{|z|_\infty\le r}G(z)\sum_i a_{N,i}a_{N,i+z}\\
 &\le\chi_{\lfloor r\rfloor}\|a_N\|_{\ell^2}^2
 \le C\Xi(r)/\Xi(N).
 \end{aligned}
 \tag{SD22}
\]
The same split at \(r=N\) proves SD5. This is a statement about the exact common source-pair marginal, not a transfer between the FK and heat-bath configuration laws.

For the outer tail, write
\[
 F_N=\sum_xw_N(x)\sigma_x,\qquad
 F_{N,L}^{\rm out}=\sum_{|x|_\infty>LN}w_N(x)\sigma_x.
\]
Pointwise in the coefficients,
\[
 0\le w_N(x)\mathbf1_{\{|x|_\infty>LN\}}
 \le e^{-L^2/4}w_{\sqrt2N}(x).
\]
Since all two-point correlations are nonnegative,
\[
 E(F_{N,L}^{\rm out})^2\le e^{-L^2/2}V_{\sqrt2N}.
\]
The mark marginal and covariance Cauchy–Schwarz then imply
\[
 \mathbb Q_N(|I|_\infty>LN)
 =\frac{E[F_{N,L}^{\rm out}F_N]}{V_N}
 \le e^{-L^2/4}\sqrt{V_{\sqrt2N}/V_N}
 \le C e^{-L^2/4}.
\]
The other mark has the same bound. Their union gives SD6.

## 6. The signed fourth deficit on the retained sector

The previous single-spin chord proof gives, on the actual joint heat-bath law,
\[
 \|Y_N^2-1\|_{L^2(\mathbb Q_N)}
 \le K_N=(3^{1/4}+2\epsilon_N)^2+1.
 \tag{SD23}
\]
Here the endpoint random variable is evaluated under \(\mathbb Q_N\), whereas \(EY_N^4\) in \(D_N\) uses the equilibrium law. Those probability spaces must remain distinct.

For every measurable joint event \(\mathcal B\), Cauchy–Schwarz therefore gives
\[
 \left|E_{\mathbb Q_N}[(Y_N^2-1)\mathbf1_{\mathcal B}]\right|
 \le K_N\sqrt{\mathbb Q_N(\mathcal B)}.
\]
The exact identity
\[
 D_N=-3E_{\mathbb Q_N}(Y_N^2-1)+2B_N,
 \qquad 0\le B_N\le\epsilon_N^2,
 \tag{SD24}
\]
now proves SD7 by taking \(\mathcal B=\mathcal A_N(t,r,L)^c\). The union bound, SD4–SD6 and SD14 prove SD8 and the stated \(N^{-4}\) diagonal error.

There is also an absolute-integral version for the removed short source pairs. Define the nonnegative subdensity
\[
 R^{\le r}_{N,s}
 =\sum_{|i-j|_\infty\le r}
 a_{N,i}a_{N,j}(1-\sigma_i m_i)\delta_iP_s\sigma_j.
\]
Tonelli and the same joint moment bound yield
\[
 \int_0^\infty
 \left|\operatorname{Cov}_\mu(R^{\le r}_{N,s},Y_N^2)\right|\,ds
 \le K_N\sqrt{\mathbb Q_N(|I-J|_\infty\le r)}.
 \tag{SD25}
\]
Thus short source pairs cannot supply a persistent absolute covariance contribution when \(r_N=o(N)\) on \(\mathcal E_\eta\). Together with RS16, this localizes both small time and small source separation without any pointwise covariance sign.

For a concrete choice, let \(N>e\),
\[
 t_N=N^2/\log N,\qquad r_N=N/\log N,\qquad
 L_N=\sqrt{8\log\log N}.
\]
These choices have \(r_N,L_N\ge1\) for all sufficiently large \(N\). The bound SD8 is \(O((\log N)^{-\eta/2})\), so SD7 has error
\[
 O(N^{-4})+O((\log N)^{-\eta/4})
 \qquad(N\to\infty,\ N\in\mathcal E_\eta).
 \tag{SD26}
\]
The logarithmic rate is for the localization error. It is not a rate of convergence to a field or to a non-Gaussian law.

## 7. Limit of the selection argument

The scalar bounds used for SD17 cannot supply bounded gaps. For an elementary comparison, start with \(s_0=0\), concatenate blocks of \(L_m\) increments equal to three and \(2L_m\) increments equal to zero, and let \(L_m\to\infty\). At each block endpoint \(s_j=j\); within a block \(s_j\ge j\); every increment lies in \([0,3]\). Each zero-increment stretch is a gap of length \(2L_m\) in the strict records of \(s_j-\eta j\). This is only a deterministic-sequence witness to the scope of the selection lemma, not an Ising covariance or a counterexample to possible stronger Ising estimates.

The new theorem improves the earlier unconstrained record subsequence to a set of positive lower logarithmic density of real scales. It also identifies a retained region of actual marked response: late times, mutually separated source marks, and controlled macroscopic locations. All these features can coexist with a Gaussian static law. A quantitative negative configuration bias on that region remains a separate requirement.

The construction does not determine a static exponent, a fixed normalization constant, uniqueness across scales, a non-Gaussian gap, the full OS package, or Möbius covariance. Its intended use is to constrain a subsequent original-model response argument and to provide a common scale set for separately justified spatial estimates.

## 8. Provenance and verification boundary

- The complete input files were reread at the start of batch 004, with remote snapshot 3a3508a4335e81173eb42b3517cce6b2e4fddad2. No input quantifier is weakened.
- Positive-definite covariance representation and Gaussian Poisson summation supply SD10; all normalization factors are displayed. The use of smoothing, rather than an assumed sharp-box doubling theorem, is essential to this proof.
- Pliss selection is a classical antecedent. The present counting argument retains its finite additive constant and strict-record convention; no printed strict numerical inequality from an external statement is needed.
- The critical shell estimate, positive joint law, chord moment bound, and local polynomial correction are the already-reviewed inputs identified above. This manuscript does not claim a new proof of those inputs or repeat their completed verification.
- All further estimates in this note are analytic. No finite numerical covariance, estimated critical temperature, or fitted exponent is used.
