# Gaussian observation of the actual allocation: exact even-mode flow and a posterior obstruction

Unit: Ising 3.3.6. Energy contributor. Development date: 2026-10-08 UTC. The endpoint contributor's complete nonparticipant review passed GA1–GA26, followed by an incremental nonparticipant review of GA27–GA29. The review history and exact freezes are recorded below. This manuscript does not modify the frozen FK batch.

The Gaussian experiment preserves the original allocation source and gives an exact nonnegative physical-deficit flow. Its common even response satisfies a covariance stochastic differential equation with a negative semidefinite drift. This reduces the proposed weak-observation estimate to a specific averaged posterior third-moment bound. The zero-field operator hypothesis controls the initial third-moment kernel, but does not control every posterior covariance operator: an exact 65-term calculation for an original ferromagnetic Ising model supplies a counterexample to that proposed shortcut. The counterexample does not disprove the desired averaged even-mode estimate, and is not a three-dimensional critical-lattice counterexample.

## 1. Original source and a finite Gaussian observation

Start with a finite free, zero-field ferromagnetic Ising graph, couplings \(J_e\geq0\), and nonzero weights \(w_x\geq0\). For independent original replicas \(\sigma,\tau\), put

\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=\mathbb EX^2,\quad q_x=\sigma_x\tau_x,
\quad \delta=\frac{3C^2-\mathbb EX^4}{2C^2}.
\tag{GA1}
\]

The allocation law is \(\mu\). Retain the original hidden-mark source densities from the independently reviewed [query-bridge.md](../../author/sources/query-bridge.md):

