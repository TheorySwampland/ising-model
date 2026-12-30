# Late microscopic native information and vanishing source response

2026-10-08 UTC. Ising 3.3.5, batch 19. Author: concurrency_audit.
This new manuscript awaits complete nonauthor review. Its source checkpoint is
d6e49bf6cbf0a49368a5a4377ae7918d8b62261c. The original non-Gaussian conformal
full-limit problem remains open.

In the actual critical nearest-neighbour model, a finite-window restriction of
the original native record retains at least order \(R\) microscopic entropy
even after Gaussian observation time \(\lambda_R\). The corresponding late
microscopic trace integral is at least \(cR\). In the same experiment, the
normalized source covariance-difference integral after that time is at most
\(4K_0/\lambda_R\), and the expected squared supremum of the source posterior
difference is at most \(36K_0/\lambda_R\). These late-time statements require
no vanishing-defect assumption.

The original-pair separation and native radial-path mechanism are already
present in Ising 3.3.4 PC23--PC27 and the earlier Ising 3.3.2 path-capacity
theorem. The new connection is their actual-critical microscopic entropy
consequence at a diverging observation time, combined with the exact
trace/source distinction in TI and the posterior tail estimates in NPG.
It is not a conversion of a response-weighted query count into Gaussian time
or into an unweighted native probability.

## 1. Original law and the quantitative statement

Use the original infinite critical free state on \(\mathbb Z^3\), at its
finite positive nearest-neighbour coupling \(\beta_c\). Put
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad
 X_R=\sum_iw_i\sigma_i,\quad V_R=EX_R^2,\quad
 F_R(i)=E[X_R\sigma_i],\quad \lambda_R=F_R(0),\quad
 q_i=w_i/\lambda_R,\quad F=X_R/\sqrt{V_R}.
 \tag{NE1}
\]
Throughout, \(R\) lies on the single existing SQ list specified in RC2.
There is no extraction from an arbitrary independently chosen bad-scale
sequence. At each fixed \(R\), all original infinite current and observation
objects are constructed before taking any scale limit.

The native metadata \(U\) includes the ordered physical marks \(a,b\) with
probability \(w_aw_bG(a-b)/V_R\) and the marked odd component \(S\) of the
original first sourced current. Repeated marks retain their root. Draw
fresh original spins and Brownian motions independently of this metadata.
For a fixed constant \(b_0>1\), chosen below, let
\[
 A_R=S\cap B_{b_0R},\qquad
 Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):s\le t,\ i\in\mathbb Z^3),
 \quad
 \mathcal K^A_t=\mathcal G_t\vee\sigma(U,\sigma_{A_R}).
 \tag{NE2}
\]
Here \(B_r=[-r,r]^3\cap\mathbb Z^3\). The hard set is finite because it lies
in a deterministic finite box. It need not be connected. All Gaussian
coordinates, including the hard coordinates, remain in the observation.

Define the two different nonnegative integrands
\[
 \begin{split}
 \mathcal T_A(t)
 &=E\sum_iq_i
   \{E[\sigma_i\mid\mathcal K^A_t]
              -E[\sigma_i\mid\mathcal G_t]\}^2,\\
 \mathcal B_A(t)
 &=E\sum_iq_i
   \{\operatorname{Cov}(F,\sigma_i\mid\mathcal K^A_t)
              -\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t)\}^2,\\
 Z_A(t)&=E[F\mid\mathcal K^A_t]-E[F\mid\mathcal G_t].
 \end{split}
 \tag{NE3}
\]
The first is the microscopic trace in TI, and the second is the
source-direction covariance discrepancy in NPG. They have not been
identified with one another.

