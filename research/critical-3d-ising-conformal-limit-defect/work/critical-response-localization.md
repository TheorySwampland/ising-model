# Critical response localized to its charged skeleton

Research date: 2026-10-08. Exterior vacuum cancellation gives an exponential contact estimate for the actual critical nonzero-residue source skeleton, with all four original smooth profiles retained. An exact residue-vacuum clearing protocol turns this into a compact deletion-response estimate. A separate entropy chain rule localizes the endpoint response cost to deletion of that skeleton. The resulting bound is unchanged by adding arbitrary vacuum graphs through source-free bridges; a finite cubic example gives an unbounded improvement over the previous global vacuum-cost certificate. No positive macroscopic critical-endpoint estimate is claimed.

## Flow and fixed source mixture

Begin in a finite free zero-field ferromagnetic graph \(G\). Fix four nonnegative weights with pairwise disjoint supports, write \(w(\boldsymbol x)=\prod_{i=1}^4w_i(x_i)\), and let

\[
Q_u=-\kappa_{J(u)}(M_1,M_2,M_3,M_4)>0,
\qquad M_i=\sum_xw_i(x)\sigma_x.
\]

Only edges in a finite window \(W\) change. Their tangent parameters follow

\[
t_e(u)=t_e(0)e^{-u},\qquad
J_e(u)=\operatorname{arctanh}t_e(u)\quad(e\in W),
\tag{1}
\]

and all other couplings remain fixed. The changed reference couplings are positive, so every finite \(u\) has the same allowed residue configurations. Put \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\).

The [four-charge flow representation](four-charge-flow.md) gives the vacuum and charged normalizers

\[
\Psi_{0,u}(H)=\sum_{\operatorname{div}r=0\text{ on }H}
\prod_{e\in E(H)}t_e(u)^{h(r_e)},
\]
\[
\mathcal A_u=\sum_{\boldsymbol x}w(\boldsymbol x)
\sum_{\operatorname{div}r=-\sum_i\mathbf1_{x_i}\ (4)}
\prod_{e\in E(G)}t_e(u)^{h(r_e)},
\qquad Q_u=\frac{2\mathcal A_u}{\Psi_{0,u}(G)}.
\tag{2}
\]

Normalize the second sum jointly over its original ordered source tuple and its residue field; denote this source law by \(\rho_u\). It is the exact collision-conditioned four-source mixture, not a new choice of endpoint weights. Under it, all four distinct marks belong to one component \(K\) of nonzero-residue edges. This \(K\) is the skeleton \(K_{\rm sk}\), not the larger filled current component.

Let \(S=(\boldsymbol x,K,r|_{E(K)})\) be the complete internal skeleton record, let \(\eta_u\) be its law, and define

\[
T_W(S)=\sum_{e\in W\cap E(K)}h(r_e),\qquad
\Phi_H(u)=\frac{\Psi_{0,u}(H)}{\Psi_{0,0}(H)}.
\tag{3}
\]

Every crossing residue is zero. Conditional on \(S\), the exterior is an unrestricted vacuum residue flow on the induced complement \(G\setminus K\). The endpoint weights and every internal residue are already contained in \(S\).

## Exact skeleton contact transform

Complete-component factorization gives

\[
\boxed{
\frac{Q_\tau}{Q_0}
=\mathbb E_{\eta_0}\left[
e^{-\tau T_W(S)}
\frac{\Phi_{G\setminus K}(\tau)}{\Phi_G(\tau)}
\right].
}
\tag{4}
\]

The exterior quotient is at least one. To verify its sign, let \(\nu_{H,u}\) be the vacuum residue law on \(H\), and define its window degree mean

\[
M_H(u)=\mathbb E_{\nu_{H,u}}
\sum_{e\in W\cap E(H)}h(r_e).
\]

Write \(Z_H=2^{-|V(H)|}\sum_\sigma\exp(\sum_{e\in E(H)}J_e\sigma_e)\) for the normalized spin partition function, equivalently the sourceless-current sum. For a retained edge, direct differentiation of \(\Psi_0(H)=Z_H^2/\prod_{e\in E(H)}\cosh^2J_e\) gives

\[
\mathbb E_{\nu_{H,u}}h(r_e)
=2a_e(u)[G_{H,u}(e)-t_e(u)],
\qquad a_e(u)=\frac{t_e(u)}{1-t_e(u)^2}.
\tag{5}
\]

Domain GKS therefore gives the nonnegative deletion mean

