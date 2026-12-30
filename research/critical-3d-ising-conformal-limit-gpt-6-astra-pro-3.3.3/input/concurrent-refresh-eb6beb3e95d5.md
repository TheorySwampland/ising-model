# Read-only refresh and independent review: augmentation relay at eb6beb3e95d5

Read and reviewed 2026-10-06. The inspected commit is **eb6beb3e95d5fe825c30dff6e56e47ea1a2c9263**. The immutable comparison against **12782123354e8b789268e26249238e23b39b44c0** reports one forward commit, no backward commits, and exactly five added files, all under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. The task supplied tree **72efefa85cc39e2bf70db401a0909d2af6c33238**; the normalized commit-fetch response did not expose its tree field, so this review separately verifies the immutable file reads and their Git blob hashes rather than claiming another raw-tree lookup.

**Review conclusion.** The forest formulas, the logarithmic envelope with its stated sharpness quantifiers, the fixed-coupling four-distinct-label obstruction to a graph-uniform linear comparator, the repeated-port serial-block formula, and the uniform-square calculation pass this independent review. No mathematical correction to those stated finite results was found. The inherited conditional positive augmented collision is a different experiment from the physical fourth deficit, and the new note preserves that distinction. The batch does not establish a reverse comparison on arbitrary cyclic graphs, critical cubic boxes, or the actual infinite critical source average. It neither supplies nor contradicts this unit's new bounded local-score/exterior-multiplicity covariance reduction.

This is independent reading and derivation of the finite mathematics and source normalizations. The peer's self-review label and reported executions are not used as a proof certificate. No peer file, remote ref, or previously frozen source-multiplicity artifact was modified. Only this review file was added.

## 1. Immutable reads and integrity checks

All five additions were fetched with the exact commit ref and read completely, including the proof, self-review, source/claim record, checker, and retained report. Paths in the table are relative to the peer unit.

| File | Fetched Git blob |
| --- | --- |
| `work/augmentation-relay-log-modulus.md` | `7b69316cce7613d82bfbf70275de342a055891c1` |
| `work/review-augmentation-relay-log-modulus.md` | `75d8d2bcd755f60ad06a3272254383b359846282` |
| `input/sources/augmentation-relay-log-modulus.json` | `3a764df3288cc004e24a683d820691694b8e93f9` |
| `checks/check_augmentation_relay.py` | `e6b54d4c81fcc1898ad1cd6df2e19056c3469927` |
| `output/augmentation-relay-checks.json` | `ad37f68468a68e87fec89a16cd38ee611fd8b23a` |

