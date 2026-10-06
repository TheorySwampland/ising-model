# Fifteenth batch: remote deletion, the pair Palm flow, and the surviving scale estimates

Research date: 2026-10-06 UTC. Root synthesis and analytical scope review for independent unit 3.3.2. The original proposition is **open**. This report identifies what is newly proved in the actual critical free nearest-neighbor Ising state, what is an exact finite-graph statement, and which additional estimate is still needed. The separate independent report review and the machine-readable source ledger retain their own authors and exact byte identities.

## 1. The original target has not changed

The target is the full proposition in [input/problem.md](../input/problem.md): one exponent \(\Delta_\sigma\in(1/2,1)\) and one constant \(c>0\), for the prescribed critical free state on \(\mathbb Z^3\), such that

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]

converges as every real mesh \(a\downarrow0\), in \(\mathcal S'(\mathbb R^3)\), with all Schwartz mixed moments. The limit must be non-Gaussian, satisfy the complete stated scalar OS package, and have smooth separated correlation functions with the specified covariance under every allowed Möbius transformation. The two-point normalization is fixed. A variable slowly varying multiplier, a subsequence, a single positive probe, or similarity covariance alone would not complete this target.

The initial priority remains the fixed amplitude and uniqueness of the whole field law. Earlier variance-normalized compactness and moment-transfer reductions are retained inputs. Their repetition would not close either obstruction. The current batch therefore studies an actual first-exit law with its full deleted history and an actual complete-source scale derivative with its original normalization.

| Original obligation | Status after this batch | Specific missing conclusion |
|---|---|---|
| Fixed exponent in the required open interval | Open | Existence of a native exponent with both strict endpoint inequalities. |
| One finite nonzero pure-power normalization | Open | A Cauchy estimate for the centered variance primitive in §6. |
| Full-sequence law and all mixed moments | Open | Uniqueness for a determining family of probes; even the scalar signed primitive isolated below is unestimated. |
| A non-Gaussian limit | Open | A scale-uniform actual-model witness; positivity of a defect at each finite scale is insufficient. |
| Final OS conjunction and full smooth conformal hierarchy | Open | The required limiting field and its stated additional structure have not been constructed. |

## 2. First-exit flux and finite deletions: native conclusions

Let \(J=\beta_c\), \(t=\tanh J\), \(g=G(e_1)<1\), and

\[
\lambda=\frac{1-t}{1-tg}\in(0,1).
\]

The [first-exit proof](first-exit-flux-history.md), independently reconstructed in the [combined review](review-first-exit-hardy-potential.md), uses the complete odd-trail prefix \(\delta\) up to first exit from a finite set \(S\). Every integer multiplicity is summed exactly. With \(K_\delta\) its traversed and tested-even edges, \(v_\delta\) its outside endpoint, and \(r_\delta=P_\delta d_{K_\delta}\),

\[
G(0,z)=\sum_\delta r_\delta G^{K_\delta}(v_\delta,z),\qquad
\Psi(S)=\sum_\delta r_\delta\le
\varphi(S)=t\sum_{uv\in\partial_E S}G^S(0,u).
\tag{BS1}
\]

The injection underlying the inequality preserves entire trails, even when a departure vertex is revisited. Removing unused edges increases the corresponding complete-backbone weight, and the reduced exit endpoint is a leaf. This is the actual finite free-domain flux, not a restriction of a comparison covariance.

Removing just the last edge gives the exact factor \(\lambda\) in the far-endpoint limit. Consequently

\[
\boxed{\varphi(S)\ge\Psi(S)\ge\lambda^{-1}
=\frac{1-tg}{1-t}>1.}
\tag{BS2}
\]

Strictness follows from the elementary finite-energy bound \(g\le\tanh(6J)<1\). The proof of BS2 uses the native fixed-shift ratio; it does not need the IIC theorem. This strict constant improves the native flux boundary but is not a critical exponent or a scalar scale recursion.

The ordinary local-current IIC supplies, for every fixed finite deletion \(K\),

\[
a_K(x)=\lim_{z\to\infty}\frac{G^K(x,z)}{G(x-z)}
=\frac{\mu_{x\infty}(D_K)}{\mu_0(D_K)}\in[0,1],
\qquad D_K=\{n_e=0\text{ on }K\}.
\tag{BS3}
\]

The exact first-exit probability is \(r_\delta a_{K_\delta}(v_\delta)\), whose sum is one. Bare prefix weights have mass strictly greater than one, so deleting the continuation amplitude changes normalization. The total continuation loss splits exactly into a last-edge part and a further positive history part:

\[
\Psi(S)-1=(1-\lambda)\Psi(S)
 +\sum_\delta r_\delta[\lambda-a_{K_\delta}(v_\delta)].
\tag{BS4}
\]

For cubes of radius \(n\), in the PF27 regime \(R\ge6(n+1)\) and \(C_\kappa(n+1)R^{-\kappa}\le1\), the aggregate far-target errors are at most \(C_\kappa n^2R^{-\kappa}\), every fixed \(0<\kappa<1/3\). Absolute uniform convergence holds for \(n\le R^\delta\), \(\delta<1/6\); after division by \(\Psi\), the range is \(\delta<1/3\). The appropriate choice of \(\kappa\) makes the two PF27 conditions hold eventually in each stated range. These two ranges are different. Neither estimates individual branch probabilities at comparable scales.

The separate [finite-deletion potential proof](finite-deletion-potential.md) establishes, for every finite \(K\subset L\),

\[
\boxed{0\le a_K(x)-a_L(x)
\le J\sum_{uv\in L\setminus K}[G(x-u)+G(x-v)].}
\tag{BS5}
\]

The derivative is taken on a finite spin system and bounded using the fourth-point inequality and GKS before any limit. The native infrared upper bound therefore gives \(1-a_K(x)\le C|K|/(1+d(x,K))\). A surviving-path argument proves \(a_K(x)>0\) exactly when \(x\) lies in an infinite deterministic component of \(\mathbb Z^3\setminus K\). Every cubic exit prefix has positive amplitude, with an explicit lower bound exponential in minus a cubic edge count. That lower bound is too small to establish useful growing-scale contraction.

After history, the last-edge identity changes to

\[
a_{K\cup\{uv\}}(v)
=\frac{a_K(v)-t a_K(u)}{1-tG^K(u,v)}.
\tag{BS6}
\]

The denominator and the root-amplitude ratio both depend on history. The combined review also proves the stronger GKS range
\(G^K(u,v)\le a_K(u)/a_K(v)\le1/G^K(u,v)\) when these amplitudes are positive. Iterating the homogeneous constant \(\lambda\) would not be this recursion.

### Remote deletion can be compared without a branch denominator

The [new remote-deletion theorem](remote-deletion-prefix-variation.md), with its [independent review](review-remote-deletion-prefix-variation.md), compares the local first-exit record under the ordinary IIC and that same IIC conditioned only on a remote finite zero-edge set \(K\). Suppose \(a_K(x)>0\), all endpoints of \(K\) are at distance at least \(R\) from the root, and \(R\ge2(\rho+1)\). Then

\[
\boxed{
\operatorname{TV}(p^K,p)
\le\min\{1,C|K|(1+\rho)/(1+R)\}
}
\tag{BS7}
\]

for the first exit from \(x+\Lambda_\rho\). The same bound holds for the complete record of all tested integer counts. It does not append untested edges or a correlated exterior record.

Here is the central cancellation, including its normalizers. The two exact branch probabilities are

\[
p_\eta=r_\eta a_{L_\eta}(v_\eta),\qquad
p^K_\eta=r_\eta
\frac{d_{K\cup L_\eta}}{d_Kd_{L_\eta}}
\frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)}.
\]

