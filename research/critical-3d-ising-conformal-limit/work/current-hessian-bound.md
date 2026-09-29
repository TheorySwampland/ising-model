# Current proof of a correlation Hessian bound

Written 2026-09-29. This note proves an upper bound on the mixed coupling derivative of an Ising two-point function by eight positive chains of two-point functions. Its proof uses the switching lemma, conditioning on a current component, and Griffiths and Lebowitz inequalities. It does not use monotonicity of a fourth cumulant. In particular, the bound can supply the Hessian input to a dilution argument without importing that separate monotonicity assertion.

The model and objective remain those of [the entry](../ENTRY.md) and [the full problem](../input/problem.md). The results below are finite-graph statements, with a fixed-observable infinite-volume passage described at the end. They do not by themselves prove a positive macroscopic thermal response or non-Gaussianity.

## Convention

Let \(V\) be a finite graph with distinct-endpoint edges and nonnegative dimensionless couplings \(K_e\). All Ising measures in the main proof are free and at zero field. Write

\[
w_K(n)=\prod_e\frac{K_e^{n_e}}{n_e!},
\qquad
Z_V^A=\sum_{\partial n=A}w_K(n),
\qquad Z=Z_V^\varnothing.
\]

Marked sets are interpreted by symmetric difference: for example \(xa=\{x\}\triangle\{a\}\), so \(xx=\varnothing\). Put

\[
G(x,y)=\langle\sigma_x\sigma_y\rangle=\frac{Z_V^{xy}}{Z}.
\]

Current connectivity refers to the support of the sum of the currents. An isolated vertex is its own component, and every vertex is connected to itself. For a vertex subset \(R\), \(G_R\) is the free correlation in its induced graph; set it to zero if an endpoint is absent. In particular \(G_R(y,y)=1\) when \(y\in R\).

We use the following elementary form of switching. For a function \(F\) of the summed current,

\[
\begin{aligned}
&\sum_{\substack{\partial n=A\triangle rs\\
\partial m=\varnothing}}
w_K(n)w_K(m)F(n+m)\mathbf1_{\{r\leftrightarrow s\}}\\
&\hspace{2em}=
\sum_{\substack{\partial n=A\\ \partial m=rs}}
w_K(n)w_K(m)F(n+m).
\end{aligned}
\tag{1}
\]

On the right, the \(rs\) current forces the indicated connection. The identity remains valid for \(r=s\), with the empty source set and the self-connection convention.

For an edge \(e=\{a,b\}\), let

\[
R_e(x,y)=\partial_{K_e}G(x,y)
=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_a\sigma_b).
\]

Subtracting the switched connected sum in (1) from the unrestricted sum gives the nonnegative current formula

\[
\boxed{
Z^2R_e(x,y)=
\sum_{\substack{\partial n=xy\triangle ab\\
\partial m=\varnothing}}
w_K(n)w_K(m)\mathbf1_{\{x\not\leftrightarrow y\}}.
}
\tag{2}
\]

This also handles overlaps among \(x,y,a,b\). If \(x=y\), both sides vanish. We can therefore assume \(x\ne y\) in the component argument.

## Occupation identity

Let \(f=\{c,d\}\), initially with \(K_f>0\), and let \(C_x=C_{n+m}(x)\). Then

\[
\boxed{
\frac1{Z^2}
\sum_{\substack{\partial n=xa\\ \partial m=\varnothing}}
w_K(n)w_K(m)\frac{n_f+m_f}{K_f}
\mathbf1_{\{c,d\in C_x\}}
=G(x,c)G(a,d)+G(x,d)G(a,c).
}
\tag{3}
\]

No distinctness is required among the marked labels, apart from \(c\ne d\) because \(f\) is an edge.

To prove (3), remove one unit of current on \(f\). The factorial weight gives \(n_fw_K(n)/K_f=w_K(n-\mathbf1_f)\), and similarly for \(m\). For a reduced pair of currents, write \(E_c=\{x\leftrightarrow c\}\) and \(E_d=\{x\leftrightarrow d\}\).

