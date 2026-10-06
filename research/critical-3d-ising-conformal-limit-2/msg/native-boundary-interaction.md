# Native boundary interaction

Date: 2026-10-06. Workspace baseline: f07f62a288540b765f99ea7da088bd83cee9e577. A finite source-transfer argument converts a quadratic boundary response in the actual deleted graph into meeting of the two original sourced currents. Combined with the reviewed native potential quantile and a distance cutoff in the boundary energy, it proves, under the two-sided critical power law with fixed \(1<p<3/2\),

\[
 \boxed{
 \delta_N\ge cN^{-r(p)},\qquad
 r(p)=\frac{4(3-2p)(3-p)^2}{7p^2-27p+27}.
 }
 \tag{1}
\]

The original source weights and physical normalization are retained. The bound improves the previous native mass exponent \(4(3-2p)\). Combining it with the inherited GHS bound gives \(\delta_N\ge cN^{-\min\{p,r(p)\}}\); the new term improves that combined bound when \(p>1.289364\ldots\). The bound still vanishes with \(N\). It proves neither non-Gaussianity nor an endpoint assertion at \(p=3/2\).

## Finite physical experiment

Let \(H\) be a finite free zero-field ferromagnetic graph, with a common positive coupling \(\beta\) on its edges, and put \(t=\tanh\beta\). Zero-coupling edges may be omitted. Write

\[
 Z_U=\sum_{\partial n=\varnothing}w_U(n),
 \qquad
 w_U(n)=\prod_{e\in E(U)}\frac{\beta^{n_e}}{n_e!},
 \qquad
 G_U(x,y)=\langle\sigma_x\sigma_y\rangle_U.
\]

For fixed nonzero \(w\ge0\), define

\[
 M_w=\sum_xw_x\sigma_x,\qquad
 V=\langle M_w^2\rangle_H,\qquad
 \delta=\frac{3V^2-\langle M_w^4\rangle_H}{2V^2}.
 \tag{2}
\]

Choose two ordered endpoint pairs independently, each with probability \(w_aw_bG_H(a,b)/V\), and draw their independent sourced currents \(n^{(1)},n^{(2)}\). Repeated marks cancel in the boundary but remain marked. The standard fourth-Ursell switching identity says that \(\delta\) is the probability that the two marked source pairs meet in the positive support of \(n^{(1)}+n^{(2)}\). This is the physical experiment in [native pairing](native-pairing.md); no extra sourceless current is added to that experiment.

Condition on a positive-probability complete native record of the first current, whose marked odd-edge component has vertex set \(S\). Set

\[
 D=H\setminus S,\qquad
 V_D=\left\langle\left(\sum_{x\in D}w_x\sigma_x\right)^2\right\rangle_D,
 \qquad
 F_D(x)=\sum_{a\in D}w_aG_D(a,x).
\]

Let \(\rho(S)\) be the conditional physical meeting probability. The conditional exterior law depends on \(S\): the first current on \(D\) is sourceless, its crossing counts to \(S\) are independent even Poisson counts, and the second current retains its original \(H\)-source mixture. The fixed native component already connects both first marks. Consequently,

\[
 \mathbb E_{Q_w^{\rm native}}\rho(S)=\delta.
 \tag{3}
\]

Define \(\Gamma_S=\{x\in D:x\sim S\}\), the loss \(\ell(S)=1-V_D/V\), and the nonnegative quadratic boundary quotient

\[
 \mathcal C_D(w;\Gamma_S)=
 \sup_{\substack{c\ge0,\ c\ne0\\
                  \operatorname{supp}c\subseteq\Gamma_S}}
 \frac{\left(\sum_xc_xF_D(x)\right)^2}
      {\sum_{x,y}c_xc_yG_D(x,y)}.
 \tag{4}
\]

