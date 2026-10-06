# Independent audit of the even Taylor surplus and radial cancellation

Research date: 2026-10-06. Reviewer: the amplitude-flow branch of Ising 3.3.2 batch 11. No other unit or author's file was modified by this reviewer.

## 1. Final artifact, correction history, and verdict

The reviewed final artifact is `/workspace/scratch/721cd34a7607/batch11-source-even-taylor-surplus.md`, SHA256 `cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9`, 24,232 bytes. The complete first reading used the preceding draft with SHA256 `d63aeecd059013ed84bc8bdad69692f97752d60eb8802627dd7f04871af99a2e`, retained by its author as `batch11-source-even-taylor-surplus-draft1.md`.

One concrete correction was identified and made by the author. The first term in the pairing bound for the even source order E[m²] in ES9 needed a factor 2. The correct expression is

\[
\mathbb E m^2\le e^{z^2v_f/2}(2z^2v_f+z^4v_f^2).
\]

The author's own contemporaneous arithmetic check found the same coefficient. The corrected bound retains every uniform-integrability conclusion used later. No other mathematical correction is requested.

**Final verdict: passed after that correction.** The reviewer read and checked all of Sections 1–10, equations ES1–ES29, including ES25a. The ordered-pair cancellation, surviving positive measure, repeated labels, infinite-volume passage, weighted source tails, four-label endpoint, wiring correction, and heat-error signs all pass. This review is frozen for the final fingerprint above.

## 2. Normalization, parity, and switching

For the finite zero-field graph, each even ordered list has weight z^m(∏f_p)g_A/(m!M_f(z)). Summing over the list gives E[Y_f^m], then summing all even m gives exactly M_f(z), so the displayed distribution has total mass one. Conditional current normalization is also correct:

\[
g_A\,\mu_\varnothing(n_0)\mu_A(n_1)
=w(n_0)w(n_1)/Z_\varnothing^2
\]

on the specified boundaries. No source partition function remains to be estimated after this cancellation. Terms of zero source correlation on a disconnected graph have zero mixture weight.

Every finite total-current component contains an even number of original marked labels, counted with multiplicity. Parity reduction affects the boundary set but does not delete a label. Marked singleton vertices count as components even when all incident current counts vanish, consistently with the paper's self-connection convention. Thus every marked component has at least two labels and c_C(c_C−2) is nonnegative. In particular four coincident labels contribute 8 rather than being erased.

At fixed current sum, the usual red/blue edge-copy switching preserves the total weight whenever the new boundary is feasible. Taking the switched pair to be the sites of two distinct label indices yields ES4. Distinct indices may carry the same site: in that case the pair boundary is empty, the self-connection is certain, G(u,u)=1, and both sides equal g_A. This checks the repeated-label case directly.

## 3. Ordered-pair cancellation and the positive surplus measure

Summing ES4 over ordered index pairs i≠j gives a multiplicity m(m−1). After division by m!, the remaining list has coefficient 1/(m−2)!. Its even Taylor sum is M_f(z), which cancels the ensemble denominator. The chosen first and second labels supply Σ_(u,v) a(u)f_u f_vG(u,v). Hence

\[
\mathbb E\sum_i a(p_i)(c_i-1)
=z^2\sum_{u,v}a(u)f_u f_vG(u,v).
\]

There is no factor 1/2 because the selected pairs are ordered. Selecting just one label similarly gives EΣ_i a(p_i)=zΣ_u a(u)f_um_u. The remaining odd Taylor series is E[σ_u sinh(zY_f)], equal to the tilted numerator by spin flip.

Subtracting the one-label intensity from the ordered-pair identity proves ES7. Its left side has nonnegative weights c_i−2, so it defines a positive marked measure for every nonnegative a. Taking a=1 gives its total mass D_f(z)=z²v_f−zM_f′/M_f. This is a complete Taylor-sum cancellation, not a statement with a fixed list's normalizer artificially held constant.

The rooted-Palm identification also checks. Selecting one counted label at u has intensity zf_um_u, and deleting it from the ordered list produces the preceding odd-list rooted ensemble. The root multiplicity is c_i−1. Its intensity is not the linear-pair weight f_u(Gf)_u; preserving this distinction is essential to ES7.

## 4. Source-order bounds and the native limiting sequence

Let s=z²v_f/2. Pairing and M_f(z)≥1 give

\[
\mathbb E m^2
\le\sum_{n\ge0}(2n)^2s^n/n!
=4e^s(s+s^2)
=e^{z^2v_f/2}(2z^2v_f+z^4v_f^2).
\]

This establishes the corrected ES9. A useful explicit fourth-order bound is

\[
\mathbb E m^4\le16e^s(s+7s^2+6s^3+s^4).
\]