Removing the unit from \(n\) leaves source sets \(xa\triangle cd,\varnothing\). Reinstating \(f\) puts both \(c,d\) in the root component exactly when \(E_c\cup E_d\) holds for the reduced pair. Thus this contribution is the current sum with indicator \(\mathbf1_{E_c\cup E_d}\).

Removing the unit from \(m\) leaves source sets \(xa,cd\). These force \(c\leftrightarrow d\), so the required event is \(E_c\). Switch the pair \(cd\) between the currents using (1). The resulting source sets are \(xa\triangle cd,\varnothing\), and its indicator is

\[
\mathbf1_{E_c}\mathbf1_{\{c\leftrightarrow d\}}
=\mathbf1_{E_c\cap E_d}.
\]

Adding the two contributions uses the pointwise identity

\[
\mathbf1_{E_c\cup E_d}+\mathbf1_{E_c\cap E_d}
=\mathbf1_{E_c}+\mathbf1_{E_d}.
\]

Switching \(xc\) in the first remaining sum gives \(Z_V^{xc}Z_V^{ad}\); switching \(xd\) in the second gives \(Z_V^{xd}Z_V^{ac}\). Division by \(Z^2\) proves (3). If two marked labels coincide, the same argument uses symmetric differences and the self-connection convention; there is no division by a marked-point correlation. At \(K_f=0\), the expressions after removal of a unit define the continuous extension.

## Covariance component expansion

For \(x,a\in S\subset V\), let

\[
T_{x,a}(S)=
\sum_{\substack{n,m\text{ on }E(S)\\
\partial n=xa,\ \partial m=\varnothing}}
w_K(n)w_K(m)
\mathbf1_{\{C_{n+m}(x)=S\}}.
\]

This includes \(a=x\), when both internal currents are sourceless. Decomposing a pair with sources \(xa,\varnothing\) by its root component gives

\[
\sum_{S\supset\{x,a\}}T_{x,a}(S)(Z_{V\setminus S}^{\varnothing})^2
=Z_V^{xa}Z.
\tag{4}
\]

For an edge \(e\), let \(\operatorname{or}(e)\) contain its two orientations. Equation (2) has the exact expansion

\[
\boxed{
R_e(x,y)=
\sum_{(a,b)\in\operatorname{or}(e)}
\sum_{\substack{x,a\in S\\ y,b\notin S}}
\frac{T_{x,a}(S)(Z_R^\varnothing)^2}{Z^2}
G_R(y,b),
\qquad R=V\setminus S.
}
\tag{5}
\]

Indeed, on the event \(x\not\leftrightarrow y\), the component \(S=C_x\) contains exactly one endpoint of \(e\). Its current source parity is even, while the occurrences of \(x\) and \(y\) contribute one and zero, respectively. Thus exactly one of the occurrences of \(a,b\) must be in \(S\). This parity statement also holds when a marked label occurs twice. Orient the edge so that \(a\in S\), \(b\notin S\). The internal sources are \(xa,\varnothing\); the external sources are \(yb,\varnothing\). Both currents vanish on crossing edges, giving the factor in (5). An orientation with conflicting inclusion and exclusion conditions contributes nothing.

## Edge differentiation

Differentiate the exact sum (5) before bounding any of its factors. Initially take all couplings strictly positive. For a fixed orientation and component, put

\[
A_S=\frac{T_{x,a}(S)(Z_R^\varnothing)^2}{Z^2},
\qquad W_S=A_SG_R(y,b).
\]

There are three possibilities for the differentiated edge \(f=\{c,d\}\).

If \(f\) lies inside \(S\), only \(T_{x,a}(S)\) and the full normalizer depend on it. Hence

\[
\partial_{K_f}W_S
=\frac{(\partial_{K_f}T_{x,a}(S))(Z_R^\varnothing)^2}{Z^2}
G_R(y,b)-2G(c,d)W_S.
\tag{6}
\]

