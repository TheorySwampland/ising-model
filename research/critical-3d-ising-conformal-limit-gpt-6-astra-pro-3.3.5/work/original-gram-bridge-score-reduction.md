# BSR76: original Gram bridge reduction with the existing initial HS fee

**Unit:** Ising 3.3.5. **Natural batch candidate:** 76.
**Mathematical coauthors:** `/root/resume_cdf_reception` and `/root`.
Both are authors, with **0 independent votes**. This draft awaits actual
coauthor reading and a new complete nonauthor review. The original critical
three-dimensional non-Gaussian conformal scaling limit remains **OPEN**.

We retain CPD69/PVU70's original observation, source, rates and once-Gram law.
The new finite statements are an exact endpoint/bridge representation and a
two-time score-to-covariance-difference estimate under the original averaged
weight, including its Volterra index-fee consequence. The initial mass/HS fee
is already proved by DC5–7 and retained in PT2–5; it is reused, with its HM
derivative calculation reconstructed below, and carries no new low-order
priority here. The positive-time averaged HS estimate needed to close the
unweighted Volterra sum is stated only as a sufficient condition.

## 1. Original experiment and two different spectral quantities

Take a finite loopless ferromagnetic Ising graph, finite nonnegative couplings,
zero external field and free boundary. Keep the entire original source
X=Σw_iσ_i, w≥0, the original rates q≥0, G_ij=E_0σ_iσ_j and F=Gw, with qF≤w.
Let I={i:q_i>0}; all observation coordinates in I are retained, including
source-free components. Write s_i=√q_i σ_i and

\[
 O_v=v s+B_v^{\rm raw},\qquad
 \mu(z)=E_zs,\qquad
 \mathsf C(z)=\operatorname{Cov}_z(s),\qquad z\in\mathbb R^I.
 \tag{BS1}
\]

The same raw Brownian motion and same spin sample define the whole path.
Its innovation is not identified with Braw. For a physical component C,
extend deleted-model means and covariances by zero on C, and put

\[
 d_C=\mu-\mu_C,\qquad
 \Delta_C=\nabla d_C=\mathsf C-\mathsf C_C,\qquad
 B_C^0=\Delta_C(0),\quad M_C=\sum_{i\in C}q_i.
 \tag{BS2}
\]

Define two spectral norms, keeping their roles separate:

\[
 \widehat\rho=\|A_I\|_{\rm op},\quad
 A_I=\sqrt{D_q}G\sqrt{D_q}\big|_{I\times I},\qquad
 \rho_* =\|A_{I_*}\|_{\rm op}\le1,
 \quad I_* =\{i:q_i>0,F_i>0\}.
 \tag{BS3}
\]

The last inequality follows from the original adaptation and the weighted
Schur test with f_i=√q_i F_i: A_{I_*}f≤f. It does not bound the complete
observed norm when independent source-free blocks have large rates.
We first state the complete-coordinate bridge bound with hatρ. An exact
source-component factorization then proves the required score bound with ρ_*,
without bounding hatρ or changing any observed coordinate. The initial
source-network fee also uses ρ_*.

Use CPD's original complete source-plus-vacuum integer-current law Q_k.
All positive even counts and coincident physical marks are retained. For active
k, f_k>0, set

\[
 P_{kij}=2f_kE_{Q_k}(B_C^0)_{ij},\quad T_0=\|P\|_{HS}^2,
 \quad g(C,D)=\langle B_C^0,B_D^0\rangle_{HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
 \tag{BS4}
\]

On support C,D both contain k, g≥q_k²>0 and M_C+M_D≥2q_k>0.
This is the original probability law with one Gram factor, all ordered roots
and all ordered matrix indices. If no active root exists, the raw source
tensor is zero; no normalized Pi0 or T0 inverse is formed.
Independent source-free blocks have zero d_C, Δ_C and B_C^0 rows for every
supported source component. They remain present in the actual observation.

Fix one deterministic p>1 throughout, put a=4p−1, and retain CPD's damping:

\[
 R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z),\quad
 b_C(z)=(a|d_C(z)|^2-M_C)_+,\quad
 D_C(t)=\int_0^t b_C(O_v)\,dv,
\]
\[
 K_{CD}(t)=R_C(O_t)^2R_D(O_t)^2,\quad
 A_{CD}(t)=D_C(t)+D_D(t),\quad Z_{CD}(t)=K_{CD}(t)e^{-A_{CD}(t)}.
 \tag{BS5}
\]

