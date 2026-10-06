# Independent proof supplement and review: coordinate oscillations dominate odd observables

Written 2026-10-06 by the full-sequence research task. The convex-order proof below was independently proposed and checked with the root task. It strengthens the initially considered heat-bath moment-generating-function comparison. No coefficientwise inference is drawn from a real mgf inequality.

## 1. A self-contained convex-order theorem

Let \(\mu\) be a probability measure on a finite spin cube which is invariant under global spin flip and satisfies FKG positive association. This includes every finite free zero-field ferromagnetic Ising state. Let \(F\) be any real observable odd under global spin flip. For each coordinate \(i\), let \(a_i\ge0\) satisfy

\[
|F(\sigma^{i,+})-F(\sigma^{i,-})|\le2a_i
\quad\text{for every configuration of the other spins}.
\tag{1.1}
\]

The least such \(a_i\) is the half coordinate oscillation. Put

\[
H=\sum_i a_i\sigma_i.
\]

**Theorem.** For every finite convex function \(\Phi:\mathbb R\to\mathbb R\),

\[
\boxed{\mathbb E_\mu\Phi(F)\le\mathbb E_\mu\Phi(H).}
\tag{1.2}
\]

Monotonicity of \(F\) is not required.

**Proof.** Define

\[
A=\frac{H+F}{2},\qquad B=\frac{H-F}{2}.
\]

Both \(A\) and \(B\) are increasing: their coordinate differences are \((2a_i\pm\Delta_iF)/2\ge0\). Both are also odd, so \(B\) and \(-B\) have the same distribution. The vectors \((A,B)\) and \((A,-B)\) therefore have the same respective one-dimensional marginals.

For all real \(u,v\), FKG gives

\[
\mathbb P(A>u,B>v)
\ge\mathbb P(A>u)\mathbb P(B>v),
\tag{1.3}
\]

while applying FKG to an increasing indicator and the negative of a decreasing indicator gives

\[
\mathbb P(A>u,-B>v)
\le\mathbb P(A>u)\mathbb P(-B>v)
=\mathbb P(A>u)\mathbb P(B>v).
\tag{1.4}
\]

Choose \(K\) with \(|A|,|B|\le K\). For any \(C^2\) function \(h\) on a neighborhood of \([-K,K]^2\), repeated integration of its mixed derivative gives

\[
\begin{aligned}
h(a,b)={}&h(-K,-K)
+\int_{-K}^{a}h_1(u,-K)\,du
+\int_{-K}^{b}h_2(-K,v)\,dv\\
&+\int_{-K}^{a}\int_{-K}^{b}h_{12}(u,v)\,dv\,du.
\end{aligned}
\tag{1.5}
\]

Take expectations under \((A,B)\) and \((A,-B)\), and subtract. All terms depending on only one coordinate cancel because the marginals agree. Fubini gives the exact difference formula

\[
\begin{aligned}
&\mathbb Eh(A,B)-\mathbb Eh(A,-B)\\
&=\int_{-K}^{K}\int_{-K}^{K}
h_{12}(u,v)
\big[\mathbb P(A>u,B>v)
-\mathbb P(A>u,-B>v)\big]\,dv\,du.
\end{aligned}
\tag{1.6}
\]

Strict versus non-strict inequalities change the integrand only on finitely many coordinate levels and do not affect the integral. If \(h(a,b)=\Phi(a+b)\) for a smooth convex \(\Phi\), then \(h_{12}(u,v)=\Phi''(u+v)\ge0\). Equations (1.3)–(1.6) imply

\[
\mathbb E\Phi(H)=\mathbb E\Phi(A+B)
\ge\mathbb E\Phi(A-B)=\mathbb E\Phi(F).
\]

Every finite convex \(\Phi\) can be approximated uniformly on the relevant compact interval by smooth convex functions, for example by convolution after restricting a convex extension to a slightly larger interval. Boundedness of \(F,H\) passes the inequality to \(\Phi\). \(\square\)

