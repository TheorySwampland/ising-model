# Source exterior response handoff

**Unit:** Ising 3.3.10, batch 11, 2026-10-09.  
**Author:** /root/source_exterior.  
**Read baseline:** 3f4424e14234e47fa5fc8c49252d5959a7e515cd.

## Frozen proof

[Main manuscript](../work/source-exterior-response.md), EX1--EX28:
Reviewed proof Git blob
**047a5ca36107e37e58247c174918bc12354d7472**,
27590 bytes, 664 lines. The complete nonauthor review passed,
with no mathematical revision.
The earlier freeze 000390fcffecce84571ee46c802e8835dcc37c9b
was supplemented only by the explicit zero-parity clarification
in §3: a zero-parity edge may carry positive even integer current.
The [review](../work/source-exterior-response-review.md) by /root
has Git blob **869f063e0776dd3d2f98564595e0a074a68bf30f**,
12519 bytes, 276 lines. The author read it in full and accepted
its conclusions and explicit limits.
The final main manuscript, after its status-only update, is
Git blob **47926f3cab0b801b346a5d53af03e1f469566a99**,
27957 bytes, 670 lines. Its mathematical body is unchanged from
the reviewed freeze.
No old file, navigation, other unit, shared rule or remote state was
changed by this branch.

## New finite interface

The actual HT source law has exact queried-edge conditional law
\[
 P^B(\eta|_K=k)=t^{|k|}
      Z_{B\triangle\partial k}(E\setminus K)/Z_B(E).
\]
The source-completion algorithm queries NN edges in deterministic
local order, carries an active source along each newly found odd
edge, pairs it on reaching another remaining source, and repeats.
It stops in every finite graph. Every zero query is retained in
\(K_h\); if \(L_h\) counts traversed odd edges,
\[
 \partial k_h=B,\qquad |K_h|\le6L_h,\qquad
 \pi_B(h)=t^{L_h}Z_\varnothing(E\setminus K_h)/Z_B(E).
\]
Conditional on the complete history the remaining parity, or remaining
integer current after the parity-conditioned Poisson lift, is exactly
vacuum on the deleted graph.

For the *fixed edge-polynomial representative* of an observable,
replace each edge variable by
\[
 X_{h,e}=\sigma_u\sigma_v\quad(e\notin K_h),\qquad
 X_{h,e}=t\ \hbox{or}\ t^{-1}\quad(e\in K_h,\ {\rm bit}\ 0\ \hbox{or}\ 1).
\]
Then EX15 gives
\[
 \mu[\sigma_B\mathcal P(\tau)]/G_B
       =E_h\mu_{K_h}[\mathcal P(X_h)]
\]
in the finite box, and in the free limit when complete histories
exhaust the source law. For the actual full traceless tensor,
\[
 Q^h_{ij}=\frac\beta4(X_a-X_d)(X_b-X_c),
\]
with the diagonal replacement in EX17. Thus the observable record
is uniformly bounded locally and differs from the original tensor
only at genuine component neighborhoods touching queried edges.
There is no extra \(a^3\) in the raw sum, no relocated midpoint,
and repeated external labels are reduced before the exploration.

The plaquette table EX5--EX8 separately identifies the exact
exterior source shift \(B\triangle S\). Conditional on entering
one of the two shear-active boundary patterns, their direction
bias is the ratio of the corresponding exterior source partition
functions and is independent of the common positive internal
coupling. The active-sector probability is not independent of it.

## Limit and estimate

For every finite history, its infinite free-state mass is the local
RN expression EX22. Let \(q_{B,N}\) be one minus the total mass
of source-complete histories with at most \(N\) queries.
EX24 gives an explicit remainder \(M_{\mathcal P}q_{B,N}\)
without assuming infinite-volume exploration termination.
For a raw stress \(M_{\mathcal P}\le C_\beta\mathcal A(E)\),
and fixed physical support has \(\mathcal A(E)=O(a^{-3})\).

The finite or countable mixture that actually samples each displayed
free Ising state is now concrete. With original-state fallback on
the unfinished sector, DS30 proves
\[
 W_2^2(\overline\mu_{B,N}\Phi_a,\mu\Phi_a;H^*)
  \le 2\beta\mathfrak M^2\mathcal W(\rho_H)^2
       (a^6/b_a^2)\sum_{|K_h|\le N}\pi_B(h)|K_h|.
\]
This controls the newly defined residual spin field. EX27 proves
why it cannot represent all source-inserted spin tests:
\(\mu(\sigma_B^2)/G_B=1/G_B>1\) for nonempty even \(B\).
Field stability does not discard the \(T_h\) record or pay a raw
stress under this mixture.

## Next estimate

The exact signed local query correction, the stress expectation
under the deleted free law, and the incomplete-history term in
EX28 are distinct. Neither the source-dependent query length,
its hitting probability, nor a signed improvement is proved.
An actual macroscopic source pair may require a long trail;
\(|K_h|\le6L_h\) is a counting bound, not a critical path estimate.
Later field insertions must retain their fixed edge representative
or change the source experiment. Choosing a path after seeing the
history is not covered.

## Source scope

AGENTS, ENTRY, problem and input README were read completely.
CF and DS were read completely; WM's opening and its §2 through
the connected-kernel definition were read for exact tensor conventions.
No other unit was read. The complete finite arguments used by EX
are supplied in the main manuscript.

Classical backbone background: H. Duminil-Copin,
*Geometric representations of lattice spin models*,
Cours Peccot, version 13 May 2015,
https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf .
Read title/version and the complete backbone passage around
Lemma 5.3.5, printed pages 80--81. No surrounding infinite-current
or critical-decay theorem was adopted.
Root's pre-draft warning about a sourced positive graph law versus
a signed spin insertion is credited in the main manuscript.
No numerical checker was run.
