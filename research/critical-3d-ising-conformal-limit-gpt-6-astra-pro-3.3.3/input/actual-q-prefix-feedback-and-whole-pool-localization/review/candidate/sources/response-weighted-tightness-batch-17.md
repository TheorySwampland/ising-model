# Random actual response budgets and response-weighted truncation

Unit Ising 3.3.8, batch 17. Author: Lacia / /root/audit_scale.
Date: 2026-10-12 UTC. Status: completed author manuscript;
independent nonauthor review pending.
The original non-Gaussian conformal-limit problem remains open.

The preceding [PT] controls the mean outside feedback lost after a
large-variance prefix. This note controls the random sum of the actual
predictable response along the whole FK scan. Its new application of
the exact conditional-future budget gives
\(\|T\|_p\le p\|S\|_p\), where \(S\) is the original unweighted FK
cluster-square source mass and \(T=\sum_jq_j\).

After PT's variance cutoff, a stronger moment bound keeps the first
response moment as a factor:
\[
 E T_R^n\le n!(RV)^{n-1}E T_R.
\]
Consequently the genuine response-weighted law has a Gamma(2)-type
exponential-moment bound for the response intensity \(T_R/(RV)\).
The response mean cancels from that bound; it need only be nonzero.
A second predictable stopping time bounds the entire retained
response on each sample, while losing at most a prescribed relative
fraction of its mean. The corresponding marked-stage, prefix and
history response laws change by at most that fraction in total
variation.

The conclusion concerns response intensity and these explicitly
defined response measures. It supplies no positive original response
amplitude, spatial compactness of histories, or absolute continuity
bound for arbitrary small events independent of that amplitude.

## 1. The original probability and the retained conditional budget

First fix a finite deleted edge set \(K\), a nonzero nonnegative
source \(w\), and a finite free zero-field Ising graph at \(\beta>0\).
The infinite summable-source model is treated in Section 8. Let
\(\mu\) be its original spin law and \(\varphi\) its original
unweighted \(q=2\) FK law, and put
\[
 X=\sum_xw_x\sigma_x,\qquad
 V=E_\mu X^2>0,\qquad
 S=\sum_{C\in\mathcal C(\omega)}\Big(\sum_{x\in C}w_x\Big)^2,
 \qquad E_\varphi S=V .
 \tag{RT1}
\]
All expectations until the history average are under this original
upper FK law. For variables depending only on the outside edges
\(E\setminus K\), this is exactly its outside marginal \(\psi\).

Use the predictable fair outside scan of PT Section 3. At stage
\(j\), the first \(j\) edge labels and bits generate
\(\mathscr F_j\), and the next edge is chosen from that information.
An independent scan seed may first be fixed and later averaged.
The nonnegative MH response is the same predictable quantity as
PT10:
\[
 q_j=\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\ge0,\qquad
 B_j=E_\varphi[S\mid\mathscr F_j].
 \tag{RT2}
\]
In particular \(q_j\) is \(\mathscr F_j\)-measurable. It is a
conditional drift, not the signed realized increment of the lower
conditional source variance.

We adopt the complete conditional-future conclusion of PT13:
\[
 E_\varphi\!\left[\sum_{k\ge j}q_k\,\middle|\,\mathscr F_j\right]
       =C_j\le B_j,\qquad
 C_0=R_K,\qquad 0\le R_K\le V.
 \tag{RT3}
\]
Here \(C_j\) is PT's upper-minus-lower conditional clipped variance.
The sum starts at the current stage \(j\), including \(q_j\).
Consequently \(0\le q_j\le C_j\le B_j\). This inclusion is essential
to both moment arguments below.

Write
\[
 T_m=\sum_{j=0}^{m-1}q_j,\qquad T=\sum_{j\ge0}q_j .
 \tag{RT4}
\]
On a finite graph the summands are zero beyond the last edge.
RT3 gives \(E T=R_K\le V\), so \(T\) is finite almost surely.
This random sum is distinct from its mean \(R_K\), and from PT's
conditional mean denoted there by \(Q_j\).

## 2. A moment bound from the conditional future

