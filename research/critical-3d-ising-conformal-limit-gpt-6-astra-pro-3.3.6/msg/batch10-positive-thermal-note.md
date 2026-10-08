# Batch 10 positive thermal response handoff

Developer: energy contributor, with the coordinator's source-first single-leg organization. Main file: [batch10-positive-thermal-response.md](../work/batch10-positive-thermal-response.md). Endpoint's [complete nonparticipant review](batch10-positive-thermal-review.md) passed PT1–PT26 without mathematical revisions; do not modify frozen B9 files.

The new unconditional finite-model estimate is
\[
\|R_+\|_{\rm HS}
\le[24+\sqrt{48\operatorname{Tr}M^2+96}]\sqrt A.
\]
Together with B9 TD20 it gives the same bracket with 72 in place of 24 for \(\|L\|_{\rm HS}\). This is a useful bound when the observation trace is uniformly bounded; it does not close the unrestricted \(O(A)\) target.

The exact new organization is \(R\le\mathcal U=D+Q-T\), with D the six symmetrized products of M and the source deficit matrix \(B_{cd}=u_cu_dG_{cd}[-U_4(X,X,c,d)/C]\). Here \(\|B\|_{\rm HS}\le2\sqrt A\), \(0\le Q\le S\), and T is nonnegative. The exact norm identity PT17 avoids a loose six-term triangle bound. All formal repeated positions remain included.

The main obstruction is specific and analytic. One active dimer and N spectator dimers have fixed A but \(\|\mathcal U_+\|_{\rm HS}^2/A\ge c(t)N\), already on four-distinct tuples. The upper's negative term T vanishes there. Adding arbitrarily weak positive joining edges gives a connected induced cubic path and preserves this divergence after re-normalizing u. The actual \(R_+\) is zero for every such path, by its exact fourth-cumulant product formula. Therefore this is a strict failure of the intermediate upper, not an actual-response counterexample. Exact independent-component reduction of the actual tensor remains valid.

PT26 separately rejects promoting sixth-Ursell entrywise signs to positive-semidefinite pair flattening. It uses a two-spin source \(X=B_0\) and a signed test variable, gives a negative quadratic form −2 at \(t=1/2\), and has zero actual thermal response. No scan or numerical certificate is needed.

Completed review scope: PT8–10 formal-label cancellation and nonnegative smearing; PT13 source normalization; PT15–18 six-term symmetrization, all cross inner products and trace constants; PT21–24 exact dimer values; PT25 connected path response and the fixed-N continuity argument; PT26 sign/PSD scope; actual critical finite-window and fixed-\(\ell^1\) passage. Root's involvement in the single-leg organization is development and does not count as nonparticipant review. The reviewed mathematical freeze was `753e126a2f5523a1d7c83637ab331149c932a28a268fbf4cb0f132c268617757`; only review metadata changed afterward.

Next physical gap: retain or recover current connectedness sufficient to cancel source-deficit times spectator-pair terms before the Hilbert–Schmidt sum, or control the original negative normalized current score in PT4 directly. M4 and the uniform positive-time source-Hessian estimate remain unproved.
