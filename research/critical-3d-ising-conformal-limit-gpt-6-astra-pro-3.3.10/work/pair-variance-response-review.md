# Full nonauthor review of the pair-history variance response

**Unit:** Ising 3.3.10. **Batch:** 13, 2026-10-12 UTC.  
**Reviewer:** /root/sct_annulus. **Author reviewed:** /root.  
**Decision:** **PASS after the single explicit PV17 hypothesis correction
recorded below.** No unresolved mathematical objection remains to
PV1--PV27 or the complete manuscript at the revised mathematical freeze.

## 0. Exact review object, independence, and correction history

The original complete review object was
[pair-variance-response.md](pair-variance-response.md), Git blob
**37e1979fe7f81487f5988b047e577f0286978e8b**, 22,088 bytes,
514 LF, 0 CR. Its entire text was read continuously, not just its
displayed conclusions or status. The byte-identical original scratch
freeze remains at
/workspace/scratch/85835e247d5d/batch13-pair-variance-proof-freeze.md.

The final object covered by this verdict is Git blob
**1036473127417262d5ee56752dbdbe1b37fead35**, 22,140 bytes,
515 LF, 0 CR. Its SHA256 is
**e5d722a3acb982a5fe0638caefb9691931b2ccbfb7473faaf418acae9d02458a**.
The current file was verified byte-identical to
/workspace/scratch/85835e247d5d/batch13-pair-variance-revised-freeze.md.
The old-to-new difference was read in full and consists of exactly
the following one-sentence change, with its resulting line break.

**R1, proposed by this nonauthor reviewer:** before deriving PV17,
explicitly retain both \(V\ge v_->0\) and \(q_a\to0\). The old
“Conversely, if \(\liminf B_a>b_*>0\)” could otherwise be read
without the latter hypothesis, which had appeared only in a preceding
conditional sentence. PV5 alone does not make its error vanish
without the appropriate small-error premise. The revised sentence
now retains both hypotheses and then assumes
\(\liminf B_a>b_*>0\). The displayed formulas and their constants
are unchanged. This is the minimal scope correction; no additional
critical infrared implication is needed to rescue the old wording.

The PV author supplied no evolving PV derivation to this reviewer
before the formal freeze. This reviewer authored the concurrent GT
manuscript, but GT is not an input to PV1--PV27. The root author is
the nonauthor reviewer of GT, not its mathematical collaborator.
The SP collaboration between /root/history_stress and /root is
explicitly credited in PV and is not represented as an independent
SP review. The new SP input was read in full at its own exact freeze;
its separate assigned review belongs to /root/frontier_transfer.
This file records one independent review of PV, not an additional
proof vote for SP, HC, HS, or the older owned manuscripts.

The unchanged repository read baseline is
**a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9**. The current guide,
ENTRY, input/problem.md and input/README.md were read completely
in this batch before the research and review tasks. Only this review
file is written for the PV review. The PV mathematical manuscript,
other units, shared files, navigation and source ledgers were not
edited by the reviewer.

## 1. The positive physical experiment and PV1--PV5

The source class in PV is exactly one real nonnegative nonzero
Schwartz test \(f\). At a fixed sufficiently small mesh,
\(\sum_x f(ax)<\infty\), so the full spin sum \(X\) and all of its
fixed powers are bounded functions of the spin configuration.
No mesh-uniform bound on their pointwise size is needed here.
Since the diagonal terms of the second moment are positive,
\[
 V\ge b_a^2\sum_x f(ax)^2>0 .
\]
This verifies the normalization at every fixed mesh where a sampled
value of \(f\) is nonzero. It does not give the separate uniform
lower bound \(v_-\).

For every ordered pair, \(G(x,y)\ge0\), and the completed rooted
history law has total mass one. Diagonal pairs have correlation one
and the prescribed single empty history. Therefore the total mass
of PV3 is
\[
 \frac{b_a^2}{V}\sum_{x,y}f(ax)f(ay)G(x,y)=1.
\]
The sign of \(b_a\) cancels. Deleting the finite queried set only
decreases each two-point function, so nonnegative source coefficients
give \(0\le V_h\le V\). This is an actual history law followed by a
fresh deleted free spin law. It never gives a positive density
proportional to the individual signed insertion \(\sigma_x\sigma_y\).
Positivity of the complete square bias used later is a different fact.