Here ζ_U(z)=Z_U(h_z)/Z_U(0), h_{z,i}=√q_i z_i restricted to U.
The normalized spin partition uses the factor 2^{−|U|}. A_CD is a scalar
time integral, distinct from the covariance matrices in BS3.
PVU gives, on this one common path,

\[
 g_n(t)=E_{\Pi_0}\left[K_{CD}(t)e^{-A_{CD}(t)}
                         \frac{A_{CD}(t)^n}{n!}\right],\quad
 \Theta_n(t)=E g_n(t),\quad
 \overline U(t)=E_{\Pi_0}E K_{CD}(t)=\sum_{n\ge0}\Theta_n(t).
 \tag{BS6}
\]

All integrands and coefficients here are nonnegative. CPD gives Θ_0(t)≤1.
Neither a changed p nor a changed source is used to vary this coefficient sequence.

## 2. Exact endpoint current weights and a Gaussian bridge

The old NL/RP all-real-field covariance identity is

\[
 r_k(z):=\operatorname{Cov}_z(X,s_k)
       =f_k E_{Q_k}R_C(z)^2>0\quad(k\in I_*).
 \tag{BS7}
\]

Strict positivity follows from the positive finite ratios and normalized Q_k.
One may therefore use the explicit finite endpoint weights

\[
 Q_{k,z}(C)=\frac{f_kQ_k(C)R_C(z)^2}{r_k(z)}.
 \tag{BS8}
\]

They sum to one. They are an algebraic normalization of the fixed original
current sums at z; they are not resampled currents or a replacement actual
spin/output experiment. Expanding BS4 gives the exact pathwise identity

\[
 g_n(t)=\frac4{T_0}\sum_k r_k(O_t)^2
 E_{Q_{k,O_t}\otimes Q_{k,O_t}}
 \left[g(C,D)e^{-A_{CD}(t)}\frac{A_{CD}(t)^n}{n!}\right].
 \tag{BS9}
\]

The inner damping still uses the entire existing path. No independence of C,D
after Gram weighting is asserted; the product in BS9 is explicitly before g.

For t>0, condition on O_t=z and on any physical spin configuration s.
Conditioning B_t^{raw}=z−ts and the Gaussian bridge decomposition give

\[
 O_v=vs+\frac vt(z-ts)+\beta_v=\frac vt z+\beta_v,
 \quad 0\le v\le t,\qquad
 E\beta_v\beta_u^{\mathsf T}
   =(\min(u,v)-uv/t)\mathrm{Id}_I.
 \tag{BS10}
\]

The centered bridge β is independent of the endpoint and of the posterior
spin sample after conditioning. This follows because Brownian bridge noise
is independent of B_t^{raw} and of the original spin. In particular mixing
over the posterior spins does not alter BS10. It uses the raw observation
representation, not a new drift claimed to be an Ising posterior.

For fixed C,D,z, let A_CD[t,z,β] be the damping in BS5 along the path BS10, and set

\[
 J_n^{CD}(t,z)=E_\beta\left[e^{-A_{CD}[t,z,\beta]}
                 \frac{A_{CD}[t,z,\beta]^n}{n!}\right].
 \tag{BS11}
\]

Then J_n≥0, Σ_n J_n=1 and Σ_n nJ_n=E_β A_CD. These are scalar positive-series
identities; they introduce no new physical Poisson observation.
The endpoint density of the actual original output is

