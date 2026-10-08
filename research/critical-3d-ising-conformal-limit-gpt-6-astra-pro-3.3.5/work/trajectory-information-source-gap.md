# Full-trajectory hard-record information does not force source information

2026-10-08 UTC. Ising 3.3.5. Author: concurrency_audit. New author manuscript; complete nonauthor review is pending. The fixed source snapshot for the existing unit results is `48a729d15f7fff5f7a7746963349c7dfac334e9e`, whose owned tree is `217541ed94453d6ec7f0a4130c2099e4ea4ae653`.

The original native experiment has a positive microscopic information budget on the entire Gaussian trajectory: its integral is exactly twice the conditional entropy of the hard spins. That integral is different from the source-direction covariance integral in [NPG](native-process-globalization.md). An exact finite original-native benchmark has one bit of microscopic information while its normalized source covariance integral is \(1/n\). This excludes a universal inference from the first budget to a positive dimension-independent lower bound for the second. It is not a counterexample to a future lower bound for the prescribed critical nearest-neighbor model, nor a construction of that model's Binder-zero branch.

All logarithms and entropies below use natural units. The geometry is sampled before, and independently of, the fresh target spins and noises. No geometry is retuned after observing a spin or output.

## 1. The actual full-trajectory entropy budget

At one fixed original scale \(R\), retain NPG's source and rates

\[
 X_R=\sum_iw_i\sigma_i,\qquad V_R=EX_R^2,\qquad
 F_R=X_R/\sqrt{V_R},\qquad q_i=w_i/\lambda_R>0.
 \tag{TI1}
\]

Let \(U\) be the original complete marked odd-native geometry, with nonempty set \(S=S(U)\). Repeated source endpoints retain their physical root. Draw the fresh original spin and independent Brownian noises, jointly independently of \(U\), and observe

\[
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):i\in\mathbb Z^3,\ 0\le s\le t),\qquad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
 \tag{TI2}
\]

Write

\[
 m_i(t)=E[\sigma_i\mid\mathcal G_t],\quad
 m_i^+(t)=E[\sigma_i\mid\mathcal K_t],\quad
 d_i(t)=m_i^+(t)-m_i(t),\qquad
 \mathcal T_R(t)=E\sum_iq_i d_i(t)^2.
 \tag{TI3}
\]

The native metadata is independent of the spin/noise experiment, so conditioning on \(U\) alone leaves \(m_i\) unchanged. In a finite model, and in the original fixed-\(R\) model by the passage below,

\[
 I(\sigma_S;Y_{[0,T]}\mid U)
       =\frac12\int_0^T\mathcal T_R(t)\,dt.
 \tag{TI4}
\]

The notation for a random hard set is conditional on its known metadata \(U\). Since \(U\) is independent of the observations, this conditional mutual information also equals \(I((U,\sigma_S);Y_{[0,T]})\), defined relative to the product of the original hard-record marginal and the observation marginal. It is not the information of \(U\) itself: \(I(U;Y_{[0,T]})=0\). For a finite spin graph, replace the lattice index in TI2 by its finite vertex set.

Every coordinate with \(q_i>0\) is eventually recovered, since

\[
 \frac{Y_i(t)}{\sqrt{q_i}t}
       =\sigma_i+\frac{B_i(t)}{\sqrt{q_i}t}
       \longrightarrow\sigma_i\quad\hbox{almost surely}.
\]

This holds simultaneously on the countable lattice. Thus

\[
 \boxed{\quad
 \int_0^\infty\mathcal T_R(t)\,dt
       =2H(\sigma_S\mid U)\ \ge\ 2\log2.
 \quad}
 \tag{TI5}
\]

The equality is allowed to have value \(+\infty\). The lower bound uses only that the actual native set is nonempty and the fresh zero-field law makes each spin unbiased. Conditional on any native record, retaining one of its sites already has entropy \(\log2\). No expected-size bound for \(S\) is needed.

### Direct finite proof of TI4

First fix a finite spin graph, a finite observer and a deterministic geometry. Let \(H=\sigma_S\), and let \(p_h(t)=P(H=h\mid\mathcal G_t)\) for its positive-probability patterns. Bayes' rule for the Gaussian channel gives the finite posterior equation

\[
 dp_h=p_h\sum_i\sqrt{q_i}
        \bigl(E[\sigma_i\mid\mathcal G_t,H=h]-m_i\bigr)\,dW_i,
\]

where \(W_i\) are the innovations in the smaller filtration. Apply Itô's formula to \(-\sum_h p_h\log p_h\). Its expected drift is

