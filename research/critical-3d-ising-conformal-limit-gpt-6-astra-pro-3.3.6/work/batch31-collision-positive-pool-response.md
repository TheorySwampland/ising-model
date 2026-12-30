# Collision payment of a positive original Gaussian pool response

Ising 3.3.6, APR-v1. Authors/developers: /root/conformal_os_bridge and /root, with the parent supplying the actual-response direction and participating in its scope and development. This is a new author manuscript; upstream source reviews supply no independent APR vote. All prior frozen objects remain unchanged. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Result and the experiment it belongs to

The ordinary NS experiment, with its original ordered generating and target priors and selector \(j\equiv1\), has a strictly positive whole-pool Gaussian coefficient at every real critical scale \(R\ge1\). Repeated generating marks already pay it. With the original full Gaussian source and normalizers defined below, the exact contribution of the event \(\mathcal C=\{a=b\}\) is
\[
 J_{\mathrm{coll},R}
 =\frac1{\lambda_RV_R^2}\sum_{z\in\mathbb Z^3}
          w_R(z)^3\bigl[(G*w_R)(z)\bigr]^2,
 \qquad
 \mathcal J_R\ge J_{\mathrm{coll},R}>0.
 \tag{APR1}
\]
An elementary source comparison gives an explicit \(c_6R^{-6}\) lower bound. The already paid original critical infrared bound improves it to \(c_5R^{-5}\), with fixed positive constants. These are decaying finite-scale floors. They do not give a positive macroscopic limit.

The same collision produces a bounded test using only the actual Gaussian pool and record, with response at least a positive constant depending on the finite intensity \(\alpha\), times \(\alpha R^{-5}\). Finally, the floor makes QPF's existing absolute first-cutoff error into a relative error: for any specified accuracy, thresholds of order \(\log R\) retain that fraction of the entire original response. The resulting intensity cap and total-variation statement concern an analytic response tilt, not the original probability or a spatial confinement event.

The complete direct proofs and paired reviews are [CFK], [SSG], [WPV], [QPF] and [PN], at the immutable URLs below. Their exact source identities and actual personal reading scopes accompany this manuscript. The positive floor here applies to \(j=1\). The original answered-decrement IRM selectors vanish on \(a=b\); no floor for those selectors is inferred.

## 2. Original law, pool and coefficient

First work on a finite connected loopless free zero-field Ising graph with common coupling \(J>0\), nonzero nonnegative weights \(w_z\), and a comparison unit \(\lambda>0\). Write
\[
 W=\sum_z w_z,\quad M(\sigma)=\sum_z w_z\sigma_z,\quad
 V=\langle M^2\rangle>0,\quad
 G(x,z)=\langle\sigma_x\sigma_z\rangle,\quad
 F_z=\sum_xw_xG(x,z),\quad
 \pi(a,b)=\frac{w_aw_bG(a,b)}V.
 \tag{APR2}
\]
The original probability \(P\) samples \((a,b)\sim\pi\), independent currents \(n_1\sim P^{a\triangle b}\) and \(n_2\sim P^\varnothing\) conditional on that pair, and an independent ordered target pair \((x,y)\sim\pi\). Every physical repetition remains. Only source boundaries use symmetric difference.

Run the fixed nominal synchronous NS rule to ordinary completion. Its next query is determined by the nominal charges and previous answers, and it stops when both residual charge sets are empty. Retain the actual integer record \(\beta\) and the original pool \(E=A_\beta\cup V(F_\beta)\), including isolated and queried-zero sites. Here \(F_\beta\) denotes the queried edge set and is unrelated to the convolution \(F_z\) in APR2. The retained empty-record convention has initial exposed core \(\{a\}\). It is the SP/NS convention explicitly used in WPV's Section 3 calibration and its complete paired review, not a new exploration choice.

