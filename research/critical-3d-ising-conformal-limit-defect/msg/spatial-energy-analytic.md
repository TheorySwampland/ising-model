# Spatial three-energy bound from clock monotonicity

Research date: 2026-10-08. The established normalized clock identity and positive clock monotonicity imply a coefficient-one Gaussian cycle bound for the third connected energy cumulant at a ferromagnetic background. The proof retains the locations of all six endpoint legs and requires no positive lower bound on the three probe couplings. The extension to arbitrary signed backgrounds is not proved here.

## Statement

Consider a finite free zero-field Ising model with finite couplings \(J\ge0\). Write

\[
G_{xy}=\langle\sigma_x\sigma_y\rangle_J,
\qquad
E_1=\sigma_a\sigma_b,\quad
E_2=\sigma_c\sigma_d,\quad
E_3=\sigma_e\sigma_f.
\]

Each probe pair may be an interaction edge or a pair absent from the Hamiltonian. Endpoint labels, probe pairs, and their vertices may repeat. Set

\[
\begin{aligned}
\mathcal C_J(1,2,3)
={}&G_{ae}G_{cf}G_{bd}
   +G_{af}G_{ce}G_{bd}\\
 &+G_{ac}G_{be}G_{df}
   +G_{ac}G_{bf}G_{de}\\
 &+G_{ae}G_{df}G_{bc}
   +G_{af}G_{de}G_{bc}\\
 &+G_{ad}G_{be}G_{cf}
   +G_{ad}G_{bf}G_{ce}.
\end{aligned}
\tag{1}
\]

These are the eight perfect matchings of the six labeled endpoint legs whose induced graph on the three probe pairs is a triangle. Thus \(\mathcal C_J\) is symmetric in the three probes, even though the display groups its terms using the first two. Repeated endpoint labels are evaluated literally; \(G_{xx}=1\).

Then

\[
\boxed{
\left|\operatorname{cum}_J(E_1,E_2,E_3)\right|
\le \mathcal C_J(1,2,3).
}
\tag{2}
\]

The constant one has no volume, distance, partition-ratio, or inverse-coupling factor.

## Proof

Let

\[
p_-=\delta_a+\delta_b-\delta_c-\delta_d,
\qquad
p_+=\delta_a+\delta_b+\delta_c+\delta_d.
\]

In the associated four-state clock model, put \(c_\pm(J)=\langle\cos(p_\pm\cdot\theta)\rangle_J^{\rm clk}\). The exact replica identities are

\[
\operatorname{Cov}_J(E_1,E_2)=c_-(J)-c_+(J),
\qquad
c_-(J)+c_+(J)=G_{ac}G_{bd}+G_{ad}G_{bc}.
\tag{3}
\]

If \(e=f\), then \(E_3=1\) and the cumulant vanishes, so the conclusion is immediate. Otherwise add the pair \(ef\) as a zero-coupling edge if necessary and write \(D_3=\partial/\partial J_{ef}\). The established positive clock covariance inequality gives

\[
D_3c_-(J)\ge0,\qquad D_3c_+(J)\ge0.
\tag{4}
\]

This holds also at \(J_{ef}=0\), because the finite-volume derivative is defined there and the positive character covariance inequality holds at the displayed nonnegative background. No division by \(J_{ef}\) is involved.

Differentiating (3), and using (4), proves the stronger intermediate estimate

\[
\begin{aligned}
\left|\operatorname{cum}_J(E_1,E_2,E_3)\right|
&=\left|D_3c_-(J)-D_3c_+(J)\right|\\
&\le D_3c_-(J)+D_3c_+(J)\\
&=D_3\!\left(G_{ac}G_{bd}+G_{ad}G_{bc}\right).
\end{aligned}
\tag{5}
\]

For every pair \(x,y\), the already established energy covariance envelope gives

\[
0\le D_3G_{xy}
=\operatorname{Cov}_J(\sigma_x\sigma_y,\sigma_e\sigma_f)
\le G_{xe}G_{yf}+G_{xf}G_{ye}.
\tag{6}
\]

Expand the derivative of the two products in (5), apply (6) to each of its four differentiated factors, and retain the nonnegative remaining factor. The resulting eight terms are exactly (1). This proves (2). Permuting the probes in (5) also gives the minimum of the three corresponding derivative expressions as a potentially stronger intermediate bound.

