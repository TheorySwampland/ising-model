# Native-history forgetting of an old core: whole future backbone, with a rate

Research date: 2026-10-06 UTC. Author: amplitude_batch16, independent unit 3.3.2. Source checkpoint supplied by root: ddff5bbf64b1068af6b1abfe727342a64bf02927; own batch15 prerequisite commit: bfe620bfd789c0d0b9aac7b5f316db4e8df96658. This is a scratch draft, not a repository edit.

The fixed pure-power, all-mesh, non-Gaussian conformal-limit problem remains open. The result below removes the inverse near-history amplitude **after averaging with the actual explored history law**. It controls the complete future revealed backbone, including all subsequently tested integer counts, when a finite old core is erased. The retained recent history may grow arbitrarily. A finite reflected-current identity makes the error decay like the inverse distance for a fixed core. The cost in the erased core size is explicit and exponential.

## 1. Precise model, record and theorem

Write \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\), with integer \(r\ge0\), and work in the original nearest-neighbor Ising model at \(J=\beta_c>0\), with zero field and free infinite-volume state. Let \(t=\tanh J\), \(G(x)=\langle\sigma_0\sigma_x\rangle\), \(q(r)=G(re_1)\), and \(\mu^A\) denote the ordinary single-current law with a fixed finite even source set \(A\). Write \(\mu^0=\mu^\varnothing\); this is not the one-source-at-infinity law \(\mu_{0\infty}\).

For a finite deleted edge set \(H\), use

\[
D_H=\{n_e=0:e\in H\},\qquad
d_H=\mu^0(D_H),\qquad
a_H(x)=\frac{\mu_{x\infty}(D_H)}{d_H}
=\lim_{|z|\to\infty}\frac{G^H(x,z)}{G(x-z)}.
\tag{NH1}
\]

All endpoint limits in this definition are taken with \(H,x\) fixed. Their existence follows from the native local IIC theorem and the native fixed-shift ratio; no quantitative mixing rate and no separately postulated inhomogeneous IIC are used.

Fix the inherited deterministic order of incident edges. Starting from the root, test edges until the first odd edge is found, traverse it, and continue. Every tested edge, including an even one, is unavailable at later steps. A vertex may be revisited. The IIC parity condition forces an infinite edge-simple trail, hence departure from every finite box. The complete **revealed record** consists of the trail and all integer counts of tested edges. For \(a_H(x)>0\), denote its law under \(\mu_{x\infty}(\cdot\mid D_H)\) by \(\mathcal Q_x^H\). No untested current edges are included.

Sample the first-exit history \(\delta\) from \(\Lambda_R\) under the actual native law \(\mu_{0\infty}\). Write \(X_\delta\) for the exit endpoint, \(T_\delta\) for the traversed edges and \(H_\delta\) for all tested edges. Thus

\[
\|X_\delta\|_\infty=R+1,\qquad
r_\delta=P_\delta d_{H_\delta},\qquad
P_\delta=(\sinh J)^{|T_\delta|}
(\cosh J)^{|H_\delta\setminus T_\delta|},\qquad
p_\delta=r_\delta a_{H_\delta}(X_\delta).
\tag{NH2}
\]

The finite parity record family is finite; its enlarged integer-count record family is countable. Every valid first-exit history has \(a_{H_\delta}(X_\delta)>0\): no tested edge lies beyond the exit endpoint along its outward normal ray, so that endpoint remains in an infinite deterministic component. This is the positivity criterion proved in batch15 DP, not a uniform lower bound on \(a_{H_\delta}\).

Let \(K_0\subset E(\Lambda_n)\), \(m=|K_0|\ge1\), and \(R>n\ge1\). For each history, choose an arbitrary subset

\[
K_\delta\subset H_\delta\cap K_0,\qquad
B_\delta=H_\delta\setminus K_\delta.
\tag{NH3}
\]

The choice may depend on the history. In particular, it may erase every tested edge in a prescribed old box. Define the native mean future-record error

\[
\mathcal E(R;K_0,K_\bullet)
=\sum_\delta p_\delta\,
\operatorname{TV}\!\left(\mathcal Q_{X_\delta}^{H_\delta},
                         \mathcal Q_{X_\delta}^{B_\delta}\right).
\tag{NH4}
\]

