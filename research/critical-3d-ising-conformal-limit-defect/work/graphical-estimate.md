# Graphical estimate for a signed Ising defect

Status: finite-volume theorem proved below and independently audited by `graphical_estimate/cycle_review`; the critical closed-loop covariance certificate is separately checked below. No continuum limit or historical novelty claim is made.

## Question

Does the lattice twist insertion necessarily require an exponential counterterm in the lattice length, even before critical long-distance estimates are available? Yes. A cycle-toggle argument gives a uniform lower bound on the bare defect free energy at every positive inverse temperature. A separate exact finite box shows why ferromagnetic covariance positivity cannot be imported into a closed twist background, including when its coupling is set to the three-dimensional critical value.

The main missing estimate is an upper bound and asymptotic expansion isolating the complete local line counterterm, together with control of separated shape responses after that subtraction. The lower bound proved here establishes a necessary ultraviolet subtraction; it does not identify its coefficient, show that a line subtraction suffices, or constrain the bulk four-point function.

## Definition

Let \(G=(V,E)\) be a finite graph, with free spins, zero magnetic field, couplings \(0<K_e<\infty\), and signs \(\tau_e\in\{-1,1\}\). Write

\[
Z_\tau=\sum_{\sigma\in\{-1,1\}^V}
\exp\!\left(\sum_{e=xy}K_e\tau_e\sigma_x\sigma_y\right),
\qquad R_\tau=Z_\tau/Z_+,
\qquad F_\tau=-\log R_\tau.
\]

Here \(F\) is dimensionless, with no factor \(\beta^{-1}\). Put \(t_e=\tanh K_e\), \(t(A)=\prod_{e\in A}t_e\), and \(\tau(A)=\prod_{e\in A}\tau_e\). Expansion of every factor \(e^{K_e\tau_e\sigma_x\sigma_y}\) gives the exact identity

\[
R_\tau=
\frac{\sum_{A\subseteq E:\,\partial A=\varnothing}t(A)\tau(A)}
{\sum_{A\subseteq E:\,\partial A=\varnothing}t(A)}.
\tag{1}
\]

The name “high-temperature expansion” does not restrict the validity of (1) to high temperature. The numerator has signed summands, but the original spin definition proves \(R_\tau>0\). The denominator is a positive sum, so \(R_\tau\le1\). With strictly positive couplings, equality holds exactly when every cycle has sign product \(+1\), equivalently when the sign field can be gauged to all positive signs on each connected component.

## Cycle theorem

Let \(C_1,\ldots,C_m\) be nonempty pairwise edge-disjoint even subgraphs such that \(\tau(C_i)=-1\); ordinary simple cycles are sufficient. Set \(r_i=t(C_i)\). Then

\[
0<R_\tau\le\prod_{i=1}^m\frac{1-r_i}{1+r_i},
\qquad
F_\tau\ge\sum_{i=1}^m\log\frac{1+r_i}{1-r_i}.
\tag{2}
\]

To prove this, act on the even-subgraph space by the toggles \(A\mapsto A\mathbin\triangle C_i\). Disjointness makes the action free: a nonempty selection of these toggles cannot have empty symmetric difference. Thus every orbit has \(2^m\) elements. In one orbit choose a representative \(A\), and set

\[
a_i=\prod_{e\in A\cap C_i}t_e,
\qquad
b_i=\prod_{e\in C_i\setminus A}t_e,
\qquad
c=\prod_{e\in A\setminus\bigcup_iC_i}t_e.
\]

The orbit contributes \(c\prod_i(a_i+b_i)\) to the unsigned sum and \(\tau(A)c\prod_i(a_i-b_i)\) to the signed sum. Since \(a_ib_i=r_i\) and \(r_i\le a_i,b_i\le1\),

\[
\frac{|a_i-b_i|}{a_i+b_i}\le\frac{1-r_i}{1+r_i}.
\]

Apply this estimate orbit by orbit, then use the triangle inequality. Positivity from the spin sum completes the proof. Zero couplings follow by continuity; any cycle containing one gives only the trivial factor one. Overlap at vertices is harmless, whereas overlap at edges invalidates the factorization and is excluded.

The constant in (2) is sharp on a graph that is a disjoint union of the specified frustrated cycles. The proof is self-contained; this note does not claim that the inequality is new in the literature.

## Cubic line corollary

Now let \(G\) be the full nearest-neighbor graph of a finite free box in \(\mathbb Z^3\). Call a complete elementary plaquette \(p\) frustrated when \(\tau(\partial p)=-1\), and let \(N\) be their number. The plaquette boundaries admit a four-coloring such that each color class is pairwise edge-disjoint.