\[
f=\frac{2}{C}\mathbb E\!\left[\left(\frac{X+X'}2\right)^2\middle|q\right],\quad
g=\frac{2}{C}\mathbb E\!\left[\left(\frac{X-X'}2\right)^2\middle|q\right],
\quad m=\frac{f+g}{2},\quad r=\frac{f-g}{2}.
\tag{GA2}
\]

Thus \(\mathbb Ef=\mathbb Eg=\mathbb Em=1\), \(\mathbb Er=0\),
\(\delta=1-\mathbb Efg\), and \(m(-q)=m(q)\), \(r(-q)=-r(q)\).
Replica interchange conditional on \(q\) also gives

\[
m=\frac{\mathbb E(X^2\mid q)}{C},\qquad
r=\frac{\mathbb E(XX'\mid q)}{C}.
\tag{GA3}
\]

These are the same normalized densities as in the original source experiment, with marks integrated under their original prior. The observation below introduces no extra Ising replica, vacuum current, or new source normalization.

Fix a finite set \(I\) of observed vertices and deterministic strengths \(u_i\geq0\). Let \(B_i(t)\) be independent Brownian motions, independent of the original spins, and observe

\[
O_i(t)=t u_iq_i+B_i(t),\qquad
\mathcal F_t=\sigma(O_i(s):i\in I,\ 0\leq s\leq t).
\tag{GA4}
\]

For fixed \(t>0\), \(O(t)\) is sufficient for this entire observation path, and \(O(t)/\sqrt t\) has the channel law \(\sqrt t\,\operatorname{diag}(u)q+Z\). Bayes' rule gives, on the full allocation space,

\[
\mu_t(dq)=
\frac{\exp(\sum_i u_iO_i(t)q_i)}{\mathbb E_\mu\exp(\sum_i u_iO_i(t)q_i)}\mu(dq).
\tag{GA5}
\]

The usual likelihood term \(-t\sum_i u_i^2q_i^2/2\) is constant in \(q\) and cancels. This cancellation is essential: the posterior is an external-field tilt of the actual allocation law, not a product measure and not in general an ordinary pair-interaction Ising model.

The allocation lattice condition and the monotonicities \(f\uparrow\), \(g\downarrow\) are retained proved inputs from the query manuscript. Arbitrary external-field multiplication preserves that lattice condition, so every posterior in (GA5) is FKG.

## 2. Exact filtering and the physical deficit

Write \(F_t=\mathbb E(F\mid\mathcal F_t)\), \(\langle F\rangle_t=F_t\), and
\(\operatorname{Cov}_t\) for posterior covariance. The innovations

\[
dW_i(t)=dO_i(t)-u_i\langle q_i\rangle_t\,dt
\]

are independent Brownian coordinates in the observation filtration. For any bounded allocation observable \(F\), differentiating the finite Bayes expression, or applying Itô's formula to its numerator and denominator, gives

\[
dF_t=\sum_i u_i\operatorname{Cov}_t(F,q_i)\,dW_i(t).
\tag{GA6}
\]

This formula also applies when the latent allocation space is infinite and only \(I\) is finite: the Bayes numerator is the expectation of a bounded observable against a finite-dimensional exponential tilt, so the same differentiation is valid. No infinite-volume Gibbs uniqueness claim is used.

Define the observed physical deficit

\[
\delta_t=1-\mathbb E(f_tg_t)
=\mathbb E r_t^2-\operatorname{Var}(m_t),\qquad \delta_0=0.
\tag{GA7}
\]

Here and below unadorned expectations are under the original base allocation and channel noise. Itô's product rule yields

\[
\begin{aligned}
\delta_t'
&=-\sum_i u_i^2\mathbb E\big[\operatorname{Cov}_t(f,q_i)
\operatorname{Cov}_t(g,q_i)\big]\\
&=\sum_i u_i^2\mathbb E\big[\operatorname{Cov}_t(r,q_i)^2
-\operatorname{Cov}_t(m,q_i)^2\big]\geq0.
\end{aligned}
\tag{GA8}
\]

Indeed posterior FKG gives \(\operatorname{Cov}_t(f,q_i)\geq0\) and
\(\operatorname{Cov}_t(g,q_i)\leq0\) separately. In particular,
\(\lvert\operatorname{Cov}_t(m,q_i)\rvert\leq\operatorname{Cov}_t(r,q_i)\) pointwise. Also

\[
\delta-\delta_t=-\mathbb E\operatorname{Cov}_t(f,g)\geq0.
\tag{GA9}
\]

Thus every time of this noisy observation supplies a legitimate partial lower bound for the original deficit. The signs concern the actual posterior; they do not give a size estimate for either term in (GA8).

For completeness, if \(a\geq0\) is any bounded allocation density of mean one, its observed source density is \(a_t\). Applying Itô to \(a_t\log a_t\), first after a harmless positive regularization if necessary, gives

\[
\frac d{dt}D(a_t\,d\mathbb P_{\mathcal F_t}\Vert d\mathbb P_{\mathcal F_t})
=\frac12\mathbb E\frac{\sum_i u_i^2\operatorname{Cov}_t(a,q_i)^2}{a_t}
=\frac12\mathbb E_a\sum_i u_i^2
\big(\mathbb E_a[q_i\mid\mathcal F_t]-\mathbb E[q_i\mid\mathcal F_t]\big)^2.
\tag{GA10}
\]

This source-relative entropy identity has the displayed source normalization \(a_t\). It is distinct from the classical mutual-information I–MMSE identity
\(\frac d{dt}I(q;O(t))=\frac12\mathbb E\sum_i u_i^2\operatorname{Var}_t(q_i)\).
Both follow from the same Gaussian channel calculus. Using the existing finite entropy ceiling in (GA10) only bounds a total source-response budget; it does not establish the needed positive physical lower bound.

## 3. The exact even-response equation

For any bounded \(F\), define the random vector and matrices

\[
\begin{aligned}
b_i^F(t)&=u_i\operatorname{Cov}_t(F,q_i),\\
R_{ij}(t)&=u_i u_j\operatorname{Cov}_t(q_i,q_j),\\
H_{ij}^F(t)&=u_i u_j\left\langle
(F-F_t)(q_i-\langle q_i\rangle_t)(q_j-\langle q_j\rangle_t)
\right\rangle_t.
\end{aligned}
\tag{GA11}
\]

The covariance matrix \(R(t)\) is positive semidefinite for every posterior, independently of FKG. Applying (GA6) to \(Fq_i\), then subtracting the differential of \(F_t\langle q_i\rangle_t\), proves

\[
db^F(t)=H^F(t)\,dW(t)-R(t)b^F(t)\,dt.
\tag{GA12}
\]

In particular the drift is not zero: it contains the product-rule correction
\(-\sum_j u_j^2\operatorname{Cov}_t(F,q_j)\operatorname{Cov}_t(q_i,q_j)\).
Let \(V_F(t)=\operatorname{Var}(F_t)\). The two exact derivative identities are

\[
V_F'(t)=\mathbb E\|b^F(t)\|^2,\qquad
V_F''(t)=\mathbb E\|H^F(t)\|_{\mathrm{HS}}^2
-2\mathbb E[(b^F(t))^T R(t)b^F(t)].
\tag{GA13}
\]

For the even observable \(m\), global allocation flip implies \(b^m(0)=0\).
Consequently, with \(V(t)=\operatorname{Var}(m_t)\),

\[
\begin{aligned}
V(t)&=\int_0^t(t-s)\left\{
\mathbb E\|H^m(s)\|_{\mathrm{HS}}^2
-2\mathbb E[(b^m(s))^TR(s)b^m(s)]\right\}\,ds\\
&\leq\int_0^t(t-s)\mathbb E\|H^m(s)\|_{\mathrm{HS}}^2\,ds.
\end{aligned}
\tag{GA14}
\]

These formulas are identities and a proved inequality; no unproved posterior bound has been substituted into them. At a fixed finite observation set all coefficients are bounded by constants depending on that set, the strengths and \(\|F\|_\infty\), which justifies the differentiations and integrations.

## 4. What the initial operator hypothesis actually proves

Let \(G_{ij}=\mathbb E\sigma_i\sigma_j\), \(b_i=\mathbb E(X\sigma_i)\),
\(a_i=b_i^2/C\), and put

\[
M=\operatorname{diag}(u)(G\circ G)\operatorname{diag}(u),\qquad
A=\sum_{i\in I}u_i^2a_i^2.
\tag{GA15}
\]

Assume \(\|M\|_{\mathrm{op}}\leq1\). Replica independence gives
\(\mathbb E q_iq_j=G_{ij}^2\), so \(R(0)=M\). The original source gives

\[
\mathbb E(rq_i)=a_i,\qquad
\operatorname{Cov}(m,q_iq_j)
=\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j).
\tag{GA16}
\]

GKS and the ordinary repeated-label Lebowitz four-point inequality, summed with the nonnegative weights of \(X^2\), imply

\[
0\leq\operatorname{Cov}(m,q_iq_j)
\leq2G_{ij}\sqrt{a_i a_j}.
\tag{GA17}
\]

For example the upper bound follows by writing the four-point connected remainder as nonpositive in
\(\operatorname{Cov}(\sigma_x\sigma_y,\sigma_i\sigma_j)
\leq G_{xi}G_{yj}+G_{xj}G_{yi}\), then summing \(w_xw_y\). At \(i=j\) the covariance on the left is zero; repeated labels cause no exception.

At zero observation time the third central kernel in (GA11) is exactly
\(H^m_{ij}(0)=u_i u_j\operatorname{Cov}(m,q_iq_j)\). Hence

\[
\|H^m(0)\|_{\mathrm{HS}}^2
\leq4\sum_{ij}u_i^2u_j^2G_{ij}^2a_i a_j
=4(ua)^TM(ua)\leq4A.
\tag{GA18}
\]

In particular \(V'(0)=0\), \(V''(0)\leq4A\), and at each fixed finite experiment
\(V(t)=\tfrac12t^2\|H^m(0)\|_{\mathrm{HS}}^2+o(t^2)\).
There is no volume-uniform remainder assertion here.

There is also a nonperturbative odd-mode lower bound. Set
\(Y_t=O(t)/\sqrt t\) for \(t>0\). Its covariance is \(I+tM\), and
\(\operatorname{Cov}(r,Y_t)=\sqrt t\,(u_i a_i)_i\). Projection onto the linear span of \(Y_t\) therefore gives

\[
\mathbb E r_t^2\geq t(ua)^T(I+tM)^{-1}(ua)
\geq\frac{tA}{1+t}.
\tag{GA19}
\]

Combining actual-measure statements gives the concrete remaining interface

\[
\boxed{\quad
\delta\geq\delta_t\geq\frac{tA}{1+t}
-\int_0^t(t-s)\mathbb E\|H^m(s)\|_{\mathrm{HS}}^2\,ds.
\quad}
\tag{GA20}
\]

For example, a new estimate
\(\mathbb E\|H^m(s)\|_{\mathrm{HS}}^2\leq L A\) for \(0\leq s\leq t_0\), with constants uniform over the intended original critical sources and observation sets, would imply
\(V(t)\leq (L/2)t^2A\) and a strictly positive multiple of \(A\) at any fixed sufficiently small time. The weaker integrated estimate in (GA20) would suffice too. Neither estimate is proved here. A scale-uniform lower bound on the optimized \(A\) would remain a separate physical-geometric input even after such an estimate.

## 5. A precise posterior domination shortcut is false

One might try to propagate (GA18) by assuming that the zero-field operator condition in (GA15) implies \(R(t)\preceq I\), or even \(\|R(t)\|_{\mathrm{op}}\leq1\), almost surely at all observation times. The latter implication already fails for an actual original ferromagnetic Ising allocation.

Take the complete graph on \(n=64\) vertices, all original couplings
\(J=\operatorname{atanh}(1/64)>0\). There is no external field and no imposed boundary. For distinct original vertices write
\(g=\mathbb E\sigma_1\sigma_2\) and
\(h=\mathbb E\sigma_1\sigma_2\sigma_3\sigma_4\).
Let \(S=\sum_{i=1}^n q_i\). Direct counting of repeated labels gives

\[
\mathbb ES^2=n+n(n-1)g^2,
\qquad
\kappa_4(S)
=-2n-8n(n-1)g^2+(n)_4h^2
-3n^2(n-1)^2g^4.
\tag{GA21}
\]

Here \((n)_4=n(n-1)(n-2)(n-3)\). To verify the fourth-moment count, the partitions of four ordered labels have multiplicities
\(n\), \(4n(n-1)\), \(3n(n-1)\),
\(6n(n-1)(n-2)\), and \((n)_4\), for patterns
\(4,31,22,211,1111\), respectively. Subtracting three times the displayed second moment squared yields (GA21).

No numerical integration is needed. For \(k\) plus spins define the integer weight

\[
W_k=\binom{64}{k}
65^{(k-32)^2}\,63^{1024-(k-32)^2},\quad
Z_* =\sum_{k=0}^{64}W_k,\quad
T_j=\sum_{k=0}^{64}W_k(2k-64)^j.
\tag{GA22}
\]

These weights give exactly the original Ising law grouped by magnetization: its energy is \(J[(2k-64)^2-64]/2\), and \(e^{2J}=65/63\). Consequently

\[
g=\frac{T_2-64Z_*}{64\cdot63\,Z_*},\qquad
h=\frac{T_4-376T_2+11904Z_*}{(64)_4 Z_*}.
\tag{GA23}
\]

The attached [exact integer certificate](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/gaussian_allocation_certificate.py) checks the two strict rational inequalities

\[
0\leq g<\frac{13}{100},\qquad h>\frac4{125}>0.
\]

They prove, by substitution in (GA21),

\[
\kappa_4(S)>
-128-8\cdot64\cdot63\left(\frac{13}{100}\right)^2
+(64)_4\left(\frac4{125}\right)^2
-3\cdot64^2\cdot63^2\left(\frac{13}{100}\right)^4
=\frac{395456368}{390625}>0.
\tag{GA24}
\]

All strict comparisons in the certificate use integers or rational arithmetic. Decimal values in its saved output are explanatory only.

Tilt the allocation by \(e^{zS}\), and let \(K(z)=\log\mathbb E e^{zS}\). Global flip makes \(K\) even. Finite support makes it analytic, so

\[
\operatorname{Var}_z(S)=K''(z)
=\operatorname{Var}_0(S)+\tfrac12\kappa_4(S)z^2+O(z^4)
>\operatorname{Var}_0(S)
\tag{GA25}
\]

for every sufficiently small nonzero \(z\). Choose all observation strengths equal to
\(u=[1+63g^2]^{-1/2}\). The zero-field weighted allocation covariance has diagonal \(u^2\), off-diagonal \(u^2g^2\), and largest eigenvalue exactly one. At a uniform posterior field \(z\), permutation symmetry makes the all-ones direction an eigenvector, with eigenvalue
\(u^2\operatorname{Var}_z(S)/64>1\).

The strict Rayleigh-quotient violation persists in a neighborhood of that field. At every fixed Gaussian time \(t>0\), the random field \((u_iO_i(t))_i\) has a strictly positive density everywhere. Thus this violation occurs with positive probability in the actual Gaussian posterior. It is not an event of probability zero inferred only from exactly equal observations.

This counterexample rejects pathwise posterior covariance domination from (GA15). It does not reject an averaged bound on \(H^m(t)\), the desired \(V(t)\leq Kt^2A\), or a statement specific to the cubic critical model. The graph has degree 63 and is not a nearest-neighbor cubic subgraph. No graph-family scan or search for a generic \(K\)-counterexample was used.

## 6. Why an ordinary Ising external-field theorem does not close this gap

Ding–Song–Sun, [A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), Corollary 1.3, proves that the spin covariance of an ordinary ferromagnetic pair-interaction Ising model at arbitrary external fields is bounded entrywise by its zero-field correlation. The statement and its pair-interaction hypotheses were read directly; the theorem is not adopted as a new input here.

The allocation posterior is different. Its natural two-original-replica lift has weight

\[
\exp\left(\sum_{xy}J_{xy}(\sigma_x\sigma_y+\tau_x\tau_y)
+\sum_i z_i\sigma_i\tau_i\right).
\tag{GA26}
\]

Gaussian fields \(z_i\) have both signs, so its vertical couplings are not all ferromagnetic. Nor is the marginal \(q\)-law generally a pair-interaction Ising law. Even when all vertical couplings are positive, \(q_i=\sigma_i\tau_i\) is a product observable rather than a single spin of this two-layer Ising model; the cited spin-covariance theorem does not assert the required product-covariance comparison. Conditional on \(\tau\), the first layer is indeed an ordinary ferromagnet with external fields \(z_i\tau_i\), but the remaining \(\tau\)-marginal is reweighted by that conditional partition function. Total covariance then includes the covariance of conditional means under this changed marginal. Discarding that term or retaining the original replica law would change the experiment. The exact example above independently proves that a wholesale transfer of the zero-field covariance domination conclusion is impossible.

## 7. Actual critical and summable-source scope

For the actual critical free state on \(\mathbb Z^3\), retain the independently reviewed complete-allocation definitions and source factorization from [query-bridge.md](../../author/sources/query-bridge.md), including its finite boundary exploration and full-allocation disintegration. Fix a nonzero finite source and a finite observation set \(I\). Then \(f,g,m,r\) are bounded actual allocation observables, with the monotone versions supplied by the free induced-domain construction. The actual allocation is FKG, and finite external-field tilts preserve that property by finite-cylinder approximation. Equations (GA5)–(GA14) apply directly to this actual law with finite-dimensional noise. They do not require passing a quenched posterior through a thermodynamic limit.

The initial identities (GA16) are ordinary original-spin moment identities and pass to the actual critical state. GKS and the repeated-label four-point bound pass from finite free boxes. Thus (GA17)–(GA20) hold for each such fixed experiment with the actual critical \(G,C,a_i\). No conclusion about the missing averaged kernel estimate is obtained by this passage.

For a fixed nonnegative \(\ell^1\) source, let \(w^A=w1_A\), \(W=\sum_xw_x\), and \(W_A=\sum_{x\in A}w_x\). On the common original two-spin background, the squares in (GA2) and (GA3) have uniform truncation errors bounded by a fixed multiple of \(W^2-W_A^2\). Once a fixed nonzero portion is retained, \(C_A\geq\sum_{x\in A}w_x^2>0\). Hence the normalized densities converge uniformly, and so do their posterior means and the finite matrices in (GA11). This passes the identities and inequalities for fixed finite \(I\) and bounded times. The permitted source/volume restoration is the frozen fixed-source one; no rate uniform over a subsequently varying source diameter or observation set is asserted.

## 8. Two averaged covariance budgets and the exact source-weighted kernel

This section was added after the initial GA1–GA26 mathematical freeze. It gives exact further identities, not the missing averaged square estimate. Write \(Z=\operatorname{diag}(u)q_I\), \(z_t=\mathbb E(Z\mid\mathcal F_t)\), and retain \(R_t=\operatorname{Cov}(Z\mid\mathcal F_t)\). Total covariance and \(\mathbb EZ=0\) give

\[
\boxed{\quad
\mathbb E R_t=M-\operatorname{Cov}(z_t)\preceq M\preceq I.
\quad}
\tag{GA27}
\]

Thus the average operator bound always holds under (GA15), including in the K64 example. That example rejects the pathwise bound only.

Now use the original unforced allocation source \(\mu^m=m\mu\), with the unchanged Gaussian observation mechanism. At a fixed finite or summable nonzero source, \(m\geq \sum_xw_x^2/C>0\). For both the finite and actual critical laws, the reviewed source projection current-fk-completion.md, (F10), and [fk-source-information-sharpening.md](../../author/sources/fk-source-information-sharpening.md), (FI11), give \(m=\mathbb E_{\mathcal B}(\rho\mid q)\), where \(\rho=C^{-1}\sum_D(\sum_{x\in D}w_x)^2\geq C^{-1}\sum_xw_x^2\). This proves the lower bound using the actual conditional source moment, without a new full-spin disintegration claim. The same lower bound holds for \(m_t\). Consequently the source posterior is precisely \(m(q)\mu_t(dq)/m_t\). Define

\[
z_t^m=\mathbb E_m(Z\mid\mathcal F_t),\qquad
R_t^m=\operatorname{Cov}_m(Z\mid\mathcal F_t),\qquad
b_t=\operatorname{Cov}_t(m,Z).
\]

Its mean shift is \(z_t^m-z_t=b_t/m_t\). Centering the source second moment first at \(z_t\) and then at \(z_t^m\) gives

\[
\begin{aligned}
H_t^m
&=\mathbb E\big[(m-m_t)(Z-z_t)(Z-z_t)^T\mid\mathcal F_t\big]\\
&=m_t\left(R_t^m-R_t\right)+\frac{b_tb_t^T}{m_t}.
\end{aligned}
\tag{GA28}
\]

In particular a comparison of the two posterior covariance matrices must retain both the factor \(m_t\) and the rank-one mean-shift correction. Neither posterior is being sampled under an independent replacement source configuration.

Global allocation flip makes \(m\) even, hence \(\mathbb E_m Z=0\). The initial source covariance is
\(\operatorname{Cov}_m(Z)=\mathbb E[mZZ^T]=M+H_0^m\), because \(\mathbb Em=1\) and \(\mathbb EZ=0\). Total covariance under the original source experiment therefore gives the further exact identity and bound

\[
\boxed{\quad
\mathbb E[m_tR_t^m]
=M+H_0^m-\mathbb E[m_tz_t^m(z_t^m)^T]
\preceq M+H_0^m.
\quad}
\tag{GA29}
\]

All expectations in (GA27)–(GA29) displayed with \(\mathbb E\) are base expectations. The weighting \(m_t\) is exactly the observed-source change of measure; replacing it by one would not be the source covariance budget. The matrix \(M+H_0^m\) is positive semidefinite as a source covariance, even though \(H_0^m\) alone need not be.

These identities persist in the critical fixed-source, finite-observation scope of Section 7 by direct conditional expectation and the same uniform source truncation. They make the next source-weighted problem explicit: control the squared Hilbert–Schmidt norm of the right side of (GA28), averaged under the base experiment and then integrated in time as in (GA20). The two first-moment PSD budgets (GA27) and (GA29) do not supply an estimate of those source-weighted second moments in this manuscript. No such closure is asserted.

## 9. Provenance, completed work and remaining physical estimate

The general Gaussian filtering and I–MMSE framework is classical, not a novelty claim. The primary source [Guo–Shamai–Verdú, arXiv:cs/0412108v1](https://arxiv.org/abs/cs/0412108v1), Section II.B, Theorem 2, equation (22), was read directly for the vector normalization; all filtering, mixed-covariance and source-relative-entropy formulas used here are derived above. The actual source identities, allocation FKG and monotonicity, and critical full-allocation completion remain the previously reviewed local inputs. No external theorem about allocation posterior susceptibility is adopted.

The energy contributor independently derived (GA12)–(GA14) and sent that formula to the query contributor before the coordinator separately proposed the same negative-PSD-drift reduction. This is overlapping development, counted once, not a nonparticipant review. The query contributor's parallel BSC work supplied the report that its corresponding odd linear-projection bound is available but its uniform even remainder is unresolved. Equation (GA19) is the Gaussian version, proved here directly, with the same source normalization. The two channels are not identified.

Completed: the actual Gaussian posterior kernel; signed physical-deficit derivative; correctly normalized source-entropy derivative; exact mixed-covariance SDE; initial spectral estimate; full-time odd projection lower bound; and an original-Ising certificate excluding a specific pathwise posterior covariance closure. Remaining: a new averaged, source-sensitive bound on \(H^m\) in (GA20), together with the intended spatial lower estimate for \(A\). No uniform weak-observation bound, positive scale-independent critical deficit, or conformal scaling limit is claimed.

## Review status and revision history

The endpoint contributor's [complete nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/gaussian-allocation-observation-review.md) passed GA1–GA26 at the initial mathematical freeze `e201ad1fc74893c7918eb75619d2f9f9a3354df56ad115fd4e7cff3c80b61838`, including the actual critical and fixed summable-source scopes, direct primary-source scope checks, and an independent reconstruction and replay of the exact 65-term certificate. No mathematical correction to that version was requested.

The coordinator then requested preservation of the newly developed source-weighted identities in the same natural batch. Section 8, GA27–GA29, was added while the old provenance heading was renumbered. The first revision-2 submission was `f5198b0f75390caa60612747909e62083e688eb764f05501004f209b9cc7ce85`. The incremental reviewer requested only that the positive diagonal lower bound cite the already reviewed actual source projection, avoiding wording that could suggest a new full-spin disintegration assertion. After that scope clarification the mathematical freeze was `4fc139aea1b90ba9c63be8d16ec50f8a4d90d1d2a9a3db1573e5279b186c8d3f`.

The same reviewer independently checked all of the new section and verified mechanically that deleting it and restoring the provenance heading recovers the initial mathematical file exactly. Verdict: **PASS** for GA1–GA29. The [strict mathematical revision patch](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/gaussian-allocation-v2.patch), SHA-256 `e0db3ddd5990442c5a6f43b34a20747b284d20c5d1e45a30c1599582784cd346`, preserves this change. The incremental check is completion of one nonparticipant review, not a second independent review of the original material. Later header and closing review edits are metadata only.
