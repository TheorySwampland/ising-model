# Quadratic entropy transfer from a free cylinder

Research date: 2026-10-08. This note improves the amplitude dependence of the actual canonical growing-observation entropy bound from linear to quadratic while preserving its linear boundary error. The new ingredient is a mixed transport–Hellinger estimate. It uses the established common-mixture coupling and physical cylinder fidelity susceptibility without repeating those proofs.

## Mixed metric bridge

Let \(P,Q\) be strictly positive probability laws on a finite metric space \((\Omega,d)\), and let \(R,S\) be any probability laws on the same space. Define the unnormalized squared Hellinger distance and Jeffreys divergence by

\[
H^2(R,S)=\sum_{\omega\in\Omega}
\bigl(\sqrt{R(\omega)}-\sqrt{S(\omega)}\bigr)^2,
\qquad
J(P,Q)=D(P\Vert Q)+D(Q\Vert P).
\tag{1}
\]

Suppose \(f=\log(P/Q)\) satisfies \(|f|\le M\) and \(\operatorname{Lip}_d(f)\le L\). Put

\[
\delta=W_1(P,R)+W_1(Q,S),\qquad
h=H(R,S),\qquad e=L\delta,\qquad A=M+2.
\tag{2}
\]

Then

\[
\boxed{\quad
J(P,Q)\le4L\delta+2(M+2)H^2(R,S).
\quad}
\tag{3}
\]

Here \(R,S\) are comparison laws, not successive terms in a relative-entropy triangle inequality.

To prove (3), first note the pointwise inequality

\[
(p+q)\left(\log\frac pq\right)^2
\le(M+2)(p-q)\log\frac pq
\qquad\text{if }\left|\log\frac pq\right|\le M.
\tag{4}
\]

For \(p\ne q\), the quotient of the two sides before inserting the factor \(M+2\) is \(|z|\coth(|z|/2)\), with \(z=\log(p/q)\). Since
\(|z|\coth(|z|/2)=|z|+2|z|/(e^{|z|}-1)\le|z|+2\), (4) follows. The case \(p=q\) has both sides zero. Summing gives \((P+Q)(f^2)\le A J(P,Q)\).

Also \(\operatorname{Lip}_d(f^2)\le2ML\). Apply the transport bound to \(f\) and \(f^2\), and apply Cauchy–Schwarz to the square-root density difference:

\[
\begin{aligned}
J(P,Q)
&=(P-Q)(f)
\le e+(R-S)(f)\\
&\le e+h\left[2(R+S)(f^2)\right]^{1/2}\\
&\le e+h\left[2A J(P,Q)+4Me\right]^{1/2}\\
&\le e+h\left[2A\bigl(J(P,Q)+2e\bigr)\right]^{1/2}\\
&\le2e+\tfrac12J(P,Q)+Ah^2.
\end{aligned}
\tag{5}
\]

The second line uses \((\sqrt r+\sqrt s)^2\le2(r+s)\); the fourth uses \(M\le A\); the final line is Young's inequality. Rearranging proves (3). The argument also covers \(M=0\), when \(P=Q\).

## Finite-energy input

Use Hamming distance on a set \(D\) of \(k\ge1\) observed spins. For any marginal of a zero-field nearest-neighbor Ising law with degree at most six and couplings bounded in magnitude by \(\beta=\beta_c\), every one-site conditional probability, including a conditional probability given only previously revealed observed spins, lies in

\[
[p_*,1-p_*],\qquad p_*=(1+e^{12\beta})^{-1}.
\]

The partial-conditioning statement follows by taking the conditional expectation of the full one-site conditional probability. Revealing the \(k\) observed spins in any fixed order consequently gives

\[
p_*^k\le P(\sigma)\le(1-p_*)^k
\qquad\text{for every configuration }\sigma.
\tag{6}
\]

For two such marginal laws \(P,Q\), (6) and the one-spin conditional odds bound yield

\[
\left|\log\frac{P(\sigma)}{Q(\sigma)}\right|
\le12\beta k,
\qquad
\operatorname{Lip}_{\rm Ham}\!\left(\log\frac PQ\right)
\le24\beta.
\tag{7}
\]