A concrete coloring takes values in \(\mathbb F_2^2\). Write \(A=(1,0)\), \(B=(0,1)\), and index a plaquette by its normal coordinate direction \(i\) and its lower corner \(x\). Use

\[
\begin{aligned}
c_1(x)&=x_2(A+B)+x_3B,\\
c_2(x)&=x_1(A+B)+x_3A+A,\\
c_3(x)&=x_1B+x_2A+(A+B).
\end{aligned}
\tag{3}
\]

Coordinates in (3) are reduced modulo two. Around an edge parallel to direction \(k\), the two plaquettes of either incident orientation have colors differing by \(v_k\), where \((v_1,v_2,v_3)=(A,B,A+B)\). The base colors of the two orientations differ outside \(\{0,v_k\}\), because, for \(s=x_1+x_2+x_3\),

\[
c_1+c_2=s(A+B)+A,\qquad
c_1+c_3=sB+(A+B),\qquad
c_2+c_3=sA+B.
\]

Consequently the four plaquettes incident to every interior edge have four distinct colors. Restriction to a free box preserves the property. The coloring is not asserted to descend to odd-period periodic boxes.

For uniform \(K_e=\beta>0\), selecting the largest frustrated color class in (2) yields

\[
\boxed{\quad
F_\tau\ge
\left\lceil\frac N4\right\rceil\kappa(\beta),
\qquad
\kappa(\beta)=\log\frac{1+\tanh^4\beta}{1-\tanh^4\beta}>0.
\quad}
\tag{4}
\]

For nonuniform couplings the weighted variant is

\[
F_\tau\ge\frac14\sum_{p:\,\tau(\partial p)=-1}
\log\frac{1+\prod_{e\in\partial p}t_e}
{1-\prod_{e\in\partial p}t_e}.
\tag{5}
\]

Choose the color class with the greatest sum of these nonnegative weights to prove (5). The packing fraction \(1/4\) is optimal for this argument, even for a simple closed dual line: the four primal plaquettes around a single negative interior primal edge all share that edge, and their dual edges form an elementary square. This does not assert that the free-energy constant in (4) is optimal.

For the branch-surface insertion in `ENTRY.md`, a closed dual line lying in the interior gives precisely one frustrated primal plaquette per dual edge, so \(N=|L|\). The estimate is independent of the chosen branch surface and uniform in the ambient box. Finite-support defects therefore retain it under the prescribed free-box thermodynamic limit, by convergence of the bounded local observable \(\mathcal D_\Sigma\).

If lattice curves \(L_a\) satisfy \(a|L_a|\to\ell>0\), (4), at the fixed coupling \(\beta_c\), gives

\[
\langle\mathcal D_{\Sigma_a}\rangle
\le\exp\!\left[-\frac{\kappa(\beta_c)\ell}{4a}
+o(a^{-1})\right].
\tag{6}
\]

Hence multiplication by any fixed power of \(a\) cannot produce a nonzero limiting expectation. If a deterministic multiplier \(M_a>0\) gives \(M_a\langle\mathcal D_{\Sigma_a}\rangle\to r>0\), necessarily

\[
\log M_a\ge \frac{\kappa(\beta_c)}4|L_a|+O(1).
\]

This proves a necessary exponential ultraviolet renormalization. It does not prove a pure perimeter law: the elementary complementary bound is only

\[
F_\tau\le2\sum_{e:\,\tau_e=-1}K_e,
\]

optimized over gauge representatives if desired. That bound can scale with spanning-surface area. Bridging this gap at criticality remains substantive work.

## Positivity obstruction

Even in zero field, a signed Ising measure need not satisfy nonnegative covariances between positive-coupling, disjoint local energy observables. This is not just a sign convention for the negative edge.

For a transparent first example, a frustrated cycle with \(n\) equal couplings has, for two distinct positive edges \(e,f\),

\[
\operatorname{Cov}_\tau(\sigma_e,\sigma_f)
=-\frac{t^{n-2}(1-t^2)^2}{(1-t^n)^2}<0,
\qquad t=\tanh\beta.
\]

Here \(\sigma_e=\sigma_x\sigma_y\). This follows by taking two mixed derivatives of \(\log Z_\tau=\text{constant}+\sum_e\log\cosh K_e+\log(1-\prod_et_e)\). On the full free \(2\times2\times2\) vertex cube, flip the edge \(((0,0,0),(1,0,0))\), and use the two positive edges \(((0,0,0),(0,1,0))\) and \(((1,0,0),(1,1,0))\). Exact summation gives