\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(z),
 \quad q_\Sigma=\sum_{i\in I}q_i,
 \quad\varphi_t=N(0,t\mathrm{Id}_I)\text{ density}.
 \tag{BS12}
\]

Combining BS9–12 yields the exact annealed coefficient representation

\[
 \Theta_n(t)=\frac4{T_0}\sum_k\int p_t(z)r_k(z)^2
 \sum_{C,D}Q_{k,z}(C)Q_{k,z}(D)g(C,D)J_n^{CD}(t,z)\,dz.
 \tag{BS13}
\]

In particular the common endpoint and entire bridge are retained. An annealed
coefficient is not identified with the random g_n.

There is a useful cancellation exposing the exact original current weight.
Let W_{xk}(C) be the original two-current connected weight with both physical
marks, and write W_k(C)=Σ_xw_xW_{xk}(C), α_C=Z_{V\C}(0)/Z_V(0).
Then Q_k(C)=α_C² W_k(C)/F_k and

\[
 \frac4{T_0}f_k^2Q_k(C)Q_k(D)g(C,D)p_t(z)R_C(z)^2R_D(z)^2
 =\mathcal W_t(k,C,D;z),
\]
\[
 \boxed{\mathcal W_t
 =\frac{4q_k}{T_0}\varphi_t(z)e^{-tq_\Sigma/2}
 W_k(C)W_k(D)g(C,D)
 \frac{Z_{V\setminus C}(h_z)^2 Z_{V\setminus D}(h_z)^2}
      {Z_V(0)Z_V(h_z)^3}.}
 \tag{BS14}
\]

Both F_k factors and both α² factors cancel exactly. No current rarity factor
W_k, Gram factor, exterior partition or inverse third power has been dropped.
Thus Θ_n=Σ_{k,C,D}∫mathcal W_t J_n, and total mass Σ∫mathcal W_t=Ubar(t).
The displayed q-sum occurs in the exact original density, not as an upper-bound
fee. All formulas are finite-model identities, with no normalization of raw zero channels.

## 3. A two-time Poincaré estimate under the exact terminal pair weight

Adopt the original complete spectral cap hatρ from BS3. For arbitrary real fields,
Ding–Song–Sun, Corollary 1.3, gives covariance domination by zero-field free
correlations; association gives nonnegativity. Apply this also to the induced
complement and then zero-field domain comparison. Testing the resulting
entrywise bounds on absolute vectors, and using covariance PSD, proves

\[
 0\preceq\mathsf C(z),\mathsf C_C(z),\mathsf C_D(z)
        \preceq\widehat\rho\mathrm{Id}_I.
 \tag{BS15}
\]

This is the old complete-cap input used in AC/WDM15. It is not a Loewner order
between full and deleted covariances. The cited primary theorem is
[Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3),
Corollary 1.3; we do not re-prove its main correlation theorem here.

Fix a supported C,D and 0<t<1/(4hatρ). An active model has hatρ>0.
Put ell_CD(t)=E K_CD(t)>0 and normalize only this proof measure:

\[
 \nu_{CD,t}(dz)=\frac{p_t(z)R_C(z)^2R_D(z)^2}{\ell_{CD}(t)}\,dz.
 \tag{BS16}
\]

Its log potential has exact Hessian

\[
 \nabla^2[-\log\nu_{CD,t}]
  =t^{-1}\mathrm{Id}+3\mathsf C-2\mathsf C_C-2\mathsf C_D
  \succeq(t^{-1}-4\widehat\rho)\mathrm{Id}.
 \tag{BS17}
\]