\[
 -\frac12E\sum_{h,i}p_hq_i
       \bigl(E[\sigma_i\mid\mathcal G_t,H=h]-m_i\bigr)^2
       =-\frac12\mathcal T_R(t).
 \tag{TI6}
\]

For finite \(T\), localization of the strictly positive finite Gaussian-mixture probabilities, or first replacing \(\log p\) by its regularization, justifies the entropy calculation. The drift is bounded by \(2\sum_iq_i\). Integrating and subtracting conditional entropy from the initial entropy proves TI4. This is a direct proof for this experiment, rather than an invocation of an unrestricted information identity for unspecified priors.

### Fixed-\(R\) completion

For the original complete model first truncate the hard set to \(S\cap K_m\), retain all metadata \(U\), and use a finite observer \(I_n\). The finite hard pattern has at most \(2^{|K_m|}\) values. Its posterior probabilities and each bounded spin conditional mean converge under increasing observation sigma-fields. Conditional entropies therefore converge for this fixed pattern space. The full sum is paid by \(d_i^2\le4\) and \(\sum_iq_i<\infty\) at fixed \(R\). These facts pass the integrated identity on each finite time interval.

Now increase the hard cutoff. Each coordinate's mean-square difference is a conditional-projection energy and increases to \(Ed_i^2\); this monotonicity concerns increasing hard sigma-fields with the Gaussian record fixed. Conditional mutual information also increases to the information of the complete hard record. Monotone convergence passes both sides. Increasing \(T\) and using coordinate recovery gives TI5; equivalently one can recover each finite hard cutoff first and then increase it. No uniform-in-\(R\) current localization, finite mean of \(|S|\), full-record total variation, or observation at a separately constructed \(t=\infty\) is presumed. The original fixed-\(R\) native law and free-state construction are the already adopted NPG inputs.

## 2. The source-direction quantity is different

For any fixed bounded scalar spin target \(F=F(\sigma)\), with no dependence on the independently sampled metadata \(U\), write

\[
 Z_F(t)=E[F\mid\mathcal K_t]-E[F\mid\mathcal G_t],\qquad
 J_F(t)=EZ_F(t)^2,
\]
\[
 a_i^F=\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t),\qquad
 c_i^F=\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t),\qquad
 \mathcal B_F(t)=E\sum_iq_i(a_i^F-c_i^F)^2.
 \tag{TI7}
\]

NPG21 controls the integral of \(\mathcal B_F\), for its stated Gaussian-envelope target class, not the integral of \(\mathcal T_R\). Even for \(F=F_R\), these integrands contain different derivatives and different normalizations.

Here is an exact way to audit a possible source-information argument. Tilt only the fresh spin law by

\[
 \frac{d\mu_s}{d\mu}=\frac{e^{sF}}{E e^{sF}},
 \tag{TI8}
\]

keeping the originally sampled independent geometry law and the Gaussian channel fixed. At each fixed \(R\), the bounded source target makes differentiation legitimate. The score of an observed sigma-field \(\mathcal A\) at \(s=0\) is \(E[F\mid\mathcal A]-EF\). Hence the difference of the Fisher informations in the enlarged and smaller observations is exactly

\[
 \mathsf{FI}_{\mathcal K_t}(0)-\mathsf{FI}_{\mathcal G_t}(0)
       =J_F(t).
 \tag{TI9}
\]

Both filtrations recover \(F\) on the whole trajectory. Their limiting Fisher informations are both \(\operatorname{Var}F\); their difference is zero. At time zero their difference is \(J_F(0)\). Changing the geometry law with \(s\) would add a geometry score and define another experiment; it cannot be inserted into TI9 or NPG for free.

Apply the filtering martingale isometry in each filtration separately. At fixed \(R\), all quantities are first handled on finite time intervals and finite records. Bounded targets, summable rates and the already adopted fixed-scale passages complete them. Recovery at large time gives

\[
 \int_0^\infty E\sum_iq_i(c_i^F)^2\,dt
       =\operatorname{Var}F,\qquad
 \int_0^\infty E\sum_iq_i(a_i^F)^2\,dt
       =\operatorname{Var}F-J_F(0).
 \tag{TI10}
\]

In particular the difference of those squared norms integrates to \(J_F(0)\). It is not the square of their difference in TI7. The cross term cannot be discarded with the sign needed for a positive lower bound.

More explicitly, the same two-filtration calculation used in FNC gives