The first inequality uses \((1-p_*)/p_*=e^{12\beta}\). The second follows because each marginal log density changes by at most \(12\beta\) under one observed-spin flip. Thus the bridge can use \(M=12\beta k\) and \(L=24\beta\), without an exponentially large likelihood-ratio constant.

## Canonical amplitude estimate

Let \(\mu_\theta\), \(0\le\theta\le1\), be the actual canonical state with homogeneous softened row coupling \(\beta(2\theta-1)\). Let \(\pi_{\theta,W}=\psi_{\theta,W}^2\) be the stationary physical slice law in the free cylinder \(W\times\mathbb Z\), for a compatible transverse set \(W\). Take \(D\subset W\times\{0\}\), \(|D|=k\), and a buffer \(b\) such that the finite region formed by the balls \(B_b(x)\), \(x\in D\), together with its boundary, lies in the cylinder.

The established [joint common-mixture comparison](../work/cylinder-observation-transfer.md#local-agreement-and-hamming-transport) and [physical fidelity susceptibility](cylinder-perron-affinity.md#softened-physical-fidelity-susceptibility) give

\[
\begin{aligned}
W_{1,D}(\mu_\theta^D,\pi_{\theta,W}^D)
&\le k\,m_c(b),\\
H^2(\pi_{s,W}^D,\pi_{t,W}^D)
&\le H^2(\pi_{s,W},\pi_{t,W})
=\|\psi_{s,W}-\psi_{t,W}\|_2^2
\le |t-s|^2\mathcal F_W,
\end{aligned}
\tag{8}
\]

where

\[
\mathcal F_W=
\beta^2\left[1+8K^2
\left(\mathfrak h_{L_W-1}+\frac{28}{9}\right)\right],
\quad K=K_{\rm IR}\ge1,
\quad L_W=\lceil2K|W|\rceil,
\quad\mathfrak h_j=\sum_{a=1}^j\frac1a.
\tag{9}
\]

The first inequality in the second line of (8) is Hellinger contraction under restriction: for each observed configuration, Cauchy–Schwarz shows that summing out hidden spins increases the affinity. The last inequality integrates the positive normalized Perron-vector derivative along the entire admissible scalar path.

Apply (3) with
\(P=\mu_s^D\), \(Q=\mu_t^D\), \(R=\pi_{s,W}^D\), and \(S=\pi_{t,W}^D\). Equations (7)–(8) give the uniform quadratic estimate

\[
\boxed{\quad
D(\mu_s^D\Vert\mu_t^D)+D(\mu_t^D\Vert\mu_s^D)
\le192\beta k\,m_c(b)
+(24\beta k+4)|t-s|^2\mathcal F_W.
\quad}
\tag{10}
\]

Both directed entropies are separately bounded by the right side. More generally, the first term may be replaced by \(192\beta\sum_{x\in D}m_U^+(x)\) when using the vertex-dependent comparison magnetizations in an admissible common region \(U\).

The mixed bridge preserves the \(k\,m_c(b)\) boundary term. Applying a plain Hellinger triangle followed by \(J\le(4+12\beta k)H^2\) would instead yield a boundary term proportional to \(k^2m_c(b)\). Controlling the transport error in both \(f\) and \(f^2\) is the step that avoids this additional observation-size factor.

## Growing observation range

Use the compatible rectangles

\[
W_R=\{-R,\ldots,R+2\}\times\{-R-1,\ldots,R+2\},
\qquad D_n=W_{r_n}\times\{0\},
\qquad b_n=n,
\qquad W=W_{4n}.
\tag{11}
\]

For every integer radius \(1\le r_n\le n\), the buffer including its boundary fits: \(r_n+n+1\le2n+1\le4n\). Moreover \(k_n=|D_n|\le30r_n^2\), \(|W_{4n}|\le132n^2\), and \(L_{W_{4n}}\le396Kn^2\). With \(\ell_n=1+\log n\), one convenient constant is

\[
C_F=\beta^2\left[1+8K^2
\left(\frac{55}{9}+\log(396K)\right)\right],
\qquad
\mathcal F_{W_{4n}}\le C_F\ell_n.
\tag{12}
\]

Indeed \(\mathfrak h_{L-1}\le1+\log L\), and \(\log L_{W_{4n}}\le\log(396K)+2\log n\); the displayed constant absorbs both the fixed term and the coefficient of \(\log n\).

For any fixed \(0<\gamma<1\), choose the same magnetization cutoff as in the earlier transfer theorem:

\[
r_n=\left\lfloor
\min\{n^\gamma,m_c(n)^{-1/4}\}
\right\rfloor.
\tag{13}
\]

Then \(r_n\to\infty\), \(r_n\le n\), and \(k_n\le30\min\{n^{2\gamma},m_c(n)^{-1/2}\}\). Thus (10), uniformly over \(|t-s|\le1/n\), gives

\[
\boxed{\quad
J(\mu_s^{D_n},\mu_t^{D_n})
\le5760\beta\sqrt{m_c(n)}
+(720\beta+4)C_F n^{2\gamma-2}\ell_n
\longrightarrow0.
\quad}
\tag{14}
\]

The permitted polynomial radius cap is therefore \(n^\gamma\) for every \(\gamma<1\), improving the previous restriction \(\gamma<1/2\) without strengthening the assumption on \(m_c\).

A single concrete choice approaches this range up to a logarithm:

\[
r_n=\left\lfloor
\min\left\{\frac n{\ell_n},m_c(n)^{-1/4}\right\}
\right\rfloor.
\tag{15}
\]

Here \(1\le r_n\le n\), \(r_n\to\infty\), and \(k_n\le30\min\{n^2/\ell_n^2,m_c(n)^{-1/2}\}\). Since \(\ell_n\le n\), the additional \(4n^{-2}\mathcal F_{W_{4n}}\) term is also at most \(4C_F/\ell_n\). Therefore

\[
\boxed{\quad
\sup_{\substack{s,t\in[0,1]\\|t-s|\le1/n}}
J(\mu_s^{D_n},\mu_t^{D_n})
\le5760\beta\sqrt{m_c(n)}
+\frac{(720\beta+4)C_F}{\ell_n}
\longrightarrow0.
\quad}
\tag{16}
\]

The actual radius in (13) or (15) still depends on the critical magnetization modulus. Neither formula asserts a polynomial lower bound on that radius.

## Scope and review

For an arbitrary sequence of admissible observations and buffers, (10) yields vanishing two-sided entropy whenever \(k\,m_c(b)\to0\) and \(k|t-s|^2\mathcal F_W\to0\). Since \(\mathcal F_W=O_{\beta,K}(\log(2|W|))\), the amplitude condition has the sufficient form \(|t-s|=o((k\log(2|W|))^{-1/2})\). The bound holds uniformly over the baseline amplitudes, but keeps the free-cylinder buffer requirement.

This is a theorem for finite observations of the actual homogeneous infinite-line family. It does not identify a segment spectral measure with the physical Perron measure, transfer the fixed unit-shift affinity to the complete canonical plane, or prove a width-independent physical fidelity susceptibility. No global Radon–Nikodym derivative between the infinite-volume states is used.

The coordinating slab author proposed the bounded-likelihood Hellinger route concurrently. The mixed transport–Hellinger bridge and the preserved linear boundary error were derived here and checked algebraically with that author. The common-mixture and cylinder susceptibility theorems are used as established inputs. The separate [independent actual-file review](quadratic-cylinder-transfer-review.md) passed every equation, constant, and scope qualification in this source and its canonical version without correction. No navigation file, numerical scan, or commit was changed by this branch.

## Canonical promotion check

The promoted [canonical quadratic-transfer note](../work/quadratic-cylinder-transfer.md) was read in full and compared with this source. All sixteen equations, the mixed metric proof, finite-energy constants, buffer hypotheses, growing observation choices, and scope limitations agree. The two adjusted dependency links point to the same established inputs; the remaining difference is the source and review paragraph. No mathematical or editorial correction was needed.

This is an author equivalence check of the promoted text. The separate independent actual-file audit linked above also passed both completed versions.
