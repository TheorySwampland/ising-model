# Actual susceptibility-current occupancy and a quantified loss quantile

Unit Ising 3.3.6. Candidate OC21, 2026-10-12 UTC. Author: /root/own_unit_audit. This is an analytic author candidate, requiring complete nonauthor review. Only scratch files were written. The original non-Gaussian conformal-limit problem remains open.

The source law throughout is the original zero-field positive two-current law. No FK law is substituted. The one-visit switching identity and the two-visit chain bound are credited results, respectively retained in P332 EFNR18 and proved in Aizenman–Duminil-Copin, Proposition A.3. The deductions here retain the negative term from that proof, take the actual susceptibility mixture with its correct normalizer, and obtain a Gaussian weighted-mass estimate and a concrete full-deletion-loss quantile. A finite six-cycle gives a strict negative covariance of root-membership events in that same mixture. An exact one-dimensional family records a separate limit of how much concentration the general inputs provide.

## 1. Source law and the finite-to-infinite normalization

On a finite free ferromagnetic graph H, write

\[
Z_H^A=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad G_H(A)=Z_H^A/Z_H^\varnothing.
\]

All source sets use symmetric difference. The physical root stays marked when two source labels coincide. For admissible x,y, sample independent currents with sources \(\varnothing,\{x\}\triangle\{y\}\), and let C be the complete component of x in their positive union support. Positive even counts are included. All cut counts of a complete component are zero. A term with a zero source prefactor is assigned zero before its conditional law is used; all finite weighted identities extend to those cases by the partition sums or continuity.

Classical one-visit switching gives

\[
G_H(x,y)P_H^{\varnothing,xy}(z\in C)
=G_H(x,z)G_H(z,y).                         \tag{OC1}
\]

This is exactly P332 ZCC17/EFNR18. Recoloring the pair \(\{x\}\triangle\{z\}\) is possible exactly on the connection event, and leaves source sets xz and zy. The formula includes z=x, z=y, and x=y.

Let \(\chi_H(x)=\sum_yG_H(x,y)\). The finite susceptibility mixture rooted at 0 chooses y with probability \(G_H(0,y)/\chi_H(0)\), then samples the stated two currents. Consequently

\[
P_H^\chi(z\in C)
=\frac{G_H(0,z)\chi_H(z)}{\chi_H(0)}.       \tag{OC2}
\]

In particular the finite one-site marginal equals G only when the susceptibility row sums are equal. A general free box must not be treated as transitive.

Now fix the original nearest-neighbor lattice at \(0<\beta<\beta_c\). Its free zero-field susceptibility \(\chi=\sum_yG_\beta(0,y)\) is finite. P332 EFNR Section 5 supplies total variation convergence of the complete fixed-source component and convergence on each fixed finite induced hole; the bound there uses the original source denominator. Applying OC1 first to a fixed source and site, and then summing y by the majorant \(G_\beta(0,y)\), gives

\[
\boxed{P_\beta^\chi(z\in C)=G_\beta(0,z),
\qquad E_\beta^\chi|C|=\chi.}              \tag{OC3}
\]

The last sum uses monotone convergence. This equality makes explicit what is implicit in the combination of EFNR18 with its complete-component passage; it is not a new switching theorem. Earlier ZCC18 retained only an upper bound. No normalized \(P^\chi\) at critical infinite susceptibility is defined here.

## 2. A clean form of the credited two-source comparison

The following argument reproves exactly the part of ADC Appendix A.1–A.3 used below, retaining its remainder. It avoids the inconsistent auxiliary variable names in the early author PDF's equations A.14–A.16.

Fix a pivot u, a target set S, and two source pairs ua and ub. Assume their source normalizers are positive. In two vacuum currents let T be the union of all complete components meeting S, and let \(E=\{u\notin T\}\). For v=a,b put, on E,

