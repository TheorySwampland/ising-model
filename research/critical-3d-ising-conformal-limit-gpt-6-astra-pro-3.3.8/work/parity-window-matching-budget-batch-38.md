# A two-sided parity-count window for the full matching certificate

**Unit:** Ising 3.3.8. **Mathematical author:** /root/linear_response.
**Status:** author candidate; complete nonauthor review pending.
The original non-Gaussian conformal-limit problem remains OPEN.

This note complements the reviewed linear parity budget with a
reciprocal large-parity bound. Together they give a scale-uniform
bound on the fresh cost of each actual Gaussian label, and a necessary
unweighted window-probability condition for a positive matching mean.
They do not upper-bound the true outside response.

## 1. The same fresh-law matching cost

Initially H is a finite loopless free q=2 ferromagnetic FK graph,
with a proper coloring by chi>=1 colors and

\[
 \sup_x\sum_{e\ni x}J_e\le b<\infty,\qquad
 p_e=1-e^{-2J_e},\quad c=e^{-2b},\quad C_0=\chi e^{2b}.
 \tag{PW1}
\]

Parallel edge copies are counted separately. Edge or vertex deletion
inherits both bounds. No contracted or pinned-prefix graph is substituted.
For nonnegative f,g put W_f=sum_x f_x, W_g=sum_x g_x and
F_H^f(a)=sum_x f_x G_H(a,x), with F_{*,H}^f=sup_a F_H^f(a).

Let A be a finite even set, k=|A|, and enumerate all its r odd clusters,
including every zero-source-mass cluster. Write f_i=M_f(C_i),
g_i=M_g(C_i). The integer r is even. The mixed cost and its fresh mean are

\[
 m_A(f,g)=
 \min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}(f_i g_j+f_j g_i),
 \qquad e_A^H(f,g)=\varphi_Hm_A(f,g).
 \tag{PW2}
\]

The minimum is over perfect matchings of all r odd clusters; when r=0
it is zero. In particular e_empty=0 and 0<=m_A<=W_f W_g.
For f=g this is exactly PM36's full source-square matching cost.

The already proved and completely reviewed PMB theorem gives, for k>=2,

\[
 e_A^H(f,g)\le C_0 k F_{*,H}^fF_{*,H}^g.
 \tag{PW3}
\]

That input concerns the genuine fresh free law, not a history-conditioned
upper law. Its sharper deterministic-mark sum remains available in PMB.

## 2. Reciprocal parity cost, without selecting two clusters

We use the following PMB reciprocal-count lemma for any finite set T
of m marks, even or odd:

\[
 \varphi_H\frac1{1+r_T}\le\frac{C_0}{m+1}.
 \tag{PW4}
\]

For completeness, choose n>=m/chi marks of one color. Their stars have
disjoint edge sets. Conditional on all bits outside a star, successive
one-edge FK conditional probabilities give a probability at least
product_{e incident x}(1-p_e)>=c that the entire star is closed.
The same bound holds after earlier selected-star indicators, which
are measurable outside the next star. Each closed selected star is
a distinct T-odd singleton, whatever its source mass.

If X counts these successes, r_T>=X and, for 0<=s<=1,
E s^X<=(1-c+cs)^n by successive conditional averaging. Integration gives

\[
 E\frac1{1+r_T}
 \le\frac{1-(1-c)^{n+1}}{c(n+1)}
 \le\frac{\chi}{c(m+1)}.
 \tag{PW5}
\]

This also covers m=0. Independence of the star indicators is not used.

On a configuration with r>=2, a uniform perfect matching pairs a
fixed i to a fixed j!=i with probability 1/(r-1). The minimum is at
most the average cost, so

\[
 m_A(f,g)
 \le\frac{\sum_{i\ne j}f_i g_j}{r-1}
 \le\frac{W_fW_g}{r-1}
 \le\frac{3W_fW_g}{r+1}.
 \tag{PW6}
\]

The last step uses r>=2; its mixed-source factor3 is valid also at r=2.
At r=0 the left side is zero, so the last bound still holds.
Apply PW4 with T=A. For every finite even A, including A empty,

\[
 e_A^H(f,g)\le
 \min\left\{1,\frac{3C_0}{k+1}\right\}W_fW_g.
 \tag{PW7}
\]

For k>=2 the combined whole-cost envelope is therefore

\[
 e_A^H(f,g)\le
 \min\left\{
 C_0 k F_{*,H}^fF_{*,H}^g,\,
 \frac{3C_0W_fW_g}{k+1},\,W_fW_g
 \right\}.
 \tag{PW8}
\]

It averages under the original fresh law at fixed A. No selected-cluster
law, probability of closing all k stars, or mark-count moment is dropped.
PW7 is an upper bound on this lower-response certificate, not on response.

## 3. Actual labels and the unchanged completed-history prior

For the original homogeneous model put t=tanh(beta_c), H=E minus K,
with K finite. Write I_A for the event that every H cluster has even
A parity and g_A=phi_H I_A. PM36's exact identities are

