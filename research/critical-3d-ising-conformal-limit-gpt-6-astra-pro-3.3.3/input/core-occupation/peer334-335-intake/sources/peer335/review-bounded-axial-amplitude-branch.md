# Independent nonauthor review of the bounded axial-amplitude manuscript

2026-10-09 UTC. Ising 3.3.5, natural continuation batch 24. Reviewer: `scale_review24`. This is a nonauthor, nonblind mathematical review. I did not propose the bounded-amplitude route, write the manuscript, edit it, or participate in its pre-review derivation. The manuscript identifies `dcp_scale23` as author and root as proposer of the bounded-amplitude application. Those are author contributions, not independent review votes.

## 1. Verdict and the exact reviewed object

**PASS for DS1–DS24 with the manuscript's stated conditional scope. No mathematical correction is required for adoption of the frozen object below.** The new central implication is valid for the prescribed critical Ising covariance:

\[
\sup_n (n+1)^{3/2}G(ne_1)<\infty
\quad\Longrightarrow\quad
0<c\le(n+1)^{3/2}G(ne_1)\le C<\infty.
\]

Together with the two MMS directions, this supplies the full-lattice two-sided bound and allows the specific spatial and response estimates actually reproduced in the manuscript to hold at every sufficiently large real width. It supplies no assertion that a previously fixed SQ list has become dense. The lower bound for the Binder defect can tend to zero. The unbounded-amplitude branch and the original non-Gaussian conformal full scaling-limit problem remain open.

| Frozen author object | Identity independently recomputed from bytes |
|---|---|
| Path | `/workspace/scratch/98b049140eaa/batch23-dcp-scale-branch.md` |
| Bytes / literal LF | 26427 / 360 |
| SHA256 | `8655610401a56f2216d5169e4ecfd5c4f1a48018faf118a5601d59c3a98c71c6` |
| Git blob SHA1 | `922055c537906d88d4d8e2a61a67a7c2863494d4` |
| Original status | Prepared during batch 23; author scratch; adoption pending |
| Author source scope SHA256 | `d5d9d12dad273ebf536c3b9762affd17c5f359b279fe45a2fc606e7d3a85f699` |
| Peer raw archive SHA256 | `73fedbbf3bbec2318f692a4a029ff34587237063d622fd745508a39056576eef` |

The review reads the entire 360-LF manuscript. The verdict binds the exact author object, not a later edited object or a similarly titled file. Its batch-23 preparation label is part of that identity; the present review does not silently change that label into an earlier adoption claim.

The repository has no local `.git` checkout. Direct own-source identities were checked against the supplied batch-22 owned-tree manifest, whose baseline commit is `076dc7125d129100a4a32d8e0ea3400a5c3e0c6c` and owned tree is `05a719e63c2320a28a99d6e626dd24a1d659abed`. Each of the eight peer copies was independently compared byte-for-byte with its content in the supplied immutable-source archive, including its pin and path. I do not represent those comparisons as a new remote fetch or a complete revalidation of the other 460 owned blobs.

I first read the repository root `AGENTS.md` completely. Its identity is 998 bytes, 31 LF, SHA256 `800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43`. I did not read `AGENTS2.md`. I wrote only `batch24-ds-review-*` scratch files, did not change the manuscript or repository, and did not write remotely. No mathematical checker, enumeration, simulation, or fitted exponent was used. Python was run only through `uv run` for provenance operations.

## 2. Primary source: what was actually checked and adopted

I directly opened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), dated 10 January 2025. The actual adopted reading covers rendered lines 33–141 and 215–254: the model and infinite free-volume prescription; the norm convention and MMS footnote; the infrared upper bound; Definition 1.1; the statement that the sharp length is infinite at criticality; Theorems 1.2 and 1.3 and the full displayed derivation of 1.3; and Theorem 1.8 with its proof and Remark 1.9.

For this review, Theorem 1.3 is an adopted published theorem, not a new independent proof of all of its ancestors. I did not freshly read the complete reflected-current proof of Theorem 1.2 in Section 2, the Griffiths–Simon extension, or the cited MMS/infrared papers. Reading the earlier GM review, which records a historical full audit, does not convert their unread primary ancestors into my own fresh complete reading.

