# Independent review of the component-likelihood low-moment budget

Research date: 2026-10-08. Unit: Ising 3.3.1. Reviewer:
`survey_geometry`, independently of the coordinating author.

**Verdict: PASS for (LM1)–(LM18), with the scope stated in the final
author manuscript.** The complete final [proof](component-likelihood-low-moment-budget.md)
was read back after its fixed-profile clarification. This review binds
to SHA256
`6a658e8b6f2cfc53ad39d115ee8dbe072f2d6bcbbb7eefa1921a2b4aac388b54`,
Git blob `3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555`.
The review independently reconstructs the finite current algebra,
tree comparison, critical support-family estimates and ordered limits.
It does not certify a global likelihood moment or entropy estimate.

## Source law, path entropy and tree comparison

The normalized current partition convention in (LM1) is correct.
Mixing the ordered source endpoints cancels their conditional current
normalizer \(G_H(a,b)\). On a complete component record \(C=S\), all
crossing currents vanish and both exterior currents are sourceless.
Thus both laws have exactly the same factor

\[
\frac{Z_{H\setminus S}^2}{Z_H^2},
\]

with the original \(C_{uv}\) or \(V_p\) retained. Diagonal plane pairs
have empty parity boundary but retain their root. The likelihood in
(LM2) is the density of the positive-contact bulk **submeasure**, not
the probability law conditioned on contact. No contact-probability
denominator is introduced.

For (LM3), a vacuum current on a tree has even occupation on every
edge. The two-current total even/even mass is \(\cosh^2\beta\), while
the positive-support mass is \(\cosh^2\beta-1=\sinh^2\beta\).
Independence across edges gives the whole-path reference probability

\[
Q_p(C=H)=\tanh(\beta)^{2\ell}.
\]

The endpoint-sourced current is odd on every edge, so its component
is the entire path surely. The likelihood, entropy and \(q\)-moment
in (LM3) follow exactly. The partition numerator for this record is
one, but its exterior ratio is \(Z_H^{-2}\), as stated. Full-current
records and their total currents retain distinct parity boundaries;
their singularity indeed prevents a finite entropy upper bound by
data processing. This finite-path example is not substituted for the
actual critical cubic geometry later in the manuscript.

For nonuniform positive tree couplings, the sourced path edges have
weight \(\sinh\beta_e\cosh\beta_e\), and every other edge must have
positive even/even support, of weight \(\sinh^2\beta_e\). This proves
(LM4) with the weighted tree distance

\[
d(a,b)=\sum_{e\in[a,b]}\log\coth\beta_e.
\]

An empty marked path gives \(W_S(a,a)=W_0\), so repeated labels cause
no exceptional factor. Pruning to the minimal connecting subtree and
suppressing degree-two vertices proves the stated four-point property,
also for coincident marks. Exponentiation and the two alternative
pairings give the pointwise two-term inequality. Summing over all
ordered endpoint pairs yields exactly \(2A_{up}A_{vp}\), with no
omitted diagonal or unordered-pair factor. In (LM5) the ratio is

\[
\frac{2r^d}{1+r^d}\longrightarrow2,
\]

which verifies the sharpness assertion. At an articulation vertex the
connected records factor over branches; branch parities give the
single-port equality even if an individual branch contains cycles.
That observation does not extend the multiport theorem to arbitrary
cyclic supports. The normalized version (LM7) has the correct original
normalizers, and the final text correctly declines to divide when a
mixed normalizer vanishes.

## Actual critical family and geometric source sum

The final source hypothesis now explicitly uses two fixed nonzero
nonnegative smooth profiles \(u,v\), sampled as \(u(x/R),v(x/R)\), in
the prescribed opposite blocks. This matters: merely bounded,
nonzero arrays allowed to vary arbitrarily with \(R\) would not imply
the lower bound for \(C_{uv}\). The final hypothesis is exactly the
one used by the inherited spatial input.

The selected-scale estimate \((R+1)^2h_R\ge c\sqrt{R+1}\) gives

\[
h_R\ge cR^{-3/2},\qquad C_{uv}\ge cR^6h_R.
\]

The fixed larger patch in (LM8) is legitimate. The selected base patch
has variance at most \(CR^4h_R\); a bounded number, depending on fixed
\(L\), of its translates covers \(\Pi_{\lceil LR\rceil}\). Positivity
and the ordinary \(L^2\) triangle inequality give variance at most
\(C_LR^4h_R\) on that larger patch. Translation is used in the original
infinite state, not on a punctured graph. The finite-volume comparisons
then follow on a sufficiently late outer-box tail at each fixed \(R\).

A straight support is specified by its two transverse coordinates and
two interval endpoints, each ranging over \(O_K(R)\) integers. Thus
there are at most \(C_KR^4\) different supports. Any one intersecting
both fixed opposite blocks has length at least \(cR\) and at most
\(C_KR\). It crosses the plane exactly once, and \(L\ge K\) ensures
the intersection lies in the queried patch. Empty families and
zero-source contributions require no division.

