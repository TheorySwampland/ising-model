# Thermal occupation certificates and the exact loss of a TC-based attempt

2026-10-08 UTC. Scratch author-side route calculation by foundation_audit. This is a finite comparison and a diagnosis of one attempted critical application, not a new positive capacity theorem. The frozen PL/CI/PC/PF manuscripts are unchanged.

## 1. A legitimate finite capacity certificate from old SCO and NB

Let \(G\) be a finite zero-field ferromagnet with unchanged nonzero nonnegative source \(w\), covariance \(G_{ij}\), potential \(F=Gw\), variance \(V=w^{\mathsf T}Gw\), and original one-current positive root component \(T\). Use the original ordered physical endpoint law throughout.

For every interaction edge \(e=\{u,v\}\), old SCO (5.6a), smeared in CI12, gives

\[
 d_e:=1-\frac{V_{G\setminus e}(w)}V
 =\frac{\sinh J_e}
        {\cosh J_e-\sinh J_eG_{uv}}
           \partial_{J_e}\log V
 \le\Pr(n_e>0,\ u,v\in T).
 \tag{TH1}
\]

The derivative is finite-volume at fixed \(w\). It is not an infinite-volume derivative or a change in source scale.

Choose any deterministic lower occupation vector \(r_i\) obtained from these bounds and the old endpoint/deletion certificates, for example

\[
 r_i=\max\left\{
       \frac{2w_iF_i-w_i^2}{V},\
       1-\frac{V_{G\setminus\{i\}}(w)}V,\
       \max_{e\ni i}d_e
            \right\}.
 \tag{TH2}
\]

The empty maximum over incident edges is zero. Each entry satisfies
\(0\le r_i\le p_i^+:=\Pr(i\in T)\).
The vertex-deletion and edge-response inequalities are credited to SCO; taking their maximum adds no new model input.

For any deterministic \(\alpha_i\ge0\) supported where \(F_i>0\), use the current-adapted **spin trial coefficients**

\[
 b_i(T)=\frac{\alpha_i}{F_i}1_{\{i\in T\}}.
\]

They are supported in the observed set and have nonnegative sign. The old RC/NB Rayleigh and Cauchy argument gives

\[
 E\operatorname{Cap}_w(T)
 \ge
 \frac{(\sum_i\alpha_i p_i^+)^2}
      {V\sum_{i,j}
          \alpha_i\alpha_j
          \frac{G_{ij}}{F_iF_j}p_{ij}^+},
 \qquad p_{ij}^+=\Pr(i,j\in T).
 \tag{TH3}
\]

If the numerator vanishes, the corresponding lower certificate is defined as zero. The original full-Q upper two-visit inequality and \(T\subset C\) give

\[
 \boxed{
 E\operatorname{Cap}_w(T)
 \ge
 \frac{(\alpha\cdot r)^2}
      {2\sum_{i,j}\alpha_i\alpha_jG_{ij}^2}.
 }
 \tag{TH4}
\]

Thus old source-averaged deletion/thermal lower bounds can indeed be combined with the available two-visit bound to produce a source-preserving actual-\(G\) capacity certificate. This is precisely the existing NB observer mechanism with a proved lower bound on its first moment, not a new general capacity principle.

