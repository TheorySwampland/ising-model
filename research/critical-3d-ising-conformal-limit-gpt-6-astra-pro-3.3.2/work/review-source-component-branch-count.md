# Independent review of original-source induced branch counts

Research batch 26, **Ising 3.3.2**. This is the non-author mathematical review of \(\mathrm{BN1}\)–\(\mathrm{BN26}\), including \(\mathrm{BN16a}\), in work/source-component-branch-count.md. The author's theorem and this review concern the original sourced-plus-vacuum component law. Neither establishes a positive fourth-defect amplitude or the original conformal-limit proposition.

**Verdict:** the final statements and proofs are accepted in their stated scope. I independently reconstructed the finite normalization, activity-to-clock connection, refined Laplace error, negative moments, singleton atom, complete-component total-variation passage, all-real-scale conclusions, and the fixed-scale infinite-mean consequence. One required wording refinement was made before freezing: lower-tail tightness away from zero gives a fraction depending on the prescribed confidence tolerance, not one fixed fraction whose probability necessarily tends to one. The final §7 states that quantifier explicitly. No unresolved mathematical repair remains in the reviewed manuscript.

## 1. Exact object and reading scope

The final manuscript read and checked has:

| Object | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| Own work/source-component-branch-count.md | 22109 / 333 | 8d8b55c2dc58ed024139a6fde7c8dda5c6e926387068d0ae9b00f1627d3a50be | 11e8ee9ddaf392f50a941578ab65c5f25ada32b5 |
| 3.3.5 work/accepted-interaction-response.md | 21556 / 482 | 284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38 | a47a6371f109c67a4e20d37ed7e4e600166f5905 |
| Original unit work/white-source-occupation.md | 18206 / 360 | 546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f | 61fdeddfa35fc7f014c18f5e737ce4c904ee103a |
| Own retained work/weighted-clock-source-mass.md | 19452 / 331 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | 00033e30d872de8bd93b3873be65ddfb92379d20 |

The two external repository sources were read at fixed ref 1ceed41df13de010e0050c2f52e16c7a84474de0. Their raw UTF-8 bytes were independently recovered from the supplied GitHub response objects and verified against the reported Git blobs. Local source copies used for this review are post26-review-source-accepted-interaction.md and post26-review-source-screen.md, outside every peer unit.

The complete AI1–AI39 manuscript and its source/limitation discussion were read. The detailed independent finite reconstruction below covers AI2 and AI11–AI29; its law identity, AI3 occupation identity, and AI31–AI39 accepted-budget scope were also checked. Reading the whole file does not mean that all earlier sources cited by AI have been freshly re-audited. In particular the critical-temperature IP certificate, its finite return-walk computation, and the primary FSS proof are credited upstream inputs, not computations or full source proofs rerun by this reviewer.

For the screen source, the fresh reading is the complete unconditional “A free-graph current screen” section, equations (7)–(11). Its other occupation and white-tangent sections are outside this review. For WC, I reconstructed §§1–2 and read §4 completely, including WC16–WC21; the deletion-history claims of §3 are not needed for BN and are not a new theorem adopted by this review. I also read the retained own review-critical-bubble-hardy-input.md to check that critical bubble divergence was already among this unit's adopted actual-model inputs.

For the added infinite-mean assertion I independently opened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): model definitions (1.1)–(1.3), the critical sharp-length statement, Theorem 1.3 and its displayed derivation, and the complete Theorem 1.8 proof (1.35)–(1.41). This verifies the unconditional critical bubble conclusion needed here. The earlier full own adoption supplies the repaired gradient input behind Theorem 1.3; this review does not claim a new full audit of the primary reflected-current proof in Section 2.

## 2. Finite law, normalization and the low-branch input

All finite graphs have maximum degree at most six, uniform coupling \(\beta\), and \(0<\tanh\beta\le q=13/50\). There is no regular-degree assumption at an outer boundary. A nonnegative nonzero source has \(V=w^TG_Hw>0\), \(W>0\), \(m>0\). With
\[
\mathsf S=V/(mW),\qquad e=\sum_xw_x^2/V,
\]
the exact identity \(e\mathsf S=\sum w^2/(mW)\le1\) is correct. Both quantities and the endpoint law are unchanged under \(w\mapsto cw\).