For every real \(p>1\) with \(S\in L^p\),
\[
 \boxed{\|T\|_p\le p\|S\|_p.}
 \tag{RT5}
\]
The assertion uses only nonnegativity, predictability, and RT3.
We give the full argument.

Fix a finite horizon \(m\), let \(P_i=\sum_{j<i}q_j\) for
\(0\le i\le m\), and set
\(D_i=P_{i+1}^{p-1}-P_i^{p-1}\ge0\).
The variable \(D_i\) is \(\mathscr F_i\)-measurable, since the
current \(q_i\) is already known at that stage. Right-endpoint
integration of \(p x^{p-1}\), followed by finite rearrangement, gives
\[
 \begin{split}
 T_m^p
 &\le p\sum_{j<m}q_jP_{j+1}^{p-1}\\
 &=p\sum_{i<m}D_i\sum_{j=i}^{m-1}q_j .
 \end{split}
 \tag{RT6}
\]
For the equality, expand
\(P_{j+1}^{p-1}=\sum_{i\le j}D_i\) and interchange the two finite
sums. There are no diagonal terms omitted.

Condition the last sum in RT6 on \(\mathscr F_i\). Its conditional
mean is at most \(C_i\le B_i\). Therefore
\[
 \begin{split}
 E T_m^p
 &\le p\sum_{i<m}E[D_iB_i]
   =pE\!\left[S\sum_{i<m}D_i\right]\\
 &=pE[S T_m^{p-1}]
 \le p\|S\|_p\,\|T_m\|_p^{p-1}.
 \end{split}
 \tag{RT7}
\]
These expectations are legitimate before taking an infinite horizon:
\(q_i\le B_i\), and conditional Jensen gives
\(\|B_i\|_p\le\|S\|_p\), so \(T_m\in L^p\).
Divide if \(\|T_m\|_p>0\); otherwise the bound is immediate.
Finally \(T_m\uparrow T\), and monotone convergence proves RT5.
For \(p=1\), the sharper statement \(E T\le E S=V\) already follows
from RT3.

The positive-source moment input retained in PT5--6 gives, for every
integer \(n\ge1\),
\[
 E_\varphi S^n\le(2n-1)!!V^n.
 \]
Thus RT5 and its first-moment case yield the original-law estimate
\[
 \boxed{E_\varphi(T/V)^n\le n^n(2n-1)!!,\qquad n\ge1.}
 \tag{RT8}
\]
In particular,
\[
 E T^2\le12V^2,\qquad
 E[T\,{\bf1}_{\{T>MV\}}]\le\frac{12V}{M}\quad(M>0).
 \tag{RT9}
\]
This is an absolute uniform-integrability bound with the original
variance as denominator.

For completeness RT8 also gives an explicit stretched-exponential
probability tail. Since \((2n-1)!!\le(2n)^n\), Markov gives
\(P(T>uV)\le(2n^2/u)^n\). For \(u\ge8\), choose
\(n=\lfloor\sqrt{u/8}\rfloor\); for smaller \(u\) use probability
at most one. Then, for all \(u\ge0\),
\[
 P(T>uV)\le
 \min\{1,\,4\exp[-(\log2)\sqrt{u/2}]\}.
 \tag{RT10}
\]
The constants are not asserted optimal.

## 3. Bounded conditional future after the variance cutoff

For \(R\ge1\), use PT's stopping time and define
\[
 \tau_R=\inf\{j:B_j>RV\},\qquad
 a_j=q_j{\bf1}_{\{j<\tau_R\}},\qquad
 T_R=\sum_{j\ge0}a_j,\qquad c=RV .
 \tag{RT11}
\]
All quantities use the original denominator \(V\). Each \(a_j\)
is \(\mathscr F_j\)-measurable and \(0\le a_j\le c\).
The query creating the first excessive variance prefix is retained,
as in PT.

