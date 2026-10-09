# Nonauthor review of SCT recentering and odd source-center moments

**Unit:** Ising 3.3.10. **Batch:** 10, 2026-10-09.  
**Reviewer:** /root/fusion_current.  
**Author reviewed:** /root/sct_center.  
**Frozen main:** [sct-center-response.md](sct-center-response.md),
Git blob **1824cf3f0f527957111234efb302911d5e580bed**,
741 lines, 27,153 bytes.

**Disposition: PASS for SR1–SR34 and all intervening scope claims.**
The complete manuscript was read, and its new identities and radius
estimates were reconstructed independently below. No mathematical
revision is required. In particular SR29 remains an explicitly
unproved sufficient estimate, and no signed SCT vanishing or common
nonzero Ward coefficient follows from the new coefficient gains.

This review was assigned by root after the two branches developed
their main formulas. The author had reported the route and its intended
interfaces, and the reviewer received the frozen draft and author
handoff. The review is nonauthor reconstruction, not blind review.
The reviewer did not edit the main manuscript.

## 1. Full reading and checked dependencies

The reviewer read the complete SR manuscript in three contiguous
blocks covering lines 1–741, after checking its Git blob. These
additional owned inputs were read at their stated mathematical scopes:

| Source | Reading and use |
|---|---|
| AGENTS.md, ENTRY.md, input/problem.md, input/README.md | All read fully before research. The actual critical free state and complete target are retained. AGENTS2.md was not opened. |
| ward-matching-response.md | Full WM1–WM31, already read during the CF branch. Actual tensor, repeated-label connected kernel and the already-paid Wick piece. |
| moment-transfer.md | Full manuscript, already read during CF. Exact original-mesh moment hypothesis and sufficiently small mesh qualification for an arbitrary bump. |
| conformal-shell-phase.md | Complete §§1–2, SH1–SH13. Corrected profile, actual centers, support, all derivative estimates and the common-profile original-state comparison. The start of §3 was visible but its six-cap argument is not adopted anew. |
| diagonal-shear-variance.md | Complete §§4–5, D8–D12. The arbitrary finite signed tracefree-array theorem used in SR17. |
| review-diagonal-shear-variance.md | Full prior review, including its actual Ising reflection and line-estimate source scope. Its primary-source chain is preserved, not newly reproved here. |
| shell-cancellation-response.md | Complete §§4–5, SC18–SC29 and all explanatory prose. Fixed-degree partition and the fixed-radius removal of the different-block part. No optional all-mesh pointwise estimate is used in the new SR proof. |

No new external spectral theorem, infinite-volume current theorem,
continuum CFT result or four-dimensional scaling result is adopted.
No numerical calculation or previous checker was needed or rerun.

## 2. Actual component grids and the midpoint symmetry

SR2–SR4 keep the original observables. The notation gives physical
arguments to the tensor but keeps its lattice endpoint pairs:
the diagonal difference is at a vertex and a shear is at
$a(x+(e_i+e_j)/2)$. Subtracting the diagonal mean at each vertex
produces $\widetilde Q$ and leaves every contraction with a
pointwise tracefree profile unchanged. The factor two for
off-diagonal components and the absence of a raw $a^3$ are correct.

For fixed external displacement $r$, the map $x\mapsto r-x$ is an
integer NN automorphism and exchanges the two external spins.
On a diagonal pair the unordered endpoints map to those at the
reflected vertex. On a plaquette it sends the anchor $x$ to
$r-x-e_i-e_j$, hence its physical midpoint $u$ to $ar-u$,
with the same shear sign. The component grid is preserved because
$r-x-2s_{ij}$ is integral. This remains true for every parity class
of $r$; no single retained checkerboard class is assumed.

The cumulant partition formula commutes with this same permutation
of spin variables, including repeated labels. Thus both the full
response and the connected angular response are even about
$m_r=ar/2$, and their difference is too. Reindexing the finite
coefficient sum gives SR8 separately for $X=M,C,W$.

After translating the external pair $(y,y+r)$ by the integer $-y$,
the coefficient is
$F_R(u+ay-c)=F_R(w+d)$ with $w=u-m_r$ and
$d=a(y+r/2)-c$. Its even part is

\[
 \frac{F_R(w+d)+F_R(-w+d)}2
   =\frac{F_R(w+d)-F_R(w-d)}2 .
\]

The sign in SR10–SR11 is therefore correct. The common center $c$
can be arbitrary because it enters only a deterministic profile;
the inversion itself is about the legal pair midpoint. The proof
does not turn a pair-dependent center into a common physical
inversion center.

## 3. Corrected SCT parity, support, and the exact odd expansion

The cutoff SCT vector field $v_R$ is even under $w\mapsto-w$.
Its componentwise second-derivative correction is also even, so
the centered half-step differences give an odd strain. Both the
continuous and corrected strains are exactly tracefree.
In the interior the correction is the constant $-a^2p/12$;
it disappears under the difference, leaving zero traceless strain.
Thus the support and derivative bounds quoted from SH10 apply to
the full actual stencil, not a scalar approximation to its trace.