For equal tests, each of the three unrestricted labeled pairing
sums in PV8 is, by absolute convergence and relabeling,
\[
 b_a^2\sum_{x,y} f(ax)f(ay)G(x,y)
                   E_{\pi_{xy}}V_h=V\overline V .
\]
The fourth-spin term sums to \(M_4\). Thus its nonnegative pointwise
remainder is exactly \(\mathcal E_a=3V\overline V-M_4\).
It follows algebraically that
\[
 B_a-L_a=\frac{\mathcal E_a}{3V^2}\ge0 .
\]
The equivalence error tends to zero only with the displayed
small-error hypotheses, for example \(q_a\to0\) and \(V\ge v_-\).
For the explicitly chosen target power,
\(q_a^2=c^{-2}a^{2\Delta}\); merely substituting it proves neither
the critical normalization nor M0 or a positive Binder amplitude.
PV correctly distinguishes the inherited SP comparison from its
new local-parameter extension.

## 2. First-hit partition, point hits, and all collisions

### 2.1 The complete first-pair weight

I reconstructed the finite identity from the deterministic EX cylinder
rule. At fixed queried data \((K_h,k_h)\), the unqueried boundary is
the original boundary toggled by \(\partial k_h\); specifying the
history places no further condition on unseen edges. For the first
trail of a distinct even source set, \(\partial k_h=\{x_1,x_j\}\).
Its full-source weight is
\[
 \frac{t^{|k_h|}Z_{B\setminus\{x_1,x_j\}}(E\setminus K_h)}
      {Z_B(E)} .
\]
For the two-source procedure the terminal numerator instead has
empty residual boundary. Multiplication by the original pair
correlation and the fresh residual correlation cancels the two
intermediate partition functions, exactly as SP4 displays.

The common histories are precisely those whose odd trail has not
visited another original source before its terminal hit. A zero
query touching a marked source does not move the trail and does
not violate avoidance. Returning to an already visited vertex,
including the initial vertex, is allowed; no vertex self-avoidance
is used. All queried edges, including zero answers, remain deleted.
The distinct-source cylinders exhaust the original first-hit
partition. This proves the operative PV7 rather than importing
an identity for a different exploration rule.

The same reconstruction works with positive inhomogeneous
couplings: replace \(t^{|k_h|}\) by
\(\prod_{e\in k_h}\tanh\kappa_e\). The deterministic feasible
histories and avoidance events do not depend on those positive
parameter values. This verifies the extension used in PV18.

I also checked SP's two finite NN star examples directly. On the
three-arm star, omitting avoidance counts \(2t^3\) in place of the
actual \(t^3\). On the four-arm star, deleting only odd arms counts
\(3t^4\) in place of \(t^4\). The latter deficit is entirely due
to deleted zero-query arms. These are appropriate tests of the
algebraic shortcuts and are not claims about the infinite scaling law.

### 2.2 The collision cancellation is separate and exact

For distinct labels, subtraction of PV7 from the unrestricted
pairing sum leaves
\[
 e(\mathbf x)=\sum_jG_{1j}
                   E_{\pi_{1j}}[1_{A_j^c}G_{kl}^{K_h}]\ge0 .
\]
For coinciding labels the avoidance event is not reused.
If the equal pair contains label 1, its diagonal history is empty
and that pairing equals the four-spin expectation. Otherwise one
chooses the pairing with the coincident residual pair; the residual
correlation is one on every deleted graph, and the full history
sum again equals the four-spin expectation. Triple and quadruple
coincidences are included by the same parity cancellation.
The remaining two terms are nonnegative and are no larger than
their two ordinary Wick products.