\[
\mathcal M_W(u,K):=M_G(u)-M_{G\setminus K}(u)\ge0.
\tag{6}
\]

It includes edges incident to a deleted vertex with zero complement contribution. Since

\[
\frac{d}{du}\log\frac{\Phi_{G\setminus K}(u)}{\Phi_G(u)}
=\mathcal M_W(u,K),
\]

the quotient in (4) starts at one and increases. Consequently

\[
\boxed{
\mathbb E_{\eta_0}e^{-\tau T_W}
\le\frac{Q_\tau}{Q_0}.
}
\tag{7}
\]

On the cubic lattice, put \(V(W)=\{z:z\text{ is an endpoint of some }e\in W\}\) and \(N_W^{\rm sk}=|K\cap V(W)|\). Each active degree is at most two, and at most \(3N_W^{\rm sk}\) window edges can have both endpoints in \(K\). Thus \(T_W\le6N_W^{\rm sk}\), and

\[
\boxed{
\mathbb E_{\eta_0}e^{-6\tau N_W^{\rm sk}}
\le\frac{Q_\tau}{Q_0}.
}
\tag{8}
\]

This estimate has no current-magnitude Jensen step and no filled-component decoration term.

## Entropy chain rule

Define reverse relative entropies along the same tangent cooling by

\[
B_p(\tau)=D(\rho_0\Vert\rho_\tau),\qquad
B_0^H(\tau)=D(\nu_{H,0}\Vert\nu_{H,\tau}),\qquad
\mathcal K(\tau)=D(\eta_0\Vert\eta_\tau).
\]

These are finite because the supports do not change. Let

\[
L(\tau)=\log\frac{Q_0}{Q_\tau},\qquad
\delta_0=-\left.\frac{d}{du}\log Q_u\right|_{u=0}
=\sum_{e\in W}a_e(0)\partial_{J_e}\log Q_0\ge0.
\tag{9}
\]

The exact exponential-family identity is \(L=\tau\delta_0+B_0^G-B_p\). Conditional exterior factorization gives the full entropy chain rule

\[
\boxed{
B_p(\tau)=\mathcal K(\tau)
+\mathbb E_{\eta_0}B_0^{G\setminus K}(\tau).
}
\tag{10}
\]

The expectation is under the original skeleton mixture. In particular, the random charge vector and endpoints are not marginalized away before taking this relative entropy.

For a deterministic \(K\), put \(\mathcal E_W(\tau,K)=B_0^G(\tau)-B_0^{G\setminus K}(\tau)\). The vacuum exponential-family formula gives an exact local expression and an upper bound:

\[
\boxed{
\mathcal E_W(\tau,K)
=\tau\mathcal M_W(0,K)
-\int_0^\tau\mathcal M_W(u,K)\,du
\le\tau\mathcal M_W(0,K).
}
\tag{11}
\]

No nonnegative sign is asserted for \(\mathcal E_W\). Only the deletion mean in (6) is known to be nonnegative. Combining (9)–(11) proves the concrete endpoint bound

\[
\boxed{
\delta_0\ge
\left[\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\eta_0}\mathcal M_W(0,K)\right]_+
\ge
\left[\frac{L(\tau)}{\tau}
-\mathbb E_{\eta_0}\mathcal M_W(0,K)\right]_+.
}
\tag{12}
\]

Its cost is an explicit two-point deletion observable of the original source skeleton, rather than the vacuum entropy of the whole window. Formula (5) specifies that observable completely. The positive skeleton relative entropy can be retained when additional information is available.

For comparison with a differential formulation, set \(F_u(S)=T_W(S)-\mathcal M_W(u,K)\). Conditional expectation gives \(-\partial_u\log Q_u=\mathbb E_{\eta_u}F_u\). Conditional variance gives

\[
\frac{d^2}{du^2}(B_0^G-B_p)
=\mathbb E_{\eta_u}\left[
\operatorname{Var}_{\nu_{G,u}}D_W
-\operatorname{Var}_{\nu_{G\setminus K,u}}D_W
\right]-\operatorname{Var}_{\eta_u}F_u,
\tag{13}
\]

where \(D_W=\sum_{e\in W}h(r_e)\), restricted to the relevant graph. This identity retains the source-skeleton fluctuation subtraction; dropping it is an additional loss, not an automatic cancellation.

## A quadratic deletion bound

There is also a positive bound on the deletion variance difference, expressed through two-point losses. Fix \(u,K\), write \(D=G\setminus K\), and set