Mixed-edge GKS gives the vacuum quotient at least one, and \(a_K(x)\le1\). Therefore

\[
\sum_\eta(p_\eta-p^K_\eta)_+
\le\sum_\eta r_\eta
[a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)].
\tag{BS8}
\]

The left side is TV because both laws have mass exactly one. BS5 and \(\sum r_\eta\le C(1+\rho)\) prove BS7. No estimate of the vacuum quotient minus one and no small branch-probability inverse is required. The initial root proposal had an unnecessary additional term; amplitude's one-sided observation removes it. The final proof and radial review disclose that collaboration.

When \(|K|\le C(n+1)^3\), \(n\le R^\delta\), \(\rho\le R^\eta\), and \(3\delta+\eta<1\), the bound is power-small and integrable in \(dR/R\). The same condition eventually implies positivity by BS5. This is a uniform statement about a family of already defined finite-record laws, not an exchange of a growing deletion set with the endpoint limit.

Full exploration history also has a recent edge at the present root. It is not remote. If a further nearby history \(B\) is retained, the exact analogous bound is RV22:

\[
\operatorname{TV}(p^{B\cup K},p^B)
\le\frac1{a_B(x)}\sum_\eta r^B_\eta
[a_{B\cup L_\eta}(v_\eta)-a_{B\cup K\cup L_\eta}(v_\eta)].
\tag{BS9}
\]

