# Exploration: completed-cluster probes in the actual FK prefix law

Unit **Ising 3.3.8**. Continuing exploration after batch 34.
Writer and mathematical contributor: **/root/b18_report**.
Status: **direct exploratory calculations, not independently reviewed**.
This is an exploration record, not a new formal mathematical batch,
not an independent review vote, and not a proof of macroscopic response.
The original non-Gaussian conformal scaling-limit problem is **OPEN**.

## 1. Why this route is being stopped at an explicit interface

The motivating question was whether observing a genuine complete retained
FK cluster could avoid the probability cost of an artificially forced cut.
It does remove that artificial factor: the observed boundary is paid in
its actual upper-law probability. The calculation below also gives a
conditional estimate charging the information available when a root is
selected, independently of how long its subsequent cluster exploration
takes.

Neither fact supplies a positive original average. In particular, a
single root selected before any fresh FK observation gives a certificate
of order at most \(1/N\) for the original normalized Gaussian source,
even when its full cluster is eventually observed. A short restored
bypass and almost-sure completion do not repair this missing mass.
Adaptive selection is a different object, but its required positive
joint quantity has not been bounded below here.

The completed-cluster branch formula uses the already adopted PT drift.
The selection-time estimate additionally uses PB's endpoint comparison.
There is no new identity asserting that completed probes capture the
whole response. Several distinct probes share PT's original total
budget; they do not each receive a fresh copy of that budget.
These limitations are why this record is not presented as a new
macroscopic mechanism.

## 2. Fixed laws, sources, and the adopted response budget

First fix a finite deleted set \(K\), put \(F=E\setminus K\), and keep
the homogeneous original coupling \(0<\beta<\infty\). Write
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t},\qquad
 \psi=\operatorname{Law}_{\varphi_E}(\omega|_F),\qquad
 \varphi^-=\varphi_F .
 \tag{CC1}
\]
Thus the upper outside sample is clipped from a fresh original FK
configuration; the lower sample is a fresh FK model with \(K\) deleted.
They are not the same law. At a compatible actual outside prefix,
observed open edges are contracted and observed closed edges are deleted.
Only the lower graph deletes \(K\). Sources add at contracted vertices;
parallel copies and loops keep their original conditional roles.

Let \(0\le f\le w\), with \(w\) a fixed nonzero summable source, and set
\[
 V=\mu_E X_w^2,\quad F_w(z)=\mu_E(\sigma_zX_w),\quad
 F_*=\sup_z F_w(z),\quad n_{\rm eff}=V/F_*^2.
 \tag{CC2}
\]
Let \(S_f^-\) be the sum of squares of \(f\)-masses of retained clusters,
and \(S_w\) the corresponding full-graph quantity for \(w\).
The outside-law response is
\[
 R_K(f)=E_\psi S_f^- - E_{\varphi^-}S_f^-\ge0.
 \tag{CC3}
\]
It is only the outside-law part of the total deletion loss. Fragmentation
of full clusters across \(K\) is not included in CC3.

For a fair predictable scan, PT gives, at each query,
\[
 q_i=(s_i-r_i)(U_{i,1}-U_{i,0})\ge0,\qquad
 E_\psi\sum_iq_i=R_K(f),\qquad 0\le R_K(f)\le V.
 \tag{CC4}
\]
Here \(U_{i,b}\) is the genuinely lower conditional mean of \(S_f^-\);
the prefix is sampled with the actual upper probabilities \(s_i\).
Set \(A_j(f)=E_{\varphi^-}[S_f^-\mid\mathscr F_j]\) and
\(Q_j(f)=E_\psi[S_f^-\mid\mathscr F_j]\) on that same prefix.
For any remaining suffix PT also gives
\[
 E_\psi\!\left[\sum_{i\ge j}q_i\mid\mathscr F_j\right]
 =Q_j(f)-A_j(f)\le B_j(w),\qquad
 B_j(w)=E_{\varphi_E}[S_w\mid\mathscr F_j].
 \tag{CC5}
\]
In particular \(B_j\) is not a lower conditional variance. The original
Wick input and FK coloring give
\[
 E_{\varphi_E}S_w^2\le \mu_E X_w^4\le3V^2.
 \tag{CC6}
\]
All of CC1--CC6 are used in their PT/PB scopes; this record does not
reprove their primary ancestry.

