# Weighted clocks, original-source component mass and a deletion stopping-time tail

Research batch 21, unit **Ising 3.3.2**. Source checkpoint: `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`. The original three-dimensional non-Gaussian conformal-limit problem remains open.

The actual sourced-plus-vacuum deletion component has a quantitative lower tail for its original source mass. This holds on every finite ferromagnetic graph and every induced remainder, with unchanged observing weights. For the original Gaussian source it gives tightness away from zero at the susceptibility mass scale at **all** real source scales, without a fourth-defect or selected-radius hypothesis. Along the genuine source-averaged deletion chain, it also gives an exponential-moment upper bound for the first fixed-fraction variance-loss time, strengthening the existing mean-time bound.

The proof extends the peer's constant-rate, source-supported clearing estimate to deterministic weighted clocks. Its auxiliary clearing experiment uses one original double-vacuum record. The final mass and stopping-time assertions concern the original law `Q_w`; they do not identify these two processes. No vacuum is removed from a lower bound, no source is retuned, and no new macroscopic surviving-pair covariance lower bound is claimed.

## 1. Finite laws and the weighted clearing identity

Let H be a finite graph with finite nonnegative Ising couplings and free zero-field boundary conditions. Write G_A for the covariance on an induced remainder A, extended by zero whenever a labelled endpoint is absent. Fix a nonzero nonnegative source w, always restricted without changing its coefficients, and put

\[
M_{w,A}=\sum_{x\in A}w_x\sigma_x,\quad
W_A=\sum_{x\in A}w_x,\quad
F_A(z)=\sum_{x\in A}w_xG_A(x,z),\quad
V_A=\sum_{x\in A}w_xF_A(x).
\tag{WC1}
\]

Initially use W=W_H>0 and V=V_H>0. The original component law is the exact ordered endpoint mixture

\[
Q_{w,H}=\sum_{x,y\in H}
\frac{w_xw_yG_H(x,y)}{V}\,P_H^{x\triangle y,\varnothing}.
\tag{WC2}
\]

Under the displayed conditional law the two original full integer currents are independent; K is the complete positive-support component of the first marked endpoint x in their sum. Zero-weight pairs are omitted. When x=y the parity boundary is empty, both currents are sourceless, and x remains marked. Thus K contains at least one positive-source vertex. Vacuum components attached to the source component are retained.

Choose deterministic rates \(\rho_z\ge0\), requiring \(\rho_z>0\) whenever \(w_z>0\), and define

\[
A_\rho=\sum_{z:w_z>0}\frac{w_z^2}{\rho_z},\qquad
S_\rho=\frac{V}{A_\rho},\qquad
R_\rho(K)=\sum_{z\in K}\rho_z.
\tag{WC3}
\]

All these quantities use the original source and graph. Non-source sites may also have positive rates. In a separate experiment, sample one pair of independent sourceless currents on H, and independent first-arrival times \(T_z\sim\operatorname{Exp}(\rho_z)\); a zero rate means no arrival. At time t delete every component of that **same current pair** meeting the arrived set \(B_t=\{z:T_z\le t\}\). Denote the remaining graph by A_t.

The exact identity is

\[
\boxed{
E_{Q_{w,H}}e^{-tR_\rho(K)}
=\frac{E^{\rm clear}V_w(A_t)}{V},\qquad t\ge0.
}
\tag{WC4}
\]

Here is its partition accounting. For a deterministic observed set B, reveal the complete internal records of every double-vacuum component touching B, with union S and complement D. Every crossing occupation is zero. If the revealed interior weight is W(r), its probability is
\(W(r)(Z_D^{\varnothing})^2/(Z_H^{\varnothing})^2\).
Multiplication by the zero-extended G_D(x,y) replaces one exterior vacuum factor by its x-triangle-y source partition, provided both marks survive. Summing records gives

\[
E^{0,0}G_D(x,y)
=G_H(x,y)P_H^{x\triangle y,\varnothing}(K\cap B=\varnothing).
\]

This includes x=y: the covariance is one only if that labelled vertex survives, and otherwise is zero. For G_H(x,y)=0 both unnormalized masses vanish. Average independent clocks: conditional on K, avoidance has probability \(\prod_{z\in K}e^{-t\rho_z}\). Finally contract the two endpoints with w_xw_y/V. This proves WC4 with precisely the weights in WC2.

