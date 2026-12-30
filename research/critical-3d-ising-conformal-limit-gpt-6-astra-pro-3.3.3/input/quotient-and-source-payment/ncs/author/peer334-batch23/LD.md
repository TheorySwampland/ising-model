# Low-dimensional allocation observation: uniform source signal and the exact covariance gap

Unit: Ising 3.3.6. Developer: energy contributor. Complete nonparticipant review: **PASS** for LD1–LD22 and their full stated scopes. This is a new manuscript after the frozen directional-Laplace batch; it does not modify that batch.

A single logistic observation of the source-aligned allocation statistic distinguishes the two original forced sources by a uniform positive multiple of \(\sqrt A\). Its observed common-mode variance is exactly zero. Nevertheless this does not yet lower-bound the original fourth deficit: the entire remaining issue is the sign of one explicitly identified posterior source covariance. A two-bit argument and a finite pinning construction inside the actual critical cubic allocation show that general preservation of the posterior lattice condition cannot supply that sign. This is a failure of a proposed proof mechanism, not a counterexample to the desired source-covariance inequality.

## 1. Actual source and reviewed directional input

Use the same finite free zero-field ferromagnetic Ising model and original independent replicas \(\sigma,\tau\) as in the reviewed [allocation theorem](../../../../allocation-variance/mp/author/sources/query-bridge.md). For a nonzero nonnegative source \(w\), put

\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=EX^2,\quad q_x=\sigma_x\tau_x,
\]

and retain the original functions

\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,\quad
\delta=1-E(fg).
\tag{LD1}
\]

Thus \(Em=Ef=Eg=1\), \(Ed=0\), \(m\) and \(fg\) are even under \(q\mapsto-q\), and \(d\) is odd. The actual allocation law \(\mu\) satisfies the lattice condition; \(f\) is increasing, \(g\) decreasing, and hence \(d\) increasing. These source identities, monotonicities and their actual critical versions are retained reviewed inputs. All new observations below are stochastic kernels applied to this same \(q\), with independent observation randomness. No new mark distribution or vacuum current is introduced.

Fix finite \(I\), nonnegative strengths \(u_i\), and

\[
G_{ij}=E\sigma_i\sigma_j,\quad
s_i=\frac{(EX\sigma_i)^2}{C},\quad
M=D_u(G\circ G)D_u,\quad \|M\|_{op}\leq1,
\quad A=\sum_i u_i^2s_i^2>0.
\tag{LD2}
\]

Take the source-aligned direction and statistic

\[
v_i=\frac{u_is_i}{\sqrt A},\qquad
T=\sum_i u_iv_iq_i=\sum_i a_iq_i,\qquad a_i=u_iv_i\geq0.
\tag{LD3}
\]

Then \(\|v\|=1\), \(T\) is increasing and odd, and \(E(dT)=\sqrt A\).
The reviewed [directional Laplace theorem](../sources/allocation-directional-laplace.md), canonical SHA-256 `8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36`, supplies its coefficientwise Gaussian comparison, not merely a pointwise bound for an exponential function. The required third coefficient is

\[
0\leq E(dT^3)\leq9\sqrt A.
\tag{LD4}
\]

Here is the explicit extraction, to fix its normalization. In the notation of DL12–DL17, \(B\succeq0\), \(\operatorname{Tr}B^2\leq1\), \(\|B\|_{op}\leq1\), and \(e^TBe\leq\sqrt A\). The coefficient of \(\theta^3\) in the Gaussian odd comparator is
\(e^TB^3e+\tfrac12\operatorname{Tr}(B^2)e^TBe\).
Multiplying by \(3!\) gives
\(6e^TB^3e+3\operatorname{Tr}(B^2)e^TBe\leq9\sqrt A\).
The coefficientwise current/Wick comparison proves (LD4). This extraction would not follow just by comparing two analytic functions at positive arguments and assuming their individual coefficients are ordered; the reviewed coefficientwise statement is the input.

## 2. A bounded monotone binary channel with exact source output

For \(\theta\geq0\), let \(Y\in\{+1,-1\}\) have the logistic kernel

\[
K_\theta(y\mid q)
=\frac{e^{y\theta T(q)}}{2\cosh(\theta T(q))}
=\frac{1+y\tanh(\theta T(q))}{2}.
\tag{LD5}
\]

The base outputs have probability \(1/2\), by global allocation flip. Put
\(b_\theta=E[d\tanh(\theta T)]\). Odd/even parity gives exactly