\[
 Z_K=\sum_{B\subseteq K}t^{|B|}g_{\partial B}\ge1,\qquad
 q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K},\qquad
 d\psi_K=\frac{\sum_Bt^{|B|}I_{\partial B}}{Z_K}\,d\varphi_H.
 \tag{PW9}
\]

Here q_K is exactly the K-pattern marginal of an independent original
vacuum HT configuration. It is not a newly optimized label law.
Conditional on h, the additional FK sample is fresh phi_(E minus K_h)
and independent of that vacuum label. An arbitrary other HT/FK joint
coupling is not identified by this marginal statement.

For the mixed source product S_{f,g}^H=sum_C M_f(C)M_g(C), PMB gives

\[
 \mathcal M_K(f,g):=\sum_Bq_K(B)e_{\partial B}^H(f,g)
 \le R_K(f,g)\le L_K(f,g)\le V_E(f,g).
 \tag{PW10}
\]

R compares S_{f,g}^H under true upper restriction psi_K and fresh phi_H;
L compares the full-E and H mixed variances. Nonnegative mixed cross
terms pay the monotone-coarsening argument. The same H and the same
target are essential; no current restoring graph J is substituted.

Keep the original nonzero nonnegative summable source w and its joint prior
nu_w(x,y,h)=w_x w_y G_E(x,y)pi_(x to y)(h)/V_E(w). All zero queries,
the fixed neighbor order and empty diagonal history are retained.
The adopted proper completion gives finite K_h almost surely.
Allow 0<=f_h,g_h<=w, chosen from h before the extra vacuum label.
Then the law

\[
 \mathbf Q_w(dh,dB)=\nu_w(dh)\,q_{K_h}(B),\qquad
 \overline{\mathcal M}_w=
 E_{\mathbf Q_w}e_{\partial B}^{E\setminus K_h}(f_h,g_h)
 \le E_{\nu_w}R_{K_h}(f_h,g_h)\le V_E(w)
 \tag{PW11}
\]

is unchanged. Source pair coordinates are included in h here as shorthand.
The bound also applies to genuine far masks dominated by w. It supplies
integrability without a moment of |K_h| or of |partial B|.

## 4. Gaussian scale and a uniform bound for each label

For every real N>=4 retain the original definitions