BS5 only controls this numerator additively. No uniform growing-history estimate cancels \(a_B(x)\) here. This is the precise remaining limitation of using BS7 as a full path-memory theorem.

## 3. The complete selected flow becomes a bounded exterior pair covariance

Use the exact Gaussian source at every real \(N\ge1\):

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad V_N=\langle(w_N\cdot\sigma)^2\rangle,
\quad f_N=w_N/\sqrt{V_N},\quad M_N(z)=\langle e^{z f_N\cdot\sigma}\rangle,
\]
\[
k_N=\tfrac12\partial_{\log N}\log V_N,\qquad
a_N(u)=|u|^2/N^2-k_N.
\]

The [pair Palm proof](pair-palm-signed-flow.md) and its [independent review](review-pair-palm-signed-flow.md) introduce an explicit probability \(\Pi_{N,z}\): draw a pair \((u,v)\) with mass \(f_N(u)f_N(v)G(u-v)\), independently draw the complete even Taylor spectator list with its actual MGF denominator, and then draw the two currents having exactly those sources. Their original integer sum is retained. The lift to the original full ordered list keeps every occurrence and its original selected index; a new auxiliary partner index is summed out when interpreting original tests.

Let \(\widehat K_{u,s}\) count other source occurrences in original total components meeting \(u+\Lambda_s\), after wiring that window. Crossing edges remain in the exterior. On the event \(\mathsf F_{u,d}\) that all other occurrences lie outside \(u+\Lambda_d\), with \(s\le d\),

\[
b_{u,s}=1-\widehat K_{u,s}^{-1}\in[0,1]
\]

is an exterior-total observable. The complete occurrence-level identity and its nonroot remainder give

\[
\boxed{
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
(a_N(u),b_{u,s}\mathbf1_{\mathsf F_{u,d}})+\varepsilon_N(z),
}
\tag{BS10}
\]
\[
|\varepsilon_N(z)|\le C_Zz^4
\left[\frac{(1+d)^3}{N^3}
+\frac{(1+s)^2\chi_N}{N^3}\right],\qquad 0<z\le Z.
\tag{BS11}
\]

Here \(\chi_N\) is the ordinary native finite-radius susceptibility in the proof. Its infrared bound \(\chi_N\le CN^2\) suffices. The root-excluded two-switch estimate costs the inner boundary area \(O(s^2)\); summing the full Taylor series supplies exactly \(z^3H/M\), with another factor \(z\) from pairing. The estimate preserves repeated positions as distinct occurrence indices. It neither adds a vacuum to the original total nor renormalizes a far-source event.

The centering \(E_\Pi a_N(u)=0\) is exact, obtained by differentiating the exact lattice variance. It is not a continuum Gaussian approximation. For \(s=N^\beta\), \(d=N^\alpha\), \(0<\beta<1/2\), \(\beta\le\alpha<1\), BS11 is absolutely integrable in \(dN/N\). The endpoint logarithmic windows \(s=N^{1/2}/(\log N)^\gamma\), \(d=N/(\log N)^\delta\) also work when \(\gamma>1/2\), \(\delta>1/3\).

### A diagnostic: the bounded unlocalized identity was already algebraically available

The advance in BS10 is the exterior replacement with a summable cost. A bounded identity before making that replacement follows from the same exact occurrence switch. This observation was checked independently by radial and is included to keep the novelty boundary precise.

