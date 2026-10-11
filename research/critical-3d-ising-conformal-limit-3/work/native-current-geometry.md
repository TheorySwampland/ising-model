# Native tube escape and the probe screening gap

Date: 2026-10-12. Batch baseline: \(\texttt{acdbeaf7}\). The [entry](../ENTRY.md) was reread in full. The [simultaneous mesoscopic transfer](native-current-transfer.md) already pays the source normalizers and the total error of an independent probe family. This note studies geometry under the unchanged native law.

The new native conclusion is a confinement bound. If each ordered source pair prescribes at most \(M\) coordinate-monotone paths before its current is sampled, then

\[
 \boxed{\displaystyle
 Q_w\{S\text{ lies within sup-distance }r
       \text{ of one prescribed path}\}
 \le
 C\frac{\|w\|_2^2}{V_w}
       (r+1)^4[1+\log M]^2.}
 \tag{1}
\]

Here \(S\) is the marked odd component of one original sourced current, with the original correlation-weighted source-pair law. For the fixed smooth diffuse source, the right side is
\(C_f(r+1)^4[1+\log M]^2/\chi_N\).
The proof improves the correlation decay inside each prescribed tube from an exponential cutset cost to a length divided by \(r^2\) cost. A separate exact first-moment bound shows why paid probe families still cannot uniformly screen every thin crossing set.

Neither conclusion provides a native capacity floor. In particular, the family of paths cannot be chosen from the observed component without paying for all its possible choices.

## Source and inherited confinement identity

Work first in a finite free subgraph \(H\subset\mathbb Z^3\), with every present nearest-neighbor coupling equal to the original \(\beta_c\). Put \(t=\tanh\beta_c\). For a nonzero nonnegative source \(w\) supported in \(H\), write

\[
 M_w=\sum_xw_x\sigma_x,\quad
 V_w=E_HM_w^2,\quad W=\sum_xw_x,\quad
 G_H(x,y)=E_H(\sigma_x\sigma_y).
 \tag{2}
\]

The native law \(Q_w\) chooses ordered marks \((a,b)\) with probability
\(w_aw_bG_H(a,b)/V_w\), then a sourced current of boundary
\(\{a\}\mathbin\triangle\{b\}\). Its odd-edge graph has a marked component \(S\) containing both marks. Repeated marks cancel from the parity boundary but remain marked vertices.

For \(a,b\in D\subseteq H\), the exact inherited comparison is

\[
 \boxed{\displaystyle
 P_H^{ab}(S\subseteq D)
 \le\frac{G_D(a,b)}{G_H(a,b)}.}
 \tag{3}
\]