The printed Theorem 1.3 states, in dimension three, that fixed positive constants give

\[
g_\beta(n)\left[\chi_{4n}(\beta)+n\sum_{k=0}^{4n}(k+2)g_\beta(k)\right]
\ge c_1/\beta,
\qquad N_1\le n\le L(\beta).
\]

Its state is exactly the zero-field, nearest-neighbor infinite free state used here. At the fixed critical temperature the factor \(1/\beta_c\) is a constant, and \(L(\beta_c)=\infty\). One may increase the lower cutoff to a positive integer. These observations verify DS7 for every sufficiently large integer radius.

For DS11 I adopt the **stated** Theorem 1.3 range \(n\le L(\beta)\). I do not obtain that full range by replacing \(n\) with \(4n\) in the intermediate formula (1.19). Such a substitution in an intermediate formula carrying its own length restriction would require an additional range justification. The manuscript correctly invokes the published statement directly. Its uniform temperature interval stays inside \(\beta>0\), so the \(1/\beta\) factor presents no endpoint problem.

The MMS footnote gives both
\(g_\beta(|x|_1)\le G_\beta(x)\le g_\beta(|x|_\infty)\)
and axial monotonicity. These are full-lattice statements; they are not adopted on arbitrary deleted domains. The primary proof's off-axis spectral shorthand is not a separate premise of DS1–24. The GM review's positive quadratic-smear replacement was read, with its actual scope retained, rather than assuming a positive spectral measure for each off-axis matrix entry.

Theorem 1.8 proves critical bubble divergence, while Remark 1.9 states a logarithmic lower bound for the **square** of the box bubble in dimension three. The stronger lower bound for the bubble itself is the peer333 Hardy result. The manuscript preserves this distinction correctly.

## 3. DS1–DS12: the new axial inequality and the bounded branch

### 3.1 Definitions, the factor-four compression, and every endpoint

DS1 keeps the onsite term \(g(0)=1\), so \(H(0)=M(0)=A(0)=Q(0)=1\). In particular there is no singular zero-index summand. The expression for \(A(n)\) in terms of \(H\) and the identity
\(H(n)Q(n)=(n+1)g(n)A(n)\)
have the correct powers. DS2 keeps the original full Gaussian source and distinguishes the Gaussian bubble from the box bubble.

For \(n\ge1\), maximum-norm shells have \(24k^2+2\) points at integer radius \(k\ge1\). The upper MMS direction therefore gives

\[
\chi_{4n}\le C\sum_{k=0}^{4n}(k+1)^2g(k)
\le CnA(4n),
\qquad
\sum_{k=0}^{4n}(k+2)g(k)\le2A(4n).
\]

Here \(k+1\le5n\) includes \(k=0\). To verify the less immediate compression in DS9, put
\(S_n=\sum_{k=0}^n(k+1)=(n+1)(n+2)/2\).
Monotonicity implies \(A(n)\ge S_ng(n)\). Consequently

\[
A(4n)\le A(n)+(S_{4n}-S_n)g(n)
\le\frac{S_{4n}}{S_n}A(n)\le16A(n).
\]

The tail, rather than the already observed head, is the part bounded using \(g(n)\). This establishes the needed upper bound on the entire DS7 denominator. Thus DS7 yields
\(ng(n)A(n)\ge c>0\), and hence \(H(n)Q(n)\ge c\) on its tail. Every omitted finite product is strictly positive. The path comparison \(g(n)\ge(\tanh\beta_c)^n\), including \(n=0\), permits choosing one smaller fixed \(\kappa>0\) for all nonnegative integers. No asymptotic statement has been used to erase the initial segment.

The remaining sides of DS3 are also correct:

\[
Q(n)\ge\frac{n+2}{2(n+1)}H(n)\ge\frac12H(n),
\qquad
Q(n)\le M(n)\frac{\sum_{j=1}^{n+1}j^{-1/2}}{\sqrt{n+1}}
\le2M(n).
\]