Drop the nonpositive second term. The derivative of \(T\) is a nonnegative current sum. We may now use \(G_R(y,b)\le G(y,b)\), discard the exclusions on \(S\), and apply (3). The sum of these internal-edge contributions is at most

\[
G(y,b)\,[G(x,c)G(a,d)+G(x,d)G(a,c)].
\tag{7}
\]

If \(f\) lies inside \(R\), differentiation gives

\[
\partial_{K_f}W_S
=A_S\,\partial_{K_f}G_R(y,b)
+2[G_R(c,d)-G(c,d)]W_S.
\tag{8}
\]

The second term is nonpositive by Griffiths monotonicity. The ordinary four-point upper bound gives

\[
\partial_{K_f}G_R(y,b)
\le G_R(y,c)G_R(b,d)+G_R(y,d)G_R(b,c).
\]

Bound these correlations by their full-domain values. Equation (4), after discarding restrictions, gives \(\sum_S A_S\le G(x,a)\). Thus the sum of the surviving external-edge contributions is at most

\[
G(x,a)\,[G(y,c)G(b,d)+G(y,d)G(b,c)].
\tag{9}
\]

If \(f\) crosses between \(S\) and \(R\), all numerator factors in \(W_S\) are independent of \(K_f\): the crossing current counts in this component term are zero. Only the normalizer varies, so

\[
\partial_{K_f}W_S=-2G(c,d)W_S\le0.
\tag{10}
\]

Equations (6)–(10) cover every edge, including edges sharing endpoints with \(e\) or with the marked sites. They do not differentiate a comparison inequality or assume that a spin covariance is monotone under removal of edges.

## Hessian bound

Define the eight-term chain sum

\[
\begin{aligned}
\mathcal P_{e,f}(x,y)=
\sum_{\substack{(a,b)\in\operatorname{or}(e)\\
(c,d)\in\operatorname{or}(f)}}
\bigl[
G(x,a)G(b,c)G(d,y)
+G(x,c)G(d,a)G(b,y)
\bigr].
\end{aligned}
\]

Summing (7) and (9) over the two orientations of \(e\) proves

\[
\boxed{
\partial_{K_f}\partial_{K_e}G(x,y)
\le\mathcal P_{e,f}(x,y).
}
\tag{11}
\]

For \(x=y\), the left side is zero, so this case also holds. The proof allows all other coincidences among marked labels. Nonnegative couplings, including zero, follow by continuity of finite-volume spin moments and their coupling derivatives.

The same-edge identity is sharper and supplies a useful sign:

\[
\boxed{
\partial_{K_e}^2G(x,y)
=-2G(a,b)R_e(x,y)\le0.
}
\tag{12}
\]

It follows by differentiating with respect to the binary variable \(\sigma_a\sigma_b\), whose square is one, together with \(R_e\ge0\).

For a nonnegative finite spin weight, put

\[
M=\sum_x f_x\sigma_x,\qquad
\chi_f=\mathbb E[M^2],\qquad
F_u=\mathbb E[M\sigma_u].
\]

Let \(F_e=\max_{u\in e}F_u\), and set \(S_{e,f}=\sum_{u\in e,v\in f}G(u,v)\). Summing (11) against \(f_xf_y\) gives the more precise weighted form

\[
\boxed{
\begin{aligned}
\partial_{K_f}\partial_{K_e}\chi_f
&\le
2\sum_{\substack{a\in e\\c\in f}}
F_aF_c\,G(e\setminus\{a\},f\setminus\{c\})\\
&\le2F_eF_fS_{e,f}.
\end{aligned}
}
\tag{13}
\]

