# Review of the complete-mask degree-response intake

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. The historical obstruction to freely iterating FC remains correct. The present [QF theorem](full-mask-quintic-budget.md) now controls the complete degree-at-most-five increment, while the arbitrary-degree and full-posterior tail remain open. RDI11 is a separately proved AP weighted-response combination, also independently checked by the coordinator; its inverse-factorial weights do not close DI5.

2026-10-07 UTC. Ising 3.3.3. Reviewer: old-unit/source auditor. This is a separate scratch review. No DI author, peer, unit, index or remote file was changed.

Reviewed object: audit-mixing/degree-response-intake/complete-mask-degree-response-intake.md, **21,600 bytes / 266 lines**, SHA256 **41e55f6eed8db3c0b93171274a56851f39f1bf9447ee5f935903d2734d3017c2**, Git blob **69bd672f00332551a245d2a156b9c35ef513978f**. I read the complete text, all three complete pinned peer sources below, and the necessary dependency proofs at the stated scope.

**Verdict:** DI1–DI14 and its scope decisions pass; no mandatory repair. The forced-mask identity, once-only bad-mask cost, finite-scale closure, conditional DI12 and exact pinned-dimer calculation are correct. No actual critical Jackson theorem follows. RDI11 below is an additional, independently proved AP combination giving a weighted response budget; it does not change the frozen DI text or remove its missing tail hypothesis.

Independence disclosure: I did not author DI or the peer AB theorem. I authored the earlier RJ, DU and RY scratch notes and independently reviewed DS, FC and the new AP. Their source use here is explicitly distinguished from a new nonparticipating audit of those earlier sources.

## RDI1. Fixed sources and exact reading scope

The peer prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/, identifying Ising 3.3.1. Exact cached files were rehashed against their manifest at b9d27e43ef76af11e94510a562fdfc328906085d, with the same blobs attributed to original pin 0d8319c926cf651c90d84d506d61cc55bd54e430. I did not query a later head or infer newer theorem status.

| Peer source | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| work/d8e193-all-degree-schur-intake-and-budget.md | 17,206 / 196 | 969f7d01b954d8e4c289685b22693e3d74cdc155963d7156a6cfc6cd670ca5fb | 3681345e054af065266abe0aa3c6cc05b4581eed |
| work/review-all-degree-schur-intake-and-budget.md | 18,856 / 170 | f800a80672d97ee583802eaee2e1b67d5032d251dac9f6a741d324db0cc68e47 | aa4749f204ac7424657362e4e00c31bfdca31db7 |
| output/degree-response-and-plane-frontier-2026-10-08.md | 12,886 / 281 | e0daaf7e13bf455a364c86755a1127dbda3338a78e86ea86788ffdb6b748506f | e608f185292c9dacc5cc3415b5895f77818db9cf |

All three were read completely; the independent review's truncated first tool return was replaced by a full separate read. AB1–11 were reconstructed rather than inferred from its review verdict. The frontier's degree sections agree with AB. Its plane-source, ordinary-fold, occupation and publication sections were read for scope only: this review does not newly adopt their upstream mathematical claims or certify their historical artifact counts.

The exact local source paths and complete identities of all thirteen checked objects are in source-identities.json. Required dependencies were handled as follows:

- DS, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9: complete adopted 226-line proof read in the immediately preceding SB/AP work, and its coefficient-vector/isolation proof rechecked here. Prior independent DS review retained.
- FC, blob 870dc3eb7f17766d8f3598a15075a69361208fdd: published 357-line object bound; fresh lines 25–245 and 308–357 cover FC2–FC19, signed response, exact Bernoulli expansion, spectral mask inputs and all limit orders. Prior full FC independent review retained.
- FB, blob 9697bc826cd3bc51b40f279da1c8e077bfb47168: all 277 lines freshly read and the factorial probability proof recomputed.
- RJ, blob d131ffbcd5a360385a30bd0d08837992d3e51eb9: my frozen 184-line source/obstruction note. Its explicit three-leaf calculation is rederived below, and its earlier Dirichlet-Schur distinction is retained. No new primary literature audit is claimed.
- DU, blob 27bf161e1f034decd3925161021e6002cad9a15a, and RY, blob af4189eb18131f8afc080ee3d5d43c4a230fc33a: my complete frozen reductions. Fresh DU143–260 and the preceding AP review's RY1–212 read cover the full-form induction and reciprocal criterion needed here; no unproved frame input is adopted.
- RA, blob 69a97935846aab190f7358c29a066ba088aaea87, and HF, blob a6cbd7654161569aa0bba18468a1538de6cf9610: both complete texts freshly read in the immediately preceding AP review. RA's exact algebra is used for the dimer compatibility, and HF only delineates the unproved curvature input.
- CR, blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433: CR1–13 were reopened across this and the preceding AP review. The original normalized DSS theorem retains its historical audit; no new proof of that primary result is claimed.

