# Weighted propagation and real exponential line response

Research date: 2026-10-08. This note controls outward finite-volume row perturbations by a weighted positive propagator. The resulting concentration scale tends to zero for diffuse square-summable insertions. Together with a scalar version of the comparison and the existing signed third-response theorem, it gives quantitative Gaussian Laplace asymptotics at arbitrary signed critical backgrounds, without requiring the tested direction to stay inside the admissible coupling interval. For admissible changes, every finite-order likelihood moment and both orientations of Rényi divergence have Gaussian limits.

All outward Gibbs measures used in the proof are finite-volume auxiliary measures. Infinite-volume statements concern centered scores in the original canonical state or the already constructed density between two admissible states. They do not assert existence or uniqueness of an infinite enhanced-line state.

## Weighted kernel

Keep the row, endpoint labels, and constants from [signed third response](signed-spatial-third-response.md):

\[
e_i=\{x_i^0,x_i^1\},\qquad x_i^\alpha=(\alpha,0,i),
\quad E_i=\sigma_{x_i^0}\sigma_{x_i^1},
\quad h(n)=(1+|n|)^{-1},
\quad q^2=\sum_nh(n)^2,
\quad B=\max\{1,2K_{\rm IR}\}.
\tag{1}
\]

Let the baseline couplings satisfy \(|\kappa_e|\le\beta_c\), with arbitrary signs and inhomogeneity. For a real \(d\in\ell^2(\mathbb Z)\), set \(a_i=|d_i|\), \(R=\|d\|_2\), and \(\varepsilon=\|d\|_\infty\). On the doubled endpoint space define

\[
P(d)_{i\alpha,j\gamma}
=\sqrt{a_i a_j}\,G_c(x_i^\alpha,x_j^\gamma),
\qquad
H(d)=\|P(d)\|_{\rm HS},
\qquad r(d)=\|P(d)\|_{\rm op}.
\tag{2}
\]

Here \(G_c\) is the homogeneous critical free-state two-point function. The kernel is positive semidefinite, since every finite submatrix is a diagonal conjugate of a spin correlation matrix. Its entries are nonnegative and bounded by \(B\sqrt{a_i a_j}h(i-j)\). Young's convolution inequality gives

\[
H(d)^2\le4B^2\sum_{i,j}a_i a_jh(i-j)^2
\le4B^2q^2R^2.
\tag{3}
\]

Consequently (2) defines a Hilbert–Schmidt operator even when \(d\notin\ell^1\). The factor four counts the endpoint pairs.

For any integer \(L\ge1\), split the kernel into \(|i-j|\le L\) and its complement. Schur's bound on the first part and the Hilbert–Schmidt bound on the second give

\[
r(d)\le
2B\varepsilon[1+2\log(L+1)]
+\frac{2\sqrt2\,BR}{\sqrt{L+1}}.
\tag{4}
\]

The tail estimate uses
\(\sum_{|n|>L}h(n)^2\le2/(L+1)\).
For \(d\ne0\), take \(L=\lceil(R/\varepsilon)^2\rceil\). Since \(R/\varepsilon\ge1\),

\[
\boxed{
r(d)\le12B\varepsilon[1+\log(R/\varepsilon)].
}
\tag{5}
\]

For a bounded-\(\ell^2\) sequence with \(\varepsilon\to0\), the right side tends to zero. The kernel norm is controlled by the spatial distribution of the weights, rather than just their total square norm.

## Finite positive comparison

Start in a finite free box and initially take \(d\) of finite support inside its row. Form a positive reference with couplings \(\beta_c+s a_i\) on row bonds and \(\beta_c\) elsewhere, for \(s\ge0\). Write \(G_s\) for its two-point function, \(D=\operatorname{diag}(a_i,a_i)\), and

\[
P_s=D^{1/2}G_sD^{1/2}.
\]

Let \(S\) be the permutation matrix interchanging the two endpoints of every row bond. The positive coefficient-one covariance comparison gives the entrywise differential inequality

