# ZS79: complete nonauthor review of zero-rate current subdivision

**Unit:** Ising 3.3.5. **Reviewer:** `/root/resume_cdf_reception`.
**Date:** 2026-10-13 UTC. **Verdict: PASS** the frozen candidate's complete
§§1–6, all displayed identities and all unnumbered finite conclusions.
Required mathematical, source and scope changes: **0**.
This supplies **one new complete nonauthor ZS vote**. Author votes and old
transferred votes are zero. Original critical3D target: **OPEN**.

## 1. Qualification and actual input coverage

The ZS authors are `/root/batch59_adoption_resume` and `/root`. I contributed
nothing to ZS formation and kept its working and forming drafts unread until
the frozen canonical package was assigned. This is a nonblind review.
I am a substantive coauthor of the adopted BSR76 premise and several related
finite results, including CPD69 and DTH78, and a prior reviewer of PVU/MM and
other manuscripts. These roles are disclosed; this review does not count an
independent re-proof or a new ticket for my own BSR premise or for old FC/TG.

I actually read the complete frozen main164 in `286aad`, and complete
source22, freeze19 and formation gate77 in `cfa74f`, without truncation.
The main SHA256 is
`c51ad774caa263b87c07bb80aeb5608ad31eb8247bc3cbc5296fbc4b3fb48160`.
I read the complete working-to-candidate diff63 in `b5cce9`; the older working
file is checked as a literal byte predecessor, not claimed newly FULL read.
All proof conclusions below concern the final canonical bytes.

Necessary old inputs actually read this round:

- BSR1–125 (`b04642`): original process, deleted observed matrices, once-Gram
  and covariance identity. BSR acceptance58 FULL (`a08518`).
- FC1–72 and506–574 (`eeea17`): complete current definition and polarized
  identity, accepted block closure, full source, fixed-B/Gram and actual-output
  consequences. This is not a new FULL604 FC reading.
- FC acceptance64 FULL (`6423ec`) and freeze87 FULL (`a08518`): actual old
  review reception, exact scope and literal main/review identities.
- FC review36–45 and277–320 (`28ecfc`): necessary covariance/current,
  full-source gluing, fixed-Gram and common-output reasoning. The other
  parts of that already accepted 442-line review are not newly FULL read.

## 2. Spin reduction and full-source transfer