Here the outer law is the original history law in both terms; no replacement history process is inserted. The second conditional law reopens only \(K_\delta\). Since \(a_{B_\delta}\ge a_{H_\delta}>0\), both conditional laws exist.

Put

\[
\eta_0(r)=
\mu^0\!\left(0\xleftrightarrow{\{e:n_e\ {\rm odd}\}}\Lambda_r^c\right).
\tag{NH5}
\]

**Theorem 1 (native averaged old-core forgetting).** Uniformly in the rule \(K_\bullet\) of NH3 and with no restriction on the size or geometry of the retained \(B_\delta\),

\[
\boxed{
\begin{aligned}
\mathcal E(R;K_0,K_\bullet)
&\le \min\!\left\{1,\,
 C_{\mathrm{core}}(n,m)\,\eta_0(R-n)\right\},\\
C_{\mathrm{core}}(n,m)
&=2m(J+2)\,2^m t^{-3n}(3n+2m+1),\\
\eta_0(r)&\le6q(2r)\le\frac{C_{\mathrm{arm}}}{1+r}\qquad(r\ge1).
\end{aligned}}
\tag{NH6}
\]

The constants in the last inequality are native critical constants. The entire future record is compared, so any bounded measurable observable of that record inherits the same mean TV control. The estimate is not a statement about the entire current field, and its explicit dependence on \(n,m\) must be retained when the erased core grows.

## 2. The actual single-vacuum arm bound

The finite reflected-current identity used here is Duminil-Copin--Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*, arXiv:2404.05700v2, §2.2, Lemma 2.3; its \(A=\varnothing\) specialization is used in the complete proof of Lemma 2.4, equations (2.12)--(2.14). The finite reconstruction and the infinite-volume upper-bound passage are as follows.

Fix the plane \(H_r=\{x_1=r\}\), reflection \(\theta\), and a finite free graph \(\Omega\) invariant under \(\theta\). Split a current into its two half-currents and its plane edges. Fold the right half onto the left, obtaining a multigraph \(M\). Conditioning on plane counts and labeled \(M\) gives equal-weight strand colorings, by the binomial identity for current factorials. On \(\{0\leftrightarrow H_r\text{ in }M\}\), fix the first path to the plane. Exchanging its colors toggles sources at \(0,\theta0\); at its plane endpoint the two toggles cancel. This is an involution preserving \(M\) and all weights. The pair-source current necessarily reaches the plane. Therefore

\[
Z_\Omega^0[0\leftrightarrow H_r\text{ in }M]
=Z_\Omega^{\{0,\theta0\}},
\quad
\mu_\Omega^0(0\leftrightarrow H_r\text{ in }M)
=G_\Omega(0,\theta0)\le G(2re_1).
\tag{NH7}
\]

The original positive-support path up to its first plane hit lies inside \(M\). For each cube face separately, choose a reflection-symmetric exhaustion and pass the fixed-radius original first-hit cylinder event to the infinite free state. The six face inequalities then give

\[
\mu^0(0\xleftrightarrow{\{n_e>0\}}\partial\Lambda_r)
\le6q(2r).
\tag{NH8}
\]

Odd-support exit implies positive-support first hit. The native infrared bound completes NH6.

For clarity about the limit geometry, a finite box need not, and in general cannot, be simultaneously invariant under reflection about the two parallel planes at \(+r\) and \(-r\). NH8 uses six separate exhaustions and takes the union only after the common infinite-volume state has been reached. Nor is an infinite folded-plane event passed through weak convergence: only the original event with a first-hit path inside \(\Lambda_r\) is passed. The finite strand argument uses reflection-compatible nearest-neighbor couplings; it is applied to the native sourceless model, not to the arbitrary history-deleted graph. In particular, no higher-dimensional double-current one-arm theorem enters.

## 3. Exact conditional future law and cancellation of root amplitudes

The companion manuscript "batch16-amplitude-relative-deletion-potential.md" proves, for \(H=B\cup K\), \(B\cap K=\varnothing\), \(x\notin W=V(K)\) and \(a_H(x)>0\),

\[
\operatorname{TV}(\mathcal Q_x^H,\mathcal Q_x^B)
\le\min\{1,\mathcal P_B(x,K)+\mathcal U_B(x,W)+\mathcal U_H(x,W)\},
\tag{NH9}
\]

where