This is the existing endpoint curvature calculation. Its Poincaré constant is
at most t/(1−4hatρ t). To make the finite functional input explicit, use the
reversible proof generator Δ−∇V·∇ with V=−logν and curvature λ>0.
The derivative flow contracts by e^{−λu}, so
|∇P_u f|²≤e^{−2λu}P_u|∇f|². Invariance and integration by parts give
Var_ν f=2∫_0^∞ E_ν|∇P_u f|²du≤λ^{−1}E_ν|∇f|².
Here V is quadratic plus finite-spin log partitions, with bounded additional
gradient and Hessian. The diffusion is nonexplosive, has Gaussian tails and
converges under positive curvature; cutoffs justify the displayed identities.
This proof diffusion never replaces the actual output or its innovation.

The normalized full-path measure with density K_CD(t)/ell_CD(t) relative to
the actual output still has, conditional on its endpoint z, the same independent
bridge BS10: its reweighting depends only on z. At time v its marginal is thus
the law of (v/t)Z+β_v with Z∼ν_CD,t and independent β_v.
For a smooth scalar f, conditional variance followed by Gaussian Poincaré gives

\[
 E_Z\operatorname{Var}_\beta f((v/t)Z+\beta_v)
 \le v(1-v/t) E|\nabla f(O_v)|^2.
 \tag{BS18}
\]

For the remaining variance apply the endpoint Poincaré inequality to
g(z)=E_β f((v/t)z+β_v). Its derivative is (v/t)E_β∇f, and Jensen gives

\[
 \operatorname{Var}_Z g(Z)
 \le\frac{v^2}{t(1-4\widehat\rho t)}E|\nabla f(O_v)|^2.
 \tag{BS19}
\]

Combining the two proves, for this same normalized terminal-weighted path,

\[
 \operatorname{Var}f(O_v)\le c_{\widehat\rho}(v,t)
                       E|\nabla f(O_v)|^2,
 \quad c_{\widehat\rho}(v,t)
 =v(1-v/t)+\frac{v^2}{t(1-4\widehat\rho t)}
 =v+\frac{4\widehat\rho v^2}{1-4\widehat\rho t}.
 \tag{BS20}
\]

At v=0 both sides vanish; at v=t the bridge is deterministic and BS20 is the
endpoint bound. These cases require no division by v or nondegenerate bridge.
The density ν is even by global spin flip; β is centered and symmetric.
Thus O_v has a symmetric law and every coordinate of the odd bounded d_C has
mean zero. Apply BS20 coordinatewise and sum to get the unnormalized statement

\[
 \boxed{E[K_{CD}(t)(|d_C(O_v)|^2+|d_D(O_v)|^2)]
 \le c_{\widehat\rho}(v,t)
 E[K_{CD}(t)(\|\Delta_C(O_v)\|_{HS}^2+
                         \|\Delta_D(O_v)\|_{HS}^2)].}
 \tag{BS21}
\]

The multiplier remains the genuine future K_CD(t), not K_CD(v).
No Dobrushin weighted-rate hypothesis, model-wide record supremum, or replacement
of the tilted drift by a ferromagnetic posterior was used.

### 3.1. Exact source-component cancellation and the adapted time window

Let V_k be the connected component of k in the graph of strictly positive
couplings. For every active root k, F is strictly positive throughout V_k:
F_k>0 requires a positive source in that component, and the zero-field
correlation between any two vertices joined by a positive-coupling path is
positive. Every other connected component has zero correlation with V_k.
Thus I_k=I∩V_k is contained in I_*, and

\[
 \rho_k=\|\sqrt{D_q}G\sqrt{D_q}|_{I_k\times I_k}\|_{op}
 \le\rho_*\le1. \tag{BS21a}
\]

The root connected component of the full original two-current sample cannot
cross a zero-coupling edge, so Q_k is supported on C⊂V_k, and likewise D⊂V_k.
Complete integer currents elsewhere remain included in Q_k; no alternative
root law or Bernoulli support law is introduced. Partition factorization gives
ζ_V=∏_L ζ_L and ζ_{V\C}=ζ_{V_k\C}∏_{L≠V_k}ζ_L. Consequently R_C, R_D,
K_CD and their damping depend only on the original output coordinates I_k.
The vectors d_C,d_D and matrices Δ_C,Δ_D are zero outside the I_k block, and
inside it they equal exactly the quantities computed in V_k.