For a fixed original root occurrence, let \(K_u\ge1\) be the number of all other occurrences in its original total component. Coincident physical labels remain distinct indices. At fixed odd remaining list, let \(\nu_u\) be the vacuum-plus-full-source total law and \(\gamma_{u,i}\) the pair-plus-spectator total law for a candidate partner index \(i\). Switching, including a partner at the same physical site, gives the measure identity

\[
\sum_iG(u,p_i)g_{A_{\setminus i}}\gamma_{u,i}(dT)
=g_{u\triangle A}\,K_u(T)\nu_u(dT).
\tag{BS12}
\]

Multiply by \((1-K_u^{-1})F(T)\). The right side becomes
\(g_{u\triangle A}(K_u-1)F\), the actual selected-surplus factor. Sum every original ordered list with its unchanged factorial and MGF denominator. If \(D_N=z^2-z\partial_z\log M_N\) and \(\mathscr R_{N,z}\) denotes the original complete surplus-selected probability, this proves

\[
D_NE_{\mathscr R}[F]
=z^2E_\Pi[(1-K_u^{-1})F],
\tag{BS13}
\]

for original-total and selected-record tests independent of the auxiliary partner. For \(F=a_N(u)\), the native signed scale equation and exact centering give

\[
\partial_{\log N}\log M_N
=-z^2\operatorname{Cov}_\Pi(a_N,1-K_u^{-1}).
\tag{BS14}
\]

There is no far restriction in BS14. Its reciprocal count need not be observable outside a growing window. The new BS10 replaces it by the specified growing-window exterior quantity, while explicitly estimating newly merged nonroot components. This distinction prevents counting a restatement of the old switch as a new mixing theorem.

### The complete odd annular deficit keeps its actual denominator

The [complete odd annular proof](complete-odd-annular-bound.md), with the separate [root reconstruction](review-complete-odd-annular-bound.md), controls the AD35 deficit under the original \(H\)-normalized odd Taylor law. It first bounds \((d_j-1)_+\) for each actual occurrence list and only then averages. Pair-current exterior discrepancies, fixed-shift covariance errors, and a boundary-area term remain:

\[
\overline{\mathcal D}_{N,u}^{z}(D)
\le C_{Z,\kappa}\sum_{j<L}\frac{2(L-j)}{L^2}
\left[\mathfrak m_{2R_j}(s_j)+\eta_j
+(1+s_j)^2(D-s_j)^{-\kappa}\right].
\tag{BS15}
\]

The hierarchy is \(2R_j<s_j\le D/2\), \(\eta_j\le1/2\). Occurrence counts have a complete factorial majorant, which absorbs the retained third source-order moment. The exterior modulus is an actual infinite-volume pair-law TV discrepancy. It is not substituted for a finite-volume exterior-TV limsup by local convergence.

With proportional geometric buffers, the summed area cost gains \(M^2/L^2\). Taking one large common buffer loses that gain. No growing-window rate for \(\mathfrak m\) is established. This one-sided odd-source bound and the signed macroscopic covariance in BS10 are distinct remaining quantities.

## 4. Finite interaction and the actual local coloring kernel

The [interaction manuscript](total-fiber-capped-interaction.md) has a [complete independent review](review-total-fiber-capped-interaction.md). It retains the actual source-averaged component submeasure

\[
d\nu=\mathbf1_{\{S\cap T=\varnothing\}}\mathfrak R(S,T)\,dQ(S)dQ(T),
\qquad\nu(1)=1-\delta.
\]

For \(L=\log\mathfrak R\ge0\), the exact correction to independent augmented contact is

\[
\boxed{\Theta-\delta=\int(1-e^{-L})\,d\nu
=\int_0^\infty e^{-t}\nu(L>t)\,dt
\asymp\int\min(L,1)\,d\nu.}
\tag{BS16}
\]

Thus vanishing of this capped interaction is exactly the relevant criterion; an unrestricted second moment is unnecessary. A genuine finite free nearest-neighbor cubic box satisfies

\[
0\le L(S,T)
\le\frac{2\beta+144\beta^2}{\tanh^2\beta}
\sum_{x\in S,y\in T}G_\Omega(x,y)^2.
\tag{BS17}
\]

The interpolation includes the direct \(S\)--\(T\) edge term as well as the edge-energy covariance. GKS, the four-point inequality and degree six give the displayed constant. The estimate applies at the prescribed \(\beta_c\), but the random sum is over all vertices of both components. No decay of its capped expectation has been proved. A source-label potential estimate is not an estimate of this component-volume interaction.