Multiplying AI's root weight \(w_xF_x/V\) by its conditional partner weight \(w_yG_H(x,y)/F_x\) gives exactly \(w_xw_yG_H(x,y)/V\). This is WC2. Conditional currents have boundaries \(x\triangle y,\varnothing\), so the diagonal \(x=y\) means two vacuum currents with a retained marked root. Nothing removes attached vacuum edges or conditions on a thin component. The induced branch variable counts vertices of degree at least three in \(H[K]\); it does not count occupied-current branch vertices. AI6 uses the same lower-case letter for a different edge-boundary quantity, and the BN manuscript correctly disambiguates this.

I reconstructed the finite proof of the AI2 input. For a connected spanning total current on \(n\) vertices with \(M\) labelled edge units, the incidence rank is \(n-1\), giving \(2^{M-n+1}\) valid two-color assignments for a prescribed first-current boundary. The factor in AI14 is consequently \(2^{-(n-1)}\). The spanning-tree majorant sums positive odd tree occupations by \(\sinh(2\beta)\), bounds positive even occupations by the same number, and sums the other \(g\) edges by \(e^{2\beta g}\). This yields AI15 with \((\sinh\beta\cosh\beta)^{n-1}\).

On the exact outer graph, retaining even crossing currents gives the boundary factor \(\cosh(\beta)^{b_{\partial}}\), where \(b_{\partial}=\sum_{v\in K}d_H(v)-2|E(H[K])|\). Combining the squared partition-ratio bound with AI15 gives precisely
\[
Q_H(K)\le\frac{(1-t^2)^2}{V}
\Big(\sum_{z\in K}w_z\Big)^2
\tau(H[K])(1-t)^{-2g}\,
t^{n-1}\prod_{z\in K}(1-t^2)^{d_H(z)-2},
\quad t=\tanh\beta.
\]
There is no replacement of actual degrees by six. For an isolated vertex the outside factor cancels its negative degree exponent.

The nonbacktracking rooted-tree recursion has linear coefficient at most
\(\lambda=5q(1-q^2)^4<1\). For \(d\ge2\), its degree ratio is \(d(1-t^2)/(d-1)>1\), and \(5t(1-t^2)^4\) increases on the prescribed interval. The higher offspring term is controlled by the fixed extra branch weight \(\zeta\) and the stated finite supersolution \(B_*\). Allowing repeated distant embedding vertices enlarges a nonnegative sum; it is not interpreted as a current law. The root has six rather than five possible slots and only changes its finite constant.

The elementary graph identities \(g\le2B(K)+1\) and \(\tau\le {n-1+g\choose g}\) include a pure cycle. A deterministically chosen rooted spanning tree has at most \(B(K)+1\) vertices with two or more children. The chosen \(\varepsilon\) absorbs the cycle and low-branch counting factors into the strict tree margin. Different vertex sets cannot produce the same embedded tree, so the map introduces no unaccounted multiplicity. Finally
\[
\Big(\sum_{z\in K}w_z\Big)^2\le |K|\sum_{z\in K}w_z^2
\]
permits arbitrary source averaging. This recovers \(E_Q[e^{c_0|K|};\mathcal A]\le C_0e\), with constants independent of graph and source. Decreasing \(\varepsilon\) preserves this inequality. It implies both \(P(\mathcal A)\le Ce\) and \(E[|K|;\mathcal A]\le Ce\); it does not imply an upper bound for the unrestricted size mean.

## 3. Weighted clocks, lower tail and the refined Laplace error

The WC input was checked from its clearing identity. A separate pair of vacuum currents is cleared by independent site clocks. Revealing complete cleared records leaves the original double-vacuum conditional law on the induced remainder. For an arrival at \(z\), the expected observing-variance decrement is \(F_A(z)^2\). Hence the derivative of the mean remaining variance is \(-E\sum_z\rho_zF_A(z)^2\). The weighted Cauchy inequality
\[
V_A^2\le\Big(\sum_{w_z>0}w_z^2/\rho_z\Big)
              \sum_z\rho_zF_A(z)^2
\]
and Jensen give the scalar reciprocal bound. Taking \(\rho=w\) and using the exact complete-record clearing factorization proves
\[
E_Qe^{-tM_w/(m\mathsf S)}\le(1+t)^{-1}.
\]
Its optimized exponential-Markov bound is \(P(M_w/(m\mathsf S)\le a)\le ae^{1-a}\), \(0<a\le1\). The auxiliary clearing process has not been identified with the sourced deletion process; only its exact law identity is used.