Append the original CFK/SSG kernel. Give each complete positive-support component of \(n_1+n_2\), including isolates, an independent fair raw color \(q\). Draw independent original augmentation coins with probability \(1-e^{-2J}\), and use a successful coin only across equal colors. Give the complete augmented components independent fair first-spin signs, with the second spin equal to \(q\) times the first. Denote this extension by \(\overline P\). The finite graph and its full original couplings remain in this kernel.

Put \(M_i=M(\sigma^i)\), \(M_{E,i}=\sum_{z\in E}w_z\sigma_z^i\), and \(W_E=\sum_{z\in E}w_z\). The original coefficient of QPF9/32, with \(j=1\), is
\[
 \mathcal J
 =E_P\!\left[
   \frac{E_N[M_1M_2M_{E,1}M_{E,2}]}{\lambda V W_E}
       \right].
 \tag{APR3}
\]
The inner \(E_N\) means the entire appended physical kernel, holding every pre-color current/mark/record argument, including \(E\), fixed. It does not average different records merely because they share a total current. On the supported original prior, \(w_a>0\) and \(a\in E\), so \(W_E>0\) almost surely. A formal zero-weight pool is assigned coefficient and statistic zero. Since \(|M_i|\le W\) and \(|M_{E,i}|\le W_E\), the absolute integrand is at most \(W^3/(\lambda V)\). Thus the coefficient is integrable even before a uniform pool-moment bound is used.

At a fixed finite intensity \(\alpha>0\), keep the original Gaussian channel and observer:
\[
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i,\quad
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2),\quad
 U=\frac{M_1M_2}{V},\quad
 \widetilde S_i=\sum_{z\in E}\sqrt{\frac{w_z}{W_E}}\,Y_z^i.
 \tag{APR4}
\]
All \(Z_z^i\) are independent standard Gaussians, independent of the original experiment. Conditional on pre-noise data, \(\widetilde S_i=\sqrt{\alpha/(\lambda W_E)}M_{E,i}+Z_i\) has one standard-noise term per replica. Noise averaging, with no change in either prior, gives the old identity
\[
 E_{\overline P,Z}[U\widetilde S_1\widetilde S_2]
       =\alpha\mathcal J.
 \tag{APR5}
\]
The profile exists on every original site; the observer reads only the original pool. No current partition, raw color or augmentation variable is supplied to it.

## 3. A legal zero-query event and its actual physical kernel

For every \(z\) with \(w_z>0\), let \(\mathcal C_z=\{a=b=z\}\). These events are disjoint and have exactly
\[
 P(\mathcal C_z)=\frac{w_z^2}{V},\qquad
 P(\mathcal C)=\frac{\sum_z w_z^2}{V}.
 \tag{APR6}
\]
The second ordered target prior remains independent and normalized. In particular there is one collision factor, not its square.

On \(\mathcal C_z\), both initial nominal source sets are empty. The original stop occurs at \(\tau=0\), no edge answer is exposed, and the original empty record gives
\[
 F_\beta=\varnothing,\qquad A_\beta=E=\{z\},\qquad W_E=w_z.
 \tag{APR7}
\]
SSG Section 5 and the independently checked original NS definition explicitly retain this zero-time branch. The pool depends on the record, so unqueried current values cannot change APR7. No event asserting zero currents has been imposed. The actual raw component of \(z\) may contain other vertices; it is not identified with \(E\).

Both currents on this event are the original vacuum currents on the original graph. CFK F7 gives, for the unselected marked output,
\[
 \operatorname{Law}(a,b,q,\Omega)
  =\frac{w_aw_b}{V}\,
    1_{\{a\leftrightarrow b\text{ in }\Omega\}}
       \mathcal B(dq,d\Omega),
 \tag{APR8}
\]
where the base colored-FK law \(\mathcal B\), completed by its fair first-spin signs, has physical marginal \(\mu\otimes\mu\). Its equal-color FK parameter \(1-e^{-4J}\) is distinct from the original augmentation parameter \(1-e^{-2J}\); the exact coupling, not parameter substitution, proves APR8.