For RDI11 only, AP is the frozen author of 16,619 bytes / 234 lines, SHA256 cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe, blob 87ed0b5dad372aec60bc1516036bcd9955f3ad96. Its complete independent review is ../appell-schur-review/review-appell-schur-layer-budget.md, SHA256 a66aed6f0076c5063901f01f740bcf65012342e92b36de05cc42254dcef29bc2.

## RDI2. Complete lower-degree elimination

For a fixed finite observed \(B\), let \(V_{<k,B}\) include every raw monomial below degree \(k\), and let
\[
q_{S,B}=(I-P_{<k,B})\sigma_S,\qquad
Q_{k,B}b=\sum_{|S|=k}b_Sq_{S,B}.
\]
Full support makes \(Q_{k,B}\) a bijection onto the actual orthogonal layer \(E_{k,B}\). Its Gram \(\mathbb S_{k,B}=Q_{k,B}^*Q_{k,B}\) is the complete top Schur complement. The response is exactly
\[
r_{S,B}=\langle X-P_{<k,B}X,\sigma_S\rangle
=\langle P_{k,B}X,q_{S,B}\rangle,
\qquad
\|P_{k,B}X\|^2=r_B^{\mathsf T}\mathbb S_{k,B}^{-1}r_B.
\]
Thus DS gives the factor \(c^{-k}\) in DI5, with no omission of lower features or cross terms.

The DS isolation proof really conditions on every original spin outside the selected original-graph blocks. Its uniform density comparison is inside the lower-degree infimum. On the event isolating a prescribed size-\(k\) support, the occupied-block union is that support and has total size \(k\). Its probability is at least \(\theta^k(1-\theta)^{Dk}\), and its density cost is \(e^{-2DJ_*k}\). Averaging an already nonnegative coefficient sum gives the simultaneous lower matrix bound \(c^k I\). There is no need to isolate all supports simultaneously.

The lower bound is an ordinary coefficient-Gram statement, not a degree-dependent heat-bath lower bound. Its arbitrary-original-pin scope does not automatically enlarge the distinct class on which a good-row gap is known.

## RDI3. Complete original mask and the one bad cost

The original infinite-state parameters remain
\[
\pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N},
\quad w_x=e^{-|x|^2/(2N^2)},\quad
\lambda_N=\sum_x w_xG(x).
\]
Since \(m=\sum_x\pi_x<\infty\), the countable full mask is finite almost surely at every fixed \(N,\alpha\). Its raw filtration terminates at \(|B|\). Conditional expectation and projection onto a subspace of the observed sigma-field give
\[
\|g_B-P_{\le d,B}X\|^2
=\sum_{k>d}\|P_{k,B}X\|^2.
\]
All terms are nonnegative; Tonelli justifies the annealed identity. The target is odd in the unpinned zero-field law, and the new layer at even degree has even parity, so even gains vanish. This parity is not used after general pins.

Every mask's entire tail is at most \(V_X\). Split that one random quantity by the original event \(\mathsf G(B)\) before summing good layers. This pays \(V_XP(\mathsf G^c)\) once. Paying it separately in each degree would be an invalid infinite sum; DI does not do so.

FB's bound was checked directly. With \(a_j\le1/s\), \(A=\sum_jp_j(e^{sa_j}-1)\le(e-1)s\alpha\), the nonnegative distinct-subset remainder has expectation at most \(A^2e^A/2\). On \(Z\ge h\), \(sh\ge3\) makes that remainder at least \(e^{sZ}/2\). Hence the far-row tail is \(C(\alpha L)^2e^{-cL}\). The root bit is absent from its row sum, so selected-root averaging supplies a further \(m\le\alpha W/\lambda\).

The near event has a selected root and two distinct selected neighbors, giving \(C\alpha^3WL^6/\lambda^3\). At most one near neighbor contributes at most \(1-\eta\); adding the small far row stays below \(q_0=1-\eta/2\). Thus the original unforced full-mask bad probability is at most
\[
C\alpha^3\left(\frac{WL^6}{\lambda^3}
+\frac{WL^2}{\lambda}e^{-cL}\right).
\]
Using \(L=\lceil N^{1/12}\rceil\), \(W\le CN^3\) and \(\lambda\ge cN^{4/3}\) gives the two exponents in DI4. No lower bound on \(\alpha>0\) is needed within the fixed small interval.