On \(\mathcal A^c\),
\[
b>\varepsilon|K|\ge(\varepsilon/m)M_w.
\]
Thus \(\{b\le\varepsilon a\mathsf S\}\) lies in \(\mathcal A\cup\{M_w/(m\mathsf S)\le a\}\), proving BN8 with the correct \(m\).

For BN9, subtract the mass exponential from the branch exponential. The difference is nonpositive on \(\mathcal A^c\); on \(\mathcal A\) its positive part is at most
\[
1-e^{-tM_w/(m\mathsf S)}
\le\min(1,t|K|/\mathsf S).
\]
The two separately proved bounds on \(P(\mathcal A)\) and \(E[|K|;\mathcal A]\) give \(Ce\min(1,t/\mathsf S)\). Constants can be enlarged once to cover the minimum of the two estimates. This proves the displayed bound at every \(t\ge0\), including its zero endpoint. No differentiation of a constant-error comparison is required.

The occupation identity \(Q(z\in K)=F_z^2/V\) gives
\[
EM_w=V^{-1}\sum_z w_zF_z^2\ge V/W=m\mathsf S.
\]
Subtracting the mass on \(\mathcal A\), bounded by \(mE[|K|;\mathcal A]\), proves \(Eb\ge\varepsilon(\mathsf S-Ce)\). This is an extended lower bound after infinite-volume passage; the later BN26 correctly gives a stronger, infinite expectation for the critical full Gaussian law.

## 4. Mellin estimates and the logarithmic strengthening

Write \(A=\varepsilon\mathsf S\). The identity
\[
E(A/(1+b))^r
=\Gamma(r)^{-1}\int_0^\infty
t^{r-1}e^{-t/A}Ee^{-tb/A}\,dt
\]
is an exact nonnegative integral representation. For \(0<r<1\), dropping \(e^{-t/A}\) in the comparison's main term yields \(\Gamma(1-r)\). The weaker uniform error \(Ce\) contributes \(CeA^r\). There is no missing power of \(\varepsilon\) or \(\Gamma(r)\). If \(\mathsf S\ge1\), \(e\le1/\mathsf S\) makes that error uniformly bounded; if \(\mathsf S<1\), the original variable \(\mathsf S/(1+b)\le\mathsf S\) gives the needed separate elementary bound.

For \(r>1\), \(1/(1+t)\le1/t\) makes the main integral at most \(A^{r-1}/(r-1)\). The error is at most \(C\mathsf S^{r-1}\) after rescaling back by \(\varepsilon^{-r}\). At \(r=1\), splitting the integral at 1 and \(A\vee1\) gives \(C\log(2+\mathsf S)\). The argument supplies no matching logarithmic lower bound and no bounded endpoint theorem.

BN16 follows from \(\log^+u\le u^r/r\). For the added BN16a, put \(Z=M_w/(m\mathsf S)>0\). The deterministic upper bound \(Z\le W/(m\mathsf S)\) controls \(\log^+Z\); the WC fractional negative moment controls \(\log^-Z\), also after removing the Gaussian source cutoff. Therefore Jensen is legitimate:
\[
E\log Z\ge-r^{-1}\log EZ^{-r}
\ge-r^{-1}\log\Gamma(1-r)\longrightarrow-\gamma_{\rm E}.
\]
The derivative has the stated sign because
\(\log\Gamma(1-r)=\gamma_{\rm E}r+O(r^2)\).
On \(\mathcal A^c\) one has \(1+b\ge\varepsilon M_w/m\); on \(\mathcal A\), \(\log(\varepsilon M_w/m)\le\log^+(\varepsilon|K|)\). Thus the claimed pointwise inequality is valid even when its uncorrected logarithm is negative. The correction has expectation at most \(Ce\). This proves
\[
E\log(1+b)\ge\log(\varepsilon\mathsf S)-\gamma_{\rm E}-Ce.
\]
Only the left-side positive logarithm may have infinite expectation. No undefined difference of two infinite expectations is used.