\[
0\le P_s'\le P_sSP_s.
\tag{6}
\]

This follows by differentiating each spin two-point function: the contribution of bond \(i\) is bounded by the sum of its two crossed propagator products, with coefficient \(a_i\). Coincident endpoints are allowed.

Set \(P_0=D^{1/2}G_0D^{1/2}\), and use its actual finite-matrix norms \(H_0,r_0\). For \(sr_0<1\),

\[
Q_s=P_0(I-sSP_0)^{-1}
=\sum_{n\ge0}s^nP_0(SP_0)^n
\tag{7}
\]

has nonnegative entries and solves \(Q_s'=Q_sSQ_s\), \(Q_0=P_0\). Finite-dimensional comparison for this cooperative equation yields

\[
P_s\le Q_s\quad\hbox{entrywise},
\qquad
\|P_s\|_{\rm HS}
\le\|Q_s\|_{\rm HS}
\le\frac{H_0}{1-sr_0}.
\tag{8}
\]

For clarity, the comparison can be proved directly. On every compact interval with \(sr_0<1\), both matrices are bounded. The positive part of their entrywise difference satisfies an integral inequality with a bounded nonnegative linear coefficient, since
\(ASA-BSB=(A-B)SA+BS(A-B)\).
Replacing the differences on the right by their positive parts and applying finite-dimensional Grönwall gives zero positive part. The final norm bound in (8) follows from the Neumann series and \(\|SP_0\|_{\rm op}=r_0\). No Loewner ordering is inferred from (6).

The initial finite propagator is entrywise bounded by the compression of \(G_c\), so \(H_0\le H(d)\) and \(r_0\le r(d)\). The operator-norm comparison follows by taking the absolute value of a test vector in the Rayleigh quotient for a symmetric nonnegative kernel; it is not an entrywise-to-Loewner implication.

For any real \(\lambda\), the signed field \(\kappa+\lambda d\) is dominated in absolute value by the positive reference at \(s=|\lambda|\). Hence the signed energy comparison gives

\[
\begin{aligned}
\operatorname{Var}_{\kappa+\lambda d}\!\left(\sum_i d_iE_i\right)
&\le\sum_{i,j}a_i a_j
\bigl[G_s(x_i^0,x_j^0)G_s(x_i^1,x_j^1)
+G_s(x_i^0,x_j^1)G_s(x_i^1,x_j^0)\bigr]\\
&=\frac12\operatorname{Tr}(P_sSP_sS)
\le\frac12\|P_s\|_{\rm HS}^2
\le\frac{H(d)^2}{2(1-|\lambda|r(d))^2}.
\end{aligned}
\tag{9}
\]

The trace identity includes repeated bonds. Its upper bound is Hilbert–Schmidt Cauchy–Schwarz, using that \(S\) is an orthogonal involution.

## Concentration and infinite score

For the centered finite score \(X_d=\sum_i d_i(E_i-\mu_\kappa E_i)\), integration of (9) twice gives

\[
\boxed{
\log\mu_\kappa(e^{\lambda X_d})
\le\frac{H(d)^2}{2r(d)^2}
\bigl[-\log(1-|\lambda|r(d))-|\lambda|r(d)\bigr]
\le\frac{H(d)^2\lambda^2}{4(1-|\lambda|r(d))},
\quad |\lambda|r(d)<1.
}
\tag{10}
\]

The zero vector is interpreted separately, with both sides zero. The first expression has its continuous limit if a vanishing norm is used. The elementary inequality for the second bound follows by expanding \(-\log(1-x)-x\) in powers of \(x\in[0,1)\).

In particular Chernoff's argument gives

\[
\boxed{
\mu_\kappa\bigl(|X_d|> H(d)\sqrt t+r(d)t\bigr)
\le2e^{-t},\qquad t>0.
}
\tag{11}
\]

Indeed (10) has the bound \(V\lambda^2/[2(1-c|\lambda|)]\) with \(V=H(d)^2/2\) and \(c=r(d)\); substituting \(\lambda=\sqrt{2t/V}/(1+c\sqrt{2t/V})\) proves each one-sided estimate.

These estimates hold in the canonical infinite-volume state. First fix finite \(d\) and pass finite free boxes through local convergence, with (2)–(3) supplying the common bounds. For infinite \(d\in\ell^2\), the established covariance bound constructs the centered score as the \(L^2\) limit of finite truncations. An almost-sure subsequence and Fatou pass (10). The kernel of each truncation is a compression of \(P(d)\), so its norms are no larger. The resulting moment bound implies (11) by the same Chernoff argument.

In fact every fixed square-summable score has all real exponential moments, even outside the uniform interval in (10):

\[
\mu_\kappa(e^{\Lambda|X_d|})<\infty
\quad\hbox{for every finite }\Lambda>0.
\tag{12}
\]

To see this, split \(d\) into a finite head and a tail whose \(\ell^2\) norm is arbitrarily small. The centered head is bounded by twice its \(\ell^1\) norm. For the tail, (3) implies \(r\le H\to0\), so (10) applies at both \(\lambda=\Lambda\) and \(-\Lambda\). The \(L^2\) score is the sum of these two parts. Equation (12) also makes \(z\mapsto\mu_\kappa(e^{zX_d})\) entire, by dominated differentiation on each compact complex set. It does not say this entire function is zero-free.

## Quantitative Gaussian expansion

The companion [weighted analytic derivation](../msg/weighted-row-analytic-response.md) supplies a scalar refinement adapted to third derivatives. Define

\[
a(d)=\sup_i\sum_j |d_j|h(i-j).
\tag{13}
\]

It is finite by Cauchy–Schwarz. Splitting at \(L\) gives

\[
a(d)\le\varepsilon[1+2\log(L+1)]
+\frac{\sqrt2 R}{\sqrt{L+1}}
\le6\varepsilon[1+\log(R/\varepsilon)]
\quad(d\ne0),
\tag{14}
\]

where the final bound uses the same cutoff as (5). In particular \(a(d)\to0\) for diffuse bounded-square-mass arrays.

Weighted Schur with endpoint weights \(\sqrt{a_i}\), first on finite truncations and then by exhaustion, also gives

\[
r(d)\le2B a(d).
\tag{14a}
\]

Indices with zero weight contribute zero rows and columns and may be discarded. In particular the entire interval in (17) satisfies \(|\lambda|r(d)\le1/4\), leaving room for a doubled exponential parameter in (10).

Here is the finite-volume mechanism. The elementary identity
\(h(i-l)h(j-l)\le h(i-j)[h(i-l)+h(j-l)]\)
makes the maximal row-propagator ratio satisfy \(M'\le4a(d)M^2\), with \(M(0)\le B\). Thus the positive reference at parameter \(s\) has

\[
G_s(x_i^\alpha,x_j^\gamma)
\le\frac{B}{1-4Ba(d)s}\,h(i-j).
\tag{15}
\]

The signed third-response proof only requires such an initial positive-reference row bound. Starting its finite outward comparison at a reference bounded by \(2B h\), and applying its zero-free disk and spatial summation argument with \(B\) replaced by \(2B\), gives the same absolute double-sum constant \(C_{\rm sum}(2B)\). This applies to every auxiliary signed field \(\kappa+\lambda d\) with \(4Ba(d)|\lambda|\le1/2\). It uses no critical uniqueness for these outward laws.

Symmetry of the third cumulant and \(|d_jd_k|\le(d_j^2+d_k^2)/2\) imply

\[
\left|\frac{d^3}{d\lambda^3}
\log\mu_\kappa(e^{\lambda X_d})\right|
\le C_{\rm sum}(2B)\,\varepsilon R^2.
\tag{16}
\]

More explicitly, bound one of the three weights by \(\varepsilon\), then apply the displayed arithmetic mean inequality to the other two, and use the absolute double-sum bound with each of their indices as anchor.

Let \(V_\kappa(d)=\mu_\kappa(X_d^2)\). Integrating (16) yields

\[
\boxed{
\left|\log\mu_\kappa(e^{\lambda X_d})
-\frac{\lambda^2}{2}V_\kappa(d)\right|
\le\frac{C_{\rm sum}(2B)}6
|\lambda|^3\varepsilon R^2,
\qquad 4Ba(d)|\lambda|\le\frac12.
}
\tag{17}
\]

For the passage to infinite scores, truncate \(d\) and use the existing \(L^2\) score convergence. Equation (14a) and (10), at twice the desired exponential parameter, supply uniform integrability even at the endpoints of (17). The variance converges by the bounded row covariance operator. The finite inequalities therefore pass to (17). Thus (17) is a statement about the original canonical score and does not require an admissible alternative profile.

Suppose now that the signed baselines \(\kappa_N\) are arbitrary, and

\[
\sup_N\|d_N\|_2<\infty,
\qquad \|d_N\|_\infty\to0,
\qquad V_{\kappa_N}(d_N)\to v\ge0.
\tag{18}
\]

Then \(X_{d_N}\) tends to \(\mathcal N(0,v)\), and its moment generating functions converge to \(e^{vz^2/2}\) locally uniformly on the entire complex plane. For real compact intervals this follows from (17). To pass to complex parameters, use weak convergence and the uniform bound on \(\mu e^{\Lambda|X_{d_N}|}\) for every fixed \(\Lambda\), supplied either by (10) and (5) or by (17) and (14). These bounds give uniform integrability and local equicontinuity of the exponential functions and all their derivatives. Consequently the convergence includes every polynomial moment and every exponentially weighted polynomial moment. No stationarity or inward direction condition is imposed in (18).

## Likelihood and Rényi limit

If both \(\kappa\) and \(\kappa+d\) are admissible, the [infinite insertion theorem](line-response-continuity.md#centered-infinite-insertion) identifies the actual likelihood

\[
L_d=\frac{d\mu_{\kappa+d}}{d\mu_\kappa}
=e^{X_d-\Psi_\kappa(d)},
\qquad \Psi_\kappa(d)=\log\mu_\kappa(e^{X_d}).
\tag{19}
\]

Equation (12) proves \(\mu_\kappa(L_d^u)<\infty\) for every real \(u\), for each fixed admissible \(\ell^2\) change. In particular both orientations of every finite positive-order Rényi divergence are finite. This conclusion concerns the full canonical laws and retains the square-summability requirement.

For arrays satisfying (18) with admissible alternatives, uniformly for real \(u\) in compact sets,

\[
\boxed{
\log\mu_{\kappa_N}(L_{d_N}^{u})
\longrightarrow\frac{u(u-1)}2v,
\qquad
\log\mu_{\kappa_N+d_N}(L_{d_N}^{u})
\longrightarrow\frac{u(u+1)}2v.
}
\tag{20}
\]

The first formula subtracts \(u\Psi\) from the score logarithmic moment. The second is the first with exponent \(u+1\), by change of measure. Real negative powers are included. The bounds are quantitative: replace \(v\) by \(V_{\kappa_N}(d_N)\) and the error on \(|u|\le U\) is at most
\(C_{\rm sum}(2B)(U^3+U)\varepsilon_N R_N^2/6\)
once all required parameters fall in (17); use \(U+1\) for the alternative-law expression.

With the convention
\(D_\alpha(P\Vert Q)=(\alpha-1)^{-1}\log\int(dP/dQ)^\alpha\,dQ\),
for \(\alpha>0\), \(\alpha\ne1\),

\[
\boxed{
D_\alpha(\mu_{\kappa_N+d_N}\Vert\mu_{\kappa_N})
\longrightarrow\frac{\alpha v}{2},
\qquad
D_\alpha(\mu_{\kappa_N}\Vert\mu_{\kappa_N+d_N})
\longrightarrow\frac{\alpha v}{2}.
}
\tag{21}
\]

The reverse expression uses \(\mu_{\kappa_N}(L_{d_N}^{1-\alpha})\). At \(\alpha=1\), both Kullback–Leibler limits equal \(v/2\), consistently with the earlier exact identities. Convergence is locally uniform in \(\alpha\in(0,\infty)\), including across one, because locally uniform exponential moment convergence also passes its first derivative and removes the apparent quotient singularity. For example both chi-squared divergences tend to \(e^v-1\).

## Moderate deviation

Under (18), assume \(v>0\), and let \(b_N\to\infty\) satisfy

\[
b_N a(d_N)\longrightarrow0.
\tag{22}
\]

Then \(X_{d_N}/b_N\) satisfies the large-deviation lower bound on open sets and upper bound on closed sets, with speed \(b_N^2\) and rate

\[
\boxed{I(x)=\frac{x^2}{2v}.}
\tag{23}
\]

In particular (14) supplies the sufficient condition
\(b_N\varepsilon_N[1+\log(R_N/\varepsilon_N)]\to0\).
For a normalized \(N\)-bond block \(d_{N,i}=N^{-1/2}\mathbf1_{\{1,\ldots,N\}}(i)\), this permits \(b_N=o(\sqrt N/\log N)\), whenever its baseline variance tends to a positive limit.

Here is the elementary argument. Equation (17) gives
\(b_N^{-2}\log\mu_{\kappa_N}(e^{tb_NX_{d_N}})\to vt^2/2\)
for every fixed real \(t\), since \(\varepsilon_N\le a(d_N)\). Chernoff bounds give exponential tightness and the closed-set upper bound by compact coverings. For the lower bound at \(x\), tilt by \(e^{(x/v)b_NX_{d_N}}\) and normalize. The derivative versions of (17), obtained by integrating (16), are

\[
\left|\psi_d'(\lambda)-\lambda V_\kappa(d)\right|
\le\frac{C_{\rm sum}(2B)}2\lambda^2\varepsilon R^2,
\qquad
\left|\psi_d''(\lambda)-V_\kappa(d)\right|
\le C_{\rm sum}(2B)|\lambda|\varepsilon R^2.
\tag{24}
\]

They pass to infinite scores by the same exponential margin used for (17). Under the chosen tilt, the mean of \(X_{d_N}/b_N\) tends to \(x\), while its variance tends to zero. Its probability of every fixed interval about \(x\) therefore tends to one. Undoing the tilt on that interval and shrinking the interval proves the cost \(x^2/(2v)\). The [source derivation](../msg/weighted-row-analytic-response.md#moderate-deviation) records the full bounds. This tilt remains a score reweighting and does not require an infinite enhanced-line Gibbs construction.

## Scope and review

The weighted reference and scalar bootstrap concern a one-dimensional row of energy insertions. They do not supply an extensive three-dimensional cumulant sum, a positive critical four-spin amplitude, a continuum displacement operator, or positive entire-line Perron overlap. Infinite outward Gibbs measures are not constructed. The score limit is Gaussian while the bulk spin-field question remains open.

The weighted resolvent, norm bounds, concentration estimate, and likelihood consequences were derived by the research lead. The separate [analytic source note](../msg/weighted-row-analytic-response.md) supplies the inherited third-response estimate, quantitative Laplace expansion, and moderate-deviation argument; the research lead reconstructed that complete derivation and read its [independent source review](../msg/weighted-row-analytic-response-review.md). The independent [full canonical review](../msg/weighted-line-response-review.md) passes equations (1)–(24), including (14a), with a separate probability audit. Its correction of the degenerate concentration event has been incorporated. No numerical test or previously passed proof was rerun.
