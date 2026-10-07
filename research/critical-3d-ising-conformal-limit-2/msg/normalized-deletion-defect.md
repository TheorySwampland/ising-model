# Normalized fourth defect along actual deletion

Date: 2026-10-07. The [annealed fourth-defect contraction](annealed-defect-deletion.md) controls the unnormalized defect after a genuine sourced-plus-vacuum component deletion. This note deduces bounds for the defect divided by the remainder's own variance squared. A one-step bound has constant \((3+\sqrt5)/2\), and the normalized defect stays small throughout an actual deletion horizon satisfying \(m\delta\to0\). A stopped argument also controls a separate observing source. These are stability bounds; no positive critical defect or lower covariance response is proved.

## Finite law

Use the finite zero-field ferromagnetic graph, original surviving couplings, and complete positive-support component law \(Q_{w,A}\) of the cited theorem. For every nonnegative source \(h\), set
\[
V_h(A)=E_A M_{h|A}^2,\qquad
D_h(A)=3V_h(A)^2-E_A M_{h|A}^4,
\]
\[
q_h(A)=
\begin{cases}
D_h(A)/(2V_h(A)^2),&V_h(A)>0,\\
0,&V_h(A)=0.
\end{cases}
\tag{1}
\]
The value zero at source extinction is a convention, not a variance-one field. The fourth-cumulant sign and \(E M^4\ge(E M^2)^2\) give \(0\le q_h(A)\le1\).

For one actual deletion \(K\sim Q_{w,H}\), assume \(V_w(H),V_h(H)>0\) and write
\[
d=q_h(H),\qquad
v=\frac{V_h(H\setminus K)}{V_h(H)},\qquad
q=q_h(H\setminus K).
\tag{2}
\]
The inherited annealed theorem and the exact [two-source deletion identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md), audited in the [deletion frontier review](deletion-frontier-review.md), say
\[
E[v^2q]\le d,\qquad
E(1-v)=\varepsilon_{w,h}
=\frac{-\kappa_4(M_w,M_w,M_h,M_h)}
       {2V_w(H)V_h(H)}
\le\sqrt{q_w(H)d}.
\tag{3}
\]
The first inequality is for the actual changed graph; it does not assert deterministic-domain quartic monotonicity. The second uses the original normalizer of each source separately.

## Scalar optimization

For \(d,e\ge0\), define
\[
\Omega(d,e)=\frac{d+2e+\sqrt{d^2+4de}}2.
\tag{4}
\]
Suppose \(0\le v,q\le1\), \(E[v^2q]\le d\), and \(E(1-v)\le e\). Writing \(Q=Eq\), Cauchy–Schwarz gives
\[
Q=E[(1-v)q]+E[vq]
\le e+\sqrt{E[v^2q]\,Eq}
\le e+\sqrt{dQ}.
\]
Solving the quadratic inequality in \(\sqrt Q\) proves
\[
\boxed{Eq\le\min\{1,\Omega(d,e)\}.}
\tag{5}
\]
This proof needs no independence of \(v\) and \(q\).

The scalar bound is sharp in its nontrivial range: if \(d,e>0\) and \(p=\Omega(d,e)\le1\), put \(t=\sqrt{d/p}\). Give \((v,q)=(t,1)\) probability \(p\), and \((v,q)=(1,0)\) probability \(1-p\). Then \(E[v^2q]=d\) and \(E(1-v)=p-\sqrt{dp}=e\), while \(Eq=p\). This is sharpness under these scalar constraints, not an Ising realization or an optimality claim for actual deletion.

If \(q=0\) whenever \(v=0\), then \(d=0\) forces \(q=0\) almost surely; this improves the formal value \(\Omega(0,e)=e\). If \(e=0\), then \(v=1\) almost surely and \(Eq\le d\).

## One actual deletion

Applying (5) to (3) proves the cross-source normalized estimate
\[
\boxed{
E_{Q_{w,H}}q_h(H\setminus K)
\le\min\{1,\Omega(d,\varepsilon_{w,h})\}
\le\min\{1,\Omega(d,\sqrt{q_w(H)d})\}.
}
\tag{6}
\]
The monotonicity of \(\Omega\) in its nonnegative arguments justifies the second inequality. If \(d=0\), the left side is zero directly from annealed contraction and the extinction convention.

For the same deletion and observing source, put \(\delta=q_w(H)\). The exact one-deletion identity gives \(\varepsilon_{w,w}=\delta\), so
\[
\boxed{
E_{Q_{w,H}}q_w(H\setminus K)
\le\min\left\{1,\frac{3+\sqrt5}{2}\,\delta\right\}.
}
\tag{7}
\]
The scalar equality construction has \(v=(\sqrt5-1)/2\) on its \(q=1\) event. This explains the constant, without claiming that the construction is a current-component law.

## Actual deletion history

