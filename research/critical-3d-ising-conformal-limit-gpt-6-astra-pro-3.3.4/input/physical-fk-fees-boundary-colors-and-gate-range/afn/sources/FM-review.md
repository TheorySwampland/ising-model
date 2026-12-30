# Complete independent review of physical FK/current mass separation

Reviewer: **/root**, Ising 3.3.2, batch 104, 2026-10-12 UTC.

**Accepted at the stated scope, with no remaining mandatory correction.**
The full [canonical manuscript](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/physical-fk-source-mass-separation.md),
FM1–FM29, every passage to infinite volume and full Gaussian sources, and
the source/limitation section were read. Its SHA256 is
`282fae9d7fc898458afc7af975b749fb6f3075e5059483e76e4dfa5c17292a3a`,
Git blob `a567f491a43e178a5c53923f9dcf73ee7111d78e`.

The author is `survey_middle`. Root assigned the broad question of extracting
original cluster geometry from the magnetic modulus and later suggested the
editorial correction “approaches criticality from below,” rather than
asserting monotonicity of a scale-dependent normalization. Root did not
derive FM8–FM29 or participate in their construction before reviewing the
complete frozen draft. The final graph hypothesis explicitly says
nearest-neighbor subgraph of Z^3; this clarifies the native comparison in
FM7 without changing any formula. Root checked that final correction.
Root's authorship of the earlier EFNR input is
disclosed; this is a review of the new composition, not a second independent
review of EFNR itself. The final canonical contains the same FM formulas as
the frozen author draft.

## 1. Physical laws and the finite magnetic comparison

The ordinary FK root experiment and the source-pair experiment are normalized
correctly. With \(P_w\) choosing a root with probability \(w_x/W\),
\(E_{P_w}S=C/W=\lambda\); the pair law has density
\(w_xw_y\mathbf1_{x\leftrightarrow y}/C\). Hiding the second mark indeed
size-biases the root mass by \(S/\lambda\). Coincident ordered marks and
isolated vertices are present. A marked component has positive source mass
even when the profile vanishes at other sites.

The physical positive-field density is the cosh product in FM5 with its
actual partition normalizer. The reviewer directly read MC1–MC12 in
3.3.9's `work/magnetic-cluster.md` at the pinned baseline, including the
single-edge odds argument for stochastic domination and the direction of
MC9. Summing the increasing cluster observable gives the lower magnetic
bound in FM6. The upper bound \(M_w(h)\le Wm_c(h)\) needs the stated
\(0\le w_x\le1\) and native couplings at most \(\beta_c\); it follows by
GKS field/coupling comparison and a plus-boundary upper limit. It would not
be valid for unrestricted weights with the same field argument.

Dividing this pair of bounds by \(W\) gives FM7 under exactly the root law
used in FM2. It makes no unproved upper comparison after freezing clusters.

## 2. Lower tail, inverse moment, and removal of the bias

For \(T>0\), \(ET=1\), concavity gives
\(T\mathbf1_{T\le L}\le(L/\tanh L)\tanh T\). The elementary inequality
\(\tanh t\ge t/(1+t)\) is equivalent to \(e^{2t}\ge1+2t\).
Thus
\[
 E\sqrt T
 \le\sqrt{E[T/(1+T)]\,E(1+T)}\le\sqrt{2m}.
\]
Since \(dQ=T\,dP\), this is precisely the inverse-half-moment statement
under the size-biased law. The two bounds in FM9 therefore have the correct
normalizer and direction. Repeating the same calculation for \(hS\), whose
mean is \(h\lambda\), gives the general parameter formula FM10.

The mark-hidden FK density is \(\rho=\sum_D S_D^2/C\).
Conditional on the ordinary FK graph, the original spin source is a sum of
independent fair cluster signs. Conditional Jensen and the ordinary fourth
moment give \(E\rho^2\le EX^4/C^2\le3\). Consequently
\[
 Q(S>L\lambda)
 \le E[\rho\mathbf1_{S_{\max}>L\lambda}]
 \le\sqrt{3\,\phi_0(S_{\max}>L\lambda)}.
\]
This proves FM12 with its positive part and coefficient \(1/3\). The FK
probability is the unweighted physical law. No favorable conditioning is
discarded without its density cost.

## 3. The joint experiment preserves the original double current

The one-visit switching identity FM14 is the usual source switch, including
\(x=y\), when it reads \(P^{\varnothing,\varnothing}(x\leftrightarrow z)
=G(x,z)^2\). Contracting first over the unchanged original marks gives
\[
 EA=C^{-1}\sum_z w_zF_z^2\le\sup_zF_z,
\]
because \(\sum_z w_zF_z=C\). All terms are nonnegative.

The Bernoulli augmentation uses **only** the sourced current, with parameter
\(1-e^{-J_e}\). The independent vacuum current is retained in the experiment
and in \(A\). The reviewer checked the stated parity summation directly:
the closed-edge weight is \(e^{-J}\), while the summed open weights for
either parity are \(\sinh J\). The number of compatible parity subgraphs
is \(2^{|E(\omega)|-|V|+k(\omega)}\), giving the ordinary FK factor
\(2^{k(\omega)}\prod_{e\text{ open}}(e^{2J_e}-1)\), up to a common
constant. Source compatibility has probability \(G(x,y)\).

