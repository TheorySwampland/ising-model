# Finite retained-FK relaxation and the full source response

**Unit:** Ising 3.3.8. **Batch:** 46.
**Mathematical author:** `/root`.
**Status:** complete author candidate; full nonauthor review pending.
The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

This note gives positive finite-edge, finite-time certificates for the actual
outside response. Their spatial and temporal exhaustion recovers that response
at each fixed source and finite deletion. The construction keeps the actual
upper restriction density throughout and does not optimize over individual
parity repairs. Its clock is an auxiliary FK resampling clock; no physical
dilation, critical exponent or continuum dynamics is identified with it.

The discrete-revelation series and stopped future budget were already paid in
[PT16, PT7--PT19](prefix-variance-localization-batch-16.md). The positive static
conditional-covariance decomposition was already paid in
[B26, equation BH26](local-block-response-and-history-obstruction-batch-26.md), crediting
CF6--CF9. These are operative predecessors, not new results claimed here.
The spin-parity heat bath of
[CT10, CT25--CT30](contact-response-batch-10.md) is a different kernel.
The finite retained-edge semigroup, its exact mass-product integrand,
application of classical censoring, spatial exhaustion and the ensuing source
clipping are proved below.

## 1. Fixed original laws and observable

Let E be a finite connected nearest-neighbor graph, or the full critical cubic lattice
with its canonical free FK-Ising law. In the finite case fix any finite
beta>0; in the original infinite application beta=beta_c. Write

\[
 p=1-e^{-2\beta},\qquad t=\frac p{2-p}=\tanh\beta,
 \qquad K\subset E\text{ finite},\qquad H=E\setminus K. \tag{HB1}
\]

All vertices and source weights are retained. Fix a nonzero nonnegative
summable source w, set W=sum_x w_x, and let

\[
 f(\omega)=S_H(\omega;w)
   =\sum_{C\in\mathcal C_H(\omega)}\left(\sum_{x\in C}w_x\right)^2,
 \quad V_H=\phi_H f,\quad V=\phi_E S_E(w)>0. \tag{HB2}
\]

Thus 0<=f<=W^2 and V_H<=V. Here phi_H is the actual free deleted FK law.
Use the exact density from
[PM36](parity-cluster-matching-response-batch-36.md) and
[GR42](geometric-parity-repair-response-batch-42.md):

\[
 D_K=\sum_{B\subset K}t^{|B|}I_{\partial B},\qquad
 Z_K=\phi_HD_K,\qquad d_K=D_K/Z_K,\qquad \psi_K=d_K\phi_H.
 \tag{HB3}
\]

I_A says that every H-open cluster contains an even number of A marks.
It is increasing, so d_K is increasing. Moreover

\[
 1\le D_K\le(1+t)^{|K|},\qquad Z_K\ge1,\qquad
 \phi_Hd_K=1,\qquad
 R_K=\operatorname{Cov}_{\phi_H}(f,d_K)
     =\psi_Kf-\phi_Hf\in[0,V]. \tag{HB4}
\]

psi_K is the original full FK restriction to H. No uniform label law, single
favorable boundary label or source-biased history replaces this density.
The true q_K mixture is already contained in HB3. Only retained H edges
will be updated; K remains deleted in every occurrence of S_H.

## 2. Actual finite-edge heat-bath kernels

For e={u,v} in H, let P_e be actual conditional expectation under phi_H given
all coordinates except e. Use the following measurable version of its opening
probability, computed with e absent:

\[
 c_e(\omega)=
 \begin{cases}
 p,&u\leftrightarrow v\text{ in }\omega\setminus\{e\},\\
 t,&u\not\leftrightarrow v\text{ in }\omega\setminus\{e\}.
 \end{cases}
 \qquad
 P_ea=c_ea(\omega^{e,1})+(1-c_e)a(\omega^{e,0}). \tag{HB5}
\]

