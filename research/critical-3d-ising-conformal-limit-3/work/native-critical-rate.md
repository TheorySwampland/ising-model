# Critical energy decay and native spectral control

Date: 2026-10-12. Batch baseline: `63a39a23`. The complete [entry](../ENTRY.md) was reread. This note continues the [quantitative homogeneous thermal rate](native-spectral-rate.md) and the new [energy control along the actual cooling path](crossover-energy-response.md). It proves three estimates for the original model while retaining every source normalization and every finite-volume passage. No critical exponent, regular variation, or sign of \(A_c\) is assumed.

First, the actual critical covariance of any two nearest-neighbor bond energies has the strict pointwise improvement

\[
\boxed{
\operatorname{Cov}_c(\sigma_0\sigma_u,\sigma_x\sigma_{x+v})
=o(|x|^{-2}),\qquad |u|_1=|v|_1=1,
}
\tag{R1}
\]

uniformly in the direction of \(x\). The substantial new step is a spatial gradient estimate obtained by applying the inherited matrix moment lemma to whole centered energy stars. The pointwise conclusion then follows from the unconditional \(o(N^4)\) box-energy variance, whose proof belongs to the companion energy note. It is not a presumed MMS inequality for a composite field.

Second, the original homogeneous subcritical axis transform is uniformly controlled by the actual critical one. With the original Stieltjes notation \(S_\beta\), and \(\tau_\beta=2(\cosh m_\beta-1)\), the estimates below prove

\[
S_\beta(\lambda)\le CS_c(\lambda),\qquad
\nu_\beta([0,t])\le CtS_c(t),\qquad
0\le-\tau_\beta'\le C\tau_\beta S_c(\tau_\beta).
\tag{R2}
\]

These hold for small positive \(\lambda,t\), uniformly near criticality; the derivative holds almost everywhere. In particular, for

\[
\Psi(t)=\int_0^t\frac{du}{uS_c(u)},
\]

the actual thermal family satisfies, for a fixed \(\beta_*<\beta_c\) sufficiently close to criticality,

\[
\boxed{
\Psi(\tau_{\beta_1})-\Psi(\tau_{\beta_2})
\le C(\beta_2-\beta_1),\qquad
\beta_*\le\beta_1<\beta_2\le\beta_c,
\quad \tau_{\beta_c}=0.
}
\tag{R3}
\]

This integrates the critical spectral profile through the entire mass interval. It strengthens the available moving-pole control, without identifying that profile or imposing a power law on it.

Third, the normalized-source homogeneous window extends to both classical-amplitude alternatives. Fix a nonzero nonnegative smooth compact source \(f\), and let \(\delta_N\) be its original critical fourth deficit as in (W1) below. Put

\[
\mathcal B_N=\sum_{|x|_\infty\le N}G_c(x)^2,
\qquad
\kappa_N=\sqrt{\delta_N\mathcal B_N/N}.
\tag{R4}
\]

Then \(\kappa_N\to0\) without choosing the sign of \(A_c\), and actual homogeneous cooling preserves the original source variance and complete native record whenever

\[
\boxed{(\beta_c-\beta_N)N^2\kappa_N\longrightarrow0.}
\tag{R5}
\]

