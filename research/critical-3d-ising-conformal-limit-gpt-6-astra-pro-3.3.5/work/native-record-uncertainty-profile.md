# A weighted uncertainty profile for the original native record

2026-10-08 UTC. Ising 3.3.5, batch 20. Authors: root and concurrency_audit.
This new manuscript awaits complete nonauthor review. The published input
checkpoint is f947a5041cab0eba0b5badb1c9fd8c1643704978. No old proof is edited.
The original non-Gaussian conformal full-limit problem remains open.

Root proposed extending NE's entropy bound to logarithmically larger times,
the entropy-kernel integral and a checkerboard-genie recovery argument.
Concurrency_audit independently checked those calculations and developed
the two-sided weighted entropy and optimal-recovery profiles, including
the matching elementary decoder. Both authors contributed to this proof.
Scalar Gaussian classification and high-SNR entropy asymptotics are classical;
no claim of first discovery is made for those channel facts.

## 1. Quantities and the two profile theorems

First fix the original critical free Ising state on \(\mathbb Z^3\).
Only spin-flip symmetry, the nearest-neighbour Gibbs specification and the
finite bound \(H_0=6\beta_c\) on a one-site field are used in this section.
Take deterministic rates \(q_i\ge0\), with \(\sum_iq_i<\infty\), and
\[
 Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t),\qquad
 \mathcal G_T=\sigma(Y_i(t):i\in\mathbb Z^3,\ 0\le t\le T).
 \tag{UP1}
\]
Metadata \(U\), including a finite set \(A=A(U)\), is independent of the
entire fresh spin/noise sample. Work first at \(U=u\), so \(A\) is fixed.
For averaged finite entropy assume \(E|A|<\infty\). Set
\[
 g(v)=\frac{e^{-v/2}}{\sqrt{1+v}},\qquad
 \Gamma_u(T)=\sum_{i\in A(u)}g(Tq_i),\qquad
 \overline\Gamma(T)=E_U\Gamma_U(T).
 \tag{UP2}
\]
Let \(H_u(T)\) be the conditional Shannon entropy of this finite pattern
given all observations, averaged over those observations conditional on
\(U=u\). Entropy is in nats. There are fixed \(0<c<C<\infty\), depending
only on \(H_0\), such that, for every finite \(T\ge0\),
\[
 c\Gamma_u(T)\le H_u(T)\le C\Gamma_u(T),\qquad
 c\overline\Gamma(T)\le H(\sigma_A\mid\mathcal G_T,U)
                         \le C\overline\Gamma(T).
 \tag{UP3}
\]
The inequalities hold for almost every \(u\), including \(A=\varnothing\).
The constants do not depend on the geometry, time or observation output.

Define the average optimal exact-pattern guessing probability precisely by
\[
 P_{\rm succ}(T\mid u)=
 E\!\left[\max_{\eta\in\{-1,1\}^{A(u)}}
 P(\sigma_{A(u)}=\eta\mid\mathcal G_T,U=u)\,\middle|\,U=u\right].
\]
This is a Bayes probability averaged over observations, not a worst-output
posterior bound. Possibly changing \(c,C\), the same profile satisfies
\[
 e^{-C\Gamma_u(T)}\le P_{\rm succ}(T\mid u)
                    \le e^{-c\Gamma_u(T)},\qquad
 1-P_{\rm succ}(T\mid u)\le \min\{1,C\Gamma_u(T)\}.
 \tag{UP4}
\]
Thus \(\Gamma_u\to0\) suffices for exact recovery, whereas
\(\Gamma_u\to\infty\) forces its conditional failure probability to one.
These are statements about a specified weighted profile, not a universal
scale threshold deduced from the number of sites alone.
For rates supported on a plane, every off-plane site of \(A\) contributes
\(g(0)=1\) forever; UP3–4 retain its entropy and recovery obstruction.
No geometric lower bound on the number of such sites is asserted here.

## 2. The scalar channel, including its exact asymptotic constants

