# Thermal loss and critical compact occupation

Research date: 2026-10-08. The source-excluding thermal shell in [fourth-monotone-response.md](../work/fourth-monotone-response.md) gives a Laplace estimate for the occupation of the actual critical collision component. All four nonnegative smooth separated source profiles remain unchanged. The argument first uses finite current components, then passes to the canonical critical component-set law constructed in [collision-component-escape.md](../work/collision-component-escape.md). It requires no convergence of internal current color records.

## Statement

Use the fixed edge window \(W_R\), softened deficit \(Q_R(s)\), homogeneous subcritical mass \(\mathfrak m(s)\), and constants \(C,\gamma>0\) from the thermal-shell theorem. Let

\[
V_R=\{z:z\text{ is an endpoint of an edge in }W_R\},
\qquad N_R(K)=|K\cap V_R|,
\]
\[
\kappa(s)=-\log(1-s/\beta_c),\qquad
A_c=6\beta_c\coth\beta_c,
\qquad 0<s\le\beta_c/2.
\tag{1}
\]

For all sufficiently large \(R\), the vertex window \(V_R\) is contained in one fixed compact physical neighborhood scaled by \(R\), and it misses every source support. This follows from the positive separation of the closure of the thermal shell from those supports; passing from an edge midpoint to an endpoint costs only one lattice spacing. In particular \(|V_R|\le CR^3\).

The critical collision-component law satisfies

\[
\boxed{
\mathbb E_{\nu_{R,\mathrm{crit}}}
e^{-A_c\kappa(s)N_R}
\le\frac{Q_R(s)}{Q_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\}.
}
\tag{2}
\]

Consequently, for every \(u\ge0\),

\[
\boxed{
\nu_{R,\mathrm{crit}}(N_R\le u)
\le\min\{1,CR^8
e^{A_c\kappa(s)u-\gamma R\mathfrak m(s)}\},
}
\tag{3}
\]

and

\[
\boxed{
\mathbb E_{\nu_{R,\mathrm{crit}}}N_R
\ge
\frac{[\gamma R\mathfrak m(s)-8\log R-\log C]_+}
{A_c\kappa(s)}.
}
\tag{4}
\]

These are statements about the critical component under the original four-source mixture, although the right side is evaluated through a deterministic softened comparison model.

## Finite component reweighting