For the original history average, use exactly
\[
 \nu(dh)=\frac{w_\xi w_\eta G_E(\xi,\eta)}{V}\,
              \pi_{\xi\to\eta}(dh),\qquad
 \nu(dh)\rho(d\theta)\varphi_E(d\omega).
 \tag{CC7}
\]
The notation \(h\) includes the ordered pair and its actual terminal
history. The diagonal has its empty history. Every parity query,
including every zero query, stays in \(K_h\).
The independent seed \(\theta\) may specify predictable choices.
The fresh FK configuration in CC7 is not tilted by its source mass.
At a prefix its probability remains the product of its actual upper
open and closed probabilities. Nothing below divides by that probability.

The far source may be the MB choice
\(f_h=w_N\mathbf1_{D_{h,r}^{\,c}}\), where \(D_{h,r}\) is the prescribed
buffer around the visited history vertices. Its selection does not
regenerate \(h\) from \(f_h\). The history still has the original
\(w_N\)-prior CC7. All estimates below allow this \(h\)-dependence by
first fixing \(h\) and using \(f_h\le w_N\).

## 3. A finite-cap observer that is fair on every answer sequence

Fix an actual compatible prefix at time \(j\). Select an unobserved
retained edge \(e=\{u,v\}\) predictably from this prefix and the seed.
The labels \(u,v\) denote original vertices in different current lower
quotient classes. A loop is assigned zero contribution and skipped.
No root is selected using a hidden FK bit.

Reserve \(e\) without querying it. In the current lower quotient with
\(e\) further removed, explore the open component of the class of \(u\).
Use a fixed ordering of original edge copies. Query the first still
unobserved copy incident to the currently discovered component, except
for \(e\). An open answer adds its other class; a closed answer is kept
as part of the actual transcript. Internal copies and loops are also
queried when this rule reaches them. No zero answer is discarded.

For a deterministic integer cap \(M\ge0\), stop this exploration as soon
as its frontier is empty or after \(M\) new queries. Query \(e\) next in
either case, then continue by the first unread edge of a fixed complete
enumeration. This is fair on every answer sequence, including a
sequence on which the unbounded exploration would never finish.
A failed cap is not silently changed into a fresh trial.

Let \(\tau\) be the number of queries needed by the unbounded exploration,
and let \(C\) be its completed component when finite, lifted to original
vertices. A successful target query means
\[
 {\cal A}_M=\{\tau\le M,\ v\notin C\}.
 \tag{CC8}
\]
This event is known immediately before querying \(e\). Completion when
\(v\in C\) turns \(e\) into a loop and contributes zero. Failure to
complete is also assigned zero in the certificate, although its actual
target query and the other queries may have nonnegative response.

On completion, every previously unobserved retained edge incident to
\(C\), except \(e\), has been queried. Edges leaving \(C\) are closed.
All newly observed open edges have both endpoints in \(C\).
On \(\mathbb Z^3\), the number of new queries is at most \(6|C|\);
pre-existing prefix observations can only reduce this count.
For a fresh root with no prefix the count is exactly the number of
distinct copies in \(F\setminus\{e\}\) incident to \(C\).

## 4. The completed lower branch and its actual upper gap

On CC8 contract the observed open component \(C\) to one vertex.
In the lower quotient with \(e\) removed that vertex is isolated.
Write
\[
 m_C(f)=\sum_{x\in C}f_x,\qquad
 J_C=(\text{selection-time lower quotient})\setminus C,\qquad
 F_{J_C}(v;f)=\mu_{J_C}(\sigma_vX_{f|J_C}).
 \tag{CC9}
\]
All old quotient identifications outside \(C\) remain in \(J_C\).
The new exploration has made no outside-to-outside identification.
An original vertex set in CC9 always includes the entire old quotient
classes that it meets, so no source mass is counted partially.

The edge \(e\) is a bridge from the isolated lower vertex to \(v\).
Its lower conditional probability is \(r=t\). Opening it joins that
vertex to the outside cluster of \(v\) without changing the outside
FK law. Consequently
\[
 \begin{split}
 U_0&=m_C(f)^2+\mu_{J_C}X_{f|J_C}^2,\\
 U_1-U_0&=2m_C(f)F_{J_C}(v;f),\\
 q_e&=2(s-t)m_C(f)F_{J_C}(v;f).
 \end{split}
 \tag{CC10}
\]
This is an exact branch calculation. In the further-deleted lower
graph the connection indicator between the isolated vertex and \(v\)
is identically zero. There is therefore no additional covariance
term from an alternative lower connection. The two cluster masses
in CC10 belong to this actual lower quotient.

