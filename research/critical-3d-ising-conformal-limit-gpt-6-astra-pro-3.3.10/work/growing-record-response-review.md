# Independent full review of growing real spin records

**Unit / batch:** Ising 3.3.10 / 12, 2026-10-11 UTC.  
**Reviewer:** /root/history_stress.  
**Author:** /root.  
**Reviewed final author freeze:** Git blob
4a0cb8a80504093e6bb0c1df4fa40bee01e5cc23,
27,243 bytes, 653 lines, GR1--GR33.  
**Earlier freeze also read completely:** Git blob
eab6ffb404d38789c19759eaf0456dc81fa5fca8,
23,312 bytes, 568 lines, GR1--GR30.  
**Verdict:** PASS for the entire final manuscript, under its
displayed premises. No mathematical correction is required.

The review concerns
[growing-record-response.md](growing-record-response.md), including
its probability-budget extension and all source and role statements.
I did not supply a GR proof step before either freeze. My separately
authored HS graphical estimates are not assumptions of GR, and this
review does not count as independent verification of HS. The FT author
is correctly credited as an input contributor and for the earlier
tightness warning, rather than counted as GR's independent reviewer.

The first version was read in full, then the complete added Section 8
and revised Section 9 were read in the second version. A byte comparison
confirmed that the prefix through Section 7, containing GR1--GR30,
is unchanged. Both exact scratch checkpoints were preserved.
That comparison establishes what was read; the proofs below, rather
than file checks or an existing PASS label, establish the verdict.

## 1. Actual input reading and proof scope

The repository guide and the complete owned ENTRY, input/problem and
input/README had already been read in this same research assignment.
The remote guide used was blob
0f0b092d419aeb62b1cccce22a8c66929b38e05a at the batch baseline
36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. AGENTS2 was not read.

| Input | Actual reading for this review | Git blob |
|---|---|---|
| GR main | Complete first 568-line freeze; complete new and revised sections of the 653-line freeze; unchanged earlier body verified | 4a0cb8a80504093e6bb0c1df4fa40bee01e5cc23 |
| GR handoff | Complete first and revised handoffs | The revised handoff identifies both author freezes |
| FT main | All 474 lines, including FT1--FT26 and its status/source paragraphs | b52e925e3718722b8a1c44ae222972a261cca463 |
| moment-transfer | All 250 lines, including the complete finite switching, pairing, absolute sums and M16 exponential-moment derivation | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e |
| deletion-stability-response | Lines 1--540, covering the entire operative DS1--DS30 chain, finite FK construction, weighted coloring, free limit and Hilbert coupling | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 |
| ward-matching-response | Lines 1--170 reread, including complete WM2--WM7 translated-box and attachment proof; lines 1--240 were already read for HS | e1ae97ef5265ca174a2da040232b3f767c233050 |
| source-exterior-response | The complete 670-line manuscript had been read for HS; lines 455--635 reread here, covering EX24--EX28 and the exact fresh/fallback law | 47926f3cab0b801b346a5d53af03e1f469566a99 |

I also directly opened the primary
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3).
The actual read includes its finite-graph and extended-field setup,
Theorem 1.1, the complete Section 2 proof and Lemma 2.1
(printed pages 4--9), and the Corollary 1.3 proof on page 10.
The adopted theorem is (1.3), not a critical spatial-mixing result.
I checked the induction, nonnegative mixture coefficients and the
final elementary comparison in Lemma 2.1. No result about a critical
exponent, RFIM decay or a Griffiths--Simon extension is imported.

The finite DS FK identities were reconstructed from the displayed
edge expansion and conditional probabilities. Their original
historical source papers were not newly reread. The broader
non-Gaussian, stress and field-limit claims of the old source chains
are not assumptions of this review.

## 2. Original meshes, downward laws, and the actual spin filtration

