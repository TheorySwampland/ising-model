# Independent review of the marked plane-contact argument

Reviewed 2026-10-07 by the old-unit/proof-audit investigator, unit Ising 3.3.3. The reviewed object is [markov-boundary-gluing.md](markov-boundary-gluing.md), with the following independently recomputed fingerprint.

| Frozen author object | Value |
|---|---|
| Bytes | 26074 |
| Lines | 425 |
| SHA256 | 7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772 |
| Git blob | 499fd5cf5f0b9a1518b6e23476145b1e9da40543 |

**Verdict: SG15–SG23a and their stated scope are accepted.** The proof gives polynomially many plane contacts with a fixed positive probability on a deterministic sequence of actual critical scales, uniformly in every permitted endpoint pair and every deterministic probability mixture of such pairs. The source denominator, the diagonal contribution to the second moment, and the outer-volume limit have all been retained. No revision of this frozen author object is required for these assertions.

I read the complete final manuscript to check how its two current laws and its projection claims are separated. This review certifies Section 4, equations SG15–SG23a, and the scope relevant to that section. The gluing identity, source expansion, and projection statements SG1–SG14, including SG4a–SG4b, have a separate reviewer; they are not independently certified by this review. Before the final manuscript was written, I also checked the author's scratch calculation and discussed its endpoint-weight and finite-volume quantifiers. That prior interaction is disclosed rather than represented as blind review.

## 1. Exact state and inputs

Every covariance sum below is taken in the one infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at its fixed critical inverse temperature. In the author's notation,

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f},
\qquad g(r)=G(re_1),\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z).
\tag{RC1}
\]

The proof uses the actual all-scale lower bound \(\chi_R\ge c_\chi R^{4/3}\), axial monotonicity, and both MMS comparisons

\[
g(\|z\|_1)\le G(z)\le g(\|z\|_\infty),
\qquad g(0)=1.
\tag{RC2}
\]

The original-unit susceptibility proof and its strict refinement were already audited in this continuation. I reopened the portions used here and the own-unit adoption in [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md), Section 1, and [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md), Section 2. Their original sources at the immutable checkpoint [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c) are:

| Original-unit source, relative to the repository root | Git blob | Use in this review |
|---|---|---|
| research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | The all-scale \(R^{4/3}\) bound and shell comparisons |
| research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Only the optional strict threshold improvement after SG23 |

Their underlying primary Duminil-Copin–Panis lower inequality is used through the already audited positive-quadratic spectral repair in the own-unit adoption. No positive spectral measure for an isolated off-axis cross matrix element is being added as a premise. The contact argument itself uses the resulting numerical susceptibility estimate, not that spectral construction again.