## Smearing and critical passage

For three finite nonnegative energy weight functions, let

\[
F_i=\sum_{q}w_i(q)E_q,\qquad w_i(q)\ge0.
\]

Cumulant multilinearity and (2) give

\[
\left|\operatorname{cum}_J(F_1,F_2,F_3)\right|
\le
\sum_{q_1,q_2,q_3}
w_1(q_1)w_2(q_2)w_3(q_3)
\mathcal C_J(q_1,q_2,q_3).
\tag{7}
\]

No disjointness of their finite supports is required. The weights stay fixed during differentiation. All statements involve finitely many spin moments, so finite-volume local convergence passes them to the canonical infinite positive critical state. This passage neither differentiates an infinite partition function nor asserts a derivative of an infinite line pressure.

The new estimate retains the location of the third energy insertion through propagators joining it to both other probes. It is distinct from the previous local \(\coth J_{ef}\) estimate, whose right-hand side need not decay as that insertion moves away. Summability for any growing family of probes still requires a separate estimate of the displayed cycle sum in that geometry.

## Signed limitation

For a signed background \(\kappa\) with \(|\kappa|\le J\), the replica identities (3) remain exact. The proof step (4) does not: the two character derivatives need not be nonnegative at \(\kappa\). The established normalized comparison of character values does not imply comparison of their derivatives. Therefore this proof does not establish

\[
\left|\operatorname{cum}_\kappa(E_1,E_2,E_3)\right|
\le\mathcal C_J(1,2,3).
\tag{8}
\]

Moreover, the tempting stronger intermediate comparison

\[
\left|\operatorname{cum}_\kappa(E_1,E_2,E_3)\right|
\stackrel{?}{\le}
D_3\!\left(G_J(a,c)G_J(b,d)+G_J(a,d)G_J(b,c)\right)
\tag{9}
\]

is false. An exact limiting example is the triangle with \(\kappa\)-signs \((+,+,-)\) and common magnitude \(K\), with its three edge energies as the three probes. Set \(\tau_i=\operatorname{sgn}(\kappa_i)E_i\). Their product is \(-1\); as \(K\to\infty\), their law is uniform on the three configurations with exactly one negative \(\tau_i\). Hence

\[
\langle\tau_i\rangle\longrightarrow\frac13,\qquad
\langle\tau_i\tau_j\rangle\longrightarrow-\frac13,\qquad
\langle\tau_1\tau_2\tau_3\rangle=-1,
\]

and

\[
\operatorname{cum}(\tau_1,\tau_2,\tau_3)
\longrightarrow
-1+\frac13+\frac{2}{27}
=-\frac{16}{27}.
\tag{10}
\]

The physical edge cumulant has the opposite sign and tends to \(16/27\). In the positive reference with all three couplings \(K\), every edge energy tends to the constant one, so every covariance in the derivative on the right of (9) tends to zero. Thus (9) fails for sufficiently large finite \(K\).

For an explicit finite choice, take \(K=\log3\), so \(t=\tanh K=4/5\). The signed triangle cumulant is

\[
\frac{(1-t^2)^3(1+t^3)}{(1-t^3)^3}
=\frac{137781}{226981}>\frac12.
\]

In the positive triangle, each pair correlation is \(g=t/(1-t+t^2)=20/21\). For probes \(ab,bc,ca\), the right side of (9) is

\[
2g^2(1-g)+1-g^2
=\frac{1661}{9261}<\frac15.
\]

The failure is therefore already explicit at finite couplings.

This example does not refute (8): its Gaussian cycle envelope tends to eight. It isolates the failure of the derivative-comparison shortcut without making a claim about the unresolved signed cycle inequality.

## Input and scope

The proof uses the self-contained clock identities and positive character covariance from [the signed energy comparison](../work/signed-energy-product.md), together with its coefficient-one energy covariance envelope. The distinction between local response constants and spatial insertion control is recorded in [the response synthesis](../work/clock-response-comparison.md). No general-order Ursell sign theorem, arbitrary-coordinate positivity cone, numerical scan, or external correlation theorem is used here.