For a direct check of SR13–SR14, apply Taylor's integral formula
to the one-variable function $q(t)=F_R(w+td)$ at $t=+1$ and $t=-1$,
through degree $2N$. Subtract and divide by two. The even
polynomial terms cancel, leaving the orders
$1,3,\ldots,2N-1$. The remainders combine into

\[
 \frac1{2(2N)!}\int_0^1(1-t)^{2N}
 \left[(d\cdot\nabla)^{2N+1}F_R(w+td)
      +(d\cdot\nabla)^{2N+1}F_R(w-td)\right]dt .
\]

This is exactly SR14. For a constant directional derivative its
coefficient is $1/(2N+1)!$; in particular the first omitted term
is cubic with coefficient $1/6$. There is no omitted quadratic
center term. Since an odd-order derivative of an odd profile is
even, each retained term and the exact remainder are even profiles.
Tracefreeness is preserved by every operation.

Using $\|\partial^\gamma F_R\|_\infty\le
C_\gamma|p|R^{1-|\gamma|}$ gives independently

\[
 \|\partial^\gamma\mathcal P_dF_R\|_\infty
       \le C_\gamma|p||d|R^{-|\gamma|},\qquad
 \|\partial^\gamma\mathcal R_{N,d}F_R\|_\infty
       \le C_{\gamma,N}|p||d|^{2N+1}R^{-2N-|\gamma|}.
\]

Every translated shell lies between
$R-|d|-a/2$ and $2R+|d|+a/2$. With
$|d|\le r_0\le R/4$ and $a\le R/100$, this is inside
$[R/2,3R]$. Its actual component-grid count is uniformly
$O(a^{-3}R^3)$, also on the midpoint cosets. This proves SR16
with powers $R^3$ and $R^{3-2N}$. It is a coefficient count only;
it does not repair the raw critical fusion normalization.

## 4. Reconstructed original-state norm estimates

D11 genuinely allows every finite signed array whose diagonal
trace vanishes at each vertex. It gives the ordinary original-state
$L^2$ norm used in SR17, with constants independent of support
size and translated component grids. It is not an OS norm or
an arbitrary scalar-trace estimate.

For $\delta F_R=F_R^a-F_R^0$, SH10 supplies
$\|\partial^\gamma\delta F_R\|_\infty
\le C_\gamma|p|a^2R^{-1-|\gamma|}$.
Applying one odd center difference costs a further $|d|/R$.
The resulting coefficient bound and the square root of the site
count give

\[
 |p||d|a^2R^{-2}\,
       a^{-3/2}R^{3/2}
   =|p||d|\sqrt a\,R^{-1/2}.
\]

For the order-$2N+1$ remainder the same multiplication is

\[
 |p||d|^{2N+1}a^2R^{-2N-2}\,
       a^{-3/2}R^{3/2}
   =|p||d|^{2N+1}\sqrt a\,R^{-2N-1/2}.
\]

This proves SR18–SR19 with their exact exponents. A real
translation of the deterministic coefficient does not alter
trace zero, support count or the arbitrary-array hypothesis.
No physical spin or plaquette was shifted to a nonlattice point.
The crude uncorrected norm SR20 follows in the same way from
$|p||d|$ times the square root of the count.

Pairing these bounds with a uniformly bounded original-spin record
is justified by the ordinary Cauchy–Schwarz inequality and requires
no M0. It does not produce separate bounds for $B^C$.
The manuscript correctly warns that absolute summation over
external pairs costs $b_a^2a^{-6}=c^2a^{-2\Delta}$ and does not
yield a vanishing field-level estimate from SR18.
For the common profile, SH12 and M0-controlled fourth moments
instead give the already established fixed-$R$ replacement. The
two arguments have not been conflated.

## 5. Source-center factorization and repeated external sites

At a fixed compact source pair all source sums are finite at each
mesh. The coefficient of $(d\cdot\nabla)^j/j!$ is
$d^\alpha/\alpha!$ for $|\alpha|=j$. The dependence on the
absolute external location $y$ is entirely in
$d=a(y+r/2)-c$ and the explicit source weights. The centered
kernel $\mathscr L_{a,r}^X$ depends on $r$ and its actual
midpoint coset but not on $y$. This proves SR21–SR24 exactly.

The original pairs are ordered. No exchange factor of two should
be inserted into the multi-index expansion. This independently
checks the normalization in SR23. Repeated external sites
correspond to $r=0$ and use the same ordinary cumulants; they
are not removed.

Exchanging the external labels, then translating by the integer
$r$, turns the relative coordinate for $-r$ back into that for
$r$. Hence $H_\alpha(-r)=H_\alpha(r)$ as asserted.
When reflection about a legal half-lattice center $c$ swaps the
two sampled sources, the map
$y\mapsto 2c/a-y-r$ is an integer map at fixed $r$.
It changes $d$ to $-d$ while preserving the product of source
weights. Every odd center moment therefore vanishes, consistently
with the full parity cancellation.