It follows that \(H(n)M(n)\ge\kappa/2\). Also \(H\le2Q\) and \(HQ\ge\kappa\) give \(Q\ge\sqrt{\kappa/2}\); the manuscript correctly refrains from deriving an unconditional positive lower bound for \(H\) from this last inequality alone.

### 3.2 Full-lattice covariance, Gaussian quantities, and bubbles

Under BH, the upper bound on \(Q\) becomes \(Q(n)\le2M_*\), so
\(H(n)\ge\kappa/(2M_*)\). Applying the two MMS directions and \(|x|_1\le3|x|_\infty\) gives both sides of DS4 at every site. The origin and every fixed bounded radius are included by the same adjusted constants.

For DS5, a shell at radius \(k\) contributes at most
\(C(k+1)^{1/2}e^{-k^2/(2R^2)}\) to \(\lambda_R\). Summation gives the upper bound \(CR^{3/2}\). The lattice sites with \(R/2\le|x|_\infty\le R\) give the matching lower bound once \(R\) is larger than a fixed constant. Fixed smaller real radii are harmless because \(R\ge1\), the Gaussian is summable, and the onsite contribution is positive.

DS10 is valid in the restored infinite translation-invariant state. Evenness gives the displayed cosh identity exactly. The center maximum follows from the positive covariance spectral measure multiplied by the nonnegative torus Fourier transform of the lattice Gaussian. Thus

\[
\lambda_R\sum_iw_R(i)^2\le V_R\le\lambda_RW_R,
\qquad W_R\asymp\sum_iw_R(i)^2\asymp R^3.
\]

The power \(V_R\asymp R^{9/2}\) is correct. This proof does not claim that the same convolution lower bound holds in a finite free box.

Squaring DS4 leaves a shell contribution comparable to \((k+1)^{-1}\). Hence the box bubble is comparable to \(\log(2+R)\). Its Gaussian counterpart has the same lower bound because its weight is bounded below on the box. For its tail,

\[
\sum_{k>R}\frac{e^{-k^2/(4R^2)}}{k+1}\le C
\]

uniformly for \(R\ge1\), by an integral comparison after scaling by \(R\). Euclidean and maximum norms only change constants. These calculations verify both bubbles in DS5 and retain the diagonal contribution.

### 3.3 Near-critical scope and the real-width quantifier

Under BH, coupling monotonicity gives
\(G_\beta(x)\le C(1+|x|_\infty)^{-3/2}\)
uniformly for \(\beta\in[\beta_c/2,\beta_c]\). In the primary denominator at any allowed \(n\), this makes both \(\chi_{4n}(\beta)\) and
\(n\sum_{k\le4n}(k+2)g_\beta(k)\)
at most \(CM_*n^{3/2}\). Since \(c_1/\beta\ge c_1/\beta_c\), the lower bound in DS11 is uniform. For the finitely many smaller integers the path bound at \(\beta_c/2\) gives one positive uniform constant.

The extension to a site \(x\) is restricted to \(|x|_1\le L(\beta)\), exactly as needed to use the axial lower MMS bound. The box susceptibility lower bound for \(n\le L(\beta)\) uses the contained \(\ell^1\) ball of radius \(n\). It does not require the entire box to satisfy \(|x|_1\le L(\beta)\). This pays the potentially significant factor three at the near-critical endpoint. No temperature exponent or limiting amplitude follows here.

DS12 is immediate with \(m_*:=\kappa/(2M_*)\). This checks the numerical past-envelope conditions at every integer radius using a new fixed constant \(M_*/m_*\). For real \(R\), \(n=\lceil16R\rceil\) satisfies \(2R,3R,12R\le n\) and \(n+1\asymp R\). These inequalities cover local differences, a central box, and the plane-source geometry respectively. The subsequent proofs use the stronger global DS4 directly. No step identifies the resulting all-width hypotheses with new members of the unchanged old SQ list.

## 4. DS13–DS19: exact laws, spatial energy, and prediction

### 4.1 Plane contacts

For real \(R\), the endpoint blocks and plane patch are intersected with the lattice. Their cardinality and separation bounds remain uniform. Every endpoint-plane leg has length comparable to \(R\), as does the source separation; therefore DS4 supplies the three \(R^{-3/2}\) comparisons used in DS13. The cited SQ16 identities concern the complete positive component of one sourced current plus an independent vacuum current. They do not concern its unaugmented single-current component or its odd component.