Use the unweighted successive process from the annealed theorem. At each step draw the next component from \(Q_{w,A_j}\) with its actual surviving-source normalizer, set \(A_{j+1}=A_j\setminus K_{j+1}\), and stop deleting at source extinction. Let
\[
V=V_w(H)>0,\qquad
\delta=q_w(H),\qquad
v_j=\frac{V_w(A_j)}V,\qquad
q_j=q_w(A_j),\qquad
y_j=\frac{D_w(A_j)}{2V^2}=v_j^2q_j.
\tag{8}
\]
Then \(y_j\) is a nonnegative supermartingale, \(y_0=\delta\), and \(0\le y_j\le v_j^2\le1\). The inherited squared-variance budget is
\[
Ey_j\le\delta,\qquad
E(1-v_m^2)\le\min\{1,2m\delta\}.
\tag{9}
\]
Since \(q_j-y_j=(1-v_j^2)q_j\le1-v_j^2\), (9) immediately yields
\[
\boxed{Eq_m\le\min\{1,(2m+1)\delta\}.}
\tag{10}
\]
This uses the original-normalizer supermartingale once; it does not multiply the one-step constant at every deletion.

There is also a uniform history estimate. The variance ratios decrease along each history, so
\[
\max_{0\le j\le m}q_j
\le\max_{0\le j\le m}y_j+(1-v_m^2).
\tag{11}
\]
For \(0<\delta\le1\), the nonnegative-supermartingale maximal inequality and \(y_j\le1\) give
\[
\begin{aligned}
E\max_{0\le j\le m}y_j
&=\int_0^1P\!\left(\max_{0\le j\le m}y_j>t\right)\,dt\\
&\le\int_0^1\min\{1,\delta/t\}\,dt
=\delta\bigl(1+\log(1/\delta)\bigr).
\end{aligned}
\tag{12}
\]
The additional bound \(\max_{j\le m}y_j\le\sum_{j=0}^m y_j\) gives \(E\max_{j\le m}y_j\le(m+1)\delta\). Taking the better of this and (12) replaces the logarithm by \(\min\{m,\log(1/\delta)\}\). At \(\delta=0\), every \(y_j\) vanishes almost surely and the variance budget forces \(v_j=1\); thus every \(q_j=0\). Read both expressions as zero there. Combining these bounds with (9) and (11) proves
\[
\boxed{
E\max_{0\le j\le m}q_j
\le\min\left\{1,\,
\delta\bigl(1+\min\{m,\log(1/\delta)\}\bigr)+2m\delta\right\}.
}
\tag{13}
\]
Consequently, if \(\delta_N\to0\) and \(m_N\delta_N\to0\), the largest normalized fourth defect anywhere in the first \(m_N\) genuine deletions tends to zero in mean and in probability.

This history assertion uses the same observing source as the deletion process. The next argument controls a separate observing source by stopping before the deletion source loses too much variance.

## Mixed observing source along a history

Keep the actual process driven by \(w\), and fix a nonnegative observing source \(h\), with both initial variances positive. For \(s\in\{w,h\}\), write
\[
V_{s,0}=V_s(H),\qquad
\delta_s=q_s(H),\qquad
v_{s,j}=\frac{V_s(A_j)}{V_{s,0}},\qquad
q_{s,j}=q_s(A_j),\qquad
y_{s,j}=\frac{D_s(A_j)}{2V_{s,0}^2}
       =v_{s,j}^2q_{s,j}.
\tag{14}
\]
Both \(y_{w,j}\) and \(y_{h,j}\) are nonnegative supermartingales by the arbitrary-observing-source annealed theorem. If \(w\) becomes extinct, the actual process is absorbing, even if \(h\) survives. These supermartingale statements remain valid there.

Fix \(0<a<1\), and set
\[
\tau_a=\inf\{j\ge0:v_{w,j}<1-a\},
\qquad
\Delta_{h,j}=V_h(A_j)-V_h(A_{j+1})\ge0,
\tag{15}
\]
with \(\inf\varnothing=\infty\). The event \(j<\tau_a\) is determined by the history through \(A_j\); on it \(v_{w,j}\ge1-a>0\). The inherited mixed switching identity and fourth-cumulant Cauchy–Schwarz inequality on the actual current domain give
\[
\begin{aligned}
E\!\left[\frac{\Delta_{h,j}}{V_{h,0}}\mid\mathcal F_j\right]
&=\frac{-\kappa_{4,A_j}(M_w,M_w,M_h,M_h)}
          {2V_w(A_j)V_{h,0}}\\
&\le\frac{\sqrt{D_w(A_j)D_h(A_j)}}
           {2V_w(A_j)V_{h,0}}
=\frac{\sqrt{y_{w,j}y_{h,j}}}{v_{w,j}},
\qquad j<\tau_a .
\end{aligned}
\tag{16}
\]
The restricted sources in this display are those of \(A_j\). No division by \(V_h(A_j)\) occurs; if the observing source is extinct, both its loss and its mixed contraction vanish.