## 2. Laplace and negative-moment bounds

**Theorem 1.** In the preceding finite experiment,

\[
\boxed{
E_{Q_{w,H}}e^{-tR_\rho(K)}\le\frac1{1+tS_\rho}
\quad(t\ge0).
}
\tag{WC5}
\]

In particular, for \(Z_\rho=R_\rho(K)/S_\rho\),

\[
\boxed{
Q_{w,H}(Z_\rho\le\varepsilon)
\le\varepsilon e^{1-\varepsilon}\quad(0<\varepsilon\le1),
\qquad
E_{Q_{w,H}}Z_\rho^{-r}\le\Gamma(1-r)\quad(0<r<1).
}
\tag{WC6}
\]

For any \(\varepsilon>0\), the simpler bound
\(Q(Z_\rho\le\varepsilon)\le\min\{1,e\varepsilon/(1+\varepsilon)\}\)
also holds. No endpoint r=1 is asserted.

**Proof.** Reveal arrivals and complete cleared current records, while leaving future clocks and remaining currents unobserved. Component factorization gives two fresh independent sourceless currents on the induced remainder. At any surviving z its first-arrival clock is still unexpired, hence its conditional rate remains \(\rho_z\). An arrival at an already removed vertex is skipped. The conditional component kernel at an alive z is the original rooted double-vacuum law \(P_{z,A}=Q_{e_z,A}\).

The singleton clearing identity has the exact rank-one form

\[
E_{P_{z,A}}[G_A(x,y)-G_{A\setminus K}(x,y)]
=G_A(x,z)G_A(y,z).
\]

Consequently its variance decrement has mean F_A(z)^2. The finite-state clock generator, with zero extension at removed vertices, gives

\[
\frac{d}{dt}E^{\rm clear}V_w(A_t)
=-E^{\rm clear}\sum_z\rho_z F_{A_t}(z)^2.
\tag{WC7}
\]

Weighted Cauchy--Schwarz on each actual remainder gives

\[
V_A^2=\left(\sum_z w_zF_A(z)\right)^2
\le A_\rho\sum_z\rho_zF_A(z)^2.
\tag{WC8}
\]

One could first use the smaller sum over surviving source sites; the original deterministic A_rho suffices. An extinct observing source gives zero on both sides. For \(y(t)=E V_w(A_t)/V\), Jensen now yields

\[
y'(t)\le-\frac V{A_\rho}y(t)^2,
\qquad y(0)=1.
\]

Integrating the reciprocal inequality up to a possible zero gives \(y(t)\le(1+tS_\rho)^{-1}\); after a zero the variance remains zero. WC4 proves WC5.

For any s≥0, exponential Markov gives
\(Q(Z_\rho\le\varepsilon)\le e^{s\varepsilon}/(1+s)\).
When 0<epsilon<1 its minimum is at \(s=\varepsilon^{-1}-1\), giving the first bound in WC6. At epsilon=1 the bound is one. The choice s=epsilon^{-1} gives the simpler displayed bound. Finally, Z_rho is positive because a positive-source endpoint belongs to K and has positive clock rate. Tonelli and the standard gamma integral give

\[
E Z_\rho^{-r}
=\frac1{\Gamma(r)}\int_0^\infty s^{r-1}E e^{-sZ_\rho}\,ds
\le\frac1{\Gamma(r)}\int_0^\infty\frac{s^{r-1}}{1+s}\,ds
=\Gamma(1-r).
\]

The restriction 0<r<1 is exactly the integrability condition at both endpoints. ∎

The source-proportional choice \(\rho_z=w_z\) is the relevant specialization. Put

\[
s_w(K)=\sum_{z\in K}w_z,\qquad S=V/W,\qquad Z_w=Ws_w(K)/V.
\]

Then A_rho=W, and Theorem 1 becomes

\[
\boxed{
E_{Q_w}e^{-t s_w(K)}\le\frac1{1+tV/W},\quad
Q_w(Z_w\le\varepsilon)\le\varepsilon e^{1-\varepsilon},\quad
E_{Q_w}Z_w^{-r}\le\Gamma(1-r).
}
\tag{WC9}
\]

The probability bound has the epsilon range in WC6. Multiplying w by a positive constant does not change Q_w or Z_w. This is a statement about the original sourced-plus-vacuum component, proved using a separate double-vacuum clock experiment.