Now restore \(K\) only in the upper conditional quotient and remove
\(e\) there. Let \(g_C^+\) be its endpoint spin correlation. The ordinary
one-edge spin identity and Edwards--Sokal formula give
\[
 G_{\mathrm{present}}^+=\frac{t+g_C^+}{1+t g_C^+},
 \qquad s=\frac{t(1+g_C^+)}{1+t g_C^+},\qquad
 s-t=\frac{t(1-t)g_C^+}{1+t g_C^+}\in[0,p-t].
 \tag{CC11}
\]
Thus define the successful target value by
\[
 \kappa(C)=
 \frac{2t(1-t)g_C^+}{1+t g_C^+}\,
        m_C(f)F_{J_C}(v;f).
 \tag{CC12}
\]
The conditional law, not a forced opening of a bypass, supplies \(s\).

For example, if the actual remaining upper graph with \(e\) removed
contains an endpoint path of length at most \(\ell\ge1\), counting its
remaining original edge copies after the observed open contractions,
deleting all other couplings gives
\[
 g_C^+\ge t^\ell,\qquad
 s-t\ge\gamma_\ell:=
 \frac{(1-t)t^{\ell+1}}{1+t^{\ell+1}}>0.
 \tag{CC13}
\]
This is a checkable graph condition at the completed prefix. It does
not declare that all edges of the path were observed open.
If the endpoints are disconnected even in that upper graph,
\(g_C^+=0\) and the target response vanishes.

## 5. Original expectation and the cost of completing the observation

Write \({\cal J}_M\) for the expectation of
\(\mathbf1_{{\cal A}_M}\kappa(C)\), with any eligibility and selection
events included, under CC7 and the actual prefix rule.
Every successful target is one term of the nonnegative drift sum of
the capped fair observer. Therefore
\[
 0\le{\cal J}_M\le E_\nu R_{K_h}(f_h)\le V.
 \tag{CC14}
\]
The observation probability of its entire completed transcript remains
inside \({\cal J}_M\). Removing a separately imposed cut probability
does not make this original completion probability equal to one.