GR1 is precisely one fixed positive bump's second-moment bound on
the supplied mesh set. The definition does not provide unsampled
meshes or prove the proposed normalization. The deterministic
comparison law at each mesh is free, zero field, and differs from
the original critical NN couplings on finitely many edges.
Every graph fiber later used in Section 4 belongs to this same
class. Its finite support may grow with the mesh; a merely finite
numerical dose is not being used to introduce a different
infinite-support Gibbs construction.

The point-evaluation envelope in DS25 is bounded by a constant
times \((1+|z|^2)^{-m/2}\). Since \(m>3\), its box-supremum sum is
finite. DS26 therefore defines the Hilbert field by an absolutely
convergent series for every spin configuration at each fixed mesh.
Expanding its square and using \(0\le G_K\le G\), followed by M9,
gives the uniform Hilbert second moment in GR4.
WM5--WM7 applied to the same envelope give \(h_a(u)\le C_Hq_a\).
No translation invariance of the modified law is assumed.

For the finite pinning step in FT1, set the external field equal
to the previous mixed pins and change only the new pin \(u\).
The disjointness of these pin sets meets DSS's extended-field
condition. Spin reversal in the original zero-field graph gives
the upper influence \(2G_K(x,u)\).
The finite monotone coupling then bounds a Lipschitz Hilbert-field
mean difference by \(2\operatorname{Lip}(F)h_a(u)\).
This uses the original graph's zero-field correlations, uniformly
in the earlier mixed pinning pattern.

At a binary query branch with conditional probability \(p\), the
Doob increment has conditional variance
\(p(1-p)(M^+-M^-)^2\). Thus the factor four in the squared
influence is canceled by \(p(1-p)\le1/4\). Orthogonality gives
GR6 with coefficient one in front of the displayed actual budget.

For an adaptive policy, conditioning on the independent seed and
earlier transcript imposes exactly the observed pins. The next site
is predictable and supplies no extra spin information. The stopping
indicator at step \(i\) is measurable before that query.
The stopped martingale is bounded in \(L^2\) by the original
observable's \(L^2\) norm, so increasing the cutoff gives FT15.
Repeated queries have zero increments. The precise attachment
budget may be finite when the expected query count is infinite.
None of these statements applies to a seed which already contains
unrevealed-spin or current-selected information.

The passage to the free state fixes the mesh and each finite pinning
pattern first. Finite energy gives positive limiting pattern
probabilities, while the deterministic absolute field tails pass
conditional means and their squares. The later mesh or growing-record
limits are not exchanged with this initial outer-box operation.

## 3. The weighted compact embedding is valid

The test-space inclusion
\(H_{3,m+1}\hookrightarrow H_{2,m}\) has norm at most one,
because every derivative and weight appearing in the weaker test
norm is dominated by a term in the stronger norm.
On each fixed ball, a bounded sequence in the former is bounded
in ordinary \(H^3\). Restriction and local Rellich compactness give
a subsequence converging in \(H^2\) there.

Outside a ball of radius \(R\), its weighted \(H^2_m\) square is
at most \((1+R^2)^{-1}\) times the stronger norm square.
For differences of two bounded sequence elements the same bound
holds with a uniform constant. A diagonal subsequence on integer
balls is therefore Cauchy in the global \(H_{2,m}\) norm.
The common smooth compactly supported core gives density.

The adjoint injection \(J:E_0\to E\) is compact and has norm at
most one. The image of a closed Hilbert ball is also closed:
if images converge, weak compactness gives a subsequence of the
preimages with weak limit inside the original ball; compactness
of \(J\) identifies the strong image limit with that weak limit's
image. Hence \(C_L\) in GR8 is genuinely compact.

Markov's inequality and GR4 give the stated \(C_0/L^2\) tail.
Every bounded Schwartz set has uniformly bounded weighted test
norm, and Schwartz functions contain the dense common core.
This proves the continuous injective embeddings into the strong
Schwartz dual. No compactness of an infinite-dimensional norm
ball in \(E_0\) is presumed.

## 4. Measurable bounded-Lipschitz kernels and the finite net

