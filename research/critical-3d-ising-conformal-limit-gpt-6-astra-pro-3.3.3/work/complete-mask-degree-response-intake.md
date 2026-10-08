# Exact intake of the complete-mask degree-response budget

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. The historical obstruction to freely iterating FC remains correct. The present [QF theorem](full-mask-quintic-budget.md) now controls the complete degree-at-most-five increment, while the arbitrary-degree and full-posterior tail remain open. RDI11 is a separately proved AP weighted-response combination, also independently checked by the coordinator; its inverse-factorial weights do not close DI5.

2026-10-07 UTC. Ising 3.3.3, non-author reader audit_current_mixing. This is a read-only intake and finite-interface calculation; no peer, unit, index or remote file was modified. The AB author and its review are read as mathematical texts, not as authoritative acceptance labels.

**Decision.** AB1–AB11 are correct in their stated scope. In particular the bad-mask cost is paid once, the forced-mask identity preserves the original spin law and all remaining mask bits, and the ferromagnetic dimer calculation is a genuine dimension-uniform Jackson theorem. None gives the missing all-degree estimate for the actual critical marginal. Sections 6–7 below spell out two useful compatibility checks: a conditional full-original-mask consequence of DU/RY, and the exact all-pins mixed-raising operators in the same dimer family. They are not claimed as unconditional new critical-model tail bounds.

## 1. Current source pin and exact reading scope

The GitHub connector resolved remote main to
\[
 \texttt{b9d27e43ef76af11e94510a562fdfc328906085d}.
\]
The requested short pin resolves to
\[
 \texttt{0d8319c926cf651c90d84d506d61cc55bd54e430}.
\]
All three requested files were fetched in full at both commits; their bytes and blobs agree exactly. The compare response has three intervening commits and 26 changed paths, none within Ising 3.3.1. Thus this is also the newest degree-response text of that unit at the observed current head, not an assumption based on its ENTRY.

The peer prefix below is
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/.

| Peer path | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| work/d8e193-all-degree-schur-intake-and-budget.md | 17206 / 196 | 969f7d01b954d8e4c289685b22693e3d74cdc155963d7156a6cfc6cd670ca5fb | 3681345e054af065266abe0aa3c6cc05b4581eed |
| work/review-all-degree-schur-intake-and-budget.md | 18856 / 170 | f800a80672d97ee583802eaee2e1b67d5032d251dac9f6a741d324db0cc68e47 | aa4749f204ac7424657362e4e00c31bfdca31db7 |
| output/degree-response-and-plane-frontier-2026-10-08.md | 12886 / 281 | e0daaf7e13bf455a364c86755a1127dbda3338a78e86ea86788ffdb6b748506f | e608f185292c9dacc5cc3415b5895f77818db9cf |

Exact copies and retrieval bindings are in sources/source-manifest.json. All three files were read completely. AB1–11 and its complete review were independently reconstructed below. The output's degree sections agree with the proof; its separate plane-frontier, ordinary-fold and historical-publication sections were read for scope but are not newly adopted mathematical inputs. This note is not a fresh audit of those other routes or of their artifact gates.

Necessary dependencies were reopened as follows; dependency-identities.json records every complete path, SHA256, blob and byte count:

- DS: published all-degree-top-schur.md, 12242 bytes / 226 lines, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9, complete proof reread. Its original mechanism is the prior TC random-block argument, now with the improved occupied-block exponent; that attribution is retained.
- FC: published full-mask-cubic-upper-budget.md, 20201 bytes / 357 lines, blob 870dc3eb7f17766d8f3598a15075a69361208fdd, full text and FC1–25 reread.
- RJ: source-obstruction-memo.md, 16415 bytes / 184 lines, blob d131ffbcd5a360385a30bd0d08837992d3e51eb9, full text read and its displayed finite calculations recomputed. The literature-access section was read as its author's bounded search report, not as a new primary-paper audit.
- These three exact blobs were additionally verified through fresh connector fetches at AB's own fixed source commit d8e193435e166080505cf25d84a2390e8a26f89d; the local readback copies match.
- FB: full-mask-far-row-factorial-budget.md, 9790 bytes / 277 lines, blob 9697bc826cd3bc51b40f279da1c8e077bfb47168, entire proof freshly reread. Its factorial argument had also been independently audited in the preceding FA task.
- DU: down-up-flag-reduction.md, 16999 bytes / 260 lines, blob 27bf161e1f034decd3925161021e6002cad9a15a, full finite-Hilbert reduction read, including DU12–23.
- RA: single-coordinate-raising-certificate.md, 9130 bytes / 165 lines, blob 69a97935846aab190f7358c29a066ba088aaea87, complete fresh read; the earlier owned full audit is retained.
- RY: raising-reordering-reduction.md, 16266 bytes / 287 lines, blob af4189eb18131f8afc080ee3d5d43c4a230fc33a, entire text read; RY1–20 independently recalculated here. RY21–24 retains its previously published paired-defect input; no fresh full upstream paired-defect audit is asserted.
- HF: schur-field-hessian.md, 8361 bytes / 119 lines, blob a6cbd7654161569aa0bba18468a1538de6cf9610, complete owned independent audit just completed. Its frozen review is audit-mixing/schur-field-review/review-schur-field-hessian.md, SHA256 7a78e896c9ec0becb5a544a59cf0d90af94b73bb442eec44bd2283c452ab33e9.
- CR: covariance-row-pruning-at-039ece10.md, 22312 bytes / 418 lines, blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433. CR5–13 were directly reopened for Section 6; the earlier complete independent audit is not represented as a fresh full read here.

No new primary theorem or numerical calculation is required for the reconstructions below. The original normalized DSS pin inequality and the already used all-pinned Dobrushin gap enter Section 6 with their existing CR/DU provenance, explicitly distinguished from the missing higher-layer estimate. None of the speculative 2026 literature leads is imported.

## 2. DS adoption and its precise norm

Let the original pair-Ising graph have maximum degree D, coupling bound J_*, and arbitrary fixed spin pins. For a deterministic observed B, all lower raw coefficients may vary. DS gives
\[
 \inf_{\ell\in V_{k-1}}
 E\left(\ell+\sum_{|S|=k}b_S\sigma_S\right)^2
 \ge c^k\sum_{|S|=k}b_S^2,\qquad
 c=\theta(1-\theta)^D e^{-2DJ_*}.
 \tag{DI1}
\]
This is a simultaneous coefficient-vector bound for the ordinary L² Gram quotient.

The density proof is sound. Conditional independence is used only after conditioning on every original spin outside the auxiliary retained blocks, not merely on the other observed spins. A block C has density at least exp(-2DJ_*|C|) relative to uniform measure, independently of exterior pin signs. Placing this comparison inside the distance to all lower block polynomials gives the full quotient matrix inequality. Distinct tensor degree allocations are orthogonal; within an allocation the vector inequality retains cross terms.

For each size-k support S, the Bernoulli event selecting S and excluding all its other observed original-graph neighbors has probability at least theta^k(1-theta)^(Dk). On that event the union of blocks touched by S is exactly S. The density cost is therefore exp(-2DJ_*k), not exp(-2DJ_*k²). Nonnegative coefficient sums can be averaged support by support; no simultaneous isolation of all S is assumed.

Full support makes the lower Gram invertible. If
\[
 r_{S,B}=\langle X-P_{<k,B}X,\sigma_S\rangle,
\]
then the exact layer increment is r^T S_{k,B}^{-1}r and is at most c^{-k} sum_S r_{S,B}². The response depends on the entire B. The theorem provides no upper bound on it uniform in k.

## 3. The complete original mask and the once-only exceptional cost