\[
q_v(T)=
\begin{cases}
G_{H\setminus T}(u,v)/G_H(u,v),&v\notin T,\\
0,&v\in T,
\end{cases}
\qquad q_u(T)=1.                           \tag{OC4}
\]

GKS gives \(0\le q_v\le1\). For every complete realization T, both currents have zero cut. On E, a current with sources uv can have no source in T: otherwise its restriction to T has an odd source boundary. Its source partition is thus entirely in the complement. Summing the complement of the same vacuum internal configuration proves

\[
P_H^{ua,ub}(E)=E_H^{\varnothing,\varnothing}
 [1_Eq_a(T)q_b(T)],
\]
\[
P_H^{ua,\varnothing}(E)=E_H^{\varnothing,\varnothing}[1_Eq_a(T)],
\quad
P_H^{\varnothing,ub}(E)=E_H^{\varnothing,\varnothing}[1_Eq_b(T)].
                                                        \tag{OC5}
\]

All outside source normalizers appear in OC4; this is equality of the indicated weighted expectations, not stochastic ordering of the complete current configurations. Subtracting OC5 gives the exact form of ADC A.13:

\[
\begin{split}
P_H^{ua,ub}(u\leftrightarrow S)
={}&P_H^{ua,\varnothing}(u\leftrightarrow S)
 +P_H^{\varnothing,ub}(u\leftrightarrow S)
 -P_H^{\varnothing,\varnothing}(u\leftrightarrow S)\\
&-E_H^{\varnothing,\varnothing}
 [1_E(1-q_a(T))(1-q_b(T))].
\end{split}                                                \tag{OC6}
\]

Also, since \(q_aq_b\le q_a,q_b\),

\[
P_H^{ua,ub}(u\leftrightarrow S)
\ge\max\{P_H^{ua,\varnothing}(u\leftrightarrow S),
          P_H^{\varnothing,ub}(u\leftrightarrow S)\}.        \tag{OC7}
\]

OC7 is ADC Remark A.4, and the target-set version is its Remark A.5. The factors in OC6 make the permitted monotonicity precise.

For two marked vertices z,w, apply switching at z:

\[
G_H(0,y)P_H^{\varnothing,0y}(z,w\in C)
=G_H(0,z)G_H(z,y)P_H^{0z,zy}(w\leftrightarrow z).            \tag{OC8}
\]

Taking u=z, a=0, b=y, S={w} in OC6 and using OC1 on its two single-source terms yields

\[
\begin{split}
G_H(0,y)P_H^{\varnothing,0y}(z,w\in C)
\le{}&G_H(0,z)G_H(z,w)G_H(w,y)\\
&+G_H(0,w)G_H(w,z)G_H(z,y)\\
&-G_H(0,z)G_H(z,y)G_H(z,w)^2 .
\end{split}                                                \tag{OC9}
\]

The first two terms alone are ADC Proposition A.3. The subtracted term is already present in its proof A.13. Formula OC6 identifies the additional, nonnegative remainder dropped in OC9. In the same way OC7 gives

\[
G_H(0,y)P_H^{\varnothing,0y}(z,w\in C)
\ge G_H(0,w)G_H(w,z)G_H(z,y).                              \tag{OC10}
\]

Interchange z,w for the other lower bound. At fixed subcritical parameters the same complete-component passage as in Section 1 applies. Sum y with its actual denominator, and only then use translation invariance of the full susceptibility. With

\[
a=G_\beta(0,z),\quad b=G_\beta(0,w),\quad g=G_\beta(z,w),
\]

the actual mixture satisfies

\[
\boxed{\quad
g\max(a,b)\le P_\beta^\chi(z,w\in C)
\le g(a+b)-g^2\max(a,b).
\quad}                                                    \tag{OC11}
\]

These are deductions from the cited finite comparison, not a claim to a new general multi-visit theorem. The ordinary upper bound by \(\min(a,b)\) is available too. In particular OC11 does not assert positive covariance of membership indicators.

