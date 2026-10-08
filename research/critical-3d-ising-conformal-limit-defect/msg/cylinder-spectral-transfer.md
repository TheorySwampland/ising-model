# Endpoint mass of the actual segment spectrum

Research date: 2026-10-08. Baseline: `d016d92b98a7ca4e46c0c8aaea468c94c577a359`. The existing actual segment free-energy and ratio estimates imply a polynomial lower bound on the infinite-width segment spectral mass near its endpoint. The proof uses the canonical segment measure directly; it does not pass a finite-cylinder top atom through the width limit.

## Established input

Use the literal one-step translation of a length-\(N\) straight twist segment from [line-shift.md](../work/line-shift.md):

\[
H_N=\mu_\eta\prod_{k=1}^{N}Q(k),\qquad
H_0=1,\qquad
H_N=\int_{(0,1]}\lambda^N\,d\nu(\lambda).
\tag{1}
\]

Here \(\nu\) is the already established probability measure of the **actual canonical infinite-width model**. It is the segment-shift measure, not the centered bond-energy or vector measure. Set

\[
b=8\beta_c^2K_{\rm IR}^2>0.
\tag{2}
\]

The [periodic shape theorem](../work/periodic-shape-cost.md), equations (2) and (22), proves

\[
H_N\ge e^{-2b}N^{-b},\qquad
-\log\frac{H_{N+1}}{H_N}\le\frac bN,
\qquad N\ge1.
\tag{3}
\]

These are adopted actual-model estimates. The second follows there from the positive endpoint interaction and its inverse-square upper bound. No preceding proof is rerun here.

## Polynomial endpoint mass

Define the positive constant

\[
c_b=\frac{e^{-2b}}{2(2b+1)^b}.
\tag{4}
\]

**Proposition.** For every \(0<\varepsilon\le1\),

\[
\boxed{\qquad
\nu([1-\varepsilon,1])\ge c_b\varepsilon^b.
\qquad}
\tag{5}
\]

**Proof.** For an integer \(N\ge1\), tilt the actual spectral measure by its \(N\)-th moment:

\[
d\nu_N(\lambda)=\frac{\lambda^N}{H_N}\,d\nu(\lambda).
\tag{6}
\]

This is a probability measure. Writing \(r_N=H_{N+1}/H_N\), (3) gives

\[
\mathbb E_{\nu_N}(1-\lambda)
=1-r_N
\le1-e^{-b/N}\le\frac bN.
\tag{7}
\]

Choose \(N=\lceil2b/\varepsilon\rceil\). Markov's inequality yields

\[
\nu_N([1-\varepsilon,1])
\ge1-\frac{b}{N\varepsilon}\ge\frac12.
\tag{8}
\]

Since \(\lambda^N\le1\), undoing the tilt gives

\[
\nu([1-\varepsilon,1])
\ge\int_{[1-\varepsilon,1]}\lambda^N\,d\nu
=H_N\nu_N([1-\varepsilon,1])
\ge\frac12e^{-2b}N^{-b}.
\]

Finally \(N\le(2b+1)/\varepsilon\) for \(\varepsilon\le1\), proving (5). The endpoint \(\varepsilon=1\) is included; the measure in (1) is supported on \((0,1]\). \(\square\)

The ratio input is useful here. A direct subtraction of the contribution below \(1-\varepsilon\) from a single polynomial moment lower bound would generally introduce an unnecessary logarithmic scale. The tilted-measure argument places a definite fraction of the known moment inside the desired interval.

## Transfer energy and inverse moment

Let \(\widehat\nu\) be the pushforward of \(\nu\) by \(E=-\log\lambda\). It is supported on \([0,\infty)\), with a possible atom at zero. For \(0<\varepsilon\le1\),

\[
\begin{aligned}
\widehat\nu([0,\varepsilon])
&=\nu([e^{-\varepsilon},1])\\
&\ge c_b(1-e^{-\varepsilon})^b
\ge2^{-b}c_b\varepsilon^b.
\end{aligned}
\tag{9}
\]

There is also an unconditional inverse-moment consequence. For every \(\alpha\ge b\),

\[
\boxed{\qquad
\int_{(0,1]}(1-\lambda)^{-\alpha}\,d\nu(\lambda)=\infty,
\qquad
\int_{[0,\infty)}E^{-\alpha}\,d\widehat\nu(E)=\infty.
\qquad}
\tag{10}
\]

The integrands are defined as \(+\infty\) at their zero denominators. To prove the first assertion, use Tonelli's layer-cake formula near zero with \(X=1-\lambda\). Its lower bound is

\[
\alpha\int_0^1
\varepsilon^{-\alpha-1}
\nu([1-\varepsilon,1])\,d\varepsilon
\ge\alpha c_b\int_0^1
\varepsilon^{b-\alpha-1}\,d\varepsilon=\infty.
\]

The same argument with (9) gives the second assertion. Both conclusions include the possibility that the divergence is already caused by an atom at the endpoint.

## Scope and review

The endpoint mass in (5) is strictly quantitative for the actual infinite-width segment measure. It strengthens the statement that its support reaches one. It does not prove an atom at one, a positive limit of \(H_N\), a sharp power law, or a lower tail bound for the native vector or centered energy spectral measure. The exponent \(b\) is an upper-control exponent from the available comparison constant, not an asserted critical spectral exponent.

The new cylinder Perron estimates motivated checking this endpoint interface, but are not needed in the proof: the established canonical segment bounds (3) are stronger than a transfer through the unspecified boundary modulus for this purpose. Thus no width/length interchange or growing-observation identification is hidden in the argument.

The result is now preserved canonically in [segment-spectral-endpoint.md](../work/segment-spectral-endpoint.md). The coordinating lattice-response author independently reconstructed the tilted-measure proof and constant in (5). The complete source and canonical files then passed the [independent written review](segment-spectral-endpoint-review.md), including the adopted actual-model estimates and both Tonelli consequences. No navigation or commit was made by this branch.