Use the original zero-field critical free state and independent rational bulk mask
\[
 w_x=e^{-|x|^2/(2N^2)},\quad
 \lambda_N=\sum_xw_xG(x),\quad W_N=\sum_xw_x,\quad
 \pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N}.
 \tag{DI2}
\]
Let X be a deterministic nonnegative summable spin-linear source in that same law and V_X=EX². At each fixed real N and alpha, m=sum pi_x<infinity, so the full countable-lattice mask B is finite almost surely.

For that realized B, the raw monomials are a basis of all functions of sigma_B. Thus, with g_B=E[X|sigma_B],
\[
 \operatorname{Tail}_d
 =E_B\|g_B-P_{\le d,B}X\|_2^2
 =\sum_{k>d}E_B\|P_{k,B}X\|_2^2.
 \tag{DI3}
\]
Here P_{k,B} denotes the actual orthogonal degree layer, not the raw span of degree-exactly-k monomials. Every summand is nonnegative. Oddness removes even layers only in this unpinned zero-field experiment.

The original full covariance-row event is
\[
 \mathsf G=\left\{\sup_{z\in B}\sum_{x\in B\setminus z}G(z-x)\le q_0\right\},
 \quad q_0=1-\eta/2,\quad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
FB proves, on a common all-real scale tail and all 0<alpha<=alpha0,
\[
 P(\mathsf G^c)\le C\alpha^3\varepsilon_N,\qquad
 \varepsilon_N\le C[N^{-1/2}+N^{11/6}e^{-cN^{1/12}}]\longrightarrow0.
 \tag{DI4}
\]
For clarity, its extra strength factor comes from retaining the nonnegative factorial remainder
\[
 \prod_j(1+\xi_j(e^{sa_j}-1))-1-\sum_j\xi_j(e^{sa_j}-1).
\]
Its expectation is at most A²e^A/2, A<= (e-1)s alpha. On Z>=h with sh>=3 it is at least e^{sZ}/2. Therefore the far-row probability is at most C(alpha L)²e^{-cL}. Multiplying by the actual selected-root mass m supplies the third alpha. The near event requires three distinct selected sites and already has cubic strength. Nothing is forced in DI4.

The entire tail on every mask is at most V_X. Split DI3 into good and bad masks before summing layers. Applying DI1 only on good masks gives precisely
\[
 \operatorname{Tail}_d
 \le C\alpha^3\varepsilon_NV_X
       +\sum_{k>d}c^{-k}\mathcal R_k,\qquad
 \mathcal R_k=E_B\!\left[1_{\mathsf G(B)}
                   \sum_{\substack{S\subset B\\|S|=k}}r_{S,B}^2\right].
 \tag{DI5}
\]
The bad cost occurs once, not once per degree.

For every deterministic finite S, forcing its bits to one and retaining all original independent probabilities elsewhere gives B^(S). Independence yields exactly
\[
 \mathcal R_k=\sum_{|S|=k}\pi_S
 E\!\left[1_{\mathsf G(B^{(S)})}|r_{S,B^{(S)}}|^2\right],
 \quad \pi_S=\prod_{i\in S}\pi_i.
 \tag{DI6}
\]
This conditions the mask, not the spins. Both its good event and its optimum against all lower degrees must remain inside that conditional expectation. Using the unforced bad probability DI4 for each forced event, or replacing r by a function only of S, would be a new unjustified step. AB makes neither substitution.

At fixed scale, |r|²<=V_X by projection contraction and ||sigma_S||=1, so
\[
 \sum_{k\ge1}c^{-k}\mathcal R_k
 \le V_X E[(1+c^{-1})^{|B|}-1]
 \le V_X(e^{m/c}-1)<\infty.
 \tag{DI7}
\]
The product-generating-function bound is valid on a countable set by monotone convergence. It permits fixed-scale closure. It is not uniform in N: when alpha/lambda<=1, m>=alpha W/(2lambda)>=c alpha N. The allowed alpha_N=N^{-1/4} branch therefore has m>=cN^{3/4}.

The free-box/source/window order in AB is adequate: fix N,alpha and finite supports; take the free outer limit using fixed finite Gram inverses; remove the summable source cutoff by its deterministic l¹ tail; then couple the windows to the one full mask, which eventually agrees with its restriction. DI7 supplies fixed-scale domination of the response sum. It does not exchange the scale limit with the degree sum.

## 4. The first nonlinear layer and the failed iteration premise

For k=3 in the odd experiment, P_<3 is the complete linear predictor. Write b=G_B^{-1}F_B, F_i=EX sigma_i. On a good mask C_B=G_B-I has nonnegative off-diagonal entries and norm at most q0. With R_B=(I-C_B)^(-1),
\[
 |b|\le R_BF_B,\qquad
 F_B+G_B|b|\le2R_BF_B.
\]
This is a nonnegative resolvent envelope; it does not assert positivity of G_B^{-1}. The residual remains an original signed spin-linear source and its triple response is a fourth cumulant. FC's pairing bound then gives
\[
 \sum_{|S|=3}r_{S,B}^2
 \le C\|C_BF_B\|_2^2.
\]
Averaging its exact row-square expansion retains
\[
 \sum_{k\ne i}\pi_k\pi_i(1-\pi_i)G_{ki}^2F_i^2
\]
beside the distinct-index mean square. The original distinct cubic features do not remove this repetition introduced by the valid upper contraction. This reconstructs
\(\mathcal R_3\le CV_X(\alpha^3+\alpha^2N/\lambda_N)\), with the usual good-event restriction harmless in the upper bound.

At k=5 the complete lower predictor has arbitrary cubic terms. Its residual is no longer a signed original spin-linear source to which that envelope proof applies. DS controls the inverse next Gram, not the resulting higher response.

The cited three-leaf star has A=t(1+t²)/(1+3t²), cubic coefficient B=-2t³/(1+3t²), and optimal linear coefficient b=t/(1+2t²). Thus A-b=2t⁵/[(1+3t²)(1+2t²)] and the half-gradient A-b+B sigma_j sigma_k has both signs. This is a valid obstruction to iterating positive-residual DSS, not a counterexample to approximation.

A hypothetical uniform \(\mathcal R_k\le A V_X(K\alpha)^k\) for odd k>=5 would indeed close a geometric tail when K alpha<c. AB does not prove it. Its all-strength bad-mask improvement is compatible with the later FA/BCU extension for the special same Gaussian target; it neither changes FC's arbitrary-positive-target repeated-index term nor supplies degrees above three.

## 5. The dimer Jackson theorem is genuine

For m independent zero-field ferromagnetic edges with t=tanh J in (0,1/2), the pair law is (1+txy)/4. For the one top raw monomial T=product_j x_jy_j,
\[
 R=\prod_j(x_jy_j-t)
\]
differs from T by smaller raw degree. In any monomial of degree below 2m, some pair contributes only 1,x or y, each orthogonal to xy-t. Product independence proves orthogonality to every lower monomial. Thus the exact top ordinary Schur value is
\[
 S_{2m}=(1-t^2)^m.
 \tag{DI8}
\]
This is real exponential degeneration of the coefficient norm.

For the positive heat-bath operator H=sum_i(I-E_i), the pair eigenvectors 1,x+y,x-y,xy-t have eigenvalues 0,1-t,1+t,2. Its orthogonal raw layers are degree 0, the entire span{x,y}, and span{xy-t}. Replacing xy by (xy-t)+t and conversely is triangular, so the tensor decomposition by total block degree is exactly the global raw filtration.

The full generator is the sum of pair generators. Therefore its quadratic form on the whole space, including every low/high component, satisfies
\[
 H\succeq(1-t)\mathcal N_{\rm raw},\qquad
 \|f-P_{\le d}f\|_2^2
 \le\frac{\mathcal E_\nu(f)}{(1-t)(d+1)}.
 \tag{DI9}
\]
The inequality holds uniformly in m and d. It does not use a density comparison to independent individual spins. In particular it proves that DI8 is not a Jackson obstruction. The finite induced-edge model is not a claim about the homogeneous critical free state.

## 6. Conditional compatibility with DU/RY on the unchanged full mask

The difference between q0 and the older retained threshold 1/2 is a constant-range issue, not a change in the finite algebra. Here is an exact conditional bridge; its additional premise is prominently retained.

**Extra hypothesis H.** On every finite actual observed marginal whose original covariance row is at most q0, and after every further pattern of pins within that same observed set, there is a common positive nondecreasing sequence Lambda_i tending to infinity with
\[
 \mathcal E_\nu(f)\ge\sum_{i\ge1}\Lambda_i\|P_if\|_\nu^2.
 \tag{DI10}
\]
The constants and sequence are independent of the observed set and outer box. This is not established by AB, DS, RA or HF. For example the pin-uniform DU frame with constant C0, together with gap g0=1-q0, would prove it with
\(\Lambda_i=(g_0/C_0)\sum_{j=1}^i1/j\), or DU's stronger power sequence. RY's pin-uniform mixed bound is another sufficient input when its reciprocal sum diverges.

The existing normalized DSS input does give, on every full good mask, a symmetric influence majorant G_B-I with row and column sums <=q0. Zero-field spin flip and telescoping all-minus to all-plus pins give |m_v|<=q0, even after further pins inside that set. Consequently the one-site conditional variance is at least 1-q0², and the standard already-used all-pinned Dobrushin gap is at least 1-q0. None of these first-order facts is DI10.

For the positive spin-linear target, the same DSS estimate bounds the posterior half-gradient at v by F_v, at every configuration of the other observed spins. Thus
\[
 \mathcal E_{\nu_B}(g_B)\le\sum_{v\in B}F_v^2.
 \tag{DI11}
\]
Applying DI10 mask by mask on the original good event yields its tail at most Lambda_{d+1}^{-1} times DI11. On bad masks use the full variance once as in DI5. Finally the genuine covariance rank-one inequality
\(FF^T\preceq V_XG\), and the Gaussian weighted Schur estimate
\(\|\Pi^{1/2}G\Pi^{1/2}\|\le\alpha\), imply
\(\sum_v\pi_vF_v^2\le\alpha V_X\).
Taking the rank-one operator norm, not a trace, is essential. We obtain
\[
 \boxed{\quad
 \operatorname{Tail}_d
 \le V_X\left[C\alpha^3\varepsilon_N+
                   \frac{\alpha}{\Lambda_{d+1}}\right].
 \quad}
 \tag{DI12}
\]
This is a same-spin-law, same-source, same-original-mask implication with no deletion and no change of normalization. It holds on the all-real scale tail for all 0<alpha<=alpha0, conditional on H. Its finite and outer/source/window limits are the same ones already checked in Section 3; no coefficient bound or infinite-mask projection is assumed.

If H is proved only for the q<=1/2 retained class, it cannot simply be inserted at q0>1/2. Nor does DI12 provide an O(alpha³) tail uniformly in fixed degree as alpha tends to zero: that use requires Lambda_{d+1} at least of order alpha^-2. For each fixed alpha, it does imply \(\lim_{d\to\infty}\limsup_{N\to\infty}\operatorname{Tail}_d/V_X=0\) for nonzero targets, with the scale limit taken before degree. Macroscopic finite-test sufficiency remains separate.

This clarifies the useful connection among the papers. AB exposes an all-degree response route; DU/RY exposes a full-energy route that avoids estimating every raw response separately. HF translates the mixed-operator gap into a Schur-energy field curvature. Neither route presently estimates its missing input in the actual model.

## 7. Exact all-pins mixed blocks in the same dimer family

This finite calculation makes the compatibility more explicit without claiming a new critical theorem. For a zero-field dimer x,y put R=xy-t. The off-diagonal mixed operator
\(K_{xy}=C_x^*C_y-C_yC_x^*\)
acts on its local raw layers by
\[
 K_{xy}|_{E_0}=tI,\qquad
 K_{xy}|_{E_1}=-tI,\qquad
 K_{xy}|_{E_2}=tI.
 \tag{DI13}
\]
For example C_y x=R, C_x^*R=y-tx, C_x^*x=1, so K_xy x=-tx. Also C_y y=0 and C_x^*y=t, giving K_xy y=-ty. At the top C_x^*R=y-tx and C_y(y-tx)=-tR, so K_xy R=tR. The degree-zero calculation is its covariance t.

In the product of dimers, the total raw flag is the tensor flag already proved in Section 5. Each C_v acts on its own block, and mixed K_uv is exactly zero for different blocks. Thus in every total degree the off-diagonal operator matrix has only disjoint two-coordinate blocks, with norm at most t:
\[
 \sum_{u\ne v}\langle h_u,K_{uv}h_v\rangle
 \le t\sum_v\|h_v\|^2.
 \tag{DI14}
\]
This proves RY8 with L_r=t simultaneously in every layer.

Any signed pins leave a product of unpinned zero-field dimers and independent biased single spins. Different blocks remain independent; a singleton has no off-diagonal pair. Hence DI14 persists after every pin pattern. Every remaining conditional variance is at least 1-t². RA/RY therefore give a genuine common frame bound
\[
 \sum_vP_{D_{v,i}}\preceq
       \frac{1+t}{1-t^2}\,iI=\frac{i}{1-t}I.
\]
The exact heat-bath tensor proof gives the stronger DI9 directly, also after pins: a biased independent singleton has eigenvalue one on its centered degree-one layer. No zero-field parity simplification is improperly imposed on those pinned singletons.

This all-pins verification is a compatibility calculation in AB's already identified family. It does not extrapolate product-block independence to the actual observed marginal. DS obtains independence only after revealing exterior spins; its orthogonal layers then depend on that exterior configuration. Averaging them is exactly the unresolved global-frame issue, not the unconditional tensor decomposition used here.

## 8. Precise remaining mechanism

The actual target is still an all-pins estimate on the cross-coordinate raw quotient, for example RY8 with bounds L_r making
\[
 \sum_i\left[\sum_{r<i}(1+L_r)\right]^{-1}=\infty.
\]
A uniform bound or logarithmic growth in L_r would suffice; an exponential or polynomially superlinear accumulated cost does not. No such estimate follows from the ordinary top-degree Gram lower bound.

HF supplies exact finite identities: for a fixed top-coefficient class the minimizing representative satisfies p'_v=-C_v^*p, and its unnormalized mixed Hessian is the bilinear operator \(K_{uv}+B_uB_v\). At an unpinned spin-flip zero-field point B=0; after pins the B product and the normalized mean/covariance corrections remain. A bound on two-spin covariance of the original Ising law does not control this curvature for arbitrary signed polynomial classes. In particular p² reweighting is not shown to preserve the original pair-ferromagnetic linear-field class to which DSS applies.

The known first-layer RY estimate uses the specific paired fourth-defect contraction in the unpinned ferromagnet. It is not an all-layer or all-pins theorem. Reciprocal-law duality likewise does not preserve ferromagnetism of an observed marginal, although it preserves absolute conditional influences. These facts delimit what a subsequent mixed-block proof must actually add.

No positive fourth amplitude, full nonlinear posterior tail, CP17, fixed-power full-law convergence or conformal covariance has been obtained by this intake. The new peer proof is a valid sharpening of the exact research interface; the remaining response or field-curvature bound is not silently promoted to an established input.

