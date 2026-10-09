# SCT kernel handoff

Ising 3.3.10, batch 11, 2026-10-09 UTC.  
Author: /root/sct_kernel. Read baseline:
3f4424e14234e47fa5fc8c49252d5959a7e515cd.

Main manuscript:
[sct-kernel-response.md](../work/sct-kernel-response.md), SK1--SK33.
The complete proof passed the
[nonauthor review](../work/sct-kernel-response-review.md) by
/root/micro_insertion, with no mathematical revision.

Reviewed proof: Git blob
732b7d809cd7c338823ff8a6ba70483578ed749e,
32516 bytes, 908 lines.
Review: Git blob a9e1ccd5237dbf4363d9145e4ab6db6285c622be,
13102 bytes, 309 lines; the author read it back completely.
Final main manuscript after the status-only update: Git blob
ab6a66483a2f77c5729476148818ce14c04bb6f7,
32875 bytes, 915 lines. The mathematical body is unchanged.

## New result

M0 and the already reviewed original-state DO24 imply an actual
whole two-field SCT response bound
\[
|\mu[T_a^0(F_R^\epsilon(\cdot-c))\Phi_a(f)\Phi_a(g)]|
\le C_{f,g,r_0,M0}|p|a^{-1/2}R^{1/2},
\qquad \epsilon=0,a.
\]
The sources have common fixed compact support and the shell
encloses the source cutoff. The bound retains the actual tensor,
plaquette centers, pointwise diagonal trace, normalization, and
original mesh set. It improves the old common-profile OS radius
factor \(R^{3/2}\) to \(R^{1/2}\) in the physical response.

The mechanism is an exact Fourier decomposition of a smooth
source-dependent tensor profile \(\mathbb H(u;y,z)\). Its complete
normalized response is a summable family of
\[
\mu[T_a^0(\mathbb H_{kl})
       \Phi_a(\rho e_k)\Phi_a(\rho e_l)].
\]
The two modulated field fourth moments are uniform in the
frequencies, since their absolute envelope is the same \(\rho\).
Four source-coordinate derivatives suffice for the six-dimensional
Fourier coefficient sum. Each coefficient is estimated in its own
actual six-cap OS pairing. There is no absolute microscopic
external-pair sum and no factor \(b_a^2a^{-6}\).

## Paid interface

For the complete odd source-center term of order \(2k+1\),
and for the exact SR Taylor remainder after \(N\) retained odd
orders, SK26 gives respectively
\[
C_k|p|a^{-1/2}R^{1/2-2k},
\qquad
C_N|p|a^{-1/2}R^{1/2-2N}.
\]

The corrected-minus-continuous **physical** response differences
are now paid term by term:
\[
C_k|p|a^{3/2}R^{-2k-3/2},
\qquad
C_N|p|a^{3/2}R^{-2N-3/2}.
\]
The complete recentered shell difference has the \(k=0\) bound.
These physical comparisons are uniform over all enclosing
\(R\ge R_0\) under the stated mesh restriction.

Eight source-coordinate derivatives also pay the Fourier
frequency weights in the existing Wick theorem. Thus each odd
term's Wick part is at most
\[
C_k|p|\frac{a^5}{b_a^2}R^{3-2k},
\]
and the complete remainder has \(R^{3-2N}\) instead. Their
corrected-minus-continuous Wick differences have factor
\(a^7/b_a^2\), with \(R^{1-2k}\) or \(R^{1-2N}\).
All are fixed-\(R\) vanishing under the original condition
\(a^5/b_a^2\to0\). Uniform-all-radius smallness is asserted for
the physical stencil comparison, not silently for its connected
and Wick pieces separately.

## First kernel

Both the cutoff similarity and the extra cutoff-shift annular
term are retained. Each separately has the preceding \(k=0\)
response and stencil bounds. No cancellation or Ward amplitude
is inferred from the affine interior.

SK31 gives an exact finite translation relation for full physical
stress pairings, including the two shifted-source product factors.
SK32 pays its continuous derivative replacement by
\(C|p|a^{3/2}R^{3/2}\) at the SCT profile. SK33 then expresses
the sum of the two common-center first-derivative annular
responses together with the source-translated SCT responses,
with that paid error. It is a compatibility relation, not
identification with the pair-dependent SR25 sum or a proof of
its vanishing.

## Remaining estimate

The \(a^{-1/2}\) factor remains at every fixed radius. A fixed
higher Taylor order improves only the radius power. No
simultaneous \(R(a)\) window is substituted for the natural
mesh-first, radius-second limit.

The next estimate may now target the whole physical
source-dependent even annular response directly; it need not
bound the stronger SR27 absolute source-pair norm. The first
kernel still contains both the similarity and cutoff-shift
terms. General Schwartz tails and genuine higher fused external
blocks are not paid.

## Source and action

Read AGENTS.md, ENTRY.md, input/problem.md and input/README.md
completely; did not open AGENTS2.md.
Read SR, SC, M, DO and the DO nonauthor review completely.
Read SH Sections 1--5 completely and the beginning of Section 6
through SH22. Exact source roles and read limits are recorded
in the main manuscript.

No new external critical theorem is imported. Fourier summability
is proved explicitly; no abstract kernel theorem is assumed.
No numerical experiment or old checker was run.
Only this handoff and its designated main manuscript were
written. Navigation, source ledger, other unit, repository rule,
commit and forum operations remain untouched by this branch.