The original selected-surplus factor depends only on the original total current and its occurrence record. Given that total, the vacuum color is the uniform even coloring of its labeled strands. The proof derives the exact binomial-count density, then its local boundary kernel. The outside information entering this kernel is the connectivity partition induced on local edge endpoints; nonzero first-color source sets require the outside source parities as well. All original exterior integer counts and marks remain available to the joint test.

Consequently a bounded local colored observable has an exact conditional average as a function of the original total. This is conditional expectation, not independence. For a single-edge parity score, the conditional average is explicitly a bridge observable of the simple positive support. Restricting its bridge test to a window has error exactly a constant times the event of an alternative connection requiring a detour outside that window. No quantitative bound for that event under the changing surplus-biased law is supplied.

The same complete-source law gives raw tail estimates

\[
D_NE_{\mathscr R}\exp(\theta m+Q_N/4)\le C_{Z,\theta}z^4,
\quad Q_N=\sum_i|p_i|^2/N^2,
\tag{BS18}
\]

and integrable source-order, cloud and near-selected errors with the cutoffs stated in TF20--TF22. The final proof independently reconstructs its needed Gaussian density and source-derivative bounds. Multiplication by \(D_N\) changes the raw denominator from \(W_N\) to \(M_N\); there is no inverse Binder factor.

Finally, the common-submeasure criterion TF23 compares the retained local/exterior joint law with a reference having exactly its actual exterior marginal. Its overlap deficit or a centered signed version still needs a rate. Merely bounding the associated Jensen--Shannon entropy by its finite maximum gives no decay. Fixed-source pair mixing leaves the separate covariance of conditional source-position means when the complete source list is randomized.

## 5. Peer adoption and the limit-order boundary

