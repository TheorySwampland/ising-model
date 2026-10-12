# History variance loss: batch-14 handoff

**Unit:** Ising 3.3.10.  
**Author:** /root/variance_loss.  
**Baseline:** 63a39a234d604e289221b6c7de66893e6e23f8b2.  
**Status:** HV1--HV32 and the complete mathematical freeze passed
the full nonauthor review by /root/gram_response. The author read
all 430 review lines and made only status/provenance updates.

## Final artifact and reviewed mathematical freeze

Main proof: [history-variance-loss.md](../work/history-variance-loss.md).

- Current status-updated Git blob:
  **51bce2bea74aff7f97f0d4ef39ef51636bcf4d54**.
- Current UTF-8 bytes: **32,281**; LF: **733**; CR: **0**.
- Current SHA-256:
  **e3077972fc40fb86eafacf9a9aa56e8eb407e1a6de08e43fe6a8cad7de68ad7c**.

The exact mathematical freeze reviewed without requested correction:

- Git blob: **99b0029106be4eb5947901f1f1bb2f0f85c8b51f**.
- UTF-8 bytes: **31,513**.
- LF: **719**; CR: **0**.
- SHA-256:
  **ca652e8bde0df72f7403458ce3c504e7595fde0e0f8de19b44b51c3e04337e27**.
- Byte-identical scratch freeze:
  /workspace/scratch/85835e247d5d/batch14-history-variance-loss-freeze.md.
- Metadata:
  /workspace/scratch/85835e247d5d/batch14-hv-freeze.json.

Full independent [review](../work/history-variance-loss-review.md):
Git blob **2fcc1b947198bea8b30471a98b8c763f1a782139**,
**18,407 bytes /430 LF /0 CR**, verdict **PASS**.
The original scratch freeze is retained unchanged.

Only the two assigned HV files were created. Other unit files,
navigation, shared files, commits and forum actions were untouched.
The root received candidate findings but supplied no HV derivation.
No author check is counted as an independent review.

## Main result

Keep exactly the SP/PV positive source law
\[
 \nu(x,y,h)=w_xw_yG(x,y)\pi_{xy}(h)/V,\qquad
 V=\mu\left(\sum_xw_x\sigma_x\right)^2,\quad
 \Lambda=E_\nu[V-V_{K_H}],\qquad w_x=|b_a|f(ax)\ge0 .
\]
Every zero query stays in \(K_H\).
For an FK cluster \(C\), let \(M(C)=\sum_{x\in C}w_x\) and
\(S(\omega)=\sum_CM(C)^2\).

### Independent original FK fragmentation

For fixed \(K\), closing those edges in a sample from the
original unweighted FK law is a different operation from
sampling the new free deleted graph. The exact decomposition is
\[
 V-V_K=
 \underbrace{\varphi[S(\omega)-S(\omega\setminus K)]}_{F_K\ge0}
 +
 \underbrace{\varphi S(\omega\setminus K)-\varphi^KS}_{R_K\ge0}.
\]
The second sign follows from the actual finite FK
outside-law comparison with \(K\) conditioned closed.
Averaging uses \(H\sim\nu\) independent of original
\(\omega\sim\varphi\):
\[
 \Lambda=\mathcal F+\mathcal R,\qquad
 \mathcal F=E_{\nu\otimes\varphi}
                 [S(\omega)-S(\omega\setminus K_H)] .
\]
No exponential-in-\(|K|\) denominator estimate is used.

If deletion splits a cluster of mass at least \(s\sqrt V\)
so that every remaining piece has at most \(1-\eta\) of its
mass, the direct loss is at least \(\eta s^2V\).
Thus HV12 bounds the normalized loss below by
\(\eta s^2\) times this event's probability.
The event and \(\nu\) are invariant under rescaling \(b_a\).
That macroscopic event probability is not proved positive here.

### Actual edge restoration