\[
E(m\mid Y=y)=1,\quad
E(d\mid Y=y)=yb_\theta,\quad
E(f\mid Y=y)=1+yb_\theta,\quad
E(g\mid Y=y)=1-yb_\theta.
\tag{LD6}
\]

Thus, under the original forced-source laws \(f\mu\) and \(g\mu\),

\[
P_f(Y=+)=\frac{1+b_\theta}{2},\qquad
P_g(Y=+)=\frac{1-b_\theta}{2}.
\tag{LD7}
\]

The total variation distance between those two actual output laws is \(|b_\theta|\), and the chi-square divergence of either one from the balanced base output is \(b_\theta^2\). In particular the observation does not detect the unforced source \(m\mu\): its output law is exactly the base output law. This is a statement about a coarse observation, not equality of the full source laws.

## 3. A uniform lower bound for the logistic source signal

The monotonicity input supplies a useful tail representation without assuming that the conditional expectation of \(d\) at a level set of \(T\) is increasing. For \(s\geq0\), define

\[
B(s)=E[d\,\mathbf1_{\{T>s\}}].
\]

Since \(d\) and the threshold indicator are increasing and \(Ed=0\), original allocation FKG gives \(B(s)\geq0\). For an absolutely continuous odd function \(H\) with \(H(0)=0\), joint symmetry of \((d,T)\) gives

\[
E[dH(T)]=2\int_0^\infty H'(s)B(s)\,ds
\tag{LD8}
\]