For every coincidence \(x_i=x_j=z\), direct cancellation in the
three labeled Wick products gives
\[
 D_4(\mathbf x)=2G(z,x_k)G(z,x_l).
\]
This remains true under any further coincidences. Consequently PV9
and PV10 are valid on the entire labeled source sum. No assertion
that a distinct-source recursion applies verbatim on a diagonal
has entered the proof.

### 2.3 Same-mesh sums and the two numerical constants

WM3--WM5 bounds the covariance of two exactly integer-translated
lattice boxes. Each displacement in the chosen translated cube
has multiplicity at least \(a^{-3}\). Nonnegativity then bounds
that cube's two-point mass by \(\mathfrak M a^3/b_a^2\).
Partitioning the physical source into unit cubes yields, on the
same sampled mesh,
\[
 h_g(z)\le\mathfrak M q_a\mathcal W(g),\qquad
 |b_a|\sum_xg(ax)\le8q_a^{-1}\mathcal W(g).
\]
This is PV11 with its stated constants. M18 only enlarges an
initial arbitrary nonnegative bump on the sufficiently small part
of the same mesh set. No continuum translation or rescaled mesh
has been substituted.

The HS10 visit bound was checked from the finite switching
involution. The actual trail reaching \(z\) is contained in the
event that its sourced current, with an added independent vacuum
current, connects the starting source to \(z\). Switching gives
the product \(G(x,z)G(z,y)\). The other endpoint of a zero query
need not be visited and is not included in this event.

For one forbidden hit at \(x_k=z\), the three remaining independent
source sums become \(h_{g_1}(z)h_{g_j}(z)h_{g_l}(z)\); the fourth
power of \(|b_a|\) leaves one power outside. The result is at most
\[
 |b_a|\sum_zg_k(az)h_{g_1}(z)h_{g_j}(z)h_{g_l}(z)
 \le8\mathfrak M^3q_a^2\prod_i\mathcal W(g_i).
\]
Three pairings and two forbidden sites give \(48\), without a
query-count moment. Extending the nonnegative sum beyond distinct
tuples is an upper bound, not an identity about avoidance.

For one coincidence the remaining sums instead give
\[
 2b_a^2\sum_z g_i(az)g_j(az)h_{g_k}(z)h_{g_l}(z).
\]
The lattice count for \(g_ig_j\), followed by
\(\mathcal W(g_ig_j)\le\mathcal W(g_i)\mathcal W(g_j)\), gives
\(16\mathfrak M^2a^3\prod_i\mathcal W(g_i)\), since
\(b_a^2q_a^2a^{-3}=a^3\).
The union over six coincidences gives \(96\). Overcounting
multiple collisions is harmless because the summands are
nonnegative. This independently verifies both constants in PV4.

The finite free-box bounds use the original infinite \(G\) as an
upper envelope, so they have the same constants. The two-leg
monotonicity needed here follows from the actual finite switching
identity and the four-label pairing upper bound, including repeated
labels, and survives fixed finite deletions. No FKG property of
the selected history distribution is presumed.

## 3. The real query-dose statements and corrected PV17

Every terminal history deletes all of \(K_h\) along a downward
coupling path of total dose \(D_h=\beta|K_h|\). DS9 at this
deterministic history gives exactly
\[
 0\le V-V_h\le
 \min\{V,\ 2\mathfrak M^2\mathcal W(f)^2q_a^2D_h\}.
\]
This is PV15. Its use under \(\nu_a\) is legitimate because the
fresh state is specified by the history; it does not identify a
conditional law of the original spins.

Divide by \(V\ge v_-\) and split at \(q_a^2D_h=\eta\) to obtain
PV16. The integrand is bounded by one, so convergence of the dose
in probability suffices; no finite expectation of \(|K_h|\) is
required. Together with \(q_a\to0\), PV5 then forces \(B_a\to0\).

For corrected PV17, retain \(q_a\to0\) and \(V\ge v_-\).
The error in PV5 vanishes, and a positive \(\liminf B_a>b_*\)
therefore yields \(L_a\ge b_*/2\) eventually. Substituting
\(\eta=b_*v_-/(4C_f)\) into PV16 yields a probability at least
\(b_*/2-b_*/4=b_*/4\), proving the displayed liminf.
Thus R1 resolves the only missing scope phrase found in this
review. A large dose remains a necessary condition, not a
sufficient lower bound on the actual variance loss.