The current formulas were checked directly against [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition A.3, (A.10)–(A.11) and their finite proof](https://arxiv.org/html/1912.07973v4#A1.SS2). The critical current exhaustion uses the finite-source construction and absence of infinite positive-current paths recorded in that primary source's Section 3.2, footnote 3. These are applicable current facts in the specified model; no four-dimensional critical theorem or covariance power-law assumption is imported.

In particular, \(\Lambda_R\) in (RC1) is an observation region. It is not a replacement Gibbs domain with its own free-boundary covariance.

## 2. The record sequence exists with exactly the required exponent range

Fix one \(q\in(5/3,2)\). Suppose \((r+1)^qg(r)\) were bounded by a finite constant. The \(\ell^\infty\) shell in three dimensions has \(24r^2+2\) points for \(r\ge1\). Including the origin, (RC2) would give

\[
\chi_R\le C\sum_{r=0}^{R}(r+1)^{2-q}
\le C_q(R+1)^{3-q}.
\tag{RC3}
\]

Since \(3-q<4/3\), this contradicts the all-scale lower bound as the integer radius tends to infinity. The strict inequality \(q>5/3\) is essential for this particular contradiction; the manuscript does not include that endpoint.

Consequently there are increasing integer record locations \(n_j\to\infty\) at which

\[
(n_j+1)^qg(n_j)=\max_{0\le r\le n_j}(r+1)^qg(r).
\]

One may choose strictly increasing record heights. Set \(R_j=\lfloor n_j/16\rfloor\), discard repetitions and a finite initial segment, and put \(h_j=g(n_j)>0\). This produces a deterministic divergent sequence belonging to the actual covariance. It does not depend on a sampled current, an endpoint, or a source weight.

For \(0\le r\le n_j\), the exact record inequality is

\[
g(r)\le h_j\left(\frac{n_j+1}{r+1}\right)^q.
\tag{RC4}
\]

Write \(n_j=16R_j+s_j\), where \(0\le s_j\le15\). Then

\[
16R_j\le n_j,
\qquad
\frac{n_j+1}{R_j+1}\le16.
\tag{RC5}
\]

This exact upper ratio is the correct one after flooring. No unjustified equality \(n_j=16R_j\) is needed.

## 3. Both correlation sums use the same record height

Fix one of the retained radii and abbreviate \(R=R_j\), \(n=n_j\), \(h=h_j\). If \(z\in\Lambda_R\), then \(\|z\|_1\le3R\le n\). Axial monotonicity and the lower MMS comparison imply \(G(z)\ge h\). On the other hand, summing (RC4) over \(\ell^\infty\) shells and using (RC5) yields

\[
\begin{aligned}
(2R+1)^3h
&\le\chi_R\\
&\le C h(n+1)^q\sum_{r=0}^{R}(r+1)^{2-q}
\le C_q(R+1)^3h.
\end{aligned}
\tag{RC6}
\]

This proves SG18 with constants independent of \(j\). The three-dimensional sum needs only \(q<3\).

For the plane, the nonzero square shell of radius \(r\) contains \(8r\) points. The onsite contribution must be kept. Thus

\[
\begin{aligned}
\chi^{\rm pl}_{2R}
&=\sum_{\substack{z_1=0\\\|z\|_\infty\le2R}}G(z)\\
&\le C h(n+1)^q\sum_{r=0}^{2R}(r+1)^{1-q}\\
&\le C_qh(n+1)^q(2R+1)^{2-q}
\le C_q(R+1)^2h.
\end{aligned}
\tag{RC7}
\]

Here \(2R\le n\), so the record inequality is available on every summed radius. The estimate \(\sum_{r=0}^{2R}(r+1)^{1-q}\le C_q(2R+1)^{2-q}\) uses precisely \(q<2\). This is why the stronger susceptibility input matters for the plane argument: it permits a record exponent below the plane dimension. A bulk record calculation with an exponent above two would not give (RC7).

There is no omitted isolated \(+1\) in (RC7). In fact the \(r=0\) case of (RC4) says \(1\le h(n+1)^q\); with (RC5) and \(q<2\), the right side of (RC7) is already large enough to cover the diagonal. The proof does not assume an all-scale pointwise power envelope.

## 4. Endpoint geometry and the original current normalization

The source regions and observation plane are

\[
A_R^\pm=\pm3Re_1+\Lambda_R,
\qquad \Pi_R=\{0\}\times[-R,R]^2.
\]

For every \(x\in A_R^+\), \(y\in A_R^-\), and \(z\in\Pi_R\), the exact useful distance bounds are

\[
\begin{array}{c|cc}
\text{displacement}&\ell^\infty\text{ lower bound}&\ell^1\text{ upper bound}\\
\hline
x-z,\ y-z&2R&8R\\
x-y&4R&12R.
\end{array}
\tag{RC8}
\]

All upper bounds are at most \(n\). The lower MMS comparison gives \(G\ge h\) on each of these legs. The upper comparison, (RC4), and (RC5) give \(G\le C_qh\). This verifies SG20 with a single constant uniform in the entire pair of source boxes, including their boundaries. No smoothness or reflection relation between \(x\) and \(y\) is required.

Now work first in a finite free graph containing the specified points. Write \(G_\Gamma(a,b)\) for its covariance, and let \(P_\Gamma^{xy,\varnothing}\) be the product of the original source-current law and an independent original vacuum-current law. All connections are in the positive support of their **sum**. The switching identity gives

\[
P_\Gamma^{xy,\varnothing}(z\in C_x)
=\frac{G_\Gamma(x,z)G_\Gamma(z,y)}{G_\Gamma(x,y)}.
\tag{RC9}
\]

The denominator is the actual source-pair correlation. It is not an arbitrary normalizing constant, a product of separate one-source factors, or absent.

For completeness, the two-hit inequality can be recovered with the source labels kept consistent. Switch at \(z\) to obtain

\[
P_\Gamma^{xy,\varnothing}(z,v\in C_x)
=\frac{G_\Gamma(x,z)G_\Gamma(z,y)}{G_\Gamma(x,y)}
P_\Gamma^{xz,zy}(v\leftrightarrow z).
\tag{RC10}
\]

Let \(D\) be the total component of \(v\), and define

\[
r_{ab}(D)=\frac{G_{\Gamma\setminus D}(a,b)}{G_\Gamma(a,b)},
\]

setting the numerator to zero if one of its distinct endpoints is deleted. GKS gives \(0\le r_{ab}\le1\). On the event \(z\notin D\), closed-component factorization gives

\[
\begin{aligned}
&P_\Gamma^{xz,\varnothing}(z\notin D)
-P_\Gamma^{xz,zy}(z\notin D)\\
&\quad=E_\Gamma^{xz,\varnothing}
  [\mathbf1_{\{z\notin D\}}(1-r_{zy}(D))]\\
&\quad=E_\Gamma^{\varnothing,\varnothing}
  [\mathbf1_{\{z\notin D\}}(1-r_{zy}(D))r_{xz}(D)]\\
&\quad\le E_\Gamma^{\varnothing,\varnothing}
  [\mathbf1_{\{z\notin D\}}(1-r_{zy}(D))]\\
&\quad=P_\Gamma^{\varnothing,\varnothing}(z\notin D)
-P_\Gamma^{\varnothing,zy}(z\notin D).
\end{aligned}
\tag{RC11}
\]

For example, in the first source law, \(z\notin D\) also puts \(x\) outside \(D\); otherwise the pair-source component would be split. The zero convention handles the corresponding source placement after replacing that law by the vacuum law. This is why component factorization applies to the displayed restricted functions.

Rearrange (RC11) to bound the probability in (RC10) by

\[
P_\Gamma^{xz,\varnothing}(v\leftrightarrow z)
+P_\Gamma^{\varnothing,zy}(v\leftrightarrow z)
-P_\Gamma^{\varnothing,\varnothing}(v\leftrightarrow z).
\]

Drop the last nonnegative subtracted probability and apply (RC9) to the first two. The result is

\[
P_\Gamma^{xy,\varnothing}(z,v\in C_x)
\le
\frac{
G_\Gamma(x,z)G_\Gamma(z,v)G_\Gamma(v,y)
+G_\Gamma(x,v)G_\Gamma(v,z)G_\Gamma(z,y)}
{G_\Gamma(x,y)}.
\tag{RC12}
\]

This reproduces the dimension-independent finite identity/inequality actually used in SG21. It needs no general bound for three or more marked points. When \(z=v\), its right side is twice the one-hit probability because \(G_\Gamma(z,z)=1\), so the same upper bound holds. None of the plane markers coincides with a source at the retained positive radii.

The manuscript's earlier positive gluing expansion SG9 has a single-current mixture. That is a different law from \(P^{xy,\varnothing}\) here. The added vacuum current is indispensable to the formulas just verified; this review does not remove it.

## 5. Moment estimates and Paley–Zygmund

In the prescribed infinite law, set

\[
M_R=|C_x\cap\Pi_R|,
\qquad s_R=(R+1)^2h.
\]

Using (RC8) in (RC9), each one-hit probability lies between \(c_qh\) and \(C_qh\). Since \(|\Pi_R|=(2R+1)^2\),

\[
c_qs_R\le E^{xy,\varnothing}M_R\le C_qs_R.
\tag{RC13}
\]

Each summand of the second moment is bounded by \(C_qhG(z-v)\), by (RC12) and the same endpoint bounds. For fixed \(z\in\Pi_R\), the differences \(z-v\) lie in the plane square of radius \(2R\). Consequently (RC7) implies

\[
\begin{aligned}
E^{xy,\varnothing}M_R^2
&\le C_qh\sum_{z,v\in\Pi_R}G(z-v)\\
&\le C_qh\,|\Pi_R|\,\chi^{\rm pl}_{2R}
\le C_qs_R^2.
\end{aligned}
\tag{RC14}
\]

This sum includes every ordered diagonal pair. The hit indicators have not been treated as independent. Both moments concern the same actual source-normalized product law and the same record height.

By (RC6), \(\chi_R/(R+1)\asymp_q s_R\). Choose a fixed \(c_1>0\) so that \(c_1\chi_R/(R+1)\le\tfrac12 E M_R\) at every retained radius and for every allowed endpoint pair. Paley–Zygmund, (RC13), and (RC14) then give a fixed \(c_2>0\) with

\[
\boxed{
P^{xy,\varnothing}\!\left(
M_{R_j}\ge c_1\frac{\chi_{R_j}}{R_j+1}\right)\ge c_2.
}
\tag{RC15}
\]

For instance, if the lower mean constant is \(b_q\) and the second-moment constant is \(B_q\), the Paley–Zygmund probability is at least \(b_q^2/(4B_q)\). All constants depend only on the fixed model and chosen \(q\), not on \(j,x,y\).

The actual lower bound on \(\chi_R\) makes the threshold at least \(cR_j^{1/3}\). The independently established strict \(\chi_R/R^{4/3}\to\infty\) makes the ratio of this threshold to \(R_j^{1/3}\) diverge. That optional statement is an all-scale susceptibility consequence evaluated on this subsequence; it does not supply a definite larger power in the frozen manuscript.

## 6. Arbitrary deterministic nonnegative endpoint weights

The bound (RC15) is pointwise and uniform in \((x,y)\in A_R^+\times A_R^-\). It therefore survives averaging against any deterministic probability on this finite set. In particular, take any real nonnegative arrays \(w^+,w^-\) on the respective boxes, each not identically zero. Every \(G(x-y)\) in the denominator of SG23a is strictly positive, so

\[
Z_w=\sum_{u\in A_R^+}\sum_{v\in A_R^-}
w_u^+w_v^-G(u-v)
\]

is finite and strictly positive. The coefficients

\[
q_{xy}=w_x^+w_y^-G(x-y)/Z_w
\tag{RC16}
\]

are consequently a probability distribution, exactly as stated. Averaging the left side of (RC15) yields at least \(c_2\sum q_{xy}=c_2\).

No cancellation of the source denominator is needed in this step, and it must not be used to change the sampled law. The weights may depend on \(R\), be rough, concentrate on one source pair, or have arbitrarily small total mass before normalization. The constants remain the same. They need not be smooth samples or reflected copies. Current-adaptive weights, signed weights, and support outside the displayed boxes are not covered by this formulation. The theorem also does not replace these one-point-per-side sources by arbitrary growing multisource sectors.

## 7. Outer-volume passage for the global component event

This passage merits a separate check because merely knowing local weak convergence of currents would not, on its own, transfer a lower bound for an unrestricted connection event.

First fix \(R_j\), the endpoint pair, and the finite plane patch. All infinite correlations on the finitely many source-plane legs and the source-pair denominator are positive. In sufficiently large finite free boxes, convergence of these correlations gives a lower bound by one half of each infinite value, while GKS gives the corresponding upper bound by the infinite value. The finite one-hit identity then proves the lower mean bound uniformly in every sufficiently large box. The finite two-hit inequality, the lower bound on its source denominator, and \(G_\Gamma(z,v)\le G(z-v)\) prove the second-moment upper bound in the same boxes. Thus the finite Paley–Zygmund constant is uniform once this fixed collection of correlations has been approximated.

No finite-box version of MMS with the infinite translation-invariant \(g\) is asserted. MMS is used only to estimate the infinite values to which these finitely many finite correlations are compared. At fixed \(R\) there are only finitely many endpoint pairs, so a common sufficiently large box threshold could also be chosen for them all. No bound on that threshold as a function of \(R\) is claimed or needed.

Now use the prescribed local weak limit of the full integer-current pair. At criticality its fixed-source total component \(C_x\) is almost surely finite. A finite closed-component record is determined by finitely many edge counts: positive internal edges give the component, and zero counts on all edges leaving it close the record. Such records are legitimate finite cylinder events in the full count space.

More explicitly, for a fixed large cutoff \(L\), the event \(F_L=\{C_x\subset\Lambda_L\}\) and its intersection with the contact event in (RC15) are determined by the finite set of edges in and leaving \(\Lambda_L\). Their probabilities converge under free-box exhaustion. Almost sure component finiteness implies \(P(F_L)\to1\) as \(L\to\infty\). For large \(L\), convergence also makes \(P_\Gamma(F_L)\) arbitrarily close to one for all sufficiently large \(\Gamma\). Truncating the contact event to \(F_L\), taking the outer-volume limit, and then letting \(L\to\infty\) proves convergence of its full probability. Hence the finite lower bound passes to (RC15).

This argument retains both the zero boundary counts and the order of limits. It does not infer continuity of a global component event from its being an increasing union of path events. It also does not assume a box size comparable to \(R\), interchange the increasing record scale with a fixed finite domain, or impose a current-count cutoff. After obtaining the infinite statement separately at each record radius, all constants in (RC15) are the uniform constants already verified in Sections 3–5.

## 8. What is obstructed, and what remains unproved

Let \(\nu_j\) be the law of the actual contact set \(C_x\cap\Pi_{R_j}\), or its deterministic endpoint mixture. If another law \(\widetilde\nu_j\) on plane subsets is supported on sets with at most \(K_j=o(\log R_j)\) points, then for all sufficiently large \(j\) the event

\[
\left\{|D|\ge c_1\chi_{R_j}/(R_j+1)\right\}
\]

has \(\nu_j\)-probability at least \(c_2\) and \(\widetilde\nu_j\)-probability zero. Therefore \(\operatorname{TV}(\nu_j,\widetilde\nu_j)\ge c_2\). The same obstruction applies to a larger record that literally retains every such contact, by projecting to its contact set. This is a precise meaning of the manuscript's failure of approximation by uniformly few retained contacts.

The positive probability is fixed; it need not tend to one. The radii are the selected deterministic record radii, with no density or bounded-gap conclusion. A component may contain vacuum paths attached to the source component. Removing components disjoint from the sources does not remove those attached paths. There is no assertion about the component of the single sourced current alone.

Contact vertices have not been proved to equal the parity source set induced by conditioning on a plane or deleting a random domain. The result therefore supplies neither a large conditional-source theorem nor an estimate of the signed residual \(U_X-PV\). It permits more selective backbone or first-entry records, integration over many contacts, and other compressed descriptions; their approximation properties require their own analysis.

In particular, this theorem does not prove the strong plane-projection approximation, existence or sufficiency of a macroscopic trace, Gaussian exclusion, a positive normalized fourth cumulant, a fixed-power field limit, or special conformal covariance. Its contribution is an actual critical plane-contact estimate obtained from the stronger available susceptibility and a two-hit current calculation, with its two-current law and every scale quantifier explicit. The elementary record method and the primary switching formulas retain their stated provenance.

The later proposed endpoint-record improvement is not part of the frozen object identified above and is not silently included in this verdict. It can be proved and reviewed in a separate corollary with its additional bubble input stated. No simulation, enumeration of truncated currents, or automated proof checker was used. The argument was recalculated analytically; byte and Git-blob fingerprints were recomputed from the actual file. This review is the only file written for this assigned review task. The author object, other units, and all indices were left unchanged.