Work in a finite free box \(G\) containing the source supports and \(W_R\). Write \(\beta=\beta_c\), \(Q_0=Q_G(0)\), and \(Q_s=Q_G(s)\). The induced graph on a vertex set \(K\) has the same prescribed edge couplings as the full graph. Let \(a_0(K)\) be the intrinsic connected activity, with its factor two and four independently summed source weights, from [current-separator-clearing.md, (2)](../work/current-separator-clearing.md#collision-component-measure).

For every \(K\) with \(a_0(K)>0\), normalize its intrinsic source-tuple and two-current weights to obtain a conditional record law. Both currents in such a record use the induced graph on \(K\), and their union support is connected on all of \(K\). Define its softened-edge multiplicity by

\[
T_R=\sum_{e\in W_R:\,e\subseteq K}(n_{1,e}+n_{2,e}).
\tag{5}
\]

Changing \(\beta\) to \(\beta-s\) multiplies each intrinsic record weight by exactly \(e^{-\kappa(s)T_R}\). Thus

\[
a_s(K)=a_0(K)
\mathbb E_{0,K}^{\rm int}e^{-\kappa(s)T_R}.
\tag{6}
\]

Complete-component factorization in the two coupling fields now gives

\[
\frac{Q_s}{Q_0}
=\sum_K\nu_{0,G}(K)
\mathbb E_{0,K}^{\rm int}e^{-\kappa(s)T_R}
\frac{(Z_{s,G\setminus K}/Z_{0,G\setminus K})^2}
{(Z_{s,G}/Z_{0,G})^2}.
\tag{7}
\]

Every partition function here uses the normalized sourceless-current convention. No source normalizer is changed during the comparison.

The last quotient is at least one. To see this, differentiate its logarithm along the common softening path at parameter \(t\in[0,s]\):

\[
\frac{d}{dt}\log
\frac{(Z_{t,G\setminus K}/Z_{0,G\setminus K})^2}
{(Z_{t,G}/Z_{0,G})^2}
=2\sum_{e=uv\in W_R}
\left[G_{t,G}(u,v)
-\mathbf1_{\{e\subseteq G\setminus K\}}
G_{t,G\setminus K}(u,v)\right]\ge0.
\tag{8}
\]

The inequality is ordinary GKS domain comparison for nonnegative couplings. Terms incident to a deleted vertex have zero complement contribution. The quotient equals one at \(t=0\), proving the claim. Hence (7) implies

\[
\frac{Q_s}{Q_0}
\ge\mathbb E_{\nu_{0,G}}
\mathbb E_{0,K}^{\rm int}e^{-\kappa(s)T_R}.
\tag{9}
\]

This step uses no association property of current events and no sign assertion about a conditional fourth cumulant.

## From multiplicity to vertex occupation

Within the intrinsic record law, condition further on the source tuple, the union edge support, and the parity of each color on every edge. These conditions determine all source constraints and connectedness. The remaining current magnitudes factor over edges, because their weights are \(\beta^{n_1+n_2}/(n_1!n_2!)\).

For an active union edge, there are three parity cases:

* Parities \((0,0)\): excluding the state \((0,0)\) for the actual counts leaves partition sum \(\cosh^2\beta-1=\sinh^2\beta\), so the mean total multiplicity is \(2\beta\coth\beta\).
* Parities \((1,1)\): the partition sum is also \(\sinh^2\beta\), with the same mean.
* Mixed parities: the partition sum is \(\sinh\beta\cosh\beta\), and the mean is \(\beta(\coth\beta+\tanh\beta)\le2\beta\coth\beta\).

Inactive edges have zero multiplicity. Removing this further conditioning therefore gives

\[
\mathbb E_{0,K}^{\rm int}T_R
\le2\beta_c\coth\beta_c
\#\{e\in W_R:e\subseteq K\}
\le A_cN_R(K).
\tag{10}
\]

The last inequality uses the nearest-neighbor degree bound: each counted edge has both endpoints in \(K\cap V_R\), so there are at most \(3|K\cap V_R|\) such edges. The independent source sums and their weights only mix the conditional record laws; they do not affect this uniform bound.

Since \(x\mapsto e^{-\kappa(s)x}\) is convex, Jensen's inequality has the required direction:

\[
\mathbb E_{0,K}^{\rm int}e^{-\kappa(s)T_R}
\ge e^{-\kappa(s)\mathbb E_{0,K}^{\rm int}T_R}
\ge e^{-A_c\kappa(s)N_R(K)}.
\tag{11}
\]

Combining (9) and (11) proves the first inequality of (2) in each finite outer box.

## Critical passage and consequence

Fix \(R,s\) before exhausting the outer box. The finite critical collision-component laws converge in total variation by the escape theorem. The occupation observable is bounded by the fixed finite number \(|V_R|\), so its exponential expectation converges. Both deficits converge through finite spin moments; the softened state is the unique finite-local-tilt state described in the thermal-shell theorem, and \(Q_R(0)>0\). Passing the finite inequality to the limit, then applying that theorem's estimate, proves (2). No limiting law of internal current multiplicities is needed.

On \(\{N_R\le u\}\), the exponential is at least \(e^{-A_c\kappa(s)u}\); this proves (3). Applying Jensen once more to the bounded critical occupation gives

\[
e^{-A_c\kappa(s)\mathbb E N_R}
\le\mathbb E e^{-A_c\kappa(s)N_R}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\},
\]

which proves (4).

For the deterministic staircase \(s_R\downarrow0\) specified in the thermal-shell theorem, set \(\kappa_R=\kappa(s_R)\). Its proved ratio \(Q_R(s_R)/Q_R(0)\le CR^{-4}\) gives

\[
\boxed{
\nu_{R,\mathrm{crit}}
\left(N_R\le\frac{2\log R}{A_c\kappa_R}\right)
\le CR^{-2},
\qquad
\mathbb E_{\nu_{R,\mathrm{crit}}}N_R
\ge\frac{4\log R-\log C}{A_c\kappa_R}.
}
\tag{12}
\]

More generally, replacing \(2\) in the threshold by any fixed \(a<4\) gives the upper probability \(CR^{a-4}\).

There is also a compact clearing interpretation. Give each site of \(V_R\) an independent mark clock of rate \(A_c\kappa_R\). At time one the original critical collision component avoids all marked sites with probability at most \(CR^{-4}\), even though this per-site rate tends to zero. At the smaller rate

\[
\lambda_R=\frac{A_c\kappa_R}{\log R},
\]

concavity of \(x\mapsto x^{t/\log R}\) for fixed \(t>0\) and large \(R\) gives

\[
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-t\lambda_RN_R}
\le(CR^{-4})^{t/\log R},
\qquad
\limsup_{R\to\infty}
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-t\lambda_RN_R}
\le e^{-4t}.
\tag{13}
\]

By the exact vacuum-clearing transform, these are also bounds for the limits of finite-volume averaged remaining deficits divided by the original critical value, with the original four source coefficients retained. Outer free-box exhaustion is taken at each fixed \(R\) before the displayed large-\(R\) limit; no infinite-volume vacuum-current record law is assumed. The fixed compact vertex window misses every source support.

The scale \(\log R/\kappa_R\) is determined by the actual homogeneous subcritical masses through the proved staircase, rather than by a condition on an unknown collision observable. No comparison of that scale with \(R\) is proved. In particular, this argument does not establish \(\mathfrak m(s)/s\to\infty\), a superlinear occupation power, or a nonzero limiting fourth amplitude. The deterministic linear collar bound remains valid independently. No numerical experiment or script was used.
