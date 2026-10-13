# Rooted FK exponential moments and exterior response budgets

**Unit:** Ising 3.3.8. **Batch:** 49, 2026-10-13 UTC.
**Mathematical authors:** `/root` and `/root/global_resume`.
**Status:** complete author candidate; new nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

The actual full FK source square has the unrooted exponential bound
in VB44. We prove an additional rooted bound with its own exact
normalizer F_u: E[M_u exp(sS/V)]<=F_u(1-2s)^(-3/2). It follows
from a nonnegative-field GHS derivative and a positive cluster-coloring
identity, rather than a coefficientwise comparison of all moments.

We then localize FU48's true finite-update response by events outside
the updated edges. The resulting bound uses an explicitly defined
root-mass weighted probability while preserving the original history
law in the physical response. Zero or infinite total weights are
handled without an update-count moment. The existing unrooted
rare-event bound remains available with its different probability.
These are amplitude upper budgets; they establish no positive
macroscopic response or complete scaling-limit theorem.

## 1. Actual finite free laws, whole source masses and the field derivative

First let E be a finite ferromagnetic zero-field Ising graph with
free boundary conditions and finite nonnegative edge couplings.
Zero edges may be omitted, parallel copies are allowed and loops
have constant spin weight. Let mu_E and phi_E be its actual spin
and Edwards--Sokal FK laws. For a nonzero source w>=0 put
\[
 \begin{split}
 X&=\sum_xw_x\sigma_x,\qquad W=\sum_xw_x,\qquad
 V=\mu_E X^2>0,\qquad F_u=\mu_E(\sigma_uX),\\
 M_C&=\sum_{x\in C}w_x,\qquad M_u=M_{C_E(u)},
 \qquad S=\sum_{C\in\mathcal C_E}M_C^2.
 \end{split}
 \tag{RE1}
\]
Thus 0<=M_u<=W, M_u^2<=S<=W^2, phi_E M_u=F_u and
phi_E S=V. All source and vertex weights are retained. The
infinite application is the original canonical critical free
state on the full cubic lattice with a summable nonnegative source.