The supremum is zero for an empty boundary. For nonzero nonnegative \(c\), its denominator is positive because \(G_D(x,x)=1\) and all entries are nonnegative. This is an explicitly constrained quadratic quotient; no pointwise-potential capacity or inverse-matrix identification is used. Cauchy–Schwarz in the Ising spin space gives \(\mathcal C_D\le V_D\).

The finite physical certificate is

\[
 \boxed{
 \rho(S)\ge
 \ell(S)+\frac{t^2}{2V}\mathcal C_D(w;\Gamma_S).
 }
 \tag{5}
\]

If \(V_D=0\), the source has no positive weight in \(D\); the second source marks lie in \(S\), so \(\rho(S)=\ell(S)=1\), and the quotient is zero. The proof below therefore assumes \(V_D>0\).

## Source transfer on nonmeeting

On physical nonmeeting, both second marks \(c,d\) lie in \(D\), and they are joined inside \(D\) by the second current: their marked union component cannot touch \(S\). Switch these two sources from the second current into the first \(D\)-current along a path in their restricted union. This preserves the total current, the nonmeeting event, all crossing counts, and all endpoint weights.

The resulting auxiliary experiment has:

* an ordered source pair in \(D\), sampled with the original restricted weights \(w_cw_dG_D(c,d)/V_D\);
* a sourced current on \(D\) and an independent sourceless current on \(H\);
* independent even first-current counts on the crossing edges from \(D\) to \(S\).

Let \(P_{\rm mix}^{D,H}\) denote this auxiliary law, with the marked component including these crossing edges. Its normalizer is \(V_DZ_DZ_H\); the original conditional source experiment has normalizer \(VZ_DZ_H\). Common-domain switching thus gives the exact identity

\[
 1-\rho(S)
 =\frac{V_D}{V}
 P_{\rm mix}^{D,H}(\text{marked component avoids }S).
 \tag{6}
\]

The source switch uses only \(D\)-edges. It remains valid for \(c=d\), where no path switch is needed and the marked vertex is retained.

### Complete-component comparison

Let \(Q_D^{\rm aug}\) be the ordinary source-averaged augmented component law formed from one sourced and one sourceless current, both on \(D\), with source variance \(V_D\). Its source is \(w|_D\). For a possible marked component \(K\subseteq D\), let \(k_w(K)\) be the unnormalized weight of two currents internal to \(K\), with connected positive union, boundaries \(c\triangle d,\varnothing\), and ordered marks weighted by \(w_cw_d\). Isolated marked vertices and repeated marks are included.

The ordinary component probability is

\[
 Q_D^{\rm aug}(K)
 =\frac{k_w(K)Z_{D\setminus K}^2}{V_DZ_D^2}.
 \tag{7}
\]

Put \(r_U(K)=Z_{U\setminus K}/Z_U\). In the auxiliary experiment from (6), the contribution of the same complete component \(K\), with avoidance of \(S\), is (7) multiplied by

\[
 \frac{r_H(K)}{r_D(K)}
 \prod_{e:K\leftrightarrow S}\operatorname{sech}\beta.
 \tag{8}
\]

Indeed, the first exterior partition sum is \(Z_{D\setminus K}\), the second is \(Z_{H\setminus K}\), and every additional first-current crossing count from \(K\) to \(S\) must be zero. This proves the exact ratio without a comparison of current supports.

Write \(Z_{\rm ev}(U)\) for the even-parity partition function with edge weights \(\tanh\beta\), so \(Z_U=Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh\beta\). For disjoint \(S,K\), set

\[
 R_{\rm ev}(S,K)=
 \frac{Z_{\rm ev}(H)Z_{\rm ev}(H\setminus(S\cup K))}
      {Z_{\rm ev}(H\setminus S)Z_{\rm ev}(H\setminus K)}.
\]

Even-parity vertex log-supermodularity gives \(R_{\rm ev}(S,K)\ge1\). This is the same finite GKS partition comparison reconstructed in [native decoration and capacity](native-decoration-capacity.md), equations (6)–(7). Cancellation of the hyperbolic factors in (8) gives exactly