There is a second useful exact two-mark identity. Switching with source sets \(\{0\}\triangle\{y\}\triangle\{z\}\triangle\{w\}\) and \(\{z\}\triangle\{w\}\) gives

\[
G_H(0,y)P_H^{\varnothing,0y}(z\leftrightarrow w)
=G_H(0,y,z,w)G_H(z,w).
\]

On the event that z,w are outside C, the two outside currents are vacuum on the actual induced complement, so their connection probability is \(G_{H\setminus C}(z,w)^2\). The root and outside cases are disjoint. Therefore

\[
\boxed{\quad
G_H(0,y)\left\{P_H^{\varnothing,0y}(z,w\in C)
 +E_H^{\varnothing,0y}[1_{\{z,w\notin C\}}
                      G_{H\setminus C}(z,w)^2]\right\}
=G_H(0,y,z,w)G_H(z,w).
\quad}                                                    \tag{OC12}
\]

The formula includes repeated labels when the corresponding physical membership event is retained. It exhibits the outside-hole correction which a bare four-point expression would omit. This is a direct finite switching deduction; no whole-literature priority claim is made.

## 3. Gaussian weighted mass and an actual full-loss quantile

For a nonnegative summable source f define

\[
M_f(C)=\sum_z f_z1_{\{z\in C\}},\qquad
\mu_f=E_\beta^\chi M_f=\sum_zf_zG_\beta(0,z),\qquad
H_f(z)=\sum_wf_wG_\beta(z,w).
\]

Dropping only nonnegative terms in OC11 and using Tonelli gives

\[
E_\beta^\chi M_f^2
\le 2\sum_zf_zG_\beta(0,z)H_f(z)
\le2\mu_f\sup_zH_f(z).                                  \tag{OC13}
\]

For \(f=w_R\), \(w_R(z)=e^{-|z|^2/(2R^2)}\), the convolution \(H_{w_R}\) is positive definite. Indeed G is a covariance sequence with a positive spectral measure, and

\[
\widehat w_R(\theta)=(\sqrt{2\pi}R)^3
\sum_{k\in\mathbb Z^3}e^{-R^2|\theta+2\pi k|^2/2}>0.
\]

Multiplying that spectral measure by \(\widehat w_R\) remains positive. Hence \(H_{w_R}(z)\le H_{w_R}(0)=\mu_R\). Thus for every real R>0, at each fixed \(0<\beta<\beta_c\),

\[
\boxed{E_\beta^\chi M_R=\mu_R,
\qquad E_\beta^\chi M_R^2\le2\mu_R^2,
\qquad
P_\beta^\chi(M_R\ge\theta\mu_R)
\ge\frac{(1-\theta)^2}{2}\quad(0<\theta<1).}              \tag{OC14}
\]

The last assertion is the elementary second-moment inequality. No subcritical susceptibility upper comparison, critical exponent, or critical component tightness is assumed.

This controls an actual variance loss as well. Let

\[
F_R(z)=\sum_jw_R(j)G_\beta(z,j),\qquad
\Delta_{\beta,C}(w_R)=V_{\beta,R}-V_{\beta,R}^{\mathbb Z^3\setminus C}.
\]

The ordered-pair touch part of the deletion loss obeys

\[
\Delta_{\beta,C}(w_R)
\ge2\sum_{z\in C}w_R(z)F_R(z)
  -\sum_{z,j\in C}w_R(z)w_R(j)G_\beta(z,j)
\ge\sum_{z\in C}w_R(z)F_R(z).                            \tag{OC15}
\]

The exterior-only loss is nonnegative by GKS; the internal double sum is at most the first single sum. By reflection symmetry of G,

\[
F_R(z)=w_R(z)\sum_vG_\beta(0,v)w_R(v)
                 \cosh(z\cdot v/R^2)
\ge w_R(z)\mu_R.
\]

