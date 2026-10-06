# Independent review of adaptive spectral regularity

Reviewed 2026-10-06. Read the complete [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), including the final domain and growing-radius clarifications. Reviewed SHA-256: `3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d`.

**Verdict:** the adjustable additive-gradient lemma, the uniform relative-gradient estimate, and the uniform rooted bridge estimate are correct for every fixed \(0<\kappa<1/3\), under the stated actual homogeneous critical nearest-neighbor free-state inputs. The extension to complete rooted records and growing observation balls has the asserted quantifiers. No mandatory mathematical correction remains. The endpoint \(\kappa=1/3\) and a first-order Ward cancellation are not proved.

## 1. Spectral input and the adjustable cutoff

The necessary positive measure is the axial measure for the finite transverse test
\((\delta_0+\delta_{x_\perp})/\sqrt2\), whose quadratic covariance is
\(w_j=f(j)+G((j,x_\perp))\). If the two sites coincide, the weight is twice the one-site measure. No general transverse \(\ell^2\)-mass estimate is needed. These are the same primary inputs already checked in [the uniform-bridge review](review-uniform-bridge-escape.md): ADC v4, Proposition 5.3, (5.16)–(5.17), and the transfer-operator positivity in Appendix A.3. The underlying additive reflection mechanism is correctly attributed to the earlier peer note, blob `feeed3f71dea7f89689c7b3020a0ed07681ef4dd`.

For \(0\le h<j\),
\[
e^{-jt}(1-e^{-t})
\le e^{-ht}\sup_{u\ge0}\{u e^{-(j-h)u}\}
=\frac{e^{-ht}}{e(j-h)}.
\]
MMS makes both \(v_j\) and \(f(j)\) nonincreasing, so
\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}
\le\frac{2f(h)}{e(j-h)}.
\]
The comparison \(v_h\le f(h)\) remains valid even when a transverse coordinate is larger than \(h\), since the maximal-coordinate MMS upper bound is then still no larger than \(f(h)\).

The buffer \(a<a'<1\) is essential and sufficient. For \(j=n-1\), the inequality \(a'(n-1)\ge an\) holds once \(n\ge a'/(a'-a)\); it then implies the required floor inequality. The index \(j=n\) is easier. Also \(j-\lfloor a'j\rfloor\ge(1-a')j\), so for \(n\ge2\) this denominator is bounded below by a fixed multiple of \(n\). Thus both consecutive axial differences are controlled by \(C_a n^{-1}f(\lfloor an\rfloor)\), with constants depending only on the fixed cutoff.

## 2. All coordinate directions

Write \(x_1=n=\|x\|_\infty\ge0\), after cubic symmetry. Reflection across
\(y_1+y_i=n+x_i\) sends \(x+e_i\) to \(x-e_1\). Reflection across
\(y_1-y_i=n-x_i\) sends \(x+e_1\) to \(x+e_i\). In each case the origin and the nearer reflected point are on the same side. Both offsets are nonnegative integers; at a zero offset, ordinary reflection symmetry gives equality. This proves exactly
\[
G(x-e_1)\ge G(x+e_i)\ge G(x+e_1).
\]
Coordinate monotonicity puts \(G(x)\) in the same bracket. Applying the argument after reflecting coordinate \(i\) covers \(x-e_i\), including maximal-coordinate ties and vanishing transverse coordinates. There is no unproved tangential derivative estimate hidden in Lemma 1.

These fixed inequalities can first be proved for \(\beta<\beta_c\), with constants independent of the temperature, and passed to each critical free correlation. The critical upper and lower power envelopes are applied only after this passage. The argument does not need a limiting spectral measure or a finite-volume-uniform bridge estimate.

## 3. Integer interpolation and relative gradient

The interpolation sites \(\ell=\lfloor\lambda L\rfloor\), \(A=\lfloor aL\rfloor\), and \(B=\lceil bL\rceil\) are integers with \(0<\ell<A<B\) for sufficiently large \(L\). Hölder at the exact weight
\(\theta_L=(A-\ell)/(B-\ell)\) therefore gives
\[
\frac{f(A)}{f(B)}
\le \left(\frac{f(\ell)}{f(B)}\right)^{1-\theta_L}
\le \left(CB^2/\ell\right)^{1-\theta_L}.
\]
The numerator uses the critical upper bound and the denominator the lower bound. Since \(\ell,B\asymp L\), this is uniformly \(O(L^{1-\theta_L})\), and the slack to a fixed \(\theta_*\) controls integer rounding.

For the relative gradient, \(G(x)\ge f(\|x\|_1)\ge f(3n)\). Choosing fixed parameters with
\[
\kappa<\theta_*<(a-\lambda)/(3-\lambda)
\]
leaves \(n^{-1}n^{1-\theta_*}\), as claimed. Such parameters exist for every \(\kappa<1/3\). They are fixed before sites or scales vary.

