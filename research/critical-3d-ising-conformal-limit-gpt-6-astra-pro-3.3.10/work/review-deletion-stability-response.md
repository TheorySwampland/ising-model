# Nonauthor review of deterministic downward-defect field stability

**Unit:** Ising 3.3.10. **Batch:** 10, 2026-10-09.  
**Reviewer:** /root/fusion_current.  
**Authors reviewed:** /root (Lacia), with the Section 7 contribution
by /root/bond_ward explicitly credited.  
**Frozen main:** [deletion-stability-response.md](deletion-stability-response.md),
Git blob **1262eab344b4d1c616178433f7158d60c1ce8f65**,
648 lines, 26,380 bytes.

**Disposition: PASS for DS1–DS35 and all intervening claims at the
stated scopes. No mathematical revision is required.**
The complete integrated manuscript was read and the following
proof reconstructed independently. Neither author participated in
this reconstruction. The author and contributor's earlier checks
are correctly distinguished from this nonauthor review.

The theorem establishes quantitative stability under finitely
supported deterministic decreases of the actual NN couplings,
including zero couplings, conditional on the original same-mesh
one-bump bound. It supplies a whole-field quadratic Wasserstein
bound in one fixed weighted Sobolev dual. It does not establish the
one-bump premise, an original scaling limit, a common Ward
coefficient, or a conditional free-law statement for a path chosen
by an actual current exploration.

## 1. Complete reading and mathematical dependencies

The frozen manuscript was read in contiguous blocks covering
lines 1–648 after verifying the displayed Git blob. These owned
dependencies were also checked in their actual scopes:

| Source | Scope actually read and used |
|---|---|
| AGENTS.md, ENTRY.md, input/problem.md, input/README.md | All read in full before this batch's research. The exact original state, mesh normalization and full task remain unchanged; AGENTS2.md was not opened. |
| ward-matching-response.md | Complete WM1–WM31, previously read during CF. WM2–WM7 give the same-mesh translated-box source bound; no intervening scale is borrowed. |
| moment-transfer.md | Complete manuscript, previously read during CF. M10–M15 supply finite-graph pairing for arbitrary nonnegative couplings and repeated labels; M18 restricts arbitrary-bump transfer to sufficiently small original meshes. |
| bond-ward-response.md | Complete §1 and §5, BW2–BW4 and BW23–BW29, including the positive graph-polynomial comparison, covariance proof and finite-density limit argument. The local Hessian results in its other sections are not used in DS. |

The finite FK/Edwards–Sokal facts in DS10–DS14 were reconstructed
directly from their displayed weights and conditional update
probabilities. No unread paper body is used as a theorem premise.
The main manuscript accurately limits its Edwards–Sokal citation
to checked metadata/abstract and gives the actual finite proof.
The reviewer did not repeat a failed body retrieval or claim a
new full reading of that paper.

No numerical calculation or older checker was needed. The
substantive risks are signs, coupling marginals, the coefficient
one, function-space quantifiers and the order of limits.

## 2. Downward comparison and the exact dose in the two-point bound

The finite modified free state is the original free state tilted
by the bounded positive density
$\exp\{\sum_e(K_e-\beta)\sigma_e\}$ and normalized. At each
fixed mesh the sum is finite, even when its support later grows
as the mesh shrinks. The density need not have a bound uniform
in the mesh for the fixed-mesh outer-box limit to be valid.
Zero couplings cause no loss of positivity of this finite density.

The two-pair covariance estimate DS5 is valid. Its lower bound
comes from the finite switching indicator representation of
$G(r,s)G(y,z)$ inside the four-spin moment; dropping that
indicator increases the sum. Its upper bound is the ordinary
four-label pairing inequality with the first paired product
subtracted. This argument allows every repeated label and every
nonnegative edge coupling. Alternatively the zero-coupling case
follows from finite-graph continuity.

Differentiating a two-point spin moment with respect to an edge
coupling gives exactly that covariance. Integrating its lower
bound establishes $G_K\le G_L$ for $K\le L$ in the required
finite-modification setting.

