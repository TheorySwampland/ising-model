# Common-source cyclic contact through a periodic cover

Ising 3.3.1. Research date: 2026-10-07. Inspected remote baseline: `e9edc94d1622c33f8b807ad1bb9c20044298184e`. Original obligation investigated: O3. The prescribed critical three-dimensional non-Gaussian conformal limit is not constructed here.

The previous cycle-cut result pays for deterministic vertex deletion and therefore does not turn the critical lattice into a negligible perturbation of a forest. This note instead retains a cycle and lifts its short source paths to its periodic line cover. Winding changes BOTH the source normalization and the fourth-cumulant density; these changes are computed, not discarded. For a common nonnegative source, the complete cycle weight is automatically quadratic in the physical defect. The resulting comparison is linear on every finite cycle, uniformly in its circumference, couplings and source. No counterpart for interacting source-bearing cycles or a critical cubic box is proved.

The finite forest comparison, source-current normalization and pinned-GHS bound are credited inputs, reconstructed where used below. Evidence consists of this derivation, self-review and independent exact finite spin/current/transfer calculations. There is no independent-agent, external-referee or formal certification and no literature-wide priority claim.

[Source record](../input/sources/cycle-cover-common-source.json) | [Self-review](review-cycle-cover-common-source.md) | [Exact checker](../checks/check_cycle_cover_contact.py)

## 1. Model and statement

Let C_n, n>=3, be the cycle on vertices 0,...,n-1, with edge i joining i to i+1 modulo n. Use its finite free, zero-field pair-ferromagnetic Ising law, with finite couplings K_i>=0. Set t_i=tanh K_i, tau=max_i t_i, and

\[
 r=\prod_{i=0}^{n-1}t_i,\qquad
 M=\sum_iw_i\sigma_i,\quad w_i\ge0,\quad w\ne0,
 \quad V=E M^2,\quad W=\sum_iw_i,
 \quad \delta=\frac{3V^2-E M^4}{2V^2}.
 \tag{1}
\]

Choose each ordered source pair with its actual probability w_a w_b G(a,b)/V. Two independent sourced currents give the original physical contact probability delta. Add to each its own independent sourceless current. Let A be the law of the resulting marked component and let Theta=P(K_1 cap K_2 is nonempty) for independent K_1,K_2 with law A. Thus Theta uses four independent currents, not the original two-current union. Repeated source labels cancel only in parity; their marked vertices remain. Zero source-correlation channels have zero weight.

**Theorem 1.** With exactly these assumptions,

\[
 \boxed{\delta\le\Theta\le\min\{1,4\delta\}.}
 \tag{2}
\]

Moreover, whenever delta<=1/4,

\[
 \boxed{\Theta\le (1+\tau)\delta+5\delta^2.}
 \tag{3}
\]

The constants are independent of n, all finite K_i, and the support and shape of w. They are not asserted optimal. In particular, any sequence of these common-source cycle experiments with delta tending to zero also has Theta tending to zero, and limsup Theta/delta<=2. This is a comparison of finite experiments, not a scaling-limit theorem.

If r=0, deleting zero edges leaves a forest and the preceding stronger forest inequality Theta<=(1+tau)delta applies directly. The proof below treats 0<r<1. Bounds for more than one disconnected component are specified in Section 7; the quadratic refinement is not automatically transferred through arbitrary component dilution.

## 2. The cycle weight is controlled by the original source defect

For distinct cycle sites i,j, let a be the product of the t's on one of the two arcs between them. The high-temperature expansion has two pair-source graphs and two even graphs, giving

\[
 G(i,j)=\frac{a+r/a}{1+r}\ge\frac{2\sqrt r}{1+r}.
 \tag{4}
\]

The diagonal G(i,i)=1 satisfies the same inequality. All t_i>0 in this part, so no division by a zero arc product occurs.

The general finite pinned-GHS source minorant is

\[
 \delta\ge V/W^2.
 \tag{5}
\]

