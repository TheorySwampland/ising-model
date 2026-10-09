# The cost of retaining the critical field through adaptive spin observations

Unit **Ising 3.3.8**, batch 08. Date: 2026-10-09 UTC.
Authors: **capacity08 and root**. A complete nonauthor review is required.

**Result.** An arbitrary parameter-independent algorithm which observes the
actual original Ising spins has a quantitative information budget. Each new
spin query is charged the square of the original two-point response to the
source difference. The result covers adaptive locations, independent
randomization, arbitrary stopping rules, signed summable sources, and the
whole countable transcript. It bounds both genuine two-source relative
entropy and Fisher information.

For the fixed variance-normalized reference field at real scale \(L\), the
cost per query is at most a constant times
\(\chi_{\lfloor L\rfloor}/L^3\). Consequently, a record using
\(o(L^3/\chi_{\lfloor L\rfloor})\) expected spin queries has vanishing
linear magnetic response. Its best nonlinear mean-square approximation to
the reference field loses asymptotically the entire unit variance. No
source-sign-independent randomization of that record can recover even the
one-mode law of the genuine opposite-sign magnetic experiments.

This is an obstruction for finite or finite-expected-cost observations of
the **unchanged original state**. It does not remove any coupling, substitute
a product law, or charge an unobserved spin as an observed one. An entire
infinite periodic spin record is outside the finite-query corollary.
The earlier point reconstruction supplies the corresponding sufficient
observation order, with a diverging factor, for compact probes. No universal
necessary-and-sufficient threshold at a fixed multiple is claimed.

The fixed pure-power normalization, full-sequence field selection,
non-Gaussian limit, complete OS package, smooth separated kernels, and full
finite-image Möbius covariance remain unproved. In particular, making a
record too small can erase its physical scale response; that erasure cannot
be used to select a critical fixed point.

## 1. The original state and a response bound under actual finite pinning

Write
\[
 \mu_0=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x-y)=E_0[\sigma_x\sigma_y],\qquad
 S_h=\sum_xh_x\sigma_x,\qquad
 d\mu_h=e^{S_h-p(h)}d\mu_0,\quad
 p(h)=\log E_0e^{S_h}.
 \tag{CR1}
\]
Every source in this section is real and belongs to \(\ell^1(\mathbb Z^3)\).
Thus \(S_h\) is bounded at every fixed source, and all magnetic tilts are
genuine tilts of the prescribed critical free state.

Let \(A\subset\mathbb Z^3\) be finite and \(\eta\in\{-1,1\}^A\).
Every such pinning event has positive probability by finite energy. Denote
the actual conditional law by
\(\mu_h^{A,\eta}=\mu_h(\,\cdot\mid\sigma_A=\eta)\).
For unpinned \(x,y\), the Ding--Song--Sun finite-graph inequality and FKG give
\[
 0\le\operatorname{Cov}_{\mu_h^{A,\eta}}(\sigma_x,\sigma_y)
 \le G(x-y).
 \tag{CR2}
\]
Covariance with a pinned spin is zero.

Here is the original-state passage, including arbitrary mixed pin signs.
In a free finite box containing \(A,x,y\), condition on exactly the spins
in \(A\). The remaining graph is the induced graph on the unpinned
vertices. Every edge to a pin remains as a field
\(\beta_c\eta_z\) at its unpinned endpoint; the source \(h\) is added
to this field. The fields can have either sign. DSS bounds its covariance
by that of the same finite remaining graph at zero field. Zero-field
ferromagnetic domain monotonicity bounds the latter by \(G(x-y)\).
Free box measures converge to the specified \(\mu_0\); finite pin atoms
stay positive, so ratios defining the conditional expectations converge.
Finite sources pass first. Truncating an \(\ell^1\) source gives uniform
convergence of its exponential weight and all bounded-spin derivatives,
which proves CR2 for the stated sources. No mixed-boundary Gaussian
domination or new uniqueness assumption is used.

For a real summable direction \(v\), define the deterministic response
envelope
\[
 b_v(y)=\sum_xG(x-y)|v_x|.
 \tag{CR3}
\]
It is finite, since \(0\le G\le1\). Differentiation along a source line,
followed by CR2, gives
\[
 \left|\partial_t E_{\mu_{h+tv}^{A,\eta}}\sigma_y\right|
 =\left|\operatorname{Cov}_{\mu_{h+tv}^{A,\eta}}(\sigma_y,S_v)\right|
 \le b_v(y),\qquad y\notin A.
 \tag{CR4}
\]
Absolute coefficients are retained in this bound. There is no signed
direction substitution into GHS.