For a possibly upward-modified nonnegative $K$, the first
comparison $G_K\le G_{K\vee\beta}$ is therefore legitimate even
when some couplings of $K$ are zero. The remaining comparison
only involves couplings at least the fixed positive $\beta$.
The high-temperature correlation is a ratio of positive,
separately affine graph polynomials in $\tanh K_e$.
For one edge its multiplicative change is bounded by the larger
of the two ratios of the old and new $\tanh$ values. Hence

\[
 \left|\log\tanh K_e-\log\tanh\beta\right|
 \le \frac{2}{\sinh(2\beta)}(K_e-\beta)
          \quad(K_e\ge\beta).
\]

This proves DS7 with the **upward** dose $U(K)$ only.
There is no factor involving the reciprocal of a coupling
which is being deleted.

The reference translated-box bound WM5 then controls each
spin-to-source sum under $K$ by its original value times
$e^{d_\beta U(K)}$. Translation invariance is used only for
the reference state. Along the line segment from $L$ to $K$,
convexity gives $U(J_\theta)\le\max(U(K),U(L))$.
There are two crossed products in DS5, each paid by two
source attachment bounds. Multiplying by the original field
factor $b_a^2$ yields exactly

\[
 2\|K-L\|_1 e^{2d_\beta U_*}\,
       \mathfrak M^2\frac{a^6}{b_a^2}
                      \mathcal W(|f|)\mathcal W(|g|).
\]

This checks DS8–DS9, including the factor two and the power of
$b_a$. The derivative and source sums are legitimate at fixed
mesh because the coupling perturbation is finite and the
source coefficient sums are absolutely convergent.
For $K\le\beta$, $U_*=0$. With a nonnegative source envelope,
monotonicity also supplies the nonnegative variance deficit
used in the first part of DS3.

## 3. Finite FK refinement without an infinite-cluster assumption

The elementary identity DS10 is correct for each of the two
values of $\sigma_u\sigma_v$. Summing compatible spins for a
fixed edge configuration gives the factor $2^{k(\omega)}$,
including isolated vertices, and independent uniform signs
on its components reproduce the free zero-field Ising law.
The cluster expression for the second moment in DS12 follows
by independence of these signs, for arbitrary real weights.

Condition on every edge but one. If its endpoints are already
connected, opening it leaves the component count unchanged,
so the conditional open probability is $p_e$. Otherwise one
component is lost and the odds acquire a factor $1/2$,
giving $p_e/(2-p_e)$. Both expressions increase with $p_e$,
and passing from disconnected to connected also increases
the conditional probability.

Thus the common-edge/common-uniform heat-bath update preserves
the ordering of two configurations when $K\le L$. At zero
$p_e$ an edge stays closed. On the other edges the finite
chain is irreducible and aperiodic with its stated FK law.
The marginal stationary limits and compactness of the finite
joint state space give an ordered coupling. Every finer
component is then contained in a coarser one, proving DS14.
No convergence rate, infinite-volume FK uniqueness, or
description of infinite cluster colorings is needed.

## 4. Reconstructed coefficient-one cluster coloring

Fix the nested partitions. In each coarse component,
$\|v_i\|\le w_i$ follows from the triangle inequality at its
vertices. Fine signs are independent. Choosing an anchor
with probabilities $w_i/W$ independently of the signs
does not bias its sign: the selected fine sign is still
uniform. Separate coarse components use disjoint fine signs
and independent anchor choices, so their coarse signs are
independent and uniform conditional on both partitions.
Conditioning on the coarse partition alone preserves that
same coloring law. Both spin marginals are therefore correct.

With anchor $i$, the vector difference is

\[
 Y-X=\sum_{j\ne i}v_j(\epsilon_i-\epsilon_j).
\]

Expanding in a real Hilbert space and averaging the independent
signs gives

\[
 \mathbb E[\|Y-X\|^2\mid I=i]
 =\left\|\sum_{j\ne i}v_j\right\|^2
       +\sum_{j\ne i}\|v_j\|^2
 \le(W-w_i)^2+\sum_{j\ne i}w_j^2.
\]

This is DS16 with no assumption on the signs of inner
products between the $v_j$. For its average, expand the two
sums separately:

\[
 \begin{split}
 \frac1W\sum_iw_i(W-w_i)^2
     &=W^2-2\sum_iw_i^2+\frac{\sum_iw_i^3}{W},\\
 \frac1W\sum_iw_i\sum_{j\ne i}w_j^2
     &=\sum_iw_i^2-\frac{\sum_iw_i^3}{W}.
 \end{split}
\]