Here is its full short deduction, to retain its extra Ising hypothesis. At zero field, conditioning sigma_x to be plus produces nonnegative fields on the remaining ferromagnet. GHS states that third spin cumulants in these nonnegative fields are nonpositive. Spin-flip symmetry gives

\[
 \kappa_{3,x+}(M,M,M)=\kappa_4(\sigma_x,M,M,M)+2F_x^3\le0,
 \qquad F_x=E[M\sigma_x].
\]

Multiply by w_x and sum, obtaining 3V^2-E M^4>=2 sum_x w_x F_x^3. Jensen under w_x/W gives sum_x w_x F_x^3>=V^3/W^2 and proves (5). Repetitions are included; a pinned variable is constant, and repeated third cumulants follow directly from nonnegative magnetization and covariance. The external GHS statement and nonnegative-field scope are Lebowitz, *GHS and other inequalities*, Eq. (1.8), printed p. 88. The same deduction is already in this unit's `pinned-ghs-macroscopic-defect.md`, Section 1, Eqs. (3)-(6). No cumulant monotonicity in bonds is used.

Using (4) in the actual V gives the stronger dimensionless loop constraint

\[
 \boxed{\delta\ge\frac{2\sqrt r}{1+r},\qquad
 r\le\delta^2.}
 \tag{6}
\]

The second inequality follows because 2/(1+r)>=1. This treats the WHOLE source-bearing cycle. It is not an estimate for every local cycle inside a larger graph carrying a different source.

## 3. The line-cover source law and its magnetic density

Lift t and w periodically to the nearest-neighbor line Z, with period n. At zero field its two-point function is

\[
 \Gamma(i,j)=\prod_{e=\min(i,j)}^{\max(i,j)-1}t_{e\bmod n},
 \qquad \Gamma(i,i)=1.
\]

Fix the representative cell I={0,...,n-1}. Define the finite positive variance density and the representative-cell pair law by

\[
 v=\sum_{a\in I}\sum_{b\in\mathbb Z}w_a w_{b\bmod n}\Gamma(a,b),
 \qquad
 P_{\mathcal L}(a,b)=\frac{w_a w_{b\bmod n}\Gamma(a,b)}{v},
 \quad a\in I,
 \tag{7}
\]

and, given a,b, use the line augmented component: the interval from a to b is forced open, and every other edge is independently open with probability t_e^2. This follows by summing the two even current counts off the source path, whose joint zero probability is sech(K_e)^2. It is an exact description of the vertex component. Both the source displacement and its two percolation tails have finite first moments for this fixed periodic model, since their weights contract respectively by r and r^2 per period. No uniform correlation length over different cycles is presumed.

Summing line two-point functions over all deck translates yields, including the diagonal,

\[
 \sum_{k\in\mathbb Z}\Gamma(i,j+kn)=\frac{1+r}{1-r}G(i,j).
\]

Consequently, with alpha=(1-r)/(1+r),

\[
 \boxed{V=\alpha v.}                                      \tag{8}
\]

The fourth cumulant has a further correction. Introduce the normalized two-by-two transfer matrices

\[
 T_i(h)_{s,t}=\tfrac12(1+t_i st)e^{h w_i s},\qquad s,t\in\{-1,1\},
 \qquad P(h)=T_0(h)\cdots T_{n-1}(h).
\]

Their determinants are t_i, independent of h, so det P(h)=r. At h=0 the eigenvalues of P are 1,r. They are distinct, and the larger eigenvalue lambda_+(h) and its logarithm f(h)=log lambda_+(h) are analytic near zero. Spin flip makes f even. Put

\[
 v=f''(0),\qquad d=-f^{(4)}(0),\qquad \Delta=\frac d{2v^2}.
 \tag{9}
\]

The equality of this v with (7) also follows from finite open-chain variance sums. These quantities are densities per period, not the moments or Binder defect of one finite cycle; Delta may exceed one.

The cycle moment generating function is the transfer trace ratio. Since the other eigenvalue is r/lambda_+(h), it is exactly