The original spin and Brownian laws factor over these positive-coupling
components, so the actual endpoint and its pair reweighting factor as

\[
 p_t(z)=p_{t,k}(z_k)\prod_{L\ne V_k}p_{t,L}(z_L),\qquad
 \nu_{CD,t}(dz)=\nu^{(k)}_{CD,t}(dz_k)
                       \prod_{L\ne V_k}p_{t,L}(z_L)\,dz_L.
 \tag{BS21b}
\]

Every outside factor integrates to one. The same is true of its independent
bridge coordinates. This is an identity within the original full observation,
not a deletion of that observation. For functions of I_k the proof of
BS15–21 can now be applied directly on that endpoint marginal with ρ_k.
Its curvature is at least t^{−1}−4ρ_k, even if the complete ν in BS16 fails
to be strongly convex because of a source-free high-rate component.
Hence, uniformly for all supported k,C,D and 0≤v≤t<1/(4ρ_*),

\[
 E[K_{CD}(t)(|d_C(O_v)|^2+|d_D(O_v)|^2)]
 \le c_{\rho_*}(v,t)
 E[K_{CD}(t)(\|\Delta_C(O_v)\|_{HS}^2+
                         \|\Delta_D(O_v)\|_{HS}^2)].
 \tag{BS21c}
\]

Indeed c_ρ is increasing in ρ on its positive-curvature domain. There is no
need to assume t<1/(4hatρ) in BS21c: the argument is a fresh application on
the exact relevant marginal. In an active model ρ_*>0, since q_k>0 and
G_kk=1; the zero-active case was handled before normalization in BS4.

## 4. Original averaged Volterra index fee and a conditional closing criterion

Define the unnormalized original average

\[
 \mathcal H(t,v)=E_{\Pi_0}E[K_{CD}(t)
       (\|\Delta_C(O_v)\|_{HS}^2+\|\Delta_D(O_v)\|_{HS}^2)].
 \tag{BS22}
\]

Equivalently, it is Σ∫mathcal W_t times the bridge expectation of the displayed
two HS squares at (v/t)z+β_v. This is the exact rarity-sensitive weight BS14;
no bare-Q bound is transferred to Pi0 by dropping g or T0.
The positive exponential series gives the exact first index moment

\[
 \sum_{n\ge0}n\Theta_n(t)=E_{\Pi_0}E[K_{CD}(t)A_{CD}(t)].
 \tag{BS23}
\]

For 0<t<1/(4ρ_*), b_C≤a|d_C|², Tonelli and BS21c yield the finite bound

\[
 \boxed{\sum_{n\ge0}n\Theta_n(t)
 \le a\int_0^t c_{\rho_*}(v,t)\mathcal H(t,v)\,dv.}
 \tag{BS24}
\]

Consequently, for every integer N≥0,

\[
 0\le\sum_{n>N}\Theta_n(t)
 \le\frac{a}{N+1}\int_0^t
                  c_{\rho_*}(v,t)\mathcal H(t,v)\,dv.
 \tag{BS25}
\]

For N=0 the left side is precisely the original undamped-minus-regularized
annealed difference. No individual Θ_n is asserted to decay geometrically.

Here is a concrete sufficient condition, explicitly not an established estimate:
if for the intended original models and times one could prove

\[
 \mathcal H(t,v)\le C\overline U(t)\quad(0\le v\le t),
 \qquad a C I_{\rho_*}(t)<1,
 \quad I_{\rho_*}(t)=\frac{t^2}{2}
            +\frac{4\rho_* t^3}{3(1-4\rho_* t)},
 \tag{BS26}
\]

then Θ_0≤1 and BS25 imply