There is also a lower bound on the conditional single-site variance. If
\(\|h\|_\infty\le H\), conditioning on the full complement of an unpinned
site gives a field of magnitude at most \(6\beta_c+H\). Averaging this
one-site mean over any smaller actual pin record gives
\[
 |m_h^{A,\eta}(y)|\le\tanh(6\beta_c+H),\qquad
 1-m_h^{A,\eta}(y)^2\ge v_H:=
     \operatorname{sech}^2(6\beta_c+H).
 \tag{CR5}
\]
This is not a lower bound for a large conditional block susceptibility.

## 2. One observed spin: entropy and Fisher cost

Fix two sources \(h,k\), put \(d=h-k\), and set
\[
 H=\max(\|h\|_\infty,\|k\|_\infty),\qquad
 C_H=v_H^{-1}=\cosh^2(6\beta_c+H).
 \tag{CR6}
\]
At the same finite feasible pin history \((A,\eta)\), let
\(p_h=(1+m_h^{A,\eta}(y))/2\) and \(p_k=(1+m_k^{A,\eta}(y))/2\)
be the two probabilities of observing \(+1\) at a fresh site \(y\).
Integrating CR4 along the actual line from \(k\) to \(h\) gives
\(|p_h-p_k|\le b_d(y)/2\). The elementary inequality
\[
 D(\operatorname{Ber}(p)\Vert\operatorname{Ber}(q))
 \le \frac{(p-q)^2}{q(1-q)}
 \tag{CR7}
\]
follows from \(\log t\le t-1\), after summing over the two outcomes.
Since \(p_k(1-p_k)\ge v_H/4\), this proves
\[
 \boxed{
 D(\operatorname{Ber}(p_h)\Vert\operatorname{Ber}(p_k))
 \le C_H b_d(y)^2.}
 \tag{CR8}
\]
The same statement with \(h,k\) interchanged holds, using the same
constant and source envelope.

For a source line \(h+tv\), the one-spin Fisher information at \(t=0\)
is instead exactly
\[
 \frac{\operatorname{Cov}_{\mu_h^{A,\eta}}(\sigma_y,S_v)^2}
      {1-m_h^{A,\eta}(y)^2}
 \le C_{\|h\|_\infty} b_v(y)^2.
 \tag{CR9}
\]
Both bounds are uniform over the number, geometry, and values of the
previous finite pins. A repeated query is deterministic from the history
and contributes zero information; CR8--CR9 are only charged to fresh sites.

## 3. Adaptive records, random stopping, and exact information identities

The allowed observation algorithm uses a random seed \(\xi\), independent
of the spin configuration and of the unknown magnetic parameter. At each
step it either stops or selects the next lattice site from its seed and
previous observed sites and spin values. It has no other access to the
configuration. Its rule may depend on the known source family, scale,
temperature, and normalization, but must be the same under all parameters
being compared.

Retain the seed, selected sites, outcomes, and stopping information in a
standard Borel transcript \(T\). Retaining more seed information only
strengthens the obstruction below. Let \(\tau\in\mathbb N\cup\{\infty\}\)
be the number of fresh queries, \(Y_j\) their locations, and
\(\mathcal F_j\) the first \(j\) queried outcomes together with the seed.
After stopping, pad the sequence by a common halt symbol. Write
\(\nu_h=\operatorname{Law}_{\mu_h\otimes\lambda}(T)\), where
\(\lambda\) is the seed law.

For each fixed seed and finite feasible history, its event is exactly a
finite list of actual spin pins: the adaptive choices impose no additional
spin constraint once that list is fixed. Therefore CR8 applies to every
next conditional outcome. The site-selection and stopping kernels are
parameter-independent and have no additional likelihood factor.
The chain rule at each finite transcript length gives, and passage to the
whole transcript preserves,
\[
 \boxed{
 D(\nu_h\Vert\nu_k)
 \le C_H E_{\mu_h\otimes\lambda}
           \sum_{j=1}^{\tau} b_{h-k}(Y_j)^2.}
 \tag{CR10}
\]
The expectation is under the **first** source in the displayed orientation.
In particular,
\[
 D(\nu_h\Vert\nu_k)
 \le C_H\|b_{h-k}\|_\infty^2 E_{\mu_h\otimes\lambda}\tau.
 \tag{CR11}
\]
The weighted version CR10 remains meaningful for an infinite transcript
whenever its right side is finite. The expected-count corollaries below
require the stated finite expectation, not a deterministic stopping time.