## 4. PV18--PV19: the single positive denominator and local derivatives

This is the new estimate's substantive step. At a fixed finite graph,
write \(t_e=\tanh\kappa_e\). Directly multiplying the three actual
factors gives
\[
 \frac{Z_{\{x,y\}}(E)}{Z_\varnothing(E)}
 \frac{(\prod_{e\in k_h}t_e)Z_\varnothing(E\setminus K_h)}
      {Z_{\{x,y\}}(E)}
 \frac{Z_{\{z,w\}}(E\setminus K_h)}
      {Z_\varnothing(E\setminus K_h)}
 =
 \frac{(\prod_{e\in k_h}t_e)Z_{\{z,w\}}(E\setminus K_h)}
      {Z_\varnothing(E)} .
\]
There is exactly one vacuum denominator. In particular this is
not obtained by dropping the pair-history normalizer or by
independently bounding ratios with different residual graphs.

For distinct labels, the numerator of \(e(\mathbf x)\) is a sum of
these terms over bad-avoidance histories. For collisions, the
complete pairing specified in Section 2 must first be cancelled
for every parameter; the other two complete sums then have the
same positive form. Since a queried odd edge is in \(K_h\), it
cannot also belong to a residual parity monomial on
\(E\setminus K_h\). Every edge exponent is consequently zero
or one. The physical coefficients are nonnegative because
\(b_a^4\prod_i f(ax_i)\ge0\).

Thus the entire finite-volume error, after summing the sources,
has a nonnegative multi-affine numerator. This conclusion would
not follow by subtracting unrelated positive upper bounds, and
it is not asserted for arbitrary signed tests. The occurrence
of a zero-coupling edge in the fresh graph poses no problem:
it is absent from its polynomial, while all varied original
couplings remain strictly positive.

Group the monomials according to their edge pattern on \(F\), and
divide by the baseline vacuum partition function. This yields
PV19 with \(A_\xi\ge0\), \(p_\xi\ge0\),
\(\sum_\xi p_\xi=1\), and
\(\sum_\xi A_\xi=\mathcal E_{\Lambda,a}(\beta)\).
The latter equality holds even if that baseline error is zero;
in that case every numerator coefficient is zero.

For an explicit uniform comparison, set
\[
 r_{\min}=\min\{1,\tanh\kappa_-/\tanh\beta\}>0,\qquad
 r_{\max}=\max\{1,\tanh\kappa_+/\tanh\beta\}<\infty.
\]
Every monomial \(\prod_{e\in\xi}r_e\) lies between
\(r_{\min}^{m_0}\) and \(r_{\max}^{m_0}\).
Its first two derivatives in the actual \(\kappa\) coordinates
are uniformly bounded, including repeated derivatives at one edge.
The denominator is at least \(r_{\min}^{m_0}\), with bounded
derivatives, and the numerator and its derivatives are at most
a fixed constant times \(\mathcal E_{\Lambda,a}(\beta)\).
The quotient rule proves the finite-volume PV6.

The constants do not depend on history length, source positions,
the size of the finite graph, or the locations of the at most
\(m_0\) varied bonds. They do depend on \(m_0\) and the positive
compact coupling interval. The proof supplies no bound uniform
in a growing cardinality of \(F\), and no extension to a parameter
interval touching zero is claimed.

## 5. Infinite-state completion and the actual C2 passage

I read HC in full rather than rely on its PASS label. Its finite
FK/parity construction gives the parity subgraph marginal by the
cycle-space count \(2^{|\omega|-|V|+k(\omega)}\). Finite boundary
wiring bounds a local FK boundary hit by a plus-boundary spin
magnetization. The exact three-dimensional NN critical theorem
then makes the latter tend to zero at a fixed vertex. Vacuum
parity components are therefore finite. A bounded local tilt and
finite source toggle preserve that property for each fixed even
source set. Every query is incident to the finite union of occupied
components meeting those sources, even when its other endpoint
was touched only by a zero answer. This proves actual completion,
without M0, a query-count mean, or a moving-source tail rate.

