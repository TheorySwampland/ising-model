# Exponential variance truncation of the actual FK prefix response

**Unit:** Ising 3.3.10. **Batch:** 16, 2026-10-12 UTC.  
**Author:** Lacia / `/root/current_route`, with substantive mathematical input from `/root`.  
**Read baseline:** `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`.  
**Status:** accepted [independent noncontributor review](../msg/batch16-prefix-budget-review.md), with author readback. Only this status sentence changed after the reviewed mathematical freeze; exact identities and concurrent peer overlap are recorded in the [batch scope](../msg/review-batch16-scope.md). The original complete problem remains open.

## 0. Result

The actual outside response in MH13 can be restricted to prefixes whose
**upper conditional variance of the unchanged source** is at most a fixed
multiple of its original variance. The discarded response is exponentially
small in that multiple, uniformly in the queried set, graph, source weights,
and mesh. This pays a precise averaged replacement for the invalid
statewise transfer of M0 to arbitrary wired prefixes.

The response compensator also has uniform moments of every fixed order.
Consequently its large pathwise values are uniformly integrable even when
the original source history has no finite mean query count. The same
variance gate preserves the MH21 and MH28 positive mass certificates,
with explicit error. The original history, all its zero queries, and both
fresh conditional FK laws remain unchanged.

These are estimates in the actual model, requiring no M0, exponent,
positive limiting amplitude, or prior field limit. They do not themselves
prove a positive response. A bounded conditional variance is established
for this source and any pointwise dominated source, rather than a
translation-invariant bound for every source on each quotient graph.

## 1. Model and filtration

First take a finite free zero-field ferromagnetic Ising graph. For the
MH coefficients use its common coupling \(\beta>0\), with
\(t=\tanh\beta\). Let

\[
 X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
 V=\mu X^2>0,\qquad
 S^+(\omega)=\sum_{C\in\mathcal C(\omega)}
                   \left(\sum_{x\in C}w_x\right)^2.
 \tag{PB1}
\]

Here \(\varphi\) is the original FK law. Independent symmetric cluster
coloring gives \(\varphi S^+=V\). Fix a deterministic deleted set \(K\),
write \(F=E\setminus K\), and retain the two MH4 outside laws:
\(\psi=\operatorname{Law}_{\varphi}(\omega|_F)\) and the fresh free
deleted law \(\varphi^-\). Put
\(S^-=\sum_{C\in\mathcal C(\omega|_F)}(\sum_{x\in C}w_x)^2\).

Observe the outside edges in a prescribed order and let \(\mathscr F_n\)
contain their first \(n\) answers. The order may depend on the already
fixed history that produced \(K\), as in MH. All expectations below are
under \(\psi\), or equivalently under the original full \(\varphi\) when
the quantity is outside-measurable. Define

\[
 m_n=\varphi^-[S^-\mid\mathscr F_n],\qquad
 Z_n=\varphi[S^+\mid\mathscr F_n],\qquad Z_0=V.
 \tag{PB2}
\]

At a realized prefix, the quotient graph contracts exactly the observed
open edges, deletes exactly the observed closed edges, and adds the
nonnegative source weights at identified vertices. All remaining edge
copies and loops are retained. The lower graph additionally deletes
\(K\); the upper graph retains \(K\). Their source variances are exactly
\(m_n\) and \(Z_n\). Conditional FK monotonicity, with the same prefix
partition, therefore proves the **pointwise** comparison

\[
                         0\le m_n\le Z_n.
 \tag{PB3}
\]

This comparison uses the original upper conditional law. It does not
compare either conditional variance with the unconditional number \(V\).
In particular it is consistent with MH's rare-wiring example.

For the next edge \(e_j\), use exactly MH9--MH12's correlations
\(G_j^\pm\), source variance loss \(d_j\), and original prefix probability.
Thus, under \(\psi\), \(m_n\) is a nonnegative submartingale with drift

\[
 \mathfrak a_j
   =E_\psi[m_j-m_{j-1}\mid\mathscr F_{j-1}]
   =\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\ge0,\qquad
 \mathfrak A_n=\sum_{j=1}^n\mathfrak a_j.
 \tag{PB4}
\]