At \(a=b=z\), the indicator and both source-event correlations are one. Dividing APR8 by the actual probability \(w_z^2/V\) proves
\[
 \operatorname{Law}_{\overline P}
  (\sigma^1,\sigma^2\mid\mathcal C_z,x,y)
    =\mu\otimes\mu
 \tag{APR9}
\]
for each supported target pair. The target pair is independent of the currents and appended kernel. This equality averages the actual vacuum currents, colors, coins and component signs. It is not an equality conditional on the complete integer currents or on a fixed \(q,\Omega\). At a general nonempty completed trace one cannot erase the exposed currents and use a fresh deleted-graph kernel; APR9 uses the special empty-trace branch on the unchanged graph.

Using APR7 and the independence in APR9,
\[
 E_{\overline P}[M_1M_2M_{E,1}M_{E,2}
                 \mid\mathcal C_z,x,y]
 =w_z^2\langle M\sigma_z\rangle^2=w_z^2F_z^2.
 \tag{APR10}
\]
Multiplication by APR6, division by the original denominator in APR3, and summation over the independent target prior therefore give the exact identity
\[
 J_{\rm coll}
 :=E_P\!\left[
  1_{\mathcal C}\frac{E_N[M_1M_2M_{E,1}M_{E,2}]}
                           {\lambda V W_E}\right]
   =\frac1{\lambda V^2}\sum_z w_z^3F_z^2.
 \tag{APR11}
\]

## 4. Why the rest of the experiment cannot cancel this contribution

QPF3 explicitly permits every bounded nonnegative pre-color multiplier, not only the particular IRM selectors that motivated that manuscript. Its exact nonnegative decomposition QPF16 says
\[
 \mathcal J[h]
 =E_{\overline P}\!\left[
  \frac{hW_E}{\lambda}
       \left(\sum_{i\ge0}\gamma_i^q+H\right)\right]\ge0
 \quad(0\le h\le1),
 \tag{APR12}
\]
when \(h\) is measurable in the original pre-color data. Here \(\gamma_i^q\ge0\) are the predictable fair-color feedback terms and \(H\ge0\) is the terminal same-color component-pair term, in precisely the QPF filtration. This is an expectation identity. The positive sum is not the fixed-field four-spin moment sample by sample.

Apply APR12 to \(h=1_{\mathcal C^c}\), which depends only on initial physical marks. Linearity of APR3 then proves
\[
 \mathcal J=J_{\rm coll}+\mathcal J[1_{\mathcal C^c}]
       \ge J_{\rm coll}>0.
 \tag{APR13}
\]
Strictness already follows from any \(w_z>0\), since \(F_z\ge w_zG(z,z)=w_z>0\). This proves a finite-graph statement in the actual law, as well as its critical version below. No first-sign conditional moment is assumed nonnegative. WPV's negative conditional calibration remains valid.

The earlier mixed identity/averaged positivity belongs to MPC, with FCC the complete immediate source used and reproduced by QPF. This source chain is explicit in QPF's full review and author acceptance. APR uses that result; it does not claim a new positivity theorem.

## 5. Full critical Gaussian source and explicit real-scale constants

Now specialize to the prescribed infinite critical free nearest-neighbor state on \(\mathbb Z^3\), with fixed coupling \(\beta_c>0\). At every real \(R\ge1\), restore exactly
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 W_R=\sum_z w_R(z),\qquad
 \lambda_R=\sum_xw_R(x)G(0,x),\qquad
 V_R=\mu(M_{w_R}^2).
 \tag{APR14}
\]
All sums are finite at each fixed \(R\). The complete critical construction and its order of limits are specified in Section 8. No new finite-volume normalization is used.

Write \(G(x)=G(0,x)=G(-x)\). Pairing \(x\) with \(-x\) in the exact Gaussian convolution gives
\[
 \begin{split}
 F_z&=\sum_xw_R(z-x)G(x)\\
 &=w_R(z)\sum_xw_R(x)G(x)
                    \cosh(z\cdot x/R^2)
 \ \ge\ w_R(z)\lambda_R.
 \end{split}
 \tag{APR15}
\]
All terms have the fixed nonnegative summable-source meaning; the identity follows equally by pairing finite symmetric partial sums and taking the limit. This is the familiar Gaussian pairing device, also used in SSG31, now applied to the collision numerator.