\[
\begin{aligned}
\mathcal P_B(x,K)
&=\frac J{a_B(x)}
\sum_{uv\in K}
\big[G^B(x,u)a_B(v)+G^B(x,v)a_B(u)\big],\\
\mathcal U_B(x,W)
&=\frac1{a_B(x)}\sum_{u\in W}G^B(x,u)a_B(u).
\end{aligned}
\tag{NH10}
\]

The essential companion identities are its RD4, the refined finite deletion potential, and RD16, exact summation of the child deleted covariance at a finite exterior target. Those identities remove the local-window flux before any bulk domination. RD19 controls future return to \(W\), and RD20 gives NH9 for the complete revealed record.

For completeness, the conditional law in NH9 is the true residual law after NH2. In a finite graph with pair sources \(\{0,z\}\), \(z\notin\Lambda_R\), the weight of a parity history \(\delta\) and a bounded residual-current cylinder \(F\) equals

\[
P_\delta\,
\frac{Z_{\Gamma\setminus H_\delta}^{\{X_\delta,z\}}}
     {Z_\Gamma^{\{0,z\}}}\,
\mu_{\Gamma\setminus H_\delta}^{\{X_\delta,z\}}(F).
\tag{NH11}
\]

This follows by summing each tested edge over its prescribed parity; its only effect on the residual source boundary is \(\{0,X_\delta\}\). First take free exhaustion with all displayed finite objects fixed, then take \(z\) to infinity by the local IIC theorem. The resulting equality for bounded cylinders determines the conditional residual measure. A monotone-class argument extends it to its full sigma-algebra. Removing the now unavailable tested edges from the stored current gives exactly \(\mu_{X_\delta\infty}(\cdot\mid D_{H_\delta})\), on the untested edges. This proves both NH2 and the true conditional-future assertion; the latter is not inferred merely from a list of transition weights.

Apply NH9 to each actual history. Crucially, multiply by \(p_\delta=r_\delta a_H(X)\) **before** using monotonicity, with \(H=H_\delta\), \(B=B_\delta\), \(K=K_\delta\), \(X=X_\delta\). Since \(0<a_H(X)\le a_B(X)\) and \(0\le a_B(u),a_H(u)\le1\),

\[
\begin{aligned}
p_\delta\mathcal P_B(X,K)
&\le J r_\delta\sum_{uv\in K}
       [G^B(X,u)+G^B(X,v)],\\
p_\delta\mathcal U_B(X,W)
&\le r_\delta\sum_{u\in W}G^B(X,u),\\
p_\delta\mathcal U_H(X,W)
&\le r_\delta\sum_{u\in W}G^B(X,u).
\end{aligned}
\tag{NH12}
\]

The last line uses exact cancellation of \(a_H(X)\) and then \(G^H\le G^B\). The first two lines use the ratio \(a_H(X)/a_B(X)\le1\), never an absolute lower bound on a growing-history amplitude.

Define the unnormalized return mass

\[
S_u(R)=\sum_\delta r_\delta G^{B_\delta}(X_\delta,u).
\tag{NH13}
\]

Because \(K_\delta\subset K_0\), \(W_\delta\subset V(K_0)\), and every vertex in \(V(K_0)\) is counted at least once among the edge endpoints, NH12 yields

\[
\mathcal E(R;K_0,K_\bullet)
\le (J+2)\sum_{uv\in K_0}[S_u(R)+S_v(R)].
\tag{NH14}
\]

The remaining task is therefore a native positive return sum, with no inverse history amplitude. Dropping \(G^{B_\delta}\) too early would leave only an unnormalized free-cut flux. The next two sections retain that factor and account for the reopening of \(K_\delta\) exactly.

## 4. Restore the erased edges and concatenate the actual prefix

For fixed \(\delta\), write \(B=B_\delta\), \(H=H_\delta=B\cup K_\delta\). For every vertex \(u\), finite high-temperature expansion of the restored \(K_\delta\)-edge factors gives the exact ratio

\[
G^B(X,u)
=
\frac{\displaystyle\sum_{F\subset K_\delta}
        t^{|F|}g^{H}_{\{X,u\}\triangle\partial F}}
     {\displaystyle\sum_{F\subset K_\delta}
        t^{|F|}g^{H}_{\partial F}}
\le
\sum_{F\subset K_\delta}t^{|F|}
       g^{H}_{\{X,u\}\triangle\partial F}.
\tag{NH15}
\]