\[
 E e^{hM}=\frac{e^{f(h)}+r e^{-f(h)}}{1+r}.
 \tag{10}
\]

For g(u)=log[(e^u+r e^{-u})/(1+r)], one has g'(0)=alpha and g''(0)=1-alpha^2. Differentiating g(f(h)), with f'(0)=0, gives

\[
 \kappa_{4,C_n}(M)=-\alpha d+3(1-\alpha^2)v^2.
\]

Thus the exact density conversion is

\[
 \boxed{\Delta=\alpha\delta+\frac{6r}{1-r^2}.}             \tag{11}
\]

Dropping its second term would be false even though the variance conversion (8) is exact. This computation uses only a finite two-by-two matrix, not a Gaussian assumption about the spin field.

For completeness, take m consecutive periods with free end boundaries and source w repeated m times. Appending one zero-source leaf shows that its source moment generating function is the ratio of 1^T P(h)^m 1 at h and zero. The appended leaf contributes a field-independent factor. The spectral gap at zero is 1-r>0. The two-by-two spectral projections are analytic in a fixed complex neighborhood of zero and the coefficient of lambda_+^m is nonzero there after shrinking the neighborhood. Hence the logarithm of the moment generating function is m f(h)+O(1), with bounded derivatives through order four. Therefore V_m/m->v and D_m/m->d, where D_m=3V_m^2-E M_m^4. Each fixed periodic model is held fixed while m tends to infinity. The final uniform bounds will follow from explicit r estimates, not an unproved uniform spectral-gap limit.

## 4. Compare the actual cycle geometry with the projected cover

Let Q_0=sum_i w_i^2. The raw original source weight of simple arcs of fewer than n edges, including the singleton arc for a repeated pair, is

\[
 U=(1+r)V-rQ_0.
 \tag{12}
\]

Indeed, for unequal marks the two arcs contribute their two path products, while repeated marks contribute empty parity of weight one and full-cycle parity of weight r. The latter is excluded from U.

In ONE actual cycle augmented experiment, let E be the event that its sourced current has one of those short-arc parity graphs, and its sourceless current has empty parity. With the original G-weighted source and current normalizers, its exact probability is

\[
 \boxed{p=P(E)=\frac{U}{(1+r)^2V}\ge\frac1{(1+r)^2}.}     \tag{13}
\]

The inequality uses V>=Q_0 and hence U>=V. This event excludes an odd winding loop, not all possible cycles of the positive support: even-current decoration may still cover the whole ring. All integer multiplicities have been summed, not truncated.

Given a short arc, the union support is that forced arc plus independent Bernoulli(t_i^2) edges on its complement. Its VERTEX component has exactly the same law as the projection modulo n of the line augmented interval with that forced arc. To couple them, explore the outward tails. Up to the time all n vertices are covered or both growth fronts close, each exposed edge has a different projected edge label. Once all vertices are covered, the projected vertex set is already fixed; any subsequently duplicated edge copies are irrelevant to it. This proves the vertex-law assertion, including singleton and n-1-edge arcs. It does not identify complete internal current records or winding edge counts.

In the cover pair law (7), the probability of a short source path is U/v. Let L_short be its projected vertex submeasure on this event. The actual cycle good submeasure A_good then obeys the exact, recordwise vertex identity

\[
 \boxed{A_{\rm good}=\frac1{1-r^2}\,\mathcal L_{\rm short}.}
 \tag{14}
\]

This is because the respective raw path normalizers are (1+r)^2 V and v, and v/[(1+r)^2V]=1/(1-r^2). The factor exceeds one; it cannot be replaced by one. Source pairs whose cover displacement winds further than a full period remain present in the full cover law, and all project onto the full ring.

Take two independent cover intervals K_1,K_2 with law L and define the deck-translation contact sum

\[
 J=\sum_{k\in\mathbb Z}P_{\mathcal L\otimes\mathcal L}
       (K_1\cap(K_2+kn)\ne\varnothing).
 \tag{15}
\]