The theorem remains valid for any finite-support observable in an infinite spin-flip invariant FKG state: all steps use only the finite set on which \(F,H\) depend. No finite-volume limiting argument is necessary for this formulation.

## 2. Exact even moments and the direct mgf comparison

The theorem gives directly, for every integer \(m\ge1\),

\[
\mathbb EF^{2m}\le\mathbb EH^{2m}.
\tag{2.1}
\]

There is also a short independent proof of (2.1), supplied by the root review. Expand

\[
\mathbb EH^{2m}-\mathbb EF^{2m}
=2\sum_{\substack{1\le j\le2m-1\\j\ {\rm odd}}}
\binom{2m}{j}\mathbb E[A^{2m-j}B^j].
\]

Both powers in every summand are odd. Since \(A,B\) are increasing and odd, those powers are increasing and have mean zero. FKG therefore makes every summand nonnegative.

In a zero-field ferromagnetic Ising state, the ordinary pairing inequality for the nonnegative-coefficient sum \(H\) then gives

\[
\boxed{
\mathbb EF^{2m}
\le(2m-1)!!\,(\operatorname{Var}H)^m.
}
\tag{2.2}
\]

Thus exact coefficientwise even-moment comparison is justified here by convex order, not by differentiating an inequality between mgfs.

For all real \(s\),

\[
\mathbb Ee^{sF}\le\mathbb Ee^{sH}
\le e^{s^2\operatorname{Var}H/2}.
\tag{2.3}
\]

For completeness, the first inequality has a particularly short proof for \(s\ge0\). The functions \(e^{sA}\) and \(e^{-sB}\) are respectively increasing and decreasing, while \(e^{sA},e^{sB}\) are both increasing. Hence

\[
\mathbb Ee^{sF}
=\mathbb E[e^{sA}e^{-sB}]
\le\mathbb Ee^{sA}\,\mathbb Ee^{-sB}
=\mathbb Ee^{sA}\,\mathbb Ee^{sB}
\le\mathbb E[e^{sA}e^{sB}]
=\mathbb Ee^{sH}.
\tag{2.4}
\]

Oddness and global spin flip extend it to \(s<0\). The second inequality in (2.3) follows by summing (2.2) for \(H\).

## 3. Independent verification of the four-chain argument

The originally proposed heat-bath comparison is also valid and yields a useful statement for observables which are not odd. Here \(\mu\) is a finite zero-field ferromagnetic Ising measure, and \(F\) is arbitrary. Keep the same coordinate bounds and \(H\).

For \(s\ge0\), write \(\mu_{sF}\propto e^{sF}\mu\) and \(\mu_{\pm sH}\propto e^{\pm sH}\mu\). Conditional on the other spins, the extra field in \(\mu_{sF}\) at site \(i\) is

\[
\frac s2[F(\sigma^{i,+})-F(\sigma^{i,-})]\in[-sa_i,sa_i].
\]

Run four random-site heat-bath chains for \(\mu_{-sH},\mu_{sF},\mu,\mu_{sH}\), using one common updated site and one common uniform random variable. Start the lower chain at all minus and the upper chain at all plus, with both middle chains between them. Nonnegative pair couplings make the base conditional field increasing in the other coordinates. The displayed bounded extra field therefore preserves the order of the lower and upper chains around each middle chain at every update, even though the nonlinear tilted chain need not itself be attractive.

The finite joint chain has an invariant law, obtained if necessary from Cesàro averages. Each marginal heat-bath chain has a unique invariant measure, because all its conditional probabilities lie strictly between zero and one and every site is updated with positive probability. The invariant joint law is consequently a coupling with

\[
\sigma^-\le\sigma^F,\sigma^0\le\sigma^+.
\]

Changing coordinates one at a time gives

\[
|F(\sigma^F)-F(\sigma^0)|
\le\sum_i a_i|\sigma_i^F-\sigma_i^0|
\le H(\sigma^+)-H(\sigma^-).
\]