Because S≤m², the latter bound gives uniform integrability of S on bounded tilt intervals when v_f is bounded. Higher fixed source-order moments follow from the same convergent series; no convergence theorem uniform in an increasing number of current sources is being assumed.

For every fixed finite list, the retained critical-current input gives finite marked components almost surely and local free-box convergence. An event prescribing such a finite component includes its finite internal connectivity and zero counts on its boundary-crossing edges. It is therefore a cylinder event. Exhausting possible finite components passes the marked connectedness and wiring observables. On the nearest-neighbor lattice, absence of an infinite positive path implies component finiteness by local finiteness. This reasoning fixes the source list before taking the thermodynamic limit.

For a fixed real N, truncate f_N in ℓ¹ while keeping b_N from the infinite state fixed. The spin sums converge uniformly; the MGF and list probabilities converge; their limiting probabilities sum to one. Pointwise convergence of masses on the countable set of lists is therefore total variation convergence. Conditional on a fixed list, its infinite current law no longer depends on this source cutoff, so the full list/current mixtures converge in total variation as well. The finite-cutoff variances are at most one by the positive covariance comparison. The source-order bounds consequently remain uniform.

The unbounded radial weights require an additional check, and the draft supplies it correctly. For a≥0 with Σ a f_N(Gf_N)<∞, the ordered-pair identity bounds EΣ a(p_i)(c_i−1), which dominates the absolute one-label and surplus sums. Replacing a by its high-location tail makes the right side tend to zero uniformly over increasing source cutoffs. For the source-order tail m>K, choosing the ordered pair leaves precisely the even Taylor tail of order greater than K−2, controlled uniformly by pairing. Thus q_N, |q_N−k_N|, and each fixed power of q_N are admissible. Gaussian ℓ¹ summability makes their right sides finite at each fixed N. These arguments precede the large-scale and small-tilt limits.

## 5. Exact radial cancellation and its sign

For f_N normalized to variance one, μ_N=f_N(Gf_N) is a probability, E_(μ_N)q_N=k_N, and dot f_N=(q_N−k_N)f_N. Putting a=q_N−k_N in the ordered-pair identity yields zero. On the other hand, differentiation of log M_N gives the one-label sum EΣ a(p_i). Subtracting the zero ordered-pair sum produces

\[
\dot{\log M_N(z)}
=-\mathbb E\sum_C(c_C-2)\sum_{i:p_i\in C}(q_N(p_i)-k_N).
\]

This is ES12 with its correct minus sign. Components with zero labels have empty inner sum, and components with two labels have zero coefficient. Every explicit surviving marked contribution has at least four labels. This cancellation does not suppose that distinct current components are independent or can be spatially translated separately. They remain coupled under the original ensemble.

The normalizer D_N(z)>0 because the four-coincident-label lists contribute positive mass for every fixed positive z and nonzero source. Weighting each selected label by (c_i−2)/D_N(z) therefore gives the genuine probability measure of ES13. Applying ES7 site by site yields its marginal D_Nν*(x)=z²μ_N(x)(1−ρ_N,x). Since E_μ(q_N−k_N)=0, the centered covariance and MGF derivative in ES15 follow with exactly the displayed signs.

## 6. Four-label endpoint and all factors

For four labels, sum the three partner-switching equations from a fixed first label. Its component contains either two or four labels, and c_1−1=1+2·1_(all four connected). Hence the sum of the three pair products minus the fourth spin moment equals twice g_A times the all-connected probability. This proves −κ₄=2U₄, including every coincidence.

On the four-label one-component event the surplus is 8. Multiplication by the Taylor coefficient z⁴/4! and the identity B_N=2Σ f_N(𝒑)U₄(𝒑) gives

\[
D_N(z)=B_Nz^4/6+O_N(z^6).
\]

The limiting four-label configuration has density (2/B_N)∏f_N g_A times its two-current law restricted to all-connected labels, followed by a uniform choice of one of the four indices. To check the selected-index factor directly, the original surplus weight for each index is 2z⁴/(4!D_N), which tends to 1/(2B_N), equal to (2/B_N)/4. The higher-source contribution is O_N(z²) after normalization; the weighted radial tail is controlled by the same Taylor-tail argument used above.

Permutation symmetry then gives ν*_(N,0)(x)=μ_N(x)a_N(x)/B_N. Differentiating the four source factors, with the normalization derivative retained, gives dot log B_N=4(qstar_N(0)−k_N). This is a fixed-N endpoint statement and involves no exchange of z↓0 with an infinite scale integral.

## 7. Exterior wiring retains a symmetric cross-component correction

Deleting the internal edges of W and wiring its vertices merges exactly the original components that meet W. A first-entry path from an exterior site uses no deleted internal edge; a label already in W is connected by a length-zero path. Components avoiding W are unchanged.

