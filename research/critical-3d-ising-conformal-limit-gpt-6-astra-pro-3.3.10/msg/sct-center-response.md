# SCT midpoint and center response handoff

Ising 3.3.10, batch 10, 2026-10-09 UTC.  
Author: /root/sct_center.  
Main proof: [sct-center-response.md](../work/sct-center-response.md),
SR1-SR34, passed
[complete nonauthor review](../work/review-sct-center-response.md).  
Read baseline: a5e4a5118f81f0ed28e674a1a84bed1549aa22c9.

The author read all 313 lines of the review, Git blob
1fee7b1f3307c1a1c017cd27173e18c1173bb200. No mathematical
correction was requested or made. Only status and review
provenance changed after the reviewed main draft
1824cf3f0f527957111234efb302911d5e580bed.

## What is proved

The same original raw Q0, diagonal vertex trace and actual
plaquette-center grids are retained. For two external lattice
spins y and y+r, put m = a(y+r/2), d = m-c. Their full response,
connected angular response, and Wick response are separately
even about their actual midpoint. Hence the response with a
common-center SCT profile F_R(. - c) is exactly the response
centered at m with coefficient

\[
\mathcal P_dF_R(w)
 =\frac{F_R(w+d)-F_R(w-d)}2.
\]

This is valid for an arbitrary real common c. The only inversion
used has 2m/a an integer vector. No retained-checkerboard symmetry
or shifted Gibbs law enters.

The exact odd expansion is

\[
\mathcal P_dF_R
 =d\cdot\nabla F_R+
   \frac{(d\cdot\nabla)^3}{3!}F_R+\cdots+
   \mathcal R_{N,d}F_R.
\]

The remainder after odd orders through 2N-1 has coefficient size
C |p| |d|^(2N+1) R^-2N, with the corresponding complete rescaled
derivative bounds. For bounded d and R >= 4|d|:

| Profile | Actual raw coefficient sum |
|---|---|
| Original SCT F_R | O(|p| a^-3 R^4) |
| Recentered even part P_d F_R | O(|p| |d| a^-3 R^3) |
| Remainder after the linear term | O(|p| |d|^3 a^-3 R) |
| Remainder after odd orders through 2N-1 | O(|p| |d|^(2N+1) a^-3 R^(3-2N)) |

These are radius gains and do not cure a negative mesh power in
an unproved fusion amplitude.

## New unconditional physical estimate

The actual original-state arbitrary-array variance D11, combined
with the derivative version of SH10, gives

\[
\|T_a^0((\mathcal P_dF_R^a-\mathcal P_dF_R^0)(.-m))\|_2
\le C|p||d|\sqrt a\,R^{-1/2},
\]

and for the remainder after order 2N-1,

\[
\|T_a^0((\mathcal R_{N,d}F_R^a-
                \mathcal R_{N,d}F_R^0)(.-m))\|_2
\le C_N|p||d|^{2N+1}\sqrt a\,R^{-2N-1/2}.
\]

Both are uniform in the real profile center m and permit any
bounded original-spin record. They need no M0. They estimate
physical random variables, not the connected part separately.
Absolute summation over normalized external source pairs
introduces |b_a|^2 a^-6 and can destroy the mesh smallness; the
known common-profile SH12 comparison with the M0 fourth moment
is still the paid full-field interface.

## Exact source factorization and the remaining center kernel

By an integer translation, the response of partial^alpha F_R
centered at its pair midpoint depends only on r, including the
midpoint's parity coset. Let that kernel be H_alpha,a,R^C(r).
The center dependence is exactly factored into explicit source
moments

\[
M_{\alpha,a}^{f,g,c}(r)
=b_a^2\sum_y[a(y+r/2)-c]^\alpha f(ay)g(a(y+r)).
\]

For compact sources in B(c,r0), the connected shell equals

\[
\sum_{\substack{|\alpha|\le2N-1\\|\alpha|\ {\rm odd}}}
\frac1{\alpha!}\sum_r
M_{\alpha,a}^{f,g,c}(r)H_{\alpha,a,R}^{\rm C}(r)
E_{N,a,R,c}^{\rm C}.
\]

No source pair is dropped or replaced by an averaged center.

SR26-SR29 define an actual, source-weighted response norm V_a,R^C
for all unit-amplitude smooth **even** tracefree shell profiles.
It retains signed tensor cancellation inside each response.
If, as a still-open estimate,
limsup_(a->0) V_a,R^C <= C R^kappa, then

\[
\limsup_{a\to0}|E_{N,a,R,c}^{\rm C}|
\le C |p|r_0^{2N+1}R^{\kappa-2N}.
\]

For kappa < 2, the natural signed two-leg SCT condition is
therefore equivalent to the explicit first center kernel

\[
\lim_{R\to\infty}\limsup_{a\to0}
\left|\sum_{j,r}
M_{e_j,a}^{f,g,c}(r)H_{e_j,a,R}^{\rm C}(r)\right|=0.
\]

For any finite kappa, finitely more odd derivatives suffice once
2N > kappa. This is a conditional reduction; neither the
polynomial even-profile bound nor the last signed sum is proved.
M0 plus a^5/b_a^2 -> 0 only supplies the already established
fixed-R equivalence between full two-field and fused responses.

## Why interior P/D/M geometry does not close it

The exact first derivative of the SCT generator is

\[
L_{p,d}(w)=2(p\cdot d)w+
          2(p\cdot w)d-2(d\cdot w)p,
\]

a dilation plus rotation. However

\[
(d\cdot\nabla)F_R^\epsilon
=\mathcal E^\epsilon(\chi_R L_{p,d})
 +\mathcal E^\epsilon(((d\cdot\nabla)\chi_R)K_p).
\]

The second, annular term is necessary. With p=d=e1 and w=r e2,
its continuous 11 coefficient is
-2r chi'(r/R)/(3R), nonzero for a nontrivial cutoff. The
corrected actual sampled coefficient remains nonzero at small
a/R. This is a coefficient witness, not a nonzero expectation.
Only a separately established actual Ward response could make
its source-free annular insertion vanish.

## Scope and source record

SR applies to the |K|=2 pieces of SC19 after summing their two
source legs. It does not evenize the generic |K|>=4 fused
configuration; the six-variable connected block at four external
legs remains. Finite-mesh algebra permits Schwartz sources, but
the uniform radius criterion stated here is for compact sources.
The original Schwartz tails require another response estimate.

The four required entrance files were read completely, without
AGENTS2.md. SC and WM were read completely; SH Sections 1-2
through SH13, D Sections 4-5 through D12, the entire D review,
and the entire current open-estimate Section 15 were read.
Frozen dependencies as read:

| File | Git blob SHA |
|---|---|
| shell-cancellation-response.md | a069c5a9e940ab4a24b382bb850e1bbc2c8033e0 |
| ward-matching-response.md | e1ae97ef5265ca174a2da040232b3f767c233050 |
| conformal-shell-phase.md | 20379617709852cc0a8af2f8f6e15594525df895 |
| diagonal-shear-variance.md | 251805bf719fb5d9de50b1a25a3329df548dafd7 |
| review-diagonal-shear-variance.md | 89b3c9d45e2462666e45810527a94d16bce9aaaa |

No new primary-source result is imported, and no numerical
experiment or old checker was run. Root suggested auditing the
affine first derivative after this branch had sent the symmetric
center-difference route; this coordination is recorded in the
main manuscript. No navigation, peer unit, or concurrent proof
was modified, and no publication was attempted by this branch.