Use the actual finite Ising field tilt
\[
 Z(\lambda)=\mu_E e^{\lambda X},\qquad
 m_u(\lambda)=\mu_{E,\lambda w}\sigma_u,
 \qquad m_w(\lambda)=\mu_{E,\lambda w}X.
 \tag{RE2}
\]
For lambda>=0, PB6--PB7's finite nonnegative-field GHS comparison,
including repeated vertices, gives
0<=Cov_{lambda w}(sigma_u,sigma_x)<=mu_E(sigma_u sigma_x).
Summing with the positive source, integrating from zero, and then
integrating (log Z)'=m_w prove
\[
 \begin{split}
 0\le m'_u(\lambda)
   &=\operatorname{Cov}_{\lambda w}(\sigma_u,X)\le F_u,\\
 0\le m_u(\lambda)&\le\lambda F_u,
 \qquad 0\le m_w(\lambda)\le\lambda V,\\
 Z(\lambda)&\le e^{V\lambda^2/2}\qquad(\lambda\ge0).
 \end{split}
 \tag{RE3}
\]
At zero both means vanish by spin-flip symmetry. The scalar
exponential estimate is already VB9. The additional step here
keeps the particular spin u in the differentiated expectation.
Indeed h_u(lambda)=mu_E[sigma_u exp(lambda X)]=Z m_u satisfies
\[
 \begin{split}
 0\le h'_u(\lambda)
 &=\mu_E[\sigma_u X e^{\lambda X}]\\
 &=Z(\lambda)[m'_u(\lambda)+m_u(\lambda)m_w(\lambda)]\\
 &\le F_u(1+V\lambda^2)e^{V\lambda^2/2}.
 \end{split}
 \tag{RE4}
\]
This proof first applies at lambda>=0. Spin flip makes h_u odd
and h'_u even, so RE4 holds for every real lambda. The random
variable sigma_u X need not be pointwise nonnegative; RE4 is an
expectation identity and inequality.

## 2. Positive coloring and a Gaussian integral give the rooted theorem

Condition on an FK configuration and color its clusters independently
by fair signs epsilon_C. Singling out u's cluster gives
\[
 E_\epsilon[\sigma_u e^{\lambda X}]
   =\sinh(\lambda M_u)
           \prod_{C\ne C_E(u)}\cosh(\lambda M_C).
 \tag{RE5}
\]
Differentiation within this finite coloring law gives the exact
positive expression
\[
 \begin{split}
 E_\epsilon[\sigma_u X e^{\lambda X}]
 &=M_u\prod_C\cosh(\lambda M_C)\\
 &\quad+\sum_{D\ne C_E(u)}M_D
    \sinh(\lambda M_u)\sinh(\lambda M_D)
        \prod_{C\ne C_E(u),D}\cosh(\lambda M_C)\\
 &\ge M_u E_\epsilon e^{\lambda X}.
 \end{split}
 \tag{RE6}
\]
Every summand on the second line is nonnegative for all real lambda:
the two hyperbolic sines have the same sign. Zero masses, isolated
vertices and a single cluster cause no exception. This justifies
the lower bound without applying Jensen to a signed spin factor.

Take an independent standard real Gaussian g and a=sqrt(2s/V),
where 0<=s<1/2. Integrate RE6 at lambda=ag and use conditional
Jensen, with E_epsilon X^2=S:
\[
 \begin{split}
 E_g\,\mu_E[\sigma_u X e^{agX}]
 &\ge E_{\varphi_E}\left[M_u E_\epsilon e^{sX^2/V}\right]\\
 &\ge E_{\varphi_E}\left[M_u e^{sS/V}\right].
 \end{split}
 \tag{RE7}
\]
At fixed finite source, |X|<=W pays absolute integrability when
interchanging the signed spin expression with the Gaussian integral.
The cluster expression in RE6 is nonnegative, so Tonelli also applies
directly to it. The auxiliary Gaussian is only an integration device.

On the other side, RE4 and elementary Gaussian integration give
\[
 \begin{split}
 E_g\,\mu_E[\sigma_u X e^{agX}]
 &\le F_u E_g[(1+2sg^2)e^{sg^2}]\\
 &=F_u[(1-2s)^{-1/2}+2s(1-2s)^{-3/2}]\\
 &=F_u(1-2s)^{-3/2}.
 \end{split}
 \tag{RE8}
\]
Consequently
\[
 \boxed{\quad
 E_{\varphi_E}[M_u e^{sS/V}]
       \le F_u(1-2s)^{-3/2},\qquad 0\le s<1/2.
 \quad}
 \tag{RE9}
\]
The normalizer is the original variance V and the particular
original profile F_u. No Gaussian spin law or source-normalizer
replacement has been introduced.

## 3. Infinite free passage and the actual rooted probability

First fix u and a nonzero finitely supported w. Pass increasing
finite free boxes containing u and this support in their monotone
FK coupling. Every connection among the finitely many relevant
vertices has a finite path witness. Thus M_u and S converge to
their actual infinite-free values, and F_{u,n}->F_u, V_n->V.
Once the nonzero source has been included, V_n>=sum_xw_x^2>0.
Together with M_u<=W and S<=W^2, this supplies a fixed finite
dominating bound for the normalized exponentials in RE9.

Next increase finite truncations of a summable w, after at least
one positive weight is included. Root masses and cluster source
squares converge by nonnegative summation; V and F_u converge
using 0<=G<=1 and the fixed summable weights. The common W bound
and a positive variance floor again pay domination. This proves
RE9 for the original summable source at each fixed physical scale.
Infinite FK clusters are permitted: their source masses are finite.
No mesh limit is interchanged with either of these passages.

If F_u=0, M_u=0 phi_E-almost surely and RE9 is trivial. Otherwise
define the explicit probability and its normalized source square
\[
 d\widehat\varphi_{u,w}=\frac{M_u}{F_u}\,d\varphi_E,
 \qquad Y=S/V,
 \qquad E_{\widehat\varphi_{u,w}}e^{sY}
                         \le(1-2s)^{-3/2}.
 \tag{RE10}
\]
The total mass is one because phi_E M_u=F_u. This is an auxiliary
root-mass reweighting of the full FK law, not the original FK law
or the original source-pair history law. Fatou applied to
(exp(sY)-1)/s as s decreases to zero gives E_hat Y<=3.

Exponential Markov at s=1/4 gives the first bound below. For r>=3,
choosing s=(1-3/r)/2 gives the second:
\[
 \begin{split}
 \widehat\varphi_{u,w}(Y\ge r)&\le2\sqrt2 e^{-r/4}
                                      \qquad(r\ge0),\\
 \widehat\varphi_{u,w}(Y\ge r)&\le
          (r/3)^{3/2}e^{-(r-3)/2}\qquad(r\ge3).
 \end{split}
 \tag{RE11}
\]
One may cap either by one. These are Laplace and tail inequalities,
not equality in distribution or stochastic domination by a named
chi-square random variable. No coefficientwise bound on all higher
moments is inferred from the Laplace inequality.

For any measurable selector 0<=chi<=1 on this rooted FK space put
p=E_hat chi. It is the selector mass, and an event probability
when chi is an indicator. If p>0, Jensen under the probability
with density chi/p and RE10 at s=1/4 give
\[
 E_{\widehat\varphi}(\chi Y)
 \le4p\log\frac{E_{\widehat\varphi}(\chi e^{Y/4})}{p}
 \le4p\log(2\sqrt2/p).
 \tag{RE12}
\]
Since M_u/sqrt(V)<=sqrt(Y), Cauchy--Schwarz gives both
E_hat(chi M_u)/sqrt(V)<=sqrt(3p) and the bound obtained from
sqrt(p E_hat(chi Y)). Therefore
\[
 \boxed{\quad
 E_{\varphi_E}[M_u^2\chi]\le F_u\sqrt V\,\Phi(p),
 \qquad
 \Phi(p)=\min\{\sqrt{3p},2p\sqrt{\log(2\sqrt2/p)}\},
 \quad\Phi(0)=0.
 \quad}
 \tag{RE13}
\]
For p=0 all these nonnegative weighted expectations vanish.
The convention agrees with the limit p down to zero. The first
Cauchy--Schwarz bound uses chi^2<=chi and E_hat Y<=3. The second
uses RE12. At p=1 the result recovers FU17's second-moment bound;
it gives additional control on rare events under the rooted law.

## 4. Retained-edge response under the original proper history law

For the rest of the note use exactly the HB46/FU48 experiment on
the original full critical cubic model. Finite free graphs in
that experiment obey the same statements. Keep the original law
\[
 \nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\pi_{x\to y}(h),
 \qquad H_h=E\setminus K_h,
 \qquad A_h=V(J_h).
 \tag{RE14}
\]
All zero and odd queries stay in K_h, and a diagonal source pair
has its actual empty history. The adopted proper-completion result
makes K_h finite almost surely. After h choose a measurable finite
J_h subset H_h and a time T_h in [0,infinity], before drawing the
independent full FK sample. A fresh independent seed can be included
in h. This does not permit selecting J after inspecting that FK sample.

Let f_h=S_w^{H_h}, let psi_{K_h} be the actual H_h-edge marginal
of phi_E, and let P_T^J be the actual retained-H FK heat-bath
semigroup. FU6 gives the true response
\[
 B_h=\psi_{K_h}f_h-\psi_{K_h}P_{T_h}^{J_h}f_h,
 \qquad0\le B_h\le R_{K_h}(w)\le V.
 \tag{RE15}
\]
At T_h=infinity this is the finite-J conditional equilibrium limit.
It does not add separately computed original-law single-edge bounds.

For a full FK sample condition on the exterior
xi_h=omega restricted to E minus J_h. FU7--FU11 form the finite
graph Q from the H_h minus J_h clusters meeting A_h, with whole
source masses a_i and at most 2|J_h| vertices. The full E minus J_h
connections give the coarser partition alpha. The initial
conditional J law is rho_alpha and the lower finite heat-bath
semigroup is P_T^0, with equilibrium rho_0. The source observable
S_a always counts Q connections before the alpha identifications.
Define the exact exterior integrand
\[
 \Xi_h(\xi_h)=
   (\rho_\alpha-\rho_\alpha P_{T_h}^0)\mathscr S_{\mathbf a},
 \qquad\Xi_h\ge0,
 \qquad B_h=E_{\varphi_E}\Xi_h.
 \tag{RE16}
\]
At infinity the second law in parentheses is rho_0. When J is
empty the expression is zero. The nonnegative sign follows from
FU11's actual increasing-density heat-bath comparison, not from
a positive-semidefinite assertion about its finite kernel.

For any finite A put
Q_A^D=sum_{C in C_D}M_w(C)^2 1_{C intersects A}.
FU12--FU14 identify Q_A^H with S_a and give Q_A^H<=Q_A^E under
the original full sample. Since P_T^0 S_a>=0, we obtain at almost
every exterior
\[
 \begin{split}
 0\le\Xi_h(\xi_h)
 &\le\rho_\alpha\mathscr S_{\mathbf a}
     =E_{\varphi_E}[Q_{A_h}^{H_h}\mid\xi_h]\\
 &\le E_{\varphi_E}[Q_{A_h}^E\mid\xi_h]
 \le E_{\varphi_E}[S\mid\xi_h].
 \end{split}
 \tag{RE17}
\]
Every conditional expectation uses the actual full FK law. The
upper wiring changes the law and is not counted as an H connection
in the observable. The countable graph, finite K,J and measurable
finite-state semigroup give common measurable versions. The cap V
in RE15 applies after the FK expectation; Xi_h<=V pointwise is
neither used nor asserted.

## 5. Exterior localization and the separate unrooted bound

Let 0<=chi_h(xi_h)<=1 be a measurable exterior selector, which
may use all of h, the seed and the full FK bits outside J_h.
On the unchanged product experiment P=nu_w times phi_E define
the captured part of the true response by
\[
 \begin{split}
 \mathcal B_\chi&=E_P[\chi_h\Xi_h],
 \qquad0\le\mathcal B_\chi\le E_{\nu_w}B_h\le V,\\
 \mathcal B_\chi&\le E_P[\chi_h Q_{A_h}^E]
       \le E_P\left[\chi_h\sum_{u\in A_h}M_u^2\right],
 \qquad\mathcal B_\chi\le E_P[\chi_h S].
 \end{split}
 \tag{RE18}
\]
The inequalities multiply RE17 by the exterior-measurable chi
and use the tower property. The rooted sum counts each hit cluster
at least once. Tonelli permits the nonnegative sums without a
cardinality moment. This localizes the exact nonnegative conditional
integrand and does not assign a pathwise contribution to a heat-bath
trajectory. No version of RE18 for an arbitrary J-bit-dependent
selector is asserted; such a selector cannot be pulled through RE17.

Before using the new rooted estimate, retain the existing full-S
budget. VB10--VB11, on the very same source and full law, give
\[
 E_PY=1,\qquad E_PY^2\le3,\qquad
 E_Pe^{sY}\le(1-2s)^{-1/2},
 \qquad Y=S/V,\quad0\le s<1/2.
 \tag{RE19}
\]
The extra history coordinate leaves these expectations unchanged.
For r=E_P chi, Cauchy--Schwarz yields E_P(chi Y)<=sqrt(3r).
If r>0, Jensen under (chi/r)P at s=1/4 also gives
E_P(chi Y)<=4r log(sqrt(2)/r). Hence
\[
 \frac{\mathcal B_\chi}{V}\le\Psi(r),
 \qquad\Psi(r)=\min\{1,\sqrt{3r},4r\log(\sqrt2/r)\},
 \quad\Psi(0)=0.
 \tag{RE20}
\]
When r=0 the weighted integrals vanish. This already controls
events rare under the original product probability, without an
update-count moment. The scalar GHS/Gaussian/Jensen method and
rare-event argument are credited to VB44. RE17--RE18 explain the
application to this exact finite-update exterior response. The
rooted bound is not claimed to be the first rare-event budget or
an unconditionally stronger estimate with the same probability.

## 6. Root-mass mixture: an exact auxiliary law and its response bound

The chosen locus has deterministic full-state profile mass
\[
 F_A(h)=\sum_{u\in A_h}F_u,
 \qquad U(h)=F_A(h)/\sqrt V,
 \qquad\mathcal Z=E_{\nu_w}F_A\in[0,\infty].
 \tag{RE21}
\]
When 0<Z<infinity define a measure on history, vertex and full-FK
space by the explicit density
\[
 \widehat P(dh,du,d\omega)
 =\frac1{\mathcal Z}\nu_w(dh)
       \sum_{v\in A_h}\delta_v(du)M_v(\omega)
                                      \varphi_E(d\omega).
 \tag{RE22}
\]
Tonelli and phi_E M_v=F_v give total mass one. Terms with F_v=0
already have zero mass and require no division by F_v. This auxiliary
law visibly contains the original nu_w and phi_E; it does not replace
the prior in the physical quantity RE18.

Integrate RE9 over the chosen vertices and then over nu_w. Directly
under this mixture, without averaging separate root probabilities,
\[
 E_{\widehat P}e^{sY}\le(1-2s)^{-3/2},
 \qquad E_{\widehat P}Y\le3,
 \qquad Y=S/V.
 \tag{RE23}
\]
The mean follows by the same Fatou argument as in RE10. Put
p=E_hatP chi_h(xi_h), the selector mass under RE22. It differs
in general from r=E_P chi. Jensen under the chi/p tilted law
gives E_hatP(chi Y)<=4p log(2 sqrt(2)/p), and the two
Cauchy--Schwarz arguments of RE13 now apply to this whole mixture.
Together with RE18 they prove
\[
 \boxed{\quad
 \mathcal B_\chi
 \le\mathcal Z E_{\widehat P}[\chi_h M_u]
 \le\mathcal Z\sqrt V\,\Phi(p),
 \qquad
 \frac{\mathcal B_\chi}{V}
       \le\min\{\Psi(r),\,\mathcal Z\Phi(p)/\sqrt V\}.
 \quad}
 \tag{RE24}
\]
The first right-hand expression equals the rooted sum in RE18.
The case p=0 is covered by nonnegativity and Phi(0)=0. No concavity
of Phi is presumed. No unproved conversion from the original r to
the rooted p, or conversely, is made. For chi=1, Phi(1)=sqrt(3),
and the second budget reduces to the averaged FU48 linear locus
bound. The additional information is its rare-selector factor.

## 7. Empty or infinite weights and an unnormalized history cutoff

If Z=0, nonnegativity and Tonelli give sum_{u in A_h}M_u=0 for
P-almost every pair (h,omega). Then its sum of squared rooted
masses is zero, and RE18 gives mathcal B_chi=0. There is no
normalized law to define in this case. If Z=infinity, RE22 is
not a probability and RE24 cannot use that normalizer. Both cases
are handled by a finite cutoff, with no E_nu|J_h| assumption.

For a finite Lambda>0 set
\[
 H_\Lambda=\{h:U(h)\le\Lambda\},\qquad
 \mathcal Z_\Lambda=E_{\nu_w}[1_{H_\Lambda}F_A]
                        \le\Lambda\sqrt V,
 \qquad z_\Lambda=\mathcal Z_\Lambda/\sqrt V.
 \tag{RE25}
\]
When Z_Lambda>0, define hatP_Lambda by inserting 1_HLambda into
RE22 and using Z_Lambda as its normalizer. Put
p_Lambda=E_hatP_Lambda chi. If Z_Lambda=0, define p_Lambda=0
by convention and use the zero response bound; no probability
hatP_Lambda is claimed in that exceptional case.

Keep the restriction of nu_w to H_Lambda unnormalized. The same
argument as RE23--RE24 bounds the restricted physical response by
Z_Lambda sqrt(V) Phi(p_Lambda). On its complement first take the
FK expectation at fixed h, using chi<=1 and B_h<=V in RE15.
This proves, for every finite Lambda>0,
\[
 \boxed{\quad
 \frac{\mathcal B_\chi}{V}
 \le\min\left\{\Psi(r),
        z_\Lambda\Phi(p_\Lambda)+\nu_w(U>\Lambda)\right\}
 \le\min\left\{\Psi(r),
        \Lambda\Phi(p_\Lambda)+\nu_w(U>\Lambda)\right\}.
 \quad}
 \tag{RE26}
\]
The original history probability pays the complement. No pointwise
Xi_h<=V bound is used, and no conditional history normalization
is introduced and then omitted. Each U(h) is finite because J_h
is finite and F_u<=W. Therefore its tail tends to zero as Lambda
increases at each fixed source, even if Z is infinite. Uniform
control along the physical-scale family remains a separate issue.

## 8. All-real Gaussian consequences and the unpaid amplitude

For every real N>=4 use exactly the original Gaussian source and
variance normalizer
\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\qquad
 w_N=g_N/A_N,\qquad V_N=1.
 \tag{RE27}
\]
Take the original laws nu_N, the independent full FK sample,
measurable finite J_N(h), any T_N(h) in [0,infinity], and the
corresponding exterior selectors chi_N. Apply every estimate at
fixed N before taking any limit. No exponent, scale subsequence
or altered source normalizer is selected.