Writing c_j for their label counts and A_j for their signed marked sums, elementary expansion gives

\[
C_W(C_W-2)-\sum_j c_j(c_j-2)
=2\sum_{j<k}c_jc_k,
\]

\[
(C_W-2)A_W-\sum_j(c_j-2)A_j
=\sum_{j<k}(c_kA_j+c_jA_k).
\]

The second expression has a plus sign between the two ownership terms. It does not cancel by antisymmetry. Counting a selected root label in W gives ES23: if it is in C_j, the nonroot labels meeting W number Σ_(k≠j)c_k, and there are w_j eligible root indices. The global linear-pair centering does not annihilate this cross-component expression. These identities correctly preserve the extra term introduced by wiring.

## 8. Scalar mass, heat signs, and the residual radius

For the retained variance-one scalar canonical masses p_j, direct differentiation gives

\[
D_N(z)=\frac{z^4}{2}\sum_j\frac{p_j^2}{1+p_jz^2/2},
\qquad B_N=3\sum_jp_j^2.
\]

The Gaussian canonical coefficient cancels. Since 0≤p_j≤1, the two bounds in ES24 have constants 1/[6(1+z²/2)] and 1/6 exactly as stated. Differentiation on compact real intervals follows from Σp_j²<∞; no scale limit of the root masses is used.

The retained heat identity for log M_N is −c_ND_N+z²L_N+ε_heat. Equating it to −D_N(qstar_N−k_N), and using c_N+k_N=3, gives

\[
qstar_N(z)=3-z^2L_N(z)/D_N(z)-\varepsilon_{\rm heat}/D_N(z).
\]

Thus the heat-error sign in ES25 is negative. With H_N=z²/2−log M_N, one has dot H_N=D_N(qstar_N−k_N), Xi_N=D_N/H_N and Theta_N=z²L_N/H_N. Consequently Theta_N/Xi_N=3−qstar_N+ε_balance/Xi_N when ε_balance=−ε_heat/H_N, agreeing with ES25a.

At fourth order, ε_heat=−e_Nz⁴/24+O_N(z⁶). This gives qstar_N(0)=3−3d_N/B_N+e_N/(4B_N), so the apparently reversed sign in ES27 is correct. These checks agree with the exact own-unit variance-cancelled heat equation.

Since qstar_N≥0 and L_N>0, ES24 bounds qstar_N above by 3+C_Zexp(−cN)/B_N on 0<z≤Z. The z⁴ factors cancel, so the bound is uniform also near zero. The native Binder lower bound makes the error logarithmically integrable. Together with 0≤k_N≤3 and D_N≤B_Nz⁴/6, this yields the factor 1/2 in ES28. It does not prove integrability of B_N itself.

## 9. The scalar convergence condition has the claimed scope

Integrating ES15 makes a finite signed primitive of D_N(z_j)(qstar_N(z_j)−k_N) equivalent to convergence of log M_N(z_j). Pairing supplies tightness, uniform exponential moments, and locally bounded entire MGFs. For a distinct positive determining sequence z_j→0, two entire subsequential limits agreeing on all z_j agree everywhere by the identity theorem. This proves the stated scalar full-family equivalence. The converse follows from the same uniform exponential moments.

There is no claim that the improper signed integrals have been shown to converge. Positive mass of the surplus and a bounded residual radius do not order that radius relative to k_N. The normalized Gaussian scalar criterion also leaves the joint field law, fixed pure-power amplitude, non-Gaussian limiting defect, OS properties, and conformal covariance to be established.

## 10. Source audit and reading depth

The reviewer read the complete even-ensemble draft, the earlier rooted construction's finite normalization/switching arguments and complete fixed-source passage, and the complete frozen radial-response note. The retained scalar Lee–Yang and Gaussian gradient-energy proofs were read in full earlier in this batch; their canonical conventions and variance-cancelled heat equations were rechecked for ES24–ES27.

The primary checkpoints independently reopened were [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Sections 3.1–3.2, especially Lemma 3.3, (3.6)–(3.11), and footnote 3, and [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Section 2.1, Lemma 2.3 and the finite-even-source weak-limit paragraph preceding Theorem 2.4. Their finite-source assumptions agree with the application. The finite switching proof is also self-contained in the retained own-unit counting argument.

The underlying critical-continuity theorem is an already adopted input; its complete primary proof was not reconstructed anew here. Panis's near/far-pair mixing theorem was not extended to a general even source set. No four-dimensional triviality result or uniform growing-source current theorem was imported. The primary check supports the stated fixed-source localization order and preserves these proof boundaries.

The corrected ES9 coefficient is the only requested mathematical change. All later estimates and the original unresolved obligations retain their stated scope.