For clarity, no unproved interchange at an unbounded stopping time is
hidden in CR10. On the joint spin-seed space, the likelihood ratio between
the two full experiments is
\[
 L_{h,k}=\exp\{S_{h-k}-p(h)+p(k)\}.
 \tag{CR12}
\]
It lies between \(e^{-2\|h-k\|_1}\) and \(e^{2\|h-k\|_1}\).
The likelihood of the first \(n\) outcomes is
\(E_{\mu_k\otimes\lambda}[L_{h,k}\mid\mathcal F_n]\).
These bounded martingales converge to the likelihood of
\(\mathcal F_\infty=\sigma(T)\). The same uniform bounds permit dominated
convergence of \(z\log z\), so the finite-history entropies converge to
\(D(\nu_h\Vert\nu_k)\). Monotone convergence handles the nonnegative
query costs. This proves CR10 with the precise infinite-record scope.

Fisher information has an equally direct exact representation. At source
\(h\) and in direction \(v\), its full score is
\(S_v-E_{\mu_h}S_v\). The transcript score is its conditional expectation:
\[
 I_T(h;v)
 =\operatorname{Var}_{\mu_h\otimes\lambda}
       E_{\mu_h\otimes\lambda}[S_v\mid T].
 \tag{CR13}
\]
Indeed differentiation of a bounded source tilt under the observation
kernel gives that Radon--Nikodym derivative. The conditional expectations
of the score along \(\mathcal F_j\) form an \(L^2\)-bounded martingale.
Its initial value is zero because the seed is independent. At a fresh query,
conditional regression on a binary spin gives the increment
\[
 \frac{\operatorname{Cov}_{\mu_h}(S_v,\sigma_{Y_j}\mid\mathcal F_{j-1})}
      {1-m_{h,j}^2}\,(\sigma_{Y_j}-m_{h,j}),
 \qquad
 m_{h,j}=E_{\mu_h}[\sigma_{Y_j}\mid\mathcal F_{j-1}].
 \tag{CR14}
\]
Orthogonality of martingale increments, followed by \(L^2\) convergence,
therefore proves the exact identity and bound
\[
 \boxed{\begin{split}
 I_T(h;v)
 &=E_{\mu_h\otimes\lambda}\sum_{j=1}^{\tau}
   \frac{\operatorname{Cov}_{\mu_h}
       (S_v,\sigma_{Y_j}\mid\mathcal F_{j-1})^2}{1-m_{h,j}^2}\\
 &\le C_{\|h\|_\infty}
       E_{\mu_h\otimes\lambda}\sum_{j=1}^{\tau}b_v(Y_j)^2.
 \end{split}}
 \tag{CR15}
\]
This stochastic orthogonality belongs to the conditional-score martingale;
it is unrelated to the deterministic Dirichlet orthogonality in HG07.
No independence of the actual queried spins is assumed.

Every function or further parameter-independent randomization of \(T\)
has no larger entropy or Fisher information. Thus the cost is not limited
to linear statistics of the observed spins.

## 4. A uniform original two-point response, including all signed Schwartz probes

We next pay the spatial estimate needed to turn CR10 and CR15 into a query
count. This uses only translation invariance, \(G\ge0\), and covariance
Cauchy--Schwarz, in addition to the already fixed reference comparison.
No pointwise power law, MMS directional monotonicity, or assumption about
an absolutely continuous spectral density is needed.