In finite volume this follows by taking the ratio of the two FK weights:
opening e either leaves the cluster count unchanged or lowers it by one.
For the canonical infinite free law, couple increasing finite free graphs
monotonically. The off-e connection indicators increase to the actual
infinite-graph connection indicator: every connection has a finite path
witness, all of whose finitely many edges eventually appear and are open.
The conditional identity against any bounded outside-e cylinder function
therefore passes by bounded convergence. A monotone-class argument extends
it to the whole outside-e sigma field. This proves HB5 for the actual law;
it does not substitute a separately wired distribution at infinity.

Each P_e preserves phi_H and is a self-adjoint orthogonal projection on
L^2(phi_H). It also preserves increasing functions. Indeed c_e increases
with all the other bits, both values a(omega^{e,b}) increase with them,
and a(omega^{e,1})>=a(omega^{e,0}); the averaged function is independent
of the input e bit.

For a finite J subset H define the bounded generator and its semigroup

\[
 L_J=\sum_{e\in J}(P_e-I),\qquad P_s^J=\exp(sL_J),\qquad s\ge0.
 \tag{HB6}
\]

Equivalently, each edge of J has an independent rate-one Poisson clock and
is resampled with HB5 at each ring. At any finite time there are finitely
many updates. All coordinates outside J stay fixed. This defines a genuine
finite-state conditional dynamics for each outside configuration, even when
H is infinite. No infinite collection of update clocks is constructed here.
For J empty the generator is zero and P_s^J=I.

The Poisson construction proves positivity, Markov contraction, preservation
of phi_H and preservation of increasing functions. Self-adjointness also
follows from the bounded self-adjoint generator. In particular

\[
 \psi_{K,J,s}:=\psi_KP_s^J=(P_s^Jd_K)\phi_H. \tag{HB7}
\]

The density on the right is the evolved actual restriction density. The
invariant law is the genuinely deleted phi_H, not the original full graph.

## 3. Positive response integral with full cluster masses

For any function a define
grad_e a=a(omega^{e,1})-a(omega^{e,0}). Conditional calculation of a
two-point covariance gives the exact bilinear form

\[
 \langle a,-L_Jb\rangle_{\phi_H}
 =\sum_{e\in J}\phi_H\!\left[c_e(1-c_e)
                         (\operatorname{grad}_ea)
                         (\operatorname{grad}_eb)\right]. \tag{HB8}
\]

For bounded a,b this follows by summing
phi_H[a(I-P_e)b]=phi_H[Cov(a,b|outside e)]. There is no additional
factor of one half for the rate-one resampling generator used in HB6.

Let C_u^e,C_v^e be the off-e lower clusters. If they are distinct, opening e
merges exactly those clusters, while if they agree nothing changes. Hence

\[
 \operatorname{grad}_ef
 =2M_w(C_u^e)M_w(C_v^e)
           1_{\{u\not\leftrightarrow v\text{ off }e\}}. \tag{HB9}
\]

These are whole lower-cluster masses, including source arbitrarily far from
the updated edge. They are not masses restricted to J or to a history buffer.

Differentiating phi_H[f P_s^J d_K], using HB8, and integrating gives

\[
 \begin{split}
 \mathcal B_{K,J,T}(w)
 &:=\psi_K f-\psi_{K,J,T}f\\
 &=2t(1-t)\sum_{e=\{u,v\}\in J}\int_0^T
   \phi_H\!\left[
    M_w(C_u^e)M_w(C_v^e)1_{\{u\not\leftrightarrow v\text{ off }e\}}
                  \operatorname{grad}_e(P_s^Jd_K)\right]ds.
 \end{split} \tag{HB10}
\]

The coefficient c_e(1-c_e) reduces to t(1-t) wherever HB9 is nonzero.
All summands in HB10 are nonnegative, since P_s^J d_K is increasing.
All operations at fixed J,K,w,T are justified by bounded functions and a
bounded generator. One may restrict the displayed integral to a measurable
event or time subset and keep a lower bound, with its actual phi_H weight.

Stationarity gives phi_HP_T^Jd_K=1. The exact remainder identity is