For one path, summing its internal zero-field spins gives an endpoint factor
proportional to \(1+P\sigma_u\sigma_v\), where \(P=\prod_e\tanh J_e\).
Since each finite \(J_e\ge0\) gives \(0\le p_e<1\), \(P<1\), and the effective
coupling \(J'=\operatorname{arctanh}P\) is finite and nonnegative. The constant
is independent of both endpoint fields; disjoint internal path sets permit
simultaneous elimination. Normalization by the zero-field partition cancels
all these constants. This proves the asserted full and normalized marginals,
including length-one paths, zero edges, disconnected graphs and isolated cores.

Split the path at \(x\). Its conditional one-spin law is proportional to
\((1+A_x\sigma_u\sigma_x)(1+B_x\sigma_x\sigma_v)\).
Taking its mean gives the first displayed fraction. Multiplying numerator
and denominator by \(1-A_xB_x\sigma_u\sigma_v\) gives exactly the stated
\(\alpha_x,\beta_x\); the denominator \(1-A_x^2B_x^2>0\), and both numerators
are nonnegative. Conditioning on the whole core leaves this same path law.
Arbitrary real core fields therefore do not change either coefficient.

Linearity gives \(E_h[X\mid\sigma_{V_0}]=X'\) with all original source weights
included. In particular \(w'_v=w_v+\sum_xw_x\times\text{its endpoint coefficient}
\ge w_v\). A source isolated from both endpoints contributes zero to this
conditional mean, correctly, rather than creating an extra observed source.
For a core \(k\), measurability of \(\sigma_k\) gives equality of the two
covariances at every core field. At zero this yields \(F'_k=F_k\), hence
\(q'_kF'_k=q_kF_k\le w_k\le w'_k\) whenever the original adaptation is assumed.

## 3. Deleted complements depend only on the projected component

A positive-weight complete union-current component containing a core root is
connected through occupied edges, and every inserted vertex has only its two
path neighbours. If neither path endpoint lies in the component, an inserted
point cannot belong to it: a route from the root would have to cross an endpoint.
The whole path then survives and produces exactly its original effective edge.

If at least one endpoint is deleted, each surviving segment has at most one
surviving core endpoint. Summing a zero-field segment attached to one endpoint
is independent of that endpoint's sign by simultaneous spin flip. Isolated
segments contribute constants as well. There is no remaining two-endpoint
interaction except on paths whose two core endpoints survive. Consequently
the reduced complement is exactly the induced core complement \(V_0\setminus D\).
This applies even when both deleted endpoints were connected through another
route and only part of this particular path belongs to the component.

Thus both normalized deleted partitions and \(R_C\) agree with their reduced
versions, not merely the original undeleted spin marginal. Two-point deleted
correlations on core coordinates agree, with zero extension when an endpoint
is deleted. Multiplication by \(\sqrt{q_iq_j}\) proves the complete fixed-B
identity; inserted rows vanish exactly. Projection of an occupied connecting
path also proves \(D\) is connected in the effective core's positive support.
No step replaces the double current by its parity configuration or removes
positive even occupancies, and coincident source endpoints do not affect it.

## 4. Identification of the complete original current pushforward

For \(F_k>0\), use the inherited all-real-field covariance identity, first
with the original source and then with its proved conditional mean \(X'\).
Combined with the preceding \(R\)-identity and \(F'_k=F_k\), this gives the
manuscript's equality of finite mixtures with coefficients \(\nu_k(D)\) and
\(Q'_k(D)\). It is an identity for all real static core fields, including at
vertices of physical observation rate zero. This is a proof parameter, not
a new physical experiment. FC3/FC50 explicitly supply this static identity
also for a core root with \(q_k=0\), where BSR's observed \(f_k\) would vanish.

After the common denominator is removed, put \(S=V_0\setminus D\).
The normalized \(\zeta'_S(h)^2\) is a Laurent polynomial in \(x_v=e^{h_v}\),
with exponents in \(\{-2,0,2\}\) on \(S\) and zero off \(S\).
The all-plus/all-plus spin pair gives a strictly positive coefficient of
\(\prod_{v\in S}x_v^2\), even if some couplings vanish. Any other summand
containing that monomial must have index set containing \(S\). For an
inclusion-maximal nonzero coefficient in a hypothetical relation there is
no strictly larger such term. The coefficient therefore cannot cancel.
Vanishing on the positive orthant is a Laurent-polynomial identity, so this
contradiction proves independence, including the empty-set constant case.
It follows that \(\nu_k=Q'_k\) atom by atom as vertex-component laws.

This argument identifies exactly the original full source mixture, including
source points on inserted paths. It does not identify individual edge-current
configurations. If \(F_k=0\), the old nonnegative raw covariance coefficients
are all zero, and no normalized root law is needed.

## 5. Fixed marks, once-Gram and the entire actual process

Every core label has \(f=f'\), identical fixed-B entries and identical
component likelihood functions. The just-proved pushforward therefore gives
\(\Xi_\ell=\Xi'_\ell\) at every static core field. Labels with an inserted
root or matrix index have the appropriate zero rate factor; repeated physical
labels remain in the ordered sums. Thus \(P=P'\), \(T_0=T'_0\) and
\(g(C,\widehat C)=g'(D,\widehat D)\). Summing the two original \(Q_k\) factors
over each projection fibre proves the displayed once-Gram pushforward with
its one original \(g\), without dividing by any individual Gram entry.
An active \(f_k>0\) gives \(P_{kkk}=2f_kq_k>0\), so \(T_0>0\); in the absence
of active roots one retains the raw zero tensor and forms no normalized Gram.

Under zero inserted rates, the core spin marginal and all core independent
Brownian motions give exactly the reduced whole path law, not only its
one-time marginals. Inserted outputs are independent pure Brownian paths.
After the physical substitution \(h_i=\sqrt{q_i}z_i\), differentiating the
already proved normalized partition identities gives identical scores and
covariance differences, while every inserted derivative is zero.
The component mass is exactly the core mass because all inserted rates vanish.

Hence every pair's \(K_t\) and the two matrices evaluated at the same earlier
\(O_v\) are functions of the reduced core path and projected components alone.
Original once-Gram pushforward and this whole-path law prove both displayed
expectation identities for every finite \(0\le v\le t\), retaining future
\(K_t\), the \(v=0\), \(v=t\), \(t=0\) cases, and all original pure-noise rows.
Neither independent pair outputs nor a changed posterior is introduced.
These are exact equalities of fees; they do not pay the moving HS fee.

## 6. Restricted graph-class consequences and boundaries

Adopt the already accepted FC50–52 block theorem, including TG's one-vertex
closure, within its actual edge/triangle/chordless-C4 scope. Applying its
fixed-entry inequality to the reduced model and transporting it gives the
claimed comparison on any stipulated zero-rate subdivision of that core.

For a simple cycle of length at least five with \(m\le4\) positive rates,
retain \(\max(3,m)\) vertices containing them all. At least three retained
vertices ensure a simple triangle or chordless four-cycle core rather than
a two-vertex multigraph. Extra retained rates may be zero; effective zero
edges and arbitrary full nonnegative internal sources are allowed.

Spin flip gives \(\nabla R_C^2(0)=0\) and
\(\nabla_z^2R_C^2(0)=-2B_C^0\). Therefore the exact maximum gives
\(\nabla_z^2\Xi_\ell(0)=-4f_kE_Q[B_C^0(i,j)B_C^0]\preceq0\).
For \(f_k>0\), division proves precisely the stated averaged matrix PSD,
not PSD of each deletion matrix. The original entrywise nonnegative fixed
comparison also pays the square of the completed component mean, hence the
pointwise once-Gram bound; integration under the actual output gives
\(\overline U(t)\le1\) for every finite \(t\) on this restricted class.

Static current identification is independent of rates; the B/process
transport relies essentially on zero inserted rates. No conclusion for
five positive-rate cycle vertices, strictly positive Gaussian spatial rates,
uniform continuation away from zero rates, arbitrary core moving-HS payment,
or the original critical3D conformal limit follows. These boundaries are
correctly retained throughout the candidate, including its final section.

## 7. Administrative source and finalization

My own administrative replay verifies all9 direct objects, all3 original
JSON binding nodes, source10/freezer2/formation3 descriptors, and the9/11/12
protection manifests. BSR's actual decision matches its original gate.
FC's main/freeze/review identities match its literal actual acceptance table;
the four published FC blobs also match the stored immutable77 tree and receipt.
The complete working-to-candidate text diff reconstructs exactly.
The source's generic FC path-note is reused on two BSR routes, but those
actual BSR paths coincide and every bound field matches; the nonoperative
note does not create a missing premise or a required source correction.

The15 protected review inputs include the9 direct inputs, frozen three,
formation gate and the two actually checked immutable-publication carriers.
Their identities and actual read depths are in the evidence; no recursive
ancestor review or fresh remote fetch is claimed. Hashes are provenance,
not mathematical evidence. Only hand proof and my own uv administrative
bytes/JSON/text/path checks were used. No mathematical program, received
checker, AGENTS2 read, frozen edit, other-unit edit or remote write occurred.

The review and evidence must be actually read after their final saves and
rechecked against the input bytes before a separate external handoff records
completion. This PASS does not pre-sign an author's later reception or any
publication. The original full non-Gaussian conformal limit remains OPEN.