With the original normalization \(V_N(f)^{-1/2}\), it preserves every critical subsequential field limit in strong \(\mathcal S'\), including all mixed Schwartz moments. This is transport of existing normalized limits. It does not prove that the normalization is a pure power, that the limit is unique, or that its law is Gaussian or non-Gaussian.

## Homogeneous window with the original critical normalization

Fix \(0\ne f\in C_c^\infty((-1,1)^3)\), \(f\ge0\), and all sufficiently large real \(N\). Set

\[
w_{N,x}=f(x/N),\qquad M_N=\sum_xw_{N,x}\sigma_x,\qquad
V_N=E_cM_N^2,\qquad
\delta_N=\frac{3V_N^2-E_cM_N^4}{2V_N^2},
\qquad \chi_N=\sum_{|x|_\infty\le N}G_c(x).
\tag{W1}
\]

The source coefficients and \(V_N\) will remain unchanged under cooling. For \(\beta_c/2\le\beta\le\beta_c\), write \(\varepsilon=\beta_c-\beta\), \(V_N(\beta)=E_\beta M_N^2\), and let \(Q_{N,\beta}\) be the original complete marked odd-component law with its own actual endpoint normalizer \(V_N(\beta)\).

The quantitative claim is

\[
\boxed{
\max\left\{1-\frac{V_N(\beta)}{V_N},\
\|Q_{N,\beta}-Q_{N,\beta_c}\|_{\rm TV}\right\}
\le C_f\min\left\{1,\sqrt{\varepsilon\chi_N},
(\varepsilon N^2\kappa_N)^{1/3}\right\}.
}
\tag{W2}
\]

There is no \(A_c>0\) hypothesis in (W2). The pointwise Coulomb upper bound, the sliding susceptibility inequality, and the adopted raw fourth-deficit comparison suffice.

### Relative free-box capture without a classical lower amplitude

The exact input is the unconditional [free-box localization theorem, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#4-a-uniform-critical-escape-estimate-without-a-critical-exponent). Its key estimates are

\[
\chi_R\le C(R/N)^2\chi_N\quad(R\ge N),\qquad
G_c(re_1)\le\frac{C\chi_N}{rN^2}\quad(r\ge N),
\tag{W3}
\]

and, for any nonnegative source \(w\) supported in \(\Lambda_N\),

\[
V(w)\ge c\frac{(\sum_xw_x)^2\chi_N}{N^3}.
\tag{W4}
\]

The first inequality in (W3) is the adopted sliding-scale infrared theorem; MMS gives its second inequality. Equation (W4) follows by covariance Cauchy–Schwarz with the spin sum in \(\Lambda_{2N}\). These are inequalities for the actual critical state, not assumptions about a power law.

For \(H=B_{N,L}=\{x:|x|_\infty<\lceil LN\rceil\}\), \(L\ge L_0\), the reflected screen and the native record identity in that theorem give

\[
1-\frac{V_H}{V_N}\le\frac C L,
\qquad
\|Q_{N,c}-Q_{H,c}\|_{\rm TV}\le\frac C L,
\qquad V_H\ge\tfrac12V_N.
\tag{W5}
\]

The radius \(L_0\) is fixed and sufficiently large. Integer rounding of \(N\) and \(LN\) changes only the constants. In particular, (W5) is a *relative* variance capture uniform in the original source, independently of \(A_c\). The weaker absolute Coulomb estimate \(V_N\asymp N^5\) is neither used nor available on the zero-amplitude alternative.

For the fixed diffuse source in (W1), (W4) and the ordinary row-sum upper bound also give

\[
c_fN^3\chi_N\le V_N\le C_fN^3\chi_N.
\tag{W6}
\]

One may alternatively prove the lower bound by a positive plateau of \(f\) and (W3) at two radii differing by a fixed factor. The raw fourth-deficit comparison used in [the preceding thermal note](native-spectral-rate.md#genuine-finite-box) then supplies, in this genuine free box,

\[
0\le2V_H^2\delta_H\le2V_N^2\delta_N,
\qquad \delta_H\le4\delta_N.
\tag{W7}
\]

Its outer-volume passage is fixed \(N,L\) first. This does not assert monotonicity of a normalized deficit under domain change.

### Bubble control and native mass

For every \(R\ge N\), (W3), MMS, and shell counting give

\[
\mathcal B_R\le\mathcal B_N+C R\frac{\chi_N^2}{N^4}.
\tag{W8}
\]

Cauchy–Schwarz gives \(\chi_N^2\le C N^3\mathcal B_N\). Consequently

\[
\boxed{\frac{\mathcal B_R}{R}\le C\frac{\mathcal B_N}{N}
\qquad(R\ge N).}
\tag{W9}
\]

The existing arbitrary-observer [NB2 inequality](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md), already read and credited in the preceding note, applies to \(a=1_H\):

\[
\begin{aligned}
(E_{Q_H}|S|)^2
&\le4\delta_H\sum_{x,y\in H}G_H(x,y)^2\\
&\le C\delta_N(LN)^3\mathcal B_{CLN}
\le C\delta_N L^4N^3\mathcal B_N.
\end{aligned}
\tag{W10}
\]

Here \(S\) is the native marked parity component, and \(G_H\le G_c\). The original finite source variance is retained in NB2, and its potentials cancel exactly. Thus

\[
E_{Q_H}|S|\le CL^2N^2\kappa_N.
\tag{W11}
\]

For comparison, the original augmented occupation upper bound gives a second estimate. The critical source potential obeys

\[
F_H(x)\le E_c[M_N\sigma_x]
\le C_f\chi_N\min\{1,N/(N+|x|)\}.
\tag{W12}
\]

In a fixed multiple of the source cube this follows from its row sum; outside, sum (W3) over the source. By (W6), (W5), and \(Q_H(x\in S)\le F_H(x)^2/V_H\),

\[
E_{Q_H}|S|\le CL\chi_N.
\tag{W13}
\]

Constants are uniform in arbitrarily large \(L\). The exact finite attenuation identity therefore gives

\[
\max\left\{1-\frac{V_H(\beta)}{V_H},\
\|Q_{H,\beta}-Q_{H,c}\|_{\rm TV}\right\}
\le C\varepsilon\min\{L\chi_N,L^2N^2\kappa_N\}.
\tag{W14}
\]

Every internal edge is cooled; the marked record retains its repeated marks and all its occupied edges. The factor \(V_H(\beta)/V_H\) in the exact record likelihood is not discarded.

GKS and (W5) imply

\[
1-\frac{V_N(\beta)}{V_N}
\le C\left[L^{-1}+\varepsilon\min\{L\chi_N,L^2N^2\kappa_N\}\right].
\tag{W15}
\]

If this bound is at most \(1/2\), then \(V_N(\beta)\ge V_N/2\). Apply the homogeneous reflected record localization at \(\beta\), dominate its numerator by \(G_c\), and use (W3)–(W4). Its localization cost is again at most \(C/L\), with the cooled denominator \(V_N(\beta)\). Together with (W14) this bounds the complete-record total variation by the same right side as (W15). Outside this regime its bound by one suffices.

Optimizing separately at \(L\asymp(\varepsilon\chi_N)^{-1/2}\) and \(L\asymp(\varepsilon N^2\kappa_N)^{-1/3}\), and absorbing choices below \(L_0\) into the bound by one, proves (W2). All infinite-law passages occur at each fixed chosen \(N,L,\beta\), as in the inherited homogeneous localization theorem.

### Unconditional vanishing and field transport

The Coulomb upper bound always gives \(\mathcal B_N\le CN\). The adopted full-space amplitude theorem leaves two alternatives. On \(A_c>0\), the critical classical Gaussian moment theorem gives \(\delta_N\to0\). On \(A_c=0\), \(G_c(x)=o(|x|^{-1})\) gives \(\mathcal B_N/N\to0\), while \(0\le\delta_N\le1\). Thus in both alternatives

\[
\kappa_N\longrightarrow0.
\tag{W16}
\]

This proves (R5) and allows a diverging multiple of \(N^{-2}\) in the homogeneous window. On the zero-amplitude branch, the separate \(\varepsilon\chi_N\) term in (W2) can be stronger; the minimum is retained rather than claiming that the defect term always improves it.

Use the unchanged normalization

\[
\Phi_{N,c}(g)=V_N^{-1/2}\sum_xg(x/N)\sigma_x,
\qquad
\Phi_{N,\beta}(g)=V_N^{-1/2}\sum_xg(x/N)\tau_x.
\tag{W17}
\]

For \(|g_j|\le C_jf\), the inherited ordered FK envelope coupling gives

\[
E\sum_j|\Phi_{N,c}(g_j)-\Phi_{N,\beta}(g_j)|^2
\le C_{(g_j),f}\left[1-\frac{V_N(\beta)}{V_N}\right].
\tag{W18}
\]

The coupling is made in finite volume and exhausted at fixed finite sources. It concerns spin laws; it is not inferred from the native-record total variation.

For arbitrary compact tests, use a positive cube of \(f\), partition the test support into finitely many translated smaller cubes, and dominate the corresponding source pieces by integer translates of \(w_N\). Homogeneous translation invariance preserves the variance loss of every such envelope. The finite \(L^2\) triangle inequality in the same FK coupling proves (W18), with a test-dependent constant, for the original compact tests.

The inherited [one-test compactness criterion](../../critical-3d-ising-conformal-limit/work/compactness-route.md#one-test-compactness-criterion) applies with this original variance normalization. Its lattice-translation proof was read in full: partitioning the lattice into integer cubes on which translates of \(f\) have a positive lower bound gives, for every fixed \(p>3\),

\[
\sup_{N,\,\beta_c/2\le\beta\le\beta_c}
E|\Phi_{N,\beta}(g)|^2
\le C_{f,p}\left[\sup_y(1+|y|)^p|g(y)|\right]^2.
\tag{W19}
\]

The same positive envelope and the Ising Wick upper bound control all fixed even moments. The cited strong-\(\mathcal S'\) tightness criterion and Schwartz-tail approximation therefore apply. Along any sequence with the right side of (W2) tending to zero, the critical and cooled fields have identical subsequential strong-\(\mathcal S'\) limits and all corresponding mixed Schwartz moments. Every such critical limit is nonzero since \(E\Phi_{N,c}(f)^2=1\) and fourth moments are uniformly bounded. No Gaussian identification on \(A_c=0\), pure-power normalization, or full-sequence uniqueness is asserted.

## Pointwise native energy covariance

The unconditional box estimate in [crossover energy response, (23)–(25)](crossover-energy-response.md#zero-classical-amplitude-and-the-unconditional-consequence) has a pointwise consequence. The additional ingredient is the inherited matrix-Hankel local-cut argument in [lattice higher-point convergence, (7)–(12)](../../critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md#one-lattice-cut). It is applied here to two complete local energy observables, with their supports kept strictly inside the respective half-spaces. No center-only reflection positivity for an overlapping composite is assumed.

In the original infinite critical free state, define the centered cubic scalar

\[
b_x=\sum_{|u-x|_1=1}\left(\sigma_x\sigma_u-E_c\sigma_x\sigma_u\right),
\qquad K(x)=E_c[b_0b_x].
\tag{E1}
\]

The star contains all six incident bonds. Consequently every coordinate or diagonal lattice reflection sends \(b_x\) exactly to \(b_{\vartheta x}\). Translation invariance and cubic symmetry hold for \(K\). GKS and the bondwise Lebowitz bound give

\[
0\le K(x)\le\frac{C}{(1+|x|_\infty)^2}.
\tag{E2}
\]

The finitely many overlapping-star cases are included by increasing \(C\). Centering is compatible with reflection positivity: each \(b_x\) is a local polynomial minus a constant in the same reflection algebra.

### A padded reflection difference

For every sufficiently large \(n=|x|_\infty\),

\[
\boxed{\left|K(x\pm e_i)-K(x)\right|\le Cn^{-3}
\quad(i=1,2,3).}
\tag{E3}
\]

First consider a primitive allowed normal

\[
v\in\{e_j,\ e_j+e_i,\ e_j-e_i:i\ne j\}
\]

such that \(s=v\cdot x\ge c_0n>0\), with \(c_0\) fixed. Choose an allowed mirror \(v\cdot y=c\) with \(|c-s/2|\le1/2\). Coordinate mirrors allow \(c\in\tfrac12\mathbb Z\); diagonal mirrors allow \(c\in\mathbb Z\). Set

\[
r=\left\lfloor\frac{s}{8|v|_2^2}\right\rfloor,
\qquad A_1=\Theta b_0,\qquad A_2=\tau_{-rv}b_x,
\qquad H_{ab}(k)=E_c[(\Theta A_a)\tau_{kv}A_b].
\tag{E4}
\]

Here \(\Theta\) reflects a polynomial in the chosen mirror, and \(\tau_zb_y=b_{y+z}\). Both stars defining \(A_1,A_2\) lie on the positive side with a normal gap of order \(n\). Their support radius is one, so the fixed support margin is paid once \(n\) is large. The same remains true after every nonnegative translation \(kv\).

Reflection positivity and stationarity make both matrix-Hankel forms \((H(i+j))_{i,j\ge0}\) and \((H(i+j+1))_{i,j\ge0}\) positive. For the second form use the mirror with intercept \(c-|v|_2^2/2\), whose reflection is \(\tau_{-v}\Theta\). This is again an allowed mirror: it exchanges coordinate site and bond planes, or shifts the integer intercept of a diagonal site plane. Coordinate bond positivity and diagonal site positivity are precisely the inherited lattice forms used in the local-cut lemma. The centered stars retain their full support margins for these forms as well.

The bounded matrix-Hankel lemma therefore gives a positive semidefinite matrix measure \(Q\) on \([0,1]\) with

\[
H(k)=\int_{[0,1]}q^k\,Q(dq),\qquad Q([0,1])=H(0).
\tag{E5}
\]

The two reflected center separations in \(H_{11}(0)\) and \(H_{22}(0)\) are respectively

\[
\vartheta0=\frac{2c}{|v|_2^2}v,
\qquad
(x-rv)-\vartheta(x-rv)
=\frac{2(s-r|v|_2^2-c)}{|v|_2^2}v.
\]

Both have norm at least a fixed multiple of \(n\). Equation (E2) thus gives \(H_{aa}(0)\le Cn^{-2}\). Matrix-measure Cauchy–Schwarz and \(\sup_{0\le q\le1}q^r(1-q)\le(r+1)^{-1}\) imply

\[
\begin{aligned}
|K(x+v)-K(x)|
&=|H_{12}(r+1)-H_{12}(r)|\\
&\le\frac{\sqrt{H_{11}(0)H_{22}(0)}}{r+1}
\le Cn^{-3}.
\end{aligned}
\tag{E6}
\]

All matrix measures are constructed at a fixed lattice separation. Equivalently, the reflection forms first hold in appropriate finite symmetric volumes and pass with these fixed local polynomials to the prescribed critical state. No critical plane sum or growing-volume interchange enters (E6).

To obtain every coordinate direction, use cubic symmetry to choose a dominant coordinate \(x_j=n>0\). The normal \(e_j\) has projection \(n\). For \(i\ne j\), choose \(s_i\in\{-1,1\}\) with \(s_ix_i\ge0\), and put \(v_i=e_j+s_ie_i\). Then \(v_i\cdot x=n+|x_i|\ge n\), and

\[
e_i=s_i(v_i-e_j).
\]

A coordinate step is therefore two steps in allowed normals. Every intermediate point differs from \(x\) by a bounded vector, so the corresponding projection gaps remain at least \(n-O(1)\). Negative normal steps follow by applying (E6) at the neighboring base point. This proves (E3), including zero transverse coordinates and ties between dominant coordinates. In particular no extension of spin MMS monotonicity to bond energy is needed.

### From the box variance to a pointwise modulus

Let \(\Lambda_R=\{x:|x|_\infty\le\lfloor R\rfloor\}\), and let

\[
E_R=\beta_c\sum_{e:e\cap\Lambda_R\ne\varnothing}\sigma_e.
\]

Every bond in \(\sum_{x\in\Lambda_R}b_x\) has coefficient one or two before centering. Since every covariance between two bond products is nonnegative, the unconditional energy estimate gives

\[
\operatorname{Var}_c\!\left(\sum_{x\in\Lambda_R}b_x\right)
\le\frac4{\beta_c^2}\operatorname{Var}_c(E_R)=o(R^4).
\tag{E7}
\]

Stationarity expresses the left side as \(\sum_z|\Lambda_R\cap(\Lambda_R-z)|K(z)\). The overlap multiplicity is at least \(cR^3\) whenever \(|z|_\infty\le R\). Positivity therefore proves

\[
\sum_{|z|_\infty\le R}K(z)
\le CR^{-3}\operatorname{Var}_c(E_R)=o(R).
\tag{E8}
\]

For integer \(n\ge1\), define the actual critical averaged modulus

\[
\epsilon_n=\frac1n\sum_{|z|_\infty\le2n}K(z)
\le\frac{C}{n^4}\operatorname{Var}_c(E_{2n})
\longrightarrow0.
\tag{E9}
\]

Fix \(|x|_\infty=n\) and \(n^{-1}\le h\le1/8\). Every lattice point \(y\) with \(|y-x|_\infty\le\lfloor hn\rfloor\) can be joined to \(x\) by at most \(3hn\) coordinate steps staying at distance at least \(7n/8-O(1)\) from the origin. Equation (E3) then bounds \(|K(y)-K(x)|\) by \(Ch/n^2\). There are at least \(c(hn)^3\) points in this small cube, all lying in \(\Lambda_{2n}\). Averaging and using (E9) gives

\[
n^2K(x)\le C\left(\frac{\epsilon_n}{h^3}+h\right).
\tag{E10}
\]

For sufficiently large \(n\), take \(h=\max\{n^{-1},\epsilon_n^{1/4}\}\); its upper restriction eventually holds. The zero or very small \(\epsilon_n\) case is covered by the \(n^{-1}\) choice. Thus

\[
\boxed{
\sup_{|x|_\infty=n}n^2K(x)
\le C\left(\epsilon_n^{1/4}+n^{-1}\right)
\le C\left[
\left(\frac{\operatorname{Var}_c(E_{2n})}{n^4}\right)^{1/4}
+n^{-1}\right]
\longrightarrow0.
}
\tag{E11}
\]

This is uniform in direction. Finally, each chosen nearest-neighbor bond at zero and each chosen nearest-neighbor bond at \(x\) is one of the nonnegative covariance summands defining \(K(x)\). Hence

\[
\boxed{
0\le\operatorname{Cov}_c(\sigma_0\sigma_{e_i},
\sigma_x\sigma_{x+e_j})
\le K(x)=o(|x|^{-2})
}
\tag{E12}
\]

uniformly over directions \(x/|x|\) and the finitely many bond orientations \(\pm e_i,\pm e_j\). The new step is the padded reflection regularity and its quantitative conversion of averaged energy control into a pointwise estimate. The box variance, lattice reflection positivity, matrix-Hankel representation, and Lebowitz bound are inherited inputs. Neither a nonzero energy-field normalization nor the sign of \(A_c\) follows from (E11)–(E12).

### Gradient and local transfer consequence

The reflected center separations in the proof of (E6) have norms between fixed positive multiples of \(n\). Applying the uniform little-o conclusion (E11) to those two diagonal entries improves both to \(o(n^{-2})\). The same matrix-measure inequality and two-normal decomposition therefore give

\[
\boxed{
\sup_{|x|_\infty=n}\max_i
n^3|K(x\pm e_i)-K(x)|\longrightarrow0.
}
\tag{E13}
\]

There is also a local-observable transfer statement. Reflect in \(x_1=0\) and put \(F=b_{2e_1}\), whose entire star is strictly on the positive side. Then

\[
H(n)=E_c[(\Theta F)\tau_{ne_1}F]
=K((n+4)e_1),\qquad n\ge0.
\]

The two allowed Hankel forms give a finite positive measure \(\nu_E\) on \([0,1]\) with \(H(n)=\int q^n\nu_E(dq)\). Push its restriction to \((0,1]\) forward by \(s=-\log q\), and call the resulting measure \(\mu_E\). Retaining the possible atom at \(q=0\), the exact representation is

\[
H(n)=\nu_E\{0\}\mathbf1_{\{n=0\}}
+\int_{[0,\infty)}e^{-ns}\,\mu_E(ds).
\tag{E14}
\]

For \(0<s\le1/2\), set \(n=\lfloor1/s\rfloor\). Since \(e^{-nu}\ge e^{-1}\) on \(0\le u\le s\), (E11) gives

\[
\boxed{\mu_E([0,s])\le eH(\lfloor1/s\rfloor)=o(s^2).}
\tag{E15}
\]

This measure belongs to the separated local-star transfer experiment. It is not a transverse-zero energy Fourier axis measure, and no transverse-plane summation is used.
## Critical axis control of the thermal spectrum

This section was developed from batch baseline `63a39a23`, after rereading the complete [entry](../ENTRY.md). All transforms and thermal poles below belong to the original homogeneous nearest-neighbor model. The [canonical critical Fourier and Stieltjes construction](native-momentum-response.md#critical-axis-measure) and the [native moving-pole inequality](native-spectral-scaling.md#lipschitz-mass-and-pole-weight-response) are inherited. The new deduction is a uniform comparison with the critical axis transform, followed by a differential and integrated constraint at the moving pole's own mass scale.

Write

\[
S_c(\lambda)=a_c+\int_{[0,\infty)}\frac{\nu_c(dt)}{\lambda+t},
\qquad
b_c(\lambda)=\lambda S_c(\lambda),
\qquad
L_c=\lim_{\lambda\downarrow0}b_c(\lambda)=4\pi A_c.
\tag{S1}
\]

The function \(b_c\) is nondecreasing. For \(\beta<\beta_c\), retain the actual subcritical quantities

\[
S_\beta(\lambda)=a_\beta+
\int_{[\tau_\beta,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
\quad
\tau_\beta=2(\cosh m_\beta-1),
\quad
Z_\beta=\nu_\beta\{\tau_\beta\}>0.
\tag{S2}
\]

There are constants \(C<\infty\) and \(\lambda_0>0\), depending only on the fixed model, such that

\[
\boxed{
S_\beta(\lambda)\le C S_c(\lambda),
\qquad
\nu_\beta([0,\lambda])\le C b_c(\lambda)
}
\tag{S3}
\]

for every \(\beta_c/2\le\beta<\beta_c\) and \(0<\lambda\le\lambda_0\). Thus the actual low spectral mass is bounded uniformly over this temperature interval by a specified critical modulus. On \(A_c=0\), that modulus tends to zero.

### Positive window proof

For real \(N\ge N_0\), set

\[
r_N=e^{-1/N},\qquad
P_N(k)=\frac{1-r_N^2}{1-2r_N\cos k+r_N^2},
\qquad
K_N(k)=\prod_{j=1}^3P_N(k_j),
\qquad
\lambda_N=2(1-\cos(1/N)).
\tag{S4}
\]

Each one-dimensional Poisson kernel has normalized integral one, \(P_N\le CN\), and \(P_N(k)\ge cN\) for \(|k|\le1/(3N)\). Consequently the normalized \(K_N\)-mass of

\[
Q_N=\{k:|k_j|\le1/(3N),\ 1\le j\le3\}
\]

is at least a constant \(a_0>0\), independent of \(N\). Define the actual Abel window

\[
H_\beta(N)=\sum_xr_N^{|x|_1}G_\beta(x)
=(2\pi)^{-3}\int_{[-\pi,\pi]^3}K_N(k)g_\beta(k)\,dk.
\tag{S5}
\]

The spatial sum is absolutely convergent, including at criticality. The Fourier identity follows from the absolutely convergent Poisson series and the actual \(L^1\) Fourier densities. In particular the critical density is the canonical representative already constructed in [native momentum response](native-momentum-response.md#canonical-critical-fourier-value). GKS gives

\[
H_\beta(N)\le H_c(N).
\tag{S6}
\]

The inherited small-momentum axis sandwich, with a uniform constant on \(\beta\ge\beta_c/2\), gives

\[
g_\beta(k)\ge g_\beta(\|k\|_1,0,0)-C_0
\ge S_\beta(\lambda_N)-C_0
\qquad(k\in Q_N).
\tag{S7}
\]

Only axis arguments at most \(1/N\) occur, so this use stays inside the stated physical momentum region. Integrate (S7) over \(Q_N\), retain nonnegativity of \(g_\beta\) outside, and bound the constant's contribution by its full probability mass. This proves

\[
H_\beta(N)\ge a_0S_\beta(\lambda_N)-C_0.
\tag{S8}
\]

This arrangement remains valid when the pointwise lower bound in (S7) is negative.

For the upper bound on \(H_c\), put \(q=\|k\|_\infty\). On \(q\le1/N\), the upper axis comparison and monotonicity of \(\lambda S_c(\lambda)\) imply

\[
g_c(k)\le S_c(2(1-\cos q))
\le \frac{C S_c(\lambda_N)}{N^2q^2}.
\tag{S9}
\]

The point \(q=0\) has no effect on the integral. Since \(K_N\le CN^3\) and

\[
\int_{\|k\|_\infty\le1/N}\frac{dk}{\|k\|_\infty^2}
\le C/N,
\]

this region contributes at most \(C S_c(\lambda_N)\) to (S5). On \(1/N\le q\le1/3\), the same upper axis comparison and monotonicity of \(S_c\) give \(g_c(k)\le S_c(\lambda_N)\). The small-momentum requirement is satisfied because \(\|k\|_1\le1\). On \(q>1/3\), the infrared bound gives \(g_c(k)\le C\). The inherited finite-energy lower bound gives \(S_c(\lambda_N)\ge c_*>0\), so that last constant is also at most \(C S_c(\lambda_N)\). Since \(K_N\) has total normalized mass one,

\[
H_c(N)\le C S_c(\lambda_N).
\tag{S10}
\]

Equations (S6), (S8), and (S10), absorbing \(C_0\) with the same positive lower bound, yield \(S_\beta(\lambda_N)\le C S_c(\lambda_N)\). The parameter \(N\) is real, and \(N\mapsto\lambda_N\) parametrizes all of \((0,\lambda_0]\) for a suitable fixed \(N_0\). This proves the first assertion in (S3), without a Fourier monotonicity assertion in temperature. Positivity of the actual Stieltjes measure gives

\[
\nu_\beta([0,\lambda])
\le2\lambda\int_{[0,\lambda]}\frac{\nu_\beta(dt)}{t+\lambda}
\le2\lambda S_\beta(\lambda),
\tag{S11}
\]

which proves its second assertion.

### An integral constraint on the moving mass

Choose \(\beta_*\in[\beta_c/2,\beta_c)\) sufficiently close to criticality that \(\tau_\beta\le\lambda_0\) for \(\beta\ge\beta_*\). The established mass continuity and critical limit permit this choice. Taking \(\lambda=\tau_\beta\) in (S3) gives

\[
\boxed{
Z_\beta\le C\tau_\beta S_c(\tau_\beta).
}
\tag{S12}
\]

The [native pole theorem, equations (3) and (18)](native-spectral-scaling.md), proves that \(\tau\) is Lipschitz up to criticality and

\[
0\le-\tau_\beta'\le(6+\tau_\beta)Z_\beta
\quad\text{for almost every }\beta<\beta_c.
\]

Combining this with (S12) proves the new critical-spectrum differential bound

\[
\boxed{
0\le-\tau_\beta'\le C b_c(\tau_\beta)
=C\tau_\beta S_c(\tau_\beta)
\quad\text{a.e. on }[\beta_*,\beta_c).
}
\tag{S13}
\]

For \(\beta_*\le\beta_1<\beta_2<\beta_c\), the chain rule on the compact positive interval between their masses gives

\[
\int_{\tau_{\beta_2}}^{\tau_{\beta_1}}
\frac{du}{uS_c(u)}
\le C(\beta_2-\beta_1).
\tag{S14}
\]

The formula also covers equal masses. Now let \(\beta_2\uparrow\beta_c\). The lower endpoint decreases to zero and the integrand is positive. Monotone convergence proves, in particular, the integrability needed to define

\[
\Psi_c(t)=\int_0^t\frac{du}{uS_c(u)}
\qquad(0\le t\le\tau_{\beta_*}).
\tag{S15}
\]

Thus no independent lower-growth assumption is needed to justify this improper integral. The native differential inequality and the positive subcritical mass already pay it. Equations (S14)–(S15) give

\[
\boxed{
0\le\Psi_c(\tau_{\beta_1})-\Psi_c(\tau_{\beta_2})
\le C(\beta_2-\beta_1),
\qquad
\Psi_c(\tau_\beta)\le C(\beta_c-\beta),
}
\tag{S16}
\]

where the first inequality permits \(\beta_2=\beta_c\), with \(\tau_{\beta_c}=0\). Since \(\Psi_c\) is strictly increasing, this is also the quantitative mass bound \(\tau_\beta\le\Psi_c^{-1}(C(\beta_c-\beta))\) whenever the inverse argument is in the displayed range. It constrains the original mass, rather than a mass defined from the critical transform.

### Distinction from the preceding cutoff bound

The complete peer [thermal mass input](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/thermal-mass-input.md) was read. Its TMI15, combined with (S3), already gives

\[
\frac{\tau_\beta}{\lambda+\tau_\beta}
\le C(\beta_c-\beta)S_c(\lambda).
\tag{S17}
\]

For any \(0<t\le\lambda_0\), the two Stieltjes monotonicities show exactly how much can be gained by optimizing this family over its cutoff:

\[
\frac1{2S_c(t)}
\le\sup_{0<\lambda\le\lambda_0}
\frac{t}{(\lambda+t)S_c(\lambda)}
\le\frac1{S_c(t)}.
\tag{S18}
\]

The lower bound uses \(\lambda=t\). For \(\lambda\le t\), use \(S_c(\lambda)\ge S_c(t)\); for \(\lambda\ge t\), use \(\lambda S_c(\lambda)\ge tS_c(t)\). Thus optimizing (S17) gives a bound through \(1/S_c(t)\), within constants. By contrast,

\[
\Psi_c(t)\ge\frac1{S_c(t)},
\tag{S19}
\]

because \(uS_c(u)\le tS_c(t)\) for \(0<u\le t\). The new integral retains the slower changes of the critical transform below its endpoint scale.

More explicitly, let \(F_c=1/S_c\) and \(\vartheta_c(u)=uF_c'(u)/F_c(u)>0\). Then

\[
\Psi_c(t)=\int_0^t\frac{dF_c(u)}{\vartheta_c(u)}.
\tag{S20}
\]

The inherited bound \(0<\vartheta_c\le1\) proves (S19), but the established derivative control of \(\vartheta_c\) supplies no uniform positive lower bound. No new claim is made for the explicit bare-scale consequence already contained in TMI5.

### Why the scalar integral need not collapse

The following example concerns the scalar Stieltjes class only; it is not claimed to be an Ising spectrum. It shows that the available Stieltjes, infrared, zero-residue, and absolute lower-growth constraints do not by themselves imply \(\Psi(t)\le C/S(t)\).

Set

\[
t_n=e^{-n!},\qquad
S(\lambda)=\lambda^{-3/4}
+\sum_{n\ge3}\frac{t_n^{1/8}}{\lambda+t_n}.
\tag{S21}
\]

The first term is Stieltjes, as follows from

\[
\lambda^{-3/4}
=\frac{\sin(3\pi/4)}\pi
\int_0^\infty\frac{t^{-3/4}}{\lambda+t}\,dt.
\]

The atom weights have finite sum, so the full measure has finite reference-weighted mass. On \(0<\lambda\le1\),

\[
S(\lambda)\ge\lambda^{-3/4},\qquad
\lambda S(\lambda)\le1+\sum_{n\ge3}t_n^{1/8}<\infty,
\qquad
\lambda S(\lambda)\longrightarrow0.
\tag{S22}
\]

The last assertion follows termwise for the summable atoms and directly for the first term. The corresponding \(\Psi(t)=\int_0^tdu/[uS(u)]\) is finite because its integrand is at most \(u^{-1/4}\).

Put \(M_n=t_n^{-7/8}\). Uniformly on \(t_n^{7/6}\le u\le t_n\), the background and the \(n\)-th atom are each at most \(M_n\). The older atoms are bounded by

\[
\sum_{j<n}M_j\le nM_{n-1}=o(M_n).
\]

The later weights have total at most \(2t_{n+1}^{1/8}\) for sufficiently large \(n\), and therefore their contribution, divided by \(M_n\), is at most

\[
\frac{2t_{n+1}^{1/8}}{t_n^{7/6}M_n}
=2t_n^{(3n-4)/24}\longrightarrow0.
\]

Consequently \(S(u)\le4M_n\) on that interval for large \(n\), while \(S(t_n)\ge M_n/2\). It follows that

\[
\boxed{
\Psi(t_n)S(t_n)
\ge\frac18\log\frac{t_n}{t_n^{7/6}}
=\frac{n!}{48}\longrightarrow\infty.
}
\tag{S23}
\]

This example even has \(S(N^{-2})\ge N^{3/2}\), so imposing an absolute lower bound of that strength would not remove the distinction. It does not rule out an additional native Ising estimate that controls the integral by its endpoint.

The proved native additions are (S3), (S12)–(S16), and their distinction from the preceding optimized cutoff argument. They do not determine \(A_c\), establish regular variation of \(S_c\), identify a pure anomalous power or amplitude, or complete the original scaling-limit target.

## Provenance and remaining estimate

The actual energy variance is supplied by [the companion cooling-energy theorem](crossover-energy-response.md#zero-classical-amplitude-and-the-unconditional-consequence). This note does not use its pointwise energy conclusion to prove that input. The new reflection step uses the fully read matrix-Hankel and local-cut parts of the inherited lattice higher-point theorem, with a fresh verification that centered six-bond stars and both allowed shifted mirrors meet its finite-support hypotheses. The pointwise energy theorem, its gradient refinement, and its local transfer consequence are therefore deductions for the original critical state. They are not field-limit assumptions.

The homogeneous source comparison uses the earlier arbitrary-observer NB2 inequality and unconditional relative free-box capture, whose pertinent proofs were read. Its improvement is the one-scale bubble factor and transport under the actual variance normalization without choosing \(A_c\). The spectral comparison uses the actual Fourier-axis sandwich, critical Stieltjes construction, and native pole-response theorem. Its new content is the temperature-uniform axis bound and the integral clock at the moving mass; the preceding optimized cutoff inequality is credited separately.

The energy and spectral investigators developed the two corresponding derivations in parallel. No independent review or mathematical numerical test was organized. The working Markdown skill remains in use. All changes in this batch are confined to the present research unit; predecessor notes are read-only sources.

The three estimates constrain different parts of the original problem. Bond-energy correlations decay strictly faster than the inverse-square amplitude in the little-o sense, but no positive improvement in their exponent is proved. Every source-normalized subsequential field survives an explicit homogeneous cooling window, but this does not make the normalization a power or the subsequential law unique. The integral mass constraint retains critical spectral variation across scales, but its native critical profile has not been determined. In particular, none of these conclusions settles the sign of \(A_c\), a positive fourth-defect limit, or special-conformal covariance.
