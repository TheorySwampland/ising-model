# Queried-edge cost floor and homogeneous refund

Research date: 2026-10-08. The actual complete stopping-record deletion cost cannot be negligible relative to the positive term in its entropy certificate. Every queried response edge loses its entire positive vacuum degree mean. The exact entropy identity also retains a cooled contribution from those edges, and a homogeneous comparison refunds it. The compulsory queried-edge cost cancels to a coefficient bounded by \(C\sqrt\tau\) at small cooling parameter \(\tau\). The retained-edge deletion loss remains uncontrolled at the source scale.

## Fixed original law

Use the four original nonzero nonnegative smooth separated profiles, the unchanged product weights \(\prod_i b_Rf_i(x_i/R)\), and the prescribed homogeneous three-dimensional nearest-neighbor critical free state. Fix the source scale \(R\), a finite response window \(W\), and the deterministic complete charge-stopping rule. Its original critical record law is \(\zeta_0\). A record has queried edges \(F\), including every queried edge with zero residue, and exposed residues \(\eta\).

Write
\[
t_c=\tanh\beta_c,\qquad
a_c=\frac{t_c}{1-t_c^2},\qquad
m_*=\frac{2t_c}{1+t_c},
\]
\[
N=N_{F,W}=|F\cap W|,\qquad
T=T_{F,W}=\sum_{e\in F\cap W}h(\eta_e),
\qquad h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\tag{Q1}
\]
Thus \(0\le T\le2N\le2|W|\). For \(u\ge0\), cool tangents on \(W\) by \(t_e(u)=t_ce^{-u}\), leaving all other couplings at \(\beta_c\). Let \(\mathcal M_W(u,F)\) be the full vacuum window-degree mean minus the mean after deleting \(F\), in that cooled background. The retained accepted comparison gives \(\mathcal M_W(u,F)\ge0\), edge by edge.

