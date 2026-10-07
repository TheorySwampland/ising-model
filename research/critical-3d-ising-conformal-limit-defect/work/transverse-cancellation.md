# Transverse cancellation and its obstruction

Research date: 2026-10-08.

## Result

The exact transverse-vector symmetry does not supply the transverse reflection positivity needed for a Messager–Miracle-Solé style gradient estimate. There is an explicit negative reflection form in the **actual infinite critical twist state**, using a centered two-spin observable on one side of the reflection plane. That observable is exactly the half-space constituent of the vector probe.

A second calculation rules out a general cancellation-preserving version of Newman's comparison: on the same negative-half-plane geometry restricted to a free strip, the signed vector covariance cannot be bounded by a ferromagnetic spin-dipole covariance, even with a temperature-dependent coefficient uniform in separation, at sufficiently low temperature. This strip result is not a counterexample restricted to the full three-dimensional lattice at \(\beta_c\).

The stronger coefficient-one comparison to a ferromagnetic energy dipole also fails on a free two-slice cube for every \(\beta>0\), including the critical coupling range. That separate exact finite-volume statement is proved by a positive polynomial factorization below.

This investigation excludes two proposed mechanisms for improving the vector bound; its first exclusion holds directly in the specified critical model rather than only in a calibration theory. The separate [spatial-folding theorem](replica-localization.md) now proves \(C(n)\lesssim n^{-2}\). That proof uses allocation FKG, not the transverse reflection positivity or coefficient-preserving gradient comparisons ruled out here.

## Actual critical geometry

Use the sign field and state from [vector-response.md](vector-response.md): the negative bonds join \((x,0,z)\) to \((x,1,z)\) for \(x\ge1\), and \(\mu_\eta\) is the unique critical zero-field Gibbs state. At \(z=0\), set

\[
L=\sigma_{(0,0,0)}\sigma_{(0,1,0)},\qquad
R=\sigma_{(1,0,0)}\sigma_{(1,1,0)},\qquad
P_4=LR.
\tag{1}
\]

Write \(\beta=\beta_c\), \(c=\cosh(2\beta)\), \(s=\sinh(2\beta)\). The already proved gauge-compensated square symmetry, the exact contact identity in [vector-energy-bound.md](vector-energy-bound.md), and the elementary ratio \(q\) give

\[
\mu_\eta(P_4)=0,\qquad
\mu_\eta(L)=a,\qquad
\mu_\eta(R)=-a,\qquad
a=\frac{c-q}{s}.
\tag{2}
\]

The segment-transfer theorem in [line-shift.md](line-shift.md) proves \(q\le1-\delta_\beta^2\), where \(\delta_\beta=(1-e^{-2\beta})\tanh\beta\). In particular

\[
a\ge\tanh\beta+\frac{\delta_\beta^2}{s}>0.
\tag{3}
\]

Only this local mean bound is taken from the segment theorem; no relationship between its segment-insertion spectral measure and the vector spectral measure is assumed.

## A negative transverse reflection form

The symmetry across \(x=1/2\) acts by

\[
(T_x\sigma)_{(x,y,z)}=g_y\sigma_{(1-x,y,z)},
\qquad
g_y=\begin{cases}1,&y\le0,\\-1,&y\ge1.\end{cases}
\tag{4}
\]

For a real observable write \(\Theta_xF=F\circ T_x\); for complex observables reflection positivity would use its complex conjugate. This is an involution and a symmetry of \(\mu_\eta\). But a measure-preserving reflection need not be reflection positive.

In fact, \(\Theta_xL=-R\). The real centered observable \(f=L-a\) is supported entirely in the left half-space \(x\le0\), is bounded, and is even under the global Ising symmetry. Directly from (2),

\[
\begin{aligned}
\mu_\eta(f\Theta_x f)
&=\mu_\eta\big[(L-a)(-R-a)\big]\\
&=-\mu_\eta(P_4)-a\mu_\eta(L)+a\mu_\eta(R)+a^2\\
&=-a^2.
\end{aligned}
\tag{5}
\]