Consequently

\[
\Delta_{\beta,C}(w_R)\ge\mu_R M_{R/\sqrt2}(C).           \tag{OC16}
\]

The same Poisson formula gives pointwise
\(\widehat w_R\le2^{3/2}\widehat w_{R/\sqrt2}\), so
\(\mu_{R/\sqrt2}\ge2^{-3/2}\mu_R\). Combining this with OC14 gives the concrete actual-law quantile

\[
\boxed{P_\beta^\chi\left(
\frac{\Delta_{\beta,C}(w_R)}{C_R}
\ge\theta\frac{\mu_R\mu_{R/\sqrt2}}{C_R}\right)
\ge\frac{(1-\theta)^2}{2},
\qquad
\frac{\mu_R\mu_{R/\sqrt2}}{C_R}\ge
2^{-3/2}\frac{\mu_R^2}{C_R}.}                             \tag{OC17}
\]

Here C_R is the original *critical* Gaussian variance, while both \(\mu\)'s are at the displayed subcritical beta. For example theta=1/2 gives probability at least 1/8 of a loss at least \(2^{-5/2}\mu_R^2/C_R\). This is the promised quantified mass-to-loss deduction.

It does not pay IW21. First, the probability conclusion is fixed, while IW21 requires \(P^\chi(r<\rho)=O(1/D_R)\), at most O(s) when s tends to zero. Second, this particular guaranteed threshold tends to zero. The original Gaussian estimate used in IW23 gives

\[
\mu_{\beta,R}\le\mu_{c,R}\le2^{3/2}\lambda_R,
\quad C_R=\lambda_RW_R,
\quad
\frac{\mu_{\beta,R}\mu_{\beta,R/\sqrt2}}{C_R}
\le8\frac{\lambda_R}{W_R}=8q_R^{\rm vol}\longrightarrow0.  \tag{OC18}
\]

The last limit follows from the retained \(\lambda_R\le CR^2\) and \(W_R\asymp R^3\). OC18 describes the scale of the threshold produced by this proof; it is not an upper bound on the actual random loss. Neither a positive rho nor a vanishing low-loss probability follows by this argument.

## 4. A direct volume Laplace consequence of the same comparison

This optional companion deduction makes another limit of the second-visit information explicit. Put

\[
L_\chi(t)=E_\beta^\chi e^{-t|C|},\qquad
L_{00}(t)=E_\beta^{\varnothing,\varnothing}e^{-t|C_0|}.
\]

Randomly mark every vertex with probability \(1-e^{-t}\), independently of the currents, and apply the target-set version OC6. Conditional avoidance of all marks is exactly \(e^{-t|C|}\). Hence, for currents whose source pairs meet at z,

\[
L_{0z,zy}^{(z)}(t)
\ge L_{0z,\varnothing}^{(z)}(t)
  +L_{\varnothing,zy}^{(z)}(t)-L_{00}^{(z)}(t).             \tag{OC19}
\]

One may first mark a finite set, then exhaust it. At fixed subcritical beta the complete components are finite almost surely. The single-visit switching formula with the extra total-component function \(e^{-t|C|}\) gives

\[
-L_\chi'(t)=\frac1\chi\sum_{z,y}G_\beta(0,z)G_\beta(z,y)
                       L_{0z,zy}^{(z)}(t).
\]

The derivative is justified by \(E^\chi|C|=\chi<\infty\). The first two terms of OC19 each sum to \(\chi L_\chi(t)\); the source-pair component contains both endpoints, and translation invariance is used only after the thermodynamic passage. The last term sums to \(\chi L_{00}(t)\). Therefore

\[
L_\chi'(t)+2\chi L_\chi(t)\le\chi L_{00}(t)\le\chi e^{-t}.
\]

Integrating with \(L_\chi(0)=1\) yields