The fixed mathematical source checkpoint is `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. All 265 own-unit baseline files there match the previous own publication `b4652859f56093cb4059b90b97d005c819f54763`. The complete tree was nontruncated. Later branch movement is handled as a publication-preservation check, not an automatic adoption of unread new mathematics.

The peer units are equal-status read-only sources. Complete new author and review texts were inspected by the named independent branches, with exact path-to-blob checks. The adopted boundaries are:

* The [Hardy adoption audit](review-critical-bubble-hardy-input.md) and the combined independent review accept logarithmic bubble lower growth and its annular history inequality. They reconstruct the weighted Hardy operator without an extra logarithm. These are consequences of the same unsquared DCP input and MMS; no converse is claimed. The prior massive-Green comparison already has those premises, so the new consequences do not remove its bulk oscillations. Its specific killed finite-volume realization still fails the native flux.
* The [annular source audit](review-annular-annealed-input.md) reconstructs the full deleted-domain and three-port author/review pairs. It keeps raw zero sectors, compensation, occurrence multiplicity, bad-record boundary terms, genuine merger budgets, and the full pair-source tail denominator. The ordinary three-port fixed-geometry limit is distinguished from the general odd response limsup. The exterior mixing theorem needs its separate buffer hierarchy.
* The [interaction source audit](review-interaction-source.md) accepts the connected family with vanishing physical and independent contact but divergent unrestricted interaction second moment. Its degree grows with clique size. It rejects a graph-uniform untruncated \(L^2\) route, not the critical cubic target or all averaged contact moduli. The separator example requires direct colored incidence; averaging over its genuine conditional coloring kernel remains valid. Reported large enumeration outputs are not adopted as independently executed evidence.

Primary versions remain fixed: Aizenman--Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Duminil-Copin--Panis [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), and Panis [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1). The branch ledgers distinguish full proof reads from specific-section reads. The regularity, critical-state and fixed-source current-existence inputs retain their original published hypotheses; no entire deep paper is claimed independently reproved.

Root freshly checked the ordinary local-IIC definitions and complete §3.1 proof in Panis, and the statement of Theorem 2.4 with its dimension restrictions. Root also reopened ADC's complete finite-current definitions, switching display, and §3.2 through the fourth-point comparison, including footnote 3's fixed-finite-source component-finiteness input at \(\beta_c\). The primary switching lemma's original combinatorial proof and the deeper critical continuity theorem remain cited inputs. Separate branch records state which additional primary proofs, including Panis §5 and ADC's regular-annulus argument, they actually reconstructed. A bounded recent literature screen supplied no further adopted theorem; it was not an exhaustive literature survey.

All nonlocal original-total extensions follow the same explicit order: finite free graphs and full current sums; fixed finite source list and window during exhaustion; finite component-record truncation and bounded cylinder tests; equality of limiting finite measures followed by monotone class; complete source-support removal at fixed \(N,z\); then varying \(N\) and observation radii. The finite-source theorem supplies almost-sure finiteness for the relevant two-current components. No rate uniform in growing source cardinality is assumed. The global finite total-density expression is never promoted to an infinite product.

## 6. The next estimate must act on these exact quantities

For fixed normalization, write \(\kappa_0=3-\Delta_\sigma\). A finite nonzero Gaussian pure-power amplitude requires, for some \(\kappa_0\in(2,5/2)\),

\[
\frac12\log\frac{V_N/N^{2\kappa_0}}
{V_{N_0}/N_0^{2\kappa_0}}
=\int_{N_0}^N(k_R-\kappa_0)\,\frac{dR}{R}
\longrightarrow\text{a finite real limit}.
\tag{BS19}
\]

BS2--BS9 provide actual finite-history information but no Cauchy bound for BS19. A possible continuation of that route must control the normalized loss with recent history retained, or derive a different native scalar relation that yields a summable or compensating signed correction. A separated-scale remote deletion estimate alone is not that relation.

For the Gaussian one-probe law, choose the radii making BS11 integrable. At every fixed \(z>0\), BS10 then says that a limit of \(\log M_N(z)\) is equivalent to the Cauchy property of

\[
\int_{N_0}^N
\operatorname{Cov}_{\Pi_{R,z}}
\big(a_R(u),b_{u,s_R}\mathbf1_{\mathsf F_{u,d_R}}\big)
\,\frac{dR}{R}.
\tag{BS20}
\]

Absolute integrability would suffice, but conditional signed cancellation would also suffice. The proof requires neither as an assumption. A single-probe limit would still need extension to a determining family of Schwartz probes and their mixed laws. The fixed normalization, non-Gaussian witness, OS conjunction, and Möbius hierarchy would remain separate obligations.

The exact color kernel and the capped interaction make several possible comparison quantities explicit. They do not prove the needed macroscopic source-position cancellation. A local first-current convergence statement or a fixed-inner-box pair-mixing theorem cannot replace BS20. Panis's three-dimensional theorem is qualitative; its statement does not provide a logarithmically integrable rate for a growing near window.

The present batch reaches this explicit mathematical limitation. It preserves complete proofs and useful obstructions for the next continuation; it does not claim to have solved the original problem or to continue executing after the turn has ended.

## 7. Verification and publication scope

Root read all six final main proofs, their substantive revisions, the three source-adoption audits, and each independent review, with exact read ranges and final identities in [fifteenth-batch-sources.json](../input/fifteenth-batch-sources.json). Original peer full reads performed by other branches are attributed to those branches; they are not relabeled root full reads. The near-boundary and factorial reconstructions in the reviews are mathematical evidence, while byte, JSON and tree checks are provenance evidence.

Two literal issues were corrected before final publication: an ADC citation label in the interaction proof and a missing plus sign in its independent review's interpolation display. The review ledger identifies both typo-only changes. Neither was hidden as a new theorem. All frozen source ledgers keep historical staging names; the batch manifest maps them to canonical paths and explains historical review-request wording in preserved author snapshots.

No mathematical executable, finite-current enumeration, critical simulation, numerical fit or new source-order experiment was run. Earlier mathematical programs were not rerun. `uv run` was used for metadata, file hashing and artifact preparation only. No complete-repository build or formal proof verification is claimed.

Only `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/` is writable. Existing proof bytes remain unchanged; four overview files gain the new batch while retaining historical text. Publication uses a fresh parent, its entire nontruncated tree, and a non-forced expected-parent update. Every unrelated Git entry must remain equal to that parent; the final commit, changed blobs and tree are then read back. The eventual commit parent is recorded by Git and the publication report, and need not equal the fixed mathematical source checkpoint.
