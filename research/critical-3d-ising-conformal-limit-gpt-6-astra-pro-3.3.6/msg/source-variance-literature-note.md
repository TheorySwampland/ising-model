# Targeted source-variance literature audit

Unit: Ising 3.3.6. Researcher: endpoint-bridge lane. Source audit: 2026-10-08 UTC. This is a short, targeted literature window and a subsequent requested normalization check. It supplies no new variance comparison theorem and does not count the already adopted current-color coupling as another contribution.

## Question and outcome

The question was whether a primary source already proves a bound of the form
\[
\operatorname{Var}_\mu f\le C_{\rm cmp}\delta
\quad\text{or}\quad
\operatorname{Var}_\mu m\le C_{\rm cmp}\delta
\]
for the actual Ising allocation densities, or a comparison with the original double-current intersection experiment that yields such a bound. Here the notation is exactly that of [the physical source theorem](../work/query-bridge.md): two independent original spin replicas, their overlap allocation law \(\mu\), nonnegative weights \(w\), \(X=\sum_xw_x\sigma_x\), \(C=\langle X^2\rangle\), and
\[
\delta=\frac{3C^2-\langle X^4\rangle}{2C^2},\qquad
m=(f+g)/2.
\]
The original source weights, repeated marks, and normalization are part of the target. A statement for vacuum currents alone, unweighted marks, or a different conditional susceptibility would need a separate transfer argument.

**No additional comparison of this form was located in this window.** This is a search result, not evidence that such a theorem does not exist. The terminology is not standardized, the search engines had coverage gaps, and this was not a systematic survey of all duplication, correlation-inequality, or random-current literature.