Their sum is precisely $W^2-\sum_iw_i^2$. The case $W=0$
has zero vector weights and is handled separately as stated.
Differences from distinct coarse components have mean zero
and are independent conditional on the partitions, so no
cross term remains when adding them. This proves DS17–DS18
with coefficient one.

Taking $v_x=b_a(f_1(ax),\ldots,f_m(ax))$ and
$w_x=|b_a|\sum_j|f_j(ax)|$ satisfies the pointwise norm
majorization. Averaging the two cluster-square sums in
DS18 gives their Ising envelope variances by DS12.
This independently proves the first line of DS3. It is
not a Gaussian coupling or a replacement of the cluster signs.

## 5. Fixed-mesh thermodynamic limit and mixed moments

At each fixed mesh, the product of two whole spin configuration
spaces is compact and metrizable. Extend a finite-box coupling
outside the box by fixed spins only to place it in that space.
A subsequential joint limit has the specified marginal free
limits, because the changed couplings form a finite set.

For each selected source, the deterministic tail
$|b_a|\sum_{x\notin\Lambda}|f(ax)|$ tends to zero as the box
grows. Finite sums are continuous cylinder functions, and
these tails give uniform convergence over configurations.
The field differences, their squares, and the scalar
envelope variances therefore pass to the joint limit.
There is no mesh limit in this compactness step, and it
does not restrict the eventual allowed meshes.

DS3 implies DS21 directly by the definition of quadratic
Wasserstein distance. Under $K\le\beta$, the ordinary
finite-graph pairing bound together with $G_K\le G$ controls
all fixed even moments by the original envelope variance.
The original M0-to-source transfer applies to that envelope
because its cube-supremum sum is finite. This proves DS22
without assuming translation invariance of the changed state.

For DS23, telescope a product under the chosen joint coupling.
For each summand, Cauchy–Schwarz puts the one changed field
in $L^2$. Hölder places the remaining $n-1$ factors in
$L^{2(n-1)}$, where each needed moment is supplied by its
own marginal's DS22 bound. The factors may belong to
different marginals; independence is not used.
This gives $C\sqrt{D_a}\,a^3/|b_a|$. Degree one and odd
total degree have zero means by spin reversal. The sharper
two-leg estimate DS9 is correctly retained.

## 6. One fixed weighted Hilbert dual for the entire field

The weighted norm DS24 defines a separable real Hilbert
completion. The local point-evaluation argument in DS25
is valid: in three dimensions
$\int(1+|\xi|^2)^{-2}d\xi<\infty$, so Fourier inversion
and Cauchy–Schwarz control a point by an ordinary $H^2$ norm.
Multiplying $f$ by a radius-one cutoff centered at $z$
only uses derivatives of order at most two. On its support
the weight is uniformly comparable to
$(1+|z|^2)^{m_0}$. Hence

\[
 |f(z)|\le C_{m_0}(1+|z|^2)^{-m_0/2}\|f\|_H.
\]

The positive majorant $\rho_H$ is cube-summable when
$m_0>3$, with no claim that it is Schwartz.
At each fixed mesh the series
$b_a\sum_x\sigma_x\delta_{ax}$ converges absolutely in
$H^*$, uniformly over all configurations. It is therefore
a continuous map from the compact product spin space to
the norm topology of $H^*$. This checks DS26 and provides
the stronger fixed-mesh continuity required for the
whole-field extension.

The calculation in Section 4 of this review already took
place in an arbitrary real Hilbert space. Taking
$v_x=b_a\delta_{ax}$ and $w_x=|b_a|\rho_H(ax)$ therefore
gives its coefficient-one bound for the norm squared.
The uniform Hilbert tails pass that norm squared through
the same fixed-mesh joint spin limit. Its scalar right
side is the envelope variance deficit, which DS9 controls.
This proves DS27 and DS30.

For clarity, the resulting coupling is one coupling per
mesh that works for the whole field in this **same fixed**
$H^*$, independent of the later choice of Schwartz tests.
No joint measurability or common coupling over an uncountable
set of all meshes is needed or asserted.

