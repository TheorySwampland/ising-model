# Positive-route check after the actual variance and response gates

Unit Ising 3.3.10. Research record for the next batch, 2026-10-12 UTC.  
Reader/derivation: `/root/current_route`. Status: **no new positive
physical-response theorem obtained**. This file is a precise route check,
not a manuscript claiming closure or a new review of all cited ancestors.

## 1. The now available upper control and the question it leaves

The owned PB theorem and the concurrent PT/RT theorems concern the same
complete original source history and an independent original FK sample.
Their overlap and differences are recorded in
[`batch16-postfreeze-concurrent-intake.md`](batch16-postfreeze-concurrent-intake.md).
PB/PT retain a fixed source-variance gate with an absolute error at most
\(Vr(B)\). RT's additional predictable stop can then retain any fixed
fraction of that already gated response with a deterministic bound on
the full sample response budget. Its relative estimate does not require
a lower bound on the already retained mean.

These facts solve no spatial first-moment problem. In particular, the
marked response law can concentrate on rare original histories when
the response mean tends to zero. Its bounded intensity and conditional
source variance do not prove that the original complete history reaches
two distinct fresh cavity clusters with macroscopic source masses.
The fresh lower graph inside MH's mass product also remains different
from the upper FK law that generates the prefix.

The attempted next step was to test a capacity/intersection mechanism
that could supply a positive original mass. It led to an already proved
two-visit theorem and an already identified native-capacity gap. Those
findings are recorded below to prevent a repeated derivation from being
counted as the next positive breakthrough.

## 2. Four objects whose laws must remain distinct

Fix a nonzero nonnegative summable source \(w\),
\(X=\sum_xw_x\sigma_x\), \(V=\mu X^2\), and
\(F_z=\sum_xw_xG(x,z)\). Its ordered source marks have law
\(w_aw_bG(a,b)/V\).

| Object | Exact experiment and relevance |
|---|---|
| Complete history \(H\), odd trail \(k_H\), and queried set \(K_H\) | Apply the owned EX/HC source-completing parity rule to one sourced current's parity. \(K_H\) includes zero queries. For distinct marks the odd trail connects them; it need not exhaust their odd component. This is the original MH prior. |
| Native odd component \(S\) | The complete odd-edge component of one sourced current containing its first marked vertex. It can contain unexamined cycles beyond the completed trail. A canceled diagonal source retains its marked component in this native experiment, whereas its MH history is empty. |
| Augmented current component \(C\) | The positive-support component of the first mark in one sourced current plus an independent vacuum current on the full domain. This is the object receiving the one- and two-visit switching identities. “Augmented” here means an added vacuum current, not ordinary FK augmentation. |
| Physical FK marked cluster | Append the standard independent Bernoulli augmentation to the sourced current alone. Its source-pair marginal is the ordinary FK law with connection marks. It is a different component from \(C\). |

The full-history law is the image of the same sourced-current law under
the explicit parity exploration. Its odd trail lies inside \(S\), but
the reverse inclusion is not true. The zero-query endpoints are at most
one lattice step from explored vertices, rather than necessarily vertices
of \(S\). Neither this containment nor the gate gives a lower capacity
bound for the trail or for \(S\).

FM proves a stronger reason to preserve the last distinction. Under the
actual full critical Gaussian source and its original marked joint
experiment, the complete sourced-plus-vacuum current mass divided by
the marked physical FK mass tends to zero in probability. Thus even a
large physical FK mass cannot be assigned to the original current
component, much less to the completed history. No FK mass is substituted
in the arguments below.

## 3. Exact visit moments: the proposed missing bound already exists

FM14 gives the same-domain one-visit switching identity. After the
unchanged source-pair sum it is
\[
 m_z:=\mathbb P(z\in C)=\frac{F_z^2}{V}.
 \tag{GP1}
\]
This is an equality for the augmented current component \(C\), not for
the history trail or native odd component.

Before the additional read, this branch proposed investigating a
two-visit chain bound. The parent directed a read of the exactly matching
peer note `native-path-capacity-anchor.md`. Its Section 2.1 already
reconstructs and proves the needed same-domain inequality:
\[
 k_{z,z'}:=\mathbb P(z,z'\in C)
 \le\frac{2G(z,z')F_zF_{z'}}{V}.
 \tag{GP2}
\]
It even retains a negative correction. This is an established operative
input, not an unpaid estimate or a new result of this branch.