In the first line the two singleton sets denote their remaining endpoints. In particular, if \(F_u\le M_0\) over the relevant endpoints, the bound is \(2M_0^2S_{e,f}\). At every weakened coupling configuration \(0\le K'\le K\), Griffiths monotonicity bounds its profiles and correlations by those at \(K\), so the same base-model right side controls the entire lower rectangle. The exact diagonal remains nonpositive there.

## Independent source route

There is an independent primary-source route with a slightly larger constant. [Aizenman–Fernández, Proposition 5.2, equation (5.4), printed page 425](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), bounds a third cumulant of one spin and two spin pairs at nonnegative magnetic fields by positive terms of the form

\[
\operatorname{Cov}_h(\sigma_x,\sigma_a)\,
G_0(b,c)\,\langle\sigma_d\rangle_h
\]

and its indicated permutations. The source introduces site-dependent fields \(h_z\ge0\) on printed pages 407–408. Although Section 5 announces translation invariance for its later applications, the proof of this local proposition on pages 425–427 uses only switching, conditioning on a current component, and correlation inequalities from the preceding finite-system development. The same proof therefore applies to the finite graphs and nonuniform nonnegative fields used here. The marked-label statement includes coincidences.

Apply that local inequality with a dimensionless field \(h>0\) only at \(y\), and put \(\tau=\tanh h\). Spin-flip symmetry gives exactly

\[
\langle\sigma_z\rangle_h=\tau G_0(y,z),
\qquad
\langle\sigma_z\sigma_w\rangle_h=G_0(z,w),
\]

\[
\operatorname{Cov}_h(\sigma_x,\sigma_a)
=G_0(x,a)-\tau^2G_0(x,y)G_0(a,y)
\le G_0(x,a).
\tag{14}
\]

The identity for the magnetization remains true as the original edge couplings vary with \(h\) fixed. Consequently

\[
\partial_{K_f}\partial_{K_e}\langle\sigma_x\rangle_h
=\tau\,\partial_{K_f}\partial_{K_e}G_0(x,y).
\]

Every term of the source bound has one magnetization factor and hence one factor \(\tau\). Cancel it and use (14). This includes cases where \(y\) is an endpoint of a differentiated edge; no site was removed or pinned in this argument.

For completeness, the permutation formula (5.4) has twelve chain contributions counted with their numerical coefficients. Average it over endpoint swaps within \(e\), within \(f\), and exchange of the two edges. These symmetries preserve the Hessian and act transitively on the eight formal chain patterns in \(\mathcal P_{e,f}\). The resulting bound is at most \((3/2)\mathcal P_{e,f}\), and in particular at most \(2\mathcal P_{e,f}\). Coincident labels can be substituted after this formal symmetrization. This supplies the conservative independent estimate

\[
\partial_{K_f}\partial_{K_e}\chi_f
\le4F_eF_fS_{e,f}.
\tag{15}
\]

The direct current proof above gives the smaller constant in (13). Neither argument requires a sign for the coupling derivative of a fourth cumulant.

## Scope and review

For finitely supported spin weights and finitely many differentiated edges, every quantity in (11)–(13) is a finite combination of spin moments. Increasing free boxes therefore passes these inequalities to their free infinite-volume limits. This fixed-observable passage does not exchange a thermodynamic limit with a growing support or a random deleted set.

An upper Hessian bound is sufficient for the second-order error estimate in a Bernoulli dilution argument, while (12) prevents its diagonal error from having first order in the dilution parameter. It does not prove monotonicity of \(-U_4\) under coupling increases, nor transfer Gaussianity from a critical model to every model with weakened couplings. Those are different assertions.

The occupation identity and component differentiation received independent algebraic checks before this note was written. Two reviewers then checked the complete written proof, including repeated labels, zero couplings, the weighted constant, the diagonal sign, and the independent source route. They identified one missing plus sign in (8), which was corrected before final approval. The coordinating agent also reviewed the complete proof. The reproducible [exact checker](current-hessian-check.py), using random seed 622, checks 93,705 instances of (11) on 100 six-vertex graphs, including overlapping marked labels and ordered edge pairs, at \(\tanh K=1/2\). The comparisons use integer numerators over the common partition denominator; all passed, including a rerun after the original stdin check was saved to the file. These checks supplement the proof.
