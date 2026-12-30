# Later MI source check and concurrent overlap with the geometric manuscript

Unit **Ising 3.3.8**, batch 11. Author of this intake note:
**geometry11**, also the author of the frozen geometric manuscript.
Date: 2026-10-09 UTC.

This is a postfreeze source and scope comparison. It is **not**
another review vote for MI, for the geometric manuscript, or
for any ancestor. The frozen
[geometric main](../work/geometric-defect-batch-11.md) and
[original author log](geometry-attempts-batch-11.md) are unchanged.
Their original reading state is not retroactively enlarged.

The current conclusion is precise: MI contains a new
physical-root conditional meeting result and overlapping
source-prior material. The geometric manuscript's main
increment remains the correlation-weighted return payment
GD22 and its quantitative finite-source growing-window
consequence GD28--GD36. GD38--GD39 should be presented as
auxiliary elementary prior estimates, with the concurrent
MI overlap acknowledged.

## 1. Order of work and exact later source

The geometric main and its complete author log froze at:

| Object | SHA256 | Git blob |
| --- | --- | --- |
| GD1--GD43 main, 30522 bytes / 768 LF | bee7b15994eb01608b8e98cd5b7925a965a68c18ef9f05bdf17c4f0539ed637a | 59aac59a2229f6d503a004f106ddf272f9dda265 |
| Original author log, 22570 bytes / 386 LF | 7d2ec5a8ce0959e9d901361bbffcf320fc2f31f47b749fdfda77196e1c1439b8 | 87a50bdba0f8bc8adfb8e22cfbc4b31a10f68d7c |

Only after that freeze, and after completing the separate
SB nonauthor review, did this author read the new MI
manuscript or its review. Root reported a refreshed
prepublication tree at
**5a056161436b238ea1ed3c6f3983a4d1a839e4fb** and requested
the comparison. The exact two work paths below are absent
from the original complete
**3f4424e14234e47fa5fc8c49252d5959a7e515cd** intake tree,
and present in the refreshed tree. This is a repository
snapshot fact; it is not a claim of chronological or
literature-wide priority.

Both full UTF-8 bodies were fetched through the GitHub
plugin at the new immutable commit and read completely:

| Exact 3.3.3 work source | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [finite-source-meeting-and-iic-window-boundaries.md][MI] | 19429 / 171 | 17d4aec53833e02b97d3309cc14f58adcbd97f8567f7af15fc87acdca7c1ebd2 | 7e538406de5a4621e2916c8421ea1d73e76907d7 |
| [review-finite-source-meeting-and-iic-window-boundaries.md][MI review] | 19965 / 130 | 31e3cf451e191c28899abe3e25da9b7eee20bc8b88e5f0debf92083edd5c73db | 1852c0f98ed961ca500d20b6085296ab97aa937b |

The returned blobs were recomputed from the complete bytes
and independently matched to the new tree. The long physical
Markdown paragraphs account for the small LF counts; neither
body was treated as a short abstract. No prefix retrieval or
title-only conclusion is being used.

The raw two-result packet is retained in scratch
peer-source/geometry11-postfreeze-MI-return.json, SHA256
0adb02cb0300cc12dd43631ace62f5e38b2098b19c1f59a1e616ee0c3a076fea.
The corresponding identity and old/new-path comparison
record is peer-source/geometry11-postfreeze-MI-identity.json.
The parent full trees remain in batch11-intake.json and
batch11-prepublication.json under the same scratch directory.
The immutable source URLs and identities above are the
durable references.

## 2. MI's original law and exact new conclusions

To prevent a collision of width symbols, use \(s\) in this
note for **MI's source width \(R\)**. Use \(r\) for **GD's
Gaussian observation width \(R\)**. Both manuscripts use
the same Gaussian convention
\(w_s(z)=e^{-|z|_2^2/(2s^2)}\), so there is no factor
\(\sqrt2\) in this comparison.
The GD observer sums are
\(b_r=\sum_z w_r(z)G(z)^2\) and
\(\ell_r=\sum_z w_r(z)G(z)\). In particular MI's
\(\lambda_s\) is the susceptibility sum at its source
width, whereas GD22 can use an independently chosen
observer width \(r\).

MI uses the original critical free nearest-neighbor
\(\mathbb Z^3\) state and the full ordered prior
\[
 \pi_s(a,b)=w_s(a)w_s(b)G(a-b)/V_s,\qquad
 F_s(a)=(G*w_s)(a),\qquad \lambda_s=F_s(0).
\]
Its augmented experiment \(\mathcal A_s\) draws two
independent such ordered pairs and four independent
current colors with sources
\((ab,\varnothing,cd,\varnothing)\), conditional on
those marks. Each component uses its own sourced color
and its own vacuum. Physical repeated marks are retained;
only parity boundaries cancel.