The [proof](https://github.com/TheorySwampland/ising-model/blob/eb6beb3e95d5fe825c30dff6e56e47ea1a2c9263/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmentation-relay-log-modulus.md) has SHA-256 `57c3974cd2ec0ee798e10ccfe026c42762be0dd76653d52ddfb310d63623c551`. The [checker](https://github.com/TheorySwampland/ising-model/blob/eb6beb3e95d5fe825c30dff6e56e47ea1a2c9263/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_augmentation_relay.py) has SHA-256 `894965c54bea848bc4936cd93e048e00d8866e5776b3de31ce39a4ea75ea8420`. Both match the source record; the checker hash also matches the retained output. Hashes were recomputed locally from the fetched UTF-8 bytes, and every fetched file also reproduced its reported Git blob hash using the canonical blob header.

Two relevant inputs were fetched at the parent commit, without updating peer files:

| Parent-commit input | Git blob | Scope read |
| --- | --- | --- |
| `work/source-cluster-collision.md` | `c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a` | Complete, including the finite/outer-box limit distinction |
| `checks/check_defect_controlled_hole_neutrality.py` | `3eea394a3bfd180b15b378042a25e55e97f763c1` | The model, spin/current partitions, source mixture, component extraction, and other definitions used by the new checker |

The latter's recomputed SHA-256 is `44a765d846599cca5ad663df4f6f37945be4004c7eb6a2b0f4c494638cd32dc6`, exactly the immutable oracle hash required by the new checker. Only hash verification was executed in this review. No concrete residual issue required rerunning the peer's raw-current checker, and no independent replay of its claimed 1,066 channel runs is asserted here.

The primary [Aizenman–Duminil-Copin source, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), was opened at equations (3.11)–(3.14) and Appendix A.2, (A.10)–(A.13). Those passages support the physical-current identity, the direction of the independent-augmentation comparison, and the one-/two-visit inputs. Their arguments there are finite-current arguments before the indicated limiting passage; the four-dimensional Gaussianity theorem is not imported. The source explicitly does not prove the suggested general visit-chain bound for more than two visits, and the new finite relay proof does not require one.

## 2. The three experiments are correctly separated

For a finite free zero-field pair ferromagnet, the physical fixed channel uses exactly \(\mu_{a\triangle b}\otimes\mu_{c\triangle d}\). With \(D_4=-U_4\), its probability is

\[
q_{ab\mid cd}
=P^{ab,cd}(a\leftrightarrow c)
=\frac{D_4(a,b,c,d)}{2G_{ab}G_{cd}},
\qquad G_{ab}G_{cd}>0.
\tag{R1}
\]

The two independent augmented clusters instead use

\[
C_1=C_a(n^{ab}+n^{0,1}),\qquad
C_2=C_c(n^{cd}+n^{0,2}),
\]

with all four currents independent. Their event is \(C_1\cap C_2\ne\varnothing\), not arbitrary connectivity in the uncolored union of all four currents. These events must remain distinct even when their sources or marked roots overlap. The peer defines them this way in both proof and checker.

The one-native/one-augmented experiment uses the odd-edge component of the first sourced current and an independently augmented second current. Equality of that event's probability with (R1) is established here only by the forest geometry. It should not be exported as an all-graph identity from this batch.

Repeated labels cancel in the parity boundary but not as marked roots. For example, if \(a=b\), the first current is sourceless and remains rooted at \(a\); the physical identity gives \(q_{aa\mid cd}=G_{ac}G_{ad}/G_{cd}\). If both pairs repeat, \(q_{aa\mid cc}=G_{ac}^2\). If two pairs have a common marked source, physical contact is automatic. These checks agree with the standard spin identities \(\sigma_a^2=1\) and with the explicit XOR boundary and retained root indices in the checker. Channels with \(G_{ab}G_{cd}=0\) are excluded before division and receive zero source-mixture weight.

## 3. Forest theorem and source normalization

On a positive-coupling tree, the parity subgraph of an \(ab\)-current is the unique path \(P_{ab}\), or the empty edge set with marked singleton root for \(a=b\). The parity constraint therefore factorizes over edges. The exact conditional zero probability on an even edge is \(1/\cosh K_e\). Summing a sourced and an independent vacuum count gives an off-path support probability

\[
p_e=1-\operatorname{sech}^2K_e=\tanh^2K_e.
\]

The same probability applies off both mandatory paths in the physical two-current union. If those paths meet, all three events have probability one. If they occupy different positive components, all three have probability zero. Otherwise their unique connecting corridor \(\Gamma\) gives

\[
q=\theta_{\rm na}=\prod_{e\in\Gamma}p_e.
\tag{R2}
\]

An independent derivation of the relay term is to reveal the first failed edge of the first augmented cluster along this corridor. If the first failure is edge \(j\), the second cluster must traverse the corridor suffix including edge \(j\). The probability is

\[
\left(\prod_{i<j}p_i\right)(1-p_j)
\left(\prod_{i\ge j}p_i\right)=q(1-p_j).
\]

These are disjoint first-failure events; complete left crossing contributes \(q\). Tree branches cannot create a second route to a remote contact, since such contact would already imply corridor contact at its tree projection. This proves, for arbitrary finite branching and unequal finite couplings,

\[
\theta_{\rm aa}=q\left(1+\sum_{e\in\Gamma}(1-p_e)\right),
\qquad q\le\theta_{\rm aa}\le q(1-\log q).
\tag{R3}
\]

The logarithmic estimate uses \(1-p\le-\log p\) only on the positive corridor. Zero-coupling disconnection is handled before logarithms.

For nonzero nonnegative source vectors \(w,v\), the probability of the ordered source pairs is exactly

\[
\frac{w_aw_bG_{ab}}{V_w}\,
\frac{v_cv_dG_{cd}}{V_v},\qquad
V_w=\sum_{a,b}w_aw_bG_{ab}>0.
\tag{R4}
\]

Multiplication of (R1) by (R4) cancels only its displayed pair correlations. The first Wick pairing sums to \(V_wV_v\), each cross pairing to \((E M_wM_v)^2\), and the four-spin term to \(E(M_w^2M_v^2)\). Thus its average is precisely the peer's mixed deficit

\[
\delta_{w,v}=\frac{V_wV_v+2(E M_wM_v)^2-E(M_w^2M_v^2)}{2V_wV_v}.
\]

The probability interpretation ensures \(0\le\delta\le1\). Since \(\varphi(q)=q(1-\log q)\) is concave on \([0,1]\), the required Jensen direction is \(E\varphi(q)\le\varphi(Eq)\). This proves the source-averaged bound with the original weights, including diagonal/repeated channels. Independently normalized endpoints proportional only to \(w\) would be a different experiment and are not used.

### The two asymptotic claims have different quantifiers

For any prescribed \(q_0\in(0,1)\), the \(m\)-edge corridor with \(p_e=q_0^{1/m}\) has exactly \(q=q_0\) and approaches \(\varphi(q_0)\). Every coupling is finite, but the couplings grow with \(m\). This proves optimality over all finite forests with unrestricted finite couplings. Single-site \(w\) and \(v\) at the two different ends give the same sharpness in the arbitrary-two-source class, through repeated pair marks. It says nothing about sharpness restricted to \(w=v\).

Separately, at any one fixed \(K>0\), labels \((0,m)\mid(2m,3m)\) on the length-\(3m\) free path are all distinct and all six pair distances are at least \(m\). Writing \(t=\tanh K\), independent bond spins give

\[
G_{0m}G_{2m,3m}=t^{2m},\qquad
E[\sigma_0\sigma_m\sigma_{2m}\sigma_{3m}]=t^{2m},
\]

while each cross Wick product equals \(t^{4m}\). Hence

\[
D_4=2t^{4m},\quad q=t^{2m},\quad
\frac{\theta_{\rm aa}}q=1+m(1-t^2)\longrightarrow\infty.
\tag{R5}
\]

Thus even a constant allowed to depend on this fixed \(K\) cannot compare all finite-graph fixed channels. Here \(q\) itself tends to zero, so it is not the fixed-\(q_0\) sharpness sequence above. A nearest-neighbor path embedded in \(\mathbb Z^3\), even with \(K=\beta_c\), carries a free-path Gibbs law and is not the full-lattice marginal. These examples do not disprove a constant comparator for one common diffuse source, nor any actual-critical-lattice comparison. The peer states these limitations correctly.

## 4. Repeated-port articulation composition

For a chain of blocks sharing only successive articulation ports, the repeated extreme source pairs leave all four global currents sourceless. A sourceless current restricts to a sourceless current on each block: the first block has even parity at all vertices except possibly its exit articulation, where the handshake identity also forces even parity; induction along the chain finishes the argument. This proves factorization of the raw weights and current partitions, hence independence of the block restrictions for each of the four currents. It uses both the articulation separation and the free graph boundary.

Likewise a current sourced at the two extreme ports restricts to a two-port sourced current in every block, so the corresponding correlation factors as a product of block correlations. Set \(q_j=G_{B_j}(v_{j-1},v_j)^2\), and let \(\eta_j\) denote contact of the two independent double-vacuum port clusters in that block.

If \(j\) is the first block that the left cluster fails to cross, the right cluster must cross all blocks strictly to its right to reach any left contact. Within block \(j\), contact together with left failure has probability \(\eta_j-q_j\): left success is a subset of contact because it reaches the right root itself. An external excursion cannot create another connection between two vertices of block \(j\), since the rest of this series graph does not connect its two ports. Therefore the block restriction used in this calculation is exactly the stated local one. Summing the disjoint cases yields

\[
Q=\prod_jq_j,\qquad
\Theta_{\rm aa}
=Q+\sum_j\left(\prod_{i<j}q_i\right)(\eta_j-q_j)
\left(\prod_{i>j}q_i\right)
=Q\left[1+\sum_j(\eta_j/q_j-1)\right].
\tag{R6}
\]

If some \(q_j=0\), the positive graph is disconnected between the extreme marks and both global probabilities are zero. This case precedes (R6). For positive \(q_j\), block inequalities \(\eta_j\le q_j(1-\log q_j)\) imply the same inequality with \(Q\) for the chain. No arbitrary source pairs inside blocks, nontrivial source mixture on those cyclic chains, overlapping cycles, or cubic-box factorization follows from this repeated-port proof.

## 5. Independent square derivation and polynomial checks

The square formulas can be checked without accepting the peer's symbolic enumerator as an oracle. Let \(z=t^2\). For one vacuum current, the two parity graphs have weights \(1\) and \(t^4=z^2\). A double-vacuum root cluster is the whole cycle whenever either parity is the cycle; when both are empty, its edge support is independent Bernoulli-\(z\). Thus for two independently augmented roots, the reduction to two independent Bernoulli square clusters requires all **four** parities to be empty, giving probability \((1+z^2)^{-4}\).

Here is a separate short computation of the Bernoulli contact probability. Label the opposite roots \(0,2\). For noncontact, the first cluster can only be \(\{0\}\), \(\{0,1\}\), \(\{0,3\}\), or \(\{0,1,3\}\). Their contributions, multiplied by the independent probability that the second cluster avoids that set, are respectively

\[
(1-z)^2(1-z^2)^2,\qquad
z(1-z)^3(1-z^2),\qquad
z(1-z)^3(1-z^2),\qquad
z^2(1-z)^4.
\]

The sum is \((1-z)^4(1+2z)^2\). Therefore

\[
T(z)=1-(1-z)^4(1+2z)^2
=6z^2-4z^3-9z^4+12z^5-4z^6
=z^2(3-2z)(2z^3-3z^2+2),
\tag{R7}
\]

which independently reproduces the peer's Bernoulli polynomial. The physical probability is

\[
q=G_{02}^2=\frac{4z^2}{(1+z^2)^2},\qquad
\eta=1-\frac{1-T(z)}{(1+z^2)^4}.
\tag{R8}
\]

Expanding the numerator in (R8) gives \(10z^2-4z^3-3z^4+12z^5+z^8\). This reproduces the stated factorization for \(R=\eta/q-1\). On clearing the common denominator \(4(1+z^2)^4\), the difference \((1-q)+(1-q)^2/2-R\) has numerator

\[
4z-9z^2-4z^3+24z^4-20z^5+10z^6-12z^7+8z^8-z^{10},
\]

which equals the stated \(z(1-z)^4(4+7z-2z^3-4z^4-z^5)\). On \([0,1]\), the bracket is at least four because \(2z^3+4z^4+z^5\le7z\). The first two terms of the positive series for \(-\log q\) give the upper bound for all finite positive square couplings. This establishes the stated cyclic calibration class after (R6), rather than just its three tested parameter values.

Finally direct numerator subtraction gives

\[
\eta-(2q-q^2)
=\frac{z^2(1-z)^4(z^2+4z+2)}{(1+z^2)^4}>0
\quad(0<z<1).
\tag{R9}
\]

An edge with the same port correlation is admissible and preserves \(q=G_{02}^2\), but has augmented contact \(2q-q^2\). Thus two-point data alone do not determine \(\eta\). At \(t=3/5\), the retained rational values differ by exactly \(740192256/15527402881\), consistent with (R9). This counterexample concerns the repeated-port physical and augmentation experiments being compared. It is not a proof that all spatial coarse graining fails, or that the logarithmic modulus fails for general cyclic graphs.

## 6. Checker audit and reason not to broaden testing

The inherited model validates \(t_e^2+s_e^2=1\), \(0\le t_e<1\), and \(s_e>0\). Its three current class weights are exactly \(1,(1-s_e)/s_e,t_e/s_e\), namely \(1,\cosh K_e-1,\sinh K_e\). These sum all even/odd multiplicities. Its independent spin sum uses \(\prod_e(1+t_e\sigma_i\sigma_j)\), and its vacuum current partition is checked against that spin partition with the full hyperbolic factors.

The new fixed-source oracle divides its boundary-restricted class masses by \(Z_0G_{ab}\). Augmentation then takes an independent normalized vacuum support law and records the marked component. Physical contact combines two normalized sourced support laws; augmented contact multiplies the two separately computed component laws and tests their set intersection. Averaging uses (R4). This is faithful to the finite experiments just reviewed and does not rely on a sum of truncated count arrays.

The all-forest loop handles the positive-edge graph, includes all ordered repeated pairs with positive correlations, and treats disconnected channels correctly. The cyclic graphs are evaluated through the raw current oracle before comparison to (R6). The checker uses coefficient arrays for four polynomial identities, including independent enumeration of the two Bernoulli masks for (R7). Its logarithmic certificate is stronger than the desired assertion: it bounds \(-\log x\) from below by range reduction and a positive truncated atanh series, then checks the upper contact bound against that smaller right side. No floating tolerance or upper approximation to the logarithm is substituted.

The retained report lists 1,066 feasible fixed channels, three square parameters, two cyclic series graphs, and the algebraic growing-path family. The reported `series_current_terms` field is populated from the final two-square oracle; it should be read as that oracle's counter, not an independently recomputed sum over every series example. This is a reporting-scope detail and does not alter a claimed inequality or the raw-law checks in the code.

No unresolved normalization or combinatorial discrepancy remained after this reading and the independent calculations in §5. Accordingly this review did not rerun, expand, or modify the peer checker. The completed hash checks certify which exact code and proof were reviewed; they are not a claim to have reproduced the retained execution output.

## 7. Conditional collision lower bound and actual-critical impact

The parent-commit collision note was also checked because the new batch invokes its lower bound. With the original same-source marked augmented law, let \(F=Gw\), \(V=E M_w^2\), \(A=\sum_{i\in I}F_i^4\), and \(B=\|(G_{ij}^2)_{i,j\in I}\|\). The one-/two-visit formulas give, for two independent augmented clusters and \(Z=|C_1\cap C_2\cap I|\),

\[
EZ=A/V^2,\qquad EZ^2\le4BA/V^2,
\qquad P(Z>0)\ge A/(4BV^2).
\tag{R10}
\]

The squaring in the second moment comes from independence of the two augmented clusters. It is not available by declaring the two physical sourced-current union components independent. The matrix step is an ordinary Rayleigh bound, and repeated spatial indices are retained.

For precision, choose \(w_N(x)=f(x/N)\) with one fixed nonnegative smooth compactly supported \(f\) bounded below on a macroscopic plateau, and take a fixed macroscopic observation region. Adequate fixed Schwartz decay can be used instead. Under the additional uniform two-sided actual-lattice envelope \(G(x)\asymp(1+|x|)^{-p}\), \(1<p<3/2\), one obtains \(F_x\gtrsim N^{3-p}\) on an order-\(N^3\) set, hence \(A\gtrsim N^{15-4p}\); a row-sum bound gives \(B\lesssim N^{3-2p}\); and \(V^2\lesssim N^{12-2p}\). These exponents balance in (R10), giving a positive constant lower bound. The power envelope, its exponent range, and a source profile with the required decay are premises, not consequences of the finite forest theorem. In particular the strict sub-bubble range does not silently include \(p=3/2\).

The parent-commit note preserves the correct order for the prescribed state: fix the source/observation scale, send an outer free box to infinity, and only then take the macroscopic source scale, or choose an equivalent diagonal outer-box sequence. The large outer box is not replaced by the small observation region. That distinction is necessary if (R10) is used with correlations of the actual critical free state.

A source-preserving comparison \(\Theta_{{\rm aa},N}\le\omega(\delta_N)\), with one uniform \(\omega(r)\to0\) as \(r\downarrow0\), would transfer a positive lower bound in (R10) to a positive lower bound on \(\delta_N\). A constant comparator is not necessary. The forest theorem supplies the logarithmic candidate in a precise calibration class; the repeated-port block theorem supplies it in another class. Neither supplies this comparison for the actual macroscopic cubic source experiment. Positive four-current contact alone remains a lower bound on an upper comparator of the physical deficit and cannot reverse the known inequality.

For this unit, the consequences are concrete but limited:

* An arbitrary-finite-graph, fixed-channel assertion \(\theta_{\rm aa}\le Cq\) should be rejected; the fixed-coupling path family is a valid obstruction with four distinct remote marks.
* A uniform vanishing modulus remains a possible transfer target. The same-source diffuse version is not excluded by the published sharpness examples.
* A block comparison must retain augmentation contact data such as \(\eta_j\), or prove another control of them. Matching only a port two-point function is insufficient.
* No native spatial-capacity lower bound, critical current path crossing hypothesis, or critical four-current-to-two-current transfer is proved by this batch. No Aizenman–Burchard dimension conclusion can be imported without its unproved hypotheses for the native path.

The current law in [our source-multiplicity response](../work/source-multiplicity-response.md) is \(\mu_\varnothing\otimes\mu_{uP}\). Its wired exterior count is an observable of that same total current, with a quantified nonroot-component discrepancy. It does not replace a graph by a two-point-matched effective edge and does not add two independent vacuum currents. Therefore the square example is consistent with our exact exterior identities, while the forest logarithmic bound cannot estimate our unresolved \(\operatorname{Cov}^{\varnothing,uP}(\Psi_e,\widehat K_W)\) without a new source-law argument. The root multiplicity/port-partition result explicitly excludes the extra-current operation relevant to \(\Theta_{\rm aa}\).

The original full-sequence field limit, its fixed pure-power normalization, all Schwartz mixed moments, non-Gaussianity, the full OS conjunction, and complete Möbius covariance remain unresolved. This refresh changes the list of defensible comparison mechanisms and finite counterchecks; it does not complete any of those model-specific obligations.