HC21 is an ordinary positive finite-pattern density
\[
 \frac{\prod_{e\in F}r_e^{\eta_e}}
      {E_{P^B_\beta}\prod_{e\in F}r_e^{\eta_e}} .
\]
Its first two derivatives are bounded uniformly in the parity
configuration and in the fixed source set \(B\), for bounded
\(|F|\) and the stated positive compact interval. Thus completion
persists for each fixed parameter vector, and HC22 justifies
the indicated fixed local derivative tails. It does not give a
tail estimate uniform in source locations moving with the mesh.

For PV's outer-box passage, fix \(a,F,\kappa\) first. A fixed
terminal query record has a finite-cylinder limit. The limiting
terminal masses sum to one by HC, so on the countable history
space their laws converge in total variation. Equivalently, one
can first keep only histories completing within \(N\) queries,
take the free-box limit on that finite union of cylinders, and
then remove \(N\). The two arguments use the same paid completion.

For each fixed history the finite deleted spin law is the bounded
local exponential tilt of the free law. Its variance converges
after the absolutely summable source is truncated and that
truncation removed. At this fixed mesh it is bounded by
\[
 M_a^{\rm abs}=b_a^2\Big(\sum_x f(ax)\Big)^2<\infty .
\]
The pair weights are bounded by \(b_a^2f(ax)f(ay)\), whose total
sum is the same finite quantity. This dominates the countable
endpoint sums and proves pointwise convergence of
\(V\overline V\) and \(\mathcal E_{\Lambda,a}(\kappa)\).
No claim that \(M_a^{\rm abs}\) is uniformly bounded in mesh is
needed or made.

The vacuum pattern coefficients \(p_{\Lambda,\xi}\) converge by
HC13 and inclusion-exclusion. Choose two distinct attainable
positive values of \(r_e\) for each edge. The \(2^{|F|}\) numerator
values at the product corners converge, since both the error
and the denominator do. The evaluation map on multi-affine
polynomials is the tensor product of invertible two-by-two
matrices with rows \((1,r_e^{(0)})\), \((1,r_e^{(1)})\).
It therefore gives convergence of every \(A_{\Lambda,a,\xi}\).
The limiting coefficients are nonnegative and have sum
\(\mathcal E_a(\beta)\).

This finite-dimensional coefficient convergence implies convergence
of the rational functions and their first two derivatives on
each positive compact parameter box. It is the required \(C^2\)
argument; pointwise convergence alone would not suffice.
The resulting estimate is uniform for arbitrary locations of
\(F_a\) because its algebraic constant uses only \(|F_a|\le m_0\).
Each corresponding outer-box limit was nevertheless taken with
that mesh and set fixed.

Finally, PV20 is the exact bounded spin tilt. For \(X^2\ge0\)
it gives \(cV(\beta)\le V(\kappa)\le CV(\beta)\), and
\(|\partial^\alpha V(\kappa)|\le C_\alpha V(\beta)\).
With the separate lower bound \(v_-\), differentiating
\(\mathcal E_a/(3V^2)\) proves the normalized \(C^2\) conclusion.
This check retains the physical source normalizer and does not
introduce a second unexplained history denominator.

## 6. PV21--PV27: score, full Hessian, and signed contacts

An independent spin-partition reconstruction is especially useful
here. The unnormalized endpoint/history weight satisfies
\[
 G^\kappa_{xy}\pi^\kappa_{xy}(h)
 =\left(\prod_{e\in k_h}\sinh\kappa_e\right)
  \left(\prod_{e\in K_h\setminus k_h}\cosh\kappa_e\right)
  \frac{Z^{\rm spin}(E\setminus K_h;\kappa)}
       {Z^{\rm spin}(E;\kappa)} .
\]
Differentiation gives the unqueried fresh bond mean, the queried
zero value \(\tanh\kappa_e\), or the queried odd value
\(\coth\kappa_e\), always minus the original vacuum bond mean.
After division by \(V\), the exact score is
\[
 m_{h,e}-\mu_\kappa(\tau_e)-\partial_e\log V
             =m_{h,e}-\overline m_e .
\]
This proves PV21 and PV23 with the source derivative retained.
On the empty diagonal history \(m_{h,e}=\mu_\kappa(\tau_e)\),
so its score is precisely \(-\partial_e\log V\), as required
by its endpoint weight proportional to \(1/V\).