Let
\[
 \chi_n=\sum_{|z|_\infty\le n}G(z),\qquad
 V_q=\operatorname{Var}\!\left(\sum_{x\in\{0,\ldots,q-1\}^3}\sigma_x\right).
 \tag{CR16}
\]
Counting pairs gives
\[
 V_q=\sum_zG(z)\prod_{i=1}^3(q-|z_i|)_+.
 \tag{CR17}
\]
For integers \(n,k\ge1\), this yields
\[
 (kn+1)^3\chi_{kn}\le V_{2kn+1}.
 \tag{CR18}
\]
The cube of side \(2kn+1\) is contained in a cube of side \(2k(n+1)\).
Positivity of \(G\) increases variance under this containment. The larger
cube partitions into \((2k)^3\) translates of the cube of side \(n+1\);
covariance Cauchy--Schwarz bounds its variance by \((2k)^6V_{n+1}\).
Since \(V_{n+1}\le(n+1)^3\chi_n\), we obtain the explicit, deliberately
nonoptimized fixed-factor comparison
\[
 \boxed{\chi_{kn}\le512\,k^3\chi_n,\qquad n,k\ge1.}
 \tag{CR19}
\]

To control translated boxes uniformly, let \(Q_n=\{-n,\ldots,n\}^3\),
and put
\[
 t_n(z)=|Q_n|^{-1}\sum_x1_{Q_n}(x)1_{Q_n}(x-z).
 \tag{CR20}
\]
Then \(t_n\ge1/8\) on \(\{|z|_\infty\le n\}\), \(t_n\le1\), and
it vanishes outside the box of radius \(2n\). Its convolution with \(G\)
is a normalized covariance between two translates of the same block sum.
Consequently,
\[
 \begin{split}
 \sum_{|z|_\infty\le n}G(z-y)
 &\le8(G*t_n)(y)\\
 &=\frac8{|Q_n|}
     \operatorname{Cov}\!\left(\sum_{x\in Q_n}\sigma_x,
                            \sum_{x\in Q_n+y}\sigma_x\right)\\
 &\le\frac8{|Q_n|}\operatorname{Var}\!\left(\sum_{x\in Q_n}\sigma_x\right)
 \le8\chi_{2n}\le C\chi_n ,
 \qquad y\in\mathbb Z^3.
 \end{split}
 \tag{CR21}
\]
The covariance is nonnegative, and its absolute-value Cauchy--Schwarz
bound is the one used in the third line.

For \(s>3\), set
\(p_s(f)=\sup_u(1+|u|_\infty)^s|f(u)|\).
Apply CR21 to successive boxes of radii \(\lceil2^jL\rceil\).
On the corresponding dyadic annulus the sampled Schwartz envelope is
at most \(C_sp_s(f)2^{-sj}\); CR19 bounds the translated covariance
sum there by \(C2^{3j}\chi_{\lfloor L\rfloor}\). Summing the geometric
series proves
\[
 \boxed{
 \sup_y\sum_xG(x-y)|f(x/L)|
 \le C_s p_s(f)\chi_{\lfloor L\rfloor},
 \qquad f\in\mathcal S(\mathbb R^3;\mathbb R),\quad L\ge2.}
 \tag{CR22}
\]
The physical observation scale is real. Only the susceptibility index is
rounded; the sampled source is not. The same bound is uniform for
\(f((x-c)/L)\), \(c\in\mathbb R^3\): choose a nearest lattice point to
\(c\), translate by that point, and enlarge the polynomial envelope by
a fixed factor.

The standard sampled \(\ell^1\) bound and CR22 also give, directly,
\[
 \operatorname{Var}S_{f(\cdot/L)}
 \le\sum_x|f(x/L)|\sum_yG(x-y)|f(y/L)|
 \le C_s L^3\chi_{\lfloor L\rfloor}p_s(f)^2.
 \tag{CR23}
\]
This is the signed-source covariance envelope needed below, with its
finite-block proof displayed rather than assumed from a scaling ansatz.

## 5. The critical observation cost and optimal nonlinear prediction

Keep the unit's already fixed nonnegative compact smooth reference \(\psi\):
\[
 \Gamma_L^2=E_0S_{\psi(\cdot/L)}^2,\qquad
 c_\psi L^3\chi_{\lfloor L\rfloor}\le\Gamma_L^2
                  \le C_\psi L^3\chi_{\lfloor L\rfloor},\qquad
 X_L(f)=\Gamma_L^{-1}S_{f(\cdot/L)}.
 \tag{CR24}
\]
The comparison is an inherited, reviewed native-model input. In
particular \(X_L(\psi)\) has variance exactly one. Define the native
query scale
\[
 \mathcal N_L=\frac{L^3}{\chi_{\lfloor L\rfloor}},\qquad L\ge2.
 \tag{CR25}
\]
It contains the actual susceptibility; no critical exponent or slowly
varying-factor cancellation is asserted.