For \(\tau>0\), retain the actual limiting quantities
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\mathcal K(\tau)=D_{\mathrm{KL}}(\zeta_0\Vert\zeta_\tau),\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0,
\]
and abbreviate
\[
S(\tau)=\frac{L(\tau)+\mathcal K(\tau)}\tau,
\qquad
\overline{\mathcal M}_{\tau}(F)
=\frac1\tau\int_0^\tau\mathcal M_W(u,F)\,du.
\tag{Q2}
\]
All expectations below use \(\zeta_0\), including those of costs evaluated in a cooled background. The [critical stopping-entropy theorem](../work/stopping-core-cost.md#actual-critical-stopping-entropy) already constructs these quantities by bounded local spin tilts and fixed-scale record convergence.

## Exact queried-edge contribution

Translation and cubic symmetry make the critical nearest-neighbor vacuum degree mean a constant
\[
v_c=2a_c\,[G_c(0,e_1)-t_c].
\tag{Q3}
\]
Every queried response edge is absent after deletion. Its exact loss is therefore \(v_c\), regardless of its observed residue. For the retained response edges, set
\[
\mathcal M_W^{\mathrm{ret}}(F)
=2a_c\sum_{\substack{e=xy\in W\\e\notin F}}
[G_c(x,y)-G_{c,F}(x,y)]\ge0,
\]
where \(G_{c,F}\) is the covariance after deleting the finite edge set \(F\). The exact split is
\[
\boxed{
\mathcal M_W(0,F)=v_cN+\mathcal M_W^{\mathrm{ret}}(F)
\ge v_cN\ge\frac{v_c}{2}T.
}
\tag{Q4}
\]
This uses the actual vacuum loss, rather than an enclosing-set estimate.

The constant is strictly positive with an explicit elementary lower bound. Retain one plaquette containing a nearest-neighbor edge and delete all other couplings. The plaquette correlation at common tangent \(t\) is
\[
G_{\square}(0,e_1)=\frac{t+t^3}{1+t^4}.
\]
GKS and the critical free limit give
\[
\boxed{
\frac{2t_c^4}{1+t_c^4}\le v_c\le m_*<1.
}
\tag{Q5}
\]
Indeed, \(G_{\square}-t=t^3(1-t^2)/(1+t^4)\), which proves the lower bound after multiplication by \(2a_c\). The upper bound uses \(G_c(0,e_1)\le1\).

The previously defined optimized prediction cost \(\mathfrak C_W^{\mathrm{pred}}(U)\) and clipped screen cost \(\mathcal I_W(U)\), with \(U=V(F)\), also have pointwise floors:
\[
\boxed{
\mathfrak C_W^{\mathrm{pred}}(U)\ge m_*N,
\qquad \mathcal I_W(U)\ge m_*N.
}
\tag{Q6}
\]
Every admissible enclosing set contains \(U\), so its interior-edge term pays \(m_*\) for every edge of \(F\cap W\). Every such edge also has distance zero from \(U\), where the clipped screen profile equals \(m_*\). Taking the infimum in the first cost preserves this floor. The same floor holds for their pointwise minimum.

More precisely, the two older costs contain a strict compulsory excess:
\[
\boxed{
\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
-\mathcal M_W(0,F)
\ge(m_*-v_c)N>0\quad\text{if }N>0.
}
\tag{Q6a}
\]
For each enclosing set, the queried edges contribute the displayed excess, and every other edgewise estimate still dominates its actual loss. The infimum preserves the inequality. The clipped screen has the same termwise property. Finally, finite energy at finite \(\beta_c\) gives \(G_c(0,e_1)<1\), hence \(m_*-v_c=2a_c[1-G_c(0,e_1)]>0\).

## Homogeneous cooled comparison

Define
\[
t(u)=t_ce^{-u},\qquad
\beta(u)=\operatorname{arctanh}t(u),\qquad
a(u)=\frac{t(u)}{1-t(u)^2},
\]
\[
v_{\mathrm{hom}}(u)
=2a(u)\,[G_{\beta(u)}^{\mathrm f}(0,e_1)-t(u)],
\qquad
\bar v_c(\tau)=\frac1\tau\int_0^\tau v_{\mathrm{hom}}(u)\,du.
\tag{Q7}
\]
These are ordinary homogeneous two-point quantities; they contain neither a charged record nor an unknown four-point amplitude.

At a queried edge \(e\in F\cap W\), the full cooled vacuum mean is
\[
2a(u)[G_{W,u}(e)-t(u)],
\]
where \(G_{W,u}\) is the covariance in the critically coupled state with only \(W\) cooled. Every edge of that background has coupling at least \(\beta(u)\), and the displayed edge has exactly that coupling. GKS gives \(G_{W,u}(e)\ge G_{\beta(u)}^{\mathrm f}(0,e_1)\). The other retained-edge losses are nonnegative. Consequently
\[
\boxed{
\mathcal M_W(u,F)\ge v_{\mathrm{hom}}(u)N,
\qquad
\overline{\mathcal M}_{\tau}(F)\ge\bar v_c(\tau)N.
}
\tag{Q8}
\]
The comparison is proved in finite free boxes first and passed through the fixed local cooling and deletion tilts. It does not assume monotonicity of the difference \(\mathcal M_W(u,F)\) as a function of \(u\).

For completeness, the homogeneous vacuum degree is nondecreasing in every coupling before taking limits. In a finite graph, for distinct edges \(e,f\),
\[
\partial_{\log t_f}\mathbb E_0h_e
=\operatorname{Cov}_0(h_e,h_f)
=2a_ea_f\operatorname{Cov}_{\mathrm{Ising}}(\sigma_e,\sigma_f)\ge0;
\]
for \(f=e\) the derivative is \(\operatorname{Var}_0(h_e)\ge0\). Here \(\sigma_e\) is the product of the endpoint spins, and \(h_e\) is the vacuum residue degree. GKS gives the distinct-edge sign. Thus \(v_{\mathrm{hom}}(u)\) is nonincreasing in \(u\), and \(0<v_{\mathrm{hom}}(u)\le v_c\).

The required critical continuity is only for the free two-point function. Its domain-monotone representation and finite-box continuity imply
\[
\begin{aligned}
\sup_{\beta<\beta_c}G_\beta^{\mathrm f}(0,e_1)
&=\sup_{\beta<\beta_c}\sup_{\Lambda}G_{\Lambda,\beta}^{\mathrm f}(0,e_1)\\
&=\sup_{\Lambda}\sup_{\beta<\beta_c}G_{\Lambda,\beta}^{\mathrm f}(0,e_1)
=G_{\beta_c}^{\mathrm f}(0,e_1).
\end{aligned}
\]
All boxes in the supremum contain the displayed edge. This proves the required left continuity directly in the prescribed free state; no stronger continuity claim about all Gibbs states is needed. Therefore
\[
\boxed{
\bar v_c(\tau)\longrightarrow v_c,
\qquad
0\le\epsilon_c(\tau):=v_c-\bar v_c(\tau)
\le\omega_c(\tau):=v_c-v_{\mathrm{hom}}(\tau)
\longrightarrow0
\quad(\tau\downarrow0).
}
\tag{Q9}
\]
This modulus is defined entirely through homogeneous nearest-neighbor correlations. The independently reviewed [thermal modulus proof](thermal-vacuum-modulus.md) gives the quantitative refinement
\[
\boxed{
0\le G_c(0,e_1)-G_{\beta_c-s}^{\mathrm f}(0,e_1)\le C\sqrt s,
\qquad
0\le\epsilon_c(\tau)\le\omega_c(\tau)\le C\sqrt\tau
}
\tag{Q9a}
\]
for sufficiently small positive \(s,\tau\). Its constants are independent of the source scale, response window, and record. To obtain the first estimate, delete the finite radius-\(L\) vertex shell around \(0\). The accepted nonlinear screen bounds the critical interior free-boundary error by \(C/L\). The finite-cube homogeneous thermal derivative is a sum of bond-energy covariances. Lebowitz and the ordinary infrared bound control that sum by \(CL\), yielding \(C/L+CsL\). Choosing \(L=\lceil s^{-1/2}\rceil\) proves the first bound. The smooth formulas for \(a(u),t(u)\), together with \(\beta_c-\beta(u)\le a_cu\), give the degree and refund bounds. All thermal differentiation is performed in a finite cube.

The plaquette comparison also gives the explicit positive bound
\[
v_{\mathrm{hom}}(u)\ge
\frac{2t_c^4e^{-4u}}{1+t_c^4e^{-4u}},
\qquad
\bar v_c(\tau)\ge
\frac1{2\tau}
\log\frac{1+t_c^4}{1+t_c^4e^{-4\tau}}>0.
\tag{Q10}
\]

## Entropy floor

Differentiating the accepted bounded stopping-record density at zero gives the score identity
\[
\boxed{\delta_0=\mathbb E_{\zeta_0}T
-\mathbb E_{\zeta_0}\mathcal M_W(0,F).}
\tag{Q11}
\]
Indeed, its log derivative is \(\delta_0-T+\mathcal M_W(0,F)\), whose mean is zero. At fixed finite \(W\), every term is bounded independently of the record, which justifies the limiting expectation.

Combining (Q11) with the accepted critical entropy identities gives
\[
\boxed{
S(\tau)
=\mathbb E_{\zeta_0}T
-\mathbb E_{\zeta_0}\overline{\mathcal M}_{\tau}(F)
=\delta_0+\mathbb E_{\zeta_0}\mathcal M_W(0,F)
-\mathbb E_{\zeta_0}\overline{\mathcal M}_{\tau}(F).
}
\tag{Q12}
\]
Using \(T\le2N\) and (Q8) yields
\[
S(\tau)\le[2-\bar v_c(\tau)]\mathbb E_{\zeta_0}N.
\]
The denominator is positive because \(\bar v_c(\tau)\le v_c<1\). Thus the exact loss and both previously used upper costs satisfy
\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathcal M_W(0,F)
&\ge\frac{v_c}{2-\bar v_c(\tau)}S(\tau),\\
\mathbb E_{\zeta_0}\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
&\ge\frac{m_*}{2-\bar v_c(\tau)}S(\tau).
\end{aligned}
}
\tag{Q13}
\]
Each old cost separately satisfies the second lower bound. The simpler coefficient \(v_c/2\) already gives a uniform positive fraction of \(S\), without using (Q10).