Projected intersection is the UNION of these events, so its probability is at most J. It is not the intersection event for one fixed relative lift. The number of successful translates for any two finite intervals is at most 2+(diam K_1+diam K_2)/n. Their finite first moments prove J<infinity. In particular, J is an expected multiplicity, not a probability bounded by one.

Equation (14), independence of the two cycle experiments, and a union bound only after projection now give

\[
 \boxed{\Theta\le 1-p^2+\frac{J}{(1-r^2)^2}.}             \tag{16}
\]

The first term is exactly the probability that at least one cycle experiment is outside its good sector. No independence between the different translate-contact events is assumed.

## 5. The forest comparison controls the contact density, not one lift

The previously proved common-source forest theorem is Theta_m<=(1+tau)delta_m for the finite m-period open chains in Section 3. To use it here, the relevant limiting identity is

\[
 \boxed{m\Theta_m\longrightarrow J,\qquad
 m\delta_m\longrightarrow\Delta.}                       \tag{17}
\]

The second limit follows from the preceding pressure calculation. Here is a complete summation justification for the first.

For four labels inside an interval of the line, the finite free-chain contact kernel equals the corresponding infinite-line contact kernel. The source paths are inside the interval and the internal Bernoulli decorations can be coupled identically. If two full line components meet outside, both must pass the same boundary vertex, so they already meet inside. Thus truncating the tails causes no change to this contact event. The pair correlations also equal their infinite-line products exactly.

Let H(a,b,c,d)=Gamma(a,b)Gamma(c,d) times that fixed-label independent-augmentation contact probability. It is nonnegative and invariant under a simultaneous shift by n. The unnormalized m-period contact mass is its four-source contraction over the finite interval. Reindex by a in the reference cell, c in cell k, with b,d allowed in the line, and by the common period shift. For each fixed relative quadruple the number of allowed common shifts, divided by m, tends to one and is at most one. The sum of all relative nonnegative coefficients is v^2 J, finite by the interval-length estimate above. Dominated convergence therefore gives V_m^2 Theta_m/m->v^2 J. Since V_m/m->v, the first limit in (17) follows. This retains all four source labels and both source normalizers; no rank-one source is replaced by four independently weighted bare sites.

The forest inequality consequently yields

\[
 \boxed{J\le(1+\tau)\Delta.}                              \tag{18}
\]

This passage imports no infinite critical-current theorem. It is an absolutely convergent sum in a fixed, explicitly constructed one-dimensional periodic model. Equations (11),(16),(18) give the useful unoptimized bound

\[
 \boxed{\Theta\le 1-p^2+
 \frac{1+\tau}{(1-r^2)^2}
       \left[\alpha\delta+\frac{6r}{1-r^2}\right].}       \tag{19}
\]

## 6. Uniform constants and the small-defect improvement

By (13), 1-p^2<=1-(1+r)^(-4)<=4r. If delta<=1/4, (6) gives r<=1/16. On this interval,

\[
 \frac{\alpha}{(1-r^2)^2}=
 \frac1{(1-r)(1+r)^3}\le1,
\]

because (1-r)(1+r)^3-1=2r-2r^3-r^4>=0. Also tau<=1 and

\[
 \frac{6(1+\tau)}{(1-r^2)^3}
 \le12(256/255)^3<13.
\]

Thus (19) implies Theta<=(1+tau)delta+17r. On the same interval, the sharper first inequality in (6) gives

\[
 r\le \frac{(1+r)^2}4\delta^2
 \le\frac{289}{1024}\delta^2,
 \qquad17\cdot289/1024<5.
\]

This proves (3). For delta<=1/4 it also gives Theta<=(13/4)delta<=4delta; for delta>=1/4 the probability bound Theta<=1 gives Theta<=4delta. The standard finite disentangling inequality supplies delta<=Theta. This proves (2). No constant optimization or assertion of exact sharpness is intended.

## 7. Legitimate extension and a cycle-accumulation guard