\[
 \frac{r_H(K)}{r_D(K)}
 \prod_{e:K\leftrightarrow S}\operatorname{sech}\beta
 =
 R_{\rm ev}(S,K)^{-1}
 \prod_{e:K\leftrightarrow S}\operatorname{sech}^2\beta
 \le
 \prod_{e:K\leftrightarrow S}\operatorname{sech}^2\beta.
 \tag{9}
\]

Combining (6)–(9), with \(b_S(K)\) the number of crossing edges, proves the stronger intermediate inequality

\[
 \rho(S)\ge
 \ell(S)+\frac{V_D}{V}
 E_{Q_D^{\rm aug}}\!\left[1-(1-t^2)^{b_S(K)}\right]
 \ge
 \ell(S)+t^2\frac{V_D}{V}
 Q_D^{\rm aug}(K\cap\Gamma_S\ne\varnothing).
 \tag{10}
\]

The source change in this proof is an exact summation identity with the explicit factor \(V_D/V\). The first native record is still sampled from \(Q_w^{\rm native}\), and the physical second pair still has the original \(H\)-weights in (3).

### Boundary hitting in the actual deleted graph

The standard same-domain augmented visit bounds are

\[
 Q_D^{\rm aug}(x\in K)=\frac{F_D(x)^2}{V_D},\qquad
 Q_D^{\rm aug}(x,y\in K)
 \le\frac{2}{V_D}G_D(x,y)F_D(x)F_D(y).
 \tag{11}
\]

They are the reviewed visit bounds used in [native capacity](native-capacity.md). For \(c\ge0\) supported on \(\Gamma_S\), discard sites with \(F_D(x)=0\), and apply the second-moment inequality to

\[
 X=\sum_{\substack{x\in\Gamma_S\\F_D(x)>0}}
       \frac{c_x}{F_D(x)}1_{\{x\in K\}}.
\]

Then \(EX=(c\cdot F_D)/V_D\) and
\(EX^2\le2(c^{\mathsf T}G_Dc)/V_D\), including the diagonal. Thus

\[
 Q_D^{\rm aug}(K\cap\Gamma_S\ne\varnothing)
 \ge\frac{1}{2V_D}
       \frac{(c\cdot F_D)^2}{c^{\mathsf T}G_Dc}.
 \tag{12}
\]

Removing zero-\(F_D\) coordinates leaves the numerator unchanged and cannot increase the denominator. Taking the supremum and using (10) proves (5). Averaging under the original native law proves

\[
 \boxed{
 \delta\ge E_{Q_w^{\rm native}}\ell(S)
 +\frac{t^2}{2V}
    E_{Q_w^{\rm native}}\mathcal C_D(w;\Gamma_S).
 }
 \tag{13}
\]

In particular, (13) is a lower bound for the original two-sourced-current interaction. The pairing comparison also gives
\(\theta_{\rm native}\ge(2/3)\delta\).

## Critical input and a positive source region

Work now in the prescribed infinite critical nearest-neighbor model on \(\mathbb Z^3\). Assume fixed constants \(c,C>0\) and fixed \(1<p<3/2\) such that

\[
 c(1+|x-y|)^{-p}\le G(x,y)\le C(1+|x-y|)^{-p}.
 \tag{14}
\]

Take the unchanged source \(w_{N,x}=f(x/N)\), with nonzero nonnegative smooth \(f\) supported in \([-1,1]^3\). Choose a fixed continuum cube \(I_0\) on which \(f\ge m>0\), and set \(I_N=NI_0\cap\mathbb Z^3\). This is a root-observation region, not a change of the source. Put

\[
 \chi=N^{3-p},\qquad B=N^{3-2p},\qquad
 V_N\asymp N^3\chi.
 \tag{15}
\]

All constants below may depend on the fixed power bounds, \(p,f,I_0\), and a fixed localization factor, but not on \(N\). The defect \(\delta_N\) is always normalized by this original infinite-state \(V_N\).

