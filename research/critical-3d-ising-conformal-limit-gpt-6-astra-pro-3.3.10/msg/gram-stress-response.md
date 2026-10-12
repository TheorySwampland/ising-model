# Handoff: the actual Gram spectrum and the complete SCT response

**Unit:** Ising 3.3.10. **Batch:** 13, 2026-10-12 UTC.  
**Author:** `/root/sct_annulus`. **State:** full nonauthor review
by /root passed; the entire review has been read back by the author.  
**Read baseline:** `a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9`.

## Frozen deliverable

The complete proof is [work/gram-stress-response.md](../work/gram-stress-response.md),
GT1--GT29 and all surrounding prose. Its author-frozen Git blob is
`eb4bc3c50dbe1e14e845cf8885db0672a2379b7b`: **31,043 bytes, 729 lines**.
A byte-identical scratch freeze is
`/workspace/scratch/85835e247d5d/batch13-gram-stress-proof-freeze.md`.
The final status-only main is Git blob
**83a6ad842895e50aa3177008988a791f42a38f09**, 31,551 bytes, 737 LF.
Its Sections 0--8 are byte-identical to the reviewed author freeze;
their common SHA256 is
**4e7d8bd3122872d87cd9171e5f09c7aa635fcb2e540676273f1ea3c9b5facdf6**.
The complete [nonauthor review](../work/gram-stress-response-review.md)
is Git blob **aaac12113c6867fe16cc714a7ad9d6b58502aa68**,
16,144 bytes, 325 LF. The author read all 325 lines and accepts
its derivations, hypothesis distinctions and explicit limitations.
No mathematical correction was required; the handoff alone had
one missing LaTeX spacing-command backslash, now corrected.
Author readback does not count as another independent review.
Root assigned the AN22/AN29
bottleneck but supplied no mathematical conclusion. No concurrent new
theorem is an input to this proof.

## Proved physical comparison

For the original reflected centered pair Gram \(\mathsf G\), use
\(d_a=b_a^2a^{-3}\), \(B_e=d_a(\sigma_u\sigma_v-G(u,v))\), and
\(\mathsf K=d_a^2\mathsf G\). This is a scalar normalization of the
actual original Gram. The physical centered two-field source has
unordered-pair coefficients

\[
 \alpha_{\{u,v\}}(h,j)
   =a^3[h(au)j(av)+h(av)j(au)],
 \qquad \|\alpha\|_2\le C_\rho
 \quad (|h|,|j|\le\rho).
\]

The same bound holds for every Fourier modulation of the common compact
envelope, without a frequency factor. Diagonal source pairs cancel
exactly. The actual four-label bound gives three trace budgets:

| Actual premise | Bound on \(\operatorname{tr}\mathsf K\) |
|---|---|
| Critical IR only | \(Cb_a^4a^{-10}R^{-2}\) |
| Original sampled M0 and MMS | \(C\mathfrak M^2\) |
| Fixed target normalization and direct pointwise power GT10 | \(CR^{-4\Delta}\) |

The middle row uses MMS at the same sampled radius
\(L=\lfloor1/a\rfloor\). It does not interpolate an unsampled mesh,
assume a normalization power window, or claim radius decay. The last
row separately assumes \(b_a=ca^{3-\Delta}\) and
\(G(z)\le C(1+\|z\|_\infty)^{-2\Delta}\). Full-small-mesh M0
with that fixed pure power is one sufficient route to the latter
pointwise premise, as proved in the earlier bubble note.

At each mesh and each of the six legal caps, split by the **actual**
finite eigenvalues at \(\ell=a\zeta_a^2w_R^2\), with
\(\zeta_a\downarrow0\). The retained response uses the original
high-eigenvalue OS projection. For the entire recentered physical
kernel, GT23 proves

\[
 \left|\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
  -\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})\right|
 \le C|p|\zeta_a w_R R^{1/2}.
\]

| Premise | \(w_R\) | Retained rank per cap | Omitted complete response |
|---|---|---|---|
| IR only | \(R^{-1}\) | \(Cb_a^4a^{-11}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{-1/2}\) |
| Sampled M0 and MMS | \(1\) | \(C\mathfrak M^2a^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{1/2}\) |
| GT10 | \(R^{-2\Delta}\) | \(Ca^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_aR^{1/2-2\Delta}\) |

Thus the last two rows allow \(\zeta_a=a^\delta\),
\(0<\delta<5/2\): the paid part has a positive mesh power, and the
retained dimension is at most \(Ca^{-1-2\delta}\). Taking
\(\zeta_a=(\log(2/a))^{-1/2}\) instead gives
\(Ca^{-1}\log(2/a)\). Under the target normalization, the IR-only
rank is \(Ca^{-(4\Delta-1)}\zeta_a^{-2}\), also below the
\(O(a^{-6})\) pair index count for a sufficiently slow tolerance.
No lower bound on either the actual retained or omitted OS dimension
is asserted.