The rate choice also has a simple variational meaning. At fixed total clock rate \(\sum_z\rho_z=B\), Cauchy--Schwarz gives \(A_\rho B\ge W^2\); equality occurs for rates proportional to w and zero elsewhere. Thus source-proportional rates maximize the coercivity constant V/A_rho obtained by this proof. This is not a claim of optimality of the actual clearing loss over all experiments.

## 3. Exponential moments for the genuine deletion history

Return to the actual discrete deletion chain: in each induced remainder A_j draw a fresh component with conditional law \(Q_{w,A_j}\), conditional on the **entire** preceding record, and delete it. The source coefficients are unchanged. At source extinction use the empty-component cemetery rule. Write W_j,V_j for the actual remaining quantities and

\[
\gamma_0=V_0/W_0^2,\qquad
\tau_a=\inf\{j\ge0:V_j\le(1-a)V_0\},\qquad 0<a<1.
\tag{WC10}
\]

In a finite graph tau_a is bounded by the initial number of positive-source vertices: every nonextinct component contains such a vertex, and V=0 when none remain. The first threshold is at a state index j. In particular \(\{\tau_a>m\}=\{V_m>(1-a)V_0\}\).

**Theorem 2.** Put \(r_a=((1-a)\gamma_0)^{-1}\). Then for every theta≥0,

\[
\boxed{
E e^{\theta\tau_a}\le\exp\{r_a(e^\theta-1)\}.
}
\tag{WC11}
\]

For every integer m>r_a,

\[
\boxed{
P(\tau_a\ge m)
\le\exp\{-r_a\mathcal H(m/r_a)\},\qquad
\mathcal H(x)=x\log x-x+1.
}
\tag{WC12}
\]

Consequently the same bound holds for \(P(\tau_a>m)\); using m+1 on the right gives the sharper integer version when m+1>r_a. The mean bound \(E\tau_a\le r_a\) is the already established H12, now recovered from a stronger exponential-moment statement. WC11 is the positive-exponential-moment bound of a Poisson variable of mean r_a; it does **not** state that tau_a has that distribution, or supply an unproved variance comparison.

**Proof.** Let \(s_j=W_j-W_{j+1}\) be the deleted original source mass. Applying WC9 conditionally to the current remainder, and using W_j≤W_0, gives on j<tau_a

\[
E[e^{-t s_j}\mid\mathcal F_j]
\le\frac1{1+tV_j/W_j}
\le\frac1{1+tS_a},\qquad
S_a=(1-a)V_0/W_0.
\tag{WC13}
\]

For any fixed t≥0, the process

\[
Z_j(t)=(1+tS_a)^{j\wedge\tau_a}
\exp\!\left(-t\sum_{i<j\wedge\tau_a}s_i\right)
\tag{WC14}
\]

is therefore a nonnegative supermartingale starting at one. The exponent uses precisely the mass removed before the stopped state. Optional stopping is elementary here because tau_a is bounded in the finite graph. The total removed mass is at most W_0, so

\[
E(1+tS_a)^{\tau_a}
\le e^{tW_0}E Z_{\tau_a}(t)\le e^{tW_0}.
\]

Substitute \(t=(e^\theta-1)/S_a\), and use W_0/S_a=r_a, to obtain WC11. The same proof stopped first at tau_a wedge n bounds \(E e^{\theta(\tau_a\wedge n)}\) without using a deterministic lifetime bound. Exponential Markov and the optimizing theta=log(m/r_a)>0 prove WC12 for the event tau_a≥m. Taking the right derivative at theta=0 proves the mean assertion; no higher derivative inequality is inferred. ∎

An equivalent useful high-probability variance statement is: for 0<q<1 and an integer m with mq gamma_0>1,

\[
P(V_m>qV_0)
\le\exp\!\left\{-\frac1{q\gamma_0}
\mathcal H(mq\gamma_0)\right\}.
\tag{WC15}
\]

This uses the slightly weaker m rather than m+1 version. It strengthens the Markov tail available from the old mean-time estimate, while retaining its scale 1/gamma_0. It is not a full-extinction estimate uniform as q tends to zero.

## 4. The original Gaussian source at every scale