For one fixed selection rule, the capped policies use the same
unbounded component exploration until the cap. If \(M'\ge M\),
they give the same target value whenever \(\tau\le M\). Hence
\({\cal J}_M\) increases to a finite-completion certificate
\({\cal J}_\infty\le E_\nu R_{K_h}(f_h)\).
This monotonicity does not compare arbitrary adaptive multi-probe
policies whose later root choices change when an earlier cap changes.

There is also an actual-law completion-tail estimate:
\[
 0\le{\cal J}_\infty-{\cal J}_M
 \le E_{\nu\rho\varphi_E}
           [S_w\,\mathbf1_{\{\tau>M,\ {\rm selected}\}}]
 \le \sqrt3\,V\,
       \mathbb P_{\nu\rho\varphi_E}
          (\tau>M,\ {\rm selected})^{1/2}.
 \tag{CC15}
\]
To see the first inequality, initially use a larger finite cap \(M'\).
On the failure event at \(M\), its successful target, if any, is a
future query after the common \(M\)-step prefix. Apply CC5 to the
whole future, then take its expectation, and finally let \(M'\) grow.
CC6 gives the last inequality. A random finite selection time is
handled by partitioning over its values; the failure event is
measurable at the corresponding selection-time-plus-\(M\) prefix.
There is no random expected cost substituted inside an exponential.

For the adopted critical free FK state on \(\mathbb Z^3\), PT's
finite-cluster input implies that every original full FK cluster is
finite almost surely. The retained explored component is a subset
of the full cluster of its selected original root. Thus any selected
finite prefix has finite completion almost surely, even if root
selection has used earlier FK information.
This proves the fixed-\(N\) vanishing of the tail in CC15; it gives
no uniform-in-\(N\) rate for an adaptively selected root.

When the root is selected before any FK observation, it is independent
of the fresh configuration conditional on \(h,\theta\). Translation
invariance then gives the stronger uniform comparison
\[
 \mathbb P(\tau>M)
 \le\varphi_E(6|C_E(0)|>M)\longrightarrow0.
 \tag{CC16}
\]
Neither CC15 nor CC16 assumes a finite mean cluster size or a mean
completion time. CC16 may not be assigned to a root selected after
inspecting the fresh configuration.

## 6. Charge selection information, not subsequent completion length

Keep the same selected edge at a given actual prefix \(\pi_j\).
Let \(F_j^+(u;w)\) and \(F_j^-(v;w)\) be its upper and genuinely lower
endpoint source fields at selection, with \(e\) still present.
Under the original upper conditional law the explored component is
contained in the full upper FK cluster of \(u\). Therefore
\[
 E_\psi[m_C(f)\mathbf1_{\{\tau<\infty\}}\mid\pi_j]
 \le F_j^+(u;w).
 \tag{CC17}
\]
This is a conditional containment bound at the selected prefix; it
does not use independence of the selected root and earlier answers.

For each successful completion the outside graph \(J_C\) is obtained
by deleting entire vertices from the selection-time lower quotient.
All new open observations were inside the deleted set \(C\), and
there is no new outside wiring. Positivity and ferromagnetic
comparison consequently give, pointwise,
\[
 F_{J_C}(v;f)\le F_j^-(v;w).
 \tag{CC18}
\]
CC18 would be false as a deletion argument if new outside open
identifications had been introduced. The stated exploration is
chosen precisely so that it introduces none.

Combining CC10--CC11 and CC17--CC18 proves the candidate conditional
estimate for an entire probe, for every cap and for its completion
limit:
\[
 E_\psi[\mathbf1_{{\cal A}_M}\kappa(C)\mid\pi_j]
 \le 2(p-t)F_j^+(u;w)F_j^-(v;w).
 \tag{CC19}
\]
This is an upper estimate. It cannot be reversed into a positive
two-cluster product bound.

Let \(P_j\) be the original endpoints of the already observed open
edges, and put \(L_j=\sum_{z\in P_j}F_w(z)\). PB14 and PB17 imply
\[
 F_j^+(u;w)\le F_w(u)+L_j,\qquad
 F_j^-(v;w)\le F_w(v)+L_j,\qquad |P_j|\le2j.
 \tag{CC20}
\]
In particular
\[
 E_\psi[\mathbf1_{{\cal A}_M}\kappa(C)\mid\pi_j]
 \le2(p-t)[F_w(u)+L_j][F_w(v)+L_j]
 \le2(p-t)(2j+1)^2F_*^2.
 \tag{CC21}
\]
Its right side charges selection information already present when
the root is chosen. It does not charge the later completion time.
It also does not bound every response incurred while exploring the
component: only the singled-out successful target value is bounded.

For a root chosen before all FK queries, \(j=0\), this becomes
\[
 {\cal J}_\infty\le2(p-t)F_*^2.
 \tag{CC22}
\]
Equivalently, before observation \(E m_C(w)\le F_w(u)\le F_*\),
and the outside lower field is at most \(F_*\).
This argument covers large observed clusters; it does not replace
their source mass by the source at one physical leaf.

For the original Gaussian \(g_N(x)=e^{-|x|^2/N^2}\),
\(w_N=g_N/(\mu_cX_{g_N}^2)^{1/2}\), PB gives
\[
 V_N=1,\qquad
 F_{*,N}^2=n_{{\rm eff},N}^{-1},\qquad
 n_{{\rm eff},N}\ge c_{\rm eff}N\quad(N\ge4\ {\rm real}).
 \tag{CC23}
\]
Thus CC22 is \(O(N^{-1})\). Even after an arbitrary true prefix of
deterministic depth \(j_N=o(\sqrt N)\), this one entire probe has
vanishing original expected contribution by CC21. These are
all-real-scale estimates with the original variance normalization.
They do not say that all later response vanishes.

## 7. Multiple completed probes and the still-unpaid positive quantity

Several finite-cap probes may be run sequentially. At each phase
choose an edge still unobserved, use a finite cap, query its target
on both success and failure, and reveal one first-unread enumeration
edge before starting the next phase. Each phase is finite on every
answer sequence and the enumeration steps make the scan fair.
An edge used earlier is never credited as a later target.

If \(T_a\) is the actual global selection time of phase \(a\), and
\(\kappa_a\) denotes only its successful target value, CC4 and CC19
give, by nonnegative summation,
\[
 \begin{split}
 E\sum_a\kappa_a
 &\le E_\nu R_{K_h}(f_h),\\
 E\sum_a\kappa_a
 &\le 2(p-t)\,
 E\sum_a\mathbf1_{\{a\ {\rm selected}\}}
       F_{T_a}^+(u_a;w)F_{T_a}^-(v_a;w).
 \end{split}
 \tag{CC24}
\]
The second right side is permitted to be infinite. One may take the
minimum with the first bound. All expectations are in the same CC7
law, with conditional probabilities from the one actual transcript.
The earlier completion observations remain in \(P_{T_a}\); the
information clock and endpoint sum are never reset to zero.
CC24 is a shared upper budget, not an assertion of equality or of
complete capture.

For a single probe the explicit sufficient lower interface is
\[
 {\cal M}_{N,M,\ell}:=
 E_{\nu_N\rho\varphi_E}
 \left[\mathbf1_{{\cal A}_M}
       \mathbf1_{\{\text{upper bypass length}\le\ell\}}
       m_C(f_h)F_{J_C}(v;f_h)\right],
 \qquad
 E_{\nu_N}R_{K_h}(f_h)\ge2\gamma_\ell{\cal M}_{N,M,\ell}.
 \tag{CC25}
\]
For multiple probes the sum of these actual successful terms has
the same lower comparison. To obtain a macroscopic floor one must
prove a positive original average of that joint mass, with its
eligible selection, completion, distinct-cluster, and bypass events.
No conditional resampling on success and no source-biased root law
can replace it without an additional proved comparison.

This record pays none of the required positive lower bounds for an
adaptive family in CC25. Nor does it prove that the sum of its target
responses captures a fixed fraction of CC3. For a single preselected
root, CC22 already rules out that proposed route to a positive floor.
For many adaptive roots, the product costs in CC24 and their joint
successful mass remain the explicit questions.

## 8. Two finite failure checks

First, completion and positive source mass on each side do not imply
an upper gap. If \(e\) is the only possible path between its endpoints
even after \(K\) is restored, then \(g_C^+=0\). Positive \(m_C\) and
positive \(F_{J_C}(v;f)\) still give zero in CC10. A deleted edge in
a disjoint component or in a pendant branch supplies no bypass.

Second, even a uniform short bypass and certain eventual completion
do not imply a positive joint far mass. Consider a finite graph with
the retained edge \(e=u v\), a second \(u\)-to-\(v\) path of fixed
length \(\ell\ge2\) all of whose edges form \(K\), and two disjoint
retained pendant chains of length \(L\) from \(u,v\) to \(x_L,y_L\).
All couplings equal \(\beta\). Put unit unnormalized source at the
two tips and divide by the square root of its original variance
\[
 V_L=2+2t^{2L}G_{\rm cycle}(u,v)\in[2,4].
 \tag{CC26}
\]
With \(e\) reserved, the explored \(u\)-component is in the left
pendant chain and completes almost surely on this finite graph.
The left tip belongs to it exactly when all \(L\) bridge edges
are open. Their FK probabilities are independent \(t\)'s.
The outside lower field at \(v\) is \(t^L/\sqrt{V_L}\), while the
upper missing-edge correlation is always \(t^\ell\).
Hence the actual expected successful target response is exactly
\[
 {\cal J}_\infty=\frac{2\gamma_\ell t^{2L}}{V_L}
       \longrightarrow0 .
 \tag{CC27}
\]
Both source tips are far from the deleted bypass as \(L\) grows.
The lost factor is actual far source mass, despite the fixed gap
and completion probability one. This is a finite-graph family
checking an invalid implication; it is not a counterexample to
the original \(\mathbb Z^3\) Gaussian/history problem.

## 9. Limits, reading scope, and formation record

The branch calculations first concern finite graphs and finite sources.
For the genuine model, first fix \(N,h,K_h\), seed and a compatible
finite prefix. A finite-cap outcome contains finitely many actual
bits with positive finite-energy probability. PT's adopted
finite-cluster passage identifies its conditional quotient laws.
Source truncation then converges at this fixed \(N\), uniformly over
partitions, since \(w_N\) is summable. No source weight or original
normalizer is changed by this passage.

The unnormalized original history/seed averages follow afterward.
The cap limit for one fixed probe is monotone and is controlled by
CC15. If \(N\) subsequently grows, swapping these limits requires a
uniform completion-tail estimate or an explicitly chosen finite-cap
schedule. Almost-sure completion at each \(N\) alone does not give
that uniform statement. CC21--CC23 require no such swap and remain
valid for each cap and the fixed-\(N\) completed certificate.

The actual source scope used here is:

| Source | This writer's actual reading and use |
| --- | --- |
| [PT main](../work/prefix-variance-localization-batch-16.md), 512 LF, and [complete PT review](review-prefix-variance-localization-batch-16.md), 380 LF | Both freshly read in full during this exploration. The main's kernel passage was additionally reread at LF75--190. Adopted for the original law, fair drift, future budget, Wick bound and critical finite-cluster passage. |
| [PB main](../work/pinned-prefix-budget-batch-18.md), 746 LF, and [complete PB review](review-pinned-prefix-budget-batch-18.md), 477 LF | Main previously fully read in B18; fresh main ranges cover LF1--410, including a final LF180--410 reread. Review previously fully read and now freshly fully read in LF1--250 and LF251--477 without truncation. Adopted for the selection endpoint fields and all-real Gaussian effective scale. |
| [MB main](../work/mesoscopic-history-buffer-batch-32.md), 408 LF, and [complete MB review](review-mesoscopic-history-buffer-batch-32.md), 194 LF | Main previously fully read for the P67 intake. Review freshly read in full here: a combined display clipped, then separate LF1--100 and LF101--194 recovered the complete text. Used only to identify the original-history far-source interface. |
| [P67 intake after B32](p67-collective-boundary-intake-after-batch-32.md), 451 LF | Written and fully read before this exploration, then fully accepted by root and published with B33. Its ordinary-FK discussion motivated this route; no peer conditional two-source/pool theorem is a premise of CC10 or CC19. Its seven-peer read scope is not enlarged here. |

The bound identities at this reading scope are:

| File | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| PT main | 23260 / 512 | a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621 | ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072 |
| PT review | 18486 / 380 | 07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c | 57cc7c34f1e96e3abbd315398d183d1a215fc2f5 |
| PB main | 32492 / 746 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |
| PB review | 24453 / 477 | a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766 | d76bb404546af5ab469fad98cb97e3ca756232e1 |
| MB main | 17342 / 408 | e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83 | 6ebf543af7c58663a87b643431afdc22c71e4cc8 |
| MB review | 10835 / 194 | 8bf79199d94ea74292d9e1380c6d4c4f0ddd433bd3e03ab61f30895c81049786 | 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 |
| P67 intake | 25546 / 451 | e7eeb2e1032a034813d42c43aa290a3b10677840b38ffb47efec04fe69056476 | 74156d36c2672640f2827a0deb866c49a95e4269 |

These local adopted texts carry their own primary-source and author/
reviewer scopes. This writer does not inherit another person's full
read of a primary paper or ancestor manuscript. The PT/PB/MB historical
review votes are not new votes on this exploration.

The completed-cluster observer, CC10--CC22 deductions, multi-probe
accounting and failure checks were formed by /root/b18_report during
this continuing task. Exact first-discovery times were not separately
clocked. A real clock check in the PB-review retrieval call returned
2026-10-12 15:12:24 UTC. This is a retrieval checkpoint, not an exact
first-discovery or completion-reading timestamp. Root supplied the task
direction and required the distinction between a genuine original
average and an unpaid condition, but supplied no proof step of these
completed-cluster calculations. Root's receipt of preliminary messages
is not an independent review or a new mathematical vote.

During preparation root separately announced an original-parity
skeleton/domain-ratio route with linear_response. This writer has
received only its direction and supplied no proof step to that route.
It is not an antecedent of this record. Likewise the other agent's
whole-\(K\) parity and loss/hit work has not been reproduced or adopted
here. There is no claimed whole-response capture identity in this note.

No mathematical program, simulation, numerical diagnostic, CAS, or
formal prover was run. Only text reading, file creation and metadata
checks were used. No frozen main, review, peer-unit file, README or
remote ref was modified. Only this own-unit exploration record was
created; its eventual publication is a separate root operation.