\[
 R_K(w)=\mathcal B_{K,J,T}(w)
       +\operatorname{Cov}_{\phi_H}(f,P_T^Jd_K),
 \qquad 0\le\mathcal B_{K,J,T}(w)\le R_K(w)\le V. \tag{HB11}
\]

The remainder is nonnegative by FK association, or by the stochastic-order
argument below. The formula concerns the full response, including the law
of the upper configuration. It does not replace that upper law by a
minimum-cost feasible repair.

## 4. Censoring and monotonicity in both finite parameters

The finite monotone-system censoring principle, including an increasing
initial density, is classical: Peres and Winkler,
[Can extra updates delay mixing?, Theorem 1.1 and Section 2](https://arxiv.org/abs/1112.0603).
The single-bit argument is reproduced here for the actual kernels HB5 and
the actual initial density HB3. No mixing-rate theorem from that paper is used.

Here is a direct proof of the needed censoring statement. Suppose a measure
mu has an increasing bounded density g relative to phi_H. After one update
its density is P_e g and is still increasing. For any increasing bounded a,

\[
 \mu a-\mu P_ea
 =\phi_H[\operatorname{Cov}(a,g\mid\text{outside }e)]\ge0. \tag{HB12}
\]

The last sign is the elementary covariance sign for two increasing functions
of a single Bernoulli bit. Thus one update decreases mu in stochastic order.
Every suffix of update kernels preserves stochastic order, because it
preserves increasing test functions. Deleting one update from a finite
prescribed sequence therefore raises the final law: the common prefix has
an increasing density, HB12 compares the two laws at the deleted step, and
the common suffix preserves that comparison. Repeating this proves the
statement for any censored subset of a finite update sequence.

For J_1 subset J_2, couple their Poisson schedules by keeping only J_1 rings
from the J_2 schedule. Conditional on the finite sequence of ringing edge
labels, the preceding proof applies, with the resampling uniforms integrated
in the P_e kernels. Extending the time interval appends further updates.
Since psi_K has increasing density and phi_H is stationary, this gives

\[
 \phi_H\preceq\psi_{K,J_2,T_2}
 \preceq\psi_{K,J_1,T_1}\preceq\psi_K,
 \quad J_1\subset J_2,\quad 0\le T_1\le T_2. \tag{HB13}
\]

The left inequality also follows by applying a monotone kernel to
phi_H preceq psi_K. Consequently B_{K,J,T}(w) increases when J or T
increases. This is monotonicity of marginal laws and expected source
response; an individual heat-bath trajectory can both open and close edges.

## 5. Infinite time at fixed finite J and a paid finite-block error

Write G_J for the sigma field of all H coordinates outside J and
bar d_J=phi_H[d_K|G_J]. Conditional on G_J, HB6 is an irreducible
finite chain. Every assignment of the J bits has positive conditional
probability, since the actual one-edge probabilities are between t and p.
Its stationary law is precisely the actual conditional FK law.

A uniform conditional coupling proof also gives convergence without assuming
a spectral gap. If m=|J|>=1, during any unit interval require each clock to
ring exactly once and all its uniforms to exceed p. This event has probability

\[
 \delta_m=[e^{-1}(1-p)]^m>0. \tag{HB14}
\]

Every updated bit is then set to zero, irrespective of the other bits or
the outside configuration. At the end of the interval two copies with the
same outside and same updates coincide at the all-zero J state. They stay
coupled afterwards. Independent successive unit intervals give, for every
outside configuration,

\[
 \operatorname{osc}_{J}(P_T^Jd_K)
 \le\frac{(1+t)^{|K|}-1}{Z_K}
                       (1-\delta_m)^{\lfloor T\rfloor}. \tag{HB15}
\]

This proves convergence to bar d_J, uniformly over the finite-block state
and its outside parameter at this fixed K,J. In particular

\[
 \begin{split}
 \mathcal B_{K,J,\infty}(w)
 &:=\lim_{T\to\infty}\mathcal B_{K,J,T}(w)\\
 &=\phi_H[\operatorname{Cov}(f,d_K\mid G_J)],\\
 R_K-\mathcal B_{K,J,\infty}
 &=\operatorname{Cov}_{\phi_H}
       \big(\phi_H[f\mid G_J],\phi_H[d_K\mid G_J]\big)\ge0.
 \end{split} \tag{HB16}
\]

This is the previously known positive total-covariance decomposition,
now identified as the limit of the particular retained-edge dynamics.
The last sign also follows by taking the limit in HB11.

For completeness the temporal part of the remainder obeys

\[
 \begin{split}
 0\le\mathcal B_{K,J,\infty}-\mathcal B_{K,J,T}
 &=\phi_H[\operatorname{Cov}(f,P_T^Jd_K\mid G_J)]\\
 &\le V_H\frac{(1+t)^{|K|}-1}{Z_K}
                 (1-\delta_m)^{\lfloor T\rfloor}.
 \end{split} \tag{HB17}
\]

To see the bound, subtract bar d_J inside the last covariance. Its positive
deviation is at most the oscillation in HB15, whereas f>=0 and phi_Hf=V_H.
The sign follows from monotone time convergence, or conditional FK association.
For J empty both B terms and their difference are zero. The explicit bound
is only a fixed-K,J estimate: neither its exponential K factor nor its
small delta_m is averaged over histories as a finite-moment assertion.

## 6. Exhausting retained edges recovers the entire response

We give the required free-law remote-coordinate lemma, so no infinite-volume
heat-bath ergodicity or unproved mixing rate is imported.

**Lemma.** Let H be a countable locally finite graph with canonical free
FK law phi_H, and let J_n increase through finite edge sets to H. For every
a in L^2(phi_H),

\[
 \phi_H[a\mid G_{J_n}]\longrightarrow\phi_Ha
                    \quad\hbox{in }L^2(\phi_H). \tag{HB18}
\]

**Proof.** First let a be an increasing bounded cylinder function, whose
edge support is contained in J_n for all large n. In a finite free graph
containing J_n, conditioning all edges outside J_n induces a boundary
partition on J_n. A free boundary gives the minimal FK law among these
partitions: the finite common-uniform heat-bath construction orders them,
since the open probability is t or p and increases with wiring.
Thus the conditional mean of a is at least its mean phi_{J_n}^{free}a.

Multiply that inequality by any nonnegative cylinder function of the edges
outside J_n and pass to the free infinite-graph limit. All functions in this
passage are bounded cylinder functions. The resulting integral inequalities,
followed by a monotone-class argument, imply

phi_H[a|G_{J_n}]>=phi_{J_n}^{free}a almost surely.

The deterministic right side converges to phi_Ha by the definition of the
canonical free law. Conditional expectations onto the decreasing fields
G_{J_n} converge in L^2 to their projection onto the intersection of those
L^2 subspaces. This elementary projection fact follows since, for m>=n,
the squared norm of the difference of the two projections is the difference
of their squared norms; the limit lies in every closed subspace.
The projection limit for a is therefore at least phi_Ha almost surely,
and it has that same mean. It must equal the constant phi_Ha.

The increasing cylinder monomials product_{e in F} omega_e, together with
constants, linearly span every cylinder function by inclusion-exclusion.
Cylinder functions are dense in L^2(phi_H). Conditional-expectation
contraction therefore extends the constant-limit conclusion to every
a in that space. This proves HB18. In particular the completed remote-edge
tail is trivial, but the displayed conditional-mean convergence is exactly
what is used below. No assertion about finite mean cluster size is needed.
End of proof.

Apply HB18 to the bounded f and d_K. The last covariance in HB16 tends to
zero. Spatial monotonicity was already proved in HB13. Hence

\[
 \boxed{R_K(w)=\sup_{\substack{J\subset H\ {\rm finite}\\T<\infty}}
        \mathcal B_{K,J,T}(w)
      =\lim_{n\to\infty}\mathcal B_{K,J_n,n}(w).} \tag{HB19}
\]

For the last diagonal limit, fix any J_{n_0}; eventually J_n contains it,
and the times n go to infinity. HB13 first gives a liminf at least
B_{K,J_{n_0},infinity}; then let n_0 increase and use HB16--HB18.
The upper bound is R_K throughout. These are auxiliary exhaustions at
fixed K and fixed source. They choose no physical mesh subsequence and
give no quantitative relation between n and a physical source scale.

## 7. Uniform full-source clipping inside the positive kernel

The actual full-state GHS/coloring budget is already proved in
[VB44, VB9--VB12](vacuum-repair-integrability-batch-44.md):

\[
 \phi_E\exp(sS_E(w)/V)\le(1-2s)^{-1/2},\quad 0\le s<1/2,
 \qquad\phi_E\{S_E(w)/V>u\}\le\sqrt2 e^{-u/4}. \tag{HB20}
\]

For r>=0 set f_r=min(f,rV), and define B_{K,J,T}^{[r]} by replacing f
in the first line of HB10 with f_r. The Dirichlet formula still holds with
grad_e f_r. Both f_r and (f-rV)_+ are increasing. Consequently

\[
 \begin{split}
 0&\le\mathcal B_{K,J,T}^{[r]}\le\mathcal B_{K,J,T},\\
 0&\le\mathcal B_{K,J,T}-\mathcal B_{K,J,T}^{[r]}\\
 &\le\psi_K(f-rV)_+
 \le\phi_E(S_E(w)-rV)_+
 \le4\sqrt2 V e^{-r/4}.
 \end{split} \tag{HB21}
\]

The first bound uses the actual evolved law, which has nonnegative expectation
of (f-rV)_+. The second uses that psi_K is the full FK restriction and
S_H<=S_E on the same full configuration. The final integral of the HB20 tail
pays the constant four. Also the difference is at most R_K<=V, so the
right side may be replaced by V min{1,4 sqrt(2)e^{-r/4}}.

The bound is uniform in finite K,J,T and w. It passes to T=infinity and
HB19. This is clipping of a source observable inside this kernel, using the
already established exponential input. It is not a new bound on the error
of PT's different predictable stopping operation.

## 8. Exact finite nearest-neighbor calibration

Consider the finite rectangle-perimeter cycle from GR42, with K the closing
edge and H the L-edge path, L=2r+1>=3. Give unit source weight only to its
first two neighboring vertices, and call their path edge e_1. Then the
free law on H is product Bernoulli(t),

\[
 f=2+2\omega_{e_1},\qquad
 d_K=\frac{1+t\prod_{e\in H}\omega_e}{1+t^{L+1}},\qquad
 R_K=\frac{2(1-t)t^{L+1}}{1+t^{L+1}}. \tag{HB22}
\]

For the product law the individual heat baths commute, and direct conditional
expectation gives

P_T^J product_{e in H} omega_e
= product_{e notin J} omega_e
  times product_{e in J}[t+e^{-T}(omega_e-t)].

Taking the covariance with f shows, for every J subset H,

\[
 \mathcal B_{K,J,T}=
 \begin{cases}
 (1-e^{-T})R_K,&e_1\in J,\\
 0,&e_1\notin J.
 \end{cases} \tag{HB23}
\]

If e_1 is not updated, f is unchanged along every trajectory. If it is
updated, its centered bit contracts by e^{-T}, while the means of the other
factors remain t. This verifies the rate and covariance coefficient in a
nontrivial true-density example. The response itself decays with L; this
finite NN graph is not a macroscopic lower bound for the full critical lattice.

## 9. Original histories, all-real source scales and the unpaid step

Retain the proper original source-pair law

nu_w(x,y,h)=w_x w_y G_E(x,y) pi_{x to y}(h)/V.

All positive and zero queries enter K_h, and diagonal histories stay empty.
GR42's adopted SP/HC premises make K_h finite almost surely. For each
complete h, select a finite J(h) subset E\K_h and a finite T(h)>=0 before
the fresh deleted configuration or update uniforms. The selection may use
h and the deterministic source. Conditioning an independent seed first is
also legitimate. The fixed-history identities then give

\[
 0\le\mathbb E_{\nu_w}\mathcal B_{K_h,J(h),T(h)}(w)
 \le\mathbb E_{\nu_w}R_{K_h}(w)\le V. \tag{HB24}
\]

Let J_n(h) consist of the retained edges in a fixed increasing sequence of
finite boxes exhausting E. For each fixed w, HB19 and monotone convergence
give the exact original-law identity

\[
 \mathbb E_{\nu_w}R_{K_h}(w)
 =\lim_{n\to\infty}
      \mathbb E_{\nu_w}\mathcal B_{K_h,J_n(h),n}(w). \tag{HB25}
\]

The uniform clipping error HB21 also averages unchanged. Neither result
requires a moment of |K_h|, and HB17's exponential factor has not been
averaged. The history law is unchanged at every approximation.

For a history-dependent 0<=z_h<=w selected before the fresh FK sample,
the same argument applies to S_H(z_h), retaining V=V_E(w) as the envelope
normalizer in HB20--HB21. The original history prior is still nu_w.
If z_h vanishes near K_h, full far masses of clusters touching updated
edges still occur in its HB9. This does not identify a near edge with
a near test position or set the far response to zero.

Finally the already paid arbitrary-source interface in VB19 gives

\[
 \delta(w):=3V^2-\mu_E X_w^4
 =3V\mathbb E_{\nu_w}L_{K_h}(w)+e(w),\qquad
 0\le e(w)\le18F_*^2V.
\]

Since R_K<=L_K, it follows that

\[
 \frac{\delta(w)}{V^2}
 \ge\frac3V\mathbb E_{\nu_w}
                     \mathcal B_{K_h,J(h),T(h)}(w). \tag{HB26}
\]

For the original w_N=g_N/A_N at every real N>=4, V=1. A positive lower
bound on the last original expectation uniform over all sufficiently large
real N would therefore give a positive fourth deficit, and the existing
uniform moment budget would pass it to scalar weak limits. Such a positive
lower bound has not been proved here. In particular HB25 permits an
auxiliary exhaustion separately for each fixed source; it supplies no rate
allowing its n to be identified with N or with a prescribed power of N.

The new integral is an exact positive representation of the actual response
in the exhaustion limit, with finite retained-edge approximants and paid
source clipping. The original macroscopic amplitude, fixed pure-power
normalizer, unique all-real-mesh field and all Schwartz mixed moments,
non-Gaussianity of that field, full OS/clustering and full finite-image
conformal covariance remain unpaid.

## 10. Source and formation boundary

The author formed HB5's infinite conditional identity, the semigroup,
Dirichlet mass-product formula, censoring proof, finite-block coalescence
bound, free-law remote-coordinate lemma, exhaustion and their integration
with the already proved VB interface. No other agent supplied these proofs.
matching_audit performed only a requested read-only navigation of potential
predecessors; that did not form this argument and is not a review of it.

Actual source reading for this work includes PT16 lines 106--304,
CT10 lines 250--430 and BH26 lines 420--460, each displayed completely.
These are partial predecessor reads, not new complete reviews. The author
formed and fully read VB44 and accepted its complete nonauthor review,
and is a GR42 coauthor with the separately recorded complete reads and
review acceptance. Exact identities and source scopes are recorded in the
separate formation and batch source ledger. No source review has been
recast as an independent review of HB1--HB26.

All new mathematical arguments and the finite cycle check are analytic.
No simulation, CAS or executable theorem checker is a mathematical premise.
After forming the argument, the author additionally read Peres--Winkler's
arXiv:1112.0603v1 Theorem 1.1 and complete Section 2. That primary source
explicitly supplies the classical increasing-density censoring predecessor
credited in Section 4; the proof here remains self-contained. No full-paper
read, new censoring theorem, external mixing rate or global novelty claim is
inferred from that source check or the directed repository navigation.
Only this unit's files are written.