Summing the one-hit identity gives \(EM_R^{\rm pl}\asymp R^{1/2}\). Summing the two-hit bound, including equal plane markers, gives

\[
E(M_R^{\rm pl})^2
\le CR^{-3/2}|\Pi_R|
\sum_{\substack{z_1=0\\|z|_\infty\le2R}}G(z).
\]

The plane shell sum is \(O(\sqrt R)\), so the right side is \(O(R)\). Paley–Zygmund proves a fixed positive probability for \(M_R^{\rm pl}\ge c\sqrt R\), uniformly in every allowed endpoint pair. Averaging is legitimate for a deterministic original endpoint mixture. It is not an adaptive choice from the observed current. The inherited passage is completed at each fixed width before width varies; no uniform outer-volume threshold is asserted.

### 4.2 Regular Riesz capacity and the actual source kernel

For DS14–16, the measure remains
\(\mu_R(i)=w_R(i)\lambda_R^{-1}{\bf1}_{i\in C\cap[-R,R]^3}\)
under the original full-Gaussian sourced-plus-vacuum law. RC4–7 supply the fixed positive first moment and bounded second moment at all real widths. The observation is spatially truncated, while its source law is not.

Using the original two-visit bound and \(F_i\le\lambda_R\),

\[
E I_{s,R}(\mu_R)
\le\frac{2R^s}{V_R}\sum_{i,j\in B_R}w_iw_jG(i-j)(1+|i-j|_\infty)^{-s}
\le C R^{s-3/2}\sum_{r=0}^{\lfloor2R\rfloor}(r+1)^{1/2-s}.
\]

This is DS14 with the correct diagonal and real-radius floor. For fixed \(0<s<3/2\), the sum is \(O(R^{3/2-s})\); at \(s=3/2\), it is \(O(\log(2+R))\). Intersecting the positive-mass event with an energy upper event by Markov, then using \(\mu_R/\mu_R(B_R)\) as a trial probability measure, proves DS15. The same fixed probability can be chosen, while the energy constants depend on fixed \(s\). No uniform endpoint constant in \(s\) is claimed.

For \(K_R^F(i,j)=V_RG(i-j)/(F_iF_j)\), the cancellation is the precise RC19 cancellation:

\[
E\sum_{i,j}\mu_R(i)\mu_R(j)K_R^F(i,j)
\le\frac2{\lambda_R^2}\sum_{i,j\in B_R}w_iw_jG(i-j)^2
\le C\log(2+R).
\]

Here the last bound uses \(|B_R|=O(R^3)\), \(\lambda_R^2\asymp R^3\), and the bubble bound at radius \(2R\). The same trial argument proves DS16. Its conclusion is for the complete augmented component. Inclusion of the smaller native odd component gives the opposite capacity direction for any attempt to transfer this lower bound downward; the manuscript states that limitation correctly.

### 4.3 Single-current capacity and the Binder floor

DS17 adopts the published SPC4 theorem at its original range **\(R\ge R_0\)**. I read its model, source, component definitions, capacity, and statement directly at the pinned object. I did not freshly reconstruct the unread remainder of its proof or its historical review. The theorem concerns the marked complete positive component \(T\) of one original sourced current, with ordered endpoint weights \(w_aw_bG(a-b)/V_R\). No independent vacuum is inserted into the definition of \(T\), and the prediction experiment uses a fresh independent original spin state.

Substitution of \(\lambda_R^2\asymp R^3\) and \(\mathcal B_R\asymp\log(2+R)\) gives exactly the left side of DS17. The upper capacity/prediction/Binder chain is unchanged. Thus DS6 follows for all sufficiently large real widths. The quantity on the left may vanish; this is not a positive limiting Binder amplitude. The earlier SPC bounded-SQ consequence already had the power three in its logarithm, and the manuscript properly credits that mechanism.

### 4.4 Squared fourth tensor and the original posterior

The definition of \(J_3\) retains every ordered triple and every repeated physical label. With \(r_R=V_R/(\lambda_RW_R)\), direct normalization checks give