If \(j\ge\tau_R\), every \(a_k\) with \(k\ge j\) is zero.
On \(j<\tau_R\), dropping a later cutoff only increases a sum of
nonnegative terms. RT3 therefore proves
\[
 E_\varphi\!\left[\sum_{k\ge j}a_k\,\middle|\,\mathscr F_j\right]
 \le {\bf1}_{\{j<\tau_R\}}C_j
 \le c\,{\bf1}_{\{j<\tau_R\}}\le c .
 \tag{RT12}
\]
The first relation is generally an inequality: future crossings can
remove future response. We do not identify this stopped conditional
future with the original \(C_j\).

Here is the stronger moment estimate:
\[
 \boxed{E T_R^n\le n!c^{n-1}E T_R,\qquad n\ge1.}
 \tag{RT13}
\]
To prove it, first use \(T_{R,m}=\sum_{j<m}a_j\). For \(n\ge1\),
let
\[
 W_{n,m}=
  \sum_{0\le i_1\le\cdots\le i_n<m}a_{i_1}\cdots a_{i_n}.
 \tag{RT14}
\]
Expansion by multisets gives \(T_{R,m}^n\le n!W_{n,m}\):
each multiset in the power has coefficient
\(n!/\prod_r m_r!\le n!\). Grouping the final index in \(W_{n,m}\),
conditioning on \(\mathscr F_{i_{n-1}}\), and applying RT12 shows
\[
 E W_{n,m}\le c E W_{n-1,m}\quad(n\ge2),\qquad
 E W_{1,m}=E T_{R,m}.
 \tag{RT15}
\]
The product of the first \(n-1\) factors is known at that conditioning
stage, including repetitions of its final index. The tail being
conditioned includes that same index. This is where predictability
and the inclusive future bound are used together. Since \(a_j\le c\),
all sums at fixed horizon are integrable. Iterating RT15, then
letting \(m\to\infty\) by monotone convergence on both sides, proves
RT13.

Nonnegative power-series summation consequently gives
\[
 E\exp(\lambda T_R/c)
 \le1+\frac{E T_R}{c}\frac{\lambda}{1-\lambda},
 \qquad 0\le\lambda<1.
 \tag{RT16}
\]
The factor \(E T_R\) has been retained throughout. It has not been
replaced by its upper bound \(V\).

## 4. Original history mixture and the exact marked response law

Now draw the complete original source/parity history
\(\mathbf h=(x,y,h)\) from the unchanged prior
\[
 \nu(\mathbf h)=
    \frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h),
 \qquad K_{\mathbf h}=\text{all queried edges, including zero queries}.
 \tag{RT17}
\]
The diagonal source pair has its empty history, exactly as in PT.
Then draw the fresh original FK sample independently. The base law
is exactly
\(\mathbb P=\nu\otimes\varphi\).
For every history, fix its allowed predictable fair scan and apply
the preceding fixed-\(K_{\mathbf h}\) estimates. Set
\[
 \mathcal R=E_{\mathbb P}T,\qquad
 \mathcal R_R=E_{\mathbb P}T_R,\qquad
 \ell_R(\mathbf h)=E_\varphi[T_R(\mathbf h,\omega)] .
 \tag{RT18}
\]
The stopping result can depend on the chosen scan as well as \(K\);
the notation \(\ell_R(\mathbf h)\) keeps that dependence.
The complete mean satisfies
\(\mathcal R=E_\nu R_{K_{\mathbf h}}\le V\), and
\(0\le\ell_R(\mathbf h)\le R_{K_{\mathbf h}}\le V\).

The displayed \(\nu\otimes\varphi\) formulas use a fixed scan rule
after \(\mathbf h\) is fixed. If an additional independent seed
\(\theta\) with law \(\rho\) is used, the initial variable is instead
\((\mathbf h,\theta)\), with joint base law
\(\nu\otimes\rho\otimes\varphi\). Average every unnormalized response
mass over this product law and normalize once by its global
\(\mathcal R_R\). In particular, writing
\(r_R(\theta)=E_{\nu\otimes\varphi}T_R(\mathbf h,\theta,\omega)\),
the response-weighted seed marginal is
\(r_R(\theta)\rho(d\theta)/\mathcal R_R\), when that global denominator
is positive. Seeds with zero conditional response contribute zero
mass. This is not a mixture of separately normalized seedwise Palm
laws with the original seed probabilities. In RT20--22 replace the
initial variable and its measure accordingly: integrate the
unnormalized prefix weights against \(\rho(d\theta)\) and use that
one global denominator. Projecting back to the history gives
\(\ell_R(\mathbf h)=\int E_\varphi
T_R(\mathbf h,\theta,\omega)\rho(d\theta)\) in RT21.