Here \(g_A^H=\langle\prod_{a\in A}\sigma_a\rangle_H\), with coincident labels removed modulo two. All \(\cosh J\) factors cancel in the ratio. The denominator is at least its empty-\(F\) term one, since every even spin correlation in a zero-field ferromagnet is nonnegative. This proof works in each finite graph and then under fixed-local free exhaustion.

Fix \(u\in V(K_0)\) and \(F\subset K_0\), and put

\[
A(u,F)=\{0,u\}\triangle\partial F.
\tag{NH16}
\]

It is a fixed finite even source set supported in \(\Lambda_n\). When \(u=0\), the repeated labels in \(\{0,u\}\) cancel, so that pair denotes the empty source boundary. Under a current with these sources, run the same deterministic odd-edge algorithm from \(0\), stopping if there is no available odd edge or when it first exits \(\Lambda_R\). Do not impose a stop at another source. Let \(E_\delta\) mean that its first-exit parity record is exactly \(\delta\). These events are disjoint. They are legitimate also when \(0\notin A(u,F)\); in that case the exploration is simply allowed to stop if it cannot start or continue.

Parity factorization gives the exact identity

\[
r_\delta\,
g^{H_\delta}_{\{X_\delta,u\}\triangle\partial F}
=g_{A(u,F)}\,\mu^{A(u,F)}(E_\delta).
\tag{NH17}
\]

Indeed, the source boundary of the removed odd trail is \(\{0,X_\delta\}\), including all revisits, while tested-even edges have empty boundary. Concatenating its prescribed tested parities with the residual boundary on the left gives exactly NH16. In a finite graph both sides of NH17 are the same positive current sum divided by the vacuum partition. Take free exhaustion with \(\delta,F,u\) fixed. An inadmissible history contributes zero on both sides.

Every \(E_\delta\) forces an odd-support path from \(0\) outside \(\Lambda_R\). Positivity, NH15 and NH17 therefore imply

\[
\boxed{
S_u(R)\le
\sum_{F\subset K_0}t^{|F|}g_{A(u,F)}
\mu^{A(u,F)}
 \left(0\xleftrightarrow{\rm odd}\Lambda_R^c\right).
}
\tag{NH18}
\]

The indicators \(F\subset K_\delta\) were dropped only after fixing \(F\) and converting to the single finite-source law in NH17. Thus all source sets on the right are fixed by \(K_0,u,F\), rather than moving to distance \(R\). No sum over unrelated current laws, no refreshed auxiliary vacuum observable, and no approximation of the actual history distribution occurs.

## 5. Exact finite-source parity transport to the native vacuum

For an arbitrary fixed finite even source set \(A\), choose a finite edge set \(\gamma\) with \(\partial\gamma=A\). Let \(\omega=\{e:n_e\text{ is odd}\}\). In a finite graph the parity marginal has weight \(t^{|\omega|}\) on \(\partial\omega=A\); all even-current factors are common. The involution \(\omega\mapsto\omega\triangle\gamma\) thus proves, for every nonnegative parity observable \(f\),

\[
g_A\,\mathbb E_{\mu^A}f(\omega)
=\mathbb E_{\mu^0}
\left[t^{|\gamma|-2|\omega\cap\gamma|}
      f(\omega\triangle\gamma)\right].
\tag{NH19}
\]

First obtain this equality in finite volume. Its density is bounded, depends only on finitely many edges and is strictly positive. Free exhaustion gives the equality for cylinder observables; the monotone-class theorem then gives it for arbitrary bounded measurable parity observables, and monotone convergence for nonnegative ones. This establishes an exact change of the native parity law, not an assertion that the transported integer current is a fresh source-free current.

Choose a coordinate path \(\gamma_{0u}\subset E(\Lambda_n)\) from \(0\) to \(u\), of length at most \(3n\); use the empty path if \(u=0\). For NH16, choose

\[
\gamma=\gamma_{0u}\triangle F,\qquad
\partial\gamma=A(u,F),\qquad
|\gamma|\le3n+|F|.
\tag{NH20}
\]

Let \(V_\gamma=\{0\}\cup V(\gamma)\). Its size is at most \(3n+2m+1\), and it lies inside \(\Lambda_n\).