There are fixed positive constants \(c,b_0,K_0\) such that, at every
sufficiently large radius of this SQ list,
\[
 \boxed{\begin{gathered}
 \int_{\lambda_R}^{\infty}\mathcal T_A(t)\,dt
   =2H(\sigma_{A_R}\mid\mathcal G_{\lambda_R},U)\ge cR,\\
 \int_{\lambda_R}^{\infty}\mathcal B_A(t)\,dt
       \le 4K_0/\lambda_R,\\
 E\sup_{t\ge\lambda_R}|Z_A(t)|^2\le36K_0/\lambda_R.
 \end{gathered}}
 \tag{NE4}
\]
Entropy is in nats. The hard pattern of a random set is always interpreted
conditional on its known metadata. Its entropy is finite at each \(R\),
being at most \(|B_{b_0R}|\log2\). The constants do not depend on a realized
native set, a spin configuration, or a Gaussian output.

RC2--RC8 give \(\lambda_R\ge c_0R^{3/2}\) on this list. In particular the
last two bounds tend to zero, while the first tends to infinity. If,
additionally, a subsequence of this same SQ has \(\delta_R\to0\), then
\[
 E\sup_{t\ge0}|Z_A(t)|^2\longrightarrow0,\qquad
 \int_0^\infty\mathcal B_A(t)\,dt\longrightarrow0.
 \tag{NE5}
\]
Section 5 proves the restriction-to-\(A_R\) step rather than interchanging
a pointwise conditional projection with a time supremum.

## 2. The credited native path inside a fixed window

PC23--PC27 already prove a fixed positive original-pair separation event
and select radial native-path vertices in a deterministic multiple of the
source box. The underlying radial transversal is older still: Ising 3.3.2
native-path-capacity-anchor, Section 3. This section reconstructs the
required event using exactly RC2's existing list, to keep the source and
sequence agreement explicit. It makes no new path-priority claim.

Let \(\pi_R(a,b)=w_aw_bG(a-b)/V_R\) and
\(\rho_R(a)=w_aF_R(a)/V_R\). The full Gaussian facts
\(F_R(a)\le\lambda_R\) and
\(V_R\ge\lambda_R\sum_iw_i^2\), together with Gaussian sums, give
\[
 \rho_R(a)\le CR^{-3}w_a,\qquad
 \pi_R\{|a-b|_\infty\le d\}
       \le\chi_d/\lambda_R.
 \tag{NE6}
\]
For the second inequality write the pair sum by displacement and use
\(\sum_aw_aw_{a+z}\le\sum_aw_a^2\). RC8, including its diagonal, then
gives \(\chi_d/\lambda_R\le C((d+1)/R)^{3/2}\) for \(0\le d\le R\).
This is the already used same-SQ shell estimate.

Choose a fixed integer \(K\ge1\) sufficiently large that
\(\rho_R(B_{KR}^c)\le1/4\) for all sufficiently large \(R\). Gaussian
tails in NE6 permit this choice. Next choose fixed \(u\in(0,1)\)
sufficiently small, and put \(m_R=\lfloor uR\rfloor\), so that the second
probability in NE6 with \(d=m_R\) is at most \(1/4\). Thus
\[
 P_{\rm native}\{|a|_\infty\le KR,\
                         |a-b|_\infty>m_R\}\ge1/2.
 \tag{NE7}
\]
The notation \(m_R\) here is an integer radial cutoff only; it is not SH's
extinction-response mass or RC's occupation mass.

On this event \(a\ne b\), and the original native odd component joins
\(a\) to \(b\). Its almost sure finite-record construction is the existing
fixed-source native input used in NPG. Parity forces the two distinct
source marks into the same odd component; take a finite path by a fixed
deterministic rule. Its first vertex \(x_j\) on each shell
\(|x-a|_\infty=j\), \(0\le j\le m_R\), exists by nearest-neighbour
continuity and satisfies
\[
 x_j\in S\cap B_{(K+1)R},\qquad
 |x_i-x_j|_\infty\ge|i-j|.
\]
The rest of the path may leave that box. In particular, with \(b_0=K+1\),
\[
 P(|A_R|\ge m_R+1)\ge1/2,\qquad E|A_R|\ge c_1R.
 \tag{NE8}
\]
No density, volume, or diameter lower bound was inferred from a query
index. This is an original unweighted native probability derived from
the original ordered source marks.