whenever the expression is integrable. At finite \(I\), \(T\) is bounded, so all uses here are immediate. To verify the identity, write
\(H(T)=\int_0^\infty H'(s)(\mathbf1_{\{T>s\}}-\mathbf1_{\{T<-s\}})\,ds\)
and use the global-flip identity for the second term. Atoms of \(T\) do not affect the Lebesgue integral.

The elementary bound \(\operatorname{sech}^2x=1-\tanh^2x\geq1-x^2\), multiplied by \(B(s)\geq0\), yields

\[
\begin{aligned}
b_\theta
&=2\theta\int_0^\infty\operatorname{sech}^2(\theta s)B(s)\,ds\\
&\geq\theta E(dT)-\frac{\theta^3}{3}E(dT^3)\\
&\geq\theta(1-3\theta^2)\sqrt A.
\end{aligned}
\tag{LD9}
\]

The first inequality is valid for every \(\theta\geq0\); the displayed lower bound is useful when \(\theta<1/\sqrt3\). It uses a nonnegative tail integral rather than the unsupported pointwise assumption \(dT\geq0\).

At the fixed value \(\theta=1/3\),

\[
\boxed{\quad
b_{1/3}\geq\frac29\sqrt A,\qquad
\|\operatorname{Law}_f(Y)-\operatorname{Law}_g(Y)\|_{TV}
\geq\frac29\sqrt A,\qquad
\chi^2(\operatorname{Law}_f(Y)\Vert\operatorname{Law}(Y))
\geq\frac4{81}A.
\quad}
\tag{LD10}
\]

These bounds have no source-volume or observation-dimension loss under (LD2). The bounded binary kernel is legitimate at all configurations, unlike an unnormalized exponential tilt interpreted as an event probability.

## 4. The exact unpaid source-covariance term

Although the observed common mode is constant, the physical deficit cannot be inferred from (LD10) by simply discarding all unobserved variables. Since \(fg\) is even and \(\tanh(\theta T)\) is odd,

\[
E(fg\mid Y=y)=E(fg)=1-\delta.
\]

Using (LD6) gives, for each of the two outputs separately,

\[
\boxed{\quad
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta.
\quad}
\tag{LD11}
\]

Equivalently the observed product deficit is

\[
1-E[E(f\mid Y)E(g\mid Y)]=b_\theta^2,
\qquad
\delta=b_\theta^2-\operatorname{Cov}(f,g\mid Y=+).
\tag{LD12}
\]

Consequently the desired conversion \(\delta\geq b_\theta^2\) is exactly the statement that the specific original source functions remain nonpositively correlated in this logistic posterior. It has not been proved here. If it held at \(\theta=1/3\), (LD10) would give \(\delta\geq4A/81\); that conditional implication is not asserted as a theorem.

The next two sections prove that general posterior lattice-condition preservation cannot be used to justify the required covariance sign. They do not show that the particular covariance in (LD11) is positive, and they supply no counterexample to \(\delta\geq b_\theta^2\).

## 5. Two-bit obstruction to monotone binary preservation

Let \(Q_1,Q_2\in\{-1,+1\}\) be independent, with both values having strictly positive probability at each coordinate. Consider any binary kernel \(P(Y=1\mid Q)=p(Q_1,Q_2)\), with \(p\) coordinatewise nondecreasing. Assume each coordinate has a strict effect in at least one of the two other-coordinate states. These assumptions imply \(0<r:=EY<1\) and
\(c_i:=\operatorname{Cov}(Q_i,p(Q))>0\).

The posterior mean contrast is

\[
E(Q_i\mid Y=1)-E(Q_i\mid Y=0)
=\frac{c_i}{r(1-r)}.
\]

Total covariance and the independent prior therefore give the exact identity

\[
\boxed{\quad
r\operatorname{Cov}(Q_1,Q_2\mid Y=1)
+(1-r)\operatorname{Cov}(Q_1,Q_2\mid Y=0)
=-\frac{c_1c_2}{r(1-r)}<0.
\quad}
\tag{LD13}
\]

At least one output posterior has a negative covariance between increasing coordinate functions. It is not associated and does not satisfy the lattice condition. Thus a monotone binary observation that genuinely uses both independent coordinates cannot preserve association in both outputs. This conclusion does not assume differentiability of \(p\) or strict positivity of every likelihood; deterministic thresholds are included when both coordinates affect the outcome.

There is a sharper face test for common smooth scalar channels. Let
\(T=t_0+aQ_1+bQ_2\), \(a,b>0\), and suppose a positive output likelihood has form

\[
K_y(T)=h_y\exp\{\eta_y T-\Psi(T)\},\qquad h_y>0,
\tag{LD14}
\]

where \(\Psi''>0\) throughout the face interval. Its log-lattice cross difference equals

\[
\begin{aligned}
&\log K_y(t_0+a+b)+\log K_y(t_0-a-b)\\
&\qquad-\log K_y(t_0+a-b)-\log K_y(t_0-a+b)\\
&=-\int_{-a}^a\!\int_{-b}^b\Psi''(t_0+s+r)\,dr\,ds<0.
\end{aligned}
\tag{LD15}
\]

The independent prior has zero log-lattice cross difference, so the posterior has the same strictly negative sign for every such output. Equivalently, if \(W_{\varepsilon,\eta}\) are its four unnormalized positive weights,

\[
\operatorname{Cov}(Q_1,Q_2\mid Y=y)
=\frac{4(W_{++}W_{--}-W_{+-}W_{-+})}
{(\sum_{\varepsilon,\eta}W_{\varepsilon,\eta})^2}<0.
\tag{LD16}
\]

For logistic observation, \(\Psi(T)=\log(2\cosh(\theta T))\), whose second derivative is strictly positive when \(\theta>0\). For a scalar Poisson count with mean \(\lambda e^{\theta T}\), \(\lambda>0\), its likelihood has \(\Psi(T)=\lambda e^{\theta T}\) and the same strict obstruction for every count when \(\theta\ne0\). These are actual normalized channels; their common normalizing term is what introduces the negative cross difference.

A hidden independent random threshold yields a binary kernel \(p(T)\) equal to the threshold distribution function. Whenever it has a strict effect in both coordinates on the face, (LD13) applies, even without a density for the threshold distribution. Revealing the threshold as well does not automatically preserve the lattice condition: its nontrivial level-set truncations must themselves pass the face test. Conditioning on an increasing statistic is not enough. The one-coordinate exceptions are not ruled out.

## 6. Independent two-center faces in the actual critical cubic allocation

The preceding obstruction is not restricted to an artificial product prior. Consider the actual critical free Ising state on \(\mathbb Z^3\), with two original independent replicas and allocation \(q\). Let \(x,y\) be vertices at graph distance at least five. Write
\(B_r(z)=\{v:|v-z|_1\leq r\}\), and use the fixed checkerboard pattern
\(\chi_v=(-1)^{v_1+v_2+v_3}\).

For a finite observation set \(I\) containing \(x,y\), condition the finite event

\[
\mathcal E:\quad q_v=\chi_v
\quad\hbox{for all }v\in
\big(B_2(x)\cup B_2(y)\cup I\big)\setminus\{x,y\}.
\tag{LD17}
\]

This event has positive probability in the actual critical state. Indeed the finite-temperature single-spin finite-energy bound is uniform under exterior spins; for any fixed finite set it gives a positive lower bound for each specified pattern of the second replica conditional on the first. Applying it to the required product pattern proves a volume-independent positive lower bound for \(P(\mathcal E)\). No infinite checkerboard configuration is conditioned on.

The exact conditional distribution of the two remaining centers is a product. To prove this, first work in a free finite box containing the indicated balls and the finite observation set. For fixed full allocation, the original two-replica change of variables gives

\[
\mu_\Lambda(q)\propto Z^{\rm spin}_{H(q),2\beta_c},
\qquad H(q)=\{uv:q_u=q_v\}.
\tag{LD18}
\]

Take \(S_x=B_1(x)\), and similarly \(S_y\). Under (LD17), every edge from \(S_x\) to its complement has opposite pinned allocation values: it joins a distance-one neighbor to a distance-two vertex. Thus no such edge belongs to \(H(q)\), for either value of the center. The same holds for \(S_y\). The two stars are disjoint, and the rest of the agreement graph is independent of the two center values.

If \(q_x=\chi_x\), the agreement graph on the seven vertices of \(S_x\) has no edges, with spin partition function \(2^7\). If \(q_x=-\chi_x\), all six center-neighbor edges are present and form a tree, with partition function \(2^7\cosh(2\beta_c)^6\). Hence, writing \(R_* =\cosh(2\beta_c)^6\),

\[
\boxed{\quad
\operatorname{Law}(q_x,q_y\mid\mathcal E)
=\operatorname{Law}(q_x\mid\mathcal E)\otimes
\operatorname{Law}(q_y\mid\mathcal E),
\qquad
P(q_z=-\chi_z\mid\mathcal E)=\frac{R_*}{1+R_*},\ z=x,y.
\quad}
\tag{LD19}
\]

The factorization holds before summing the other allocation variables, since the two star factors have no dependence on them. Summing those variables preserves it. The remaining pins from \(I\) only constrain that remaining graph and do not alter the two factors.

The finite-box formula is identical in every larger box. Both its conditioning event and its center events are finite cylinders. Local convergence to the actual critical state, together with the positive denominator already proved, passes (LD19) exactly. This proves an actual conditional two-center statement without an infinite agreement-domain disintegration or any assumed uniqueness of a quenched state.

Suppose now that \(a_x,a_y>0\) in the statistic \(T\), so on \(\mathcal E\)
\(T=t_0+a_xq_x+a_yq_y\), with all other observed coordinates fixed. The two bits have a full-support product law by (LD19). The logistic posterior, or each scalar Poisson posterior in (LD14), then has strictly negative center covariance after the finite pins, by (LD15)–(LD16). For a general monotone binary kernel with a strict effect from each center on this pinned face, at least one output has the same negative-covariance conclusion by (LD13).

If the full posterior allocation measure satisfied the lattice condition, its finite marginals and their fixed-coordinate conditionals would satisfy that condition and be associated. The negative conditional covariance contradicts this. Thus these posteriors do not preserve the lattice condition of the actual critical allocation. This statement is stronger than a product-graph example, but narrower than claiming that every unpinned posterior is nonassociated: negative covariance after pins alone does not establish that latter claim.

In particular, it does not establish that the special original \(f,g\) have positive covariance in the unpinned posterior. The sign required in (LD11) remains unresolved. Generic monotonicity and preservation of the lattice condition cannot provide it, because that preservation has now been disproved on an explicit positive-probability finite pin event.

## 7. The exact cost of a one-coordinate sparse alternative

There is a simple sparse channel that does preserve the posterior lattice condition. Sample \(J\in I\) independently of the allocation with probabilities \(\pi_i\), observe \(J\), and then sample

\[
P(Y=y\mid q,J=i)=\frac{1+\lambda yq_i}{2},
\qquad 0\leq\lambda\leq1.
\tag{LD20}
\]

At \(\lambda<1\) its posterior is a single-coordinate external-field tilt; at \(\lambda=1\) it is a coordinate pin. Therefore the actual posterior remains FKG. The original source contractions give

\[
E(m\mid J=i,Y=y)=1,\qquad
E(d\mid J=i,Y=y)=\lambda y s_i,
\]

and consequently

\[
\boxed{\quad
1-E[E(f\mid J,Y)E(g\mid J,Y)]
=\lambda^2\sum_i\pi_i s_i^2\leq\delta.
\quad}
\tag{LD21}
\]

This is the reviewed one-coordinate source response, averaged over an independently chosen coordinate, rather than a new general multi-query lower bound. Its optimum over \(\pi\) and \(\lambda\) is only \(\max_i s_i^2\). For the natural choice \(\pi_i=u_i^2/\sum_j u_j^2\), it equals

\[
\lambda^2\frac{A}{\sum_j u_j^2}.
\tag{LD22}
\]

Thus this one-coordinate sparsification loses precisely the displayed sampling normalization; the operator condition alone does not bound \(\sum_j u_j^2\) uniformly in window size. No statement here rules out a more effective multi-coordinate policy.

If the independently selected index is hidden, the odd mean becomes \(\lambda Y\sum_i\pi_i s_i\), the common mean remains one, and the observed deficit becomes \(\lambda^2(\sum_i\pi_i s_i)^2\). It is at most (LD21) by Jensen, so this particular coarsening also remains a valid physical lower certificate. Its posterior need not retain the lattice condition. The validity here follows from the exact fine-record formula and the constant common mode at both resolutions, not from a general rule that coarsening preserves FKG or always decreases an observed product deficit.

## 8. Actual critical source scope and unresolved conversion

The logistic kernel uses only finite \(I\). At a finite-support source, (LD6), (LD7) and (LD11) are direct two-replica moment identities. The monotonicity needed for the tail proof is the already reviewed actual complete-allocation source monotonicity, and (LD4) is covered by the reviewed directional theorem at criticality. Thus (LD8)–(LD12) hold directly in the actual critical state, not only as finite-volume formal expressions. The finite-pin lattice obstruction was separately passed to that state in Section 6.

For a fixed nonnegative \(\ell^1\) source, retain a fixed positive portion while truncating the source support. Original spin sums and their squares converge uniformly; the variance denominator stays bounded below; conditional expectation gives uniform convergence of \(m,d,f,g\). At finite \(I\), the source correlations and \(A\) converge. Strengths \(u\) selected for the final source are held fixed, so the matrix condition is unchanged. When final \(A>0\), the aligned vectors and their bounded statistics converge uniformly on the finite allocation cube. All logistic expectations and inequalities above therefore pass. Equivalently one may apply the completed summable-source directional theorem directly.

There is no scale-uniform source-restoration rate asserted. The signal constant \(2/9\) and its square \(4/81\) are uniform under the explicit operator condition, but the source-covariance sign needed for the physical deficit is still missing. No extra current or changed mark law has been used to absorb that gap.

Completed results are the uniform bounded-channel source signal, its exact output variances and conditional covariance remainder, the two-bit monotone-channel obstruction, the critical finite-pin product-face construction, and the exact one-coordinate sparse observation cost. The next possible physical bridge is a proof of the specific sign or an adequate upper bound in (LD11) for the original sources, or a different legal observation whose residual is controlled. The failure of posterior log-supermodularity supplies no counterexample to that source-specific sign.

## 9. Provenance and review status

The directional theorem and its coefficientwise comparison are a separately developed and independently reviewed input; their full proof is not redeveloped here. The original allocation source, lattice condition and monotonicity come from the reviewed unit source theorem. The new logistic tail argument, source-output identities, two-bit obstruction and actual critical pin construction were developed by the energy contributor after those inputs froze. The coordinator received development reports but supplied no seed proof for this manuscript. The intended endpoint reviewer did not participate in its development.

The endpoint contributor completed the [full nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/low-dimensional-allocation-observation-review.md), independently reconstructing LD1–LD22, the actual critical finite-pin argument, the source signal and exact covariance remainder, and the fixed summable-source passage. Verdict: **PASS**. The submitted mathematical freeze was `9f545af6fea16ad4ffdf6161dd0849374e619deff11dfe8662d0d58acd91a994`. Three missing LaTeX spacing-command backslashes were repaired, and the generic binary-kernel statement was clarified to require its strict effects on the tested pinned face. These changes were checked at clarified mathematical freeze `91523b7c465b4c055934470dee02c338ed86be72a258c5107b9921a676761809`; no mathematical formula or logistic/Poisson conclusion changed. Later header and closing review-status edits are metadata only.

No numerical experiment is used: all channel and finite-star calculations are exact. The Gaussian scalar-normalizer difficulty is not reexamined; the present obstruction is proved for logistic, monotone binary/random-threshold, and scalar Poisson channels. No positive scale-independent fourth deficit or conformal scaling limit is claimed.