\[
 \overline U(t)\le\frac1{1-aCI_{\rho_*}(t)},\qquad
 \sum_{n>N}\Theta_n(t)
 \le\frac{aCI_{\rho_*}(t)}
          {(N+1)(1-aCI_{\rho_*}(t))}.
 \tag{BS27}
\]

The integral version a∫cH≤ηUbar with η<1 would already suffice; BS26 is a
stronger, directly checkable sufficient target. These conditions retain the
actual Pi0 average and may use rarity; they ask for no per-record bound.
They have not been proved for the original Gaussian profile or the general
finite adapted class. A spectral cap alone bounds the operator norm
of Δ_C, not the HS trace in BS22, so that step cannot be omitted.

### 4.1. A weaker diagonal condition for the total undamped mass alone

For comparison, use the already known original pair drift from PVU/WDM:
with m=M_C+M_D and Y=|d_C|²+|d_D|², its finite-variation rate divided by K is
−m+3Y−2|d_C−d_D|². This old drift is not a new contribution here.
Finite spin alphabets give bounded scores; partition ratios have at most
exponential linear growth in the Gaussian output on every finite time
interval. Thus differentiation of its expectation and the following finite
Pi0 average are justified. Dropping only the two displayed nonpositive terms
and applying BS21c at v=t gives

\[
 \overline U'(t)\le3\frac{t}{1-4\rho_*t}\mathcal H(t,t),
 \quad 0<t<1/(4\rho_*). \tag{BS27a}
\]

Consequently the still unproved **diagonal** relative estimate
H(u,u)≤C Ubar(u), throughout 0≤u≤t, would imply

\[
 \overline U(t)\le
 \exp\left\{3C\left[-\frac{t}{4\rho_*}
       -\frac{\log(1-4\rho_*t)}{16\rho_*^2}\right]\right\}.
 \tag{BS27b}
\]

This is Gronwall with Ubar(0)=1 and the explicit integral of
u/(1−4ρ_*u). It requires no aCI<1 and concerns the unchanged undamped total,
which is independent of the fixed damping parameter p. The diagonal condition
does not pay the off-diagonal two-time H(t,v) or the index fee BS24. Uniform
two-time relative control would pay both, while this weaker condition already
suffices for the total mass. Neither relative estimate is established here.

## 5. Rechecking the already paid DC/PT zero-time anchor

We recall the existing DC5 consequence, also contained in PT2–5, with the
original source-active norm:

\[
 \boxed{E_{\Pi_0}[M_C^2+\|B_C^0\|_{HS}^2]
 \le 2+4\rho_*+8\rho_*^2\le14.}
 \tag{BS28}
\]

The same bound holds for D. HM wrote the full positive derivative and its
source cost. DC4–5 subsequently retained M_C²+τ_C and further positive matrix
contractions together at this very cost; PT expressly preserves that priority.
The following calculation is a present hand reconstruction of this old fee,
not a new extraction theorem or a new initial moment result.
All weighted tensors in this section use I_*. On supported components the
other observed blocks have zero deletion rows, so their HS norms coincide
with the full-coordinate norms in BS22.

For one component abbreviate B=B_C^0, M=M_C, E=B² and
\(\mathscr D_{abcd}=-\kappa_{4,0}^V(s_a,s_b,s_c,s_d)
+\widetilde\kappa_{4,0}^{V\setminus C}(s_a,s_b,s_c,s_d)\ge0\).
The sign is the accepted finite fourth-Ursell coupling/deletion monotonicity,
including repeated pins (HM6; its finite premise also appears in AM59).
B is entrywise nonnegative, and hence E is entrywise nonnegative; neither B nor
Δ at a mixed field is assumed PSD. Put H=R_C² and L=M−|d_C|².
At zero, global spin flip and finite differentiation give

\[
 H_{ab}=-2B_{ab},\quad
 H_{abcd}=2\mathscr D_{abcd}
  +4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),\quad
 L_{ab}=-2E_{ab},
