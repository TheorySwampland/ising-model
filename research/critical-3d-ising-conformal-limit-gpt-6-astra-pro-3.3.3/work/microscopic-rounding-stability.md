# Relative microscopic regularity and bounded rounding stability

Written 2026-10-06. This is a further consequence of the actual critical three-dimensional inputs already checked in [annealed-domain-mixing.md](annealed-domain-mixing.md). It converts the inherited additive two-point gradient estimate into a uniform, but weak, relative estimate. Combined with the new annealed theorem, it removes dependence on bounded choices of lattice rounding for any subsequently obtained separated four-point channel limit. It does not construct that limit, prove a scale ratio, or supply a special-conformal derivative identity.

**Subsequent sharpening, 2026-10-06.** [Adaptive spectral regularity](adaptive-spectral-regularity.md), with [independent review](review-adaptive-spectral-regularity.md), strengthens the relative exponent \(1/47\) in §§1–2 to every fixed \(0<\kappa<1/3\). The resulting transport budget is \(\|h\|_1=o(\|x\|_\infty^\kappa)\). Section 3's normalized four-point conclusion still concerns bounded rounding: the separate exterior source-change input has not acquired a polynomial rate.

## 1. Uniform relative one-step bound

Use the specified homogeneous critical nearest-neighbor free state, and put
\[
f(k)=G(ke_1),\qquad n=\|x\|_\infty.
\]
The primary inputs and their source locations are recorded in the annealed note, equations (13) and (U2)–(U3): MMS, \(c/k^2\le f(k)\le C/k\), log convexity of the positive axial spectrum, and
\[
|G(x\pm e_i)-G(x)|\le\frac{16}{n}f(\lfloor n/4\rfloor).
\tag{1}
\]
The additive estimate was already proved in the read-only [two-point regularity note](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md), blob feeed3f71dea7f89689c7b3020a0ed07681ef4dd. The new deduction here also uses the global critical lower bound and log convexity; it does not simply read a relative bound into that older additive statement.

**Proposition.** For \(n\ge2\), uniformly in direction and the coordinate step,
\[
\boxed{
\left|\frac{G(x\pm e_i)}{G(x)}-1\right|
\le C n^{-1/47}.
}
\tag{2}
\]

**Proof.** MMS and \(\|x\|_1\le3n\) give \(G(x)\ge f(3n)>0\). Dividing (1) therefore leaves the ratio
\[
\frac{16}{n}\frac{f(\lfloor n/4\rfloor)}{f(3n)}.
\tag{3}
\]
For \(n\ge16\), put \(\ell=\lfloor n/8\rfloor\). Then
\[
\frac n{16}\le\ell\le\frac n8,\qquad
\lfloor n/4\rfloor\ge2\ell,\qquad 3n\le48\ell.
\]
Since \(f\) decreases, the ratio in (3) is at most \(f(2\ell)/f(48\ell)\). Let \(\theta=1/47\), so
\[
2\ell=(1-\theta)\ell+\theta(48\ell).
\]
Log convexity and the two-sided critical bounds imply
\[
\frac{f(2\ell)}{f(48\ell)}
\le f(\ell)^{1-\theta}f(48\ell)^{\theta-1}
\le C\ell^{1-\theta}.
\tag{4}
\]
The factor with exponent \(\theta-1<0\) uses the lower bound; this direction is required. Combining (3)–(4) proves (2). The finitely many remaining distances are absorbed into the constant; the denominator is positive at every fixed site. \(\square\)

The exponent is a convenient value, not an optimal regularity exponent. In particular (2) is much weaker than a relative derivative of order \(1/n\).

## 2. Controlled microscopic translations

There exist constants \(C,n_0\) such that, for \(n\ge n_0\) and \(h\in\mathbb Z^3\) with \(\|h\|_1\le n/2\),
\[
\boxed{
|\log G(x+h)-\log G(x)|
\le C\|h\|_1 n^{-1/47}.
}
\tag{5}
\]
Indeed, a shortest coordinate path has \(\|h\|_1\) steps and remains at norm at least \(n/2\). For sufficiently large \(n\), (2) bounds every successive relative change by at most \(1/2\). The inequality \(|\log(1+t)|\le2|t|\) on that interval and telescoping prove (5).

Consequently, if \(\|h\|_1=o(n^{1/47})\), then \(G(x+h)/G(x)\to1\), uniformly under that budget. Fixed bounded lattice rounding is included. This is not a claim for every \(h=o(n)\), a scale-independent doubling estimate, or a pure-power asymptotic.

## 3. Rounding stability of the normalized four-point channel

Let
\[
p(x_1,x_2;x_3,x_4)
=-\frac{U_4(x_1,x_2,x_3,x_4)}
 {2G(x_1-x_2)G(x_3-x_4)}\in[0,1]
\]
in the same critical state. Fix \(K<\infty\). For distinct configurations with
\[
R=\min_{i\ne j}\|x_i-x_j\|_\infty\longrightarrow\infty,
\qquad \|h_i\|_\infty\le K,
\]
one has the unconditional uniform conclusion
\[
\boxed{
|p(x_1+h_1,x_2+h_2;x_3+h_3,x_4+h_4)
 -p(x_1,x_2;x_3,x_4)|\longrightarrow0.
}
\tag{6}
\]

To prove this, change the four endpoints one at a time. Translate the currently moved source to the origin. Its initial and final positions lie in one fixed window, while its partner and the opposite pair are at distances at least \(R-O(K)\). Equations (10) and (U7) of the annealed note, followed by Panis's fixed-window source change, give a vanishing bound uniform in all these configurations. If the moved source belongs to the second pair, interchange the two independent currents: the normalized cumulant and the connection channel are invariant under exchange of the two pairs. A four-term triangle inequality gives (6). All intermediate source tuples remain distinct for large \(R\).

In particular, let \(x_1,\ldots,x_4\) range over a compact set of separated continuum configurations. Two mesh representatives that differ by at most a fixed number of lattice steps give two channel functions whose supremum difference tends to zero as \(a\downarrow0\). Thus any subsequential limit obtained with one such rounding agrees with that obtained with another along the same meshes. Existence, uniqueness across different mesh subsequences, regularity of the limiting channel, and general approaching lattice sequences are not established by this statement.

The two-point factors have the stronger relative bound (5) under bounded rounding. Combining those statements is useful when verifying a later scaling-limit construction. It does not provide a uniform bound on every differently paired four-point normalization ratio, and no such bound is needed for (6).

## 4. Relation to the conformal task

Both (2) and (6) concern microscopic changes inside a fixed or expressly controlled lattice budget. A finite conformal motion is macroscopic. Dividing (2) by the mesh loses the displayed power; (6) has no prescribed first-order rate. The [weak Ward lemma](first-order-conformal-gap.md) offers a separate route to derivative identification once a channel limit exists, but still leaves its signed special-conformal cancellation unproved.