Taking expectations, and using spin flip for the linear source, yields

\[
\frac d{ds}\log\mathbb Ee^{s(F-\mathbb EF)}
=\mathbb E_{sF}F-\mathbb EF
\le2\mathbb E_{sH}H
=2\frac d{ds}\log\mathbb Ee^{sH}.
\]

Integration gives the proposed bound

\[
\boxed{
\mathbb Ee^{s(F-\mathbb EF)}
\le(\mathbb Ee^{sH})^2
\le e^{s^2\operatorname{Var}H}.
}
\tag{3.1}
\]

Applying the same argument to \(-F\) covers negative \(s\).

For odd \(F\), using the middle chains \(\mu_{sF},\mu_{-sF}\) instead gives
\(2\mathbb E_{sF}F\le2\mathbb E_{sH}H\), recovering the sharper single-mgf inequality. The direct FKG proof in Section 2 is simpler in that case, and Section 1 additionally supplies full convex order.

For finite-support observables in the infinite free Ising state, (3.1) passes through finite free volumes since all observables in the bound are bounded cylinder functions and their correlations converge.

## 4. Covariance comparison does not require oddness

For arbitrary finite-support observables \(F,G\), let \(H_F,H_G\) be their linear coordinate-oscillation majorants. Each of \(H_F\pm F\) and \(H_G\pm G\) is increasing. Summing the two equal-sign FKG covariance inequalities gives

\[
2\operatorname{Cov}(H_F,H_G)+2\operatorname{Cov}(F,G)\ge0.
\]

Summing the two opposite-sign inequalities gives

\[
2\operatorname{Cov}(H_F,H_G)-2\operatorname{Cov}(F,G)\ge0.
\]

Therefore

\[
\boxed{
|\operatorname{Cov}(F,G)|
\le\operatorname{Cov}(H_F,H_G).
}
\tag{4.1}
\]

In particular \(\operatorname{Var}F\le\operatorname{Var}H_F\). In the zero-field Ising state the right side equals \(\sum_{i,j}a_i(F)a_j(G)G(i-j)\).

## 5. Consequence for local odd test fields

Let \(O\) be fixed local odd, with coordinate oscillations \(a_z(O)\), and define

\[
A_O=\sum_z a_z(O).
\]

For a finitely supported real weight sequence \(w\), the odd observable
\(F_w=\sum_xw_x\tau_xO\) has coordinate oscillations bounded by

\[
c_y=\sum_x|w_x|a_{y-x}(O).
\]

Theorem 1 therefore applies with \(H_w=\sum_yc_y\sigma_y\). This sum has the exact rearrangement

\[
H_w=\sum_z a_z(O)\sum_x|w_x|\sigma_{x+z}.
\]

Stationarity and the L² triangle inequality give

\[
\operatorname{Var}H_w
\le A_O^2\sum_{x,y}|w_xw_y|G(x-y).
\tag{5.1}
\]

Equations (2.1)–(2.2) yield the sharpened composite-field bound

\[
\boxed{
\mathbb E\left|\sum_xw_x\tau_xO\right|^{2m}
\le(2m-1)!!\,A_O^{2m}
\left(\sum_{x,y}|w_xw_y|G(x-y)\right)^m.
}
\tag{5.2}
\]

This holds for signed weights. Absolutely summable weights follow by truncation; at each fixed scale the observable and its positive linear majorant converge uniformly, since \(O\) is bounded and its support is finite.

The old absolute Walsh-coefficient constant can thus be replaced by the coordinate-oscillation sum \(A_O\). This improves actual moment bounds, beyond identifying a weakness of the earlier coefficient estimate.

For majority on \(m\) spins, each coordinate has half oscillation one, so \(A_{\rm Maj}=m\). With the independently proved projection lower bound \(L({\rm Maj})\ge1/m\), its normalized moment constant is at most \(m/L({\rm Maj})\le m^2\); the residual after subtracting one spin has oscillation sum at most \(m^2+1\). This polynomial bound replaces the exponential Walsh bound for these observables. It does not give a rate for the IIC projection error or remove the demonstrated macroscopic convolution obstruction.