Consequently

\[
\boxed{\quad
\mu_\eta(f\Theta_x f)
\le-\left(\tanh\beta+\frac{\delta_\beta^2}{s}\right)^2<0.
\quad}
\tag{6}
\]

Thus transverse reflection positivity fails even after restricting to spin-even observables and subtracting their means. The reflection form on the two-dimensional space spanned by \(1,L\) is already indefinite:

\[
\begin{pmatrix}
\mu_\eta(1)&\mu_\eta(\Theta_xL)\\
\mu_\eta(L)&\mu_\eta(L\Theta_xL)
\end{pmatrix}
=\begin{pmatrix}1&a\\a&0\end{pmatrix},
\qquad \det=-a^2<0.
\tag{7}
\]

In particular the Cauchy–Schwarz inequality for a positive reflection form would require \(a^2\le0\) on these two observables. Its failure is quantitative and local.

The gauge lift is unique up to a global spin flip on the connected full cubic lattice. That ambiguity leaves the even witness unchanged. A gauge-equivalent change of branch-surface representative conjugates the observable and reflection action, preserving the negative form. This is not repaired by a different overall choice of the compensating gauge sign.

The other transverse coordinate reflection has the same defect. Reflection \(y\mapsto1-y\) preserves the original sign field without a gauge factor. Let \(B\) and \(T\) be the lower and upper horizontal bonds of the plaquette. Their means are both \(a\), and \(BT=P_4\). Hence

\[
\mu_\eta\big[(B-a)\Theta_y(B-a)\big]=-a^2<0.
\tag{8}
\]

## The failure concerns the vector constituent

This witness is directly related to the exact vector, rather than to an unrelated large observable:

\[
V_x=\frac{s}{2q}(L+R)
=\frac{s}{2q}(f-\Theta_xf).
\tag{9}
\]

For the actual bond-flip density \(Q_-=c-sL\), its centered version satisfies

\[
\mu_\eta\big[(Q_--q)\Theta_x(Q_--q)\big]
=-(c-q)^2<0.
\tag{10}
\]

Thus replacing the energy by the finite-deformation ratio does not restore positivity either. At contact,

\[
\mu_\eta(f^2)=1-a^2,\qquad
\mu_\eta((f-\Theta_xf)^2)=2.
\tag{11}
\]

The elementary estimate \(\mu((f-\Theta f)^2)\le2\mu(f^2)\), which would follow from positive reflection overlap, is therefore strictly false for this constituent. Equation (11) reproduces the already established vector mass \(\mu_\eta(V_x^2)=s^2/(2q^2)\).

For interpretation, decompose \(f=f_{\rm even}+f_{\rm odd}\) under \(\Theta_x\). These two symmetry sectors have contact masses

\[
\mu_\eta(f_{\rm odd}^2)=\frac12,
\qquad
\mu_\eta(f_{\rm even}^2)=\frac12-a^2,
\qquad
f_{\rm odd}=\frac{L+R}{2}.
\tag{12}
\]

Both still have positive **longitudinal** spectral measures. The transverse reflected correlation is their difference, so no sign is forced upon that difference. In particular the negative contact value does not contradict longitudinal positivity, and does not determine which sector dominates at low longitudinal energy.

## Why the usual gradient comparison cannot be read off

The established [Newman comparison](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), equation (3.6), controls each absolute monomial covariance by a nonnegative sum of ferromagnetic spin propagators. Its application in [critical-modulus.md](critical-modulus.md) uses absolute Walsh coefficients. That operation loses the opposite-bulge coefficients, as explicitly visible in the seminorm \(W(V_i)=2s/q\).

It would be tempting to retain the coefficients by replacing the resulting sum by

\[
\left(\frac{s}{2q}\right)^2
\sum_{\alpha,\gamma=\pm1}\alpha\gamma
\sum_{u\in e_{\alpha x}(0),\ v\in e_{\gamma x}(n)}G_{|\kappa|}(u,v).
\tag{13}
\]

