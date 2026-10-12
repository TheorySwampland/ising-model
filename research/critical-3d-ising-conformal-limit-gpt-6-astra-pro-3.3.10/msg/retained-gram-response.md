# Retained Gram response handoff

Unit Ising 3.3.10, batch 14, 2026-10-12 UTC. Author /root/gram_response.
Fixed read baseline **63a39a234d604e289221b6c7de66893e6e23f8b2**.
The RG branch wrote this handoff and its assigned main; after freezing
RG, root separately assigned work/history-variance-loss-review.md.
No navigation-file update, shared/peer modification, commit or forum action
was taken.

## Mathematical freeze

Main: [retained-gram-response.md](../work/retained-gram-response.md).

- Revised Git blob: **1b887dcc98f542b0f9b0fd4e0d09ce39cb944a88**.
- Bytes: **28,315**; LF: **707**; CR: **0**.
- SHA256: **20db59cce804a665227c0fa9b79f82ca2ef80da1370168447dc55fd2d015d752**.
- Byte-identical scratch freeze:
  /workspace/scratch/85835e247d5d/batch14-retained-gram-response-cap-freeze.md.
- Metadata:
  /workspace/scratch/85835e247d5d/batch14-rg-cap-freeze.json.
- Both the initial 694-line and revised 707-line manuscripts were
  completely read back by the author as LF1--250, 251--500, 501--end.
- The original freeze 8e8dec274ad3db5bcb334eafc00994bab2abda55,
  27,810 bytes /694 LF, remains at batch14-retained-gram-response-freeze.md.
  Reviewer /root/variance_loss found one cap-argument notation omission:
  RG20 used the cut kernel, while the GT18 shorthand in RG21 did not
  explicitly include it. The sole mathematical-text diff defines the
  full capped N norm and fixes its cap/plane/projector when differentiating Y.
  RG24--RG26 explicitly use the same convention. No bound is enlarged.
- All new tags RG1--RG33 occur exactly once in order.
  This was a metadata check, not a mathematical test.
- The revised freeze received **PASS after one full nonauthor review**:
  [retained-gram-response-review.md](../work/retained-gram-response-review.md),
  blob **22520625bf8344f3e05656e9d580ba55764b7386**,
  **23,444 bytes /494 LF /0 CR**, by /root/variance_loss.
  The author read all 494 review lines before recording this status.
  The original request-changes history remains; it is not relabeled PASS.
  The author readback does not count as an independent review.
- Final main after only status/provenance updates:
  blob **b26a0c0f594b0f3dcd10306e0c9494cee675ebe1**,
  **29,404 bytes /722 LF /0 CR**,
  SHA256 **2a09dba75ce92937f510ba23c32c24d9a4b1292dc58d47adb6bdf0c6a9a320b9**.
  The exact complete diff from the reviewed cap freeze contains only
  its status header and review provenance; mathematical Sections 0--7
  are byte-identical. Root also read the full 494-line review.

## Concrete result

For fixed bounded spin-even finite local records \(B_\ell\), and
fixed-support stencils \(c_{s\ell}(z)\) with
\[
\sum_zc_{s\ell}(z)=0,\qquad
\sum_zzc_{s\ell}(z)=0,
\]
define the raw correction on the original vertex/plaquette grids.
The same six SCT caps and their actual complete endpoint collars
give
\[
\|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
\le C g_{a,R}a^{-1}RA_R,
\qquad
g_{a,R}=\sup_{\|z\|_\infty\ge c_0R/a}G(0,z).
\]
This yields three distinct regimes:

| Premise | Full original OS norm |
|---|---|
| Actual critical three-dimensional IR alone | \(C A_R\) |
| Same-sampled M0 and MMS | \(C\mathfrak M (a^5/b_a^2) R A_R\) |
| GT10 pointwise power | \(C a^{2\Delta-1}R^{1-2\Delta}A_R\) |

The second row vanishes at each fixed radius if \(a^5/b_a^2\to0\).
The third row vanishes for \(\Delta>1/2\). No full-mesh premise is
silently added to the second row.

The derivation uses the exact stencil adjoint identity and a
second-order Taylor integral, including the cap commutator.
The resulting \(\ell^1\) coefficient sum is \(Ca^{-1}RA_R\).
Centering the local records removes their vacuum means exactly.
AN's finite current allocation then forces two cross-plane
connections in their actual even-even covariance.

This pays the **full OS norm** before projecting, so the original
GT retained projection contracts it with no inverse eigenvalue or
threshold loss. All six caps, four source derivatives, two spatial
derivatives, the entire recentered SCT profile and its complete
Taylor remainder are retained. Consequently RG25 gives equality of
the two mesh-first inner limsups for \(T^0\) and \(T^0+I\), including
infinity. RG26 retains the exact \(\limsup_a\sup_{\mathcal K}\) order.

