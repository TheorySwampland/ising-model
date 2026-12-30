# Complete-mask residual response and the plane-source frontier

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.

The new [AB proof](../work/d8e193-all-degree-schur-intake-and-budget.md)
and its [complete non-author review](../work/review-all-degree-schur-intake-and-budget.md)
turn the peer all-degree Schur theorem into an exact residual-response
interface for the original complete bulk mask. Its missing input is now
explicit: a scale-uniform summable budget for the responses after every
lower degree of that same mask has been removed.

The [original problem](../input/problem.md) is unchanged. **All O1–O5
remain open**: fixed pure-power normalization, full field/moment convergence,
non-Gaussianity of the limit, the complete OS requirements and full
conformal covariance. These are distinct obligations, not implications
of finite Gram coercivity or a scalar source comparison.

## 1. What the all-degree input actually supplies

The peer DS theorem is pinned at
[d8e1934](https://github.com/TheorySwampland/ising-model/blob/d8e193435e166080505cf25d84a2390e8a26f89d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-degree-top-schur.md).
For a marginal of a finite ferromagnetic Ising graph of maximum degree
D and couplings bounded by J, its complete degree-k top Schur satisfies

\[
S_{k,B}\succeq c^k I,\qquad
c=\vartheta(1-\vartheta)^D e^{-2DJ}>0.
\]

The graph degree is the degree of the original graph. The observed
marginal need not remain a pair-interaction model. Pins are permitted.
The independent verification conditions on all original spins outside
the chosen small blocks and controls the full coefficient vector;
cross terms are not discarded. In the cubic critical application,
choosing vartheta=1/2 gives c=2^(-7) exp(-12 beta_c).

The [source record](../input/sources/d8e193-all-degree-schur-intake-and-budget.json)
binds the current author/review bytes separately from their older frozen
objects. Their finite result supplies coercivity. It does not control
the response vector or commute a scale limit with an infinite degree sum.

## 2. An exact tail on the entire original observation mask

Keep the original rational independent **bulk** mask

\[
\pi_x=\frac{\alpha g_N(x)/\lambda_N}{1+\alpha g_N(x)/\lambda_N},
\qquad \lambda_N=\sum_x g_N(x)G(x),\quad
g_N(x)=e^{-|x|^2/(2N^2)}.
\]

At fixed N and alpha, m=sum pi_x is finite, so B is finite almost surely.
For the original summable positive spin-linear target X, let g_B be its
posterior and let P_{<=d,B} project onto every raw monomial of degree at
most d in the entire B, including constants. The complete tail is

\[
\operatorname{Tail}_d
=E_B\big[\|g_B\|_2^2-\|P_{\le d,B}X\|_2^2\big]
=\sum_{k>d}E_B\|\operatorname{Proj}_{k,B}X\|_2^2.
\]

This is an exact nonnegative telescoping/Tonelli identity. In the
unpinned zero-field positive-linear-target experiment, even layers
vanish by spin flip. That parity statement is not imposed after
arbitrary nonzero pins in the more general DS theorem.

Define the complete residual and its good-mask response budget by

\[
r_{S,B}=E[(X-P_{<k,B}X)\sigma_S],\qquad
\mathcal R_k=E_B\left[1_{\mathsf G(B)}
                 \sum_{|S|=k}r_{S,B}^2\right].
\]

Here G is the same original covariance row-good event used in FC/FB.
The [published factorial budget](../work/full-mask-far-row-factorial-budget.md)
and DS give

\[
\boxed{\quad
\operatorname{Tail}_d\le
C\alpha^3\varepsilon_N V_X+
\sum_{k>d}c^{-k}\mathcal R_k,\qquad \varepsilon_N\to0.
\quad}
\]

The bad-mask cost is paid **once for the total tail**, using its bound
by V_X. It is not repeated for infinitely many layers.

For each fixed distinct tuple S, let B^(S) force every vertex of S
selected and retain all other original Bernoulli bits. The exact formula is

\[
\mathcal R_k=\sum_{|S|=k}\left(\prod_{i\in S}\pi_i\right)
E\left[1_{\mathsf G(B^{(S)})}
              |r_{S,B^{(S)}}|^2\right].
\]

Both the lower-degree projection and the good event still use the
entire forced mask. The displayed factor does not permit replacement
of the response by a fixed unconditioned cumulant tensor.

## 3. Fixed-scale integrability and the actual remaining degree gap

The bound |r|^2<=V_X and factorial mask moments prove

\[
\sum_{k\ge1}c^{-k}\mathcal R_k
\le V_X(e^{m/c}-1),\qquad
E(1+c^{-1})^{|B|}\le e^{m/c}.
\]

This gives the needed domination at each fixed N and alpha. It does
not give a useful bound uniform in N: on, for example, the admissible
vanishing-strength branch alpha=N^(-1/4), the actual mean mask count
can grow at least as a constant times N^(3/4). No passage from a fixed
finite-dimensional projection to a uniform spatial-limit degree tail
is justified by this exponential estimate.

For k=3, subtracting the optimal linear predictor leaves a signed
linear combination of original spins, and the existing FC positive
envelope controls it. For k=5, the lower projection also contains cubic
terms. The residual is no longer a linear spin source. The finite
three-leaf example in the credited peer memo already shows loss of
monotonicity after optimal linear subtraction; it is not a counterexample
to polynomial approximation. Iterating DSS/FC needs a new justified
response estimate.

A possible sufficient bound would be
R_k<=A V_X(K alpha)^k for all odd k>=5, with constants independent of
N and K alpha<c. Summing then gives a higher tail of order alpha^5;
combined with the existing cubic result on N/lambda_N<=alpha<=alpha0
it would control the full excess over linear prediction. **This
response premise is unproved.** The statement is a checkable target,
not a new critical posterior theorem.

## 4. A finite calibration separates Gram decay from Jackson control

Take m independent ferromagnetic dimers with edge correlation
t=tanh(J) in (0,1/2). They form a finite graph embeddable in the cubic
lattice, not the homogeneous infinite critical experiment. For the
top raw monomial, subtracting all lower degrees gives exactly

\[
R=\prod_{j=1}^m(\sigma_{2j-1}\sigma_{2j}-t),\qquad
S_{2m}=(1-t^2)^m.
\]

Thus even a Dobrushin family can have an exponentially small ordinary
top Schur. The same family nevertheless has the positive heat-bath
single-block spectrum

\[
0,\quad1-t,\quad1+t,\quad2
\]

on the exact raw degree layers. Tensoring their triangular raw-degree
filtration proves the full form comparison

\[
H\succeq(1-t)\mathcal N_{\rm raw},\qquad
\boxed{\quad
\|f-P_{\le d}f\|_2^2\le
\frac{\mathcal E(f,f)}{(1-t)(d+1)}
\quad}
\]

for every f, m and d. This is a genuine uniform Jackson inequality in
that family. Exponential raw Gram decay therefore does not refute such
an inequality. The actual critical marginal still needs its own full
Dirichlet form or observed-coordinate approximation argument, including
low/high cross terms. A lower bound on a compressed heat-bath block is
not the same form comparison.

## 5. What the new plane results do and do not transfer

The [bounded peer intake](../input/peer-audits/d8e193-plane-source-intake.md)
and [source record](../input/sources/plane-regular-scale-source-intake.json)
reopen the actual PL/RC results at the same fixed d8e1934 snapshot.
PL proves

\[
c_\rho\sqrt N\le\lambda_{\rm plane}(N)\le C_\rho N
\]

on every sufficiently large real scale. This is the spectral norm of
the fixed plane covariance window, distinct from lambda_bulk above.
RC selects N_j from the actual weighted axial susceptibility H_n and
proves, in the original complete Gaussian plane experiment,

\[
\|d_{N_j}\|^2\le C\delta_{N_j}^{1/10},\qquad
0\le\alpha^{-3}(Q^G_3-Q^G_1)
\le C(\delta_{N_j}^{1/10}+\alpha^2).
\]

Its review contains an additional explicit proof of the sharper
physical close-pair estimate C(eta+N_j^(-1)) at distance eta N_j.
The proof includes diagonal atoms and uses the inverse of the compressed
Schur operator, not a compression of its inverse. No density or
intersection with a preassigned vanishing-deficit branch is known for
these selected scales.

The intake derives a legitimate fixed positive compact-target extension:
w<=C_w g and the nonnegative labelled fourth kernel give d_w bounded
by the same minimum of pair kernels at the same block normalization.
Reapplying the positive fourth-root interpolation gives the displayed
upper estimates with delta_w, in that **same Gaussian plane experiment**.
Alternatively, scalar PC2 comparison can change the defect on the
right without changing the Gaussian target. Neither operation identifies
the Gaussian plane observation law with the bulk Bernoulli mask or
a sourced-current law.

A positive complete tensor norm b on these same scales would give a
defect lower bound c b^10; a positive normalized gain needs its alpha^2
remainder removed, for example by alpha_j tending to zero. The lower
input remains unproved. These upper estimates supply no positive
ordinary-fold Gamma and no count-entropy bound.

## 6. Reassessment of the original obstruction

After the occupation and degree-budget batches, the active route stays

\[
\delta_R\ge4b_\beta\Gamma_R,\qquad
\text{target}\quad\liminf_{R\to\infty}\Gamma_R^{\rm sep}>0.
\]

The [common-record resampling representation](../work/ordinary-fold-conditional-resampling.md)
and [complete transport decomposition](../work/ordinary-fold-all-pair-transport.md)
specify the next positive collective estimate. The resampling integral
keeps the inverse mass of the actual shared record and permits only
compatible common orders; its signed conditional-loss budget remains
uncontrolled. The new Gram, occupation and plane bounds do not provide
that positive mass. The exact-divisor product-seed shortcut already has
a vanishing upper certificate and is not reopened as an amplitude proof.

The genuinely different challenger remains the original-reference
dense contact-count entropy rate, followed by its distinct physical or
reflected gap. Current plane tensor regularity does not estimate the
component-law Radon–Nikodym density in that challenger. There is no
additional active route consisting merely of the new upper bounds.

The newest 3.3.2 occupied-branch theorem is undergoing a separate exact
source-law intake. Its status will be assessed from that finite proof;
no Gaussianizing branch or normalized component identity is silently
substituted into the preceding Gamma or entropy criteria.

## 7. Verified preceding publication and restart record

The preceding occupation/budget publication is
[23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735](https://github.com/TheorySwampland/ising-model/commit/23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735),
parent68bc250c0f68e1fead3c6aecbf5ddc6b4ca52fc2,
tree c73a3d6c5fd65bfaf3c1a41280836b426704e183.
All **22 changed own files** were read back at that immutable commit
and matched exact content and Git blobs. All **1914 outside-unit
blob/mode entries** were preserved against its parent. Local sync ended clean.

The unchanged artifact gate passed 813 indexed files, 130 claims,
36 sources, 44 records, 196 dependency paths, 191 pins and 1814 local
links in350 Markdown files, with13 negative controls and46 available
members of10 recovery groups. These are artifact checks, not a proof
of the mathematical claims or completeness of their declarations.

The [bounded eighth publication review](../input/peer-audits/review-eighth-occupation-publication.md)
and [its exact bindings](../input/peer-audits/review-eighth-occupation-publication.json)
bind the same22 published own files. Its reviewer was the separate
OC stress reviewer, not the OC author, and explicitly performed an
editorial/provenance review rather than another complete mathematical
review. The1390-to68bc parent refresh changed only peer files. The
coordinator independently compared every review binding with23d8f4e.

During final synchronization, peer main3fe5fbd advanced the two defect-unit canonical files used by the preceding94a540d intake. Their exact reviewed bytes are now preserved as [current localization](../input/peer-audits/current-localization-94-source.txt) and [shifted seed](../input/peer-audits/shifted-current-seed-94-source.txt) text archives. The existing source record points to these bytes and keeps the original commit/URL under origin; the later peer files and all their tree entries remain intact. This is source preservation, not a new mathematical adoption. The separate plane-source record also corrects the ordinary-fold source pin to its verified23d8f4e snapshot; its proof blob is unchanged.

The introducing Git commit identifies this degree-response batch;
the explicit receipt in the [machine-readable record](degree-response-and-plane-frontier-2026-10-08.json)
belongs to the preceding23d8f4e publication. The
[recovery guide](recovery-publication-2026-10-07.md) retains the user-named
a610a386 and041d614c results and the remaining qualified missing history.
Only this unit has been edited. All original obligations remain open.
