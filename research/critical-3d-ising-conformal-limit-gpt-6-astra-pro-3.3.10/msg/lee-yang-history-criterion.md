# LY batch-14 handoff: one positive probe and the exact source history

Unit **Ising 3.3.10**. Author: **root / Lacia**.
Full mathematical manuscript:
[lee-yang-history-criterion.md](../work/lee-yang-history-criterion.md).
The original conformal scaling-limit target remains open.

## Mathematical freezes and review

- Initial v1: Git blob **01a04c341d83dfa1d8ce98e8b84fb78f1316becf**,
  26,716 bytes / 555 LF / 0 CR; SHA256
  3060849afa665ff566d590d31aecfb4a5680037045a7b827c307fb7bc43e2353.
- Reviewed candidate v2: Git blob
  **25483c6fff153f1bc9fcbee25b72687d334b751c**,
  27,710 bytes / 575 LF / 0 CR; SHA256
  91810c725867ce5b6c3b1aeed86ff49288b4080c9e9cfed2caeabdf2177f042b.
- The only v2 mathematical change is a 20-line insertion after the
  first Schwartz cutoff argument: LY15a, the positive compact-source
  localization bound. All v1 bytes outside that insertion are retained.
- Complete nonauthor reviewer: **/root/critical_screen**. Its exact
  review and the author's full readback are recorded in
  [the review](../work/lee-yang-history-criterion-review.md) and
  [batch scope](review-batch14-scope.md). No pending review is counted
  as PASS by this handoff.

Both byte-identical freezes and the complete v2 diff were retained
in scratch during review. The published source ledger stores exact
reconstruction information so these versions remain recoverable.

## What is proved

Under original sampled M0, for a single fixed everywhere positive real
\(g\in\mathcal S\), these are equivalent on the same original mesh set:

1. Its unnormalized fourth deficit \(d_a(g)\) tends to zero.
2. Every fixed real Schwartz mixed moment tends to the Wick expression
   using the exact covariance \(Q_a\) at that mesh.
3. Every finite real source family's entire generating function and
   all fixed source derivatives approach the corresponding Gaussian
   entire function uniformly on compact complex parameter sets.
4. The original whole-field law approaches its same-covariance Gaussian
   comparison in bounded-Lipschitz distance on one fixed separable
   Hilbert field space.
5. Every subsequential limiting field law is Gaussian, allowing a zero
   or other degenerate covariance.

The proof uses Newman's classical scalar Lee--Yang product. Signed
compact probes are handled by offset polarization of nonnegative
sources. Positive pointwise fourth deficits control those sources;
no higher mixed cumulant sign is assumed. Fixed compact cutoffs then
handle all Schwartz tests. Tightness uses a real compact embedding,
with a separately constructed trace-class Gaussian covariance.
Covariance convergence is not required for this comparison.

Consequently every non-Gaussian target field has positive fourth deficit
on every fixed everywhere positive Schwartz probe. In the original
target, M0 follows from its demanded second-moment convergence.
Thus this is a necessary fourth witness in that class, not a new
assumption about the completed target.

For the same SP history law
\(\nu_a\propto b_a^2g(ax)g(ay)G(x,y)\pi_{x\to y}\), all zero queries
retained, M0 and \(q_a=a^3/|b_a|\to0\) imply that
\(q_a^2|K_H|\to0\) in \(\nu_a\)-probability forces the entire Gaussian
conclusion above. No variance lower bound or finite mean query count is
needed in this direction. A non-Gaussian limit instead forces positive
limiting variance loss and positive mass on order \(q_a^{-2}\) queries,
with the explicit constants of LY26.

For \(b_a=ca^{3-\Delta}\), \(\Delta>1/2\), a tight family
\(a|K_H|\) under this one actual probe law would therefore exclude the
entire non-Gaussian target. Large query count is necessary, not sufficient.

Finally,
\[
 0\le d_a(g)-d_a(\chi_Rg)
 \le12\mathfrak M^2W(g)^3W((1-\chi_R)g)
\]
localizes any proved full-support positive unnormalized amplitude to
some sufficiently large fixed compact probe. It does not supply that
amplitude, a preassigned small support, or a variance lower bound.

## Scope and decisions

The result preserves every real mesh in the stated premise; proof
subsequences are used only to establish the whole-family metric claim.
No new covariance limit, exponent, normalization, non-Gaussian amplitude,
stress renormalization, Ward identity or special conformal covariance
is inferred. A scalar Lee--Yang theorem is never applied to a signed
source, and an arbitrary Schwartz test is not assumed bounded by a
fixed Gaussian function. Finite-source derivatives are not a raw
growing-support stress sum.

The root author developed this proof and is not its independent reviewer.
Root's older substantive contribution to SP16--SP17 remains disclosed.
The assigned reviewer first completed its separate peer screen without
seeing this evolving proof; complete mathematical review began only
after the v1 freeze. V2 was delivered as an explicit full delta with
both byte identities retained. No HV or RG result is needed in LY's
proof; combining their implications is a separate integration step.

Primary and owned input read ranges are listed in the manuscript.
N75's full nine printed pages were read, with the product/cumulant and
scalar-versus-mixed statements also checked as page images. NW19 is
only a partial closure cross-check; its stronger general closure proof
is not adopted. No simulation, numerical certificate or old checker
was run for LY.

## Final review and author disposition

The complete nonauthor review is **PASS**, Git blob
**09acccac95c138aa1a1711ad480c4e07e76401fc**, 29,564 bytes /
598 LF / 0 CR; SHA256
8a01b293f05f36254a06cda0e9b259d2f249c01b594efe231afb827114aeea38.
The author read all 598 lines continuously on 2026-10-12 UTC,
including the independent input audit, both scalar/mixed constants,
compact localization, tightness, equivalences, variance denominators
and final conditional limitations. No request remained and no
mathematical body change was needed.

The main's status was updated after that readback. Its complete
Section 0 through EOF is byte-identical to the reviewed v2; the
publication source ledger records the current status-only identity.
One complete nonauthor review is counted. This author readback is
not an additional independent vote.

A first combined status/handoff patch was rejected because its
handoff context did not match the actual lines. The main header
and handoff tail were inspected and both remained unchanged; the
corrected patch was then applied. This was a text-operation failure,
not a mathematical revision or a failed proof check.