For a fixed real Schwartz \(f\), let
\(a_{L,f}(x)=\Gamma_L^{-1}f(x/L)\), and let
\(\nu_{L,\theta}\) be the law of any one allowed transcript under
\(\mu_{\theta a_{L,f}}\).
On each fixed \(|\theta|,|\eta|\le A\), CR22--CR24 and CR10--CR15 give
\[
 \boxed{\begin{split}
 D(\nu_{L,\theta}\Vert\nu_{L,\eta})
 &\le C_{A,f,\psi}(\theta-\eta)^2
       \frac{E_{\mu_{\theta a_{L,f}}\otimes\lambda}\tau}{\mathcal N_L},\\
 I_T(\theta a_{L,f};a_{L,f})
 &\le C_{A,f,\psi}
       \frac{E_{\mu_{\theta a_{L,f}}\otimes\lambda}\tau}{\mathcal N_L}.
 \end{split}}
 \tag{CR26}
\]
The constants are uniform in real \(L\) sufficiently large and in the
algorithm, query locations, and seed. Indeed
\(\|b_{a_{L,f}}\|_\infty^2\le
C_sp_s(f)^2\chi_{\lfloor L\rfloor}^2/\Gamma_L^2
\le C_{s,\psi}p_s(f)^2/\mathcal N_L\).
The single-site field bound in CR6 is uniformly bounded on the displayed
parameter set since \(\Gamma_L\) is bounded below and grows.
For finitely many probes the same argument applied to every real source
direction gives a matrix Fisher bound
\(I_T(\theta)\preceq C_{A,f,\psi}
E_\theta\tau\,\mathcal N_L^{-1}I_m\) on \(|\theta|\le A\);
no positivity in a linearly dependent probe direction is claimed.

There is a direct consequence for the best **nonlinear**, same-sample
prediction of the reference field. Put \(X=X_L(\psi)\), use the complete
transcript and seed under \(\mu_0\), and let \(N_{L,0}=E_0\tau\).
CR13 and total variance give exactly
\[
 \inf_{g\in L^2(\nu_{L,0})}E_0|X-g(T)|^2
 =E_0\operatorname{Var}(X\mid T)
 =1-I_T(0;a_{L,\psi}).
 \tag{CR27}
\]
Hence
\[
 \boxed{
 E_0\operatorname{Var}(X_L(\psi)\mid T)
 \ge\left[1-C_\psi\frac{N_{L,0}}{\mathcal N_L}\right]_+.
 }
 \tag{CR28}
\]
If \(N_{L,0}=o(\mathcal N_L)\), the optimum error tends to one and
\(E_0[X_L(\psi)\mid T]\to0\) in \(L^2\). This includes any adaptive
finite record at arbitrary sites, any nonlinear statistic of it, and
any further independent randomization.

The conclusion does not say that every record with
\(N_{L,0}\asymp\mathcal N_L\) is sufficient or insufficient. Nor does it
prove that \(N_{L,0}/\mathcal N_L\to\infty\) is necessary for vanishing
error. CR28 becomes uninformative when its explicit upper information
budget exceeds one.

## 6. The actual magnetic mode remains distinguishable

We now turn the small-query bound into an obstruction for recovery of
laws, including recovery by a kernel which need not preserve the same
sample. Use the reference \(X=X_L(\psi)\), with \(E_0X=0\) and
\(E_0X^2=1\). The source coefficients are nonnegative.
Applying CR2 without pins to the positive direction gives
\(p_X''(\theta)\le E_0X^2=1\) for every real \(\theta\), so
\[
 F_L(\theta):=E_0e^{\theta X}\le e^{\theta^2/2}.
 \tag{CR29}
\]
Spin flip makes \(F_L\) even. At fixed \(L\) the source is bounded;
the fourth-order Taylor coefficients of CR29, after the identical
constant and quadratic coefficients cancel, give \(E_0X^4\le3\).
Hölder then yields \(E_0|X|\ge1/\sqrt3\).