\[
J_3=(6r_R)^{-1}\int Z_R^2\,d\nu_R^3,
\qquad
\int Z_R\,d\nu_R^3=2r_R^2\delta_R,
\qquad c\le r_R\le1.
\]

The inherited fourth-current minimum yields
\(U_X\le2\min\{F_iG_{jk},F_jG_{ik},F_kG_{ij}\}\).
The DS4–5 envelope therefore verifies the required TE17 bound at every real width. For \(t\) above a fixed constant, \(Z_R>t\) forces
\(1+\operatorname{diam}_\infty\{i,j,k\}\le CRt^{-2/3}\).
If this upper bound is below one, the event is empty; otherwise the lattice-ball probability under \(\nu_R\) is at most \(Ct^{-2}\). The two other labels then give the \(Ct^{-4}\) tail without requiring independence from the tensor value.

For completeness, if \(m=\int Z_R\), a threshold \(T\) gives

\[
\int Z_R^2\le Tm+T^2\nu_R^3(Z_R>T)
+\int_T^\infty2t\nu_R^3(Z_R>t)\,dt
\le Tm+CT^{-2}.
\]

Taking \(T\) of order \(m^{-1/3}\), enlarged by a fixed constant if needed, proves \(\int Z_R^2\le Cm^{2/3}\). The case \(m=0\) follows from positivity. Jensen gives the other side. These calculations verify the exact coefficient \(2r_R^3/3\), the exponent \(2/3\), and all of DS18. The weak-\(L^4\) method and that exponent retain peer333 SB and own TE credit; I do not claim a fresh reading of the separate SB manuscript.

Finally, published FD1 is genuinely all-real-width and has the exact original single-replica record with rates \(w_i/\lambda_R\). Dividing its bound by \(t^3V_R\) for \(t>0\), then using DS18, proves DS19. If \(\delta_{R_j}\to0\) and \(t_j\downarrow0\), both terms on the right vanish without an SQ-intersection requirement in this conditional branch. At fixed positive \(t\), the residual \(2t\) is retained; the manuscript does not claim posterior collapse from that estimate.

## 5. DS20–DS21: endpoint tightness and nonzero subsequential fields

The tightness equivalence applies with \(\alpha=2\Delta=3/2\), strictly inside its proven range \(0<\alpha<3\), and with a fixed positive normalization constant. Its full proof was read, including the same-site cell estimate and the compact Hermite embedding. Under BH, DS4 supplies its sufficient upper bound. Conversely, full endpoint tightness supplies the upper covariance bound, which on the axis is exactly BH. The equivalence is for the full mesh family, not an arbitrary sparse mesh sequence.

In this section, a subsequential endpoint field means a weak limit along meshes **\(a_j\to0\)**. It does not mean a limit of an arbitrary sequence staying away from zero inside \((0,1]\).

The manuscript independently pays the second-moment passage. Given real Schwartz \(f\), choose a nonnegative smooth Schwartz envelope \(h\ge|f|\). Expand the fourth moment using absolute summability and nonnegative even spin correlations. Then

\[
E|\Phi_a(f)|^4\le E\Phi_a(h)^4
\le3(E\Phi_a(h)^2)^2\le C_h.
\]

This yields uniform integrability of the squares, and Cauchy–Schwarz gives uniform integrability of products of any two fixed probes. Evaluation at finitely many Schwartz tests is continuous under the asserted field convergence, so both second and mixed second moments converge. The zero first moment also passes. Weak convergence alone was not used as a substitute for these facts.

To make the six-variable conclusion explicit, the prelimit positive second-moment measure is

\[
S_{2,a}=c_{\rm norm}^2a^{9/2}\sum_{x,y}G(x-y)\delta_{(ax,ay)}
=c_{\rm norm}^2a^6\sum_{x,y}a^{-3/2}G(x-y)\delta_{(ax,ay)}.
\]

On compact sets separated from \(u=v\), DS4 makes the sampled kernel uniformly comparable to \(|u-v|^{-3/2}\). Finite sums of product tests are dense for continuous compactly supported tests on fixed product compact sets. Local boundedness of the positive measures, furnished by a product cutoff and the two-point upper estimate, controls the approximation error. Thus the mixed-moment limits identify the limiting measure for arbitrary compactly supported tests, not merely separated products.