Differentiating each of the three record cases gives PV22.
The mixed entry is the fresh covariance only when both edges
are unqueried. Queried record values depend on their own original
coupling only, and that edge is absent from the fresh spin law.
In particular the odd diagonal is
\(-\operatorname{csch}^2\kappa_e\), not a nonnegative squared
observable or a fresh bond variance.

For every differentiable history observable \(U\), the normalized
score gives
\[
 \partial_f E_\nu U=E_\nu(\partial_f U)
                       +\operatorname{Cov}_\nu(U,m_{h,f}).
\]
Apply this first to \(U=V_h\), and then to the two terms of PV24.
Differentiating the covariance produces
\[
 \operatorname{Cov}_\nu(V_{h,f},m_{h,e})
 +\operatorname{Cov}_\nu(V_h,J_{h,ef})
 +E_\nu[(V_h-\overline V)
        (m_{h,e}-\overline m_e)(m_{h,f}-\overline m_f)] .
\]
Together with the derivative of \(E_\nu V_{h,e}\), these are
exactly the five terms in PV25. The derivative of
\(\overline m_e\) cancels the necessary products of means.
The formula is symmetric in \(e,f\); in particular neither
the source-normalization terms nor the queried-odd contact can
be discarded.

The infinite-state differentiations are justified at each fixed
mesh by HC's positive finite-pattern bounds. The ratio
\(G^\kappa_{xy}/G^\beta_{xy}\) is the ratio of the corresponding
finite-pattern expectations in the sourced and vacuum parity
laws, so its first two derivatives have bounds independent of
the pair. The same is true for the history density. Fresh spin
tilts on \(F\setminus K_h\) have uniformly bounded local density
derivatives regardless of the history, and \(V_h\) and its
derivatives are bounded by a constant times \(M_a^{\rm abs}\).
The record values and contacts are bounded on the positive
parameter box. These provide domination for all source and
history sums in PV23--PV25, with the mesh fixed.

The square bias is a positive measure because \(X^2\ge0\).
Moreover,
\[
 \mu_\kappa(\tau_e)+\partial_e\log V
       =\frac{\mu_\kappa(X^2\tau_e)}{V}
       =\widehat\mu_\kappa(\tau_e).
\]
Differentiating this actual tilted spin expectation gives its
bond covariance. Differentiating \(E_\nu m_{h,e}\) instead gives
\(E_\nu J_{h,ef}+\operatorname{Cov}_\nu(m_{h,e},m_{h,f})\).
This independently proves PV27, including its infinite-state
local version, without treating a nonexistent infinite-volume
partition function as an ordinary scalar.

There is a direct diagonal consistency check. In every one of
the three record cases,
\(J_{h,ee}=1-m_{h,e}^2\), including the negative odd case.
Consequently the right side of PV27 on the diagonal is
\(1-(E_\nu m_{h,e})^2\), which is the required variance of a
spin bond under the positive square bias. Replacing the odd
contact by a positive term would fail this exact check.
Positivity of the sum in PV27 yields no upper bound uniform in
the number of bonds summed into a raw stress.

## 7. Limits, stress scope, and the original target

All qualitative completion and coefficient limits are taken
through free outer boxes at fixed mesh and fixed finite
observations. Source summability is then used at that mesh.
The local-parameter constants are uniform in the locations of a
bounded number of varied bonds, not in a growing support size.
Neither fixed-source HC completion nor the finite-dimensional
coefficient argument supplies a moving-source query-tail rate.