In the convention
\(\|\alpha-\gamma\|_{\rm TV}=\sup_B|\alpha(B)-\gamma(B)|\), direct
integration of the two densities gives
\[
 \begin{split}
 \|\mu_{\theta a_{L,\psi}}-\mu_{-\theta a_{L,\psi}}\|_{\rm TV}
 &=\frac{E_0|\sinh(\theta X)|}{F_L(\theta)}\\
 &\ge c_A|\theta|,\qquad
 c_A=\frac{e^{-A^2/2}}{\sqrt3}>0,\quad |\theta|\le A .
 \end{split}
 \tag{CR30}
\]
Exactly the same total variation equals the distance between the two
scalar laws of \(X\): their likelihood ratios are already functions of
that scalar. This is a two-sign test of the genuine critical magnetic
mode, not a consequence of an entropy lower bound. It is compatible
with Gaussian and non-Gaussian possible field limits.

Let one allowed algorithm be shared by the two signs, and set
\[
 N_L=\max_{\epsilon\in\{-1,1\}}
      E_{\mu_{\epsilon\theta a_{L,\psi}}\otimes\lambda}\tau.
 \tag{CR31}
\]
Its transcript laws obey, by CR26 and Pinsker,
\[
 \|\nu_{L,\theta}-\nu_{L,-\theta}\|_{\rm TV}
 \le|\theta|\sqrt{2C_{A,\psi}N_L/\mathcal N_L}.
 \tag{CR32}
\]
Let \(P_{L,\pm\theta}\) denote either the full spin laws or just their
scalar \(X_L(\psi)\) laws. For any common Markov kernel \(K_L\) from
the transcript to the chosen target space, put
\(e_L=\max_\pm\|K_L\nu_{L,\pm\theta}-P_{L,\pm\theta}\|_{\rm TV}\).
The kernel may know the magnitude \(|\theta|\), \(L,\psi,\beta_c\),
and all deterministic source data, but not the unknown sign. The triangle
inequality and contraction of total variation by one common kernel prove
\[
 \boxed{
 e_L\ge\frac{|\theta|}{2}
 \left[c_A-\sqrt{2C_{A,\psi}N_L/\mathcal N_L}\right]_+ .
 }
 \tag{CR33}
\]
Thus \(N_L=o(\mathcal N_L)\) and fixed \(0<|\theta|\le A\) imply
\(\liminf e_L\ge|\theta|c_A/2>0\), uniformly over all such kernels.
A procedure given the sign is a different experiment and is not covered.

## 7. Physical source motion on a fixed ratio interval

The weighted query bound also preserves the actual physical source
increment, rather than replacing it by an endpoint floor. Fix \(b_0>1\),
real \(R\ge2\), and finitely many real Schwartz functions \(f_i\), and put
\[
 L_t=Re^t,\quad 0\le t\le\log b_0,\qquad
 a_{i,t}(x)=\Gamma_{L_t}^{-1}f_i(x/L_t),\qquad
 h_{t,\theta}=\sum_i\theta_i a_{i,t}.
 \tag{CR34}
\]
The observation policy is one fixed policy for this whole parameter
family. In particular the algorithm is not told which \(t,\theta\)
generated its source.

Let \(\mathcal Df(u)=-u\cdot\nabla f(u)\).
Differentiating the actual smooth reference variance gives
\[
 k_L:=\partial_{\log L}\log\Gamma_L
 =\frac{\operatorname{Cov}
       (S_{\psi(\cdot/L)},S_{(\mathcal D\psi)(\cdot/L)})}{\Gamma_L^2},
 \qquad |k_L|\le C_\psi,
 \tag{CR35}
\]
where CR23--CR24 and covariance Cauchy--Schwarz pay the bound. This
differentiates \(\Gamma_L\), never the step function
\(\chi_{\lfloor L\rfloor}\).
The normalized derivative is
\[
 \partial_t a_{i,t}
 =\Gamma_{L_t}^{-1}
    [(\mathcal Df_i)(\cdot/L_t)-k_{L_t}f_i(\cdot/L_t)] .
 \tag{CR36}
\]
Uniform \(\ell^1\) summability on a compact scale interval justifies
these derivatives. CR19, CR22, and the bounded ratio of normalizers
obtained by integrating CR35 imply
\[
 \sup_{t,i}\left(\|b_{a_{i,t}}\|_\infty+
                      \|b_{\partial_ta_{i,t}}\|_\infty\right)
 \le C_{b_0,f,\psi}\frac{\chi_{\lfloor R\rfloor}}{\Gamma_R}.
 \tag{CR37}
\]
The two endpoint decompositions of \(h_{t,\theta}-h_{s,\eta}\) now give
\[
 \|b_{h_{t,\theta}-h_{s,\eta}}\|_\infty
 \le C_{b_0,f,\psi}\frac{\chi_{\lfloor R\rfloor}}{\Gamma_R}
       \bigl[|\theta-\eta|+\min(|\theta|,|\eta|)|t-s|\bigr].
 \tag{CR38}
\]
Here vector norms are Euclidean and the finite number of probes is
absorbed in the constant.