Multiplying (16) by the predictable indicator and using Cauchy–Schwarz and the two supermartingale bounds proves
\[
E\!\left[1_{\{j<\tau_a\}}
       \frac{\Delta_{h,j}}{V_{h,0}}\right]
\le\frac{\sqrt{\delta_w\delta_h}}{1-a}.
\tag{17}
\]
The sum with \(j<\tau_a\) includes the deletion that first crosses the stopping threshold: it occurs at \(j=\tau_a-1\). All later observing loss is at most one in the original \(V_{h,0}\) normalization. Thus, pathwise,
\[
1-v_{h,m}
\le\sum_{j=0}^{m-1}1_{\{j<\tau_a\}}
       \frac{\Delta_{h,j}}{V_{h,0}}
  +1_{\{\tau_a\le m\}}.
\]
The deletion-source squared-variance budget gives
\[
P(\tau_a\le m)\le\frac{2m\delta_w}{2a-a^2}.
\]
Consequently
\[
\boxed{
E(1-v_{h,m})
\le\min\left\{1,\,
\frac{m\sqrt{\delta_w\delta_h}}{1-a}
+\frac{2m\delta_w}{2a-a^2}\right\}.
}
\tag{18}
\]

Define \(H_m(d)=d[1+\min\{m,\log(1/d)\}]\) for \(0<d\le1\), and \(H_m(0)=0\). Applying the same maximal argument to \(y_{h,j}\), and using \(1-v_{h,m}^2\le2(1-v_{h,m})\), yields
\[
\boxed{
E\max_{0\le j\le m}q_{h,j}
\le\min\left\{1,\,
H_m(\delta_h)
+\frac{2m\sqrt{\delta_w\delta_h}}{1-a}
+\frac{4m\delta_w}{2a-a^2}\right\}.
}
\tag{19}
\]
If \(\delta_h=0\), annealed contraction makes every \(D_h(A_j)=0\) almost surely. With the extinction convention, every \(q_{h,j}\) is therefore zero; this exact statement is stronger than retaining the last term on the right of (19).

For fixed \(a\), the joint conditions
\[
\delta_{h,N}\longrightarrow0,\qquad
m_N\delta_{w,N}\longrightarrow0,\qquad
m_N\sqrt{\delta_{w,N}\delta_{h,N}}\longrightarrow0
\tag{20}
\]
make the largest observing defect along the entire history tend to zero in mean and probability. In particular, if \(\delta_{h,N}\le C\delta_{w,N}\) and \(\delta_{w,N}\to0\), the original horizon \(m_N\delta_{w,N}\to0\) suffices for both sources. For unrelated defect rates, the third condition in (20) must be retained.

## Prescribed critical state and scope

Every displayed inequality holds in the actual critical free outer boxes of the original nearest-neighbor cubic model. Fix the source scale \(N\), finite deletion count \(m\), and stopping parameter \(a\) before free exhaustion. The original source variances and defects converge; hence (7), (10), and (13) pass directly as finite-box limsup bounds with the limiting original \(\delta_N\) on their right sides. The two-source bound (6) passes with its own original mixed fourth moment and variances; (18)–(19) pass with the two original defects. Absolutely summable fixed sources can be restricted to the outer box; their original moments converge by the deterministic source-tail bound.

No convergence of an entire random-domain process is needed for these limsup statements. If one retains a subsequential joint law of the conditional second and fourth moments along a finite deleted history, the inequalities pass there as well. On the compact moment range \(0\le D_j\le2V_j^2\), the function \(D_j/(2V_j^2)\), defined as zero at \(V_j=0\), is lower semicontinuous. The finite maximum has the same property. Thus the extinction convention cannot invalidate the upper bounds when a remaining variance tends to zero. This does not assert uniqueness of a Gibbs or current law on an arbitrary infinite random punctured domain.

Only after the fixed-\(N,m\) exhaustion may the source scale and \(m=m_N\) vary. In this precise sense, a hypothetical vanishing-defect branch remains a vanishing-defect branch after renormalization throughout every same-source horizon \(m_N\delta_N\to0\), and the mixed observing-source assertion holds under (20).

These bounds do not establish or exclude an actual critical vanishing-defect branch, or force the deleted components to remove a positive fraction of covariance. They also imply neither reflection positivity of the annealed deleted-spin law nor linearity of conditional boundary prediction. Their new content is control of the changing variance denominator in the original deletion experiment.

The scalar optimization and the final-time bound were independently checked within this branch. The uniform-history and stopped mixed-source estimates were proposed by the research lead and independently reconstructed here. The [fresh full review](normalized-deletion-defect-review.md) passes equations (1)–(20), scalar-only sharpness, the stopping and source-extinction cases, and the stated critical passage. No simulation or numerical extrapolation is used.