The previously proved homogeneous source comparison PN8/WPV25 gives
\[
 0\le F_z\le F_0=\lambda_R,\qquad
 V_R=\sum_z w_R(z)F_z\le\lambda_RW_R,\qquad
 1\le\lambda_R\le W_R.
 \tag{APR16}
\]
For its precise scope, \(G\) has a finite positive spectral measure, and the lattice Gaussian has a nonnegative Fourier transform. Their convolution is positive definite, so its absolute value is at most its value at zero; pointwise nonnegativity removes the absolute value. This argument is for the original homogeneous infinite state. It is not imposed on a finite free box or a deleted graph. The remaining inequalities in APR16 use \(w_R(0)=G(0)=1\) and \(0\le G\le1\).

Put \(Q_{5,R}=\sum_z w_R(z)^5\). Equations APR11 and APR15–16 yield
\[
 \mathcal J_R\ge J_{{\rm coll},R}
 \ge \frac{\lambda_RQ_{5,R}}{V_R^2}
 \ge\frac{Q_{5,R}}{\lambda_RW_R^2}.
 \tag{APR17}
\]
The constants can be entirely explicit apart from the fixed original infrared constant. Monotone one-dimensional integral comparison gives \(\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}\le1+\sqrt{2\pi}R\). The cube \(|z_i|\le\lfloor R\rfloor\) has at least \(R^3\) sites, and every \(w_R(z)^5\) there is at least \(e^{-15/2}\). Hence
\[
 W_R\le C_WR^3,\quad Q_{5,R}\ge b_5R^3,\quad
 C_W=(1+\sqrt{2\pi})^3,\quad b_5=e^{-15/2},
 \qquad
 \boxed{\mathcal J_R\ge c_6R^{-6},\quad c_6=b_5/C_W^3.}
 \tag{APR18}
\]
This version uses no additional infrared estimate.

For the original critical model, PN7 already paid the consequence of the classical infrared estimate, with its exact Duminil-Copin–Panis (1.6) scope:
\[
 G(0,x)\le C_{\rm IR}/|x|_\infty\quad(x\ne0),\qquad
 \lambda_R
 \le1+26C_{\rm IR}\bigl(R^2+\sqrt{\pi/2}R\bigr)
 \le C_\lambda R^2,
 \quad
 C_\lambda=1+26C_{\rm IR}(1+\sqrt{\pi/2}).
 \tag{APR19}
\]
The shell has \(24n^2+2\) sites; bounding its weight by \(e^{-n^2/(2R^2)}\) and integrating \((x+1)e^{-x^2/(2R^2)}\) on \([n-1,n]\) gives the middle bound. This recalls the already reviewed PN calculation, for every real \(R\ge1\), not a new estimate for a selected state. Therefore
\[
 \boxed{\mathcal J_R\ge J_{{\rm coll},R}
        \ge c_5R^{-5},\qquad
        c_5=\frac{b_5}{C_\lambda C_W^2}>0.}
 \tag{APR20}
\]

## 6. A bounded test in the actual observation field

There is also a direct bounded observable, without the latent QPF filtration. On the same \(j=1\) experiment, define
\[
 B_R(\beta,Y_E^1,Y_E^2)
   =\frac{1_{\mathcal C}}2
      [1+\tanh(Y_a^1)\tanh(Y_a^2)]\in[0,1].
 \tag{APR21}
\]
The record knows \(a,b\). On \(\mathcal C\) its pool contains the one site \(a=b\); on the complement the test is zero. Thus \(B_R\) is \(\mathscr O\)-measurable. The collision indicator is a feature of this test, not a change in the underlying selector or either prior. A repeated mark creates one site observation in each replica, not a second independent observation of that site.