In a homogeneous ferromagnet the expression is the covariance of a transverse spin dipole, whose spatial cancellation is a different object from the sum of absolute influences. Termwise upper bounds on four covariances do not give an upper bound on their signed difference. Likewise, differentiating an upper bound with respect to a coupling or subtracting its reflected instance is not a valid inequality operation without further hypotheses.

The pointwise spatial regularity of the bulk propagator uses positive-coupling infrared and MMS tools; see Duminil-Copin–Panis, [equation (1.6) and its footnote](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf). Equations (5)–(8) show that the natural attempt to recreate the transverse reflection-positivity step in the defect state is false, including on the even half-space bond algebra from which (9) is built. The intact square-group representation is a symmetry statement, not a replacement for that positivity hypothesis.

## A concrete failure of the signed dipole bound

The general inequality that would replace the unsigned Newman right side by (13) is itself false. Restrict the same sign pattern to the free transverse strip \(\{0,1\}^2\times\mathbb Z\), with arbitrary \(\beta>0\). Label one slice cyclically by \((a,b,c,d)=(\sigma_{00},\sigma_{10},\sigma_{11},\sigma_{01})\), and set

\[
F=bc+da,\qquad D=b+c-a-d.
\tag{14}
\]

After cancelling the common positive normalization \((s/(2q))^2\), the proposed signed comparison is exactly

\[
\langle F(0)F(n)\rangle_\eta
\le C(\beta)\langle D(0)D(n)\rangle_+.
\tag{15}
\]

Both means vanish by their appropriate transverse symmetries. The signed and absolute-coupling strip models both have unique Gibbs states at every finite \(\beta\), so uniqueness alone does not exclude this test.

There is already an exact coefficient-one failure on the two-slice free graph at \(\beta=\log2\):

\[
\langle F(0)F(1)\rangle_\eta=\frac{4626}{4625},
\qquad
\langle D(0)D(1)\rangle_+=\frac{24576}{163285}.
\tag{16}
\]

The finite positive sums, including executable exact rational verification, are in [gradient-comparison-check.md](../msg/gradient-comparison-check.md).

More strongly, at every sufficiently large fixed \(\beta\), no finite \(C(\beta)\) makes (15) true for all \(n\). Here is the transfer mechanism; the complete independent derivation is in the same linked note. The slice energies are

\[
h_\eta=ab-bc+cd+da,\qquad
h_+=ab+bc+cd+da,
\]

and \(T_\beta(s,t)=\exp\{\beta[(h(s)+h(t))/2+s\cdot t]\}\). For the frustrated model the eight ground slices \(G=\{h_\eta=2\}\) form a cycle under single-spin moves, and

\[
e^{-6\beta}T_{\eta,\beta}
=P_G+e^{-2\beta}A(C_8)+O(e^{-4\beta}).
\tag{17}
\]

Its Perron vector tends to the uniform vector on \(G\); the squared norm of the vector obtained by multiplying by \(F\) tends to \(2\). Its positive spectral mass above \(1/2\) therefore stays positive for sufficiently large \(\beta\).

For the ferromagnet, \(e^{-8\beta}T_{+,\beta}\to P_H\), where \(H\) consists of the two uniform spin slices. The ordinary transverse reflection fixes both configurations, while \(D\) is reflection odd. The normalized transfer operator on this odd sector thus tends to zero in norm. At sufficiently large fixed \(\beta\), the two positive spectral formulas consequently give

\[
\langle F(0)F(n)\rangle_\eta\ge m_\beta2^{-n},\qquad
\langle D(0)D(n)\rangle_+\le M_\beta4^{-n},
\qquad m_\beta,M_\beta>0.
\tag{18}
\]

Their ratio diverges at least as \((m_\beta/M_\beta)2^n\), proving the claim. This is a concrete nearest-neighbor signed-Ising obstruction with the proposed geometry, not an arbitrary abstract spectral example.

The temperature restriction matters: (16)–(18) refute a general signed comparison or a theorem based only on absolute-coupling uniqueness. They do not refute a separately proved estimate restricted to the full three-dimensional critical model, nor one restricted to all \(|\kappa_e|\le\beta_c\).

