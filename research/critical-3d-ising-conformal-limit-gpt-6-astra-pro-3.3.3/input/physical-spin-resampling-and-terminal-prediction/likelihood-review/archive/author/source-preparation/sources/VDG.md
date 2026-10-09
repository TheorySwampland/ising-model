# Critical visible double-spin domains: a bounded geometric frontier

Ising 3.3.3. VDG-v1, author foundation_audit. Root supplied the question and coordination, no proof step. Author candidate awaiting independent review. The original non-Gaussian conformal-limit problem remains OPEN. This note applies a classical uniqueness theorem to the actual model and clarifies a necessary condition; it does not prove critical nonpercolation or a vanishing simulation error.

## 1. Fixed law and exact distinctions

Let mu be the original infinite-volume critical free zero-field nearest-neighbor Ising state on Z cubed, with finite coupling beta_c, and let eta=mu tensor mu be two independent original replicas sigma,tau. For an edge vw, D retains vw exactly when sigma_v=sigma_w and tau_v=tau_w. Thus D is the disjoint union of the nearest-neighbor site clusters of the four pair colors (a,b) in {+1,-1} squared. It is not the equal-overlap graph q_v=q_w, q=sigma tau. The sampled graph Omega in NFK/PSK is obtained by independent retention with probability 1-exp(-4 beta_c) on D; Omega subset D gives no needed upper comparison.

We keep the old complete Gaussian w_R, original covariance G, V_R=sum_xy w_xw_y G(x-y), and lambda_R=sum_v w_R(v)G(v). Put
\[
 K_D(v)=\eta(0\leftrightarrow v\text{ in }D),\qquad
 \kappa_R=\frac{1}{V_R}\sum_{x,y}w_R(x)w_R(y)G(x-y)K_D(y-x),
 \quad \Theta=\eta(|D(0)|=\infty).
 \tag{VDG1}
\]
These are untilted spin quantities, not proper-Q probabilities. The source-biased application of kappa in PSE is an independently reviewed earlier interface, adopted only after its PASS arrived during this work and its full 63 LF review was actually read. No old freeze was changed.

## 2. Actual finite energy and association for each pair color

Fix a color c=(a,b), and write Y_v^c=1_{sigma_v=a,tau_v=b}. Let
\[
 \epsilon=(1+\exp(12\beta_c))^{-1}>0.
 \tag{VDG2}
\]
The nearest-neighbor DLR equation gives each requested single-spin value conditional probability between epsilon and 1-epsilon, uniformly in the external spins. Conditional on both complete exterior configurations the two replicas remain independent. Therefore
\[
 \epsilon^2\le
 \eta(Y_v^c=1\mid\sigma_{v^c},\tau_{v^c})
 \le (1-\epsilon)^2\le1-\epsilon^2.
 \tag{VDG3}
\]
Conditioning down to the exterior color indicators preserves both bounds. Iterating this single-site conditional bound gives positive conditional probability for every prescribed zero-one pattern on any finite set. Thus the induced stationary site process Y^c has the finite-energy property in Burton--Keane's sense. This verifies the actual model assumptions; it is not a purported stochastic domination by a useful independent percolation density.

The process Y^(+,+) is associated: independent products of associated ferromagnetic Ising measures are associated, and the coordinate map (sigma_v,tau_v) to 1_{sigma_v=tau_v=+1} is increasing. The other colors have the same property after reflecting either entire replica. Zero-field free spin-flip invariance preserves the law under those reflections. For increasing events depending on infinitely many coordinates, association follows by the usual finite-event approximation; for the infinite-cluster events below it suffices to use the decreasing limits of finite-radius connection events. No association is claimed jointly between different colors or for arbitrary D-edge events.

## 3. What uniqueness actually proves

Burton and Keane, *Density and Uniqueness in Percolation*, Commun. Math. Phys. 121 (1989), Theorem 2, proves that a stationary finite-energy site process on Z^d has at most one infinite occupied cluster almost surely. Apply that existing theorem separately to each Y^c, using VDG3. Hence D has at most one infinite cluster of each color, and at most four in total. This is a classical theorem's model-specific consequence, not a new uniqueness theorem. It does not say that D has at most one infinite cluster over all colors.

Let E_v^c be the event that v belongs to an infinite c-colored cluster, and theta=eta(E_0^(+,+)). Translations and the two independent global spin flips give eta(E_v^c)=theta for every v,c. The four events at the origin are disjoint, so Theta=4 theta. The same-color events E_0^c,E_v^c are increasing in the reflected pair order. Association and the already verified same-color uniqueness imply
\[
 \eta(0\leftrightarrow v\text{ in the }c\text{-cluster})
 \ge\eta(E_0^c\cap E_v^c)\ge\theta^2.
 \tag{VDG4}
\]
For the FKG step explicitly approximate E_v^c by the event that v has a c-colored path to distance n. The latter is a finite increasing event; its probabilities and pair intersections decrease to the required ones. On E_0^c intersection E_v^c the two infinite clusters coincide almost surely by Theorem 2, so a finite connecting path exists. This is an event inclusion, not an inference that pointwise two-point limits identify an infinite event.