\[
\boxed{e^{-\chi t}\le L_\chi(t)
\le\frac{\chi e^{-t}+(\chi-1)e^{-2\chi t}}{2\chi-1}
\le\frac{1+e^{-2\chi t}}2.}                              \tag{OC20}
\]

The lower bound is Jensen, already implicit in ZCC20 and OC3. The upper bound is a susceptibility-summed consequence of the credited source comparison. For large chi and fixed t chi, this explicit upper relaxation keeps a positive constant; it does not produce a small IW21 probability. No homogeneous-pressure statement is needed for OC19–20.

## 5. Exact finite failure of membership FKG and of FK identification

Take a six-cycle with every coupling \(J=\log2\), so \(\tau=\tanh J=3/5\). Number its vertices cyclically 0,...,5. This graph is an induced subgraph of the cubic lattice: use the successive vertices

\[
(0,0,0),(1,0,0),(1,1,0),(1,1,1),(0,1,1),(0,0,1).
\]

There are no extra nearest-neighbor edges among these six vertices. This is a finite calibration, with no assertion about the infinite original cubic law at criticality.

The cycle two-point formula and susceptibility are

\[
G(0,j)=\frac{\tau^j+\tau^{6-j}}{1+\tau^6},\qquad
\chi=\frac{1+\tau}{1-\tau}\frac{1-\tau^6}{1+\tau^6}.
\]

On this transitive finite graph the one-site marginals of \(P^\chi\) equal G. The event C={0} has only the repeated-root source y=0. Both cut edges have zero counts in both colors. Its exact probability is

\[
P^\chi(C=\{0\})
=\frac{Z_{H\setminus\{0\}}^2}{\chi Z_H^2}
=\frac{(1-\tau^2)^2}{\chi(1+\tau^6)^2}.                  \tag{OC21}
\]

If neither neighbor 1 nor neighbor 5 is in the complete root component, then that component is the singleton. Inclusion-exclusion thus gives

\[
P^\chi(1,5\in C)=2G(0,1)-1+P^\chi(C=\{0\}).
\]

At the chosen rational tau this gives

\[
\chi=\frac{29792}{8177},\quad
G(0,1)=\frac{5295}{8177},\quad
P^\chi(1,5\in C)=\frac{3027753}{7612787},
\]
\[
\boxed{\operatorname{Cov}_{P^\chi}(1_{\{1\in C\}},1_{\{5\in C\}})
=-\frac{1344533994}{62249759299}<0.}                      \tag{OC22}
\]

The FK root cluster has the same two individual marginals, but its joint probability is \(99/221\), different from OC22's joint value. In particular, even positive association of these two root-membership events must not be imported from FK.

The companion `finite-cycle-check.py` independently enumerates all spin configurations, all FK edge configurations, and the exact two-current factorial sectors. At J=log2 the complete one-edge series for zero, positive even, and odd current are respectively 1, 1/4, 3/4. Thus the current enumeration does not truncate counts. It sums 65 vacuum sector states against 189 actual source-mixture sector states, with source normalizers explicitly checked against the independent spin enumeration. The single execution `uv run python finite-cycle-check.py` passed 14 checks and wrote `finite-cycle-check.json`. This is one graph, not a parameter scan or a proof by broad enumeration.

## 6. A separate one-dimensional concentration boundary

The infinite nearest-neighbor chain at any \(0<\tau=\tanh\beta<1\) has
\(G(0,y)=\tau^{|y|}\) and \(\chi=(1+\tau)/(1-\tau)\). This is an exact actual-current comparison family, not a counterexample for the original cubic critical model or its Gaussian deletion loss.

Choose Y with probability \(\tau^{|y|}/\chi\). Conditional on Y, every edge on the unique source path from 0 to Y is odd in the source color and therefore present. Every edge off that path has even parity in both colors; their union is independently positive with probability \(1-\operatorname{sech}^2\beta=\tau^2\). Consequently