The seed space, finite stopped transcripts, and separable Hilbert
field space are standard Borel. Thus the conditional kernel used
in GR9 exists. On a fixed countable dense subset of \(E\), the
bounded 1-Lipschitz constraints define a compact metrizable set
of restrictions. Every such restriction extends uniquely.
A countable dense family in this set approximates any member
pointwise on the dense set, hence pointwise on all of \(E\) by
the common Lipschitz bound.

Bounded convergence applies separately to any two probability
laws. Therefore the BL distance equals a countable supremum;
its value on a random conditional kernel is measurable.
This is sufficient for every later expectation and does not
assume a uniformly measurable optimizer.

On the compact \(C_L\), boundedness and equicontinuity give a
finite uniform net. Representatives can be chosen from the
original BL class. The same \(C_L\), hence the same finite
cardinality \(N(L,\eta)\), works for all meshes and graph fibers.
For one representative the conditional fluctuation has squared
mean at most \(\varepsilon_a\). The maximum over the finite net
is bounded in mean by the square root of the sum of these
squared means.

Approximating one test on \(C_L\) costs at most \(2\eta\) after
the two probability integrations. Outside \(C_L\), each
difference is bounded by two, giving the two tail terms in
GR10. Their expectations sum to at most \(4C_0/L^2\).
This independently recovers GR11 with its displayed constants.
Keeping \(L,\eta\) fixed during the mesh limit and then changing
them proves GR12. No entropy rate for the infinite-dimensional
metric is claimed.

For jointly measurable record-dependent tests, the conditional
kernel identity and the pointwise BL supremum give GR13.
With both marginal limits assumed in a fixed Polish record
space and \(E\), this same uniform bound applies to bounded
Lipschitz functions of the product. Product marginal laws
converge weakly, which proves the stated independence conclusion.
The argument does not provide either marginal convergence.

## 5. The fresh graph term retains the correct marginal

Within one graph fiber, GR11 compares the conditional kernel
with that fiber's unconditioned field law. Averaging its finite
net uses Jensen's inequality and the common compact tail.
One must still compare the fiber law with the original law.

The operative DS construction is valid for a real Hilbert space.
On nested FK partitions the anchor probability \(w_i/W\) preserves
independent uniform signs in both marginals. Its conditional square
is bounded by
\((W-w_i)^2+\sum_{j\ne i}w_j^2\); averaging gives exactly
\(W^2-\sum_iw_i^2\). DS12 then identifies the variance deficit.
DS9 pays the actual downward coupling interpolation, including
zero-coupling endpoints. Absolute Hilbert field tails pass the
fixed-mesh free outer limit.

The second marginal of each such coupling is the same original
free state. Applying \(J\), then \(W_1\le W_2\), proves the last
term of GR14. Countable graph labels require no inconsistent
choice of a new reference marginal. The stronger sufficient
condition after GR15 follows directly by Cauchy--Schwarz.

EX25 is an independently sampled free graph state with an
explicit original-state fallback. Its displayed mass and
deleted-edge dose match GR14. Neither the source insertion
nor its current posterior has been converted to a positive
spin probability law. The graph term cannot be dropped for
nonlinear observables merely because all linear spin means vanish.

## 6. The fixed-polynomial logarithmic rate

The finite pairing bound, \(G_K\le G\), and zero-field odd-moment
vanishing imply the exponential bound GR16 at precisely the
original meshes. A union bound over coordinates gives GR17.
Repeated source labels in the moment expansion are allowed by
M12--M15. Absolute fixed-mesh summability justifies every
exponential and polynomial passage.

For a polynomial of fixed degree \(s\), differentiating
\(P(x)\chi(x/R)\) gives a Lipschitz norm at most
\(C_P(1+R)^{s-1}\) for \(R\ge1\). The cutoff derivative brings
a factor \(R^{-1}\) and is supported where \(\|x\|\le2R\).
This includes a nonzero constant term and the case \(s=1\).
The fixed evaluation map from \(E_0\) is continuous with the
displayed square-sum bound on the test norms.