Let \(g(t)=E_Z\tanh(t+Z)\). Symmetry of the original Gaussian noise gives
\(E_Z[\tanh(Y_z^i)\mid\sigma_z^i]
 =\sigma_z^i g(\sqrt{\alpha w_R(z)/\lambda_R})\).
On APR9, the constant part of APR21 has zero \(U\)-mean and the two physical replicas are independent. Consequently
\[
 2E[UB_R]
 =\frac1{V_R^2}\sum_z
    w_R(z)^2F_z^2
      g\!\left(\sqrt{\alpha w_R(z)/\lambda_R}\right)^2>0
 \quad(\alpha>0).
 \tag{APR22}
\]
This is an exact noise-averaged response in the original law.

Since \(\lambda_R\ge1\) and \(w_R(z)\le1\), all scalar signal sizes in APR22 lie in \([0,\sqrt\alpha]\). For every finite \(\alpha>0\), set
\[
 k_\alpha=P(|Z|\le1)\operatorname{sech}^2(1+\sqrt\alpha)>0.
 \quad
 g'(t)=E_Z\operatorname{sech}^2(t+Z)\ge k_\alpha
       \quad(0\le t\le\sqrt\alpha).
 \tag{APR23}
\]
Differentiation is justified by the bounded derivative. Since \(g(0)=0\), \(g(t)\ge k_\alpha t\) on that interval. Thus, for \(p=5\) or \(6\), with the corresponding constant already proved,
\[
 \boxed{2E[UB_R]\ge
   k_\alpha^2\alpha J_{{\rm coll},R}
   \ge k_\alpha^2\alpha c_pR^{-p}.}
 \tag{APR24}
\]
For \(0<\alpha\le\alpha_{\max}<\infty\), one may replace \(k_\alpha\) by \(k_{\alpha_{\max}}\). For a changing finite \(\alpha_R\) the displayed \(k_{\alpha_R}\) remains. At \(\alpha=0\), the response is zero; \(\mathcal J_R\) remains a positive coefficient, but multiplication by zero intensity does not give a positive observation response. This bounded test is not the canonical conditional projection of PN's literal full-field probe. The ordinary-noise gap in PN does not rule out APR21.

## 7. Paying QPF's first relative loss

Use exactly QPF's original analytic q-prefix on this \(j=1\) law. Let \(Y\) be its normalized complete component square mass, \(Y_i=E[Y\mid\mathscr F_i]\), \(\gamma_i^q\) its nonnegative predictable feedback, and \(H\) its nonnegative terminal term. The initial field \(\mathscr F_0\) contains the complete original currents, marks, record and original coins; the prefix reveals the fair raw colors in the fixed original enumeration. It is an integration field, not \(\mathscr O\). Put \(Z_*=W_E/\lambda_R\); this is not a Gaussian noise.

For \(T>0\), use QPF20's strict first crossing, and then QPF27's strict accumulated crossing:
\[
 \begin{gathered}
 \tau_T=\inf\{i\ge0:Y_i>T\},\qquad
 a_i^T=\gamma_i^q1_{\{i<\tau_T\}},\quad
 h_T=H1_{\{\tau_T=\infty\}},\quad
 X_T=\sum_i a_i^T+h_T,\\
 P_i^T=\sum_{k<i}a_k^T,\qquad
 \sigma_{T,u}=\inf\{i\ge0:P_i^T>2Tu\},\\
 X_{T,u}=\sum_i a_i^T1_{\{i<\sigma_{T,u}\}}
                  +h_T1_{\{\sigma_{T,u}=\infty\}},\qquad
 J_T=E[Z_*X_T],\quad J_{T,u}=E[Z_*X_{T,u}].
 \end{gathered}
 \tag{APR25}
\]
All infinite-time conventions and the genuine terminal term are retained. In particular the crossing increment is included, and an initial first excess may discard every term.