The coefficients \(\mathfrak a_j\) are predictable. The realized
increments of \(m_n\) can have either sign. MH13 gives
\(E_\psi\mathfrak A_\infty=R_K\), where
\(R_K=\psi S^- -\varphi^-S^-\). Also \(Z_n\) is a nonnegative
martingale; it is closed by the original full random variable \(S^+\).

## 2. Original FK mass moment

For every integer \(p\ge1\), conditional Jensen for cluster coloring and
the finite Ising pairing inequality give

\[
 E_\varphi(S^+)^p
 \le E_\mu X^{2p}
 \le (2p-1)!!\,V^p.
 \tag{PB5}
\]

Indeed \(E[X^2\mid\omega]=S^+\), so the first inequality is ordinary
Jensen for the nonnegative variable \(X^2\). The second is M13--M15:
expanding \(X^{2p}\) with nonnegative weights, every pairing contributes
exactly \(V^p\). Repeated source labels are included. Its complete finite
current proof is in [M], Sections 3--4, and uses no one-bump assumption.

For \(0\le\lambda<1/2\), summing the nonnegative power series yields

\[
 E_\varphi e^{\lambda S^+/V}\le(1-2\lambda)^{-1/2},\qquad
 E_\varphi[S^+e^{\lambda S^+/V}]
       \le V(1-2\lambda)^{-3/2}.
 \tag{PB6}
\]

The second series uses \((2p+1)!!\) at power \(\lambda^p/p!\).
These bounds concern FK cluster mass fluctuations, not a Gaussian law
for \(X\).

## 3. Compensator moment

For every integer \(p\ge2\),

\[
 \boxed{\quad
 \|\mathfrak A_\infty\|_{L^p(\psi)}
      \le p\|S^+\|_{L^p(\varphi)},\qquad
 E_\psi\mathfrak A_\infty^p
      \le p^p(2p-1)!!\,V^p.
 \quad}
 \tag{PB7}
\]

To prove this directly, fix \(N\). Monotonicity of \(\mathfrak A_j\)
and integration of the derivative of \(u^p\) give

\[
 \mathfrak A_N^p
       \le p\sum_{j=1}^N\mathfrak a_j\mathfrak A_j^{p-1}.
\]

Since \(\mathfrak A_j\) is \(\mathscr F_{j-1}\)-measurable, taking
expectations allows \(\mathfrak a_j\) to be replaced by
\(m_j-m_{j-1}\). Discrete summation by parts gives, pathwise,

\[
 \begin{aligned}
 \sum_{j=1}^N\mathfrak A_j^{p-1}(m_j-m_{j-1})
 &=\mathfrak A_N^{p-1}m_N-\mathfrak A_1^{p-1}m_0\\
 &\quad-\sum_{j=1}^{N-1}
          m_j(\mathfrak A_{j+1}^{p-1}-\mathfrak A_j^{p-1})
 \le\mathfrak A_N^{p-1}m_N.
 \end{aligned}
\]

All the subtracted terms are nonnegative by PB3. Hölder now implies
\(\|\mathfrak A_N\|_p\le p\|m_N\|_p\). PB3 and conditional Jensen
give \(\|m_N\|_p\le\|Z_N\|_p\le\|S^+\|_p\). Monotone convergence
in \(N\) proves PB7. In particular

\[
                         E\mathfrak A_\infty^2\le12V^2.
 \tag{PB8}
\]

The estimate is independent of the number of observed edges and of
\(|K|\). It also makes \(m_n-m_0-\mathfrak A_n\) a uniformly
integrable martingale, since both \(m_n\) and \(\mathfrak A_n\) are
bounded in any one \(L^p\), \(p>1\).

## 4. A variance gate with exponential response error

Fix \(B\ge1\). After each observation inspect the actual upper conditional
variance and stop at

\[
 \tau_B=\inf\{n\ge0:Z_n>BV\},\qquad
 \mathfrak A_{\tau_B}
     =\sum_{j\ge1}\mathbf1_{\{j\le\tau_B\}}\mathfrak a_j.
 \tag{PB9}
\]