For a finite native \(S\), \(D=\mathbb Z^3\setminus S\) carries its actual free-exhaustion covariance \(G_D\). Use the accessible-boundary potential

\[
 J_{I_N}(S)
 =\sum_{u\in I_N\setminus S}
   \sum_{\substack{e=(x,y)\\x\in D,\ y\in S}}
        tG_D(u,x)G(u,y)
 \tag{16}
\]

from [native deleted-domain potential](native-domain-potential.md). Its finite quantile formula yields fixed \(L,c_J,\eta,\delta_0>0\) such that

\[
 Q_{w_N}^{\rm native}
 \bigl(S\subseteq\Lambda_{LN},\ J_{I_N}(S)\ge c_J\chi\bigr)
 \ge\eta
 \quad\hbox{whenever }\delta_N\le\delta_0
 \tag{17}
\]

for all sufficiently large \(N\). To apply that formula to \(I_N\), use \(F_u\ge c\chi\) for \(u\in I_N\), obtained directly from the positive source cube and (14). Therefore its augmented first moment is at least \(c\chi\), and its second-moment bound is at most \(C\chi^2\). The finite formula, together with the native mass upper bound below, makes \(\delta_0\) a fixed small constant; no rate or Gaussian assumption is used in (17).

The existing native intersection estimate, [native capacity](native-capacity.md), equation (13), gives for this fixed \(L\)

\[
 E_{Q_{w_N}^{\rm native}}|S\cap\Lambda_{LN}|
 \le C_M\delta_N^{1/4}\chi.
 \tag{18}
\]

We also use the original native two-visit upper bound

\[
 Q_{w_N}^{\rm native}(y,v\in S)
 \le\frac{2}{V_N}G(y,v)F_yF_v
 \le C N^{-p}G(y,v).
 \tag{19}
\]

Finally, the inherited [pinned-GHS source bound](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md), equation (6), gives

\[
 \delta_N\ge
 \frac{V_N}{(\sum_xw_{N,x})^2}\ge cN^{-p}>0.
 \tag{20}
\]

This bound will ensure that a distance cutoff remains at least one, and will be retained in the final comparison.

## Filling estimate for the boundary source response

For a fixed localized native set \(S\), write

\[
 M=|S|,\qquad d_x=d_S(x),\qquad
 P(S)=\sum_xd_xF_D(x),\qquad
 E_\partial(S)=\sum_{x,z}d_xd_zG_D(x,z).
 \tag{21}
\]

Here \(d_x\le6\), and \(\sum_xd_x\le6M\). Testing (4) with \(c_x=d_x\) gives

\[
 \mathcal C_D(w_N;\Gamma_S)\ge\frac{P(S)^2}{E_\partial(S)}
 \tag{22}
\]

whenever \(P(S)>0\).

Set

\[
 \alpha=\frac{3-2p}{3-p}\in(0,1),\qquad
 \gamma=\frac{1-\alpha}{\alpha}=\frac{p}{3-2p}.
 \tag{23}
\]

For each crossing edge \(e=(x,y)\), put
\(a_u=G_D(u,x)1_{\{u\in I_N\setminus S\}}\).
Since the original source is at least \(m\) on \(I_N\),
\(\sum_u a_u\le F_D(x)/m\). Also

\[
 a_u\le C(1+|u-x|)^{-p},\qquad
 G(u,y)\le C(1+|u-x|)^{-p},
\]

using adjacency of \(x,y\). If \(T_x=\sum_ua_u\ge1\), split at radius \(R_x=T_x^{1/(3-p)}\). Shell summation gives

\[
 \sum_ua_uG(u,y)
 \le C R_x^{3-2p}+C T_xR_x^{-p}
 \le C T_x^\alpha.
 \tag{24}
\]

For \(T_x<1\), the direct bound \(CT_x\le CT_x^\alpha\) suffices. Thus (24) implies, by Hölder over the crossing edges,