Writing \(\nu_{t,\theta}\) for the actual transcript law, CR10 gives
\[
 \boxed{
 D(\nu_{t,\theta}\Vert\nu_{s,\eta})
 \le C_{A,b_0,f,\psi}\frac{E_{h_{t,\theta}}\tau}{\mathcal N_R}
       \bigl[|\theta-\eta|+\min(|\theta|,|\eta|)|t-s|\bigr]^2,
 \quad |\theta|,|\eta|\le A.}
 \tag{CR39}
\]
Likewise the Fisher form for a tangent \((\dot t,\dot\theta)\) obeys
\[
 I_T(t,\theta;\dot t,\dot\theta)
 \le C_{A,b_0,f,\psi}\frac{E_{h_{t,\theta}}\tau}{\mathcal N_R}
       \bigl(|\dot\theta|+|\theta||\dot t|\bigr)^2 .
 \tag{CR40}
\]
Seed expectations are included in the displayed query expectations.
These are original-model cross-scale response estimates for the
**observed** magnetic experiment. If the query budget is too small, the
observed source path becomes trivial even though CR30 separates its
genuine opposite-sign modes. This is an information loss, not a physical
dilation contraction or an estimate selecting the fixed amplitude.

## 8. What observation order is now paid

The earlier [SP07 proof](sparse-point-reconstruction-batch-07.md) gives
an explicit deterministic construction for compact sources: place one
actual spin at each side-\(r\) block corner and give it that block's total
source weight. Only the finitely many blocks meeting the source support
need be queried. For a fixed compact probe and \(r=o(L)\), their number
is \(O((L/r)^3)\), and the actual normalized error variance is
\(O(r^3/\chi_{\lfloor L\rfloor})\).
Thus choosing \(r^3/\chi_{\lfloor L\rfloor}\to0\) gives
\[
 \text{a sufficient query count of order }
       \mathcal N_L \times\text{a factor tending to infinity},
 \tag{CR41}
\]
within the nontrivial sparse range. More precisely, for any
\(\omega_L\to\infty\) with \(\omega_L=o(\chi_{\lfloor L\rfloor})\),
take \(r=\lfloor(\chi_{\lfloor L\rfloor}/\omega_L)^{1/3}\rfloor\)
eventually. Then \(r\to\infty\), the error is \(O(1/\omega_L)\), and the
number of queried corners is \(O(\mathcal N_L\omega_L)\).
The elementary \(\chi_{\lfloor L\rfloor}\le C L^3\) already implies
\(r=o(L)\). Rounding \(r\) does not change these comparisons. The same
finite record handles a fixed finite list of compact probes. SP keeps all
original correlations; its Neumann graph only constructs source flows.

CR28--CR33 now supply a lower bound against arbitrary adaptive choices
and nonlinear postprocessing of a finite record. They do **not** promote
SP's particular linear-map threshold into a theorem about every possible
infinite corner record. They also leave the finite-multiple transition
\(N_L\asymp\mathcal N_L\) unresolved.

