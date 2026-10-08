# Spatial clock response from source-flow cancellation

Research date: 2026-10-08. This note proves a finite-volume spatial refinement of the [normalized clock derivative bound](clock-derivative-bound.md). The response of a positive clock character to a bond is screened by the probability that the bond carries nonzero flow in its source-flow region. It also gives a spatial envelope for a positive-background third energy cumulant. All partition normalizations are retained. No signed extension, source-flow association, or unproved component escape estimate is used.

## Finite flow representation

Let \(G=(V,E)\) be a finite free zero-field Ising graph with \(J_e\ge0\). Its two-replica clock model has spins \(\theta_x\in\frac\pi2\mathbb Z/(2\pi\mathbb Z)\) and exponent \(2\sum_eJ_e\cos(\theta_u-\theta_v)\). Orient each edge and put \(t_e=\tanh J_e\). The exact edge expansion is

\[
e^{2J_e\cos\delta}
=\cosh^2J_e\sum_{r=0}^3t_e^{d(r)}e^{ir\delta},
\qquad d(0)=0,\quad d(1)=d(3)=1,\quad d(2)=2.
\tag{1}
\]

A flow is an assignment \(r\in(\mathbb Z/4\mathbb Z)^E\), with divergence understood modulo four. For a charge \(p\in(\mathbb Z/4\mathbb Z)^V\), define

\[
\Psi_p=\sum_{\operatorname{div}r=p}\prod_et_e^{d(r_e)},
\qquad
c_p=\langle\cos(p\cdot\theta)\rangle_J^{\mathrm{clk}}.
\]

Zero edges force \(r_e=0\). Character orthogonality and reversal \(r\mapsto-r\) give \(\Psi_p=\Psi_{-p}\) and

\[
c_p=\frac{\Psi_p}{\Psi_0}.
\tag{2}
\]

When \(\Psi_p>0\), let \(\mathbb P_p\) be the normalized flow law with divergence \(p\). Set \(S=\{x:p_x\ne0\}\), and let \(K_p\) be the union of occupied-flow components meeting \(S\), where occupied means \(r_e\ne0\). For \(p=0\), define \(K_0=\varnothing\).

For four distinct sites carrying charge \(+1\), every occupied component has total charge zero modulo four. A component therefore cannot contain exactly one, two, or three marks. All four marks belong to one component, so \(K_p\) is connected. For general charges, the union definition is essential: opposite charges may belong to separate source components. No additional connectivity conditioning is imposed on \(\mathbb P_p\).

## Exact exterior cancellation

Condition on \(K_p=A\). All crossing edges have zero flow. The flow inside \(A\) has divergence \(p\), with every occupied component and every vertex of \(A\) connected to a source in \(S\). The exterior flow is an unrestricted vacuum flow on the induced graph \(G\setminus A\). These restrictions factor: for a suitable nonnegative internal weight \(H_p(A)\),

\[
\mathbb P_p(K_p=A)
=\frac{H_p(A)\Psi_0(G\setminus A)}{\Psi_p(G)},
\tag{3}
\]

and the conditional exterior law is exactly \(\mathbb P_0^{G\setminus A}\). In particular, conditioning on the source region imposes no condition on how the exterior vacuum components connect among themselves.

Fix a response edge \(e=uv\) with \(J_e>0\), and abbreviate \(t=t_e\), \(G_e=\langle\sigma_u\sigma_v\rangle_J\), and \(d_e=d(r_e)\). The vacuum edge-degree mean is

\[
a_e:=\mathbb E_0d_e
=\frac{2t(G_e-t)}{1-t^2}.
\tag{4}
\]

Indeed, the uniform-clock partition function equals both \(\prod_f\cosh^2J_f\,\Psi_0\) and the square of the uniform-Ising partition function. Differentiating its logarithm gives \(2G_e=2t+(1-t^2)\mathbb E_0d_e/t\).

If both endpoints of \(e\) lie outside \(A\), the corresponding conditional mean in (3) is at most \(a_e\). The value of \(t_e\) is unchanged, and ordinary ferromagnetic domain monotonicity gives \(G_{G\setminus A}(u,v)\le G_G(u,v)\) in formula (4). If \(e\) crosses the boundary of \(A\), its degree is zero. Its internal degree is at most twice the indicator that it carries nonzero flow. Define

\[
\pi_e(p)=\mathbb P_p(u,v\in K_p,\ r_e\ne0).
\]

The exterior event is disjoint from this active-source-edge event. Consequently

\[
\mathbb E_pd_e
\le2\pi_e(p)+a_e\,\mathbb P_p(u\notin K_p,\ v\notin K_p)
\le a_e+(2-a_e)\pi_e(p).
\tag{5}
\]