If r_N=E_{nu_N times phi_E}chi_N tends to zero, the existing
unrooted budget RE20 gives mathcal B_{chi,N}->0 through all real N.
A different sufficient criterion from RE26 is
\[
 \lim_{\Lambda\to\infty}
   \limsup_{N\to\infty,\ N\in\mathbb R}\nu_N(U_N>\Lambda)=0,
 \qquad
 p_{\Lambda,N}\longrightarrow0
       \quad\hbox{for each fixed finite }\Lambda>0.
 \tag{RE28}
\]
Indeed, at fixed Lambda the term Lambda Phi(p_Lambda,N) tends
to zero. Take the limsup over real N and then increase Lambda
to obtain mathcal B_{chi,N}->0. The zero-normalizer convention
covers every missing truncated weighted law. Neither the
tightness of U_N nor the weighted rarity in RE28 is newly paid
for a proposed macroscopic update scheme. Finiteness of every
J_N alone does not provide uniform tightness in N.

Conversely, suppose a separate estimate gives
mathcal B_chi/V>=delta>0 and nu_w(U>Lambda)<=delta/2. RE26
then requires z_Lambda Phi(p_Lambda)>=delta/2. In particular
\[
 \mathcal Z_\Lambda>0,
 \qquad p_\Lambda\ge\frac{\delta^2}{12\Lambda^2},
 \qquad r\ge\frac{\delta^2}{3}.
 \tag{RE29}
\]
The bound on p_Lambda uses z_Lambda<=Lambda and
Phi(p)<=sqrt(3p); the separate bound on the original r follows
from RE20. These are different necessary conditions under the
two specified laws. The strictly positive response premise and
any required uniform history-tail bound remain unproved here.