If \(\omega\triangle\gamma\) has an odd path from \(0\) outside \(\Lambda_R\), choose a simple such path. If it uses no \(\gamma\)-edge, it is already an \(\omega\)-path from \(0\). Otherwise take the suffix after its last \(\gamma\)-edge. That suffix starts from a vertex in \(V_\gamma\), uses only \(\omega\)-edges, and reaches outside \(\Lambda_R\). Since every point of \(V_\gamma\) has norm at most \(n\), this forces an \(\omega\)-arm from some such point outside its translated \(\Lambda_{R-n}\). Using translation invariance of \(\mu^0\) and \(t^{|\gamma|-2|\omega\cap\gamma|}\le t^{-|\gamma|}\), NH19 gives

\[
g_{A(u,F)}
\mu^{A(u,F)}(0\xleftrightarrow{\rm odd}\Lambda_R^c)
\le t^{-|\gamma|}(3n+2m+1)\eta_0(R-n).
\tag{NH21}
\]

The coefficient in NH18 has a useful cancellation:

\[
t^{|F|}t^{-|\gamma|}
\le t^{-|\gamma_{0u}|}\le t^{-3n}.
\tag{NH22}
\]

There are \(2^m\) subsets \(F\). Therefore

\[
\boxed{
S_u(R)\le
2^m t^{-3n}(3n+2m+1)\eta_0(R-n)
\quad\text{for every }u\in V(K_0).
}
\tag{NH23}
\]

Combining NH14, NH23 and the \(2m\) endpoint occurrences proves Theorem 1. Combining with NH8 gives its unconditional inverse-distance rate. QED.

## 6. Tested counts and allowed history-dependent choices

The displayed proof first uses parity histories, because there are finitely many of them at fixed \(R\). Given \(\delta\), tested integer counts have the exact conditional kernel

\[
\kappa_\delta(\mathbf n)=P_\delta^{-1}
\prod_{e\in H_\delta}\frac{J^{n_e}}{n_e!}
\mathbf1_{\{\text{odd on }T_\delta,\ \text{even on }H_\delta\setminus T_\delta\}},
\quad \sum_{\mathbf n}\kappa_\delta(\mathbf n)=1.
\tag{NH24}
\]

The conditional residual law depends on the tested counts only through their parities. The full future laws in NH4 already include every future tested count, by the companion's common-kernel argument.

The erasing rule can also depend on the actual past tested counts. To see this without an unproved uniformity assertion, refine \(\delta\) to \(\widehat\delta=(\delta,\mathbf n)\) and replace \(r_\delta\) by \(r_\delta\kappa_\delta(\mathbf n)\) throughout NH12--NH17. The exact finite-current concatenation in NH17 then uses the event with those exact tested values. At fixed \(F\), these refined events are still disjoint. Drop the indicator \(F\subset K_{\widehat\delta}\), sum the nonnegative masses, and use NH18 unchanged. The hyperbolic normalization in NH24 justifies every count sum, with no truncation and no tail assumption. Theorem 1 therefore permits count-dependent choices in NH3 as well.

This comparison keeps the **same sampled past** and changes its residual conditional law by reopening \(K_\delta\). It does not claim a coupling with the history law that would have been generated by an exploration in which those edges were never removed.

## 7. Consequences, retained radial information, and exact remaining gap

For each fixed \(n,m,K_0\), NH6 gives

\[
\sum_{R>2n}\frac{\mathcal E(R;K_0,K_\bullet)}R<\infty.
\tag{NH25}
\]

Equivalently, its piecewise-constant extension is integrable against \(dR/R\) on every sufficiently distant half-line. This is a quantitative statement under the native law, despite the fact that \(H_\delta\) and \(B_\delta\) grow with \(R\).

More generally, let \(n=n(R)\), \(m=m(R)\), \(R>n+1\). A sufficient explicit condition for an \(O(R^{-\varepsilon})\) error, when \(R-n\asymp R\), is

\[
m\log2+3n\log(1/t)
+\log\!\big[2m(J+2)(3n+2m+1)\big]
\le(1-\varepsilon)\log R-O(1).
\tag{NH26}
\]

For a complete deterministic old cube, \(m\le|E(\Lambda_n)|=6n(2n+1)^2\). Therefore \(n\le c(\log R)^{1/3}\) is allowed with any