Restore each actual queried edge from coupling zero to \(\beta\).
In its current absent-edge free FK graph,
\[
 \Delta V=
 \frac{t}{1+tG_{uv}}
 \left[\operatorname{Cov}_\varphi(S,1_{\{u\leftrightarrow v\}})
   +2E_\varphi(1_{\{u\nleftrightarrow v\}}M(C(u))M(C(v)))\right],
 \qquad t=\tanh\beta .
\]
Both terms are nonnegative; the manuscript proves the finite
association property used for the covariance sign.
Telescoping and averaging give HV19, including
\[
 \Lambda\ge\frac{2t}{1+t}\mathcal A,\qquad
 \mathcal A\le\frac{1+t}{2t}V ,
\]
where \(\mathcal A\) is the actual sum of the two-cluster
mass expectations along restoration.
The full bracket sum \(\mathcal Q\) is comparable to
\(\Lambda\), with constants \(t/(1+t)\) and \(t\).
These are finite source-variance budgets without
an \(E_\nu|K_H|\) assumption. A lower bound on
\(\mathcal A/V\) remains unpaid.

### Exact completion has a quadratic bias

Given \(H\), sample fresh \(\omega^-\sim\varphi^{K_H}\).
Force all queried odd edges open and independently add every
queried zero edge with probability \(t\).
The upper configuration then has exact marginal
\[
                   d\widehat\varphi=(S/V)\,d\varphi .
\]
This is HV20, derived through the original finite HC parity/FK
count and complete EX cylinder, including the diagonal empty law.
It is not the independent unweighted sample of the first result.
Its merger gain satisfies
\[
 E[S(\omega^+)-S(\omega^-)]
          =\Lambda+\operatorname{Var}_\varphi(S)/V .
\]
The subtraction cannot be dropped. HV27 gives an exact
two-vertex NN witness. The critical infinite law is obtained
at fixed mesh from finite histories and finite source truncation;
no infinite uniform cycle-space law is introduced.

## Paid bound and failure

An isolated two-vertex FK cluster gives an unconditional local
finite-energy lower bound:
\[
 \Lambda\ge 2t(1-p)^{10}E_\nu
                 \sum_{\{u,v\}\in K_H}w_uw_v,\qquad
 p=1-e^{-2\beta}.
\]
All possible such source weight is at most
\(24b_a^2a^{-3}\mathcal W(f^2)\).
For \(b_a=ca^{3-\Delta}\), \(\Delta\in(1/2,1)\), this
is \(O(a^{3-2\Delta})\to0\).
This limits that particular microscopic lower certificate,
not the actual variance loss. A collective cluster-mass
mechanism is required to improve it.

The proof does not infer a positive amplitude from a large
query count, the square-biased merger gain, or FK association.
No new Gaussian criterion or unreviewed concurrent result
is adopted. The exact full Ising target remains open.

## Read and review scope

The complete ENTRY (429 LF), problem (18 LF), input README
(23 LF), guide, SP (677 LF) and PV (524 LF) were read.
Main Section 7 records exact blobs and all continuous ranges
of HC, DS, M and HS actually consulted, plus the fresh
FKG/Edwards--Sokal/proceedings primary-source ranges.
The ADCS critical premise is reused through the owned HC
proof, not claimed freshly read from the entire primary paper.

The author read the entire main manuscript in three continuous
ranges before freezing, then checked the actual small edits
to its mesh-positivity clause, fixed-mesh cylinder-to-law passage,
and separation of the finite HV27 witness. Formula tags HV1--32
were checked for complete sequential presence. These are author
and artifact checks only.

No simulation, enumeration or old mathematical checker was run.
The initial combined source output clipped a middle section;
the missing SP/PV ranges were separately recovered before use.

The nonauthor review independently reconstructed all HV1--32,
including the distinction between independent fragmentation,
actual restoration and source-biased completion. It checked
the sign of \(R_K\), all conditioning normalizers, zero-query
Bernoulli probability \(t\), the cluster-square bias subtraction,
the original fixed-mesh infinite passage and the complete
failure boundary. No mathematical or textual correction was
requested. The author then read all 430 review lines in two
continuous displays, 1--235 and 236--430. The current main
differs from its reviewed freeze only in status/provenance;
all proof, source and failure paragraphs remain.

The RG author froze the separate RG mathematics before reading
HV and provided no HV derivation. This is one full nonauthor
review; the author's readback is not another independent vote.