\[
|C|=|Y|+L+R+1,\qquad
P(L=k)=P(R=k)=(1-\tau^2)\tau^{2k},                       \tag{OC23}
\]

with L,R independent of each other and of Y. This description includes Y=0. In particular \(E|C|=\chi\), as required by OC3.

As tau increases to one,
\((1-\tau)|Y|\Rightarrow\operatorname{Exp}(1)\), and
\((1-\tau)L,(1-\tau)R\Rightarrow\operatorname{Exp}(2)\), independently. Since \((1-\tau)\chi\to2\),

\[
\frac{|C|}{\chi}\Rightarrow Z=\operatorname{Exp}(2)
                          +\operatorname{Gamma}(2,4),
\qquad
E e^{-tZ}=\frac1{(1+t/2)(1+t/4)^2}.                     \tag{OC24}
\]

The two summands in Z are independent; the gamma convention is shape 2 and rate 4. Its continuous distribution function is

\[
P(Z\le a)=1-4e^{-2a}+(3+4a)e^{-4a}\quad(a\ge0).
\]

Hence

\[
\lim_{\tau\uparrow1}P^\chi(|C|<\chi/2)
=1-4/e+5/e^2>0.                                        \tag{OC25}
\]

Thus diverging susceptibility and the actual source-mixture construction do not force relative mass concentration in the general ferromagnetic class. This statement is about mass. It neither proves a low-loss event for the original 3D law nor refutes an original-model refinement of IW21.

## 7. Source boundary and disposition

Direct repository intake was read at immutable main snapshot `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`:

* P332 `work/exterior-field-normalizer-loss-and-subcritical-response.md`, blob `33db3c7b16e49cdc48149081f70bf2f6e1fd7d93`, read in full; source of EFNR18 and the fixed-subcritical complete-component passage.
* P332 `work/zero-field-complete-component-response.md`, blob `8eb785064936b2f29383ca6025a00cf3a0e805c0`, read in full after recovering the long display; source of the credited ZCC17 and ZCC18–20 reading boundary. No paired source review was freshly read by this actor in this occupancy task.
* Own B20 `work/batch20-inverse-loss-window.md`, sections 1–7 read locally, especially IW16–26; source of the precise low-loss target and retained original Gaussian conventions. The local copy was read before root reported B20 publication at `d8fbc989`.

The directly read primary mathematical source is [Aizenman–Duminil-Copin, Marginal triviality of the scaling limits of critical 4D Ising and phi4 models](https://www.unige.ch/~duminil/publi/20194dising.pdf), Appendix A.1–A.2: Lemma A.1, Corollary A.2, Proposition A.3, and Remarks A.4–A.5 were read, including PDF page images at zero-based indices 47 and 48 for the two A.3 pages. The whole 56-page paper was not read anew. The finite source comparison was re-proved in OC4–7, so the variable inconsistencies in the early PDF's displayed proof are not adopted.

The primary [van Engelenburg–Garban–Panis–Severo one-arm manuscript](https://arxiv.org/html/2510.23423v2), Lemma 6.3 and the nearby proof discussion, was read to locate ADC A.3. Its FK tree bound and its high-dimensional one-arm theorems are not premises here. Other broad searches and the opening of Aizenman's part III were source routing only, not whole-paper reviews or additional theorem inputs.

The new integrated conclusions proposed for adoption are OC3's explicit susceptibility normalization, OC11's summed two-sided bound with the retained negative term, the finite hole identity OC12, Gaussian mass/loss estimates OC14–18, the Laplace deduction OC19–20, and the exact calibrations OC21–25. Their classical inputs and unproved applications remain separate. No k-step path bound for arbitrary k is assumed: ADC itself explicitly states that its proof does not extend from k=2. No FKG property of the present component law, critical susceptibility-mixture measure, positive macroscopic loss threshold, vanishing IW21 tail, non-Gaussian limiting field, fixed exponent, or conformal covariance has been proved here.