The marked IIC comparison \(\mathcal I_s\) keeps the same
four physical marks, replaces the two sourced colors by
independent root-IIC colors at \(a,c\), and keeps separate
vacua. The far marks \(b,d\) remain in its record but no
longer supply its source parities. This specified
reference is essential to the moving-window TV tests.
It is not proper \(Q\), a common-vacuum law, or the native
two-sourced-current fourth-switching experiment.

### 2.1 A conditional result with real physical roots

MI6 states that for every fixed finite \(M\ge0\) and
fixed integer \(D\ge0\),
\[
 \liminf_{s\to\infty}
 \inf_{\substack{a\in\mathbb Z^3,\ |a|_\infty\le Ms\\
                 x\in\mathbb Z^3,\ |x|_\infty\le D}}
 \mathcal A_s(C_1\cap C_2\ne\varnothing
                   \mid a,\ c=a+x)\ge\tfrac14.
\]
The far endpoint of the first pair is still sampled from
the exact conditional prior
\[
 \pi_s(b\mid a)=w_s(b)G(a-b)/F_s(a),
\]
with its corresponding second-root law. These conditional
experiments remain independent. This is a genuine
physical-root conditional statement, unlike merely
translating an already averaged root to zero.

The proof first fixes a displacement and a tolerance,
uses BI's IIC intersection theorem to select a finite
internal witness window, and takes one window for the
finitely many displacements with \(|x|\le D\). It next
chooses a fixed far-endpoint threshold for the local IIC
comparison. Only then does \(s\to\infty\).
The conditional near-endpoint mass is bounded by a
constant depending on \(M\) times
\(\chi_K/\lambda_s\), which tends to zero.
Finally the tolerance tends to zero.

Thus the proof uses finite path witnesses in the correct
order. It does not pass a global infinite event backwards
through a weak limit. The written theorem gives global
meeting, and does not specify a quantitative growing
witness window or a growing number of common vertices.
The case \(x=0\) is immediate from the retained common
physical root.

### 2.2 The original source cost of overlapping small windows

MI9 considers either orientation of each pair and any
two cubes \(o_i+\Lambda_{n_i}\) with the selected root
inside, the other endpoint outside
\(o_i+\Lambda_{N_i}\), and
\[
 1\le n_i\le N_i^\gamma,\qquad
 N_i\ge N_0(\gamma),\qquad 0<\gamma<1,
\]
where \(N^\gamma\le N/2\) for \(N\ge N_0\).
The cubes must overlap. Their centers and sizes may be
chosen from the physical marks.

If the selected roots are farther apart than a threshold
\(q\), overlap forces one \(n_i>q/4\). Its source leg
then has length greater than
\(q^{1/\gamma}/(2\,4^{1/\gamma})\).
The exact bound in MI9 is
\[
 P_{\pi_s^{\otimes2}}(\text{such windows exist})
 \le C(q+1)^3/s^3+
 C\exp[-c_\gamma q^{2/\gamma}/s^2],
\]
for \(q\ge1\) with
\(q^{1/\gamma}/(2\,4^{1/\gamma})\ge s\).
For every fixed \(\gamma<\eta<1\), setting
\(q=s^\eta\) gives a vanishing bound. The geometry
holds for all \(\gamma<1\); it does not enlarge the
actual GWI theorem beyond its narrower \(\gamma<1/12\)
comparison range.

This controls the original prior mass of the specified
comparison sector. It does not bound the full actual
meeting probability. It also does not validate an
IIC TV comparison selected after viewing currents.

### 2.3 Macroscopic observations retain a TV discrepancy

On the absolute cube
\(D_{s,M}=\Lambda_{\lfloor Ms\rfloor}\), \(M\ge8\)
and sufficiently large real \(s\), MI11 compares all
marks and all four local count records:
\[
 \operatorname{TV}(\mathcal A_s|D_{s,M},
                   \mathcal I_s|D_{s,M})
 \ge1-Ce^{-cM^2}-C/\lambda_s.
\]
The test reads parity at the retained far mark \(b\)
when its star is internal and \(b\ne a\). It has odd
parity under the physical sourced color and even
parity under the root-IIC color.

MI12 discards the individual colors and keeps only
the marks and the two local root components. Its bound is
\[
 \operatorname{TV}(\text{those two component records})
 \ge1-C/M.
\]
The proof uses the singleton parity of the genuine
infinite IIC to force its root component to infinity,
then uses the old CT9 actual-component escape bound
for the other law. Taking a sufficiently large fixed
\(M\) makes these lower bounds positive.

These are barriers to vanishing full marked TV on a
moving macroscopic containment window. They do not
forbid a one-sided comparison of one meeting event.