The covariance version also gives, for fixed local odd \(O\),

\[
|\mathbb E[O\sigma_x]|
\le\sum_z a_z(O)G(x-z).
\]

Using the established fixed-translation ratio limit yields \(|L(O)|\le A_O\).

## 6. Review disposition

The proposed four-chain argument is correct for arbitrary centered observables. For odd observables, the stronger convex-order result makes that argument unnecessary for the main moment comparison and yields the original Gaussian pairing constants with a polynomial coordinate-oscillation factor. The covariance, signed-smearing, and infinite free-state passages above are valid.

I independently read the integrated lipschitz-local-odd-moment-comparison.md, including its complete Section 2.1 convex-order proof, exact even-moment bound (3.5), signed-weight bound (4.4a), free-state passage, and majority application. All match the arguments checked here and pass. Its tail estimate for arbitrary real p remains valid alongside the sharper even-moment estimate. The note correctly distinguishes improved spin-observable moment bounds from the factorial-current uniform integrability still needed to prove the local IIC amplitude theorem. No correction is required.

I also inspected [the primary Fortuin–Kasteleyn–Ginibre paper](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf): Proposition 1, its induction proof on pp. 91–93, and the pair-interaction Ising specialization on pp. 98–99. The spin cube is a finite distributive lattice; nonnegative pair couplings satisfy its lattice condition. The cited association statement applies to increasing or decreasing observables, while the mixed-sign form follows by negating one function. Global spin-flip symmetry is a separate zero-field input in the single-copy convex theorem. The replica extension below does not require it until the final Ising pairing specialization.

## 7. Static extension for arbitrary centered observables

There is also a static FKG proof of a stronger version of the general centered comparison. Let \(\mu\) be any finite FKG measure, without requiring global spin-flip symmetry. Let \(\sigma,\tau\) be independent with law \(\mu\), and give the product space the order which increases \(\sigma\) and decreases \(\tau\). The product measure is associated in this order: for two increasing product-space functions, their conditional covariance given \(\tau\) is nonnegative by association in \(\sigma\); their conditional means are both decreasing functions of \(\tau\), so their covariance is again nonnegative.

For arbitrary \(F\) and its linear oscillation majorant \(H\), put

\[
G=F(\sigma)-F(\tau),\qquad K=H(\sigma)-H(\tau).
\]

The functions \(K+G\) and \(K-G\) are increasing in the mixed order, because \(H\pm F\) is increasing in the original spin order. Replica exchange preserves the product law and sends both \(G,K\) to their negatives. Therefore \(A=(K+G)/2\) and \(B=(K-G)/2\) satisfy precisely the increasing-function and symmetric-B hypotheses used in (1.3)–(1.6). That proof gives

\[
\mathbb E\Phi(G)\le\mathbb E\Phi(K)
\]

for every finite convex \(\Phi\). Conditional Jensen, integrating over \(\tau\), also gives

\[
\mathbb E\Phi(F-\mathbb EF)\le\mathbb E\Phi(G).
\]

Consequently

\[
\boxed{
\mathbb E_\mu\Phi(F-\mathbb E_\mu F)
\le\mathbb E_{\mu\otimes\mu}\Phi(H(\sigma)-H(\tau)).
}
\tag{7.1}
\]

For the zero-field Ising measure, \(H\) is symmetric, so the right side is the convex expectation of a sum of two independent copies of \(H\). Taking the exponential recovers the squared mgf in (3.1). Taking an even power and using the ordinary pairing inequality on the disjoint union of two copies of the Ising graph gives

\[
\mathbb E(F-\mathbb EF)^{2m}
\le(2m-1)!!\,[2\operatorname{Var}H]^m.
\tag{7.2}
\]

The single-copy covariance bound (4.1) still gives the sharper second moment. This extension is not needed for the odd local-field application, whose stronger single-copy domination is the main result.