\]
\[
 L_{abcd}=2\sum_u(B_{ua}\mathscr D_{ubcd}
 +B_{ub}\mathscr D_{uacd}+B_{uc}\mathscr D_{uabd}
 +B_{ud}\mathscr D_{uabc}).
 \tag{BS29}
\]

In particular all six labelled 2+2 Leibniz allocations must be kept. For the
slots i,j,ell,ell, their full expansion is

\[
 \begin{aligned}
 \partial_i\partial_j\partial_\ell^2(HL)(0)
 ={}&M(2\mathscr D_{ij\ell\ell}+4B_{ij}B_{\ell\ell}
                       +8B_{i\ell}B_{j\ell})\\
 &+2\sum_u(B_{ui}\mathscr D_{uj\ell\ell}
           +B_{uj}\mathscr D_{ui\ell\ell}
           +2B_{u\ell}\mathscr D_{uij\ell})\\
 &+4(B_{ij}E_{\ell\ell}+B_{\ell\ell}E_{ij}
                 +2B_{i\ell}E_{j\ell}+2B_{j\ell}E_{i\ell}).
 \end{aligned}
 \tag{BS30}
\]

Every term is nonnegative. Retain both 4M B_ij B_ell,ell from the first line
and 4B_ij E_ell,ell from the last line, then sum ell. Since trB=M and
trB²=||B||HS², this gives

\[
 \partial_i\partial_j\Delta_z(HL)(0)
 \ge4(M^2+\|B\|_{HS}^2)B_{ij}.
 \tag{BS31}
\]

These are the two labelled collections already retained by DC4–5, even when physical indices
coincide. The factors do not acquire a new factorial on repeated physical pins.

For clarity, we also retain the actual old source fee used to contract BS31.
Let P be the original three-tensor in BS4, Q_{kmij}=−κ_4(s_k,s_m,s_i,s_j),
b_{kij}=Σ_m f_m Q_{mkij}, b2_{kij}=Σ_m(A_*f)_m Q_{mkij},
and S=A_*^{(1)}+A_*^{(2)}+A_*^{(3)} acting on the three tensor legs.
Original adaptation and source linearity give 0≤b2≤b≤P, and each leg has norm
at most ρ_*. Define Γ_kij=∂_i∂_jΔ_z( C(z)r(z))_k|_0 on I_*.
The exact repeated-spin sixth identity follows by four labelled derivatives of
∂_ell² logZ+(∂_ell logZ)²=q_ell:

\[
 \kappa_6(Y_1,Y_2,Y_3,Y_4,s_\ell,s_\ell)
 =-2\sum_{j=1}^4\operatorname{Cov}(Y_j,s_\ell)
       \kappa_4(Y_1,\ldots,\widehat Y_j,\ldots,Y_4,s_\ell).
 \tag{BS32}
\]

It allows repeated physical labels and one full source. The 0+4 and 4+0 parts
of Γ are exactly 2A_*^{(1)}(b+SP) and 2(Sb+b2), with respective norm costs
2ρ_*(1+3ρ_*) and 2(1+3ρ_*). Its 2+2 part is

\[
 \sum_{m,\ell}\{Q_{kmij}P_{m\ell\ell}
 +Q_{km\ell\ell}P_{mij}
 +2Q_{kmi\ell}P_{mj\ell}+2Q_{kmj\ell}P_{mi\ell}\}.
 \tag{BS33}
\]

Here P_mell,ell=2f_ell A_mell and Q_kmell,ell=2A_kell A_mell.
The first term of BS33 equals 2b2, the second equals 2(A_*²)^{(1)}P.
The chosen-matching old bound Q_kmiell≤2A_km A_iell makes the other terms
at most 4A_*^{(1)}A_*^{(2)}P and 4A_*^{(1)}A_*^{(3)}P, entrywise.
That matching bound follows directly from the original zero-field component
identity and 0≤B_C^0(i,j)≤A_ij, including raw zero channels.
Thus the four costs are 2, 2ρ_*², 4ρ_*², 4ρ_*². The total is