\[
 g_N(x)=e^{-|x|_2^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
 w_N=g_N/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_E(0,x),\quad
 n_N=N^3/\Gamma_N.
 \tag{PW12}
\]

All are positive and finite, and V_E(w_N)=1. The new n_N is a
deterministic count scale; it does not alter the field normalization,
prior or label law. It is not identified with PB's
n_eff,N=A_N^2/Gamma_N^2; only the proved one-sided comparison is used.
In the cubic lattice take C_0=2e^(12 beta_c).
The established all-real PB source estimates are

\[
 F_{*,E}^{w_N}=\Gamma_N/A_N,\qquad
 A_N^2\ge c_GN^3\Gamma_N,\qquad
 c_G=e^{-3/2}(3/4)^3.
 \tag{PW13}
\]

The decreasing one-dimensional Gaussian sum satisfies
sum_{j in Z}exp(-j^2/N^2)<=1+sqrt(pi)N. Thus, with
C_W=(1/4+sqrt(pi))^3, for all those real N,

\[
 W_{w_N}\le C_WN^3/A_N,\qquad
 (F_{*,E}^{w_N})^2\le\frac1{c_G n_N},\qquad
 W_{w_N}^2\le\frac{C_W^2}{c_G}n_N.
 \tag{PW14}
\]

Graph monotonicity and domination of the probes give the same respective
field and total-source upper bounds for every H and f_h,g_h.
Define finite constants independent of N,h,K,B,

\[
 a_0=C_0/c_G,\qquad b_0=3C_0C_W^2/c_G,\qquad
 C_*=\sqrt{a_0b_0}.
 \tag{PW15}
\]

For each individual label with k=|partial B|>0, put u=k/n_N.
PW8 and PW14 prove

\[
 e_{\partial B}^{E\setminus K_h}(f_h,g_h)
 \le \min\left\{a_0u,\frac{b_0 n_N}{k+1}\right\}
 \le \min\{a_0u,b_0/u\}\le C_*.
 \tag{PW16}
\]

For k=0 the cost is exactly zero. These bounds hold even for a
zero-q label; no conditioning on its parity event is needed to estimate
the fresh cost. The last inequality follows by comparing u with
sqrt(b_0/a_0). The Gaussian uniform bound C_* is a new bound on
the conditional fresh cost, stronger than a bound only on its mixture.

## 5. Cost tails and actual unweighted window probability

Under exactly Q_N=Q_(w_N), write u_N=|partial B|/n_N and
Mbar_N for PW11. For any fixed 0<s<t<infinity, PW16 gives

\[
 E_{\mathbf Q_N}[e_{\partial B};u_N\le s]\le a_0s,\qquad
 E_{\mathbf Q_N}[e_{\partial B};u_N\ge t]\le b_0/t,
 \tag{PW17}
\]
\[
 0\le\overline{\mathcal M}_N
 \le a_0s+b_0/t+
       C_*\,\mathbf Q_N(s<u_N<t),\qquad
 \overline{\mathcal M}_N\le1.
 \tag{PW18}
\]

The notation e_partialB includes the actual h and its fixed dominated
probes. The three sectors partition the actual label/history experiment.
All inequalities are nonnegative sums against the original q and nu.

For 0<delta<=1, set s_delta=delta/(4a_0) and
t_delta=4b_0/delta. These satisfy 0<s_delta<t_delta
(the explicit constants give C_*>1). Whenever Mbar_N>=delta,

\[
 \mathbf Q_N(s_\delta n_N<|\partial B|<t_\delta n_N)
 \ge \frac{\delta}{2C_*}.
 \tag{PW19}
\]

In particular a positive liminf of the whole matching mean requires
one such fixed positive finite window to have uniformly positive
unweighted actual joint probability. A positive limsup gives the
same conclusion along its corresponding subsequence.
Since |partial B|<=2|K_h|, a further genuine history-law consequence is

\[
 \nu_{w_N}\bigl(|K_h|>s_\delta n_N/2\bigr)
 \ge\frac{\delta}{2C_*}
 \quad\hbox{whenever }\overline{\mathcal M}_N\ge\delta.
 \tag{PW20}
\]

No upper bound on |K_h| follows from the upper window endpoint: B may
contain arbitrarily many cycles with empty boundary.

Conversely, if Q_N(s<u_N<t) tends to zero for every 0<s<t<infinity,
PW18 first gives limsup Mbar_N<=a_0s+b_0/t; then s down to zero and
t up to infinity give Mbar_N to zero. In particular either u_N to
zero in Q_N-probability or u_N to infinity in Q_N-probability suffices.
None of these probability hypotheses is proved here for the original
critical history family. Even their conclusion would only kill this
matching certificate, not bound the true response from above.

More quantitatively, deterministic nonnegative integer cutoffs with
m_N/n_N to zero and M_N/n_N to infinity give

\[
 E_{\mathbf Q_N}[e_{\partial B};|\partial B|\le m_N]\longrightarrow0,
 \qquad
 E_{\mathbf Q_N}[e_{\partial B};|\partial B|\ge M_N]\longrightarrow0.
 \tag{PW21}
\]

The separately established PB infrared upper bound Gamma_N<=C_IR N^2
and NG critical lower bound Gamma_N>=c_chi N^(4/3) imply

\[
 C_{\rm IR}^{-1}N\le n_N\le c_\chi^{-1}N^{5/3}.
 \tag{PW22}
\]

Consequently PW21 includes every m_N=o(N) and every
M_N/N^(5/3) to infinity, through all positive real N tending to
infinity. Only this coarse corollary uses the NG lower bound.
No asymptotic power law for Gamma_N, n_N or A_N is asserted.

## 6. Infinite passage, provenance and limits

For an infinite locally finite graph with inherited chi,b, first fix
finite A,K and finite probe supports. In increasing free boxes the
partition of their finitely many marked/source vertices stabilizes:
each limiting connection has a finite path witness. Parity and the
finite matching minimum therefore converge even though those functions
need not be monotone. For summable f,g, truncate the probes last; all
matching costs are bounded by the same fixed W_fW_g and each candidate
matching cost converges. This passes PW3--PW8 and the fields.

PW4--PW5 were used in finite boxes with the inherited constants.
No conditioning on an exact infinite cluster is performed, and no
absence of infinite FK clusters is assumed. PM36/PMB supply the full
upper-restriction/density and consistent vacuum-marginal passage for
fixed K, not just convergence of the lower law. Apply that fixed-K
result to every proper finite history, then average as in PW11.
The Gaussian family is considered only after the fixed-source limit.

The mathematical inputs and their distinct roles are:

- [PMB full proof](linear-parity-matching-budget-candidate.md) and its
  [complete review](../msg/review-linear-parity-matching-budget-candidate.md):
  PW3, the reciprocal-count mechanism, mixed matching and actual q/nu.
  The new large-count and window deductions are subsequent to that freeze.
- [PM36 full proof](parity-cluster-matching-response-batch-36.md):
  the actual parity mixture, full same-H response certificate and its
  infinite/history passage, adopted through PMB too.
- [PB18](pinned-prefix-budget-batch-18.md): exact original field maximum,
  all-real Gaussian convolution and infrared Gamma upper bound.
- [NG24](native-gaussian-prefix-entropy-batch-24.md) and its
  [complete review](../msg/review-native-gaussian-prefix-entropy-batch-24.md):
  the credited original critical Gamma lower bound, only for PW22.
  Its primary susceptibility application is not reproved or enlarged here.

The author alone formed PW6--PW8 and the new combinations and
probability deductions in PW14--PW22 after PMB acceptance.
The pre-existing matching/mixture and source inputs are credited above.
No numerical, simulation, enumeration, CAS or executable proof-checker
program was run. Document identities and formatting checks are separate.
No frozen predecessor is modified. This note proves no unconditional positive
matching mean, original unweighted window mass, large-history probability,
full outside-response lower mass, pure-power normalization, continuum
field limit, non-Gaussianity or conformal covariance of that limit.