\[
p_e=a_e(G_G(e)-t_e),\qquad
p_e^D=\mathbf1_{\{e\subseteq D\}}a_e(G_D(e)-t_e).
\]

The coefficients are evaluated at \(u\). The single-Ising parity coefficient law gives \(0\le p_e^D\le p_e<1/2\); the last inequality follows also from \(G_G(e)\le1\) and \(p_e\le t_e/(1+t_e)\). Extend \(G_D(x,y)\) by zero if either marked vertex was deleted. For \(e=vw\), \(f=xy\), define the nonnegative crossing-product loss

\[
\mathcal C_u(K;e,f)=
G_G(v,x)G_G(w,y)+G_G(v,y)G_G(w,x)
-G_D(v,x)G_D(w,y)-G_D(v,y)G_D(w,x).
\tag{14}
\]

If both edges lie in \(D\), the clock identities write the energy covariance as \(c_- - c_+\) and the crossing-product sum as \(c_-+c_+\). Each character expectation increases when the deleted couplings are restored. Hence

\[
|\operatorname{Cov}_G(E_e,E_f)-\operatorname{Cov}_D(E_e,E_f)|
\le\mathcal C_u(K;e,f).
\tag{15}
\]

If either edge meets \(K\), the complement term vanishes and the established energy product bound gives the required one-sided version. This argument does not assume domain monotonicity of energy covariance.

The vacuum residue normalizer is the square of the Ising parity normalizer. Thus its window-degree variance is twice the parity-count variance. The [exact parity covariance formula](../msg/critical-shell-response.md#vacuum-variance), together with \(p(1-p)-q(1-q)\le p-q\) for \(0\le q\le p<1/2\), yields

\[
\operatorname{Var}_{\nu_{G,u}}D_W
-\operatorname{Var}_{\nu_{D,u}}D_W
\le\mathcal Z_W(u,K),
\]
\[
\mathcal Z_W(u,K):=
\mathcal M_W(u,K)
+2\sum_{\substack{e,f\in W\\e\ne f}}
a_e(u)a_f(u)\mathcal C_u(K;e,f)\ge0.
\tag{16}
\]

The pair sum is ordered. Integrating the second derivative of the vacuum entropy difference, whose value and first derivative vanish at zero, gives

\[
\mathcal E_W(\tau,K)
\le\mathcal F_W(\tau,K):=
\min\left\{\tau\mathcal M_W(0,K),
\int_0^\tau(\tau-u)\mathcal Z_W(u,K)\,du\right\}.
\tag{17}
\]

Consequently a refinement of (12) is

\[
\boxed{
\delta_0\ge
\frac{[L(\tau)+\mathcal K(\tau)
-\mathbb E_{\eta_0}\mathcal F_W(\tau,K)]_+}{\tau}.
}
\tag{18}
\]

All correlations in the cost are source-free correlations on the full graph or on the complement of the actual source skeleton. Formula (18) is a finite theorem; it asserts no macroscopic size for its positive part.

## Spatial mean cost

At a critical-dominated cubic background, the mean cost in (12) admits a direct spatial envelope. Let \(G_c\) denote the full critical propagator, choose \(K_{\rm IR}\) with \(G_c(x,y)\le K_{\rm IR}/(1+\|x-y\|_\infty)\), and put \(d(e,z)=\min_{x\in e}\|x-z\|_\infty\). Then

\[
\boxed{
0\le\mathcal M_W(0,K)
\le\min\left\{M_G(0),
C\sum_{z\in K}\sum_{e\in W}\frac1{(1+d(e,z))^2}\right\}.
}
\tag{19}
\]

To prove the spatial part, interpolate to zero every edge incident to \(K\). For vertices \(v,w\notin K\), the energy product bound applied to the probe \(\sigma_v\sigma_w\) gives

\[
G_G(v,w)-G_D(v,w)
\le\sum_{g=ab:\,g\cap K\ne\varnothing}J_g
[G_c(v,a)G_c(w,b)+G_c(v,b)G_c(w,a)].
\]

Assign each incident edge to one of its endpoints \(z\in K\). Critical GKS gives \(G_c(v,z')\le G_c(v,z)/\tanh\beta_c\) for neighboring \(z,z'\). At most six edges are assigned to one vertex, so the last display is at most

\[
C_*\sum_{z\in K}G_c(v,z)G_c(w,z),
\qquad C_*:=\max\{1,12\beta_c/\tanh\beta_c\}.
\]

The same bound holds with the zero extension when a marked vertex is deleted, by taking that vertex as one term of the sum. For a window edge outside \(K\), its contribution to (6) is twice \(a_e\) times this correlation loss. For an edge meeting \(K\), its contribution is at most \(2a_eG_G(e)\), so the same bound applies. Since \(a_e\le a_c:=\sinh\beta_c\cosh\beta_c\), (19) follows with \(C=2a_cC_*K_{\rm IR}^2\). The bound by \(M_G(0)\) follows from the definition and nonnegativity of the complement mean.

This envelope is a weighted occupation of the original skeleton. It does not replace that random skeleton by an unconditioned vacuum component.

## Critical compact skeleton contact

Apply (8) to the four original weights \(w_{i,R}(x)=b_Rf_i(x/R)\) and the fixed source-excluding physical shell of [fourth-monotone-response.md](fourth-monotone-response.md). Cooling that shell to \(\beta_c-s\) corresponds to

\[
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},
\qquad 0<s\le\beta_c/2.
\tag{20}
\]

This is the tangent parameter, not the current-magnitude parameter \(\log[\beta_c/(\beta_c-s)]\). Let \(\eta_{R,\mathrm{crit}}\) be the original critical internal-skeleton record law, let \(V_R=V(W_R)\), and put \(N_R^{\rm sk}=|K_{\mathrm{sk}}\cap V_R|\). The vertices of \(V_R\) lie in a fixed compact physical neighborhood scaled by \(R\), miss every source support at sufficiently large \(R\), and number at most \(CR^3\).

The thermal-shell estimate now gives

\[
\boxed{
\mathbb E_{\eta_{R,\mathrm{crit}}}
e^{-\tau(s)T_{W_R}}
\le\frac{Q_R(s)}{Q_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\},
}
\]
\[
\boxed{
\mathbb E_{\eta_{R,\mathrm{crit}}}
e^{-6\tau(s)N_R^{\rm sk}}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\}.
}
\tag{21}
\]