For completeness, the already credited path mechanism gives a simple
regular Riesz-capacity corollary. For the kernel
\((1+|i-j|_\infty)^{-s}\), put unit weights on the \(m_R+1\) selected
vertices. Their total energy is at most
\(C_s(m_R+1)^{2-s}\) for \(0<s<1\), and at most
\(C(m_R+1)\log(2+m_R)\) for \(s=1\). The mass-squared over energy
definition therefore gives capacity at least \(c_sR^s\), respectively
\(cR/\log(2+R)\), on the event in NE7. This is an explicit consequence
of the old radial transversal, not a new native-path theorem. It is
different from RC's complete-component \(s<3/2\) result and from
capacity for the actual Ising covariance kernel.

## 3. Conditional microscopic entropy at time \(\lambda_R\)

For a finite spin-valued random vector \(H\), the notation
\(H(H\mid\mathcal G_t,U)\) denotes the usual conditional Shannon
entropy averaged over the actual observation and metadata. No
worst-output entropy bound is assumed.

First fix \(U\), so that \(A=A_R(U)\) is a deterministic finite set.
Order its vertices deterministically. Let
\(\mathsf h_i(t)=h_2(P(\sigma_i=+1\mid
\sigma_{\mathbb Z^3\setminus\{i\}},\mathcal G_t,U))\) be the random
binary conditional-entropy function. The entropy chain rule, followed
by further conditioning on all the other original spins, gives
\[
 H(\sigma_A\mid\mathcal G_t,U)
 \ge E\sum_{i\in A}\mathsf h_i(t).
 \tag{NE9}
\]
Both sides include the average over \(U\). One may equivalently write
the inequality for each fixed \(U=u\) and then integrate it. The
inequality direction is that additional conditioning decreases entropy.

The nearest-neighbour Gibbs property gives the prior one-spin field
\(h_i^0=\beta_c\sum_{j:j\sim i}\sigma_j\), with
\(|h_i^0|\le6\beta_c\). Given all these other spins, observations outside
site \(i\) carry no further information about \(\sigma_i\): their drifts
are fixed and their noises are independent. For a scalar Brownian
observation with constant spin drift, the likelihood of its path
through time \(t\), relative to driftless Brownian motion, is
\(\exp(\sqrt{q_i}\sigma_iY_i(t)-tq_i/2)\).
Thus its endpoint is sufficient. Conditioning on the entire
observation path and all other spins gives exactly
\[
 P(\sigma_i=+1\mid\sigma_{i^c},\mathcal G_t,U)
   =\frac{1+\tanh(h_i^0+\sqrt{q_i}Y_i(t))}{2}.
 \tag{NE10}
\]
The metadata is independent of the fresh spin/noise sample. It neither
tilts this one-spin prior nor reveals an additional spin value here.
The Brownian likelihood formula follows already for finite time
partitions by multiplying the Gaussian increment densities; their
spin-dependent factor depends only on the endpoint, so increasing
the partition preserves that sufficient statistic.

At \(t=\lambda_R\), \(tq_i=w_i\le1\) for every coordinate. In the
original generating experiment,
\[
 \sqrt{q_i}Y_i(t)=tq_i\sigma_i+\sqrt{q_i}B_i(t).
\]
Let \(p_*=P(|N(0,1)|\le1)>0\), and let \(h_2\) be binary entropy in nats.
The event \(|B_i(t)|\le\sqrt t\) has probability \(p_*\), independently
of \(U\) and the original spins. On that event
\(|\sqrt{q_i}B_i(t)|\le1\), so the field in NE10 has absolute value at
most \(6\beta_c+2\). Since the binary entropy of a spin with field \(h\)
decreases with \(|h|\), put
\[
 h_*=
 p_*h_2\!\left(\frac{1+\tanh(6\beta_c+2)}2\right)>0.
 \tag{NE11}
\]
The expectation of each conditional-entropy function in NE9 is at
least \(h_*\), uniformly in the geometry. This argument bounds an
average using an event in the original generating sample; it does
not assert that this noise event remains independent after the
Gaussian observations have been conditioned on.