The constants in RT8, RT12 and RT13 are independent of the fixed
deleted set and the chosen scan. Averaging gives those same estimates
under \(\mathbb P\); in particular
\[
 E_{\mathbb P}T_R^n\le n!c^{n-1}\mathcal R_R.
 \tag{RT19}
\]
The first-moment factor on the right is the actual averaged response.
No moment of the history length or of \(|K_{\mathbf h}|\) is used.

If \(\mathcal R_R=0\), nonnegativity gives \(T_R=0\) almost surely.
All mass estimates below then hold with both sides zero, and no
normalized response law is defined. Suppose henceforth, only when
such a probability is used, that \(\mathcal R_R>0\).

Define the marked-stage probability on
\((\mathbf h,\omega,J)\), with \(J\in\{0,1,\ldots\}\), by
\[
 \widehat{\mathbb P}_R(d\mathbf h,d\omega,\{j\})
 =\frac{a_j(\mathbf h,\omega)}{\mathcal R_R}\,
       \nu(d\mathbf h)\varphi(d\omega).
 \tag{RT20}
\]
This is the precise response or Palm law used in this note.
Its total mass is one by Tonelli. Its full-sample and history
marginals are respectively
\[
 \frac{T_R}{\mathcal R_R}\,d(\nu\otimes\varphi),
 \qquad
 \frac{\ell_R(\mathbf h)}{\mathcal R_R}\,d\nu(\mathbf h).
 \tag{RT21}
\]
The history intensity \(\ell_R\) is already bounded by \(V\).
The new moment control concerns the potentially unbounded random
scan sum \(T_R\), including when the sample is selected through its
response.

The prefix marginal retains the actual probabilities. For an
admissible realized prefix \(\pi\) of \(j\) observations, let
\(\xi_1,\ldots,\xi_j\) be its observed bits and let
\(s_i\) be its original upper conditional open probability at
stage \(i\). Let \(\iota_R(\mathbf h,\pi)\) be the indicator that
all its stage variances \(B_0,\ldots,B_j\) are at most \(RV\);
this is the finite-prefix event \(j<\tau_R\). For a fixed history
and fixed scan seed,
\[
 \begin{split}
 \psi_{\mathbf h}\{\pi\}
   &=\prod_{i=0}^{j-1}s_i^{\,\xi_{i+1}}(1-s_i)^{1-\xi_{i+1}},\\
 \widehat{\mathbb P}_R\{\mathbf h,\pi,J=j\}
   &=\frac{\nu(\mathbf h)}{\mathcal R_R}\,
       \psi_{\mathbf h}\{\pi\}\,
       \iota_R(\mathbf h,\pi)q_j(\mathbf h,\pi).
 \end{split}
 \tag{RT22}
\]
For \(j=0\) the product is one. Nonadmissible label sequences have
probability zero; predictable choice of labels adds no hidden event.
An independent seed is integrated only after this conditional formula.
The source-pair factor, complete parity-history probability, and every
upper prefix factor remain present. The lower freshly deleted
conditional model occurs inside \(q_j\), in its MH role.

The normalized marked law is a response tilt, as explicitly defined
by RT20. Its conditional transitions are not asserted to equal those
of the unweighted FK law. The formulas identify its weights exactly,
without using a source-biased FK completion.

## 5. Intensity under its own response weight

For \(0\le\lambda<1\), RT19 gives
\[
 \begin{split}
 E_{\widehat{\mathbb P}_R}
       \exp(\lambda T_R/c)
 &=\frac{E_{\mathbb P}[T_R\exp(\lambda T_R/c)]}{\mathcal R_R}\\
 &\le\sum_{n\ge0}
       \frac{\lambda^n}{n!c^n}
       \frac{(n+1)!c^n\mathcal R_R}{\mathcal R_R}
   =\frac1{(1-\lambda)^2}.
 \end{split}
 \tag{RT23}
\]
Only nonnegative series are interchanged. This is a Gamma(2)-type
moment bound, not an identification of a distribution or a claim of
stochastic domination by a Gamma variable. It holds for any positive
\(\mathcal R_R\), however small, because RT19 keeps that same first
moment in its numerator.