Sum VDG4 over the four disjoint root colors. For every lattice displacement, including zero, and every real R>=1,
\[
 K_D(v)\ge4\theta^2=\frac{\Theta^2}{4},\qquad
 \kappa_R\ge\frac{\Theta^2}{4}.
 \tag{VDG5}
\]
The second bound uses only that the weights in VDG1 are nonnegative and sum to V_R. No ergodic decomposition, mixing rate or positive-density theorem is needed for this step.

For completeness, the old PSE radius bound gives the matching qualitative upper direction. Let a(L)=eta(D(0) reaches distance at least L). Local finiteness implies a(L) decreases to Theta. Split VDG1 at l-infinity distance L: Gaussian autocorrelation is at most C R cubed, the infrared shell sum is at most C(1+L)^2, and WS gives V_R>=c R cubed lambda_R. Thus
\[
 \kappa_R\le a(L)+C\frac{(1+L)^2}{\lambda_R},
 \qquad \lambda_R\ge cR^{4/3}.
 \tag{VDG6}
\]
The last all-real comparison is the old SSW/WS input already adopted and used by GN/PSE; it is not reproved here. Fix L, let all real R tend to infinity, then let L tend to infinity. Combining VDG5--6 gives
\[
 \frac{\Theta^2}{4}\le\liminf_{R\to\infty}\kappa_R
 \le\limsup_{R\to\infty}\kappa_R\le\Theta.
 \tag{VDG7}
\]
Consequently, in this actual critical model,
\[
 \liminf_{R\to\infty}\kappa_R=0
 \quad\Longleftrightarrow\quad
 \Theta=0
 \quad\Longleftrightarrow\quad
 \text{every D component is finite eta-almost surely}.
 \tag{VDG8}
\]
Either condition also implies the full all-real limit kappa_R to zero. The last equivalence uses stationarity and a countable union over possible vertices, not a tail zero-one law. It also applies along any unbounded real scale subsequence for the liminf implication, without replacing an original SQ family.

This is a genuine boundary for the proposed geometric route: under verified actual-model assumptions, seeking just vanishing kappa does not evade the still-unpaid nonpercolation of D. PSE allowed the energy criterion to be potentially weaker without using these additional hypotheses; VDG supplies the reverse implication in the present model. This does not turn the event probability Theta, or the certificate cost Xi, into a lower bound on the best common-kernel error. Even the displayed PSE sampler has an additional conditional TV(P^U,Q^U) factor that cannot be dropped for a lower bound.

## 4. Bounded primary audit and remaining research gap

The bounded literature check found no applicable proof of Theta=0 or Theta>0 in the actually opened sources. This is not a global nonexistence assertion. The exact sources and displayed ranges are in the accompanying primary ledger; full external returns remain outside the packet.

- Akritidis--Fytas--Weigel, arXiv:2306.06220v2, defines exactly D as hard-constraint clusters. Its model section explicitly uses the two-dimensional square lattice and Monte Carlo finite-size analysis. Its numerical critical-percolation conclusion cannot establish the three-dimensional statement.
- Muenster--Weigel, arXiv:2511.05748v1, section II distinguishes the unthinned equal-overlap Houdayer graph from diluted CMRJ clusters. Its CMRJ result at the pure ferromagnetic transition concerns the latter graph, not unthinned D. The present audit read the stated definitions and relevant scope, not the entire paper or all simulation figures.
- Van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, section 3.2 and the Ising example in 3.3 construct two rotated conditional FK configurations. The displayed retention is again 1-exp(-4 beta) on eligible edges; its Ising two-point identity therefore concerns the smaller sampled graph. Neither that identity nor the quoted sharpness statement pays the nonpercolation of D. No undisplayed theorem is represented as checked.
- Burton--Keane supplies exactly the site uniqueness theorem used in section 3. Its assumptions were verified here directly for every color. It supplies uniqueness conditional on possible existence, not absence of infinite clusters.

The actual remaining question is whether the intersection of a fixed color in each independent critical replica percolates in Z cubed. Each color site has mean one quarter, but that does not give an independent percolation comparison; VDG3's positive lower and upper conditional probabilities likewise do not settle it. Ordinary FKG supplies the lower comparison in VDG4, not the required upper decay. A bound for the equal-overlap graph, a diluted graph, or a different temperature/field/lattice cannot be substituted.

No claimed new result in this note pays Theta=0, kappa decay, a uniform rate, a relative o(delta) error, selected-spin realization, completed weights or the original conformal limit. The contribution is a fully checked structural obstruction to weakening this particular sufficient geometry condition, together with a precise primary-source scope audit. It should be archived as a bounded frontier consequence of classical inputs, not another purported macroscopic payment.