Here \(\mathfrak m(s)>0\) is the same homogeneous subcritical mass as in the shell theorem. The law on the left is the actual original critical source-skeleton law. Exterior zero-residue decorations have been excluded.

For its proved staircase \(s_R\downarrow0\), put \(\tau_R=\tau(s_R)\). The ratio is at most \(CR^{-4}\), so the usual exponential-event bound and Jensen give

\[
\boxed{
\eta_{R,\mathrm{crit}}
\left(N_R^{\rm sk}\le\frac{\log R}{3\tau_R}\right)
\le CR^{-2},
\qquad
\mathbb E_{\eta_{R,\mathrm{crit}}}N_R^{\rm sk}
\ge\frac{4\log R-\log C}{6\tau_R}.
}
\tag{22}
\]

For fixed \(t>0\), concavity of \(x^{t/\log R}\) also gives

\[
\limsup_{R\to\infty}
\mathbb E_{\eta_{R,\mathrm{crit}}}
\exp\left[-\frac{6t\tau_R}{\log R}N_R^{\rm sk}\right]
\le e^{-4t}.
\tag{23}
\]

This skeleton mark-avoidance estimate has the residue-clearing interpretation proved below. The previously established double-current clearing protocol uses the larger filled component; the two protocols and their transforms are not identified with each other.

The endpoint inequalities also pass to this original critical law. For example, (12) gives

\[
\boxed{
a_c\frac{\sum_{e\in W_R}\partial_{J_e}Q_R(0)}{Q_R(0)}
\ge\left[
\frac{\log(Q_R(0)/Q_R(s))}{\tau(s)}
-\mathbb E_{\eta_{R,\mathrm{crit}}}\mathcal M_{W_R}(0,K_{\mathrm{sk}})
\right]_+.
}
\tag{24}
\]

The deletion mean is evaluated in the critical state and its induced complement, as specified in (5)–(6). No presently proved estimate makes the right side of (24) uniformly positive at a useful continuum scale.

## Residue vacuum clearing

There is a finite deletion protocol whose contact variable is exactly the source skeleton. Sample one vacuum residue flow from the law with normalizer \(\Psi_{0,0}(G)\). For a deterministic vertex set \(B\), remove the union \(C_B\) of its nonzero-residue components meeting \(B\), including isolated marked vertices. Put \(D_B=G\setminus C_B\), and retain the original four source coefficients on this induced remainder. Then

\[
\boxed{
\mathbb E_{\nu_{G,0}}Q_{D_B}
=Q_G\,\eta_0(K_{\rm sk}\cap B=\varnothing).
}
\tag{24a}
\]

