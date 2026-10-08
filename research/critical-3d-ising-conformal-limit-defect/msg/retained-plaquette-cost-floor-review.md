# Review of the retained plaquette cost floor

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](retained-plaquette-cost-floor.md), equations (P1)–(P8), in full. Verdict: **PASS**. No correction is required. This reviewer did not author the plaquette-floor source or contribute its finite-pattern proof before this review.

## Switching and finite pattern

The switching identity in (P2) has the correct source set, event, and factor. With \(A=\{x,y\}\triangle\{u,v\}\), the raw four-spin moment is the normalized mass of currents with sources \(A,\varnothing\). The product \(G_{xy}G_{uv}\) is the part of that same mass on \(\{x\leftrightarrow y\}\). Subtraction therefore leaves exactly the displayed disconnection event. A shared endpoint cancels from the source set while remaining a physical marked vertex in the event, as required.

The two unit edges in \(E(P)\setminus\{e,f\}\) have boundary \(A\). If \(e,f\) are opposite, they form two disjoint one-edge components; if they are adjacent, they form a two-edge path and leave their shared endpoint isolated. In either case the endpoints of \(e\) are disconnected after all other edges incident to the four plaquette vertices are set to zero. The second current is also zero on every incident edge, so exterior currents cannot undo this disconnection.

Both unit-edge couplings stay equal to \(\beta\), and their factorial weights are one, giving the factor \(\beta^2\). The unrestricted exterior pair is sourceless and contributes \(Z_{G\setminus S}^2\). This proves (P3) with no omitted combinatorial factor.

## Normalization and deletion order

The four plaquette vertices have total degree at most \(24\). The four internal plaquette edges are each counted twice in that degree sum and once in the number of incident edges, giving at most \(24-4=20\) incident edges. There are no additional nearest-neighbor diagonals among these four vertices.

Their total coupling is at most \(20\beta\) throughout the single-edge interpolation. Summing the four interior spins gives the factor \(2^4e^{20\beta}\) for the unnormalized spin partition function. The conversion to the normalized current partition functions cancels \(2^4\) exactly. Thus the squared ratio is at least \(e^{-40\beta}\), and integration over an interval of length \(\beta\) yields \(\beta^3e^{-40\beta}\) in (P1).

For an arbitrary deletion set, GKS gives \(G_{G\setminus F}(e)\le G_{G\setminus f}(e)\). The source correctly restores every other deleted coupling before applying the single-edge interpolation. In particular, its two prescribed unit edges have coupling \(\beta\) in that comparison, even if they belong to \(F\). No monotonicity of the energy covariance under arbitrary deletion is assumed.

## Critical record and observer

At each fixed finite \(F\), free boxes eventually contain the relevant plaquettes. Local critical spin convergence and the bounded positive deletion tilt pass the finite two-point inequality to \(G_c-G_{c,F}\). For retained edges, multiplying by \(2a_c\) gives the stated constant
\[
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]
The set in (P5) counts each response edge only once, allows the deleted witness edge outside \(W\), and avoids adding one lower-bound constant for every possible witness. Thus summation gives (P6) without overcounting.

The complete-record set \(F\) is almost surely finite. Applying the fixed-record inequality first and then averaging is valid because \(B_W^\square(F)\le|W|\) and the actual retained loss is bounded by the full finite-window mean. Queried zero residues are correctly treated as deleted edges. No bound on the total query count or infinite residual-current law is needed.

The accepted refunded observer satisfies \(\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)\), so both inequalities in (P8) follow directly. The source does not identify the plaquette boundary count with the query count or assert a source-scale asymptotic lower bound for its expectation.

## Scope

The result is a necessary local cost for a retained edge bordering a queried plaquette, with the original critical source law unchanged in its application. It supplies neither an upper bound for the retained loss nor an asymptotic obstruction to the whole refunded certificate. Those distinctions are correctly stated in the manuscript.

No numerical experiment, author-file edit, navigation edit, peer-file edit, or commit was made. The sole written artifact of this review is this file.

## Canonical consolidation addendum

On 2026-10-08 the same reviewer read the complete actual [canonical note](../work/retained-plaquette-cost-floor.md), equations (1)–(3), against the reviewed source, and checked the source's completed-review footer. Verdict: **PASS**, with no correction required.

Canonical (1) retains the source's unit-current pattern, factor-one switching event, twenty-edge incident bound, and constant \(\beta^3e^{-40\beta}\). The restoration step precedes the single-edge interpolation. Canonical (2) retains the fixed-record critical passage and factor \(2a_c\); its boundary counts each retained response edge once and permits a deleted witness outside \(W\). Canonical (3) averages under the original complete-record law and uses the existing observer upper comparison in the correct direction.

The finite-window bounds justify averaging without a moment of the total queried set. Queried zero residues, arbitrary query order, and the distinction between plaquette boundary and query count are all retained. The canonical scope claims no source-scale upper estimate or obstruction to the whole refunded certificate. The source footer accurately describes the completed actual-file audit. The final clarification defining \(Z(s)\) as the sourceless current normalizer was also read and is consistent.

Only this addendum was written during the canonical review. No source, canonical, navigation, peer file, numerical experiment, or commit was changed.