Use the actual critical nearest-neighbor free state on the cubic lattice and the unchanged source

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad N\ge1\text{ real},\quad
W_N=\sum_xw_N(x),\quad V_N=E M_N^2,\quad
S_N=V_N/W_N.
\tag{WC16}
\]

Write \(\chi_N=\sum_{|x|_\infty\le\lfloor N\rfloor}G_c(x)\).
The already retained Gaussian source comparisons, H14 and the estimates preceding H33 of the own true-deletion note, give

\[
W_N\asymp N^3,\qquad V_N\asymp N^3\chi_N,
\qquad \sup_xF_N(x)\le C\chi_N,
\qquad S_N\asymp\chi_N.
\tag{WC17}
\]

Changing the fixed lattice norm only changes constants. These are susceptibility comparisons, not a pure-power assertion. The upper potential estimate is in the original translation-invariant state; no such symmetry is imposed on a random remainder.

There is a canonical one-step Q_(w_N) law: mix the original infinite-volume finite-pair current laws with the summable endpoint weights \(w_N(x)w_N(y)G_c(x,y)/V_N\). Each finite-pair sourced-plus-vacuum component is almost surely finite. For completeness, the free-graph reflected screen, applicable also to equal marked endpoints, bounds its escape mass from a localization cube by twice the sum of six reflected infinite-state correlations. At fixed endpoints these tend to zero by the infrared bound. Finite-count current convergence and this screen pass complete component records, rather than only local connection events. Thus no global event has been passed solely by local weak convergence.

One may first truncate w_N to a finite source box and exhaust true free outer boxes there. The preceding complete-component passage gives WC9 for that finite source in the original infinite state. As the source cutoff L grows, its endpoint law is the full endpoint law conditioned to place both endpoints inside the cutoff; its normalizer V_(N,L) increases to V_N. These endpoint laws converge in total variation. Moreover

\[
\sup_K|s_{w_N}(K)-s_{w_{N,L}}(K)|
\le\sum_{x\notin\Lambda_L}w_N(x)\longrightarrow0.
\tag{WC18}
\]

This passes the bounded Laplace functions and identifies their limits with the canonical one-step law. Integrating their bound, as in the finite proof, establishes the negative moments directly. No infinite adaptive deletion history is needed for this one-step construction.

**Corollary 3.** For the actual one-step original Gaussian-source component, put \(Z_N=s_{w_N}(K)/S_N\). Uniformly in every real N≥1,

\[
\boxed{
E_{Q_{w_N}}e^{-t Z_N}\le\frac1{1+t},\quad
Q_{w_N}(Z_N\le\varepsilon)\le\varepsilon e^{1-\varepsilon}
\ (0<\varepsilon\le1),\quad
E_{Q_{w_N}}Z_N^{-r}\le\Gamma(1-r)\ (0<r<1).
}
\tag{WC19}
\]

The exact one-site occupation formula and Tonelli give the complementary upper first moment:

\[
E_{Q_{w_N}}s_{w_N}(K)
=\frac1{V_N}\sum_xw_N(x)F_N(x)^2
\le\sup_x F_N(x)\le C\chi_N.
\]

Therefore

\[
\boxed{1\le E Z_N\le C,\qquad Q(Z_N\ge R)\le C/R.}
\tag{WC20}
\]

The lower mean follows either by weighted Cauchy--Schwarz in this identity or by differentiating the Laplace bound at zero. Equations WC19--WC20 make these actual component masses tight both at infinity and away from zero in probability. Every subsequential probability limit assigns probability one to (0,infinity), and has all the displayed bounded fractional negative moments. The finite graph proof required no small defect, selected radii, fixed critical exponent, prescribed covariance tangent, or field-law limit.

For histories retain the conservative finite-experiment formulation. At fixed N truncate the source, and then use a containing true free box H. Run the full actual source-averaged deletion chain with that graph's V_(N,L,H), W_(N,L) and threshold. WC11--WC15 hold before either limit. First exhaust H at fixed N,L, and then send L to infinity. The deterministic initial parameters converge to W_N,V_N. Thus, with \(r_{a,N}=W_N^2/((1-a)V_N)\),

\[
\boxed{
\limsup_{L\to\infty}\limsup_{H\uparrow\mathbb Z^3}
E_{N,L,H}e^{\theta\tau_a}
\le\exp\{r_{a,N}(e^\theta-1)\}.
}
\tag{WC21}
\]