QPF22 and QPF28–30, already proved for this actual law, give
\[
 \begin{gathered}
 0\le\mathcal J_R-J_T
 \le2L_E\sqrt{8T^2+16T+32}\,e^{-T/4},
 \qquad L_E\le\sqrt2/p_{\rm D},\\
 0\le J_T-J_{T,u}
 \le4e^{-u/2}J_T,\qquad
 0\le X_{T,u}\le2T(1+u),\qquad
 p_{\rm D}=\tanh^2\beta_c>0.
 \end{gathered}
 \tag{APR26}
\]
The original unselected pool moment is paid before any conditioning on full integers; no new padding independence is asserted. QPF's moment recursion and terminal closure supply the second line. Their abstract ordered-moment source credit is retained; an independent ordinary-FK probability is not substituted for the current law.

For \(T\ge0\), \(\sqrt{8T^2+16T+32}\le2\sqrt2(T+2)\) and \((T+2)e^{-T/8}\le8\). The latter follows already from \(8e^{T/8}\ge8+T\). Thus the first error is at most \(C_Qe^{-T/8}\), where \(C_Q=64/p_{\rm D}\). Fix any real \(R\ge1\), \(0<\varepsilon<1\), and either \(p=5\) or \(6\). Choose
\[
 T_{R,\varepsilon}
 =8\log\!\left(1+\frac{2C_QR^p}{\varepsilon c_p}\right)>0,
 \qquad
 u_\varepsilon=2\log(8/\varepsilon).
 \tag{APR27}
\]
Equations APR18 or APR20 imply
\(\mathcal J_R-J_T\le\varepsilon c_pR^{-p}/2
 \le\varepsilon\mathcal J_R/2\).
The second line of APR26 costs at most \(\varepsilon J_T/2\). Therefore
\[
 \boxed{
 J_{T,u}\ge(1-\varepsilon/2)^2\mathcal J_R
          \ge(1-\varepsilon)\mathcal J_R>0,
 \qquad
 0\le X_{T,u}\le2T_{R,\varepsilon}(1+u_\varepsilon).}
 \tag{APR28}
\]
For fixed accuracy the intensity cap is \(O(1+\log R)\), and for every fixed finite \(\alpha_R>0\) the retained analytic contribution is at least \((1-\varepsilon)\alpha_R\mathcal J_R\) of APR5. No relative scaling condition between \(\alpha_R\) and \(R\) is used.

The full coefficient now has a well-defined marked response probability. On the original extended sample \(\omega\) and \(I\in\mathbb N_0\cup\{\infty\}\), define
\[
 \widehat P(d\omega,\{i\})
    =\frac{Z_*\gamma_i^q}{\mathcal J_R}\,d\overline P(\omega)
      \quad(i<\infty),\qquad
 \widehat P(d\omega,\{\infty\})
    =\frac{Z_*H}{\mathcal J_R}\,d\overline P(\omega).
 \tag{APR29}
\]
APR12 and Tonelli give total mass one. The weighted total has a positive finite mean; \(Z_*>0\) almost surely in the supported law. The double-cutoff law is exactly \(\widehat P\) conditioned on
\[
 \mathcal A_{T,u}
 =\{I<\infty,\ I<\tau_T,\ I<\sigma_{T,u}\}
   \cup\{I=\infty,\ \tau_T=\infty,\ \sigma_{T,u}=\infty\}.
 \quad
 \boxed{\ 
 \|\widehat P_{T,u}-\widehat P\|_{\rm TV}
   =1-\frac{J_{T,u}}{\mathcal J_R}\le\varepsilon.\ }
 \tag{APR30}
\]
Indeed its weights are exactly APR25's retained summands, and the event has probability \(J_{T,u}/\mathcal J_R>0\). The supremum-over-events convention is used; conditioning on an event of probability \(p\) has total-variation distance \(1-p\), while its \(L^1\) distance is \(2(1-p)\). Every measurable projection, including the actual record, contracts this distance. These are two specified response laws; their sample marginals generally differ from the original unweighted experiment. The infinity mark is a terminal full-color object, not a finite Gaussian observation.