\[
\operatorname{Cov}_\tau(\sigma_e,\sigma_f)
=-\frac{t^2(1-t^2)^2}{1+3t^4}<0.
\tag{7}
\]

The cube example has boundary-reaching frustration. A closed interior dual loop gives the same obstruction at the actual three-dimensional critical coupling, as follows.

Take the full free rectangular box

\[
V=\{0,1\}\times\{0,1,2\}^2,
\]

with its 33 unit-magnitude nearest-neighbor couplings. Flip just

\[
d=((0,1,1),(1,1,1)).
\]

All four primal plaquettes containing \(d\) are present; their dual edges form the elementary square bounding the dual plaquette that crosses \(d\). Thus the frustration is a closed dual loop, with no endpoints on the free boundary. Use the positive disjoint edges

\[
e=((0,1,1),(0,2,1)),\qquad
f=((1,1,1),(1,2,1)).
\]

Exact even-subgraph enumeration gives

\[
\operatorname{Cov}_\tau(\sigma_e,\sigma_f)
=-\frac{t^2(1-t^2)^6H(t)}{(1+t^2)Q(t)^2},
\tag{8}
\]

where

\[
\begin{aligned}
Q(t)={}&1+13t^4+14t^6+191t^8+526t^{10}+1404t^{12}
+2274t^{14}+2545t^{16}\\
&+1018t^{18}+199t^{20}+8t^{22}-t^{24},\\
H(t)={}&1+4t^2+8t^4-38t^6-323t^8-1504t^{10}-5335t^{12}
-14898t^{14}\\
&-35113t^{16}-62436t^{18}-85063t^{20}-85290t^{22}
-65065t^{24}\\
&-29416t^{26}-7853t^{28}-1022t^{30}
+84t^{32}+40t^{34}+3t^{36}.
\end{aligned}
\]

For \(0\le t\le21/50\), the sum of the magnitudes of the negative terms of \(H\) is at most \(194t^6\). The finite rational coefficient check appears in the certificate below. Since \(194(21/50)^4<7\),

\[
H(t)\ge1+4t^2-194t^6\ge1-3t^2>0.
\]

Also \(Q(t)>0\) for \(0\le t<1\), directly from its coefficients. Therefore (8) is strictly negative throughout \(0<\tanh\beta\le21/50\). Ferromagnetic coupling monotonicity in the **unsigned reference model** gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\): retain one coordinate plane, and restore the nonnegative omitted couplings. The planar value \(\beta_c(\mathbb Z^2)=\frac12\log(1+\sqrt2)\) is a rigorous theorem, for example in [Beffara and Duminil-Copin, “Smirnov’s fermionic observable away from criticality”](https://arxiv.org/abs/1010.0526). Hence

\[
0<\tanh\beta_c(\mathbb Z^3)\le\sqrt2-1<21/50,
\]

so (8) applies at the exact critical coupling without using its numerical estimate. The counterexample rules out a blanket GKS covariance assertion for closed twist backgrounds; it does not rule out inequalities for more specialized observables or geometries.

## Exact certificate

The linked Python certificate uses only the standard library. It enumerates the \(2^{16}\) even subgraphs through a fundamental-cycle basis, forms the four required source polynomials, verifies the exact integer factorization underlying (8), and checks the rational sign bound. A separate spin-configuration sum was used during derivation, so the certificate checks an independently represented quantity rather than a numerical fit.

The complete executable certificate is [script/closed_loop_certificate.py](../script/closed_loop_certificate.py). From the repository root, run:

```sh
uv run python research/critical-3d-ising-conformal-limit-defect/script/closed_loop_certificate.py
```

The script was extracted verbatim from the code already executed successfully in this note; the extraction adds only a final newline. Its recorded output was `Exact closed-loop covariance certificate passed.` No second run was needed for that unchanged code.

## Contribution and limit

The new work of this research pass is the self-contained cycle estimate, the explicit four-color deduction for arbitrary closed cubic lines, its no-power-renormalization corollary, and the certified positivity counterexample in a closed-loop background at \(\beta_c\). Their historical novelty has not been established. The high-temperature expansion and the existence of twist defects are standard and should not be presented as discoveries.

The bound is compatible with Gaussian defect theories and with an interacting bulk. It controls a mandatory local divergence, without yet exhibiting a finite universal defect signal. The next useful estimate would bound the connected ratio for two separated line deformations after local factors cancel, uniformly as the lattice spacing decreases. Neither (2) nor positivity of the original spin measure supplies that estimate, and (8) explicitly prevents an unjustified appeal to ferromagnetic GKS positivity in its proof.