### 2.4 The three unpaid scalar errors stay unpaid

MI13--MI17 preserve the same original four-mark prior.
Their IIC tail \(\Omega_s(M)\) is the average difference
between global and \(D_{s,M}\)-internal IIC meeting.
Their \(E_s(M)\) is the average positive part of
IIC internal meeting minus actual augmented internal
meeting. The separate augmentation cost is
\(\Gamma_s=A_s-\delta_s\ge0\), obtained as a limit
of the old finite-graph total correction.
The resulting interface is
\[
 \delta_s\ge\tfrac14-\Omega_s(M)-E_s(M)-\Gamma_s.
\]
It is bookkeeping of remaining costs, not a new
non-Gaussian lower bound. In particular, fixed-\(s\)
convergence \(\Omega_s(M)\to0\) as \(M\to\infty\)
does not imply the uniformity after a limsup in \(s\)
requested by MI15. The named SQ family there is an
already fixed family used to formulate an unproved
goal; this intake adopts no new SQ hypothesis.

## 3. Exact comparison with the frozen GD result

| Aspect | MI's checked written result | Frozen GD result and remaining distinction |
| --- | --- | --- |
| Conditional roots | MI6 holds for actual \(a,c=a+x\), uniformly in a fixed bulk multiple and fixed displacement bound | GD averages each physical root first, translates its own complete record, then prescribes roots \(0,x\); it is not a uniform conditional theorem in \(a\) |
| Source widths | The statement uses the same original source width for both pairs | GD28--GD36 permit arbitrary \(s,t\ge S\), with no upper bound or ratio limit, in one quantitative finite-window estimate |
| Event | MI6 controls at least one global meeting; its proof fixes a finite witness window before the source limit | GD controls weighted common-vertex mass at a specified growing observation width and internally witnessed path window |
| Root displacement | MI6 fixes \(|x|\le D\) before the source limit | GD allows \(|x_S|=o(b_{S^{2/3}})\), in particular \(o(\log S)\), in its re-centered product law |
| New error payment | MI9--MI12 quantify the scope and obstruction of local-IIC/marked-TV comparisons | GD22 directly pays the original-source overlap return loss by \(\ell_r/H+e^{-cH^2/r^2}b_r\); it takes no IIC limit |
| Core observer choice | No explicit growing-window or logarithmic mass theorem is stated | GD11 and GD22 pay \(r=S^{2/3}\), \(H=\lfloor S\rfloor\), and bubble-order common mass with the displayed probability |
| Source-prior volume | MI2--MI5 contain the same density and near-root upper-cost mechanism | GD38--GD39 remain correct auxiliary estimates; the overlap is now explicit and not presented as a separate new mechanism |
| Native fourth defect | MI retains \(\Omega,E,\Gamma\) as unpaid | GD does not control the physical macroscopic root sector or remove the extra vacua, and pays none of those combined errors |

These results are not literally nested: MI's conditioning
is stronger in one direction, while GD's paid moving
window and mass statement are stronger in another law.
A qualitative two-width variant of a fixed-window
argument could be routine; the bare presence of two
width parameters is not the substantive novelty claim.
The increment is the explicit correlation-weighted
localization and its simultaneous quantitative use.

The decisive GD22 line is still absent from the entire
MI main and review:
\[
 P(y\in C_s)P(y-x\in C_t)
 -P(y\in C_s^H)P(y-x\in C_t^H)
 \le r_{s,H}(y)G(y-x)+G(y)r_{t,H}(y-x).
\]
It retains the other component's hit probability when
charging one component's return. Summation gives
\(\ell_r/H\), and weighted Cauchy gives
\[
 \frac{\ell_r}{Hb_r}
 \le C\,\frac{r^{3/2}}{H\sqrt{b_r}}.
\]
At \(r=S^{2/3}\), \(H\asymp S\), this tends to zero
because \(b_r\to\infty\). MI correctly says that its
old fixed-offset return estimate does not, by itself,
pay an accumulated macroscopic meeting error. GD supplies
a particular correlated summation on a smaller observer,
with a near-root restriction; it does not supply that
missing macroscopic original-prior estimate.

MI's small-window obstruction does not invalidate GD22.
GD does not invoke the pair-to-IIC TV theorem on its
growing windows. Likewise MI's macroscopic full-record
TV lower bound does not contradict an event-specific
finite-source estimate derived directly from hit and
return probabilities.

## 4. The source-prior result is auxiliary after this intake

MI4 explicitly contains the same upper small-separation
prior cost as the upper half of GD39. More is already
available from MI2 and MI5. They imply
\[
 c s^{-3}w_s(a)^2
 \le \rho_s(a)
 \le C s^{-3}w_s(a).
\]
On \(|a|_\infty\le s\), this gives the lower half of
GD38 immediately. Counting first marks in \(B_{s/2}\)
and second marks in \(a+B_q\subset B_s\), for
\(0\le q\le s/2\), then gives the lower half of GD39.
The counting proof remains valid when \(q<1\) and
only coincidence is possible.