Averaging NE9 over the independent metadata and using NE8 proves
\[
 H(\sigma_{A_R}\mid\mathcal G_{\lambda_R},U)
       \ge h_*E|A_R|\ge h_*c_1R.
 \tag{NE12}
\]
Only single-site finite energy at the fixed original coupling is used.
In particular this proof does not replace the actual critical spins
on the path by independent fair bits.

TI's conditional entropy identity applies to this finite hard set.
For every fixed \(R\), all rates are positive, so the complete
Gaussian trajectory recovers every coordinate and hence this hard
pattern. The exact remaining-information identity is
\[
 \frac12\int_T^\infty\mathcal T_A(t)\,dt
       =H(\sigma_{A_R}\mid\mathcal G_T,U),
       \qquad 0\le T<\infty.
 \tag{NE13}
\]
There is no subtraction of two infinite entropies here. At fixed \(R\)
the hard pattern has at most \(2^{|B_{b_0R}|}\) possibilities. One can
apply TI's finite-observer posterior entropy calculation, increase
the observation windows using bounded conditional entropies and
\(\sum_iq_i<\infty\), then increase the terminal time. The terminal
entropy tends to zero by coordinate recovery. NE12 and NE13 give
the first assertion of NE4.

## 4. The same late window has small source response

Write \(W_R=\sum_iw_i\) and \(r_R=V_R/(\lambda_RW_R)\). The Gaussian
convolution comparisons give
\[
 r_R\ge\sum_iw_i^2/W_R\ge K_0^{-1}>0.
\]
This lower bound can be taken uniformly for all real \(R\ge1\); the
same-SQ restriction is needed for NE8, not for this elementary ratio.

The actual Gaussian-measurable estimator
\[
 \widehat F_T=\frac1{T\sqrt{V_R}}
             \sum_i\frac{w_i}{\sqrt{q_i}}Y_i(T)
\]
has mean-square error
\[
 E|F-\widehat F_T|^2
  =\frac1{TV_R}\sum_i\frac{w_i^2}{q_i}
  =\frac{\lambda_RW_R}{TV_R}
  \le K_0/T.
 \tag{NE14}
\]
The signal sum is absolutely convergent, and the independent-noise
sum converges in \(L^2\) because \(\sum_iw_i^2/q_i=\lambda_RW_R<\infty\)
at fixed \(R\). This pays the MMSE in the smaller filtration.
Conditioning additionally on \(U,\sigma_{A_R}\) only decreases its
average, so both MMSEs are bounded by NE14.

Let \(a_i(t),c_i(t)\) be the two covariances in NE3. The posterior
martingale in each of its own filtrations has diffusion coefficients
\(\sqrt{q_i}a_i\), respectively \(\sqrt{q_i}c_i\). Both filtrations
eventually recover \(F\). Their separate Itô isometries and
\((a_i-c_i)^2\le2a_i^2+2c_i^2\) yield
\[
 \int_T^\infty\mathcal B_A(t)\,dt
 \le2\operatorname{mmse}_{\mathcal K^A_T}(F)
     +2\operatorname{mmse}_{\mathcal G_T}(F)
 \le4K_0/T.
 \tag{NE15}
\]
This is the already proved NPG20 tail mechanism, valid for the present
independent hard subset as well as for the full native record. It
requires no comparison between their conditional covariance
differences.

Likewise, for either posterior \(m_t=E[F\mid\mathcal F_t]\), Doob's
\(L^2\) inequality on \([T,U]\) gives
\(\|\sup_{T\le t\le U}|m_t-m_T|\|_2
\le2\|F-m_T\|_2\). Adding \(F-m_T\) gives
\(E\sup_{t\ge T}|F-m_t|^2\le9\operatorname{mmse}_{\mathcal F_T}(F)\).
Apply this separately to the two filtrations and then subtract:
\[
 E\sup_{t\ge T}|Z_A(t)|^2\le36K_0/T.
 \tag{NE16}
\]
Finite rational time grids and finite terminal times are increased
before passing to the half-axis, using the existing continuous
posterior versions. The smaller posterior is not treated as a
martingale in the larger filtration. Substituting \(T=\lambda_R\)
in NE15--NE16 proves the remaining assertions of NE4.