The Hilbert second-moment bound DS28 is also valid even if
some dual Dirac inner products are negative: use their
absolute bound $\rho_H(ax)\rho_H(ay)$ and the nonnegative
spin two-point function. The original envelope variance
then bounds the sum. Thus these laws genuinely have finite
quadratic moments in $H^*$ and the displayed quantity is
a Wasserstein bound between probability laws there.

Finally $\mathcal S\subset H$ continuously, while
$C_c^\infty\subset\mathcal S$ is dense in $H$. Restriction
therefore gives an injective map $H^*\to\mathcal S'$.
For every bounded Schwartz set, its $H$ norms are uniformly
bounded, giving the seminorm estimate DS29.
This proves continuity for the strong Schwartz-dual topology.
The auxiliary scalar envelope in DS27 is an explicit spin
sum, not an illicit evaluation of a generic distribution
on a non-Schwartz function.

## 7. Tightness and transfer of full distribution-valued limits

A uniform second moment in $H^*$ alone would not give
strong tightness there. The manuscript does **not** make
that inference. It supplies a separate compact-embedding
argument in a negative Hermite scale.

The cube estimate gives DS31 with a fixed Schwartz
seminorm of polynomial weight four. Creation/annihilation
formulas and a fixed Sobolev estimate bound that seminorm
of $h_\alpha$ by a fixed power $(1+|\alpha|)^r$.
The number of three-dimensional multi-indices of total
degree $N$ is $(N+1)(N+2)/2$. Hence the expectation of
the negative Hermite norm is uniformly finite for
$s>r+3/2$, exactly as in DS33. The standard Schwartz
Hermite expansion identifies the resulting coefficient
sequence with the original distribution.

The inclusion of the $-s$ space into the $-(s+1)$ space
is compact: outside any finite collection of Hermite
coordinates, the operator norm is bounded by the largest
remaining factor $(1+|\alpha|)^{-1}$, which tends to zero.
Markov's inequality on the stronger norm gives tightness
in the weaker, separable Hilbert space. Its inclusion in
the strong Schwartz dual is continuous, so the images of
the resulting compact sets are compact there.

Under DS34, DS21 makes every fixed finite vector of Hermite
coordinates asymptotically identical between the two laws.
On the common weaker Hilbert space these coordinates
generate the Borel sigma-algebra. Tightness and subsequential
Hilbert compactness therefore identify every pair of
subsequential limit laws. Equivalently, if one family has
an $\mathcal S'$ law limit along a given mesh sequence,
any Hilbert sublimit of the other family has that same
pushforward law, and tightness gives convergence of the
whole other sequence to it. This argument does not require
global metrizability of the entire strong Schwartz dual.

DS23 transfers every fixed mixed-moment limit on that
same sequence. The result does not choose a subsequence
for the original field, prove its limit exists, or make
that limit unique across unrelated original sequences.

## 8. Dose, deterministic scope, and conclusion

At the requested pure power,
$D_a a^6/b_a^2=c^{-2}D_a a^{2\Delta}$.
Deleting $N_a$ edges has dose $\beta N_a$, so
$N_a=O(a^{-1})$ gives a vanishing quadratic cost
$O(a^{2\Delta-1})$ and a norm/Wasserstein or generic
fixed-moment rate $O(a^{\Delta-1/2})$.
The edge-count premise is explicit; no geometric counting
claim for an arbitrary curve approximation is assumed.
The surface- and volume-sized cases are correctly stated
as unpaid by this bound rather than counterexamples.

Finite or countable externally prescribed mixtures of
deterministic coupling fields can average these couplings:
the original marginal remains the original law in each
term, quadratic cost averages with $D_a$, and
$\mathbb E\sqrt{D_a}\le\sqrt{\mathbb E D_a}$ gives the
fixed-moment claim. This is different from conditioning
on a current-selected path, whose law can retain source
and stopping-history weights. No assertion equating that
conditional law to the free deleted graph is used.

The proof retains the exact original one-bump hypothesis,
the original mesh set, and the actual normalization. It
establishes a substantive full-field stability theorem
at that scope. The critical normalization premise,
nonzero/non-Gaussian field, common tensor Ward amplitude,
signed SCT condition and the original complete joint
target remain unresolved. No revision to DS1–DS35 is
requested.