The fourth moment of \(P(X_a)\) is uniformly bounded by the
fixed higher field moments. Hölder and GR17 then give
\[
 \|P(X_a)-P_R(X_a)\|_2
 \le (E|P(X_a)|^4)^{1/4}
              \Pr(\|X_a\|>R)^{1/4}\le C_Pe^{-cR^2}.
\]
Conditional expectation is an \(L^2\) contraction; centering
costs no more than the factor two used in GR19.
Taking \(R\) a sufficiently large multiple of
\(\sqrt{\log(e/\varepsilon_a)}\) proves GR20.
The logarithm has exponent \((s-1)/2\), so degree one has no
logarithmic loss. Zero budget and constant polynomials are
handled separately and correctly.

For the proposed power and expected \(O(a^{-1})\) queries,
\(\varepsilon_a=O(a^{2\Delta-1})\); the same cutoff argument
gives GR21. All degrees and tests remain fixed. This is not
a statement uniform in degree or a raw stress expansion.

## 7. Importance sampling uses the actual spins

The site distribution in GR22 is independent of the entire
spin configuration. Conditional on that configuration,
the summands in GR23 are independent copies even when
some sampled sites coincide. Their common mean is exactly
\(X_a\). Write \(\boldsymbol f_x=(f_1(ax),\ldots,f_d(ax))\).
Their conditional vector-variance calculation is
\[
 E[\|\widehat X_a-X_a\|^2\mid\sigma]
 =\frac1n\left[
 b_a^2L_a\sum_{\rho_a(x)>0}
       \frac{\|\boldsymbol f_x\|^2}{\rho_a(x)}
                  -\|X_a\|^2\right]
 \le \frac{b_a^2L_a^2}{n}.
\]
The last inequality uses
\(\|\boldsymbol f_x\|^2\le\rho_a(x)^2\).
Unit macroscopic cube counting gives \(L_a\le C a^{-3}\),
and therefore GR24 with no assumption on the spin law.
For one coordinate, the displayed sum equals \(L_a\);
this gives the exact scalar identity GR26.

If \(L_a=0\), every sampled field coordinate is identically
zero and the sampler is not defined or needed. Otherwise
only positive-weight sites occur. Including sampled sites
and their actual answers in the record makes the estimator
record-measurable. Orthogonal projection in vector \(L^2\)
then proves GR25.

The upper prediction bound for small \(nq_a^2\) requires
the original M0 and actual Ising record theorem. The
reconstruction upper bound for large \(nq_a^2\) does not.
The variance decomposition GR27 needs a separate positive
lower variance premise to conclude nontrivial detection.
GR28 is a separation of asymptotic regimes, not a sharp
threshold theorem or a claim about every large-query policy.

## 8. The total-variation obstruction is exact

At a fixed mesh, a smooth bump isolating one lattice site
recovers its spin from the field by division by \(b_a\).
That bump belongs to \(H_1\), so the recovery map is a
Borel field functional. A deterministic finite record
therefore partitions the field law into disjoint Borel
fibers of masses \(p_\eta\).

On fiber \(\eta\), the conditional field law has total
variation distance \(1-p_\eta\) from the full law. In the
joint record/field space the record values are themselves
disjoint, so the distances add with weights \(p_\eta\).
Equivalently, the event that record and field agree has
probability one in the actual joint law and
\(\sum_\eta p_\eta^2\) in the product law. This recovers
both equalities in GR29 with the convention stated there.

For a downward NN Gibbs state the single-site local field
has magnitude at most \(6\beta_c\). The conditional spin
probabilities therefore lie in the given finite-energy
interval with \(p_*=(1+e^{12\beta_c})^{-1}\).
The tower property preserves it under partial conditioning.
The chain rule gives the displayed upper bound on every
pattern mass, and \(\sum_\eta p_\eta^2\le\max_\eta p_\eta\)
proves GR30. One spin has distance exactly one half by
spin reversal. This is an example inside the actual model.