There is a quantitative restriction on any proposed trace-to-source
transfer on this late window. Its two integrals are finite and the
trace denominator is positive; NE4 implies
\[
 \frac{\int_{\lambda_R}^\infty\mathcal B_A(t)\,dt}
      {\int_{\lambda_R}^\infty\mathcal T_A(t)\,dt}
 \le \frac{C}{R\lambda_R}\le CR^{-5/2}.
 \tag{NE17}
\]
For example, no fixed positive constant can lower-bound the numerator
by that constant times \(R^{-1}\) times the denominator at these
scales. This is an obstruction inside the actual critical experiment,
with explicitly different integrands. It is not a contradiction
between TI and NPG.

## 5. Restricting the hard record on a hypothetical small-defect branch

Let \(\mathcal K^S_t=\mathcal G_t\vee\sigma(U,\sigma_S)\), and let
\(J_A(t)=E|Z_A(t)|^2\), with \(J_S(t)\) defined for the normalized
source using \(\mathcal K^S_t\). At each deterministic time,
\(\mathcal K^A_t\subseteq\mathcal K^S_t\), and the tower property gives
\[
 Z_A(t)=E[Z_S(t)\mid\mathcal K^A_t],\qquad
 J_A(t)\le J_S(t)\le \theta_R+t d_R,
 \quad
 \theta_R=2\delta_R-\delta_R^2.
 \tag{NE18}
\]
Here \(d_R\) is NPG2's original deterministic mass-law \(W_1\) error;
on its stipulated same-SQ \(\delta_R\to0\) branch, \(d_R\to0\).
This uses the full original NPG inputs, not a claim that a small
fourth cumulant alone proves that mass-law convergence.

The pointwise projection does not by itself bound an expected time
supremum. Instead apply the actual two-filtration equation to
\(\mathcal K^A\). It is an admissible independent hard-set experiment.
With \(d_i^A=E[\sigma_i\mid\mathcal K^A_t]
-E[\sigma_i\mid\mathcal G_t]\), it has
\[
 dZ_A=\sum_i\sqrt{q_i}(a_i-c_i)d\widetilde B_i
             -\beta_A\,dt,\qquad
 \beta_A=\sum_iq_ic_i d_i^A.
\]
The FNC conditional FKG argument and its explicitly inherited
arbitrary-field covariance bound apply unchanged, because
\(q_iF_R(i)\le w_i\). With the normalized source coefficients they give
\(0\le E[Z_A\beta_A]\le J_A\) and \(E\beta_A^2\le J_A\).
Itô and the finite-interval Doob proof therefore give
\[
 \begin{split}
 \int_0^T\mathcal B_A(t)\,dt
 &\le(1+2T)\theta_R+(T+T^2)d_R,\\
 E\sup_{0\le t\le T}|Z_A(t)|^2
 &\le(15+24T+3T^2)(\theta_R+Td_R).
 \end{split}
 \tag{NE19}
\]
The first inequality discards the nonpositive initial term
\(-J_A(0)\). The second retains the true drift; it is not a supremum
version of the conditional-expectation equality in NE18.

For each fixed \(T\), both bounds tend to zero on the stated branch.
The tails are bounded by NE15--NE16 independently of \(R\).
First taking the scale upper limit, then \(T\to\infty\), proves NE5.
Equivalently, the same optimization as NPG gives the explicit bounds
\((3+4K_0)(\sqrt{\theta_R}+d_R^{1/3})\) for the full integral and
\((42+36K_0)(\theta_R^{1/3}+d_R^{1/4})\) for the full expected
squared supremum, once the corresponding sums are at most one.
Thus the finite hard restriction needs no unproved monotonicity of
covariance-difference energy under enlarging the hard record.

## 6. Fixed-scale construction, source boundary, and remaining problem

At fixed \(R\), the original native law is the one already constructed
in NPG/TI, with finite source truncations, genuine free-volume passage,
and the restored full Gaussian source. Selecting \(A_R\) from that
record is a restriction of its spin observation, not a resampling of
the geometry. The mark probability and connected path in Section 2
are used in this actual law. No new uniform-in-\(R\) localization rate
is assumed.