\[
24(\log2)c^3<1,\qquad
0<\varepsilon<1-24(\log2)c^3.
\tag{NH27}
\]

The lower-order \(n^2,n,\log n\) terms are \(o(\log R)\) and are absorbed by the strict inequality. If the old set includes a previous exit cut, use its actual endpoint radius \(n+1\) and its actual edge count; the leading cubic coefficient is unchanged. A growing-core claim without these constants would be false as a deduction from NH6.

For comparison with the previous flux calculation, it is useful also to retain the exact axis two-point function before invoking the arm bound. From \(G^{B_\delta}(X_\delta,u)\le G(X_\delta-u)\), native MMS radial domination and \(\|u\|_\infty\le n\),

\[
\begin{aligned}
S_u(R)&\le q(R+1-n)\,\Psi_R,\qquad
\Psi_R=\sum_\delta r_\delta\le\varphi_R,\\
\varphi_R&\le6t(2R+1)^2q(R),\\
\mathcal E(R;K_0,K_\bullet)
&\le
2m(J+2)\,6t(2R+1)^2q(R)q(R+1-n).
\end{aligned}
\tag{NH28}
\]

NH28 is a second valid estimate, not a replacement for NH6. It costs only linearly in \(m\), but the infrared bound alone leaves it of order \(m\) for \(n\le R/2\). A weighted-bubble summability condition strong enough to make the last expression integrable would be useful beyond the small-core regime, but is not proved here. No claim that a strict free flux \(\varphi_R>1\) supplies such a condition is made, and lack of an available rate is not called an exact Ising counterexample.

The remaining amplitude obstacle is now narrower: erasing an old fixed core has an integrable effect on the actual future revealed backbone, even while all intervening recent deletions are retained. The theorem gives no useful rate for erasing a core whose volume is a positive power of \(R\), and no summation over all growing older shells with a uniform constant. It does not by itself compare consecutive mesoscopic growth shells, establish a scalar centered primitive, or control observables of unrevealed current edges. The original Gaussian-probe normalization still requires a finite real limit of \(\int_{N_0}^N(k_R-\kappa_0)\,dR/R\) for a fixed \(\kappa_0\in(2,5/2)\); all mixed probes and the non-Gaussian conformal field requirements remain additional tasks.

## 8. Source and proof boundary

The repository AGENTS.md, own ENTRY.md and own input/problem.md were read in full. The batch15 prerequisites first-exit-flux-history.md (PF1--PF31), finite-deletion-potential.md (DP1--DP19), remote-deletion-prefix-variation.md (RV1--RV22), and both relevant independent reviews were read in full, including their hypotheses and unresolved gaps. The status output was read only through the batch15 section and opening batch14 context. Other units were not edited and are not assigned superior status.

The full direct primary reads used here are:

* Aizenman--Duminil-Copin, arXiv:1912.07973v4, §§3.1--3.2 through equation (3.14): finite-current normalization, switching and the fourth-Ursell sign. The companion reconstructs the needed deleted-graph interpolation.
* Panis, arXiv:2406.15243v1, complete §2.1 and complete Theorem 3.1 proof, including the statement and dimension quantifiers of Theorem 2.4. The local IIC input is qualitative in \(d=3\). Its full §5 mixing proof is a previously adopted theorem input, not a newly read complete proof in this batch.
* Duminil-Copin--Panis, arXiv:2404.05700v2, §2.1 and the complete folded construction, Lemma 2.3 proof and Lemma 2.4 proof in §2.2, equations (2.6)--(2.14). The finite reflection assumption is retained. NH7--NH8 use only its single-current finite combinatorics plus the native infrared inequality (1.6); the new limit passage deliberately uses original first-hit cylinders.

The preliminary ADCS continuity-paper screening is not a newly adopted quantitative input. In particular, the qualitative no-infinite-cluster route is unnecessary for NH6 once NH7--NH8 are reconstructed. No numerical inference, mathematical executable or current-count cutoff was used.

All identities NH11, NH15, NH17 and NH19 first hold for finite positive current sums. Infinite-volume passages hold finite geometry fixed; the growing-history theorem is obtained afterwards by exact native averaging and explicit constants. This order is central to the result. Independent review is still required before incorporation into the repository.