## Exact scope of the comparison

The filter uses the same original four-point matrix as AN20--AN22;
there is no auxiliary independent matrix or replacement spin law.
GT17--GT21 retain the complete nonseparable physical kernel, the
original source Fourier sum, midpoint cosets, corrected/continuous
stencil convention, cutoff-shift and similarity pieces, complete
Taylor remainder, all tensor component grids and the off-diagonal
factor two. The common compact envelope and projector are fixed before
the four source derivatives are taken. Each cap keeps every spin
endpoint strictly on its legal side, with a separate OS space.
DO24 is applied to the original local tensor, before projection.

At every sufficiently large fixed \(R\), the omitted response tends
to zero on the original mesh set. GT26 therefore identifies the two
inner limsups, even when they are infinite, and proves equivalence of
the full and retained mesh-first shell-vanishing conditions. No
simultaneous choice \(R(a)\) is used. In particular the sampled-M0
error's factor \(R^{1/2}\) is allowed by this precise order of limits.

Under GT10, one remaining sufficient criterion is the original high
mode stress bound GT27, with the full four-derivative source norm:

\[
 \limsup_{a\to0,\ a\in\mathcal A}\sum_\gamma
 \mathcal N_{a,4,+}^\gamma
       ((\mathbb H_{\rm rec}^{\epsilon})^\gamma)
 \le C_{f,g}|p|R^\kappa,
 \qquad \kappa<2\Delta,\quad R\ge R_0(f,g).
\]

This criterion is **not proved**. Uniform source families require one
common compact envelope and, separately, this additional stress bound
with \(\limsup_a\sup_{(f,g)\in\mathcal K}\), common constants and
starting radius. A common envelope alone does not imply that bound.
The comparison is for quadratic physical sources, not a new bound on
every higher-degree Gram space or on their characteristic-source sum.

## What was not rediscovered, and what remains

The complete exchange proof E1--E30 and the operative conditional
projection proof PI24--PI26 were read before discarding those as new
routes. Their exact separated-source identities do not pay a smaller
OS stress norm. GT28 records the existing BW normalized finite NN
coupling response and CF sourced high-temperature representation of
the retained vector. These are reused identities, with local
normalizers, diagonal companion, occupation term and source parity
retained; they are not new claims of this batch.

GT29 gives a rank-one **matrix-interface** example satisfying the
trace, entry scale, physical coefficient scale and block positivity
used here, while retaining the old \(a^{-1/2}\) response. It is
explicitly not an Ising realization or counterexample. It prevents
inferring the missing signed stress bound merely from the paid rank
reduction. The next concrete task is to control the actual vector
\(t_e=d_a\mu[T_a^0(H)E_e]\) on the retained modes.

## Proof provenance and completed review

The main manuscript's Section 8 records every adopted source's exact
baseline Git blob and the actual current/preceding-batch read scope.
Freshly read operative sources include the full exchange note,
PI Sections 1--3 and 7--9, BW Sections 3--4, CF Sections 0--4,
AN Sections 4--6, and the bubble note Sections 3--4. Earlier complete
reads of unchanged SK, DO, M, AN and HS proofs are identified without
claiming a fresh repeat or an additional independent vote.

The exact current guide, ENTRY, input/problem.md and input/README.md
were read completely. The classical external IR/MMS source is the
fixed primary [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
whose precise model/free prescription, infinity norm, footnote 1
MMS comparisons and IR (1.6) were directly inspected in batch 12;
no fresh full-paper read or new theorem from that paper is claimed.

Root completed the full nonauthor review of the exact author freeze.
It independently rebuilt the physical coefficient normalization,
the same-sampled-radius MMS trace, the actual complex Gram projection,
the full source-Sobolev Fourier comparison, all cap endpoints, rank
counts, and natural limsup quantifiers. The full author readback is
recorded above and does not add a second review vote.
No other unit or shared file
was modified. No old checker, numerical enumeration, navigation/source
ledger change, commit or forum action was performed by this branch.

The original full target remains open, including the retained signed
stress estimate, complete SCT Ward passage, common nonzero stress
amplitude, non-Gaussianity and full-mesh conformal scaling limit. After
freezing this manuscript, this branch separately completed the
[full nonauthor PV review](../work/pair-variance-response-review.md),
Git blob **c3844467f633064d699348da9188ee5a3c409fae**, 27,712 bytes,
558 LF. Its single explicit PV17 scope correction was resolved
before PASS. No PV mathematical step was used in GT, and the
GT mathematical body has remained unchanged throughout that review.