There is relevant pre-existing sparse reconstruction literature.
Galicza--Pete, [arXiv:2406.09232v2](https://arxiv.org/pdf/2406.09232v2),
define the squared regression correlation as a clue and show random
reconstruction from high average correlation in Lemma 3.1 and
Proposition 3.2; Corollary 3.3 specializes the scale to \(|V|/\chi\).
Their basic subset is chosen independently of the spins. Those results
are antecedents for the sufficient observation order, not new claims
of this unit. The present lower budget uses the actual conditional
Ising response, adaptive histories, and two genuine source parameters.
No claim of exhaustive literature novelty is made.

The current construction direction pursued by root separately uses
importance sampling of the original spins. Its independently documented
proof and review must be checked before its stronger all-source magnetic
experiment conclusions are adopted here. None is a premise of CR1--CR41.

## 9. Failed upgrades, source scope, and handoff

The initial electrostatic direction was a general periodic trap record:
replace plane hits in HG by first hits of a periodic point set, then
relate the grounded Laplacian gap to capacity density. It would improve
the composition and covariance control available for the earlier local
point map. Such an optimal deterministic flow energy, however, is still
an upper majorant for the Ising error, not a necessary information cost
for all nonlinear records. That logical gap prompted the present change
of direction. No uncompleted periodic-capacity theorem is certified by
this file; the concrete candidate and its unproved extensions are kept
in the separate [attempt record](../msg/capacity-attempts-batch-08.md).

Several tempting conclusions remain unsupported:

1. A positive upper bound on query Fisher information does not prove its
   sharpness at a fixed number of queries. CR41 is a sufficient upper
   construction with a diverging factor, not an iff theorem.
2. No bound here controls every nonlinear function of the entire
   infinite periodic record with a finite cost. Its global query count
   is infinite. A spatially weighted finite-cost variant would need an
   additional summability estimate in CR10.
3. A small observed physical-source response can be caused by losing
   the source itself. CR30--CR33 must be checked before interpreting
   such smallness as a fixed-point mechanism.
4. Positive-field matrix covariance domination is not used. CR2 is an
   entrywise bound, and each source direction is charged through its
   absolute response envelope.
5. The finite-query cost depends on the original \(\chi_L\). It leaves
   its power, amplitude, possible slow factors, and long-scale drift
   unchanged.

The root AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely; AGENTS2.md was not read.
Only the two assigned new files in this unit were written. No staging,
commit, peer-unit mutation, or mathematical program was performed.

The complete HG07 proof and its complete nonauthor review, and the
complete SP07 proof and its complete nonauthor review, were read for the
initial construction and CR41. RE07 Sections 1--2, its positive-source
lower-information and physical-path passages, and its whole Section 10
were read, together with the corresponding review passages. The complete
FB07 contribution and its complete nonauthor review were read for the
opposite-sign testing antecedent. The source convention and reference
comparison in amplitude-mechanism.md were checked directly. The new
finite-block convolution proof, pinned response, stopping-time chain,
Fisher martingale, and source-path budget are displayed above; no
unread portion of those predecessors is an additional premise.

The primary DSS version 3 PDF was inspected at model (1.1),
Theorem 1.1, Corollary 1.3, the boundary-field paragraph and Remark 1.4,
and the complete Section 3 deduction of Corollary 1.3. Its full
two-parameter induction is cited published input, not a new independent
proof by this branch. Only its arbitrary-real-field finite covariance
inequality is used; its high-temperature mixing conclusion is not used
at criticality.

For Galicza--Pete, the retrieved unversioned PDF explicitly returned
version 2 dated 20 June 2025. Definitions 1.1--1.4, the relevant
introduction, the complete Lemma 3.1 and Proposition 3.2 proofs,
Corollary 3.3, and the beginning of Section 6.3 through Proposition
6.2's statement and initial proof were inspected. No incomplete FK
clue bound from that last section is adopted. A version-3 HTML request
failed; no nonexistent version or unread theorem is treated as evidence.
The finite reconstruction precedent is credited without assuming its
finite transitive model equals the original infinite critical source
experiment.

Root independently proposed the same adaptive-query mechanism while
capacity08 was developing it, supplied the source-weighted entropy chain
and a Gaussian positive-definiteness alternative for the uniform spatial
response, and helped set the exact recovery boundary. Capacity08
developed the finite-block proof of CR19--CR23 and wrote the complete
pinning, martingale, real-scale, and testing arguments. This is joint
authorship, not independent verification. A different agent must review
the whole frozen manuscript before acceptance.

**New mathematical programs executed: zero. Old checker reruns: zero.**
The work is analytic. The missing next estimate must retain a nontrivial
critical magnetic experiment while controlling its actual physical-scale
evolution; an undersampled record cannot supply that control.
