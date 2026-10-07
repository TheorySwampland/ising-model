# Obstruction to a free-half-space comparison

Research date: 2026-10-08. This report tests whether the folded propagator \(L=S+T\) in [replica-localization.md](../work/replica-localization.md) can be bounded by the free single-layer propagator at its original coupling. The direct comparison is false, including at the actual three-dimensional critical coupling. The signed on-site rungs cannot simply be deleted to obtain an upper bound.

## Exact finite example

Take the folded graph \(H=\{(y,z):y,z\in\{0,1\}\}\), with its four nearest-neighbor edges. There are two copies, with spins \(\sigma_{y,z}\) and \(\tau_{y,z}\). Every intralayer coupling is \(\beta>0\), while the four on-site rungs have the precise straight-twist pattern

\[
h_{y,z}=\beta(-1)^y.
\]

This is the fold of the free \(2\times2\times2\) twist box. Let \(a=(0,0)\), \(b=(0,1)\), and \(t=\tanh\beta\). The folded same-layer correlation is

\[
L_\beta(a,b)
=\frac{t(1+t^2)(1+3t^2)}{1+2t^2+5t^4}.
\tag{1}
\]

The free single layer is a ferromagnetic four-cycle, giving

\[
G^\mathrm f_{H,\beta}(a,b)
=\frac{t+t^3}{1+t^4}.
\tag{2}
\]

Consequently,

\[
\boxed{
L_\beta(a,b)-G^\mathrm f_{H,\beta}(a,b)
=\frac{t^3(1-t^2)(1+t^2)(1-3t^2)}
{(1+t^4)(1+2t^2+5t^4)}>0,
\qquad 0<t<1/\sqrt3.
}
\tag{3}
\]

This interval contains \(\beta_c(\mathbb Z^3)\) rigorously: ferromagnetic domain comparison gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)=\operatorname{arctanh}(\sqrt2-1)<\operatorname{arctanh}(1/\sqrt3)\). No decimal estimate of the three-dimensional critical coupling is used.

## Enumeration certificate

For an edge subset \(F\) of the twelve-edge cube, write \(\partial F\) for its set of odd-degree vertices and \(\eta(F)\) for the product of its coupling signs. The high-temperature expansion gives

\[
P(t)=\sum_{\partial F=\varnothing}\eta(F)t^{|F|},
\qquad
N(t)=\sum_{\partial F=\{\sigma_a,\sigma_b\}}\eta(F)t^{|F|},
\qquad L_\beta(a,b)=N(t)/P(t).
\]

Each source sector has \(2^{12-8+1}=32\) subsets. The following table gives their positive and negative counts; omitted degrees have zero count.

| Sector | Degree | Positive count | Negative count | Signed coefficient |
| --- | ---: | ---: | ---: | ---: |
| \(P\) | 0 | 1 | 0 | 1 |
| \(P\) | 4 | 4 | 2 | 2 |
| \(P\) | 6 | 4 | 12 | -8 |
| \(P\) | 8 | 7 | 2 | 5 |
| \(N\) | 1 | 1 | 0 | 1 |
| \(N\) | 3 | 2 | 0 | 2 |
| \(N\) | 5 | 4 | 8 | -4 |
| \(N\) | 7 | 6 | 8 | -2 |
| \(N\) | 9 | 3 | 0 | 3 |

Thus

\[
\begin{aligned}
P(t)&=1+2t^4-8t^6+5t^8
=(1-t^2)^2(1+2t^2+5t^4),\\
N(t)&=t+2t^3-4t^5-2t^7+3t^9
=t(1-t^2)^2(1+t^2)(1+3t^2).
\end{aligned}
\]

The positive factor \((1-t^2)^2\) cancels, proving (1); the two paths of lengths one and three and the empty/full cycles prove (2). Algebraic subtraction proves (3). The independent agent `finite_obstruction` obtained the enumeration and checked it against a direct sum over all \(2^8\) spin configurations. The exact, reproducible enumeration is in [finite-halfspace-obstruction-check.py](../work/finite-halfspace-obstruction-check.py).

## Source scope

[Aizenman, Duminil-Copin, Tassion, and Warzel, *Emergent Planarity in two-dimensional Ising Models with finite-range Interactions*, Appendix A, Theorem A.1](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf) proves a reflection monotonicity inequality on the lattice and corresponding half-spaces. Its hypotheses include ferromagnetic couplings and the stated translation and reflection symmetries. It compares reflected endpoint positions within that model. It neither deletes signed rungs nor bounds the folded model by a free layer. The theorem therefore does not supply the missing comparison here.

## Consequence

The cube obstruction concerns the unit-constant comparison uniform over the actual finite folded boxes. The completed [tube extension](halfspace-tube-certificate.md) strengthens it: no finite comparison constant can work uniformly over those boxes at the critical coupling. It proves a strictly slower coordinate-spin decay on the frustrated tube than on the isolated ladder, with a nonzero overlap in the relevant spectral channel. A distinct estimate after the full transverse thermodynamic limit remains undecided.

The existing bulk product bound remains valid. A power improvement must retain information about the boundary sign change or prove a new comparison that survives it; replacing the folded measure by the original-coupling free layer is not such a proof.