A termwise use of PV6 at \(O(a^{-3})\) raw tensor centers gives
only \(O(a^{-3}q_a^2+1)\). Under the chosen target normalization,
the first term is \(O(a^{2\Delta-3})\), which diverges throughout
the target interval. Thus the manuscript correctly leaves
signed cancellation and actual stress control open. No six-cap
SCT response, source-Sobolev estimate, or \(R(a)\) limit exchange
is silently inferred from this bounded-local-parameter result.

A positive limiting fourth deficit, with the corresponding
moment convergence, would witness non-Gaussianity of that
observable. Neither it nor M0, a variance lower bound, the fixed
critical normalization, the common nonzero stress amplitude,
the Ward identity, or the complete all-real-mesh conformal field
limit has been proved here. A vanishing single fourth cumulant
does not identify the complete field as Gaussian.

## 8. Exact source and actual reading record

| Source | Exact version used | Actual review reading and use |
|---|---|---|
| PV original | 37e1979fe7f81487f5988b047e577f0286978e8b | All 514 lines and all prose; initial object independently reconstructed above. |
| PV revised | 1036473127417262d5ee56752dbdbe1b37fead35 | Entire one-hunk difference checked against the complete original read; 515 LF, byte-identical revised freeze; only R1 changed. |
| PV handoff | Author's 110-line initial handoff | Read completely for the frozen object, attribution and actual author read scopes; not treated as a proof. |
| SP | 0b67331cddff2444ac338b44593fb035c0536516 | All 667 lines, SP1--SP26 and all prose; first-pair partition, both NN examples, collisions, source sums and dose corollaries checked directly. |
| HC | de235532c1b5d48235e7fd14d65fe9a983cb76ff | All 602 lines, HC1--HC22 and all prose; finite couplings, critical completion, source toggle and bounded local parameter densities reconstructed. |
| EX | 47926f3cab0b801b346a5d53af03e1f469566a99 | Lines 1--278 and 405--515 continuously; complete query/cylinder rule and operative free-limit/truncation proof, with the beginnings of the following sections visible. |
| HS | 541a45753ca72db4e239b3e4250cdd1427b57f18 | Lines 1--285 continuously this review, covering HS1--HS13; its entire corrected proof had already been independently reviewed by this reviewer in batch 12. That old review is not counted again. |
| WM | e1ae97ef5265ca174a2da040232b3f767c233050 | Lines 1--165 continuously, including the complete WM2--WM7 original-mesh box and convolution proof; no later Ward assertion adopted. |
| M | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | All 250 lines freshly read; M9/M18 envelope transfer, finite switching and pairing proof, repeated labels and absolute source sums. |
| DS | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Lines 1--180 continuously, including complete DS1--DS9 and the opening of Section 3; only the monotonicity and two-leg downward bound are needed. |
| BW | cab446978ca44a1c0847ac9bed13b1a425efb013 | The previously read actual NN tensor interface is background for PV's stress nonclaim, not an additional unverified premise of PV1--PV27. No fresh full BW read is claimed for this review. |

Each owned operative source hash was recomputed from its actual bytes
at the time of review. A prior PASS label was not substituted for
the stated proof reading. The SP math was still at the displayed
freeze when its dependency was checked; a later status-only update
does not alter the version audited here.

For HC's one imported critical analytic theorem I independently
opened the fixed primary
[Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
version 29 June 2014. The returned extracted lines 42--245 were
read continuously: version, abstract, exact finite spin/free-plus
conventions, conditions C1--C4, spontaneous magnetization definition,
Theorem 1.2, and the complete Section 1.4 with Corollaries 1.4--1.5.
They explicitly include the unit NN ferromagnet in dimension three.
This review imports only critical vanishing of spontaneous
magnetization and the stated free/plus thermodynamic convention;
it claims neither a rate nor a fresh read of the whole paper or
its general proof. The remaining finite FK/parity and local-density
steps used here were checked in the complete HC manuscript.

No new external theorem about critical exponents, a conformal field
limit, or higher-dimensional triviality was imported. No numerical
enumeration, simulation or old checker replay was run. The review
used algebraic reconstructions, exact source reads and the new
freeze/difference checks. R1 is resolved in the final frozen
mathematical object, and no further correction is requested.