The entropy proof uses a finite hard set, bounded spin conditional
means, summable observation rates, and the original one-site Gibbs
specification. Its all-coordinate observation limit and large-time
limit occur at fixed \(R\), before \(T=\lambda_R\) is inserted and
before \(R\) varies. This is legal because NE13--NE16 are identities
or inequalities for every finite \(T\) at each fixed \(R\), with their
displayed constants. There is no substitution of \(\lambda_R\) into
an estimate known only asymptotically at fixed \(T\).

The actual source reading and attribution at the checkpoint are:

| Source | Direct reading and role |
| --- | --- |
| [PC, Ising 3.3.4](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md), Git blob 84a716901fed75343f73772d5a6297ea49f769b0 | Sections 6--9 read completely: original source/SQ packet, credited capacity interface, positive original endpoint event and radial native-path transversal. PC23--PC27 already supply the geometric mechanism used here. Its gate sections 1--5 and its separate review were not freshly read in this task. |
| [Native path capacity, Ising 3.3.2](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md), Git blob 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | Opening LF1--80, complete Sections 3--4 (LF154--274), and provenance Section 8 (LF451--477) read. Its original-law path vertices and finite-outer-box order are credited; the intermediate radial-growth sections and full source-switching proof were not reread. |
| [RC](original-component-riesz-capacity.md), Git blob f69e616b5f9132d285a33df8bd3cc67958c647dd | Same-SQ definition, original Gaussian comparisons and RC8's complete local-envelope proof were read in batch 18 and used here. No capacity lower bound for a complete component is transferred to the smaller native set. |
| [TI](trajectory-information-source-gap.md), Git blob 69ead5d5c282a4921c32fe321ce575aa2533852d | This author's already independently reviewed batch-18 proof supplies the exact microscopic entropy identity and its finite-hard/countable-observer completion. Relevant definitions and entropy/source sections reread here. NE12 is an additional actual-critical late-time lower bound, rather than TI's earlier one-bit lower bound or its edgeless example. |
| [NPG](native-process-globalization.md), Git blob f48833843e8214fbd0ee6ada910561519654b737; [FNC](fixed-dose-native-collapse.md), Git blob 96f28d21accfb9f80c24ec058c0ff93ef988c4ec | NPG's definitions, fixed-time estimates and complete Section 6 tail and half-axis proof reread. FNC's actual SDE/conditional covariance argument was directly read in batch 18 and is rederived at its existing independent-hard-set scope in Section 5. The arbitrary-field covariance input remains the stated GN/DSS dependency, not a claim from FKG alone. |
| [Source-query spatial spread, defect unit](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-defect/work/source-query-spatial-spread.md), Git blob 29be6b3de64398311b55b386538ef03624d7f546 | Entire 243-LF main read only for scope comparison. It uses a radial joint-colour plus-cluster policy and squared source-query bias under source conditioning, proving spatial spread below \(R^{1/2}\). That law, query weighting and certification entropy are not the independent original native/fresh-spin Gaussian experiment here. Its review and primary sources were not read in this task, and its theorem is not a premise of NE4. |

No new numerical program was needed or executed, and no old calibration
was rerun. Peer files remained read-only. Root suggested retaining the
explicit old-path Riesz corollary and requested that the subrecord
supremum passage be proved rather than inferred pointwise; those are
disclosed development comments. The late conditional-entropy estimate,
its microscopic/source separation, and the subrecord argument above
were derived by this manuscript's author. A separate nonauthor review
is required before treating this new note as accepted.

The result gives an actual critical-model information restriction:
even at observation time \(\lambda_R\), a finite part of the original
native record has linearly many nats left to learn, while its late
normalized source response is already small. It does not give a
positive source-direction information floor. SH's loss-weighted
query label remains a different variable under a different measure;
neither \(j\gtrsim R\) nor a bound of spatial distance by \(j\) converts
to the Gaussian-time statements here. The non-Gaussian witness, fixed
pure-power normalization, full-limit uniqueness and conformal
covariance obligations remain open.