The analogous tail bound passes for every fixed integer threshold. Only after these fixed-N statements may N and a chosen integer m_N vary. Since \(r_{a,N}\asymp_a N^3/\chi_N\), the upper tail at a fixed factor larger than r_(a,N) decays exponentially in that susceptibility horizon. One can instead apply the uniformly bounded-horizon stopped statement preceding WC15 and take finite-statistic subsequences. WC21 does not identify a unique infinite Gaussian deletion history, a limiting random remainder, or a limit of its stopping-time indicator.

## 5. What this improves, and what it leaves open

The own true-deletion proof H6--H15 already gives E s_w(K)≥V/W, the universal defect bound delta≥gamma=V/W², cumulative mean variance loss, and E tau_a≤1/((1-a)gamma). The additions here are the full one-step Laplace lower-tail control and reciprocal moments, their all-scale original Gaussian interpretation, and the actual-chain positive exponential-moment bound. None uses unproved contraction of D/V. The auxiliary clock has no need for fourth-cumulant contraction at all.

The peer constant-rate result applies when the observing source is supported on the queried set; WC3--WC8 explain the role of that condition. A plane clock with zero rates off the plane gives no finite A_rho for a bulk source with nonzero coefficients off that plane. Therefore this argument does not transfer the peer's plane-source lower tail to its opposite-bulk component contact law. Its unproved component-likelihood uniform integrability remains unproved.

The controlled mass is weighted **source occupation in the complete sourced-plus-vacuum component**. It is not occupation of the first current alone, physical two-original-current connection, a native odd-component capacity, or the covariance decrease among surviving source pairs. At the Gaussian scale it is of order chi_N, while the total source mass is of order N³. The corresponding ratio is gamma_N≈chi_N/N³, which can tend to zero. The stopping upper scale is 1/gamma_N. The previously proved vanishing-loss horizon is m_N delta_N→0; delta_N≥gamma_N makes these statements compatible. The stronger upper tail does not create an overlap of those incompatible hypotheses.

In particular, the positive surviving-pair event required by the own lifetime criterion is not obtained. The initial direct-endpoint covariance contribution is still at most order chi_N/N³ in mean (and at most C/N by the infrared bound), as recorded in H28--H35. Source mass tightness at its susceptibility scale supplies no uniform positive Gamma_N or fourth deficit. The original fixed-power normalization, full field convergence, non-Gaussianity and complete conformal hierarchy retain their previous status.

## 6. Source and novelty scope

All repository inputs below were read at the fixed actual main `18cfbfb38e5737cf6ed73278376a59634ab1a7a2` unless an older own attribution is explicitly retained. Other units were read-only.

| Input | Git blob | Use here |
|---|---|---|
| unit −2 `msg/plane-clearing-covariance-flow.md` | `b3a403900caa68a4424fabf44e63fd845711e4ca` | (66), (69): constant-rate plane-supported comparison; the extension to deterministic weighted clocks is proved above |
| unit −2 `msg/plane-vacuum-clearing.md` | `f858933975587f6cb144c791107958c9fa82beb7` | (1)--(3): complete-record clearing identity; (53)--(61): distinct bulk-plane likelihood gap |
| original unit `work/current-hit-prediction.md` | `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da` | (15b)--(15c): original finite clearing and rooted rank-one factors, read directly |
| original unit `work/white-source-occupation.md` | `61fdeddfa35fc7f014c18f5e737ce4c904ee103a` | only its unconditional free-graph screen (7)--(10), read directly; no white-tangent hypothesis is adopted |
| own `work/true-deletion-horizon.md` | `b3821c8aba4263f28fd7b7e0d9e748d979b0797a` | H4, H6--H15, H28--H35; source scales, earlier mean bound and exact remaining physical gap |
| own `work/lifetime-surviving-covariance.md` | `6cfabe1a8a0d89d2b499ee86c7328bcda8aa14bc` | distinction between occupied source mass and the required original-variance surviving-pair jump |

The comparison with prior work is bounded to these read proofs and the accompanying batch intake, plus a filename and local-text check for existing weighted-clock/source-mass results. It is not an assertion of bibliographic priority or an exhaustive repository-wide theorem search. The finite argument is analytic; no enumeration, fit or simulation is used as proof.