The proof first switches the original marks through \(z\), and then
compares the source pairs \((az,zb)\) with pairs \((az,\varnothing)\)
and \((\varnothing,zb)\). Conditional on a double-vacuum component
record away from \(z\), the respective exterior density factors are
\(\alpha\gamma,\alpha,\gamma\), with \(0\le\alpha,\gamma\le1\).
The elementary inequality
\(\alpha\gamma\ge\alpha+\gamma-1\) pays the comparison. It is not
a claim that the source-switched union's connection occurs in one of
its two individual source components. Repeated marks and repeated
query vertices are checked in that proof. No higher-visit random-walk
chain inequality follows automatically.

## 4. Where the dimension-three threshold really appears

The following calculation locates a possible misleading positive signal.
Take two independent copies \(C,C'\) of the exact augmented current
experiment, with their own independent original source marks. For a
finite set \(D\) and nonnegative coefficients \(v_z\), define
\[
 I_v=\sum_{z\in D}v_z1_{\{z\in C\cap C'\}}.
\]
Independence gives the exact moments
\[
 E I_v=\sum_{z\in D}v_zm_z^2,
 \qquad
 E I_v^2=\sum_{z,z'\in D}v_zv_{z'}k_{z,z'}^2.
 \tag{GP3}
\]
Thus a finite nonnegative capacity quotient for this particular
four-current intersection is
\[
\mathbb P(C\cap C'\cap D\ne\varnothing)
\ge
\sup_{v\ge0,\ v\ne0}
\frac{(\sum_zv_zm_z^2)^2}
     {\sum_{z,z'}v_zv_{z'}k_{z,z'}^2}.
 \tag{GP4}
\]
All probabilities and kernels in this formula have been identified.
There is no auxiliary percolation or physical FK law.

For a diagnostic conditional calculation only, suppose the actual
critical correlation has a two-sided power envelope
\[
 c(1+|x-y|_\infty)^{-p}\le G(x,y)
 \le C(1+|x-y|_\infty)^{-p},
 \qquad p=2\Delta\in(1,3/2).
 \tag{GP5}
\]
This is an additional hypothesis, not a consequence of PB, RT, or the
original problem statement. Use the fixed raw Gaussian
\(w_N(x)=e^{-|x|^2/N^2}\) and a central lattice box \(D_N\) of radius
\(N\). Ordinary discrete shell sums under GP5 give
\[
 F_z\asymp N^{3-p}\quad(z\in D_N),\qquad
 V_N\asymp N^{6-p},\qquad m_z\asymp N^{-p}.
 \tag{GP6}
\]
For the lower bounds, restrict the positive Gaussian weights to a
fixed multiple of that box and sum the power kernel there. For the
upper bounds, sum the integrable local power singularity and the
Gaussian displacement tail; the constants depend on the fixed source
shape and the envelope in GP5. These are deterministic sums at each
fixed scale. They do not assume any continuum correlation limit.

With \(v_z=1\) in GP3 and GP2, one gets
\[
 E I\asymp N^{3-2p},\qquad
 E I^2
 \le CN^{-2p}\sum_{z,z'\in D_N}(1+|z-z'|_\infty)^{-2p}
 \le C N^{6-4p}.
 \tag{GP7}
\]
The diagonal terms are included. The last step uses exactly
\(2p<3\), or \(\Delta<3/4\). Hence the two independently augmented
current components have a positive lower collision probability in
this region under GP5. At \(p=3/2\), the same calculation has a
logarithmic loss. This calculation can be performed first in finite
free outer boxes at fixed \(N\), with their source-field lower bounds
obtained by increasing the outer box; GP2 is already finite-domain.
The fixed-scale actual current completion used in FM supplies the
corresponding infinite-source experiment if it is invoked.

**This is a four-current collision calculation. It is not a positive
Binder or history-response theorem.** In particular, it does not replace
the native component in the next section by \(C\). Its role here is to
explain precisely why a divergent intersection first moment alone was
not the missing three-dimensional step. The second-moment bound is
available; the law of the component that must be hit remains decisive.

## 5. The already paid native capacity comparison and the actual gap

The read native-capacity note keeps one native odd component \(S\) and
an independent augmented current component \(C\). It records the
previously proved finite native/augmented collision comparison
\[
 \delta\le\theta\le2\delta-\delta^2\le2\delta,
 \quad
 \delta=\frac{3V^2-\mu X^4}{2V^2},\qquad
 \theta=\mathbb P(S\cap C\ne\varnothing).
 \tag{GP8}
\]
Its original finite comparison proof is a cited prior input; it was not
newly audited in this branch. The read note proves the subsequent
capacity step directly from GP1--GP2. With
\[
\operatorname{Cap}_{G}(F;S)
=\sup_{v\ge0,\ \operatorname{supp}v\subset S}
 \frac{(\sum_zF_zv_z)^2}{\sum_{z,z'}v_zG(z,z')v_{z'}},
\]
where the zero test is omitted, it obtains
\[
\mathbb P(C\cap S\ne\varnothing\mid S)
\ge\frac{\operatorname{Cap}_{G}(F;S)}{2V},\qquad
\delta\ge\frac{E_{\rm native}\operatorname{Cap}_{G}(F;S)}{4V}.
 \tag{GP9}
\]
The native record may choose the nonnegative capacity test because the
other component is independent. A hypothetical lower bound
\[
E_{\rm native}\operatorname{Cap}_{G}(F;S)\ge cV
 \tag{GP10}
\]
would therefore pay a physical non-Gaussian fourth-defect floor.
No such bound was obtained here.

Under GP5 and within a fixed source-scale region, GP6 turns GP10 into
an expected unweighted native capacity of order \(N^p\). The existing
deterministic crossing-path construction supplies only order \(N\).
Its actual fourth-defect conclusion is correspondingly
\(\delta_N\ge cN^{1-p}\), which vanishes for every \(p>1\).
The read note proves this quantitative bound already; it should not
be republished here as a new gate consequence.

Even a native vertex-mass lower bound of order \(N^p\), together with
macroscopic diameter, would not by itself pay GP10. The note's Section 7
constructs an admissible native odd graph consisting of a small dense
cube with an attached long path. It has mass of order \(N^p\), diameter
of order \(N\), and capacity only of order \(N\). No assertion about
that geometry's probability in the actual critical law is made. The
remaining estimate is probabilistic macroscopic spreading or capacity
under the actual native law, not a deterministic count of vertices.

PB/PT/RT have no term that lower-bounds this native capacity. Their
gate conditions on an independent FK prefix after the complete history
has been drawn; it does not supply a spatial occupation lower bound
for that history or native component. Moreover, even a future proof
of GP10 would give a direct physical fourth-defect route through GP8,
not automatically a positive floor for MH's exterior \(\mathcal R\).
The direct fragmentation term and the SP remainder are separate
nonnegative pieces, so a positive Binder defect cannot be silently
assigned to exterior feedback.

For the specific MH route, what remains is still a lower original
history-and-prefix average of its genuine short-connection probability
times the distinct-cluster source product (or a direct lower variance
loss). PB and RT permit quantitative truncation once that mass is
known; the current capacity results read here do not prove it.

## 6. Read boundary and stopping this route check

The owned operative HC/SP/MH inputs were read at
`caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c` in the PB work. For the exact
history rule, EX Section 3 and its source-cylinder context were also
read at that pin, `source-exterior-response.md` blob
`47926f3cab0b801b346a5d53af03e1f469566a99`; no different exploration
was substituted. PB's accepted final manuscript is blob
`7109aafb13a1a7cd09a6082941c5a92d40faa15c`.

The following additional peer reads were made at the fixed observed
main `d7713db95404c390b69b6c474307a1be682eceeb`:

| File | Git blob | Actual read/adoption scope |
|---|---|---|
| 3.3.8 `work/prefix-variance-localization-batch-16.md` | `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072` | Complete operative main PT1--PT26 and prose; exact original law, inclusive conditional future, fair scan, first gate. |
| 3.3.8 `work/response-weighted-tightness-batch-17.md` | `041e6702be9a20609b6c8041cd173303c37f5da3` | Complete operative main RT1--RT35 and prose; first-moment-preserving moments, genuine response tilt, relative second stop. The intake record states the limited ancestry/review scope. |
| 3.3.2 `work/physical-fk-source-mass-separation.md` | `a567f491a43e178a5c53923f9dcf73ee7111d78e` | Complete FM1--FM29 and all prose/source scope. Used its exact original current experiment, one-visit identity, and current/physical-FK mass distinction; its magnetic-continuity ancestry was not newly re-proved. |
| 3.3.2 `work/native-path-capacity-anchor.md` | `8dc8f628fd6fa2c43707e0d29645d638d53ac6fd` | Complete main and source section. Section 2.1's full reconstructed two-visit proof, the capacity deduction, and Sections 3, 4, 6, 7 were checked for this route. The cited finite native/augmented comparison and separate strict radial-growth proofs remain adopted inputs, not new full ancestry audits. |

The proposed two-visit gap was resolved by reading an existing proof;
the proposed positive inference was blocked at the correct native-law
capacity and history-response transfer. No generic upper-control loop
is continued after identifying that boundary. Only this unit's
`msg/batch17-gated-positive-route.md` was created for this next-batch
route check. No new main theorem, remote write, peer edit, numerical
experiment, or original-problem closure is claimed.