The upper cell comparison in power-tightness supplies

\[
S_{2,a}\{(u,v)\in K^2:|u-v|\le\varepsilon\}
\le C_K(a+\varepsilon)^{3/2}.
\]

In particular the same-site contribution is \(O(a^{3/2})\), and there can be no residual positive contact measure on the diagonal. Away from that diagonal, Riemann sums give the lower comparison. Removing a shrinking diagonal neighborhood and using positivity/monotone convergence establishes precisely DS21 as an inequality of measures, with constants also absorbing the fixed \(c_{\rm norm}^2\). The singularity is locally integrable because its relative-coordinate exponent is \(3/2<3\).

A nonzero nonnegative smooth probe therefore has strictly positive variance in every such subsequential law. No subsequential limit along vanishing meshes is the zero law. This proves the additional nontriviality claim rather than only tightness.

For a different fixed power \(\Delta<3/4\), the field is \(a^{3/4-\Delta}\Phi_a\). The uniform negative-Hermite-norm second moment makes it converge to zero in probability as a strong tempered distribution. For \(\Delta>3/4\), a positive probe has variance diverging like at least a positive multiple of \(a^{3/2-2\Delta}\), while its fourth moment is at most three times the variance squared. Paley–Zygmund gives a fixed lower tail probability at a diverging threshold, which rules out tightness. Thus the fixed-power classification claimed inside BH is valid.

DS21 is a two-sided domination statement. It neither gives one exact Riesz amplitude nor establishes rotations, homogeneity, uniqueness, non-Gaussianity, smooth off-diagonal higher correlations, or special conformal covariance.

## 6. DS22–DS24 and the unresolved scale intersection

The split in DS22 is exact, including both endpoints of the retained history. If \(H(k)\le\eta\) for every integer \(m<k\le n\), its new tail is bounded above by \(2\eta\). Since also \(H(n)\le\eta\),

\[
\kappa\le\eta\sqrt{\frac{m+1}{n+1}}Q(m)+2\eta^2.
\]

The condition \(2\eta^2\le\kappa/2\) leaves
\(\kappa/2\le\eta\sqrt{(m+1)/(n+1)}Q(m)\).
Squaring and using \(Q(m)\le2M(m)\) proves both inequalities in DS23 with exactly the displayed constants. If those inequalities cannot hold for a proposed short starting history, the conclusion is simply that such a low interval cannot occur. There is no unhandled \(m=0\) division.

The infrared upper bound gives \(H(k)\le C\sqrt{k+1}\), including the onsite term after enlarging the constant. Hence \(M(m)^2\le C(m+1)\); substitution yields DS24. Its exponent two comes from the retained starting maximum plus this infrared estimate.

These are bounds for intervals lying entirely below one fixed small absolute amplitude. They do not bound distances between running records, relative quasirecords, or entries of a previously chosen SQ list. A large history can make a value above the fixed threshold fail the SQ condition. No Binder defect appears in DS22–24. Accordingly the displayed GW15 gap-versus-defect sufficient conditions are not proved for an arbitrary bad sequence by this argument. The manuscript also avoids elevating a failure to derive those conditions into a nonimplication theorem for the full actual-Ising constraint package.

The comparison-construction discussion has the correct scope. A covariance satisfying selected positivity or spectral properties has not thereby been shown to satisfy the native DCP inequality. A comparison with box-bubble growth only \(O(\log\log R)\) would fail the already established \(c\log(2+R)\) lower bound. This is a valid screening criterion and is not a review or rejection of an unread comparison construction. No such construction is used in DS1–24.

## 7. Equation-by-equation disposition