Only feasible source pairs are used. This is the fixed-pair specialization of [the complete native-record domination, equations (3)–(6)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#1-finite-experiment-retain-the-entire-marked-component). Its normalization is worth retaining explicitly.

Let
\(Y_U=\sum_{\eta\subset E(U):\,\partial\eta=\varnothing}t^{|\eta|}\)
be the even-parity partition polynomial, rather than the current partition with its hyperbolic factors. A legal complete parity record \((a,b,S,\xi)\) has conditional probability

\[
 P_H^{ab}(a,b,S,\xi)
 =\frac{t^{|\xi|}}{G_H(a,b)}
       \frac{Y_{H\setminus S}}{Y_H}.
 \tag{4}
\]

The inherited even-partition insertion argument gives
\(Y_{H\setminus S}/Y_H\le Y_{D\setminus S}/Y_D\) for \(S\subseteq D\).
Substitute this in (4), identify the correctly normalized \(D\)-record law, and sum its records to obtain (3). No source correlation is dropped before the original pair weights are included.

## Critical correlation inside a monotone tube

For lattice endpoints \(a,b\), fix a coordinate-monotone nearest-neighbor path
\(\gamma=(\gamma_0=a,\ldots,\gamma_n=b)\), so \(n=|a-b|_1\).
For an integer \(r\ge0\), let

\[
 T(\gamma,r)=
 \{x\in\mathbb Z^3:\operatorname{dist}_\infty(x,\gamma)\le r\}.
 \tag{5}
\]

There are model-dependent constants \(c,C>0\), uniform in the path, endpoints, and radius, such that the actual free Ising correlation on this induced finite tube obeys

\[
 \boxed{\displaystyle
 G_{T(\gamma,r)}(a,b)
 \le\frac{C}{1+n}
       \exp\!\left[-\frac{cn}{(r+1)^2}\right].}
 \tag{6}
\]

The geometric input is inherited from [the monotone-tube construction, equations (TG17)–(TG18)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-domain-confinement.md#5-mark-adapted-monotone-tube-geometry). Choose signs \(\varepsilon_j\in\{-1,1\}\) for the three coordinate directions of \(\gamma\), with either sign allowed in an unchanged coordinate, and set

\[
 h(x)=\sum_{j=1}^3\varepsilon_j(x_j-a_j).
 \tag{7}
\]

Then \(h(\gamma_k)=k\). If a tube vertex \(x\) has \(h(x)=j\), choose \(\gamma_i\) at sup-distance at most \(r\). One has \(|i-j|\le3r\), and monotonicity places \(x\) within sup-distance \(4r\) of
\(\gamma_{\max(0,\min(j,n))}\).
Specifying two coordinates determines the third on this height plane. Thus every integer height section contains at most \((8r+1)^2\) vertices, including sections outside the endpoint height interval.

For any \(z\in T=T(\gamma,r)\) and integer \(L\ge1\), define the induced slab

\[
 A_z=T\cap\{x:|h(x)-h(z)|\le L\}.
 \tag{8}
\]

Its edge boundary within \(T\) has at most \(6(8r+1)^2\) edges. Each internal boundary endpoint \(p\) has
\(|p-z|_\infty\ge L/3\).
Domain GKS and the original critical infrared bound therefore give

\[
 G_{A_z}(z,p)\le G(p-z)
 \le\frac{C_{\rm IR}}{1+|p-z|_\infty}
 \le\frac{3C_{\rm IR}}{L+1}.
 \tag{9}
\]

Use the finite-volume modified Simon inequality

\[
 G_T(z,y)\le
 \sum_{\substack{p\in A_z,\ q\in T\setminus A_z\\p\sim q}}
 t\,G_{A_z}(z,p)G_T(q,y)
 \quad(y\notin A_z).
 \tag{10}
\]

The finite version used here appears before the infinite-volume limits in the proof of [Duminil-Copin–Tassion, Lemma 2.7, pages 18–19](https://arxiv.org/pdf/1502.03050v3). Its finite graph and zero-field scope is sufficient; no translation invariance of the tube is assumed. The full-space infrared bound enters only through the upper comparison (9).

Since \((8r+1)^2\le64(r+1)^2\), the sum of the coefficients multiplying \(G_T(q,y)\) in (10) is at most
\(1152C_{\rm IR}(r+1)^2/(L+1)\).
Choose
\[
 L=\left\lceil A_0(r+1)^2\right\rceil,\qquad
 A_0\ge2304C_{\rm IR},\qquad B=L+1.
 \tag{11}
\]
That coefficient sum is then at most \(1/2\).

At each iteration the new root \(q\) changes its height by at most \(B\). Starting from \(a\), iterate (10) only
\[
 k=\left\lfloor\frac{n}{2B}\right\rfloor
 \tag{12}
\]
times. Every intermediate target lies outside its slab when an iteration is required, and every terminal root still has height separation at least \(n/2\) from \(b\). The total terminal coefficient is at most \(2^{-k}\), while (9)'s full-space bound gives terminal correlation at most \(C/(1+n)\). Consequently
\[
 G_T(a,b)\le\frac{C}{1+n}2^{-k}
 \le\frac{C'}{1+n}e^{-c n/(r+1)^2}.
 \tag{13}
\]
For \(k=0\), the uniterated infrared bound gives the same statement after adjusting \(C'\). This proves (6).

The earlier tube estimate in [the same predecessor, equation (TG19)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-domain-confinement.md#5-mark-adapted-monotone-tube-geometry) used FK cutsets and had exponent of order
\(-n\exp[-Cr^2]\).
The new step is the slab contraction from (9)–(10), together with the retained residual correlation in (13).

## Source-averaged exclusion of prescribed tubes

For each ordered pair \((a,b)\), prescribe a collection \(\mathcal G_{a,b}\) of at most \(M\ge1\) coordinate-monotone paths joining that pair. This collection may depend on the endpoints, source, radius, and deterministic model data. It must be fixed before the sourced current is sampled.

Let \(\mathcal E_r\) be the event that the original native component \(S\) is contained in \(T(\gamma,r)\) for at least one \(\gamma\in\mathcal G_{a,b}\). In a finite outer graph use \(D=H\cap T(\gamma,r)\) in (3); GKS gives \(G_D(a,b)\le G_{T(\gamma,r)}(a,b)\). Both the conditional probability ceiling and the original normalizer can therefore be retained:

\[
 \begin{aligned}
 G_H(a,b)P_H^{ab}(\mathcal E_r)
 &\le
 \min\left\{G_H(a,b),
      \sum_{\gamma\in\mathcal G_{a,b}}
       G_{T(\gamma,r)}(a,b)\right\}\\
 &\le\frac{C}{1+n}
       \min\{1,CM e^{-cn/s}\},
 \qquad n=|a-b|_1,\quad s=(r+1)^2.
 \end{aligned}
 \tag{14}
\]

The first term in the minimum also uses
\(G_H(a,b)\le G(b-a)\le C/(1+n)\).
Multiplying by the remaining source factor \(w_aw_b/V_w\), summing, and using

\[
 \sum_aw_aw_{a+z}\le\|w\|_2^2,\qquad
 |\{z\in\mathbb Z^3:|z|_1=n\}|\le C(n+1)^2,
 \tag{15}
\]

gives

\[
 Q_w(\mathcal E_r)
 \le\frac{C\|w\|_2^2}{V_w}
       \sum_{n\ge0}(n+1)\min\{1,CM e^{-cn/s}\}.
 \tag{16}
\]

To bound this series, choose an integer
\(R\asymp s\log(eM)\) large enough that \(CM e^{-cR/s}\le1\).
The sum through \(R\) is at most \(C(R+1)^2\). The exponential tail is at most
\[
 CM e^{-cR/s}\,[s(R+1)+s^2]
 \le C s^2[1+\log M]^2.
 \tag{17}
\]
Together these prove

\[
 \boxed{\displaystyle
 Q_w(\mathcal E_r)
 \le\min\left\{1,\,
 C\frac{\|w\|_2^2}{V_w}
       (r+1)^4[1+\log M]^2\right\}.}
 \tag{18}
\]

Repeated source marks are included in the \(n=0\) term. No endpoint-separation event has been assumed or conditioned upon.

If a long-separation event is useful instead, (6), (3), and the original source average give directly

\[
 \boxed{\displaystyle
 Q_w(\mathcal E_r,\ |a-b|_1\ge R)
 \le
 \frac{CMW^2}{V_w(1+R)}
       e^{-cR/(r+1)^2}\quad(R\ge1).}
 \tag{19}
\]

For the original diffuse source \(w_{N,x}=f(x/N)\), one has
\(\|w_N\|_2^2=O_f(N^3)\) and \(V_N\asymp_f N^3\chi_N\). Therefore

\[
 \boxed{\displaystyle
 Q_{w_N}(\mathcal E_{r_N})
 \le C_f
 \frac{(r_N+1)^4[1+\log M_N]^2}{\chi_N}.}
 \tag{20}
\]

In particular, for a fixed number of prescribed paths per pair, confinement has probability tending to zero whenever
\(r_N=o(\chi_N^{1/4})\).
For \(M_N\le N^A\), it suffices that
\(r_N^4(\log N)^2=o(\chi_N)\).
These are all-scale statements in the original source law.

Equation (19) also excludes polynomial-sized prescribed families on the event \(|a-b|_1\ge cN\) whenever
\((r_N+1)^2\log N=o(N)\).
For example, confinement to a prescribed monotone path with an attached radius-\(N^\alpha\) blob, \(0<\alpha<1/2\), is included in its radius-\(N^\alpha\) tube and has a stretched-exponentially small bound on that endpoint event. This does not enumerate all possible low-capacity geometries or assert that endpoint separation of order \(N\) has uniformly positive probability.

At every fixed source scale the support of \(w_N\), each prescribed family, and each tube are finite. The event that an odd component stays in a given tube is determined by the parity edges in that tube and its one-edge boundary. Thus the fixed-source finite-current passage, or the inherited complete native-record convergence, passes (18)–(20) to the prescribed infinite critical state before varying \(N\). No source-scale uniform outer-box limit is inserted.

## An exact ceiling for screening a thin target

The new tube escape theorem concerns the probability of prescribed confinement. It does not make the probe family a uniform screen for every connected crossing set.

To state the separate limitation precisely, keep a finite original graph and source \(w\), with
\[
 F_w(x)=E_H(M_w\sigma_x),\qquad
 \delta_w=-\kappa_4(M_w)/(2V_w^2)>0.
 \tag{21}
\]
Take arbitrary nonnegative deterministic probe sources \(v_i\), variances \(V_i=E_HM_{v_i}^2>0\), and integer repetition counts \(k_i\ge1\). Suppose their normalized overlap kernel satisfies

\[
 \mathsf B(a,b):=
 \sum_i\frac{k_iv_i(a)v_i(b)}{V_i}
 \le\Lambda w_aw_b.
 \tag{22}
\]

The simultaneous transfer in [native-current-transfer.md](native-current-transfer.md#the-entire-independent-probe-family) then has paid budget
\[
 b:=\Lambda\delta_wV_w,
 \qquad
 P\{\text{some probe hits the native }S\}\le2b.
 \tag{23}
\]
This follows by contracting the nonnegative fourth kernel against (22), exactly as in that note; no new law comparison is being asserted.

For every deterministic finite target \(T\), the exact augmented one-visit identity gives a second, direct bound:

\[
 \boxed{\displaystyle
 P\{\text{some probe hits }T\}
 \le\Lambda\sum_{x\in T}F_w(x)^2
 =b\,\frac{\sum_{x\in T}F_w(x)^2}{\delta_wV_w}.}
 \tag{24}
\]

Indeed, each full-domain probe has
\(P(x\in K_i)=F_i(x)^2/V_i\), where \(F_i=G_Hv_i\).
The union bound followed by nonnegative summation gives
\[
 \begin{aligned}
 P\{\text{some probe hits }T\}
 &\le\sum_{x\in T}\sum_i k_iF_i(x)^2/V_i\\
 &=\sum_{x\in T}\sum_{a,b}G_H(x,a)G_H(x,b)\mathsf B(a,b)\\
 &\le\Lambda\sum_{x\in T}F_w(x)^2.
 \end{aligned}
 \tag{25}
\]
Independence among the probes is not needed for this upper bound; their full-domain marginals and the one-visit identity are sufficient. The family may include distant probes, several radii, and repetitions.

In the original critical model, for a straight segment \(T_N\) of \(O(N)\) vertices inside a fixed source-scale plateau, the original potential bound \(F_{w_N}(x)\le C_f\chi_N\) and \(V_N\asymp_fN^3\chi_N\) give

\[
 P\{\text{some probe hits }T_N\}
 \le C_f b_N\,\frac{\chi_N}{\delta_NN^2}.
 \tag{26}
\]

For comparison with the known capacity obstruction, impose only in the rest of this paragraph the additional two-sided power premise
\(G(x)\asymp(1+|x|)^{-p}\), \(1<p\le3/2\).
The already proved [native path-capacity bound, equation (6.2)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md#6-conditional-power-envelope-improvement) gives
\(\delta_N\ge c_fN^{1-p}\), while \(\chi_N\asymp N^{3-p}\).
Thus (26) is at most \(C_f b_N\). Every family with vanishing paid overlap budget therefore has vanishing probability of hitting this thin crossing segment. Under that premise, a uniform positive screening claim for arbitrary connected crossing pieces would be false for the proposed class of paid families.

This last statement concerns a deterministic target, not the probability that the actual native component is such a segment. The tube theorem makes confinement to a modest prescribed family of thin shapes unlikely; it supplies no covering theorem for the complete family of native low-capacity sets.

## Remaining native geometry

The earlier [native path-capacity note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) was read in full before retaining the present result. Its source-distance sum, the susceptibility bound
\(\delta_N\ge c_f\chi_N^{3/2}/[N^3\log(2+\chi_N)]\), and its stronger conditional power bounds are inherited results, not new deductions here. The current proof adds escape from prescribed tubes, rather than another application of that path capacity.

The unhandled family entropy is concrete. A path chosen after the native record can have many possible coarse trajectories; no subexponential covering of those trajectories, or of all low-capacity native sets, has been proved. The uniform bound for one tube cannot be maximized over that unbounded family without its counting cost.

A positive original-deficit floor still requires genuinely probabilistic spreading or capacity of the native component beyond the minimal path geometry, or another positive intersection estimate for the paid probe family. The present confinement theorem restricts the original law but does not establish that estimate.