The relevant coupling found by the search is already credited and used in [the current-color source manuscript](../work/current-color-source.md). The canonical external input is Hansen, Jiang and Klausen, [A General Coupling for Ising Models and Beyond, arXiv:2506.10765v2](https://arxiv.org/abs/2506.10765v2), revised 5 August 2026; see Proposition 2.1 in its PDF / Proposition 3 in the [HTML conversion](https://arxiv.org/html/2506.10765v2), and Appendix B.2. The initial search found v1; the needed statement and proof were then checked in v2. The finite connected-graph statement includes source sets and complete-component coloring. Disconnected feasible graphs can be treated component by component. This note does not re-prove or re-claim the unit's specialization to the densities \(f,g,m\).

The older planar coupling in Duminil-Copin, Lis and Qian, [Conformal invariance of double random currents I, arXiv:2107.12985v3](https://arxiv.org/html/2107.12985v3), Corollary 3.3 and its proof, was also read. It identifies vacuum double-current component colors with the XOR spin law in its planar master coupling. It does not supply the variance comparison sought here.

## Requested single-current to FK source check

**Confirmed exact in finite volume.** Let \(G=(V,E)\) be a finite free zero-field ferromagnet, let \(K_e>0\) absorb inverse temperature, and let \(A\) be a feasible even source set. Draw a single integer current \(n\) at couplings \(K\) with \(\partial n=A\), and an independent edge family
\[
\zeta_e\sim\operatorname{Bernoulli}(1-e^{-K_e}).
\]
Then
\[
\operatorname{supp}(n)\cup\zeta
\ \stackrel{\rm law}{=}\ 
\phi_{G,p,2}^{\rm free}(\,\cdot\mid\mathcal F_A),
\qquad p_e=1-e^{-2K_e}.
\tag{S1}
\]
Here \(\mathcal F_A\) means that every complete open component, including isolated vertices, contains an even number of vertices of \(A\). The conditioning is automatic for \(A=\varnothing\). For \(A=\{x\}\triangle\{y\}\) with distinct marks it is \(x\leftrightarrow y\); repeated marks give \(A=\varnothing\).

The direct primary reference is Aizenman, Duminil-Copin, Tassion and Warzel, *Emergent Planarity in two-dimensional Ising Models with finite-range Interactions*: [author-hosted PDF dated 5 March 2018](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), Section 3.2, the construction immediately before Theorem 3.2 and the theorem's third marginal. These formulas are on printed page 14; the proof continues on page 15. The theorem concerns arbitrary finite graphs despite the paper's two-dimensional main application. The construction, statement, and proof were read; the page containing the coupling was also inspected as a PDF image.

For a fixed newer source, HJK v2, equation (4), gives the trace law as the source high-temperature graph at \(t_e=\tanh K_e\), union independent Bernoulli edges of probability \(1-\operatorname{sech}K_e\). Its HTML Proposition B.32(b), the following total-probability identity, and Section B.3 identify the union with Bernoulli \(t_e\) as FK conditioned on \(\mathcal F_A\). The edgewise parameter check is
\[
1-e^{-K_e}\operatorname{sech}K_e=\tanh K_e.
\tag{S2}
\]
Thus the extra Bernoulli family in (S1) is independent of the full single current, with the probability stated there.

### Original normalizers

Use integer-current sums
\[
\mathcal Z_A(K)=
\sum_{\partial n=A}\prod_{e\in E}\frac{K_e^{n_e}}{n_e!}.
\]
Proposition 3.1, equation (3.6), of the same ADTW source gives the FK source-event probability. In these conventions the normalized identity is
\[
\phi_{G,p,2}^{\rm free}(\mathcal F_A)
=\langle\sigma_A\rangle_{G,K}
=\frac{\mathcal Z_A(K)}{\mathcal Z_\varnothing(K)},
\tag{S3}
\]
and consequently
\[
\frac{d\operatorname{Law}(\operatorname{supp}n\cup\zeta)}
{d\phi_{G,p,2}^{\rm free}}(\omega)
=\frac{\mathcal Z_\varnothing(K)}{\mathcal Z_A(K)}
\mathbf1_{\mathcal F_A}(\omega).
\tag{S4}
\]
There is one spin correlation in this denominator, not its square. With the FK partition sum defined using weights \(2^{k(\omega)}\prod_ep_e^{\omega_e}(1-p_e)^{1-\omega_e}\), the matching partition functions are
\[
Z_{\rm FK}(p,2)
=2^{|V|}e^{-\sum_eK_e}\mathcal Z_\varnothing(K).
\tag{S5}
\]
This last equality follows directly by summing the Edwards-Sokal weights and \(Z_{\rm spin}(K)=2^{|V|}\mathcal Z_\varnothing(K)\). It records the convention rather than introducing a further theorem.

This source audit establishes (S1)--(S5) only. It does not assert a complete-source information bound, a component-completion result, an infinite-volume transfer, or a new comparison of current and FK marked clusters. Those are separate questions in the ongoing research.

## Reproducible short search record

The initial targeted search used these queries, with only primary sources adopted:

1. `Ising "conditional variance" "random current"`
2. `Ising overlap "fourth cumulant" variance replica`
3. `Ising "duplicate" "susceptibility" Ginibre` (arXiv domain)
4. `Ising "overlap" "random currents" "coupling"` (arXiv domain)
5. `Ising "conditional" "four-point" "variance" random current` (arXiv domain)
6. `"double random current" "XOR" Ising coupling`
7. `"random current" "conditional variance" Ising Hutchcroft`
8. `"XOR-Ising" "variance" "fourth"`
9. `"Ising" "conditional susceptibility" variance`

Queries 3--5 returned no results from the lower-cost search engine and were not treated as exhaustive. Stronger-engine queries supplied the HJK and planar sources above. The conditional-variance hit in Hutchcroft, [Continuity of the Ising phase transition on nonamenable groups, arXiv:2007.15625v1](https://arxiv.org/html/2007.15625v1), led to Lemma 3.4 about a martingale's increment variance. It did not match the actual allocation-source quantity, so no further inference was made from that hit.

After the separate request for (S1), the additional query `"Emergent planarity" "Theorem 3.2" Ising` located the author-hosted primary PDF. HJK v2 equation (4), Proposition B.32, and its proof were then matched to that original statement and to (S3). No numerical tests or tree rechecks were added during this literature window.