Taking \(\lambda=1/2\) gives
\[
 \boxed{
 \widehat{\mathbb P}_R\{T_R>uc\}
  =\frac{E_{\mathbb P}[T_R{\bf1}_{\{T_R>uc\}}]}{\mathcal R_R}
  \le \min\{1,4e^{-u/2}\},\qquad u\ge0.}
 \tag{RT24}
\]
Thus response intensity is uniformly integrable under its own stopped
response weight after scaling by \(RV\). In particular the same
bound controls the fraction of unnormalized response mass carried by
samples with excessive \(T_R\). No lower bound on \(\mathcal R_R/V\)
has been inserted.

Cutting on the final event \(T_R\le uc\) alone would be a selection
using the whole scan. It is a valid mass inequality, but would not
by itself define a predictable prefix cutoff. The next section pays
an actual second stopping rule.

## 6. A second predictable cutoff with relative loss

For \(u\ge0\), put
\[
 P_j^R=\sum_{i<j}a_i,\qquad
 \sigma_{R,u}=\inf\{j:P_j^R>uc\},\qquad
 b_j=a_j{\bf1}_{\{j<\sigma_{R,u}\}},\qquad
 T_{R,u}=\sum_{j\ge0}b_j ,
 \tag{RT25}
\]
with \(\inf\varnothing=\infty\).
The past sum \(P_j^R\) is \(\mathscr F_j\)-measurable, so
\(\sigma_{R,u}\) is a stopping time and \(b_j\) is predictable.
Both the variance cutoff and this accumulated-response cutoff are
decided from the current actual prefix.

If \(\sigma_{R,u}<\infty\), the last retained increment was at stage
\(\sigma_{R,u}-1\). Its preceding sum was at most \(uc\), and this
increment is at most \(c\). If the stopping time is infinite, the
entire sum is at most \(uc\). Thus, pointwise,
\[
 \boxed{0\le T_{R,u}\le(u+1)RV.}
 \tag{RT26}
\]
The increment creating the excessive accumulated-response prefix
is retained. The extra \(1\) in RT26 pays that overshoot.
On every retained stage, also \(B_j\le RV\) and
\(P_j^R\le uRV\).

If \(T_R\le uc\), the second stopping time is infinite and there is
no loss. Otherwise the nonnegative discarded sum is at most \(T_R\).
The exact pointwise comparison and RT24 give
\[
 \boxed{\begin{aligned}
 0\le T_R-T_{R,u}
     &\le T_R{\bf1}_{\{T_R>uc\}},\\
 0\le
 \mathcal R_R-E_{\mathbb P}T_{R,u}
     &\le \min\{1,4e^{-u/2}\}\,\mathcal R_R.
 \end{aligned}}
 \tag{RT27}
\]
The inequality remains valid when \(\mathcal R_R=0\), without
defining a response probability. In particular, for
\(0<\varepsilon<1\), the fixed choice
\[
 u_\varepsilon=2\log(4/\varepsilon)
 \tag{RT28}
\]
keeps at least \((1-\varepsilon)\mathcal R_R\) in a predictable
response whose full sample sum is at most
\((u_\varepsilon+1)RV\).
This relative estimate does not contain an inverse response mean.