## 8. Critical passage, endpoints and remaining gap

CFK F15–20 first constructs the actual critical currents and their complete finite rooted components, internal integer arrays and zero boundaries at fixed finite physical marks. Its matched base colored-FK law and complete-component convergence identify the appended original kernel. In particular the repeated-source vacuum case of APR8–9 passes through that construction. Local count-cylinder convergence alone would not justify arbitrary complete connections; it is not used as a substitute.

After that fixed-source passage, at each fixed real \(R\), restore the summable original weights and both priors. For finite \(A\uparrow\mathbb Z^3\), write \(w^A=w_R1_A\), \(V_A=\mu(M_{w^A}^2)\). The two-prior mass inside \(A\) is exactly \((V_A/V_R)^2\), and conditioning on that event leaves every fixed-mark current and physical kernel unchanged. The marked-space source truncation cost is therefore \(1-(V_A/V_R)^2\to0\). This is source truncation in a fixed background, not full-current total variation as the outer box changes.

Spin sums converge uniformly because their omitted mass is at most \(W_R-W_A\). The collision formula may also be derived directly in the final countable marked mixture: APR9 holds for each supported \(z,x,y\), and the nonnegative sum in APR11 is justified by Tonelli. Its finiteness follows from the deterministic source bounds. QPF's already constructed countable q argument gives APR12 and APR25–26 directly at fixed \(R\); no discontinuous cutoff is passed through a bare weak limit. Gaussian sums have the original square-summable coefficient vectors and deterministic summable signal tails. On the collision event only one site per replica is observed.

Only then does \(R\) vary through all real values \(R\ge1\). The current coupling stays \(\beta_c\), the Gaussian stays \(e^{-|z|_2^2/(2R^2)}\), and the variance and intensity units stay \(V_R,\lambda_R\). No source-root translation, IIC law, integer-only mesh, subsequence, temperature family or new normalization occurs. Zero coefficients and formal zero pools have the conventions stated above; the identically zero source is excluded. The current \(j=1\) law has mass one. No response law is formed in a hypothetical zero-\(\mathcal J\) case; APR13 has paid its strict positivity here.

The contribution is narrow and useful: an explicit legal collision branch pays a positive original finite-scale coefficient, a bounded actual pool response, and relative analytic response localization. The same-source Gaussian pairing and spectral comparisons, the vacuum completion, the averaged positivity and the two QPF truncation theorems are credited old inputs. In the bounded set of fully read QPF/SSG/WPV/PN sources, the exact collision numerator and its polynomial payment were not already stated as this theorem; no repository-wide or literature-wide novelty certification is claimed.

The first checkpoint also recorded an optional nonempty-query route. That branch is not used or claimed here. No positive fraction of noncollision records has been paid. In particular SSG9's actual nonzero answered-decrement completions require \(a\ne b\), and their whole-hit/minimum-hit IRM weights are zero on every \(\mathcal C_z\). APR does not establish their positive response, a positive selected family, a macroscopic \(J\) floor, colored-variance or Binder floor, native surplus, spatial or stage-count tightness, actual virial approximation, or the full non-Gaussian conformal scaling limit. It also does not turn the analytic cutoff summands into observables available to \(\mathscr O\).

This complete manuscript, all APR1–30 and unnumbered proofs, actual-law assertions, source credits and scope restrictions require its own complete nonauthor review.

[CFK]: https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md
[SSG]: https://github.com/TheorySwampland/ising-model/blob/7ff512d8cf5a69fa91b8282a1420848d311578e8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/selected-physical-spins-and-gaussian-observations.md
[WPV]: https://github.com/TheorySwampland/ising-model/blob/7ff512d8cf5a69fa91b8282a1420848d311578e8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md
[QPF]: https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-q-prefix-feedback-and-whole-pool-localization.md
[PN]: https://github.com/TheorySwampland/ising-model/blob/db36a56e508f6d96656ccec4fa663adfa3f03024/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch29-selected-pool-noise-gap.md