\[
 dZ_F=\sum_i\sqrt{q_i}(a_i^F-c_i^F)d\widetilde B_i
               -\beta_Fdt,\qquad
 \beta_F=\sum_iq_ic_i^F d_i,
\]
\[
 J_F'(t)=\mathcal B_F(t)-2E[Z_F\beta_F].
 \tag{TI11}
\]

The smaller-filtration innovations acquire drift in the larger filtration; omitting it would give a false nondecreasing \(J_F\). TI10 implies \(\int\mathcal B_F\le4\operatorname{Var}F\). It also makes the cross integral well defined: the covariance tower gives \(E[Z_Fd_i\mid U,\mathcal G_t]=c_i^F-E[a_i^F\mid U,\mathcal G_t]\), and Cauchy--Schwarz in the weighted time-coordinate space bounds its absolute integral by finite covariance-square integrals. Letting \(T\to\infty\) in TI11 consequently yields

\[
 \int_0^\infty\mathcal B_F(t)\,dt
       =2\int_0^\infty E[Z_F(t)\beta_F(t)]\,dt-J_F(0).
 \tag{TI12}
\]

For the positive normalized source, the existing conditional FKG argument gives \(0\le E[Z_F\beta_F]\le J_F\). Neither that inequality nor TI12 supplies a constant positive boundary term. The native initial estimate only gives an upper bound \(J_{F_R}(0)\le2\delta_R-\delta_R^2\).

For comparison, the reverse triangle inequality applied to TI10 gives the valid universal lower bound

\[
 \int_0^\infty\mathcal B_F(t)\,dt
 \ge\bigl(\sqrt{\operatorname{Var}F}
          -\sqrt{\operatorname{Var}F-J_F(0)}\bigr)^2.
 \tag{TI13}
\]

It is allowed to vanish when the initial source gain does. It does not turn TI5's microscopic entropy into source information.

## 3. An exact original-native finite benchmark

Take the finite graph of \(n\ge1\) isolated vertices with the zero-field product Ising law. This belongs to the finite nonnegative pair-ferromagnetic class, with all couplings zero. Use the strictly positive uniform source \(b_i=1\). Then

\[
 X=\sum_{i=1}^n\sigma_i,\quad V=n,\quad
 E[X\sigma_i]=\lambda=1,\quad q_i=b_i/\lambda=1,
 \quad F=X/\sqrt n,\quad\delta=1/n.
 \tag{TI14}
\]

These are the actual source-calibrated quantities. The source covariance is \(G(i,j)=\mathbf1_{i=j}\). The original ordered source-pair law therefore chooses \(a=b=I\) uniformly among the \(n\) sites. The unique current is empty, and the physical-root convention gives the original odd native set \(S=\{I\}\). An independent vacuum does not enlarge it. Thus this is the actual native law of this finite model, not an externally substituted singleton mask. The complete geometry \(U=I\) is independent of the fresh product spins and noises.

Observe \(dY_i=\sigma_i dt+dB_i\). Write \(m_i(t)=\tanh Y_i(t)\) and \(v_i(t)=1-m_i(t)^2\). Conditional on the Gaussian record the spins remain independent. If the native root is \(I\), hard revelation changes only its coordinate, so

\[
 Z_F=(\sigma_I-m_I)/\sqrt n,\qquad
 c_i^F=v_i/\sqrt n,\qquad
 a_i^F=\begin{cases}0,&i=I,\\v_i/\sqrt n,&i\ne I.\end{cases}
 \tag{TI15}
\]

Let \(v(t)=1-m(t)^2\) for one Rademacher coordinate in its scalar channel. Averaging over the unchanged original root and output laws gives

\[
 J_F(t)=\frac{Ev(t)}n,\qquad
 \mathcal B_F(t)=\frac{E[v(t)^2]}n,\qquad
 \mathcal T(t)=Ev(t),\qquad
 |Z_F(t)|^2\le4/n\quad\hbox{on every path}.
 \tag{TI16}
\]

In the scalar innovations representation \(dm=v\,dW\), Itô gives

\[
 \frac d{dt}Ev(t)=-E[v(t)^2],\qquad
 Ev(0)=1,\qquad Ev(t)\longrightarrow0.
 \tag{TI17}
\]

The endpoint limit follows from scalar spin recovery and bounded convergence. Consequently

\[
 \boxed{\quad
 \int_0^\infty\mathcal B_F(t)\,dt=\frac1n,
 \qquad E\sup_{t\ge0}|Z_F(t)|^2\le\frac4n.
 \quad}
 \tag{TI18}
\]

On the other hand, the hard spin has conditional entropy \(\log2\) given \(U\), independently of \(n\). Equations TI4--TI5 give

