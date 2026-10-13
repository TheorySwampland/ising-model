# Original-history source floor and an inert-source diagnostic

**Unit:** Ising 3.3.8. **Date:** 2026-10-13 UTC.
**Status:** exploratory note, no formal numbered batch or independent review.
**Formation:** root formed the original-history floor; global_resume
formed the independent isolated-source extension of the CG calibration.
The original non-Gaussian conformal-limit problem remains **OPEN**.

This note preserves two exact observations that belong to the next
amplitude investigation. They are not inserted into frozen B50 or B51.
The first is an original-law constraint. The second explains why its
scalar value alone cannot supply a graph-uniform inverse response
bound; it is not an original-history or cubic-lattice counterexample.

## 1. The original history cannot lose all lower source variance

Use the exact VB19 contract for a fixed nonnegative summable source w:
V=mu_E X_w^2>0, L_h=V-V_{H_h}, and original proper history nu_w.
That source proves

    delta(w)=3V E_nu L_h+e(w),
    delta(w)=3V^2-mu_E X_w^4,   e(w)>=0.

Rearranging, without dropping its nonnegative remainder, gives

    E_nu V_{H_h}=(mu_E X_w^4+e(w))/(3V).

Jensen applied to X_w^2 yields mu_E X_w^4>=V^2. Since deletion
monotonicity gives 0<=V_{H_h}<=V pointwise in h, it follows that

    1/3 <= E_nu[V_{H_h}/V] <= 1.

If U=V_{H_h}/V in [0,1], then for any theta<1/3,
E U <= theta+(1-theta)nu(U>=theta). Hence

    nu(U>=theta)>=(1/3-theta)/(1-theta),
    in particular nu(V_{H_h}>=V/6)>=1/5.

The strict-versus-nonstrict threshold convention does not change this
lower bound: one may use U<theta on its complementary event and then
weaken the resulting inequality. This is an actual original-nu fact.
It does not claim a positive geometric repair or retained response.

For a sequence with normalized V=1 and delta(w)->0, nonnegativity
in VB19 further yields E_nu L_h<=delta/3->0, whence

    E_nu V_{H_h}->1.

Thus a hypothetical Gaussian fourth-moment limit would force nearly
all original source variance to survive history deletion on average.
A contradiction would require an actual geometric or amplitude reason
why these same histories cannot have that survival. This note provides
no such new reason.

Root formed these deductions and reported a targeted wording search
of VB44/FH34/GR42/PB18, without a comprehensive novelty assertion.
Global_resume subsequently read VB44 lines 300--420, including the
complete VB19 display and its original-history explanation, and checked
the deductions. Its own earlier complete VB475 read is also retained.
The old four-point/history source theorem is used through VB19;
no new complete read of its peer SP source is claimed here.

## 2. An independent source component preserves the scalar floor

Take the finite complete-graph/ghost calibration proved in B50,
with quantities V_n, V_{H,n}, R_n and true geometric repair G_n.
Its leaf source sums to one, the ghost source is zero, and its actual
vacuum q law and fresh lower FK law satisfy

    V_n->1,        V_{H,n}->0,
    R_n->rho(2c)^2>0,
    0<E G_n<=V_{H,n}->0,

for fixed 1/2<c<1. The construction is a finite heterogeneous
ferromagnet, not the original critical nearest-neighbor model.

Adjoin a vertex z having no incident edge in either full E or H.
Give z a source mass a>0 and multiply every original source weight
by b>0. Keep the original deleted set K in the CG component.
The isolated spin is an independent symmetric sign, so the source
variance and retained lower variance are exactly

    V_n^*=a^2+b^2 V_n,
    V_{H,n}^*=a^2+b^2 V_{H,n}.

The full and retained cluster-square observables similarly decompose
as a^2 plus b^2 times their CG observables. Consequently

    R_n^*=b^2 R_n.

The isolated vertex does not change the true q law: it contributes
only a factor independent of the K-label in the relevant partition
functions. Every positive-q parity label is supported in the original
component. A feasible H parity repair has no edge at z, hence leaves
its singleton cluster intact; all variable source-square increments
are multiplied by b^2. Taking the infimum over the unchanged feasible
repairs proves the exact pointwise identity

    G_n^*=b^2 G_n.

Thus this is the true geometric cost under its actual product q and
lower FK law, not an optimized or substituted probability experiment.

Because the old CG source has total mass one, 0<=V_n<=1. Therefore
for every n, not only in the limit,

    V_{H,n}^*/V_n^* >= a^2/(a^2+b^2).

Choose, for example, a=b. The lower variance ratio is then at least
1/2 at every n, while

    E G_n^*/V_n^* ->0,
    R_n^*/V_n^* -> rho(2c)^2/2>0.

More generally any ratio a^2/(a^2+b^2)>=1/3 supplies the scalar floor.
It does not restore a graph-uniform implication from vanishing mean
geometric cost to vanishing response. The lower source variance may
be carried by a component wholly unaffected by the parity repair.

Global_resume formed this independent-component modification after
root reported the original-nu floor. Root checked and accepted its
mathematical point in subsequent discussion. That check is coauthor
feedback, not a new independent-review vote. The modification uses
the already fully derived B50 calibration and introduces no new
Erdos--Renyi theorem or external source assumption.

## 3. Exact conclusion for the ongoing research

The original-nu floor prevents copying the bare CG mechanism in which
lower source variance vanishes throughout all histories. Nevertheless,
a positive global amount of surviving source variance, by itself,
does not force mass into the same clusters or region that carry the
parity constraint or retained response. The original-model task must
use joint spatial/source information. A scalar floor plus high parity
rank or positivity of an unweighted repair is not that information.

No claim above constructs an original nu_w whose laws equal the toy
family. No conclusion contradicts VB19 or the original non-Gaussian
conformal-limit statement. The main source versions are VB44
475 LF / SHA256 098d17f16683235df9657ba25c45255dc5d10737c516294157b44fb31db70a2a
and B50 main692 / SHA256 515745923182257dfda08e7d439b6762d90b631ee8ef6b51db39ca9e902f1d5a.
All calculations here are analytic; no simulation or enumeration
was performed. B51 main and submitted formation remain unchanged.