| Item | Disposition |
|---|---|
| DS1 | Exact definitions and reweighting; \(n=0\) included. |
| DS2 | Original full Gaussian quantities; box and Gaussian bubbles remain distinct. |
| DS3 | Proven by native denominator compression and monotonicity; one constant covers all integers. |
| DS4 | Correct conditional consequence of BH and both MMS directions. |
| DS5 | Correct for every real \(R\ge1\); shell powers, Gaussian normalizers, and bubble tail paid. |
| DS6 | Correct Binder floor for \(R\ge R_0\); it may tend to zero. |
| DS7 | Matches DCP v2 Theorem 1.3 at the specified critical free state. |
| DS8 | Correct full-lattice MMS scope and directions. |
| DS9 | Correct tail-only monotonicity comparison and factor 16. |
| DS10 | Correct original infinite-state Gaussian convolution and spectral comparison. |
| DS11 | Correct conditional uniform near-critical bound in the stated primary range; bulk lower bound restricted by \(\ell^1\). |
| DS12 | Correct new numerical envelope at every radius; does not change old SQ membership. |
| DS13 | Correct plane first/second moment and deterministic endpoint-mixture consequence under the augmented law. |
| DS14 | Correct normalized energy, retained diagonal, and real-radius floor. |
| DS15 | Correct fixed-positive-probability regular-capacity bounds, including endpoint logarithm. |
| DS16 | Correct actual-source-kernel cancellation and logarithmic capacity bound for the complete augmented component. |
| DS17 | Correct application of adopted SPC4 for \(R\ge R_0\) to the single-current complete positive component. |
| DS18 | Correct ordered-label normalization, fourth-current envelope, weak-\(L^4\) interpolation and Jensen coefficient. |
| DS19 | Correct all-real application of adopted FD1 for \(t>0\); only vanishing-strength collapse is inferred. |
| DS20 | Correct endpoint power and full-family strong-\(\mathcal S'\) tightness equivalence with BH. |
| DS21 | Correct measure inequalities for subsequential fields with \(a_j\to0\), after fourth-moment UI and diagonal control. |
| DS22 | Exact head/tail decomposition. |
| DS23 | Correct absolute-low-amplitude interval bound, retaining starting history. |
| DS24 | Correct infrared consequence; no running-record or Binder-intersection claim. |

## 8. Actual direct-source reading and priority boundary

All repository-source versions below are the exact objects at the supplied pin `076dc7125d129100a4a32d8e0ea3400a5c3e0c6c`. The companion `batch24-ds-review-source-identity.json` records each byte count, LF count, SHA256, Git blob, path comparison, and my actual reading ranges. The table distinguishes complete reading from statement adoption and targeted reading.

| Direct source | Fresh reading in this review and actual use |
|---|---|
| DCP, arXiv:2404.05700v2 | Rendered 33–141 and 215–254 as specified in §2. Adopted Theorem 1.3; checked model/MMS/IR/sharp-length scope and bubble attribution. Complete Theorem 1.2 current proof and cited ancestors not freshly read. |
| Own `original-component-riesz-capacity.md` | Complete, LF1–251. RC1–21, original augmented law, Gaussian comparisons, capacity mechanism, fixed-width passage. Its other ancestors and companion review were not freshly read. |
| Own `power-tightness.md` | Complete, LF1–246. Tightness equivalence, negative-Hermite-norm proof, cell comparison and diagonal budget. Its moment/OS/clustering ancestors were not freshly read; this review reconstructs only the needed two-point passage. |
| Own `exponent-obstruction.md` | LF1–83 and 135–220. Fixed model, positive-probe fourth moment, MMS/bubble scope, endpoint and source-carrier conventions. Not a complete fresh reading. |
| Own `single-positive-component-capacity.md` | LF1–115. Original laws, SPC3 definition and SPC4 theorem including \(R\ge R_0\), existing bounded-SQ logarithmic consequence, initial completion setup. Adopted published SPC4; unread proof remainder and review not recertified. |
| Own `three-pin-response.md` | LF1–288, complete for that range, including a separate reread of LF122–175 to fill an output truncation. Source definitions, TE17–22 and the reproduced SB envelope/weak-\(L^4\) argument. Later sections and separate SB manuscript not freshly read. |
| Own `finite-strength-deletion-energy.md` | LF1–95. Adopted FD1, finite experiment and exact linear subtraction. Remaining proof and historical review not freshly reconstructed. |
| Own `growing-scale-defect-propagation.md` | LF385–470 and 590–710. GW15 conditions, unchanged set, original posterior interface and its limits. The comparison construction beginning after the latter range was not read or used. |
| Peer332 `gaussian-radius-memory.md` | Complete, LF1–471. Earlier Gaussian memory, recurrence/density, finite-history budget, regular-variation endpoint. Overlap/credit only; not a replacement premise for DCP. |
| Peer332 `review-gaussian-radius-memory.md` | Complete, LF1–298. Historical object scope and positive quadratic-smear repair. It is not counted as an independent review vote for this manuscript. Its claimed primary reading is not recast as mine. |
| Original unit `susceptibility-bound.md` | Complete, LF1–202. Earlier DCP reduction, fixed-factor radial comparison, interpolation, \(N^{4/3}\) bound, and exact scope of its comparison family. |
| Original unit `susceptibility-growth-refinement.md` | Complete, LF1–162. Strict all-scale \(\chi_N/N^{4/3}\to\infty\), its distinct sliding input and limitations. No new audit of its unread primary sliding theorem is claimed. |
| Original unit `boundary-magnetization-bound.md` | LF1–75 and 140–210. Read hypothesis (H) and the conditional susceptibility interpolation, including \(p=3/2\). Boundary/magnetic response proofs were not adopted or reviewed. |
| Peer333 `square-root-plane-contacts.md` | Complete, LF1–245. Original fixed SQ selection, plane geometry, one/two-hit inputs and fixed-scale passage. Its companion review and ADC primary appendix were not freshly read. |
| Peer333 `critical-bubble-hardy-growth.md` | Complete, LF1–264. Earlier unconditional logarithmic bubble and H18 inner-history budget; all shell and cutoff roles checked. Its unread ancestors were not recertified. |
| Peer333 `review-critical-bubble-hardy-growth.md` | Complete, LF1–374. Historical reviewed hash and explicitly disclosed earlier author-side collaboration. It is neither blind review nor an additional current review vote. |

The supplied source-scope file and identity receipt were read as provenance documents, not mathematical proofs. Identity programs inspect their structure and compare exact content. They do not verify theorem semantics. A failed first attempt to read `AGENTS.md` from scratch and a later wrong-directory attempt to read the Hardy review returned no file contents; both paths were corrected, and the actual successful reading is what the table records.

All research units have equal standing as mathematical sources. In particular, the original unit's earlier susceptibility work already contains the fixed-factor comparison and the conditional endpoint susceptibility interpolation; peer332 GM already contains the smaller-Gaussian-width memory and recurrence mechanisms; peer333 H already proves the unconditional logarithmic bubble and retains the annular history cost; SQ, RC, SPC, SB/TE and FD retain their current-law and response mechanisms. The manuscript's useful addition is the explicit axial-history inequality and the resulting conditional all-width assembly, together with its endpoint nonzero-subsequence statement and carefully limited absolute-low-amplitude gap estimate. This review makes no literature-wide priority claim.

## 9. Precision notes and final boundary

Three small expository clarifications would make future summaries easier to read, but do not change the proof or block the frozen object's adoption:

1. Write \(R\ge R_0\) explicitly next to DS17 when quoting it outside the manuscript's DS6/SPC context. This review has not silently strengthened the inherited SPC theorem to every \(R\ge1\).
2. Write \(a_j\to0\) explicitly when quoting “every subsequential endpoint field.” The proof and verdict concern scaling subsequences of vanishing meshes.
3. The choice \(n=\lceil16R\rceil\) also guarantees \(3R,12R\le n\), which are the central-box and endpoint-leg comparisons in the older RC/SQ proofs. The global DS4 proof already pays these geometries; the phrase about “only” two comparisons should not be read as deleting those elementary bounds from a direct reuse of the older local proofs.

The exact frozen manuscript passes without a mathematical revision. Any later changes to its mathematical content require a new identity and a corresponding readback; this verdict does not preapprove such changes. The unconditional truth of BH, control of the unbounded branch's unchanged SQ intersection, a positive limiting Binder defect, a unique pure-power all-mesh law, non-Gaussianity, and full conformal covariance remain unresolved.