Positive even multiplicities are included in the support. The resulting
conditional FK law is \(\phi_0(\cdot\mid x\leftrightarrow y)\), with the
empty condition for a repeated mark. Its pair-marked marginal is therefore
FM3. This is also the finite coupling credited in F4 of 3.3.6's
`work/current-fk-completion.md`, which the reviewer read directly. It is
distinct from that source's later colored two-replica FK construction.

Under this single joint law, the union bound and Markov estimate give
\[
 P(A\ge\eta S)\le Lm/\tanh L+K/(\eta L).
\]
Choosing \(L=\sqrt{K/(\eta m)}\ge1\) proves FM18, including its constant.
The argument requires no independence between \(A\) and \(S\). It makes no
false containment claim for the vacuum current or the entire double-current
support inside the ordinary FK graph.

## 4. Critical full-source limit and its dependency boundary

The Gaussian envelope FM20 uses its correctly distinguished normalizers
\(F_R(0)\) and \(C_R/W_R\). Root directly read LC12 and its explanation in
3.3.6's `work/batch15-relative-deficit-capture.md`. The lower convolution
bound can also be checked by pairing \(x\) and \(-x\) in the Gaussian
convolution: their factor is a cosh at least one. The bound on \(\sup F_R\)
uses the nonnegative spectral measure and Gaussian multiplier. The lattice
Gaussian sums give one positive \(\vartheta_0\) for all real \(R\ge1\).
Thus \(K=1/\vartheta_0\) is fixed and no critical exponent is used.

Critical susceptibility divergence makes \(F_R(0)\to\infty\) by monotone
convergence, and the envelope makes \(\lambda_R\to\infty\). The primary
Aizenman–Duminil-Copin–Sidoravicius author PDF, introductory field limit,
Theorem 1.2 and Corollaries 1.4–1.5, was directly reopened to check critical
magnetic continuity for this reflection-positive three-dimensional model.
Its discussion also records subcritical susceptibility finiteness and
divergence at criticality. No rate or new audit of the paper's entire proof
is claimed. Its physical-field convention differs by a fixed \(\beta_c\)
factor from the dimensionless field used here; the zero-field limit is
unchanged.

For complete critical current records, this review adopts the precise F15–F23
conclusions in `work/current-fk-completion.md`. Their local current
generating-function limit, tail transfer from the explicitly inherited
colored-FK nonpercolation theorem, countable complete-component passage, and
fixed summable-source truncation were read. Root does not claim to re-audit
the separate colored-FK nonpercolation ancestor here. That dependency is
needed for the critical current application; the new finite mass inequalities
and the subcritical row do not require it.

At each fixed \(R\), the Gaussian source is summable. Conditioning the same
original marked-current law on both marks in a finite set has probability
\(C_B/C\) and TV error \(1-C_B/C\). Appending the same Bernoulli kernel
contracts that error; changing component source masses has deterministic
error at most \(W-W_B\). This justifies the stated order of limits without
claiming full infinite-configuration TV under outer-box exhaustion.
The root-law expression \(E\sqrt{S/\lambda}\) avoids a spurious singular
limit at a small cluster, and the elementary lemma applies again after
restoring the source. No continuity assumption on an atom of the cluster
mass is needed.

These checks establish FM21 and FM22 with exactly their all-real-scale
scope. The distinction in FM23 is essential: a mass scale
\(\lambda_R/m_R\) need not be a fixed fraction of \(\sqrt{C_R}\).

## 5. The original subcritical LNR row

Here finite susceptibility pays every countable endpoint sum. Mixing the
conditional ordinary FK law with \(G_\beta(0,y)/\chi_\beta\) gives the exact
root-size bias \(|K_0|/\chi_\beta\). Separately, one-visit switching gives
\[
 P_{\rm row}(z\in C_0^{12})
 =\frac{G_\beta(0,z)}{\chi_\beta}\sum_yG_\beta(z,y)
 =G_\beta(0,z).
\]
Summing proves \(EA_\beta=\chi_\beta\), and also proves finiteness of the
relevant component under the row. The ordinary FK root cluster is finite
by the same susceptibility bound. Diagonal marks remain included.

FM27 is proved by a finite homogeneous-field comparison of a bounded
increasing root observable, followed by the volume limit. It introduces no
infinite cosh-product density. Applying the lemma to
\(T=|K_0|/\chi_\beta\) and combining with \(EA_\beta=\chi_\beta\) proves
FM28–FM29. Susceptibility divergence and critical magnetic continuity then
give the claimed vanishing ratio for every approach from below.

The schedule \(\beta_R=\beta_c-s/(6\lambda_R)\) only needs
\(\lambda_R\to\infty\); its monotonicity is not assumed in the corrected
canonical wording. Root checked the row's normalization against the entire
own-unit LNR and EFNR manuscripts. The result preserves the actual endpoint
and current laws of those sources.

## 6. Research meaning and acceptance

FM proves a small-mass tail, an inverse-half-moment bound, an unweighted FK
large-mass event at the specified scale, and quantitative current/FK mass
separation in one actual experiment. These are useful original-model
deductions from credited magnetic and graphical inputs. They neither pay the
ordinary FK fourth-mass/cluster-variance cancellation nor identify cardinality
with LNR's full induced-exterior covariance loss. No estimate on the latter
or on \(J_R(s)\) follows here.

The author's bounded novelty audit and the later 3.3.3/3.3.4 source comparison
are reported as such, not as a repository-wide priority proof. Root's review
is analytic and did not require a numerical test. With the single editorial
monotonicity correction incorporated, the entire canonical FM1–FM29 is
accepted. The original non-Gaussian fixed-power conformal-limit problem
remains **OPEN**.