At the endpoint, (Q4) and (Q11) additionally give
\[
\mathbb E_{\zeta_0}\mathcal M_W(0,F)
\ge\frac{v_c}{2-v_c}\delta_0.
\tag{Q14}
\]
These conclusions apply to complete charge-stopping records with vacuum remainder. An arbitrary charged prefix need not satisfy (Q11) in this form; its residual response must be retained.

For the unchanged thermal window and its accepted staircase \(\tau_R\downarrow0\), one has \(L(\tau_R)\ge4\log R-\log C\). Equations (Q13) and \(\mathcal K\ge0\) give
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_{W_R}(0,F)
\ge
\frac{v_c}{2-\bar v_c(\tau_R)}
\frac{4\log R-\log C}{\tau_R}.
}
\tag{Q15}
\]
In particular, neither the actual full deletion cost nor either existing upper cost can be \(o(S(\tau_R))\). This is an obstruction to a negligible-full-cost argument, not to an upper bound with a useful coefficient smaller than one or to a compensated entropy argument.

## Queried-edge refund

The same exact identity gives a useful positive correction to the previous certificate. For any baseline pointwise upper cost \(C_W(F)\ge\mathcal M_W(0,F)\), (Q8) and (Q12) imply
\[
\boxed{
\delta_0\ge
\left[
S(\tau)-\mathbb E_{\zeta_0}C_W(F)
+\bar v_c(\tau)\mathbb E_{\zeta_0}N
\right]_+.
}
\tag{Q16}
\]
The sign of the added term is positive. It comes from retaining a lower bound on the cooled integral already present in (Q12).