\[
 \boxed{
 J_{I_N}(S)\le C\sum_{e=(x,y)}F_D(x)^\alpha
 \le C M^{1-\alpha}P(S)^\alpha.
 }
 \tag{25}
\]

This estimate uses the actual \(G_D\), bounded above by the undeleted power envelope. It does not assume boundary regularity or a lower comparison \(G_D\ge cG\).

## Boundary energy at a defect-dependent distance

For any two crossing edges \((x,y)\), \((z,v)\), with \(y,v\in S\), GKS along the two adjacent steps gives

\[
 G_D(x,z)\le G(x,z)\le t^{-2}G(y,v).
\]

There are at most six crossing edges at each vertex of \(S\), so

\[
 E_\partial(S)\le C\sum_{y,v\in S}G(y,v).
 \tag{26}
\]

For a deterministic \(1\le R\le N\), define the localized near energy

\[
 U_R(S)=
 \sum_{\substack{y,v\in S\cap\Lambda_{LN}\\|y-v|\le R}}
       G(y,v).
\]

Equation (19) and shell summation imply

\[
 EU_R
 \le CN^{-p}\sum_{\substack{y,v\in\Lambda_{LN}\\|y-v|\le R}}
           G(y,v)^2
 \le C_E\chi R^{3-2p}.
 \tag{27}
\]

On \(S\subseteq\Lambda_{LN}\), the far energy is bounded deterministically by \(CM^2R^{-p}\). Therefore

\[
 E_\partial(S)\le C\bigl(U_R(S)+M^2R^{-p}\bigr).
 \tag{28}
\]

Suppose \(\delta_N\le\delta_0\), and choose the deterministic distance

\[
 R=N\delta_N^{1/[2(3-p)]}.
 \tag{29}
\]

A floor or ceiling changes only constants. By (20),
\(R\ge cN^{1-p/[2(3-p)]}\to\infty\); since \(\delta_N\le1\), \(R\le N\). Hence (27) applies for all sufficiently large \(N\).

Choose \(K_M\ge4C_M/\eta\) and \(K_E\ge4C_E/\eta\). Markov's inequality and (18), (27) show that each of the events

\[
 |S\cap\Lambda_{LN}|>K_M\delta_N^{1/4}\chi,
 \qquad
 U_R>K_E\chi R^{3-2p}
\]

has probability at most \(\eta/4\). Intersect their complements with (17). The resulting event \(\mathcal G_N\) has probability at least \(\eta/2\), and on it

\[
 \begin{aligned}
 &S\subseteq\Lambda_{LN},\qquad J_{I_N}(S)\ge c_J\chi,\\
 &M\le K_M\delta_N^{1/4}\chi,\qquad
 E_\partial(S)\le C\chi B\,\delta_N^{\alpha/2}.
 \end{aligned}
 \tag{30}
\]

For the last estimate, the near and far terms in (28) balance exactly:

\[
 \chi R^{3-2p}=\chi B\,\delta_N^{\alpha/2},\qquad
 \delta_N^{1/2}\chi^2R^{-p}
 =\chi B\,\delta_N^{\alpha/2}.
 \tag{31}
\]

No independence among these native-record events is needed.

## Conversion to the physical defect

On \(\mathcal G_N\), (25) and the mass bound in (30) yield

\[
 P(S)\ge c\chi^{1/\alpha}
       (\delta_N^{1/4}\chi)^{-(1-\alpha)/\alpha}
 =c\chi\,\delta_N^{-\gamma/4}.
\]

Together with (22) and the improved energy bound in (30), this proves

\[
 \mathcal C_D(w_N;\Gamma_S)
 \ge\frac{P(S)^2}{E_\partial(S)}
 \ge c\frac{\chi}{B}
        \delta_N^{-(\gamma+\alpha)/2}
 \quad\hbox{on }\mathcal G_N.
 \tag{32}
\]