To prove this, let \(\alpha(K)\) be the intrinsic charged residue activity on a connected skeleton set \(K\), including the original four source sums but not a factor two. Let a complete record of the marked vacuum components have union \(C\) and intrinsic weight \(b(C,r)\). Its probability is \(b(C,r)\Psi_{0,0}(G\setminus C)/\Psi_{0,0}(G)\); every crossing residue is zero. Multiplying by one component summand of

\[
Q_{G\setminus C}
=\frac{2}{\Psi_{0,0}(G\setminus C)}
\sum_{K\subseteq G\setminus C}
\alpha(K)\Psi_{0,0}(G\setminus(C\cup K))
\]

leaves \(2b(C,r)\alpha(K)\Psi_{0,0}(G\setminus(C\cup K))/\Psi_{0,0}(G)\). The same weight results by first choosing the charged skeleton record and then revealing the marked vacuum components in its complement. Such a complement record exists exactly when \(K\cap B=\varnothing\). Summing proves (24a). A deleted source site simply has its original weight zeroed in \(Q_{D_B}\); no new test function is chosen.

Now assign independent exponential mark clocks of rates \(\lambda_z\ge0\) to a finite vertex window \(V\), independently of the vacuum residue flow. At time \(t\), clear all its components meeting a marked site. Averaging (24a) over the marks gives the exact transform

\[
\boxed{
\frac{\mathbb E Q_{D_t}}{Q_G}
=\mathbb E_{\eta_0}
\exp\left[-t\sum_{z\in V}\lambda_z\mathbf1_{\{z\in K_{\rm sk}\}}\right].
}
\tag{24b}
\]

For the compact source-excluding window \(V_R\), the rate \(6\tau_R\) at time one gives a normalized remaining-deficit limit at most \(CR^{-4}\). The smaller rate \(6\tau_R/\log R\) gives, for every fixed \(t>0\), a large-\(R\) upper limit at most \(e^{-4t}\) by (23). Both per-site rates tend to zero. These assertions refer to limits of the finite free-box averaged remaining deficits at each fixed \(R\), divided by \(Q_R(0)\), before taking \(R\to\infty\). They require no infinite-volume vacuum residue-flow record law.

## Passage through free boxes

The finite-volume identities use no infinite exterior law. At each fixed source scale and fixed \(W\), the established critical internal-flow lift in [four-charge-flow.md](four-charge-flow.md) gives total-variation convergence of the original skeleton record \(S\). Its state space is countable, since \(K\) is finite almost surely and every internal residue has four possible values. The observables \(T_W\) and \(N_W^{\rm sk}\) are bounded by \(2|W|\) and \(|V(W)|\), respectively.

For any fixed finite \(K\), each vacuum ratio \(\Phi_{G\setminus K}(u)\), its degree mean, and its finite-window derivatives converge through the unique critical Ising state with the indicated finite deletion and local tilt. For example,

\[
\Phi_H(u)=
\left\langle\exp\left[\sum_{e\in W\cap E(H)}
(J_e(u)-J_e(0))E_e\right]\right\rangle_{H,0}^{\!2}
\prod_{e\in W\cap E(H)}
\left(\frac{\cosh J_e(0)}{\cosh J_e(u)}\right)^2
\tag{25}
\]

uses only a bounded local spin tilt. There is no infinite partition function in this expression. Finite residue sums give the uniform bounds \(e^{-2|W|u}\le\Phi_H(u)\le1\), \(0\le M_H(u)\le2|W|\), and \(0\le B_0^H(u)\le2|W|u\). They pass to these local limits.

The cooled skeleton law is also determined without an exterior-flow construction. At finite volume its density relative to the original law is

\[
\frac{d\eta_u}{d\eta_0}(S)
=\frac{e^{-uT_W(S)}\Phi_{G\setminus K}(u)}{\mathcal A_u/\mathcal A_0},
\qquad
e^{-2|W|u}\le\frac{d\eta_u}{d\eta_0}\le e^{2|W|u}.
\tag{26}
\]

The bound follows either by conditioning the full source-flow density or by noting that internal and exterior window degrees together are at most \(2|W|\). Both the numerator and its normalizing denominator lie in \([e^{-2|W|u},1]\). The denominator's limit is \((Q_u/Q_0)\Phi_G(u)>0\).