Using the exact baseline split (Q4), rather than an upper cost, gives the more revealing form
\[
\boxed{
\delta_0\ge
\left[
S(\tau)
-\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
-\epsilon_c(\tau)\mathbb E_{\zeta_0}N
\right]_+,
\qquad \epsilon_c(\tau)\longrightarrow0.
}
\tag{Q17}
\]
Thus the compulsory queried-edge component has a coefficient tending to zero after compensation. For growing windows, this is a small coefficient statement: it does not by itself make \(\epsilon_c(\tau_R)\mathbb E N\) small, either absolutely or relative to \(S(\tau_R)\). The proved bound is \(C\sqrt\tau\,\mathbb E N\le C\sqrt\tau\,|W|\) at small \(\tau\); controlling its growth still requires information about the query count or the parameter scale.

## Retained-edge upper certificate

There is a direct version of (Q17) using the accepted nonlinear observer. Since the full critical mean at every response edge is exactly \(v_c\), every actual loss is at most \(v_c\), which sharpens the older universal cap \(m_*\). For \(U=V(F)\), define
\[
\begin{aligned}
\mathfrak C_W^{(v)}(U)
=\inf_{\substack{D\supseteq U\\D\ \mathrm{finite}}}
\Bigg\{
&v_c\,\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
P_{\partial_{\mathrm{in}}D}^c(x,y)
\Bigg\},
\end{aligned}
\]
\[
\mathcal I_W^{(v)}(U)
=\sum_{e\in W}\min\left\{v_c,
\frac{24a_cK_*}{1+2d_e(U)}\right\}.
\tag{Q18}
\]
These use the same critical prediction kernel and enclosing sets as [boundary-prediction-deletion.md](../work/boundary-prediction-deletion.md), and the same distance screen as [boundary-prediction-screen.md](../work/boundary-prediction-screen.md). Only the per-edge cap changes. The previously proved fixed-record comparisons give
\[
\mathcal M_W(0,F)
\le\min\{\mathfrak C_W^{(v)}(U),\mathcal I_W^{(v)}(U)\}
\le v_c|W|.
\]
Every queried response edge contributes exactly the term \(v_c\) in either upper cost: it meets every admissible enclosing set and has distance zero from \(U\). Therefore
\[
\mathfrak R_W(F)
=\min\{\mathfrak C_W^{(v)}(U),\mathcal I_W^{(v)}(U)\}-v_cN
\]
satisfies
\[
\boxed{
0\le\mathcal M_W^{\mathrm{ret}}(F)
\le\mathfrak R_W(F)
\le v_c(|W|-N).
}
\tag{Q19}
\]
Subtracting the same constant \(v_cN\) commutes with the infimum and the displayed minimum. In particular no comparison between differently clipped costs is needed.

Substitution in (Q17) yields the explicit refunded observer certificate
\[
\boxed{
\delta_0\ge
\left[
S(\tau)-\mathbb E_{\zeta_0}\mathfrak R_W(F)
-\epsilon_c(\tau)\mathbb E_{\zeta_0}N
\right]_+.
}
\tag{Q20}
\]
The cap refinement is needed to expose this cancellation in the upper certificate. Merely replacing \(C_W\) in (Q16) by the older \(m_*\)-capped costs leaves their queried-edge coefficient \(m_* -\bar v_c(\tau)\), which generally does not tend to zero.

Using (Q9a), the explicit small-parameter consequence is
\[
\boxed{
\delta_0\ge
\left[S(\tau)-\mathbb E_{\zeta_0}\mathfrak R_W(F)
-C\sqrt\tau\,\mathbb E_{\zeta_0}N\right]_+.
}
\tag{Q20a}
\]

## Scope and verification

The floor (Q13) holds for the actual original critical law and any fixed complete charge-stopping rule. It rules out one proposed way of closing the entropy certificate: making its full baseline deletion cost negligible. The refund (Q17)–(Q20) isolates the remaining retained-edge loss and a homogeneous one-edge continuity modulus. It changes no source profile, normalization, charged exploration, thermal window, or staircase.

No source-scale upper bound on \(\mathbb E\mathfrak R_W(F)\), smallness of the growing count multiplied by the proved \(C\sqrt\tau\) coefficient, positivity of the refunded bracket, or positive continuum fourth deficit is established. No infinite residual current law or unbounded critical relative-entropy passage is introduced.

An independent current reviewer reconstructed the floor, plaquette constant, exact entropy signs, homogeneous monotonicity, and free-state continuity before this manuscript was written. The [complete actual-file review](queried-edge-cost-refund-review.md) subsequently passed (Q1)–(Q20), the added strict slack in (Q6a), and the new cap refinement and retained-edge proxy. The later [thermal-modulus review](thermal-vacuum-modulus-review.md) passed the full quantitative proof, and the [quantitative addendum](queried-edge-cost-refund-review.md#quantitative-modulus-addendum) passed its insertion as (Q9a) and (Q20a) after a complete updated-file read. The reviews disclose development contributions and verify the limiting scope. No numerical experiment, navigation edit, peer-file edit, or commit was used.