## 5. Singleton normalization and the necessary shift

For \(K=\{x\}\) both endpoints must equal \(x\). Their endpoint weight is \(w_x^2/V\), since \(G_H(x,x)=1\). Each vacuum current has all incident occupations zero exactly with probability \(Z_{H\setminus x}/Z_H\), using the current-normalized partition function. Independence squares this ratio and yields BN17. Isolating one normalized spin contributes the factor one, not two; in particular there is no hidden factor four in the double-current probability.

Removing the incident couplings gives
\[
e^{-\beta d_H(x)}\le Z_{H\setminus x}/Z_H\le1.
\]
The lower estimate follows by bounding the restored Boltzmann factor by \(e^{\beta d_H(x)}\). The upper estimate follows from the positive-current subseries. Since \(\beta\le\operatorname{arctanh}(q)\) and \(d_H(x)\le6\), squaring yields the stated universal lower factor \(e^{-12\operatorname{arctanh}(q)}\).

Singletons have zero induced branches; all zero-branch components are in \(\mathcal A\). Hence \(c_*e\le Q(|K|=1)\le Q(b=0)\le Ce\). This gives an actual zero atom, not a defect of a bound. Removing \(+1\) from any negative moment makes it infinite. Letting \(t\to\infty\) also rules out eliminating the Laplace comparison's error uniformly in \(t\).

## 6. Full-component passage, in the stated order

This is a substantive global passage. Local current convergence alone would not suffice to control \(\mathcal A\).

Fix real \(N\), then finite source cutoff \(L\), and exhaust true free outer boxes \(H\). The unconditional screen (7)–(11) applies also to equal source endpoints. Its proof keeps the inside cube fixed, uses the exact component/background partition ratio to make hitting mass increase under exterior additions, and compares to the common torus before taking the infinite-state correlation limit. No white-tangent condition enters that section.

For fixed \(N,L\), multiplying its pair inequality by the original endpoint source factors gives the BN20 escape bound \(C_{N,L}/R\), on a sufficiently large outer-box tail. The positive denominator is the current finite experiment's \(V_{N,L,H}\), which tends to \(V_{N,L}>0\). The reflected distances are of order \(R\), so the infrared decay applies. Uniformity in \(N,L\) is neither needed nor asserted.

For a fixed finite vertex set \(D\) and fixed marked endpoints, the event \(K=D\) is determined by the finitely many internal and incident crossing-edge counts. Finite-dimensional convergence of these discrete counts passes the event probability. The fixed finite endpoint mixture also converges. For every fixed localization box, there are only finitely many possible vertex subsets. The screen puts arbitrarily high probability on such a finite family, uniformly in the outer-box tail. Convergent atoms plus this tightness imply total variation on the countable space of finite vertex sets, with total mass one. This also proves that the prescribed infinite finite-pair component is finite almost surely. For each such set the induced graph eventually agrees exactly with \(\mathbb Z^3[D]\).

Accordingly every bounded function of the complete finite component passes, including the low-branch, singleton and zero-branch indicators. For \(e^{c_0|K|}1_{\mathcal A}\), cap the function first, pass the cap by total variation, and then increase the cap. This gives the one-sided exponential bound without claiming convergence of the unbounded expectation.

Next, at the same fixed \(N\), remove \(L\). The truncated endpoint distribution is exactly the full distribution conditioned on both endpoints in the cutoff. Its total-variation distance is \(1-V_{N,L}/V_N\). Mixing each with the same fixed-pair infinite-current kernel cannot increase total variation. The resulting complete-component law is therefore the same canonical full-source law used by WC. Positivity and \(G\le1\) ensure \(0<V_N\le W_N^2<\infty\).

The bad-class event now no longer depends on the cutoff. Bounded truncations again pass its exponential estimate. The deterministic inequality
\[
\sup_K|M_{w_N}(K)-M_{w_{N,L}}(K)|
\le\sum_{x\notin\Lambda_L}w_N(x)\to0
\]
passes the bounded source-mass Laplace functions together with their convergent normalizers. Then the finite proof is rerun in the established infinite law. This is the correct way to obtain BN8 and all moments: direct passage of a moving integer threshold \(\varepsilon a\mathsf S_{N,L,H}\) is not needed and could fail at an atom.