Each density in (26) converges on a fixed finite record, and the densities and their logarithms are uniformly bounded at fixed \(u,W\). Total-variation convergence of the original law therefore gives total-variation convergence of the cooled law and convergence of \(D(\eta_0\Vert\eta_u)\). The same boundedness and pointwise convergence pass the averaged vacuum entropies and the two-point deletion costs. Thus (4), (10)–(12), and (18) hold as fixed-scale free-box limits, and (21)–(24) follow. The large-source-scale limit is taken only afterwards. No infinite-volume vacuum-current or exterior residue-flow record is assumed.

In those critical formulas, \(B_p\) and \(B_0^H\) mean the scalar limits of the finite full-flow entropies, equivalently their finite-window logarithmic-normalizer and mean expressions. They are not relative entropies of unconstructed global infinite flow laws. The skeleton entropy \(D(\eta_0\Vert\eta_u)\) is an actual relative entropy of the constructed countable-record laws, justified by the bounded density and logarithm in (26).

## Exact removal of a spectator cost

The localization has a concrete gain even before estimating critical geometry. Attach an arbitrary finite zero-field vacuum graph \(H\) to a core containing every source support by a single bridge. All source charges lie on the core side and sum to zero modulo four. The bridge therefore has residue zero under both the vacuum law and the charged law. The residue normalizers factor across it.

The source skeleton remains entirely in the core. Its law is unchanged by any cooling confined to \(H\), and the exterior vacuum on \(G\setminus K\) retains exactly the same \(H\) factor as the full vacuum. Accordingly both \(\mathcal E_W(\tau,K)\) and \(\mathcal M_W(u,K)\) receive zero contribution from the spectator cooling. This cancellation holds for the original four independently summed core weights, with no change of their profiles. The unlocalized vacuum entropy may nevertheless grow with the spectator graph.

Here is an explicit family of finite induced cubic graphs attaining an unbounded gain. Take hubs \(A=(0,0,0)\), \(B=(0,0,1)\), and source leaves \((-1,0,0),(0,-1,0)\) at \(A\), and \((0,1,1),(0,0,2)\) at \(B\). The four source weights are unit point weights at these four listed leaves and remain fixed as \(m\) changes. Add the bottom line \((x,0,0)\), \(1\le x\le4m+1\), and, for \(1\le j\le m\), the two top vertices \((4j,1,0),(4j+1,1,0)\). The induced nearest-neighbor graph has \(m\) separated plaquettes on a bridge chain, attached to \(A\). The listed vertices introduce no other nearest-neighbor edges.

Cool the central bridge \(AB\) and all four edges of each plaquette from common tangent \(t_0\) to \(t_0z\); every other edge remains fixed. Put \(c>0\) for the product of the four source-leaf tangents. Every vacuum bridge residue is zero, each plaquette contributes \((1+t_0^4z^4)^2\), and the charged central bridge has residue two. Thus

\[
Q(z)=2ct_0^2z^2,\qquad
\frac{Q(e^{-\tau})}{Q(1)}=e^{-2\tau},\qquad
\delta_0=2.
\tag{27}
\]

For the cavity polynomials of the earlier endpoint note,

\[
H(z)=(1+t_0^4z^4)^m,
\qquad
P(z)=2ct_0^2z^2H(z)^2.
\]

Let \(b(\tau)>0\) be the centered logarithmic transform of a variable taking values zero and four with probabilities \(1/(1+t_0^4)\) and \(t_0^4/(1+t_0^4)\). Then \(B_0^G=2mb(\tau)\), so the old bound obtained by dropping the entire source entropy is

\[
\frac{[2\tau-2mb(\tau)]_+}{\tau},
\]

which becomes zero for fixed \(\tau>0\) and large \(m\). In contrast, the source skeleton record is the deterministic core tree, its relative entropy is zero, and its complement retains all plaquette vacuum factors. Thus \(B_0^{G\setminus K}=B_0^G\), \(\mathcal M_W(u,K)=0\), and (12) gives the exact endpoint response \(\delta_0\ge L/\tau=2\), independently of \(m\). This is a finite cubic gain from exterior cancellation, not a claim about a macroscopic critical-lattice exponent.

## Scope

The new critical spatial conclusion is the compact contact estimate (21)–(23) for the nonzero-residue source skeleton itself, together with the exact residue-clearing protocol (24a)–(24b). The entropy theorem supplies an endpoint bound through its original-law vacuum deletion footprint, with exact cancellation of bridge-attached spectators and the optional quadratic refinement (18). Estimating that footprint sufficiently to force a positive macroscopic critical-endpoint response remains open. No superlinear occupation power, mass exponent, or nonzero continuum fourth amplitude is inferred.