There is also an exact comparison of the response measures.
If \(\mathcal R_R>0\) and \(u=u_\varepsilon\), the mass
\(\mathcal R_{R,u}=E_{\mathbb P}T_{R,u}\) is positive.
Define \(\widehat{\mathbb P}_{R,u}\) by replacing
\(a_j,\mathcal R_R\) in RT20 with \(b_j,\mathcal R_{R,u}\).
Then
\[
 \widehat{\mathbb P}_{R,u}
  =\widehat{\mathbb P}_R(\,\cdot\mid J<\sigma_{R,u}),\qquad
 \widehat{\mathbb P}_R\{J<\sigma_{R,u}\}
  =\frac{\mathcal R_{R,u}}{\mathcal R_R}\ge1-\varepsilon .
 \tag{RT29}
\]
For the convention
\(\|\mu-\rho\|_{\rm TV}=\sup_A|\mu(A)-\rho(A)|\), conditioning on
an event of probability \(p>0\) changes a probability by exactly
\(1-p\) in total variation. This follows by writing its density
as \({\bf1}_A/p\), or by splitting on \(A\) and its complement.
Consequently
\[
 \boxed{
 \|\widehat{\mathbb P}_{R,u_\varepsilon}
        -\widehat{\mathbb P}_R\|_{\rm TV}\le\varepsilon .}
 \tag{RT30}
\]
The same bound holds for the full-sample, actual-prefix and history
marginals, since inverse images of their events are events in the
marked space. The event \(J<\sigma_{R,u}\) is determined by the
marked prefix; its weight is still given by RT22 with the additional
predictable indicator. No unseen-edge conditioning is used to select
that retained stage.

RT30 compares two specified response laws. It does not compare either
law to the original unweighted probability with an amplitude-free
bound for arbitrary small original-probability events.

## 7. Relation to a positive-feedback target

The first, variance cutoff remains PT's absolute estimate:
\[
 0\le\mathcal R-\mathcal R_R\le V\eta(R),\qquad
 \eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\}.
 \tag{RT31}
\]
If a separate theorem supplies \(\mathcal R\ge\delta V>0\) on
a specified family of scales, choose one fixed \(R\) with
\(\eta(R)\le\delta/2\). Then
\(\mathcal R_R\ge\delta V/2\).
Take \(u_{1/2}=2\log8\) in RT28. RT27 yields
\[
 \boxed{
 E_{\mathbb P}T_{R,u_{1/2}}\ge\delta V/4,\qquad
 T_{R,u_{1/2}}\le(1+2\log8)RV,\qquad
 B_j\le RV\ \text{on every retained stage}.}
 \tag{RT32}
\]
Conversely, positivity of the omitted summands makes a lower bound
on this twice-stopped feedback a lower bound on the full feedback.
This is a conditional localization interface, not a proof that
\(\delta\) exists.

The relative assertion in RT27 is available even when the already
retained mean \(\mathcal R_R/V\) tends to zero. It does not remove
the factor \(V\eta(R)/\mathcal R\) when the first variance cutoff is
compared relatively to the full response.

For clarity, the full response-weighted probability, when
\(\mathcal R>0\), has sample density \(T/\mathcal R\). RT5 gives
for any original-probability event \(A\)
\[
 \frac{E[T{\bf1}_A]}{\mathcal R}
 \le \frac{p\|S\|_p}{\mathcal R}
                 \mathbb P(A)^{1-1/p}\qquad(p>1).
 \tag{RT33}
\]
For \(p=2\), the factor is at most
\(\sqrt{12}\,V/\mathcal R\). The displayed dependence cannot be
dropped by this proof. Also the history density
\(\ell_R/\mathcal R_R\) in RT21 may concentrate on rare histories
as \(\mathcal R_R\) vanishes. RT23--30 control response intensity
and its own predictable truncation, not arbitrary-event relative
uniform integrability against the original history prior.

## 8. Actual critical Gaussian source and countable limits

At each real \(N\ge4\), use the original source
\[
 w_N(x)=A_N^{-1}e^{-|x|^2/N^2},\qquad
 A_N^2=E_c\Big(\sum_xe^{-|x|^2/N^2}\sigma_x\Big)^2,\qquad V_N=1 .
 \tag{RT34}
\]
Neither the normalizer nor the source is chosen after a history or
FK observation. The base law is the proper original
\(\nu_N\otimes\varphi_c\). Every queried set is finite almost surely
at a fixed scale by the original EX construction retained in PT.