Along a coordinate path of length at most \(n/2\), every anchor has norm at least \(n/2\), so its relative jump is eventually at most \(1/2\). The inequality \(|\log(1+t)|\le2|t|\) gives the stated logarithmic transport bound. Its uniform ratio corollary applies to a fixed deterministic budget \(b(n)=o(n^\kappa)\); it does not apply to all \(o(n)\) displacements.

## 4. Comparable source distances

In this branch \(m\le M\le Km\), where \(K\) is fixed. Applying log convexity separately at \(m\) and \(M\), with the same positive integer endpoints \(\ell,B\), correctly gives
\[
q\le f(\ell)^{2-S}f(B)^{S-1},
\qquad
S=\frac{m+M-2\ell}{3(m+M)-\ell}.
\]
Here \(0<S<1\), so the exponent of \(f(B)\) is negative: using its lower bound is necessary. Since \(\ell\asymp_\lambda m\) and \(B\asymp_Km\), the net power is precisely
\[
m^{-(2-S)+2(1-S)}=m^{-S}.
\]

For \(r=M/m\) and \(t=\ell/m\), differentiation of
\(F(r,t)=(1+r-2t)/(3(1+r)-t)\) gives
\[
\partial_rF=\frac{5t}{[3(1+r)-t]^2}\ge0,\qquad
\partial_tF=-\frac{5(1+r)}{[3(1+r)-t]^2}<0.
\]
Consequently \(S\ge(2-2\lambda)/(6-\lambda)\) for all \(r\ge1\), and this lower bound tends to \(1/3\) as \(\lambda\downarrow0\). The bound is independent of \(K\); only its multiplicative constant later depends on the chosen fixed \(K\). Retaining both numerator distances is what avoids the earlier loss for unbalanced configurations inside this branch.

## 5. Distant source distances

A shortest coordinate-monotone path from \(t\) to \(t-s\) has at most \(3m\) edges. Every partial displacement has each coordinate between zero and the corresponding coordinate of \(s\), so its infinity norm is at most \(m\). Thus the path stays at radius at least \(M-m\), not merely \(M-3m\). This checks the geometric factor in (15).

For \(M\ge Km\), the adjustable gradient bound at every anchor yields the same numerator \(f(\lfloor a(1-1/K)M\rfloor)\). Furthermore
\[
\|t-s\|_1\le3(M+m)\le3(1+1/K)M,
\]
so the denominator is bounded below by the stated ceiling-indexed axial correlation. Writing
\[
q=G(s)\frac{G(t)}{G(t-s)}
\le G(s)\left(1+\frac{|G(t)-G(t-s)|}{G(t-s)}\right)
\]
and using \(G(s)\le C/m\) cancels the path length before interpolation. This cancellation is indispensable.

For every fixed \(\kappa<1/3\), choose \(K\) large enough, then \(a<1\) sufficiently close to one, and \(\lambda'>0\) sufficiently small. The limit available in this branch is
\[
\frac{1-1/K}{3(1+1/K)}\longrightarrow\frac13.
\]
The strict inequality (17) therefore has fixed solutions, and an intermediate exponent again absorbs rounding. The resulting \(C(m^{-1}+M^{-\kappa})\) is bounded by \(C'm^{-\kappa}\). The parameters here need not match the comparable branch. For bounded \(m\), GKS gives \(q\le1\) uniformly even when \(M\) is arbitrarily large; thus “bounded scales” does not incorrectly mean only finitely many source configurations.

## 6. Source records and growing windows

Equations (19)–(21) substitute a stronger pointwise bound into previously proved exact couplings. There is no new exchange of a growing random hole with infinite volume. For a whole observation ball, the event that the distinguished source component enters the ball forces a first hit of its inner boundary, with \(O(r^2)\) possible vertices. This gives the surface-sized bound in (20), rather than a volume cost.

With \(0<\alpha<1/6\), choose \(2\alpha<\kappa<1/3\) and \(r=\lfloor m^\alpha\rfloor\). Then \(m-r\asymp m\), and the right side is \(O(m^{2\alpha-\kappa})\to0\). The final file explicitly imposes \(\alpha>0\), so the declared growing radius is eventually at least one.

The annulus comparison is uniform over all outer radii because it is determined by the complete single-current record rooted at the inner boundary. This is distinct from controlling every edge in that larger outer ball. Adding another independent current can cross the reference component's zero boundary, so no four-source union conclusion follows from rooted-record equality alone.

The separate exterior source-change error \(\varepsilon_W(ur,vr)\) remains in (22). Improved escape does not turn inner-window vacuum comparison into a quantitative Panis comparison on the whole exterior with a shared far source. Nor do these positive bounds establish the signed special-conformal cancellation.

The small opening domain clarification and the positive-radius clarification were reread in the final version. No finite regression test was used to certify these critical, uniform analytic estimates.

