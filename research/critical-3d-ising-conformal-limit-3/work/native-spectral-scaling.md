# Native pole weight and thermal mass scaling

Date: 2026-10-12. Batch baseline: `10ca00b7`. The [entry](../ENTRY.md) was reread in full. This note uses the actual subcritical nearest-neighbor Ising correlations, the canonical critical axis measure from [native momentum response](native-momentum-response.md), and the fixed-subcritical one-particle pole theorem. Its new input beyond the Stieltjes class is the entrywise Ising thermal inequality evaluated at imaginary momentum. No differentiability in temperature of the pole location or residue is assumed.

Let

\[
m_\beta=-\lim_{n\to\infty}\frac1n\log G_\beta(ne_1),
\qquad
\tau_\beta=2(\cosh m_\beta-1),
\qquad \beta<\beta_c.
\tag{1}
\]

Write the actual axis Stieltjes representation as

\[
S_\beta(\lambda)=a_\beta+
\int_{[\tau_\beta,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
\qquad
Z_\beta:=\nu_\beta\{\tau_\beta\}>0.
\tag{2}
\]

The support and atom assertions in (2) are supplied below. The squared lattice mass \(\tau_\beta\) is locally Lipschitz in \(\beta\), and its almost-everywhere derivative satisfies

\[
\boxed{0\le-\tau_\beta'\le(6+\tau_\beta)Z_\beta.}
\tag{3}
\]

Consequently the canonical critical residue \(L_c=4\pi A_c\) controls the thermal mass amplitude:

\[
\boxed{
\limsup_{\beta\uparrow\beta_c}
\frac{m_\beta^2}{\beta_c-\beta}
\le6L_c=24\pi A_c.
}
\tag{4}
\]

In particular, the zero-amplitude branch has

\[
A_c=0\quad\Longrightarrow\quad
m_\beta^2=o(\beta_c-\beta).
\tag{5}
\]

Combining (5) with the companion [homogeneous thermal-window theorem](homogeneous-thermal-window.md) proves the unconditional conclusion

\[
\boxed{
m_\beta^2=o(\beta_c-\beta),
\qquad
\xi_{\exp}(\beta)\sqrt{\beta_c-\beta}\longrightarrow\infty,
\quad \xi_{\exp}(\beta):=m_\beta^{-1}.
}
\tag{6}
\]

This is a strict amplitude improvement over the square-root thermal scale. It does not prove existence of a correlation-length exponent, or a strict exponent inequality \(\nu>1/2\). The critical anomalous normalization and uniqueness of its covariance remain open.

## Actual subcritical pole

For every fixed \(\beta<\beta_c\), the finite-range Ising Ornstein–Zernike theory identifies the transverse-zero transfer mass with \(m_\beta\). More precisely, [Campanino–Ioffe–Velenik, Theorem 5.1 and its Ising derivation, Section 5](https://www.unige.ch/math/folks/velenik/papers/CIV04.pdf) give a meromorphic extension of the mixed Fourier–Laplace transform near its mass threshold, with a simple pole at \(s=m_\beta\). This result is used at each fixed subcritical temperature. No estimate on its neighborhood or residue uniform in \(\beta\uparrow\beta_c\) is imported.

The same actual transform, on its positive domain, is

\[
H_\beta(s):=\sum_{x\in\mathbb Z^3}e^{s x_1}G_\beta(x)
=S_\beta\bigl(-2(\cosh s-1)\bigr),
\qquad 0\le s<m_\beta.
\tag{7}
\]

One can read the support statement directly from the positive transfer representation used in the preceding note: if \(c_{\beta,n}=\sum_zG_\beta(n,z)=\int r^n\mu_\beta(dr)\), then its exponential rate is \(-\log\sup\operatorname{supp}\mu_\beta=m_\beta\). The map \(t=(1-r)^2/r\) therefore gives \(\operatorname{supp}\nu_\beta\subseteq[\tau_\beta,\infty)\). The positive Stieltjes measure and the simple pole imply the strictly positive atom in (2), and

\[
\lim_{h\downarrow0}hS_\beta(-\tau_\beta+h)=Z_\beta,
\qquad
\lim_{h\downarrow0}\frac{F_\beta(-\tau_\beta+h)}h=Z_\beta^{-1},
\quad F_\beta:=S_\beta^{-1}.
\tag{8}
\]

For the first limit, the reference-weighted measure makes dominated convergence valid even if \(\nu_\beta\) has infinite total mass. In particular \(F_\beta(-\tau_\beta+)=0\). No derivative in \(\beta\) was used to obtain these assertions.

Griffiths monotonicity makes \(m_\beta\), and hence \(\tau_\beta\), nonincreasing in temperature parameter \(\beta\). Also \(m_\beta\downarrow0\) at criticality. Indeed, GKS gives \(G_\beta((n+k)e_1)\ge G_\beta(ne_1)G_\beta(ke_1)\), so

\[
m_\beta=\inf_{n\ge1}\frac{-\log G_\beta(ne_1)}n.
\tag{9}
\]

Pass \(\beta\uparrow\beta_c\) at each fixed \(n\), then use the inherited critical lower bound \(G(ne_1)\ge c(1+n)^{-2}\). Equation (9) forces the limiting mass to be zero.

## Positive imaginary-momentum interpolation

For the original uniform nearest-neighbor coupling, finite-volume differentiation and the GKS and Lebowitz inequalities give the entrywise bound

\[
0\le\partial_\beta G_\beta(x)
\le(G_\beta*A*G_\beta)(x),
\qquad
A(x)=\mathbf1_{\{|x|_1=1\}}.
\tag{10}
\]

Each unordered bond contributes the two Wick pairings on the right; their sum is exactly the convolution displayed in (10). Thus the constant six below is the degree of the original cubic lattice.

Fix \(\beta_1<\beta_2<\beta_c\) and \(s<m_{\beta_2}\). All terms have nonnegative weights in (7). Multiplying (10) by \(e^{s x_1}\) and summing therefore gives

\[
0\le\partial_\beta H_\beta(s)
\le(4+2\cosh s)H_\beta(s)^2
\qquad(\beta_1\le\beta\le\beta_2).
\tag{11}
\]

Here the infinite-volume passage is paid on this fixed interval. The convolution at \(\beta_2\) is a common summable majorant after exponential weighting, and its weighted total is \((4+2\cosh s)H_{\beta_2}(s)^2<\infty\). Integrate the finite-free-volume derivative formula first, and pass each bond and site sum under this majorant. It yields an absolutely continuous \(H_\beta(s)\) and (11) almost everywhere. Thus (11) does not require temperature-uniform asymptotics of the pole.

Put \(u=2(\cosh s-1)\). Integrating the reciprocal of (11) yields the finite-increment relation

\[
\boxed{
0\le F_{\beta_1}(-u)-F_{\beta_2}(-u)
\le(6+u)(\beta_2-\beta_1),
\qquad 0\le u<\tau_{\beta_2}.
}
\tag{12}
\]

Let \(u\uparrow\tau_{\beta_2}\), using (8). If the two masses coincide, interpret both endpoint reciprocals as zero. Otherwise the first is evaluated strictly inside its own positive domain. In either case,

\[
\boxed{
F_{\beta_1}(-\tau_{\beta_2})
\le(6+\tau_{\beta_2})(\beta_2-\beta_1).
}
\tag{13}
\]

This is an Ising-specific comparison between the two spectral measures at their moving thresholds. It is distinct from the real-momentum concavity of each individual reciprocal Stieltjes function.

## Lipschitz mass and pole-weight response

Fix \(\beta_0>0\). The infrared bound at the physical reference momentum \(\lambda=1\) gives

\[
M:=\sup_{\beta_0\le\beta<\beta_c}S_\beta(1)<\infty.
\tag{14}
\]

Take \(\beta_0\le\beta_1<\beta_2<\beta_c\) and write \(h=\tau_{\beta_1}-\tau_{\beta_2}\). If \(h>0\), positivity and spectral support give

\[
\begin{aligned}
S_{\beta_1}(-\tau_{\beta_2})
&=a_{\beta_1}+\int
\frac{1+t}{t-\tau_{\beta_2}}\,
\frac{\nu_{\beta_1}(dt)}{1+t}\\
&\le\frac{1+\tau_{\beta_1}}h
\left(a_{\beta_1}+\int\frac{\nu_{\beta_1}(dt)}{1+t}\right)
\le\frac{M(1+\tau_{\beta_1})}h.
\end{aligned}
\tag{15}
\]

The kernel decreases in \(t\), its maximum on this support is \((1+\tau_{\beta_1})/h\), and that maximum is at least one, so it also dominates the constant term. Combining (13) and (15), including the trivial case \(h=0\), gives

\[
0\le\tau_{\beta_1}-\tau_{\beta_2}
\le M(1+\tau_{\beta_0})(6+\tau_{\beta_0})
(\beta_2-\beta_1).
\tag{16}
\]

Thus \(\tau\) is Lipschitz on \([\beta_0,\beta_c]\), with its zero value at the endpoint. At a differentiability point \(\beta\), set \(\beta_1=\beta\), \(\beta_2=\beta+\delta\), and \(h_\delta=\tau_\beta-\tau_{\beta+\delta}\). If \(\tau_\beta'=0\), (3) is immediate. Otherwise \(h_\delta/\delta\to-\tau_\beta'>0\), and (8) and (13) give

\[
\frac{h_\delta}{\delta}
\frac{F_\beta(-\tau_\beta+h_\delta)}{h_\delta}
\le6+\tau_{\beta+\delta}
\quad\Longrightarrow\quad
\frac{-\tau_\beta'}{Z_\beta}\le6+\tau_\beta.
\tag{17}
\]

This proves (3). The residue is measurable, for example from the first limit in (8) and the now continuous mass, and it satisfies \(Z_\beta\le M(1+\tau_{\beta_0})\) on the interval. Integration therefore gives the stronger finite-temperature relation

\[
\boxed{
0\le\tau_{\beta_1}-\tau_{\beta_2}
\le\int_{\beta_1}^{\beta_2}(6+\tau_b)Z_b\,db,
\qquad \beta_2\le\beta_c.
}
\tag{18}
\]

The right endpoint \(\beta_c\) follows by monotone passage. In particular, the actual moving-pole weight bounds the rate at which the squared mass closes.

## Critical residue and the zero-amplitude branch

The preceding [critical axis construction](native-momentum-response.md#critical-axis-measure) already proves full weak convergence of the reference-weighted measures and its [nearcritical section](native-momentum-response.md#nearcritical-plane-to-bulk-bound) proves

\[
\limsup_{\beta\uparrow\beta_c}\nu_\beta([0,\varepsilon])
\le\nu_c([0,\varepsilon])
\qquad(\varepsilon>0).
\tag{19}
\]

Since \(\tau_\beta\to0\), the moving atom lies in this interval eventually. Hence

\[
\limsup_{\beta\uparrow\beta_c}Z_\beta
\le\lim_{\varepsilon\downarrow0}\nu_c([0,\varepsilon])
=\nu_c\{0\}=L_c.
\tag{20}
\]

Use (18) with \(\beta_2=\beta_c\). Equations (20) and \(\tau_\beta\to0\) imply

\[
\limsup_{\beta\uparrow\beta_c}
\frac{\tau_\beta}{\beta_c-\beta}
\le6L_c.
\tag{21}
\]

Finally \(\tau_\beta/m_\beta^2\to1\), proving (4) and (5). The step from the vanishing critical atom to a thermal mass statement uses the new Ising response (12)–(18); it does not follow from the Stieltjes class alone.

## Completion of the positive-amplitude branch

The companion [homogeneous thermal-window theorem](homogeneous-thermal-window.md) proves, in the branch \(A_c>0\),

\[
(\beta_c-\beta)\chi_\beta\longrightarrow\infty.
\tag{22}
\]

There is a direct support-to-susceptibility comparison that converts this into the same mass conclusion. For \(0<\tau_\beta\le4\), support in (2) implies

\[
\chi_\beta
=a_\beta+\int\frac{\nu_\beta(dt)}t
\le2\left(a_\beta+\int\frac{\nu_\beta(dt)}{t+\tau_\beta}\right)
=2S_\beta(\tau_\beta).
\tag{23}
\]

This is a physical positive momentum value. The actual infrared bound consequently gives

\[
\tau_\beta\chi_\beta\le2C,
\qquad
\frac{\tau_\beta}{\beta_c-\beta}
\le\frac{2C}{(\beta_c-\beta)\chi_\beta}
\longrightarrow0.
\tag{24}
\]

Thus (22) settles the positive-amplitude branch, while (5) settles the zero-amplitude branch, proving (6) without choosing the sign of \(A_c\). No converse between the critical amplitude and thermal susceptibility or mass is asserted.

The result leaves the main critical scaling question unresolved. It supplies neither regular variation of \(S_c\), convergence of normalized critical covariance ratios, a pure anomalous power with constant amplitude, nor non-Gaussian full-law uniqueness. A slowly varying improvement of the square-root correlation-length scale remains compatible with (6).