For a finite support, the denominator is a positive definite quadratic form unless \(\alpha=0\): \(G_{ij}^2\) is the covariance of \(\sigma_i\sigma_i'\) under two independent original spin samples, and the resulting spin vector has full support. Optimizing (TH4) is therefore the well-defined nonnegative quadratic program

\[
 \Gamma_G(r)
 =\sup_{\alpha\ge0,\ \alpha\ne0}
        \frac{(\alpha\cdot r)^2}{2\alpha^{\mathsf T}
                                  (G\circ G)\alpha}
 \le E\operatorname{Cap}_w(T)
 \le2\delta_w-\delta_w^2.
 \tag{TH5}
\]

An unconstrained inverse-matrix formula is not substituted for this nonnegative optimization. A useful critical conclusion requires a quantitative lower bound on \(\Gamma_G(r)\), or a smaller actual pair energy in (TH3). No such bound follows merely from writing this program.

## 2. Why a direct use of the proved source Harnack bound does not pay the thermal term

There was one concrete candidate for supplying that lower bound: use the already proved even-source Harnack inequality to make the local thermal response close to its Wick term under \(\delta_w\to0\).

Define

\[
 Q_w(u,v)=-\kappa_4(X_w,X_w,\sigma_u,\sigma_v)\ge0.
\]

At fixed finite \(G,w\),

\[
 \partial_{J_{uv}}\log V
  =\frac{\operatorname{Cov}(X_w^2,\sigma_u\sigma_v)}V
  =\frac{2F_uF_v-Q_w(u,v)}V.
 \tag{TH6}
\]

All terms are actual original-spin expectations.

The old exact-singleton-product-transport theorem, whose three-port specialization is the general four-cumulant source Harnack inequality, says for each changed singleton argument

\[
 Q_w(u,z)\ge G_{zv}Q_w(u,v).
\]

Its repeated-argument scope is already established by that theorem; it is not re-proved by the later finite-corner enumeration. Nonnegative smearing in \(z\) gives

\[
 Q_{3w}(u):=-\kappa_4(X_w,X_w,X_w,\sigma_u)
        \ge F_v Q_w(u,v).
\]

Apply the same source Harnack inequality to the remaining singleton \(u\) and smear it with the original \(w\). Since
\(-\kappa_4(X_w,X_w,X_w,X_w)=2\delta_wV^2\),

\[
 Q_w(u,v)\le\frac{2\delta_wV^2}{F_uF_v}
 \quad\text{when }F_uF_v>0.
 \tag{TH7}
\]

In terms of \(g_{uv}^{\rm src}=F_uF_v/V\), this yields only

\[
 \partial_{J_{uv}}\log V
 \ge2g_{uv}^{\rm src}
          \left(1-\frac{\delta_w}{(g_{uv}^{\rm src})^2}\right).
 \tag{TH8}
\]

GKS already supplies the lower bound zero if this expression is negative. The two source transports therefore lose the square of a small normalized source potential. They do not make the local cumulant negligible from \(\delta_w\to0\) alone.

The exact old Harnack source used here is same-unit exact-singleton-product-transport.md, baseline blob d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337, with its complete review 9044a2f048005a49d224219b5d9137682ca9caee. Both were audited earlier in this continuation. TC supplied a later positive three-current/coefficient application of that already proved physical inequality; the inequality is not claimed as newly discovered here.

## 3. On the actual critical Gaussian source, this particular lower bound is eventually vacuous

Now adopt the actual critical three-dimensional free state and the original full Gaussian source at a fixed real \(R\). The already proved RC/IB Gaussian comparisons give

\[
 \lambda=F_0,\qquad
 \lambda w_i\le F_i\le\lambda,\qquad
 V\asymp\lambda R^3.
 \tag{TH9}
\]

For nearest-neighbor \(u,v\) in a fixed central \(R\)-box,

\[
 g_{uv}^{\rm src}\asymp u_R:=\frac{\lambda}{R^3}.
 \tag{TH10}
\]

The original critical infrared upper bound gives \(\lambda\le CR^2\), hence \(u_R\to0\). These are adopted RC/IB model inputs. No claim that the source covariance in an arbitrary punctured domain satisfies them is made.

There is already an elementary original-law lower bound on the defect that must also be retained. The old odd component contains its original first physical mark \(a\). Its singleton normalized prediction is \(F_a^2/V\), and the first-mark marginal is \(w_aF_a/V\). Old NA/NP therefore imply

\[
 2\delta_R\ge
 E\operatorname{Cap}_w(S)
 \ge\frac{\sum_a w_aF_a^3}{V^2}
 \ge c\frac{\lambda}{R^3}=c u_R.
 \tag{TH11}
\]

The final inequality uses
\(F_a\ge\lambda w_a\),
\(V\le\lambda\sum_a w_a\),
\(\sum w_a^4\asymp R^3\) and
\(\sum w_a\asymp R^3\).
This is an old marked-observation consequence; it is not a new macroscopic non-Gaussian lower bound.

Combining (TH10) with (TH11),

\[
 \frac{\delta_R}{(g_{uv}^{\rm src})^2}
 \ge \frac{c}{u_R}\longrightarrow\infty.
 \tag{TH12}
\]

Thus the lower expression in (TH8) is eventually negative on these central edges. After taking its maximum with the already known GKS lower bound zero, it yields **no positive thermal certificate at all**, even on a hypothetical \(\delta_R\to0\) branch. This is stronger than merely saying a rate has not been proved: the tiny-defect threshold required by this particular two-Harnack estimate conflicts with the already retained marked-observation lower bound.

It does not refute a true positive local thermal response or a positive capacity. It rules out this direct attempted use of the absolute source Harnack inequality as a way of obtaining that response.

## 4. The precise remaining inputs

Equation (TH3) keeps the actual one-current pair energy. Replacing it by the full-Q bubble in (TH4) can be too costly when the first-current occupation scale is smaller. A successful route could supply a matched two-visit estimate directly for the observed one-current set, or construct another trial measure whose original-\(G\) energy is small. The preceding calculation proves neither.

Thermal responses alone also need not describe all positive-component occupation. For the valid finite source \(w=1_{\{a\}}\), \(V=1\) for every coupling, so every \(d_e\) in (TH1) is zero, although the rooted first vacuum current can have positive edges and \(\operatorname{Cap}_w(T)=1\) because it always contains \(a\). This is why the response certificates are sufficient lower certificates and not equalities for \(T\). The example is not the full Gaussian critical source and does not invalidate a model-specific estimate.

The known native thermal identity NT8–NT12 already retains a distinct positive even-component remainder for the **odd** observation. Its source law and its energy have to be preserved; assigning it the complete positive component's law would be another change of problem. No new critical magnitude for that remainder is supplied here.

All finite derivatives above are used before exhaustion. If used as critical inputs, they mean the corresponding fixed-\(R\) covariance sums after the established fixed-source and summable-source passage, not an unproved differentiation of an infinite susceptibility at criticality. The formula (TH12) uses only already established fixed-\(R\) moments and source Harnack bounds.

The useful conclusion of this attempt is limited and explicit: old SCO plus old NB yields the actual capacity certificate (TH4), but the general source Harnack theorem cannot make its local thermal response positive at the critical Gaussian scale through the direct bound (TH8). A new relative-response or matched-energy estimate is required.