We use PT's already constructed infinite probability spaces and its
complete fixed-\(K\), fixed-prefix identities. Their passage first
fixes a scale, finite \(K\), finite prefix and finite source support;
the retained critical free FK cluster input pays the free-box limit.
It then restores the summable source with its deterministic tail
bound and only afterward completes the fair countable scan.
This order is an adopted PT conclusion, not a new simultaneous
source-and-scan limit here.

For completeness the new steps require no further geometric limit.
At each fixed scale \(W=\sum_xw_N(x)<\infty\), and \(S\le W^2\).
RT3 is valid in the constructed infinite law. At a finite horizon,
\(q_i\le B_i\le W^2\), so the calculation RT6--7 is integrable
before sending that horizon to infinity. Monotone convergence in
the nonnegative partial sums pays RT5 and RT8. For the first stopped
sum, \(a_i\le RV_N\), and the finite ordered sums RT14--15 pass by
monotone convergence, keeping the actual limiting first moment.
Positive power series then pay the genuine infinite-source
exponential bound.

The times \(\tau_R,\sigma_{R,u}\) are defined inside that infinite
probability space. Their measurability and the overshoot comparison
are countable-prefix statements. The marked measures are countable
sums of their finite-stage weights; Tonelli constructs them without
a finite expected scan length. No entire moving stopping time is
passed through finite-box cylinder convergence.

Only after each fixed finite \(K\) is treated do we average over
the actual history prior. All final constants are independent of
that set, and all sums are nonnegative. No exponential bound in
\(|K|\), mean history length, or mean outside scan length is
integrated. An independent scan seed can likewise be averaged
after its fixed-seed proof.

Thus, for every real \(N\ge4\), the complete new inequalities hold
with \(V_N=1\), including
\[
 E_{\nu_N\otimes\varphi_c}T_N^n\le n^n(2n-1)!!,\qquad
 E T_{N,R}^n\le n!R^{n-1}\mathcal R_{N,R},
 \tag{RT35}
\]
and the response-weighted RT23--30 at every scale where the
specified denominator is positive. Uniform constants do not imply
that the response mean converges or is bounded away from zero.

## 9. Contribution, sources and execution

The new results are RT5--10 for the random complete actual response,
RT13--16 and RT19 for the stopped moments with their original
first-moment factor, and RT23--30 for the genuine response-weighted
intensity and its predictable relative truncation. The source of
the conditional-future identity, prefix kernels and first variance
cutoff is explicitly [PT]; those are not reproved as new results.

| Source | Exact use and personal scope |
| --- | --- |
| [PT main](prefix-variance-localization-batch-16.md) | Complete preceding author manuscript, PT1--26, frozen at SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621. PT3, PT7--15, PT24--25 supply the actual models and inclusive conditional future; PT5--6 supplies the ordinary original FK moments; PT19 supplies RT31. |
| [PT complete independent review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-prefix-variance-localization-batch-16.md) | Complete review personally read before this manuscript: all eight sections, 380 LF, SHA256 07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c. Its retained-antecedent and unpaid-positive-response scope is accepted. Author acceptance adds no review vote. |
| [MH] and [NI](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md) | The actual original history and prefix response inputs are inherited through their precise PT use. MH's complete main was personally read at immutable pin e2b23524f92a8807ac1993f75d6ca8f174e81fa8, Git blob b6c3f672efa74661a22e5d0118b1b03fe135aea2. NI's source/Wick and complete original-state Section 8 were personally read. No new review of their complete primary ancestry is claimed. |

The author formed the moment arguments, response-law deduction and
second stopping construction independently, then sent the candidates
to root. Root selected this continuation and requested its full
model, limit and observer scope. Root's task selection is not joint
formation of these deductions. This manuscript has no author
independent-review vote.

The full original history loss also includes the fragmentation part.
None of the present estimates proves that its outside-feedback part
has a positive amplitude. The original fixed power normalization,
constant amplitude, full-sequence field law, non-Gaussianity, OS
clustering and Möbius covariance remain unpaid by this note.

No numerical experiment, symbolic mathematical program, formal prover
or new external theorem lookup was used. Only text retrieval, direct
analytic arguments and own-unit manuscript writing were performed.
No peer unit, forum or remote ref was modified.

[PT]: prefix-variance-localization-batch-16.md
[MH]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