\[
 \|\Gamma\|_{HS}
 \le[2\rho_*(1+3\rho_*)+2(1+3\rho_*)+2+10\rho_*^2]\|P\|_{HS}
 =(4+8\rho_*+16\rho_*^2)\|P\|_{HS}.
 \tag{BS34}
\]

This reproduces HM9–12 with every source and tensor leg retained.
The old exact RP8/HM4 identity is f_kE_Q[HL]=(C(z)r(z))_k.
Define c*_kij=2f_kE_Q[(M_C²+||B_C^0||HS²)(B_C^0)_ij].
Applying BS31 to this identity gives Γ≥2c*≥0 entrywise.
Before Gram weighting the two Q components are independent; consequently

\[
 E_{\Pi_0}[M_C^2+\|B_C^0\|_{HS}^2]
 =\frac{\langle P,c_*\rangle}{T_0}
 \le\frac{\|\Gamma\|_{HS}}{2\|P\|_{HS}}
 \le2+4\rho_*+8\rho_*^2.
 \tag{BS35}
\]

This reproduces the old bound BS28 and, by symmetry, the D version. No mean square was replaced
by a variance, and no Gram factor was dropped. In particular

\[
 \boxed{\mathcal H(0,0)+E_{\Pi_0}(M_C^2+M_D^2)
 \le4+8\rho_*+16\rho_*^2\le28.}
 \tag{BS36}
\]

At zero K=1 and Δ_C=B_C^0, so BS36 is the actual initial value of BS22.
It is not a per-record or root-conditional bound. Fixed-model continuity of
H(t,v) as t,v tend to zero supplies no uniform time window over models.

## 6. Boundaries, sources and the remaining concrete target

All original rates, the physical root coincidences, ordered sums, full w and
once-Gram normalization survive the identities. Zero-rate coordinates may be
retained as independent pure noise; the functions have zero derivatives there,
so omitting them from I is only notation. t=0 uses BS36 and Θ_0(0)=1,
Θ_n(0)=0 for n≥1. For t>0 both intermediate endpoints v=0,t were treated above.

CPD/PVU supply the unchanged damping, its paid Θ_0 and the positive coefficient
identities. NL/RP supplies the old all-real-field covariance/current identity
and the exact full shared-density normalization. DSS supplies the finite
mixed-field correlation cap. AC/WDM retains priority for the endpoint pair
curvature and score Poincaré argument; none of WDM's extra weighted Dobrushin
condition or its consequent per-record HS/mass bound is imported here.
HM supplies the full positive four-derivative expansion and source fee;
DC4–7 already retains the joint mass/HS terms and more matrix contractions,
and PT2–5 states their broader simultaneous-moment continuation. BS28–36
rechecks and uses that existing initial fee; no new low-order priority is claimed.

The new bridge decomposition moves the future ratio problem into the exact
two-time original averaged quantity H(t,v), and BS24 pays the Volterra index
fee if that quantity is controlled. Exact component cancellation in BS21a–c
uses the adapted cap ρ_* while retaining all original observed blocks. BS14
makes every original current rarity factor visible. Both the uniform two-time
relative estimate BS26 and the weaker diagonal condition BS27b are **OPEN**;
BS36 is the existing paid anchor applied to this interface, not its proof.
No general Θ_n geometric bound, original
positive-time posterior-Hessian/nonlinear budget, infinite component law,
critical scaling limit or full conformal covariance is claimed.

All mathematics above was derived by hand. Administrative Python, if used,
is only via uv for text, JSON, paths, byte identities and timestamps.
No mathematical computation, simulation, enumeration, CAS, old checker,
AGENTS2 read, input modification, other-unit edit or remote write is used.
This remains an author draft until the actual reading, freeze and fresh
nonauthor review are recorded by their real actors; none is pre-signed.