These mesh-dependent recovery tests have no common
Lipschitz bound in the fixed weak Hilbert topology for
the proposed scaling. Thus the obstruction is compatible
with GR12 and is not being used to deny its conclusion.

## 9. The probability-budget extension GR31--GR33

This addition was received after the first freeze and checked
independently before the final verdict. The next query cost is
predictable. Checking completion first, then stopping before a
strict budget excess, is a legitimate spin-only stopped policy.
Its accumulated cost is at most \(\delta\), and it stops almost
surely because the original policy does.

Let \(\mathcal F\) be the full-record sigma field and
\(\mathcal G\subset\mathcal F\) that of the stopped transcript.
The budget-halt event \(A\) belongs to \(\mathcal G\), since the
record explicitly includes the flag. The threshold rule gives
\(A=\{V_a>\delta\}\), including paths whose total cost equals
\(\delta\). On \(A^c\), the stopped record recovers the full
record. Hence the restrictions of \(\mathcal F,\mathcal G\)
to \(A^c\) coincide.

For a bounded measurable field test \(F\), it follows that
\[
 \mathbf1_{A^c}E[F(\Phi_a)\mid\mathcal F]
   =\mathbf1_{A^c}E[F(\Phi_a)\mid\mathcal G].
\]
For instance the left side is \(\mathcal G\)-measurable by
the record recovery property and has the defining conditional
integrals of the right side. Using a countable determining
class makes the equality one between the two conditional
probability kernels outside a single null set on \(A^c\).
It is not asserted on the halt event.

Applying GR11 to the stopped policy costs
\(\sqrt{N(L,\eta)\delta}+2\eta+4C_0/L^2\).
The BL distance is at most two on \(A\), proving GR31.
At fixed \(L,\eta,\delta\), convergence in probability
makes the exceptional probability vanish. Taking
\(\delta\downarrow0\) before changing the fixed net yields
the stated weak-law conclusion. No uniform integrability
of the original path budget is needed.

Within a fresh graph fiber, the same stopped bound and
compact set are uniform. Comparing its unconditioned
law to the original costs no more than either the DS
coupling bound or two. This is exactly the minimum in
GR32. Under GR33 the bounded graph-cost integrand tends
to zero in probability, hence in mean. No graph mean
or source likelihood is discarded.

The fixed-label corollary explicitly assumes deterministic
finite envelopes \(D^\gamma,N^\gamma\) independent of
the mesh, as well as a fixed graph-label probability law.
For each such label the bounds
\(q_a^2D_a^\gamma\le q_a^2D^\gamma\) and
\(V_a\le C_H^2q_a^2N^\gamma\) vanish. Bounded convergence
of their indicator probabilities over the fixed label law
proves the corollary with no first moments.
Merely saying that each meshwise count is finite, without
these envelopes, would not suffice; GR states the stronger
and correct condition.

The extension supplies no quantitative polynomial estimate
under probability convergence alone. It also does not prove
that the full EX history has total mass one, or pay
mesh-dependent macroscopic source histories. These limits
are explicit in the text.

## 10. Final verdict and remaining boundaries

All GR1--GR33 formulas, their probability experiments,
exceptional cases, and limit orders pass this independent
review. No change to the mathematical body is requested.
The only clerical correction noticed is in the revised
handoff: its old sentence locating source scopes in
Section 8 should point to Section 9 after the insertion.
This does not affect a proof.

The GR author may record an author readback of this review;
that readback is not another independent vote. I did not
edit the author's main manuscript or handoff. No simulation,
finite-model enumeration, old checker replay or formal test
was used to establish these arguments.

M0, an effective nonzero fixed-power normalization, the
original full-mesh field limit and its uniqueness,
non-Gaussianity, a local stress with a common nonzero Ward
amplitude, and the full SCT covariance problem remain open.
The present PASS does not alter that status.