If the level is never crossed, \(\tau_B=\infty\) and the complete response
is retained. The crossing observation itself is retained: at every retained
step \(j\), the *previous* prefix satisfies

\[
          0\le d_j\le m_{j-1}\le Z_{j-1}\le BV.
 \tag{PB10}
\]

The fresh lower graph with \(e_j\) additionally deleted also has source
variance at most \(BV\). Ising pairing applies on each such zero-field
quotient, including its actual parallel edges and aggregated weights;
hence its \(2p\)-th source moment is at most
\((2p-1)!!(BV)^p\). The same conclusion holds for a source with absolute
weights at most \(c w_x\), with the additional factor \(c^{2p}\).

The retained response loses at most

\[
 \boxed{\quad
 0\le R_K-E_\psi\mathfrak A_{\tau_B}
 \le V\,r(B),\qquad
 r(B)=\min\{1,\ 3/B,\ 2\sqrt2\,e^{-B/4}\}.
 \quad}
 \tag{PB11}
\]

Here is the stopping argument, including the response weight. Write
\(m_\infty=S^-\) and
\(Z_\infty=E_\varphi[S^+\mid\mathscr F_\infty]\). Optional stopping
of the uniformly integrable martingale supplied by PB7 yields

\[
 \begin{aligned}
 E(\mathfrak A_\infty-\mathfrak A_{\tau_B})
 &=E[(m_\infty-m_{\tau_B})\mathbf1_{\{\tau_B<\infty\}}]\\
 &\le E[Z_\infty\mathbf1_{\{\tau_B<\infty\}}]
   =E_\varphi[S^+\mathbf1_{\{\tau_B<\infty\}}].
 \end{aligned}
 \tag{PB12}
\]

The event in this formula is outside-measurable; the final equality uses
the unchanged original full FK law. On the stopped sigma-field,
\(E[S^+\mid\mathscr F_{\tau_B}]=Z_{\tau_B}\), using the closed
martingale convention on \(\{\tau_B=\infty\}\). On a finite crossing,
\(Z_{\tau_B}>BV\). Thus for every integer \(p\ge2\), Jensen gives

\[
 \begin{aligned}
 E[S^+;\tau_B<\infty]
 &=E[Z_{\tau_B};\tau_B<\infty]\\
 &\le(BV)^{1-p}E[Z_{\tau_B}^p;\tau_B<\infty]
 \le(2p-1)!!\,V B^{1-p}.
 \end{aligned}
 \tag{PB13}
\]

Taking \(p=2\) gives \(3V/B\). A stronger bound follows from the convex
function \(x\mapsto x e^{\lambda x/V}\) on \(x\ge0\). Conditional
Jensen and the crossed level imply

\[
 E[S^+e^{\lambda S^+/V}\mid\mathscr F_{\tau_B}]
 \ge Z_{\tau_B}e^{\lambda Z_{\tau_B}/V}
 \ge e^{\lambda B}Z_{\tau_B}
       \quad\text{on }\{\tau_B<\infty\}.
\]

Integrating and using PB6 proves

\[
 E[S^+;\tau_B<\infty]
       \le V(1-2\lambda)^{-3/2}e^{-\lambda B}.
 \tag{PB14}
\]

Set \(\lambda=1/4\), and use \(R_K\le V\) for the remaining trivial
bound, to obtain PB11. In particular, an ordinary rare-event probability
has not been used to estimate an arbitrarily long sum. PB12 controls its
complete positive compensator before estimating the rare event.

## 5. Original infinite state and actual history average

At the prescribed critical free state, fix a mesh and a nonzero
nonnegative Schwartz source, with \(w_x=|b_a|g(ax)\). Its deterministic
total mass \(W=\sum_xw_x\) is finite; both cluster observables are bounded
by \(W^2\) at this mesh. The original ES representation, the two fixed
\(K\) laws, and their conditional quotient graphs are exactly those
constructed in MH Section 6. MH23 identifies
\(m_n\to S^-\) under the original outside law for every fixed finite
\(K\). PB3 bounds \(m_n\) by a closed \(L^p\) martingale, so the
submartingale and compensator limits above are uniformly integrable.
Thus PB7--PB14 hold for the countable outside enumeration inside the
specified infinite state. No exchange of an infinite outside sum with a
moving free-box or mesh limit is required.