On a fixed line, every nonzero \(u\)-coordinate is to the right of
every nonzero \(v\)-coordinate. Thus \(r^{d(a,b)}=r^{a-b}\) and the
source sum factorizes exactly as in (LM10). For interval endpoints
\(A<B\), the separate sums are bounded by

\[
\sum_a u_a r^a\le\frac{\|u\|_\infty r^B}{1-r^{-1}},
\qquad
\sum_b v_b r^{-b}\le\frac{\|v\|_\infty r^{-A}}{1-r^{-1}}.
\]

Their product has no factor \(R^2\). Together with \(A_p=W_0\), it
proves (LM11), uniformly over the whole straight-support family.

## The boundary-even subseries and every power in the moment bound

In a single sourceless-current partition, choose arbitrary sourceless
internal and exterior currents and independently give each crossing
edge any nonnegative even occupation. In particular **zero occupation
is included**. These choices preserve empty parity at every vertex,
and restriction to the three edge classes uniquely recovers them.
Consequently there is no overcounting and no current-color factor in
(LM12): each crossing edge contributes precisely \(\cosh\beta_c\).

A straight path with \(\ell+1\) vertices and its full ambient collar
has crossing-edge count

\[
6(\ell+1)-2\ell=4\ell+6.
\]

Its internal normalized partition is \(\cosh(\beta_c)^\ell\), so
squaring the partition comparison gives (LM13). The fixed residual
factor \(\cosh(\beta_c)^{-12}=(1-t^2)^6\) may be absorbed into the
constant. This is a denominator lower bound and therefore an exterior
ratio upper bound, consistent with the opposite inequality used in
the peer's high-moment calculation.

Before dropping that harmless fixed factor, the atom probability is
bounded by

\[
CR^{-6}h_R^{-1}(1-t^2)^6
       [t(1-t^2)^4]^\ell.
\]

Using \(h_R^{-1}\le CR^{3/2}\) gives the exact \(R^{-9/2}\) in
(LM14). Multiplication by \(L_{uv}^{q-1}\le
C_{q,L}R^{-2(q-1)}t^{-(q-1)\ell}\) gives

\[
R^{-9/2-2(q-1)}=R^{-2q-5/2},
\qquad [t^{2-q}(1-t^2)^4]^\ell.
\]

Here the exact identity is
\(E_{Q_p}[L_{uv}^q;C=S]=Q_{uv}(C=S)L_{uv}(S)^{q-1}\).
Zero-density atoms contribute zero also at \(q=1\).

The logarithm of the exponential base is

\[
(2-q)\log t+4\log(1-t^2).
\]

It is nonpositive exactly up to the displayed \(q_{\rm lo}>2\).
For \(1\le q\le q_{\rm lo}\), summing over \(O_K(R^4)\) atoms and
using \(\ell\ge cR\) proves the power \(R^{3/2-2q}\) in (LM16).
At the endpoint the exponential is one, but
\(3/2-2q_{\rm lo}< -5/2\), so the conclusion still holds. For \(q=2\),
the polynomial bound \(O(R^{-5/2})\) is valid, with an additional
decaying exponential available.

Finally \(\log_+L_{uv}(S)\le C_L+\ell\log r\le C_{L,K}R\).
The atom probability, the \(R^4\) count and this factor give exactly
\(R^{-9/2+4+1}=R^{1/2}\) in (LM17). Its exponential base is strictly
less than one.

## Limits, high moments and the remaining gap

For each fixed \(R,L,K\), one sufficiently large outer box contains
the entire family and all its collars. The family is finite. The
normalizers converge through the genuine free-box exhaustion, and
each complete finite support is determined by its internal and
crossing edges. The inherited closed-record passage therefore applies
before taking \(R\) along the selected sequence. No convergence rate
uniform in \(R\), and no global likelihood UI, is used in this passage.

Writing \(\log\sinh\beta_c=\log\cosh\beta_c-\log\coth\beta_c\)
independently gives

\[
q_{\rm hi}-q_{\rm lo}
=\frac{10(\beta_c-\log\cosh\beta_c)}{\log\coth\beta_c}>0.
\]

Thus the new low-moment interval does not conflict with the existing
high-\(q\) divergence. Neither threshold is asserted optimal, and no
claim is made in the intervening interval.

For provenance, this review directly read the peer component-likelihood
section (53)–(61) and its full appended review at blobs
`f858933975587f6cb144c791107958c9fa82beb7` and
`cec1d3abc5c4b4ddca5fba64c9b3373345f14598`, with their cached blob
identities checked. The selected-scale (5)–(7) input and covariance-flow
(74)–(79), blob `b3a403900caa68a4424fabf44e63fd845711e4ca`, were also
read and the short constant calculations reconstructed. No complete
historical-chain re-audit, numerical critical-temperature value or
repeated numeric search is claimed or needed.

The proven budget concerns the entire specified **straight** support
family in the actual critical graph. Branched, bent and cyclic
supports, their total likelihood entropy, and global low moments are
not controlled. The tree port inequality also leaves an averaged
product of mixed likelihoods to estimate. These distinctions are
preserved in the final proof; neither bulk uniform integrability nor
the original non-Gaussian scaling-limit objective is declared closed.