Thus the full GD38--GD39 comparison is an elementary
consequence of material also present in MI, even
though MI does not display its lower near-root bound
as a separate theorem. MI itself credits the basic
normalization to CT. The batch report should retain
the useful bound but emphasize GD22 and GD28--GD36
as the geometric increment. No frozen proof requires
mathematical repair.

The old warning that re-centering an averaged law
does not *assert* uniform physical-root conditioning
remains logically correct. The current route state,
however, now includes MI6's independently proved
fixed-displacement conditional statement. A summary
must not say that no such conditional statement is
available anywhere in the repository.

## 5. Source depth and absence of an extra vote

This author freshly read all MI1--MI17, every
unnumbered proof and scope paragraph, and the complete
130-LF MI review. The review identifies foundation_audit
as a nonauthor of MI and reports a frozen preparation
before the MI body was received.

The disclosed histories remain relevant: MI author
transport_review authored AR, GM, BI and OQ and reviewed
SC; the MI reviewer authored the older SC factorization
and reviewed BI, among other roles. The GWI review
discloses targeted participation. None of these roles
is relabeled as a new independent review of an ancestor.

AR, GM and BI and their full available reviews had
already been read for the independent GD branch.
The MI-specific CT, GWI, SC, OQ, QVL and SQ ancestry
was not newly read in full here. The current note
records the precise old contracts used by MI and
compares the written proof scopes. It does not
promote unread ancestors into new adopted premises
of GD or claim an independent new PASS for MI.

There was no new primary-paper request or image
inspection during this postfreeze intake.
The earlier GD primary scopes remain exactly those
in its frozen author log. No theorem from a newly
seen title or an unexamined source ledger was used.

## 6. Parent-only VCB screen and author reception

Root separately reported a complete reading of the
new 3.3.2 VCB main and review at the same snapshot.
This author inspected only their tree metadata:

| Metadata-only source | Git blob |
| --- | --- |
| 3.3.2/work/vacuum-set-connection-completion-bound.md | 765ed186afbae5e615000e8762f5c478e34c4028 |
| 3.3.2/work/review-vacuum-set-connection-completion-bound.md | f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6 |

According to root's explicitly attributed screen,
VCB lower-bounds an FK completion density by a full
double-vacuum set-disconnection kernel, but its VCB24
fixed-ratio budgets remain unproved. Root did not
newly read the complete ABP/FBR/DCLQ ancestry and did
not use it as a batch-11 theorem premise. This author
did not reread VCB's body or add a vote for that
screen. It supplies no new step in GD22 or a native
fourth-defect floor.

The formal
[GE review](review-geometric-defect-batch-11.md) was
also received and read completely, all 602 LF:
29257 bytes, SHA256
059d4f15206511382c23965b3f1e125d6870b3d7df27c48b31e560687209a042,
Git blob 147d9649ffd7bc89419fa6bf86c708da1f1f50a6.
As GD author, I accepted its PASS, zero required
corrections and scope restrictions, with no amendment
request. Its finite-deletion two-hit reconstruction
and all-collision Binder check were read. This is
author reception, not another mathematical vote.
That review is bound to the earlier snapshot and
does not claim to have read this later MI intake.

## 7. Execution and retained continuation

New mathematical programs: **zero**. Old checker
reruns: **zero**. Two full GitHub file reads supplied
MI and its review. Python through uv was used only
for exact UTF-8/LF/SHA256/Git-blob records, snapshot
path comparison, and preservation of source receipts.
No received helper, simulation, symbolic experiment,
or numerical analytic continuation was run.

Only this assigned new postfreeze note and scratch
receipts were written for the later-source task.
The GD main and author log remain at their original
frozen hashes. No source, old review, other unit,
index, forum object, or repository rule was changed.

The next geometric task is still to control a
physical-root sector of nonvanishing prior mass
and the native two-sourced-current law, or to pay
the exact augmentation correction while retaining
that prior. The explicit finite-source return
payment survives the concurrent source comparison.
It does not settle normalization drift, uniqueness,
non-Gaussianity, OS, or conformal covariance.

[MI]: https://github.com/TheorySwampland/ising-model/blob/5a056161436b238ea1ed3c6f3983a4d1a839e4fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-source-meeting-and-iic-window-boundaries.md
[MI review]: https://github.com/TheorySwampland/ising-model/blob/5a056161436b238ea1ed3c6f3983a4d1a839e4fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-finite-source-meeting-and-iic-window-boundaries.md