## RDI4. Forced features preserve the whole conditioning

For each finite \(S\), write \(B^{(S)}=S\cup B_{S^c}\), where every bit on \(S^c\) has its original independent probability. For every nonnegative measurable complete-mask functional \(F\),
\[
E[1_{\{S\subset B\}}F(B)]
=\pi_S E[F(B^{(S)})].
\]
Apply this to \(F(B)=1_{\mathsf G(B)}|r_{S,B}|^2\), then use Tonelli over \(S\). This proves DI6 exactly.

In particular, a forced cluster might make the complete good event impossible. Its indicator is still inside the expectation and makes that contribution zero. Neither the unforced DI4 probability nor a good event with forced sites removed may replace it. Likewise \(r_{S,B^{(S)}}\) still eliminates every lower degree from the entire forced mask. It is not a tuple-only cumulant. The spin law is unchanged throughout; only the independent observation indicators were conditioned.

Projection contraction gives \(|r_{S,B}|^2\le V_X\). Therefore
\[
\sum_{k\ge1}c^{-k}\mathcal R_k
\le V_XE[(1+c^{-1})^{|B|}-1]
\le V_X(e^{m/c}-1).
\]
The product inequality follows first on a finite window and then by monotone convergence. It ensures fixed-scale integrability, not a scale-uniform degree tail. Indeed \(\pi_x\ge\alpha w_x/(2\lambda_N)\) when \(\alpha/\lambda_N\le1\); \(W\asymp N^3\), \(\lambda_N\le CN^2\) give \(m\ge c\alpha N\). The branch \(\alpha=N^{-1/4}\) has \(m\ge cN^{3/4}\).

## RDI5. The cubic contraction does not iterate for free

At degree three, constants and even features are orthogonal to the odd target. Thus its lower predictor is the full linear regression, with \(b=G_B^{-1}F_B\). On the good event, \(C_B=G_B-I\) has nonnegative entries and norm at most \(q_0<1\). The exact relation \(b=F_B-C_Bb\) gives
\[
|b|\le(I-C_B)^{-1}F_B,\qquad
F_B+G_B|b|\le2(I-C_B)^{-1}F_B.
\]
This uses a positive resolvent envelope, not positivity of \(G_B^{-1}\). The residual is still a signed original spin-linear source, orthogonal to every observed spin, so its triple response equals its fourth cumulant.

The min-of-pairings bound for that signed source's positive envelope, followed by an ordered-distinct triple sum, gives
\[
\sum_{|S|=3}r_{S,B}^2
\le\frac8{3(1-q_0)^2}\|C_BF_B\|^2.
\]
Only after this valid contraction are nonnegative repeated-index terms added. The exact Bernoulli second moment contains both the mean-square term and
\(\sum_{k,i}\pi_k\pi_i(1-\pi_i)C_{ki}^2F_i^2\).
With the actual weighted operator bound \(\kappa\le\alpha\), bubble-row bound \(C\alpha N/\lambda_N\), and \(FF^{\mathsf T}\preceq V_XG\), these give DI's \(\mathcal R_3\le CV_X(\alpha^3+\alpha^2N/\lambda_N)\). Distinct original features do not remove the second term.

At degree five, subtracting every lower degree includes cubic predictors. The residual is no longer a signed spin-linear source, and this proof cannot simply be iterated. DS gives the next inverse Gram bound but not the response estimate.

The actual three-leaf check is correct: the center posterior is \(A\sum_i\sigma_i+B\sigma_1\sigma_2\sigma_3\), where
\[
A=\frac{t(1+t^2)}{1+3t^2},\quad B=-\frac{2t^3}{1+3t^2},
\quad b=\frac{t}{1+2t^2},\quad
A-b=\frac{2t^5}{(1+3t^2)(1+2t^2)}.
\]
Its residual half-gradient is \(A-b+B\sigma_j\sigma_k\), positive for product \(-1\) and negative for product \(+1\). This invalidates a monotone-residual shortcut, but the example is itself a finite cubic posterior and is no counterexample to approximation.

## RDI6. The dimer Schur and Jackson calculations

For one zero-field edge, \(\nu_t(x,y)=(1+txy)/4\), \(0<t<1/2\). The polynomial \(xy-t\) is orthogonal to \(1,x,y\) and has norm squared \(1-t^2\). For \(m\) independent such edges,
\[
R=\prod_{j=1}^m(x_jy_j-t)
\]
has the same top coefficient as \(\prod_jx_jy_j\). Every lower-degree monomial omits a coordinate in at least one block; in that block its factor is \(1,x\) or \(y\), so its pairing with \(R\) vanishes. Thus the full top Schur value is exactly \((1-t^2)^m\).