Give a spin \(X\in\{-1,1\}\) the prior
\(\pi_h(X=x)=e^{hx}/(2\cosh h)\), \(|h|\le H_0\), and observe
\(Z_v=\sqrt v X+N\), with an independent standard Gaussian \(N\).
Write
\[
 f_h(v)=H(X\mid Z_v),\qquad r_h(v)=\inf_{\widehat X}P(\widehat X\ne X).
 \tag{UP5}
\]
At \(v=0\), these are \(h_2(\pi_h(+))\) and \(\min_x\pi_h(x)\).
For \(v>0\), the posterior field \(L=h+\sqrt v Z_v\) has density
\[
 p_{h,v}(\ell)=
 \frac{\cosh\ell}{\cosh h\,\sqrt{2\pi v}}\,
 e^{-v/2-(\ell-h)^2/(2v)}.
 \tag{UP6}
\]
Indeed, expand the two Gaussian densities centered at \(h\pm v\)
and multiply by their prior probabilities. Put
\[
 b(\ell)=h_2\!\left(\frac{1+\tanh\ell}{2}\right)
         =\log(2\cosh\ell)-\ell\tanh\ell,\quad
 k(\ell)=\cosh\ell\,b(\ell).
\]
Then the exact integral formula is
\[
 f_h(v)=
 \frac{e^{-v/2}}{\cosh h\,\sqrt{2\pi v}}
 \int_{\mathbb R}k(\ell)e^{-(\ell-h)^2/(2v)}\,d\ell .
 \tag{UP7}
\]
The function \(k\) is positive, even, and bounded by
\(C(1+|\ell|)e^{-|\ell|}\); hence all its polynomial moments are finite.
Since \(b'(\ell)=-\ell\operatorname{sech}^2\ell\), two integrations
by parts, with vanishing boundary terms, give
\[
 \int k(\ell)\,d\ell
 =\int\ell\sinh\ell\,\operatorname{sech}^2\ell\,d\ell
 =\int\operatorname{sech}\ell\,d\ell=\pi.
 \tag{UP8}
\]
The final integral follows, for example, by the substitution \(x=e^\ell\).
Moreover \(0\le1-e^{-x}\le x\) and the finite second moment of \(k\)
bound the error in the integral in UP7 by \(C_{H_0}/v\), uniformly in
\(|h|\le H_0\). Consequently
\[
 f_h(v)=\sqrt{\pi/2}\operatorname{sech}h\,
                v^{-1/2}e^{-v/2}\,[1+O_{H_0}(v^{-1})].
 \tag{UP9}
\]

The optimal one-spin classifier uses the sign of its posterior field:
\[
 r_h(v)=\frac{
 e^h\Phi(-\sqrt v-h/\sqrt v)+
 e^{-h}\Phi(-\sqrt v+h/\sqrt v)}{2\cosh h}
 =\frac{\operatorname{sech}h}{\sqrt{2\pi v}}e^{-v/2}
       [1+O_{H_0}(v^{-1})].
 \tag{UP10}
\]
Here \(\Phi\) is the standard normal distribution function. The uniform
expansion follows from
\(x\phi(x)/(1+x^2)\le\Phi(-x)\le\phi(x)/x\), \(x>0\),
with \(x=\sqrt v\pm h/\sqrt v\) once \(v\) is sufficiently large.
These elementary bounds follow by integration by parts in the Gaussian
tail. The factors \(e^{\pm h}\) cancel the \(e^{\mp h}\) in the two tails.
In particular \(f_h(v)/r_h(v)\to\pi\), uniformly for bounded \(h\).

For use at all times, the scalar statements imply the uniform bounds
\[
 c_{H_0}g(v)\le f_h(v)\le C_{H_0}g(v),\qquad
 c_{H_0}g(v)\le r_h(v)\le C_{H_0}g(v),\quad v\ge0.
 \tag{UP11}
\]
Here is a direct argument that also pays the small-\(v\) range.
The entropy density
\(\Psi(x,y)=(x+y)\log(x+y)-x\log x-y\log y\)
is homogeneous of degree one and increasing in each positive argument;
the error density \(\min(x,y)\) has the same two properties.
Relative to the fair prior, both prior probabilities lie between the
fixed factors \(\alpha=e^{-H_0}/\cosh H_0\) and
\(\beta=e^{H_0}/\cosh H_0\). Integrating the two densities gives
\[
 \alpha f_0(v)\le f_h(v)\le\beta f_0(v),\qquad
 \alpha r_0(v)\le r_h(v)\le\beta r_0(v).
 \tag{UP12}
\]
For \(v\ge1\), UP7 with \(h=0\), its full integral \(\pi\), and its
integral over \([-1,1]\) show \(f_0(v)\asymp g(v)\).
For \(0\le v\le1\), on \(|N|\le1\) the fair posterior field
\(vX+\sqrt vN\) has absolute value at most two; its entropy is uniformly
positive. Its entropy is always at most \(\log2\), and \(g(v)\) is
bounded above and below on this interval.
Likewise \(r_0(v)=\Phi(-\sqrt v)\asymp g(v)\): for a lower bound
integrate its Gaussian tail over
\([\sqrt v,\sqrt v+(1+v)^{-1/2}]\); the exponent changes by at most
\(3/2\). The preceding tail upper bound handles \(v\ge1\), and
\(r_0(v)\le1/2\) handles \(v\le1\). This proves UP11 also at zero.

## 3. Entropy for an arbitrary independent finite hard record

Fix \(U=u\). The conditional entropy chain rule, followed by further
conditioning each term on every other original spin, gives
\[
 H_u(T)\ge\sum_{i\in A(u)}
 H(\sigma_i\mid\mathcal G_T,\sigma_{i^c},U=u).
 \tag{UP13}
\]
Each entropy on the right is averaged over its conditioning variables.
Given \(\sigma_{i^c}\), the one-spin Gibbs prior has field
\(h_i^0=\beta_c\sum_{j\sim i}\sigma_j\), with \(|h_i^0|\le H_0\).
All other Gaussian coordinate drifts are then fixed, and their independent
noises carry no further information about \(\sigma_i\).
The site's path likelihood is
\(\exp(\sqrt{q_i}\sigma_iY_i(T)-Tq_i/2)\); thus its endpoint is sufficient.
The remaining conditional entropy is exactly the average of
\(f_{h_i^0}(Tq_i)\) over the original outside spins.
UP11 yields the lower bound in UP3. At \(q_i=0\) or \(T=0\), there is
no local observation, and the same statement uses \(f_{h_i^0}(0)\).

For the opposite direction, subadditivity and discarding all observations
except the site's own path yield
\[
 H_u(T)\le\sum_{i\in A(u)}H(\sigma_i\mid Y_i|_{[0,T]},U=u)
           =\sum_{i\in A(u)}f_0(Tq_i).
 \tag{UP14}
\]
The equality uses spin-flip symmetry and independence of \(U\).
Now apply UP11 and average over \(u\), proving all of UP3.
No noise event is declared independent after conditioning on the observed
outputs. Both channel computations take place in the original generating
law after fixing outside spins. No independence of the spins in \(A\)
is assumed for this entropy argument.

## 4. Exact pattern recovery and the weighted checkerboard argument

Fix \(u,T\), and split \(A(u)\) according to the two parities of
\(\mathbb Z^3\). Choose the parity subset \(I\) with the larger sum of
\(g(Tq_i)\); its weight is at least \(\Gamma_u(T)/2\).
Reveal all spins in \(I^c\) to a genie-assisted decoder. This includes
the part of the desired pattern outside \(I\).
The finite-set Gibbs specification factorizes over \(I\), because
there are no nearest-neighbour edges within it. Conditional on the
revealed outside configuration, its spins have independent priors
\(\pi_{h_i^0}\), with \(|h_i^0|\le H_0\).
Their Gaussian channels are independent too; observations outside
\(I\) add only noises independent of the remaining spins.
Thus the optimal genie success, conditional on those outside spins
and averaged over the observations, is exactly
\(\prod_{i\in I}(1-r_{h_i^0}(Tq_i))\).
Giving a decoder information cannot decrease its average optimal success.
UP11 and \(1-x\le e^{-x}\) therefore give
\[
 P_{\rm succ}(T\mid u)
 \le E_{\sigma_{I^c}}\prod_{i\in I}(1-r_{h_i^0}(Tq_i))
 \le e^{-c\sum_{i\in I}g(Tq_i)}
 \le e^{-c\Gamma_u(T)/2}.
 \tag{UP15}
\]
No independent-site description of the original unconditioned Ising law
was used: conditional independence is supplied only by this explicit genie.

For a matching lower bound, simply guess \(\sigma_i\) from the sign
of \(Y_i(T)\), separately for \(i\in A\). When \(Tq_i>0\), its error
probability, conditional even on the whole spin configuration, is
\(r_0(Tq_i)\). These errors are independent because the noises are.
For \(Tq_i=0\), use an independent fair guess at that site, giving
the same error \(r_0(0)=1/2\). A randomized decoder's average performance
is a lower bound for the optimal Bayes performance. Hence
\[
 P_{\rm succ}(T\mid u)\ge
 \prod_{i\in A(u)}(1-r_0(Tq_i))
 \ge\exp\{-2\sum_{i\in A(u)}r_0(Tq_i)\}
 \ge e^{-C\Gamma_u(T)}.
 \tag{UP16}
\]
The middle inequality uses \(r_0\le1/2\) and
\(\log(1-x)\ge-2x\) on that interval. The union bound for the same
decoder gives the failure bound in UP4. Empty products equal one.
This proves the full conditional profile at \(T=0\) as well.

## 5. Original native law and logarithmic observation times

Now take exactly NE1–3: the complete Gaussian source \(w_i\), variance
\(V_R\), \(\lambda_R=E[X_R\sigma_0]\), \(q_i=w_i/\lambda_R>0\),
normalized target \(F=X_R/\sqrt{V_R}\), original ordered sourced marks
and single-current odd native component \(S\). Fresh spins and all
noises remain independent of this original metadata.
Set \(A_R=S\cap B_{b_0R}\) with the same fixed \(b_0\) as NE.
No loss, capacity, information or intersection reweighting is made.
NE7–8, on its existing single SQ list, supply constants \(\eta,c_1>0\)
and an event \(\mathcal E_R\) measurable in \(U\) such that
\[
 P(\mathcal E_R)\ge\eta,\qquad
 |A_R|\ge c_1R\ \hbox{on }\mathcal E_R,\qquad
 E|A_R|\ge\eta c_1R,\qquad \lambda_R\ge c_0R^{3/2}.
 \tag{UP17}
\]
The event and radial-path mechanism are credited to the earlier NP/PC
inputs through NE; no new path theorem is claimed here.

Since \(0<w_i\le1\) and \(g\) decreases, UP3 and NE13–16 give, for
every fixed \(R\) on this list and every finite \(s>0\), at \(T=\lambda_Rs\),
\[
 \begin{split}
 \int_T^\infty\mathcal T_A(t)\,dt
 &=2H(\sigma_{A_R}\mid\mathcal G_T,U)
   \asymp E\sum_{i\in A_R}g(sw_i)\ \ge cR g(s),\\
 \int_T^\infty\mathcal B_A(t)\,dt&\le4K_0/T,\qquad
 E\sup_{t\ge T}|Z_A(t)|^2\le36K_0/T .
 \end{split}
 \tag{UP18}
\]
The two different integrands and posterior difference are precisely NE3.
The microscopic trace is not identified with the source covariance
discrepancy. The exact entropy identity here uses the original positive
rates and finite pattern; general zero-rate profiles in Sections 1–4
do not imply eventual recovery or this zero-terminal-entropy identity.

For any fixed \(0<\varepsilon<2\), take
\(s_R=(2-\varepsilon)\log R\), for sufficiently large \(R\). Then
\[
 H(\sigma_{A_R}\mid\mathcal G_{\lambda_Rs_R},U)
 \ge c_\varepsilon R^{\varepsilon/2}/\sqrt{\log R}\longrightarrow\infty,
 \quad
 \int_{\lambda_Rs_R}^\infty\mathcal B_A(t)\,dt
       \le\frac{4K_0}{\lambda_Rs_R}\longrightarrow0.
 \tag{UP19}
\]
The supremum tail has the analogous constant \(36K_0\).
Moreover, on the original event \(\mathcal E_R\), UP4 gives uniformly
\[
 P_{\rm succ}(\lambda_Rs_R\mid U)
 \le \exp\{-cR g(s_R)\}\longrightarrow0.
 \tag{UP20}
\]
Thus exact pattern recovery fails with probability tending to one
conditional on this event. Unconditionally the proved failure lower
bound is only \(\eta-o(1)\); the event is not proved to have probability
tending to one.

More generally these divergence and conditional-failure conclusions hold
whenever \(R g(s_R)\to\infty\); vanishing source tails additionally require
\(\lambda_Rs_R\to\infty\). For example, for fixed \(\varepsilon>0\),
\[
 s_R=2\log R-(1+\varepsilon)\log\log R
 \quad\Longrightarrow\quad
 Rg(s_R)\asymp(\log R)^{\varepsilon/2}\longrightarrow\infty .
 \tag{UP21}
\]
This is a rigorously paid lower-side window, not a universal sharp
threshold at \(2\log R\). The actual profile uses all the different
weights \(w_i\) and the actual native inclusion law; the estimate
\(E|A_R|\ge cR\) alone does not determine its vanishing time.
Conversely, UP4 proves recovery if a realized profile tends to zero,
without asserting that this condition has been verified at a particular
native scale.

All calculations first fix \(R,U,T\) and construct the original infinite
observation, as in NE. Only then are metadata averaged and \(R\) varied.
Every \(T=\lambda_Rs_R\) is finite at fixed \(R\); no uniform-in-time
limit is substituted into a theorem proved only for fixed observation
times. None of UP17–21 assumes \(\delta_R\to0\).

## 6. Sources and the remaining boundary

The scalar high-SNR constants are already special cases of
A. Alvarado, F. Brännström, E. Agrell and T. Koch,
*High-SNR Asymptotics of Mutual Information for Discrete Constellations
with Applications to BICM*, IEEE Transactions on Information Theory
60(2), 1061–1076 (2014), DOI
[10.1109/TIT.2013.2291865](https://doi.org/10.1109/TIT.2013.2291865),
[arXiv:1212.6526v4](https://arxiv.org/abs/1212.6526v4).
For the binary constellation \(\{-1,1\}\), its minimum distance is two
and its coefficient \(B_P=2\sqrt{\pi_h(+)\pi_h(-)}=\operatorname{sech}h\).
Their Theorems 1 and 3 give respectively
\(f_h(v)/\Phi(-\sqrt v)\to\pi\operatorname{sech}h\) and
\(r_h(v)/\Phi(-\sqrt v)\to\operatorname{sech}h\).
Thus the leading constants in UP9–10 are prior results, not new binary
channel theorems. The direct proof above pays the bounded-field uniform
error, all-time constants and their use inside a correlated Gibbs law.
Root read the abstract/bibliographic record, PDF model and natural-log
convention, equations (4)–(19), Theorems 1–3 and nearby explanations;
the appendices were not fully reaudited. Concurrency_audit used that
specific source mapping and directly checked the scalar formulas above,
without claiming an additional full-paper reading.

The direct published input is
[NE](native-late-entropy-source-separation.md), 22,431 bytes, SHA256
c5d3187c9ccc389ed6d44b02d894931c7bf576a1986b23da9500dce71ebecd3c,
Git blob abd0191be522147fce6f2a3a04bdc6153f17d2f0.
Sections 1–4, including NE1–17, were directly reread for this manuscript.
NE's completed [nonauthor review](review-native-late-entropy-source-separation.md)
is the published certification; its old author header is historical.
The path law/event, same SQ and fixed-\(R\) construction are adopted through
NE, without claiming a new full reading of every NP/PC ancestor.
[TI](trajectory-information-source-gap.md), Git blob
69ead5d5c282a4921c32fe321ce575aa2533852d, is credited through NE13 for
the finite-hard-record entropy identity; the source-tail estimates are
adopted through NE15–16, which already credit NPG.
The scalar formulas and the finite-set Gibbs/genie steps are proved above.

The new research connection is the all-time weighted uncertainty and
recovery profile for the original independent hard record, and its
actual-critical separation from the source tails out to the stated
logarithmic times. It is stronger than repeating NE's fixed \(T=\lambda_R\)
bound, but supplies no positive Binder amplitude or native macroscopic
source lower bound. It neither selects a small-defect bad-scale sequence
nor proves the original non-Gaussian conformal full limit.
No new numerical or symbolic program was required; all proofs above are
analytic. Old manuscripts, peer files and navigation remain unchanged.
