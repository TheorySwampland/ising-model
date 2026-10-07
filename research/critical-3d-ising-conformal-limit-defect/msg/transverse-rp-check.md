# Transverse reflection positivity fails for the actual twist

Research date: 2026-10-08. This is a targeted calculation for the actual straight twist, with negative bonds from \((x,0,z)\) to \((x,1,z)\) precisely when \(x\ge1\). It checks a proposed transverse positivity mechanism; it does not repeat the longitudinal spectral or boundary argument.

## Actual-state witness

Write \(\beta=\beta_c\), \(c=\cosh(2\beta)\), \(s=\sinh(2\beta)\), and use the unique signed state \(\mu_\eta\) of [the thermodynamic note](../work/thermodynamic-limit.md). Define

\[
b=\sigma_{(0,0,0)}\sigma_{(0,1,0)},\qquad
b'=\sigma_{(1,0,0)}\sigma_{(1,1,0)},\qquad
P_4=bb'.
\]

The compensated reflection is

\[
r_x(x,y,z)=(1-x,y,z),\qquad
(T_x\sigma)_{(x,y,z)}=g_y\sigma_{(1-x,y,z)},\qquad
g_y=\begin{cases}+1,&y\le0,\\-1,&y\ge1.\end{cases}
\]

For real observables put \(\Theta F=F\circ T_x\). The established square symmetry gives \(\mu_\eta\circ\Theta=\mu_\eta\), while direct substitution gives

\[
\Theta b=-b',\qquad b\Theta b=-P_4.
\]

The exact contact identity in [the vector energy note](../work/vector-energy-bound.md), equation (8), is \(\mu_\eta(P_4)=0\). Set \(a=\mu_\eta(b)=\mu_\eta(\Theta b)\). Then the centered observable \(f=b-a\), supported entirely in the left reflection half-space and even under global spin flip, satisfies

\[
\boxed{\quad \mu_\eta(f\Theta f)=-a^2.\quad}
\tag{1}
\]

This is strictly negative. Indeed, the elementary left-bond flip is \(Q_-=e^{-2\beta b}=c-sb\), so \(q=c-sa\). The proved [segment-shift estimate](../work/line-shift.md), equation (4), gives

\[
q\le1-\delta_\beta^2,
\qquad \delta_\beta=(1-e^{-2\beta})\tanh\beta>0.
\]

Consequently

\[
a=\frac{c-q}{s}
\ge\tanh\beta+\frac{\delta_\beta^2}{s}>0,
\qquad
\mu_\eta(f\Theta f)
\le-\left(\tanh\beta+\frac{\delta_\beta^2}{s}\right)^2<0.
\tag{2}
\]

The segment estimate is used only to establish the actual-state local mean's strict positivity. No identity between segment and vector spectral measures is assumed.

Equivalently, the centered deformation-ratio test \(F=Q_--q\) has

\[
\boxed{\quad\mu_\eta(F\Theta F)=-(c-q)^2<0.\quad}
\tag{3}
\]

Thus restricting to spin-even observables, subtracting the mean, or using the actual bond-flip ratio does not restore this transverse reflection positivity. The gauge lift of this spatial reflection is unique up to a global spin flip on the connected cubic lattice; both choices agree on the even witness, so the violation is independent of that choice.

## Relation to the actual vector

In the normalization of [the vector note](../work/vector-response.md),