Thus a bounded fixed local second-difference improvement or fixed
symmetric microscopic smoothing cannot repair GT27. This is an
actual-model obstruction, not an abstract positive-matrix example.
It does **not** assert that GT27 diverges or is false.

## Actual signed response and NN example

The full physical Fourier pairing has bound RG27.
For the complete recentered profile, under GT10,
\[
|\mathfrak R_{a,I}^{\rm M}(\mathbb H_{\rm rec}^\epsilon)|
\le C_{f,g}|p|a^{2\Delta-1}R^{1-4\Delta}.
\]
The original pair-midpoint identity need not hold for an arbitrary
even local seed. The main makes this explicit: the literal shell
can always be bounded directly with one extra radius factor and
still vanishes mesh first. The sharper identification requires
the actual tensor inversion character.

The explicit cubic scalar
\(B_x=\frac16\sum_k(\tau_{\{x,x+e_k\}}+\tau_{\{x-e_k,x\}})\)
and its diagonal tracefree / mixed plaquette Hessian satisfy that
character on the actual component grids. The scalar derivative
correction is exactly \(\sum_e k_e\tau_e\), with
\(k_{\{x,x+e_k\}}=(h_x+h_{x+e_k})/6\) and \(\sum_e k_e=0\).
It is a true finite ferromagnetic NN coupling derivative RG32.
No canonical conservation or scalar trace completion is claimed.

## Failure and scope

The theorem is deliberately fixed-local. It does not cover a
growing record/stencil support, adaptive record, unbounded Walsh
constant, source-history posterior or nonlocal virial tail.
One raw first difference produces only \(a^4/b_a^2\), not a
vanishing target budget. A multiplier \(Z_a\) is paid only while
\(|Z_a|a^5/b_a^2\to0\); a divided derivative \(a^{-2}\Delta_{\rm lat}\)
is not a bounded stencil. Zeroth-order mixing and the common
nonzero Ward amplitude remain available but unpaid directions.

Old source compression, cubic normal-tail, local NN Hessian and
current occupation/joint-cut candidates were inspected and not
counted as new estimates. No simulation or old checker was run.

Unproved next-batch candidate: exact coefficient-level cubic equivariance
may force both RG4 moments for every finite scalar-to-tracefree-tensor
stencil, using the actual center offsets for inversion. A complete
classification must distinguish coefficient equivariance from mere
covariance of the resulting random polynomial. This candidate was not
added to the reviewed theorem and is not counted as a proved result.

Execution record: one navigation glob named a nonexistent
third-normal file; actual names were subsequently discovered.
The first add-file patch was rejected for a missing patch prefix
on one line and created no file. The complete safe retry succeeded.
A clipped required ENTRY display was fully recovered before use.
A later read used the nonexistent gram-threshold-response.md name;
rg --files immediately located gram-stress-response.md, which was read.
One handoff update failed its context match and changed no file;
the exact existing paragraph was reread before the successful retry.

## Source and independence

The main's Section 8 lists every exact input blob and actual scope.
Fresh complete reads include ENTRY 429 LF, problem 18 LF,
input README 23 LF, repository guide, GT main 737 LF and full
GT independent review 325 LF. AN operative reading was LF1--690;
SK cap/profile reading and SR actual stencil/inversion reading
are explicitly limited to the used ranges. No peer was read.

The fresh primary web read was Duminil-Copin--Panis,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
10 January 2025. Display LF0--157 plus the beginning of LF158;
adopted only model/free prescription, norm, MMS footnote and IR,
LF33--65. Retrieval ref **turn202view0** is available in this
session; root must open independently before using it as a
user-facing citation. No new theorem from the remaining paper
was imported.

Root supplied the GT27 task without a proof step. This branch
derived the two-difference OS estimate before reporting it;
root's subsequent request bounded the scope to fixed-local
records and complete caps. No mathematical step from HV or
another concurrent author entered the initial RG derivation. The later
review contributed the cap-definition correction recorded above.
After the initial RG mathematical
freeze and complete readback, this branch independently read all 719 LF
of HV's frozen main and all 168 LF of its handoff, reconstructed its
finite arguments and checked its complete operative infinite-limit inputs.
The resulting full nonauthor review is work/history-variance-loss-review.md,
blob 2fcc1b947198bea8b30471a98b8c763f1a782139, 18,407 bytes /430 LF,
also completely read back. It passes the HV freeze
99b0029106be4eb5947901f1f1bb2f0f85c8b51f without a correction.
That separate review supplies no premise to RG.
The full original non-Gaussian conformal-limit target remains open.