For \(H=\sum_i(I-E_i)\), direct conditioning gives eigenvectors \(1,x+y,x-y,xy-t\) with eigenvalues \(0,1-t,1+t,2\). The raw layers are \(W_0=\operatorname{span}1\), \(W_1=\operatorname{span}(x,y)\), \(W_2=\operatorname{span}(xy-t)\). Replacing \(xy\) by \((xy-t)+t\) in either direction identifies the global raw filtration with the orthogonal tensor filtration by total block degree.

The generator is a sum of the block generators, so every tensor eigenvector of total raw degree \(k\) has eigenvalue at least \((1-t)k\). This proves the full form \(H\succeq(1-t)\mathcal N_{\rm raw}\), including every low/high component, and DI9 follows by summing layers above \(d\). The proof is uniform in the number of blocks. Exponential ordinary Schur decay therefore coexists with a Jackson theorem in this genuine finite ferro family; it is not an obstruction to Jackson.

## RDI7. DI12 is a valid conditional implication, with the right threshold

The original full-good threshold \(q_0=1-\eta/2\) is greater than \(1/2\), but strictly below one. The same normalized DSS influence proof works for a good observed set with this row: its influence matrix is bounded by a symmetric matrix with row and column sums at most \(q_0\). After pins within that original set, complete conditional means are bounded in absolute value by \(q_0\), and conditional variances are at least \(1-q_0^2\). The Hamming-coupling eigenfunction argument gives gap \(g_0=1-q_0\). These first-order constants hold without deleting observations.

None of this alone is DI10. A frame/Dirichlet theorem proved only for a different \(q\le1/2\) class cannot be substituted without establishing its extension or paying a separate transfer cost. DI explicitly assumes H for this \(q_0\) class and all its permitted pins.

For the actual positive linear target, normalized DSS bounds the posterior half-gradient at site \(v\) by \(F_v=EX\sigma_v\). Hence
\[
\mathcal E_{\nu_B}(g_B)\le\sum_{v\in B}F_v^2.
\]
Under H, the maskwise tail is at most this energy divided by \(\Lambda_{d+1}\). Average it on the good event and use the whole-tail variance on its complement. The rank-one covariance inequality and the actual Gaussian Schur bound give
\[
\sum_v\pi_vF_v^2
=\|\sqrt\Pi FF^{\mathsf T}\sqrt\Pi\|_{\rm op}
\le V_X\|\sqrt\Pi G\sqrt\Pi\|_{\rm op}
\le\alpha V_X.
\]
The norm equals the sum only because the left matrix has rank one; a trace of the right side would not give the stated bound. This proves DI12 with the once-only bad term.

The claimed iterated conclusion takes \(N\to\infty\) for each fixed positive \(\alpha,d\), then \(d\to\infty\); it uses the explicitly assumed \(\Lambda_d\to\infty\). A uniform \(O(\alpha^3)\) interpretation requires \(\Lambda_{d+1}\gtrsim\alpha^{-2}\), so it is not a fixed-degree conclusion as \(\alpha\downarrow0\). Identifying fixed macroscopic noisy tests remains a separate task.

## RDI8. Mixed raising blocks and pins in the dimer family

Let \(R=xy-t\). On one unpinned dimer, \(C_yx=R\), \(C_yy=0\), \(C_x^*x=1\), \(C_x^*y=t\), and \(C_x^*R=y-tx\). These yield
\[
K_{xy}1=t,\qquad K_{xy}x=-tx,\qquad
K_{xy}y=-ty,\qquad K_{xy}R=tR.
\]
Thus DI13 is exact. The local operator is scalar \(t,-t,t\) on degrees \(0,1,2\).

For a product of blocks, the already established tensor raw filtration makes each global \(C_v\) act on its own block, tensored with the identity. Operators on different blocks commute, so \(K_{uv}=0\) there. For the two sites of a dimer, the off-diagonal \(2\times2\) operator matrix has norm at most \(t\) on every total layer. Summing disjoint coordinate blocks proves DI14 without a factor depending on the number of dimers.

Pinning one endpoint leaves an independent biased singleton with mean \(\pm t\); pinning both removes the block. Its raw layers are constants and the centered singleton, with heat-bath eigenvalues zero and one. The tensor filtration remains valid. Such a singleton has no off-diagonal partner and does not create cross-block \(K\). Consequently DI14 persists after every pin pattern even though singleton preservation blocks need not vanish.