The finite physical certificate (13) passes to the original critical state with its expectation restricted to \(S\subseteq\Lambda_{LN}\). To see this, fix \(N,L\) first. There are finitely many localized native sets, \(F_D\) and \(G_D\) converge under free exhaustion, and the specific quotient \(P(S)^2/E_\partial(S)\) used in (22) is bounded and converges on each such set. Its denominator is positive whenever the boundary is nonempty. The adopted [full-record localization theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) gives total-variation convergence of the native law, while \(V\) and \(\delta\) converge through finite spin moments. Dropping the nonnegative loss term and using this specific quotient therefore gives the needed infinite-state inequality without interchanging an unbounded supremum and a limit.

Since \(Q_{w_N}^{\rm native}(\mathcal G_N)\ge\eta/2\) and \(V_N\le CN^3\chi\), equations (13) and (32) imply

\[
 \delta_N\ge
 \frac{c}{N^3B}\,
 \delta_N^{-(\gamma+\alpha)/2}.
 \tag{33}
\]

Thus

\[
 \delta_N\ge cN^{-r(p)},\qquad
 r(p)=\frac{6-2p}{1+(\gamma+\alpha)/2}
 =\frac{4(3-2p)(3-p)^2}{7p^2-27p+27}.
 \tag{34}
\]

This proves (1) when \(\delta_N\le\delta_0\). If \(\delta_N>\delta_0\), the same bound follows after reducing \(c\), because \(r(p)>0\) and \(N\ge1\). The theorem therefore assumes no vanishing-defect or Gaussian branch.

### Comparison with the inherited bound

For fixed \(1<p<3/2\), the new \(r(p)\) is strictly smaller than the previous native mass exponent \(4(3-2p)\). The source bound (20) must nevertheless be retained:

\[
 \boxed{\delta_N\ge cN^{-\min\{p,r(p)\}}.}
 \tag{35}
\]

The inequality \(r(p)<p\) is equivalent to

\[
 5p^3-29p^2+57p-36>0.
\]

This polynomial is strictly increasing on \([1,3/2]\), since its derivative \(15p^2-58p+57\) is positive there. Its unique root in this interval is

\[
 p_*=1.2893641256\ldots.
\]

Hence the new estimate improves the combined inherited power bound for \(p>p_*\). For smaller \(p\), (35) retains the stronger \(N^{-p}\) term. The pairing theorem transfers the same lower bound, up to its factor \(2/3\), to the intersection probability of two independent original native components.

## Scope and review

The physical conversion is the finite conditional certificate (5), obtained with the actual deleted source law and its exact normalizer. The improvement in the power uses the existing potential quantile, the source-region filling estimate, and a defect-dependent split of the boundary correlation energy. The distance cutoff is deterministic for each original model and source; it is not chosen after sampling the native component.

No inverse covariance with uncontrolled signs, same-domain theorem on a mixed-domain component, or pointwise undeleted replacement is used. The constants depend on the fixed \(p\), so taking \(p\uparrow3/2\) does not yield an endpoint result. For every fixed \(p<3/2\), \(r(p)>0\); the bound remains compatible with \(\delta_N\to0\) and does not establish the requested non-Gaussian conformal limit.

The source-transfer certificate and power argument were co-derived and independently cross-checked within the native-geometry branch. A [fresh independent review](native-boundary-interaction-review.md) passes the complete proof, including the refined boundary-energy split and the localized finite-exhaustion passage. No simulation or finite enumeration is used as proof.

The later [native-hole adoption](native-hole-adoption-review.md) combines this source transfer with complete mixed-component domination to bound two source-averaged random-hole replacement errors by the original physical defect. It retains the surviving-source normalizer and the even crossing counts; the positive boundary capacity required to eliminate the scale loss here remains unproved.

The subsequent [native–augmented collision theorem](native-augmented-collision.md), checked in [its review](native-augmented-collision-review.md), strengthens the native mass factor to \(\sqrt{\delta_N}\). Its complete boundary reoptimization improves the exponent here to \(2(3-2p)(3-p)^2/(5p^2-18p+18)\), still with a vanishing lower bound.