This argument uses vacuum-domain monotonicity, not monotonicity of the source-flow law. Retaining the subtraction of \(a_e\) is what allows the sharp coefficient below to multiply the active-edge probability rather than the larger endpoint-inclusion probability.

## Spatial derivative theorem

Differentiating the normalized ratio (2) gives the exact subtraction

\[
D_e\log c_p
=\frac{1-t^2}{t}(\mathbb E_pd_e-\mathbb E_0d_e).
\tag{6}
\]

Positive clock covariance gives its lower bound zero. Combining (4)–(6), including the vacuum subtraction, proves

\[
\boxed{
0\le D_e\log c_p
\le2(\coth J_e-G_e)\,
\mathbb P_p(u,v\in K_p,\ r_e\ne0).
}
\tag{7}
\]

This requires \(c_p>0\) and \(J_e>0\). Its coefficient is the same sharp local coefficient as in the earlier bound, now multiplied by a spatial event. If a region \(B\) contains all sources and misses at least one endpoint of \(e\), then

\[
D_e\log c_p
\le2(\coth J_e-G_e)\mathbb P_p(K_p\not\subseteq B).
\tag{8}
\]

Equations (7)–(8) do not themselves estimate this escape probability. A separately proved flow-component coupling or escape estimate can be inserted here; identifying that law with another graphical component is not assumed in this proof.

For four distinct positive charges, \(Q_J=-U_{4,J}=2c_p\), so (7) is the same bound on \(D_e\log Q_J\).

As an exact cancellation check, if \(e\) is a bridge and the charge on one side sums to zero modulo four, then every admissible source flow has \(r_e=0\). The screened derivative is therefore zero. A source-free vacuum appendage cannot create a response merely by supporting vacuum-current connections.

## Third energy cumulant

Take two arbitrary fixed probe pairs \(ab,cd\), put \(E_1=\sigma_a\sigma_b\), \(E_2=\sigma_c\sigma_d\), and let \(E_3=\sigma_u\sigma_v\) be the response edge. Define charges

\[
p_-=\mathbf1_a+\mathbf1_b-\mathbf1_c-\mathbf1_d,
\qquad
p_+=\mathbf1_a+\mathbf1_b+\mathbf1_c+\mathbf1_d.
\]

The established two-character identity is \(\operatorname{Cov}_J(E_1,E_2)=c_{p_-}-c_{p_+}\). Differentiation with the probes fixed gives their third joint cumulant. Since both character derivatives are nonnegative, (7) yields

\[
\boxed{
\left|\operatorname{cum}_J(E_1,E_2,E_3)\right|
\le2(\coth J_e-G_e)
\sum_{p\in\{p_-,p_+\}}c_p\,
\mathbb P_p(u,v\in K_p,\ r_e\ne0).
}
\tag{9}
\]

The two summands are retained with multiplicity if the charges coincide. Dropping the spatial factors replaces their sum by

\[
c_{p_-}+c_{p_+}
=G_J(a,c)G_J(b,d)+G_J(a,d)G_J(b,c).
\]

Thus (9) is a positive-background spatial refinement of that two-product envelope. It gives no signed-background third-cumulant theorem.

## Zero case, source weight, and limit

If \(p=0\), then \(c_p=1\), \(K_p=\varnothing\), and both sides of (7) vanish. If \(c_p=0\) with \(J_e>0\), the charge constraint has no admissible flow on the positive-edge support. Varying this positive edge locally does not change that support, so \(D_ec_p=0\). In the undivided version of (7), or in (9), a zero-source-partition summand is defined to be zero; no conditional law is required for it.

At \(J_e=0\), the degree derivative coordinate is singular and these screening formulas are not asserted. An absent edge can produce a nonzero first response: for a graph consisting of one initially absent edge and its opposite endpoint charges, \(c_p(J_e)=\tanh J_e\). The earlier undivided clock derivative bound remains available there.

For any fixed finite nonnegative combination \(C=\sum_pw_pc_p>0\), choose \(p\) with probability \(w_pc_p/C\), then sample its source-flow law. Summing the undivided form of (7) proves the same logarithmic screen for \(C\), with the event averaged under this exact mixture. This includes four fixed nonnegative lattice smearings, with repeated labels interpreted modulo four. There is no source-count factor.

The theorem is finite-volume. Its left side and local coefficient have the established fixed-source critical limits. A uniform finite-volume escape bound may be applied before taking that limit, or a separately proved component-set limit may identify the probability on the right. No infinite flow law, uniform macroscopic escape, or nonzero critical fourth amplitude is supplied solely by (7).

## Review

The independent [actual-file review](clock-flow-screening-review.md) passed the final active-edge event, exterior factorization, exact coefficient, zero cases, source mixtures, and limit scope. It also records an exact one-edge example attaining the third-energy bound. No numerical scan was used.