For Schwartz sources at fixed mesh, the coefficients have at most
fixed polynomial growth in the center displacement and the source
sums are absolutely convergent. The compact source assumption is
correctly reinstated for the uniform annular radius bounds:
the midpoint of two points in $B(c,r_0)$ lies in that same ball.
No uniform Schwartz tail statement is inferred from fixed-mesh
absolute convergence.

## 6. The sufficient norm condition and natural limit order

SR26 is a finite supremum at every mesh because the coefficient
support contains finitely many actual component centers and
the kernel is bounded there. It preserves the signed tensor
contraction within each response and imposes evenness on the
profile. Its external-pair weighted version SR27 can lose
cancellation between source pairs, as the author explicitly states.
It is not asserted necessary.

All of the profiles in the remainders meet the evenness, trace and
annular support conditions. SR15 provides every derivative up to
the fixed chosen $\ell$, so normalizing by
$C_{\ell,N}|p|r_0^{2N+1}R^{-2N}$ puts a nonzero remainder
inside the unit ball of SR26. The zero remainder causes no problem.
This verifies SR28 for either full, connected or Wick kernels.

Under precisely the additional SR29 hypothesis, the inner limsup
of the remainder is bounded by a constant times
$R^{\kappa-2N}$. It tends to zero when $2N>\kappa$.
The triangle inequality applied to the exact finite-mesh SR23
then proves equivalence of the original two-leg fused shell
condition and its finite odd-center sum. Neither an individual
$r$-term limit nor an inner limit in place of a limsup was used.
For $\kappa<2$ this is the first-center formula SR31.

The different-block estimate SC20–SC27, or its two-leg WM
specialization, transfers the statement to the full physical
two-field response at each fixed $R$ when M0 and
$a^5/b_a^2\to0$ hold. Only after that fixed-radius comparison is
the outer radius sent to infinity. A simultaneous radius-mesh
limit has not been substituted.

The proposed even-shell norm estimate SR29 remains unproved.
The ordinary variance and the improved $1/R$ coefficient power
do not establish it; their fixed-$R$ negative mesh powers are
accurately disclosed. Nor does SR29 for compact sources pay
Schwartz source tails or higher connected external blocks.

## 7. The indispensable cutoff-shift term

Differentiating the SCT generator directly gives

\[
 (d\cdot\nabla)K_p(w)
 =2(p\cdot d)w+2(p\cdot w)d-2(d\cdot w)p.
\]

The first term is a dilation and the remaining matrix is
$2(dp^{\mathsf T}-pd^{\mathsf T})$, which is skew. Both the
continuous conformal strain and the corrected affine stencil
annihilate this uncut similarity field.

The derivative of $\chi_R K_p$ nevertheless has the second
product-rule term $((d\cdot\nabla)\chi_R)K_p$.
Both strain operators are constant-coefficient, translation
invariant operators on the smooth profile and commute with
ordinary physical derivatives. This proves the exact SR33,
including its annular term. Each contribution has coefficient
size $O(|p||d|)$ on the enlarged shell.

For $p=d=e_1$ and $w=re_2$,
$\partial_1\chi_R=\chi'(r/R)w_1/(R|w|)$ vanishes,
whereas $\partial_1(\partial_1\chi_R)=\chi'(r/R)/(Rr)$.
Since $K_{e_1}(re_2)=-r^2e_1$, this gives
$\partial_1W_1=-r\chi'(r/R)/R$ and the other diagonal
derivatives zero. Subtracting one third of the divergence
gives exactly SR34:

\[
 \mathcal C(W)_{11}(re_2)
       =-\frac{2r}{3R}\chi'(r/R).
\]

At a fixed point with $\chi'$ nonzero, the correction is
$O(a^2/R^2)$ and the nearest actual vertex changes the coefficient
by $O(a/R)$. Thus a genuinely nonzero sampled coefficient remains
for sufficiently small $a/R$. This is a coefficient witness,
not evidence for a nonzero or vanishing Ising response.
The interior similarity cannot justify omitting this piece.

## 8. Review conclusion and research scope

The proven additions are the exact pair-midpoint recentering,
the odd center expansion and sharper radius powers, the
unconditional original-state individual-profile stencil bounds,
and exact factoring through explicit source-center moments.
The annular witness prevents an unjustified deletion of part
of the first derivative.

The explicit sufficient norm SR29 and signed response SR31
remain real critical estimates to be established. The inversion
argument is particular to two external spins and can be applied
to the $|K|=2$ terms in the fixed-degree partition with their
true remaining moments. Generic $|K|\ge4$ fused blocks are
not invariant about a pair midpoint and have not been reduced.

No conclusion concerning a common nonzero $Z_T$, the target pure
power, a full real-mesh limit, normalized two-point kernel,
fixed-Schwartz non-Gaussianity, all OS axioms or all admissible
Möbius transformations is being approved. No mathematical
change to SR1–SR34 is requested.