**One-point source-free attachment.** Any finite zero-field ferromagnet attached to a cycle at just one vertex, with no source weight at its other vertices, leaves both V,delta and Theta unchanged. Integrating its spins with the articulation fixed gives the same factor for either articulation sign. A sourced current restricts to a sourceless current on the attachment by the parity handshake identity, so its raw weights factor as well. Contact outside the cycle would force both marked components through the same articulation, already a contact on the cycle. The same argument allows several disjoint one-point attachments. An attachment sharing two vertices is not covered.

**Disjoint union.** For independent connected components with source variances V_j, original defects delta_j and contacts Theta_j,

\[
 \delta=\sum_j(V_j/V)^2\delta_j,\qquad
 \Theta=\sum_j(V_j/V)^2\Theta_j,\qquad V=\sum_jV_j.
 \tag{20}
\]

The first identity is additivity of fourth cumulants; the second follows because a feasible pair and its component lie in one connected component, and contact requires both to choose that component. Consequently the constant-four theorem extends to disjoint unions of the proved cycle/attachment class and forests, with no bound on the number of cycles. The quadratic refinement in (3) is NOT inferred from (20): a small global defect can result from dilution of fixed non-small component defects.

In particular, take m disjoint copies of any fixed source-bearing cycle. Then delta_total=delta_cycle/m, while each local loop product r stays fixed and the sum of those products is m r. This explicitly refutes an attempted replacement of (6) by sum_local_cycles r_C<=delta_total^2 on an arbitrary graph. These are exact independent-component formulas, not a critical-lattice example. The single-cycle bound uses a loop winding around the complete source geometry, not all microscopic plaquettes in a source-scale box.

## 8. Research position and evidence boundary

This batch gives a genuine common-source linear comparison for an unchanged cyclic law, improving the previous small-deletion-cost estimate on this class. It does not prove the same comparison for several source-bearing cycles sharing vertices or edges, for arbitrary four fixed labels, or for the specified three-dimensional critical state. In a multi-cycle region, the parity-sector partition does not reduce to 1+r, the source paths do not project from a single pair of line intervals, and the transfer trace has more than the two eigenvalues used in (10). Simply iterating this proof over individual cycles would ignore both induced sources and their common normalization; the dilution guard already rules out its simplest proposed budget.

No new positive limiting physical defect is obtained. The needed O3 mechanism remains a source-preserving comparison for interacting cycles, or an original native-capacity spread estimate. Fixed pure-power normalization, full-sequence field convergence, the final OS conjunction and special conformal covariance are unchanged open obligations. Graph computations here are not critical cubic simulations.

The exact checker independently evaluates finite spin moments, complete current laws grouped into zero/positive-even/odd classes, and the good parity sector. These classes sum all integer multiplicities. A separate two-by-two formal transfer product verifies the variance and fourth-density conversion against the spin oracle. Left/right first-failure formulas on the cover are checked against direct cycle Bernoulli masks for each short arc, and the good current vertex measure is compared recordwise with its asserted normalization. Zero couplings, repeated source labels, hidden zero weights, unequal couplings, a positive winding regime and genuinely small-defect cycles are included. The forest-density expression for J is explicitly treated as an inherited analytic consequence, not as a newly enumerated infinite series. The checker tests projected contact<=J but the general identity (17) rests on its proof above.

Negative controls retain the incorrect density factor one, the omitted positive pressure correction, and an explicit positive-probability pair of disjoint lifts whose projections intersect. The lifted equality concerns vertex sets only; full-current records are not claimed to agree. One-point source-free attachment is checked on two joined cycles without replacing its source-bearing core law.

Only Ising 3.3.1 paths are writable; every other unit is an equal-status read-only source. Ordinary Git transport failed to resolve github.com in this execution. Tool discovery currently exposes GitHub reads but no write action, and the installed plugin was confirmed enabled. A full checkout and repository-wide consistency check have not been obtained. No central generated registry view is claimed regenerated and no validation rule is weakened. The delivery manifest records actual local/export and remote-read status, rather than assuming publication succeeded.