\[
V_x=\frac{s}{2q}(b+b')
=\frac{s}{2q}(f-\Theta f).
\tag{4}
\]

The explicit failing reflection pair is therefore the local pair whose antisymmetric difference produces the actual vector component. It is not a remote observable introduced solely to find a bad eigenvalue. One also checks

\[
\mu_\eta\bigl((f-\Theta f)^2\bigr)
=2(1-a^2)-2(-a^2)=2,
\]

which reproduces \(\mu_\eta(V_x^2)=s^2/(2q^2)\). The negative transverse reflection form is fully consistent with the positive longitudinal covariance and its spectral measure. These are different reflections.

The other coordinate reflection fails in the same local fashion. For \(r_y(x,y,z)=(x,1-y,z)\), no gauge factor is needed. Take \(b_y=\sigma_{(0,0,0)}\sigma_{(1,0,0)}\) in the lower half-space. Its reflected partner is the top horizontal bond, so \(b_y\Theta_yb_y=P_4\). The common signed bond mean is again \(a\), and

\[
\mu_\eta\bigl((b_y-a)\Theta_y(b_y-a)\bigr)=-a^2<0.
\tag{5}
\]

## Free plaquette calculation

The obstruction is already present on the free four-cycle with exactly the same single negative right bond. Put \(t=\tanh\beta\). Its partition function and left-bond mean are

\[
Z_\square=16\cosh^4\beta\,(1-t^4),\qquad
a_\square=\frac{t-t^3}{1-t^4}
=\frac{t}{1+t^2}=\frac12\tanh(2\beta)>0.
\]

The high-temperature expansion for \(P_4\) has two opposite-edge matchings with weights \(+t^2\) and \(-t^2\), so \(\langle P_4\rangle_\square=0\). Therefore

\[
\left\langle(b-a_\square)\Theta(b-a_\square)\right\rangle_\square
=-\frac{t^2}{(1+t^2)^2}<0
\qquad(\beta>0).
\tag{6}
\]

No infinite-volume input is needed for (6). Conversely, (6) alone would not establish failure for the infinite state; equations (1)–(3) supply that stronger statement using the actual-state dependencies. The isolated plaquette has \(q_\square=(1+t^4)/(1-t^4)>1\), so it shares the reflection violation, not the infinite-line estimate \(q<1\).

## Free box and strip mechanism

There is also a direct negative witness on every finite free box symmetric under \(x\mapsto1-x\), as soon as its reflection interface contains sites both below and above the seam. This includes every finite longitudinal segment of a square transverse strip containing the twist plaquette.

Let \(N\) be the number of sites in the left half, \(B\) its boundary sites at \(x=0\), and \(H_-(\sigma)\) the dimensionless sum of all interactions wholly in that half. After reflecting and gauging the right variables to a left-half copy \(\tau\), the Gibbs weight is

\[
\exp\left(H_-(\sigma)+H_-(\tau)
+\beta\sum_{u\in B}g_{y_u}\sigma_u\tau_u\right).
\tag{7}
\]

Although every original crossing \(x\)-bond is positive, gauge compensation makes its reflected-pair kernel negative-coupling above the seam. Choose \(u=(0,0,z_0)\), \(v=(0,1,z_0)\), and the concrete left-half observable

\[
h(\sigma)=e^{-H_-(\sigma)}\sigma_u\sigma_v.
\]

It is spin-even. Its two factors cancel the two side weights in (7). Summing independently at the interface gives

\[
\boxed{\quad
\langle h\Theta h\rangle_\Lambda
=-\frac{2^{2(N-|B|)}(4\sinh\beta)^2
(4\cosh\beta)^{|B|-2}}{Z_\Lambda}<0.
\quad}
\tag{8}
\]

Here the numerator is the positive magnitude with an overall minus sign; the two selected sites have opposite \(g_y\). This witness depends on the whole finite left half. It proves failure on each free box or finite strip without requiring a separate local-mean inequality there. The local two-spin witness (1) is preferable for the infinite state.

The tensor-product kernel in (7) does have positive character eigenvalues when the character contains an even number of upper-interface spins, and negative ones for an odd number. Thus a density-compensated, specially projected linear subspace can be made positive. It is not the ordinary half-space observable algebra, and it excludes precisely the mixed upper/lower bond character used in (8). No useful reflection-positive subalgebra containing the actual vector's half-space bond constituent is established by that projection.

## Consequence

The actual gauge-compensated transverse symmetry is not a transverse Osterwalder–Schrader positivity. A decay improvement based on Cauchy–Schwarz for this reflection form, even after global-spin-even restriction or centering, has a concrete actual-model counterexample. This does not rule out a different restricted-sector inequality proved directly for another observable class, nor does it contradict longitudinal reflection positivity or reflection positivity of the undefected ferromagnetic bulk.

The local_violation_audit agent independently checked the actual-state witness, gauge sign, half-space support, centering, vector normalization, and isolated-plaquette calculation. It subsequently checked the new finite-box factorization and every coefficient in (7)–(8), using the raw-counting partition function convention displayed for the plaquette. Both reviews passed. All calculations above are analytic; no numerical test was needed.