Now draw the complete original source history \(H\sim\nu_a\), with
every zero query retained, and independently draw \(\omega\sim\varphi_c\).
Conditionally on \(H\), apply the proof with \(K=K_H\). Equivalently use
the filtration containing \(H\) from time zero and then its prescribed
outside observations. The full mass variable \(S^+\) has the same
unconditional distribution for every \(H\); in particular \(Z_0=V_a\).
All moment and gate constants are uniform in \(H\), so Tonelli and the
displayed moment bounds give

\[
 \begin{aligned}
 \mathcal R_a^{(B)}
   &:=E_{\nu_a\otimes\varphi_c}\mathfrak A_{\tau_B},\\
 0\le\mathcal R_a-\mathcal R_a^{(B)}
   &\le V_a r(B),\qquad
 E_{\nu_a\otimes\varphi_c}\mathfrak A_\infty^p
      \le p^p(2p-1)!!V_a^p.
 \end{aligned}
 \tag{PB15}
\]

This needs only that the terminal history has a finite queried set almost
surely, already proved by HC and retained in MH. No moment of \(|K_H|\)
is imposed. The variance gate stops the independent outside FK
observation; it does not stop, resample, or alter the source history.

One useful positive finite measure, without dividing by an unknown positive
response, is

\[
 \mathsf L_a(A)
 =\frac1{V_a}E_{\nu_a\otimes\varphi_c}
       \sum_{j\ge1}\mathfrak a_j
                      \mathbf1_{\{(H,\omega,j)\in A\}},
 \qquad \mathsf L_a(\text{all})=\mathcal R_a/V_a\le1.
 \tag{PB16}
\]

PB15 says
\(\mathsf L_a\{j>\tau_B\}\le r(B)\), uniformly in the mesh.
It also bounds the smaller set
\(\{Z_{j-1}>BV_a\}\). Thus prefixes with arbitrarily large source
variance cannot carry a fixed positive portion of the response.

## 6. Preserved positive mass certificate

Use a different letter \(\ell\ge1\) for MH's short queried-path length,
and put \(c_\ell=t^{\ell+1}/(1+t)\). At each exact prefix MH18--MH21
give the pointwise inequality

\[
 \mathfrak a_j\ge c_\ell\chi_{j,\ell}\alpha_j
       \ge c_\ell s^2V_a\chi_{j,\ell}\theta_{j,s},
 \tag{PB17}
\]

where \(\alpha_j\) is the fresh distinct-cluster mass product and
\(\theta_{j,s}\) is MH27's two-mass event. The two conditional FK laws
appearing here are the unchanged MH laws. Explicitly, the original sums are
\[
 \mathcal J_{a,\ell}
   =E_{\nu_a\otimes\varphi_c}\sum_j\chi_{j,\ell}\alpha_j,
 \qquad
 \mathcal T_{a,\ell,s}
   =E_{\nu_a\otimes\varphi_c}\sum_j\chi_{j,\ell}\theta_{j,s}.
\]
The full FK sample here supplies just its actual outside prefix; these are
MH24 and MH28, with the mesh written explicitly. Define
\(\mathcal J_{a,\ell}^{(B)}\) and
\(\mathcal T_{a,\ell,s}^{(B)}\) by restricting their original sums to
\(j\le\tau_B\). The discarded positive terms are bounded by PB15:

\[
 \begin{aligned}
 0\le\mathcal J_{a,\ell}-\mathcal J_{a,\ell}^{(B)}
    &\le c_\ell^{-1}V_a r(B),\\
 0\le\mathcal T_{a,\ell,s}-\mathcal T_{a,\ell,s}^{(B)}
    &\le(c_\ell s^2)^{-1}r(B).
 \end{aligned}
 \tag{PB18}
\]

Their retained terms have the true upper and both true lower conditional
source variances bounded by \(BV_a\). Consequently, for a fixed \(\ell,s\),
any positive limiting lower bound on the original MH certificate can be
retained at a fixed \(B\), with any specified smaller positive margin.
Conversely a retained positive certificate is a lower bound on the full
one. The same statement for the full exterior response is exact:

\[
 \liminf_a\frac{\mathcal R_a}{V_a}>0
 \quad\Longleftrightarrow\quad
 \text{for some fixed }B\ge1,\quad
 \liminf_a\frac{\mathcal R_a^{(B)}}{V_a}>0.
 \tag{PB19}
\]

For example, if the original lower limit exceeds \(r_0>0\), a choice
\(B\ge\max\{1,4\log(4\sqrt2/r_0)\}\) discards at most \(r_0V_a/2\).
The existing Binder lower bound therefore has the usable truncated form

\[
 1-\frac{\mu X_a^4}{3V_a^2}
 \ge\frac{\mathcal F_a+\mathcal R_a^{(B)}}{V_a}
 \ge\frac{\mathcal F_a}{V_a}
             +c_\ell s^2\mathcal T_{a,\ell,s}^{(B)}.
 \tag{PB20}
\]

For clarity, the first inequality uses only [SP]'s exact nonnegative
remainders SP9 and SP11. Sum them with four copies of the fixed summable
nonnegative source. The three labelled pairings give
\(3V_a^2-\mu X_a^4\ge3V_a E_{\nu_a}[V_a-\mu^{K_H}X_a^2]\),
including coincident labels. [HC], HC17--HC19, supplies the complete
two-source history law in the original infinite critical free state;
[HV], HV9, splits its loss as \(\mathcal F_a+\mathcal R_a\).
Then \(\mathcal R_a^{(B)}\le\mathcal R_a\) proves the first part of
PB20, and PB17 proves the second. This uses neither M0 nor SP's upper
error estimate: M0 enters SP16--SP21 only to bound the positive remainder
from above at a quantitative mesh rate.

## 7. Scope and next estimate

PB11 and PB15 are new upper bounds on the discarded **actual positive
response**, uniform through every original mesh and arbitrary finite
history deletion. They do not assume a positive response to prove those
bounds. PB19 explains their use in the positive-amplitude problem: a
successful lower estimate can now concentrate on bounded-variance
conditional graphs, with the original prefix probabilities, instead of
trying to control every rare wired graph statewise.

The truncation does not bound the number of retained prefixes, force
their fresh clusters to have macroscopic mass, bound a source field by
two separate cavity fields, or compare current-cluster mass with FK mass.
It provides no deterministic prefix cutoff uniform in the mesh. It also
does not imply M0 for the original field or for arbitrary translated
probes on each quotient. The actual positive lower bound in PB19 or
PB20 remains the next task. Fixed pure-power normalization, the complete
field limit, Ward amplitude, and full Möbius covariance remain open.

## 8. Source and contribution

* [MH] was read in full through its main proof, Sections 0--9. Its exact
  conditional quotient law, drift MH12--MH13, and lower certificates
  MH18--MH28 are the fixed inputs. Its rare-wiring example is respected.
* [HV], Sections 1--2, supplies the original FK mass observable, independent
  source-history/FK experiment, and the positive split into fragmentation
  and exterior response. No biased completion experiment is used here.
* [M], Sections 3--4 (M10--M15), was read in full. Its complete finite-current
  pairing proof, including repeated labels and fixed-mesh summable sources,
  is the sole moment inequality used in PB5. M0 and the title's one-bump
  transfer are not premises of this manuscript.
* [SP], Sections 1--4 and the source summation through SP21, was read for
  PB20's exact nonnegative remainder. [HC], Sections 0--5, was read for the
  actual critical law, finite FK/parity construction, finite-cluster
  implication, complete source history and fixed-source limiting order.
  HC11's zero-critical-magnetization theorem is retained as its stated
  primary analytic input; this manuscript does not reprove that theorem.
* `/root` suggested the upper conditional-mass martingale as a replacement
  for statewise M0 and contributed the compensator/gate argument. The author
  also derived the compensator moment estimate and developed PB6, the
  exponential gate bound, its actual-history measure, and certificate
  truncation. These are collaborative contributions, not independent review.

[MH]: macroscopic-history-loss.md
[HV]: history-variance-loss.md
[M]: moment-transfer.md
[SP]: source-pair-response.md
[HC]: source-completion-response.md