Every remaining conditional variance is at least \(1-t^2\). Combining \(L_r=t\) with RA/RY gives \(N_i\le i(1+t)\) and hence
\(\sum_vP_{D_{v,i}}\preceq i(1+t)/(1-t^2)I=i/(1-t)I\).
The direct tensor heat-bath proof is stronger and still proves DI9 after pins. No product independence of the actual critical observed marginal is inferred.

## RDI9. Limits and source-law boundary

At fixed \(N,\alpha\), first keep source and observation supports finite and exhaust genuine finite free boxes. The row rule and mask parameters use the original infinite-state \(G\); finite free correlations are entrywise below it. Thus this fixed rule suffices at every finite box without a continuity assumption for a changing threshold event.

Fixed finite moments and nonsingular Gram inverses pass the projections. Next remove a positive summable source cutoff by its deterministic \(\ell^1\) error and projection contraction. Finally increase observation windows under one coupled full mask. Almost surely its finite realization eventually agrees exactly with the restriction, including its complete good indicator and all lower-degree spaces.

Projection energies are bounded by \(V_X\). Response sums are bounded by the fixed-scale integrable variable \(V_X[(1+c^{-1})^{|B|}-1]\). These justify the stated passages without any moment bound on optimal coefficients. They do not exchange \(N\to\infty\) with the unbounded degree sum.

HF's Schur-energy curvature has the preservation terms after pins, and its polynomial-squared optimizing tilt is not an ordinary linear-field Ising law. The old unpinned first-layer fourth-defect contraction remains a first-layer result. Neither permits suppressing the all-layer hypothesis in DI10.

## RDI10. Accepted scope of DI

DI correctly retains three distinct objects: the complete ordinary top Schur complement; responses after every lower degree on the same complete mask; and a full Dirichlet/degree comparison, including low/high interactions. Only the first is supplied unconditionally by DS. The dimer calculation supplies the third in its explicitly independent-block family. DI12 supplies a conditional actual-mask consequence if the missing actual full form is proved.

The current actual critical model has no Jackson tail, complete nonlinear-posterior sufficiency, positive fourth amplitude, fixed-power full law or conformal conclusion from this intake. This verdict does not deny that further model-specific estimates could close one of those gaps.

## RDI11. Additional AP consequence: a weighted full response budget

This paragraph is a new combination, not a statement silently attributed to the frozen DI or peer AB. AP applies on every original full-good mask with \(q=q_0<1\), \(g_0=1-q_0\), and the same original bounded-degree Schur lower constant when needed. Its upper bound alone gives
\[
\mathbb S_{k,B}\preceq u_k I,\qquad
u_k=k!g_0^{-k}.
\]
One may instead use its actual refinement \(\widetilde u_k=k!g_0^{-(k-1)}(1+q_0)\).

Let \(f_{k,B}=P_{k,B}X\). From the exact relation in RDI2, \(r_B=Q_{k,B}^*f_{k,B}\). The nonzero singular values of \(Q_{k,B}\) are controlled by its Gram, so
\[
\|r_B\|_2^2
\le u_k\|f_{k,B}\|_\nu^2.
\]
This step concerns the optimally eliminated response; no Appell representative is identified with the orthogonal projection.

Sum this inequality over all degrees on a fixed good mask and then average. Orthogonality and Tonelli give the unconditional actual estimate
\[
\boxed{\quad
\sum_{k\ge1}\frac{\mathcal R_k}{u_k}
\le E_B[1_{\mathsf G(B)}\|g_B\|_2^2]
\le\min\{1,\alpha\}\,V_X.
\quad}
\]
For the last bound, projection contraction gives \(V_X\). Independently, reveal a deterministic mask in any fixed order. The normalized DSS jump bound makes the squared \(L^2\) norm of its martingale increment at \(v\) at most \(F_v^2\), whence \(\|g_B\|^2\le\sum_{v\in B}F_v^2\); averaging and the rank-one bound of RDI7 give \(\alpha V_X\).

Thus each fixed \(\mathcal R_k\le u_k\min\{1,\alpha\}V_X\) is a dimension- and scale-independent actual bound on the original good event. Equivalently, the forced representation DI6 obeys this same weighted sum with its full forced indicator and projection still present. No bad-event estimate is applied to a forced mask. The same proof works with \(\widetilde u_k\).

For outer/source/window limits, apply the finite inequality first with the original row rule, then the fixed-scale passages in RDI9; the exact identities give the result directly in the original law. No scale/degree interchange is needed.

This does not estimate DI5 by a small tail: its inverse-factorial weights \(u_k^{-1}\) are completely different from the growing required weights \(c^{-k}\). The AP frame also has only a convergent reciprocal series. Even using the new response sum, actual Jackson and fixed macroscopic-test sufficiency remain unproved.