The one-point occupation identity also passes at each fixed site through bounded component indicators and the convergent potentials; summing it afterwards is justified by Tonelli. No infinite adaptive history, uniform mean convergence, or moving-\(N\) current limit is asserted.

## 7. Actual Gaussian scales, the moment threshold, and infinite means

For the complete original Gaussian source, \(m=1\), \(W_N\asymp N^3\), and the retained WC17 comparison gives \(\mathsf S_N\asymp\chi_{\lfloor N\rfloor}\). The adopted strict all-real susceptibility growth implies \(\mathsf S_N/N^{4/3}\to\infty\). Thus \(e_N\le1/\mathsf S_N=o(N^{-4/3})\). This is not a statement that a susceptibility exponent exists.

The exact cancellation
\[
e_N\mathsf S_N=W_{2,N}/W_N
\]
and elementary Gaussian Riemann sums give the limit \(2^{-3/2}\) for arbitrary real \(N\to\infty\). It follows that the zero atom and the whole low-branch-density class have probability comparable to \(1/\mathsf S_N\), not merely an upper bound of that order.

For \(0<r<1\), the error \(Ce_N(\varepsilon\mathsf S_N)^r\) vanishes, proving BN24 with the exact \(\Gamma(1-r)\) comparison constant. For \(r>1\), keeping the zero atom contributes at least \(c\mathsf S_N^{r-1}\); BN15 is the matching upper bound. At \(r=1\) the zero atom supplies only a constant lower bound, consistent with the stated unresolved interval up to \(C\log(2+\mathsf S_N)\).

The critical bubble input is unconditional for this nearest-neighbor free state. A finite bubble assumption bounds the denominator in DCP (1.13) by \(Cn^{3/2}\); its resulting axial lower bound and the MMS shell comparison contradict summability. This is a previously established covariance theorem, not a Gaussianization hypothesis.

For every fixed \(N\ge1\), occupation and Tonelli now give
\[
E|K|=V_N^{-1}\sum_zF_N(z)^2=\infty,
\]
because \(F_N(z)\ge G_c(z)\). The contribution \(E[|K|;\mathcal A]\) is finite by the already passed AI exponential estimate. On the complementary event \(b>\varepsilon|K|\), so \(Eb=\infty\). This proves BN26 directly in the constructed infinite law. The almost sure finiteness of \(K\) is fully compatible with both infinite means. Neither implies failure of tightness as \(N\) varies, and no such claim is made.

## 8. Quantifiers, accepted-pair scope and remaining gap

The exact lower tail implies
\[
\lim_{a\downarrow0}\limsup_{N\to\infty}
Q_N\{b/\mathsf S_N\le a\}=0.
\]
Equivalently, for each confidence tolerance \(\eta>0\) there is a sufficiently small fixed fraction \(c_\eta>0\) with the final manuscript's lower probability bound. The earlier informal phrase “a positive susceptibility fraction with high probability” was insufficiently explicit about this dependence. The corrected §7 does not claim one fixed fraction with probability tending to one.

The accepted-budget consequences preserve the source law and all comparison factors. Replacing AI's displayed weaker rate by \(o(N^{-4/3})\) is justified for its \(e_N\) error. Under a density comparison the \(D_\rho\) factor remains; for heat roots the prescribed \(t^{-3/2}/b_N(t)\) remains and requires the stated fixed-time bounded-factor regime. AI34's unweighted two-step history still contains the original \(\delta_N\) term. One-component control is not transferred without those qualifications to the second component under a surviving-domain law.

The new estimates supply no location, occupied-current branch count, contact count, capacity, or positive surviving-pair fourth response. Infinite first moments in the original one-component law do not force two independent or sequential components to overlap with a uniformly positive accepted effect. The dense-pair interaction difference, positive fourth amplitude, fixed pure-power normalization, full field-law limit, boundary posterior recovery, signed GS12 estimate and full conformal/OS conclusion remain unresolved.

No numerical experiment was used for this review. Metadata hashing verifies byte identity only. Other units and all earlier frozen batches were read-only; this review was written solely as the authorized scratch artifact.