\[
 I(\sigma_I;Y_{[0,\infty)}\mid I)=\log2,
 \qquad\int_0^\infty\mathcal T(t)\,dt=2\log2,
 \qquad\int_0^\infty J_F(t)\,dt=\frac{2\log2}{n}.
 \tag{TI19}
\]

There is also a direct scalar check of the logarithmic constant. The binary entropy \(h(m)=-\frac{1+m}{2}\log\frac{1+m}{2}-\frac{1-m}{2}\log\frac{1-m}{2}\) has \(h''(m)=-(1-m^2)^{-1}\). Its scalar filtering generator is therefore \(-v/2\). Integrating from \(h(0)=\log2\) to the recovered spin's zero entropy gives \(\int Ev(t)dt=2\log2\).

The positive microscopic budget can thus coexist with vanishing source gain on the entire trajectory and a vanishing source covariance integral. TI18 is an exact counterexample to any lower bound for the NPG source quantity based only on a fixed positive TI5 entropy and the general finite source-calibrated ferromagnetic setup.

This benchmark does not satisfy all of the original critical density packet. In fact its augmented mass is \(q(C)=1\), while its source-weighted spectral measure is concentrated at one and its spectral exponential-mixture law is \({\rm Exp}(1)\). Their \(W_1\) distance does not tend to zero. The example is not a same-SQ critical cubic counterexample and is not presented as one. Its purpose is to identify the unproved inference between two kinds of information, without imposing a false conclusion on the original model.

## 4. What a successful lower-bound route would still need

TI5 is a real positive statement in the original native experiment. To turn it into a contradiction with NPG, one would need an additional estimate that transfers microscopic hard-record information to a source-aligned macroscopic target or to the exact covariance discrepancy in TI7. Nonempty native geometry, eventual decoding of its spins, and the source-tilt Fisher chain do not provide such an estimate.

The following substitutions would be circular or change the problem: assuming a positive \(J_{F_R}(0)\) when its lower bound is the unresolved native witness; discarding the TI11 drift; replacing the trace \(\mathcal T_R\) by the source-direction \(\mathcal B_{F_R}\); recomputing the native geometry under the source tilt; or using a free-deletion output as the law of hard conditioning. The complete original critical problem remains open. In particular the present benchmark does not exclude a positive lower bound that uses further critical nearest-neighbor geometry, source alignment or another genuinely proved model-specific mechanism.

## 5. Sources and finite verification boundary

The author freshly read the complete [NPG](native-process-globalization.md) at the fixed own-tree identity above. Its two-filtration and large-time recovery inputs are used with the unchanged original experiment. The relevant [FNC](fixed-dose-native-collapse.md) filtering and covariance-tower formulas had been read in full through FNC29 during the batch-17 bounded source audit and are rederived here in TI7--TI12. This is not a new audit of every FNC/NPG ancestor, nor a new certification of the critical native-current construction. The entropy identity is proved directly in TI6 and by the displayed cutoff passage; no new primary-paper theorem is invoked without a proof.

The finite checker [trajectory-information-source-gap.py](../check/trajectory-information-source-gap.py) enumerates exact product-spin probabilities and hard-root posteriors at rational mixed-sign posterior means. It checks the original uniform-source covariance, variance, fourth defect, diagonal endpoint law, TI15--TI16, and the pointwise two-filtration drift identity. Its scalar generator checks use rational \(h''(m)=-(1-m^2)^{-1}\) and the polynomial \(v(m)\). The infinite-time values in TI18--TI19 follow from the analytic endpoint argument, not from a numerical Gaussian integral or from the enumeration. No finite fixture establishes the original three-dimensional critical theorem.

The saved checker was actually run exactly once, with exit code zero, using the following command from this unit directory:

    uv run --offline --no-project --no-cache python check/trajectory-information-source-gap.py > check/trajectory-information-source-gap.json

Its [exact JSON result](../check/trajectory-information-source-gap.json) records PASS for 1,410 rational equality checks: four original models with \(n=1,2,4,6\), twelve posterior-mean fixtures, and every hard root and pin sign in those fixtures. No floating-point operation, Gaussian quadrature or numerical infinite-time integration was used. The script is 7,235 bytes, SHA256 `f0f2dae83ef3d1b87b6bb1cf1cd108803b240f8b5a6d960e329ac7622ae1f642`; the executed output is 6,007 bytes, SHA256 `b2e7a2ed17aa3241c27392c8a7182806b3cf6200c864f38358db19b358dde639`.

This author task added only this manuscript and those two finite-calibration artifacts. Existing unit manuscripts, peer files and remote refs were not modified.