RE9 is a uniform rooted exponential estimate in the actual model;
RE17--RE26 are paid conditional and averaged response upper budgets.
They can control exceptional exterior configurations in a proposed
positive witness, but do not supply that witness. The estimates
depend on nonnegative source masses and do not assert the theorem
for signed Schwartz sources. No conclusion is drawn that collapse
of a chosen finite-J response would upper-bound the full R_K.

The original fixed c and Delta, all-real-mesh full field law with
every Schwartz mixed moment, non-Gaussianity, complete OS and
clustering, separated smooth Schwinger functions and full finite-image
Möbius covariance remain OPEN. In particular the missing original-history
positive macroscopic integral is not replaced by a rooted-law event.

## 9. Proof sources, contribution and review boundary

[PB18](pinned-prefix-budget-batch-18.md), specifically PB6--PB7,
supplies finite nonnegative-field GHS with repeated vertices and
the covariance comparison used in RE3. The new derivative RE4
and explicit positive coloring expansion RE6 are written out in
full. [VB44](vacuum-repair-integrability-batch-44.md), VB9--VB11,
supplies the prior scalar GHS/Gaussian/Jensen method, the fourth
moment and the full-S exponential budget. Its vacuum-mixture
statements are not substituted for the present root-mass law.

[FU48](finite-update-response-kernels-and-locus-budget-batch-48.md),
FU6--FU20, supplies the actual finite-update response, finite
conditional kernel, nonnegative sign, all-time cap and proper
history selection. The new conditional domination RE17 and tower
argument RE18 prove the external-selector application explicitly.
The normalizer construction and cutoff retain that original law.
FU48's rooted third/second-moment estimate is the starting point
strengthened here. The all-real Gaussian source in RE27 is the
same original normalization in FU21, with no new critical rate.

The root formed the rooted field-derivative/Gaussian proof, Phi
and the proposed weighted-history application. Global_resume
checked the all-real-lambda sign, completed and wrote the external
conditional localization, mixture construction, zero/infinite
normalizers and all-real cutoff application, and integrated this
complete manuscript. The root also identified the parallel
unrooted budget in RE20, retained to avoid a false novelty or
uniform-improvement claim. Both are mathematical coauthors.

All proof deductions here are analytic. No numerical simulation,
finite-model enumeration, CAS or executable theorem checker was
performed. Python is used through uv run only for file identities
and text checks. Neither coauthor's check is a nonauthor review.
The [formation record](../msg/formation-rooted-fk-exponential-and-exterior-response-budget-batch-49.md)
records exact saved drafts, actual source-reading scopes, whole
manuscript readbacks and any later complete independent review.