## Separated energy-dipole failure within the critical coupling range

A different candidate compares the signed vector directly with the ferromagnetic **energy** dipole. On the two-slice free cube in the preceding section, put \(D_E=bc-da\). Then the coefficient-one comparison fails at separated supports for every positive coupling:

\[
\boxed{\quad
\langle F(0)F(1)\rangle_\eta
>\langle D_E(0)D_E(1)\rangle_+,
\qquad\beta>0.
\quad}
\tag{19}
\]

In particular this includes \(\beta=\beta_c\) and every \(0<\beta\le\beta_c\). Both means vanish by their respective transverse symmetries. This statement is about edge-product covariances; it is distinct from the spin-endpoint candidate (13).

Here is an exact polynomial proof, not an extrapolation from numerical data. Set \(t=e^{2\beta}>1\), and scale each weight by the common factor \(e^{12\beta}=t^6\). Define

\[
\begin{aligned}
A(t)&=(t^2-t+1)^2+t^2,\\
B(t)&=(t-1)^4+2t^2,\\
P(t)&=(t-1)^2(t^8+1)+4t^2(t^6+1)+6t^4(t+1)^2.
\end{aligned}
\]

Summing the 256 spin assignments gives the scaled partition functions and correlation numerators

\[
\begin{aligned}
Z_\eta&=8t^2(t+1)^4A(t),&
N_\eta&=16t^2(t-1)^2(t+1)^2(t^4+1),\\
Z_+&=2(t+1)^4(t^2+1)^2B(t),&
N_E&=32t^4(t-1)^2(t+1)^2.
\end{aligned}
\tag{20}
\]

The resulting exact difference is

\[
\frac{N_\eta}{Z_\eta}-\frac{N_E}{Z_+}
=\frac{2(t-1)^4P(t)}
{(t+1)^2(t^2+1)^2A(t)B(t)}>0.
\tag{21}
\]

Every displayed denominator factor is strictly positive, as is \(P(t)\). The calculation was independently repeated in exact polynomial arithmetic; the complete reproducible finite sum is in [the separated refinement](../msg/gradient-comparison-check.md). The difference begins at \(16\beta^4\), while both covariances begin at \(2\beta^2\), so the violation persists arbitrarily close to zero coupling.

This excludes the coefficient-one energy-dipole estimate even on free cubic subgraphs with magnitudes at most \(\beta_c\). It does not exclude a larger coefficient, or a theorem specifically requiring the infinite full cubic critical state. It also does not turn (19) into a critical counterexample to the different spin-endpoint expression (13).

## Consequence for the exploration

The actual-state calculation rules out transverse Cauchy–Schwarz or MMS arguments that use the natural compensated reflection as a positive form. The strip calculation rules out simply replacing absolute influence weights in Newman's theorem by the geometric dipole signs. The finite-cube calculation additionally rejects a direct coefficient-one comparison to the ferromagnetic energy dipole throughout the positive critical coupling range. None invalidates the exact vector symmetry, the separately proved \(O(n^{-2})\) folding bound, the positive longitudinal spectral measure, or the bulk model's reflection positivity.

The folding theorem supplies the additional model-specific argument that these tested comparisons lacked, without restoring the false reflection form. Further improvement toward \(n^{-4}\) still requires new control. The obstruction proved here is to the tested proof mechanisms, not a negative answer to the original continuum problem or to a critical gradient inequality with genuinely stronger hypotheses.

## Review record

The local critical-state witness, its gauge sign and support, its vector normalization, the other coordinate reflection, and an explicit free-box kernel calculation were independently verified in [transverse-rp-check.md](../msg/transverse-rp-check.md). A separate analytical review verified the strip ground-state counting and transfer-sector argument in [gradient-comparison-check.md](../msg/gradient-comparison-check.md). An additional exact polynomial enumeration independently confirmed (20)–(21) and the zero means in the separated energy-dipole calculation. The calculations use the already reviewed unit identities for \(q\), \(P_4\), and the unique state; no defect-CFT scaling assumption is imported.
