# Nonauthor review of the magnetic-amplitude note

**Unit:** Ising 3.3.9. **Batch:** 04. **Reviewer:** zero_geometry. **Date:** 2026-10-08 UTC. **Author branch:** magnetic_amplitude.

**Verdict:** MA1--MA26 pass within their stated finite-graph, finite-forest and calibration scopes. No mathematical correction was found. The local insertion estimate is valid, the forest statement genuinely controls arbitrary signed quadratic tests, and the 605 walk count gives the stated strict comparison with the regular-tree threshold. These results supply no new scale-uniform positive fourth amplitude for the original cubic critical model.

The author directly confirmed the frozen snapshot before this review began. The complete [proof](../work/magnetic-amplitude.md) and [author handoff](magnetic-amplitude.md) were read. The saved exact-check stdout was also read. The checker was not executed; its separate static review belongs to root.

| Frozen artifact | Git blob | SHA256 |
|---|---|---|
| `work/magnetic-amplitude.md` | `c65abcbe3b924c56fd3aaf15108b8d6e78120d76` | `8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25` |
| `check/magnetic_amplitude.py` | `130410404f41c607ac403415ba248050a77240fb` | `f7cbb5c3df90d4de0ac8807e506ac0ca9b657fb39d467aeb7d0a22b015763607` |
| `output/magnetic-amplitude-check.txt` | `bb8d32deece2e36b1da963f2785a605f609ee702` | `7846b9e78af9f7648f043d9b02e8465d4e86b94300ea199605a99c8f89c01f60` |

No author file, other unit, existing proof, test output, repository reference or forum item was modified by this review.

## 1. Finite thermal derivatives and the insertion constant

### Thermal algebra: MA1--MA5

The field in MA1 is the coefficient of the spin in the exponential. Holding it fixed while differentiating in \(\beta\) therefore introduces no extra field derivative. At zero field,
\[
 \operatorname{Cov}(M^2,\sigma_u\sigma_v)
 =\kappa_4(M,M,\sigma_u,\sigma_v)+2F_uF_v.
\]
This verifies both the sign and the factor two in MA3. It requires neither a constant row sum of \(G\) nor translation invariance.

At positive fields the exact expansion is
\[
 \operatorname{Cov}(\sigma_i,\sigma_u\sigma_v)
 =\kappa_3(\sigma_i,\sigma_u,\sigma_v)+m_uC_{iv}+m_vC_{iu}.
\]
An undirected edge contributes both endpoint terms to \(C\mathsf Jm\), once each, so MA4 has the correct matrix and no missing factor. GHS is used only for its entrywise third-cumulant sign at nonnegative fields. Differentiating that cumulant along \(tw\) and summing \(w_i\) gives the coefficient in MA5. Spin flip makes the contracted third cumulant odd in \(t\), hence the fixed-graph remainder is \(O(t^3)\). The note correctly supplies no source-scale-uniform radius for this expansion.

### Switching and repeated marks: MA7

The source normalization and repeated-mark treatment can be checked directly at the unnormalized level. Write
\[
 \mathcal W_{A,B}(E)
 =(Z_{\varnothing}^{\rm cur})^{-2}
 \sum_{\partial n_1=A,\ \partial n_2=B}
    w(n_1)w(n_2)\mathbf1_E,
\]
and put \(S=\{a\}\triangle\{b\}\triangle\{u\}\triangle\{v\}\). All four marks are retained as labels, even when their vertices coincide; connectivity is reflexive on the full vertex set.

Finite switching gives
\[
\begin{aligned}
 G_{ab}G_{uv}&=\mathcal W_{S,\varnothing}(u\leftrightarrow v),\\
 G_{au}G_{bv}&=\mathcal W_{S,\varnothing}(b\leftrightarrow v),\\
 G_{av}G_{bu}&=\mathcal W_{S,\varnothing}(b\leftrightarrow u),\\
 \langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle
 &=\mathcal W_{S,\varnothing}(\Omega).
\end{aligned}
\]
In each total-current component the number of marked labels is even. The marked-component pattern therefore consists of one four-label component or a pairing into two components. This remains true for coincident labels. Consequently,
\[
 1-\mathbf1_{\{u\leftrightarrow v\}}
   -\mathbf1_{\{b\leftrightarrow v\}}
   -\mathbf1_{\{b\leftrightarrow u\}}
 =-2\mathbf1_{\{\text{all four marks connected}\}}.
\]
Switching the pair \(b,v\) back on this event turns its weight into
\(\mathcal W_{\{a\}\triangle\{u\},\{b\}\triangle\{v\}}
 (u\leftrightarrow v)\). Each individual current connects its own two distinct sources, so this is exactly the event needed. These identities reproduce MA7 without discarding any repeated-mark terms.

For example, \(a=u,b=v\) leaves two sourceless currents and gives
\[
 \mathbb P^{\varnothing,\varnothing}(u\leftrightarrow v)=G_{uv}^2.
\]
If \(a=b\), both source paths meet that marked vertex and the event has probability one whenever its source weight is nonzero. Working with \(\mathcal W\) first also makes the treatment of a vanishing source partition rigorous: its whole contribution is zero before any division.

### The actual edge: MA6, MA8--MA10

Conditioning on all counts outside the selected edge determines its parity separately in each current. In an even conditional branch the zero-count probability is \(1/\cosh K_e\); in an odd branch the count is necessarily positive. Independence survives this separated conditioning. Thus the conditional double vacancy probability is either zero or \(\operatorname{sech}^2K_e\), giving
\[
 \mathbb P(n_{1,e}+n_{2,e}>0)\ge1-\operatorname{sech}^2K_e
 =\tanh^2K_e.
\]
The constant is exact for the conditional step with two even branches; on a single-edge graph with two sourceless currents that step is an equality. This statement does not assert optimality after the positive source weights have been summed.

An occupied edge forces its endpoints to connect. Multiplication by \(w_aw_b\ge0\) and summation therefore proves the lower bound in MA6. Replacing the probability by one proves its upper bound. No comparison between current measures with different source sets is used.

Substitution into MA3 gives MA9 edge by edge. For unit interactions,
\[
 2\sum_{uv\in\mathcal E}F_uF_v
 \le d_{\max}\sum_uF_u^2,\qquad
 \|Gw\|_2^2\le\|G\|_{\rm op}\,w^TGw.
\]
The last inequality follows from the spectral theorem for the covariance matrix \(G\succeq0\). It proves MA10 and makes no assertion about the sign of the different matrix \(D\) on a graph with cycles.

## 2. The local contraction has the stated scale cost

The assumptions of the already accepted [boundary-scale theorem](../work/boundary-scale.md), BS2 and BS18, match MA11: the same fixed nonzero smooth positive probe, original critical coupling, actual finite free cube, and all sufficiently large real \(N\). Taking a fixed depth ratio large enough that \(C_f/L\le1/2\) gives
\[
 V_{H_N}(w_N)\ge\tfrac12 V_N\ge c_fN^3\chi_{\lceil N\rceil}.
\]
Only the existing theorem is invoked; its old proof and tests were not reviewed again.

GKS volume comparison bounds each finite \(F_u\) by the corresponding original-state sum. Every relevant displacement lies in the radius used in MA11--MA12. Integer rounding is compatible with
\(\lceil LN\rceil+\lfloor s_fN\rfloor
\le\lceil(L+s_f)N\rceil\).
The fixed-ratio susceptibility estimate then gives
\(F_u\le C_{f,L}\chi_{\lceil N\rceil}\), uniformly over \(u\in H_N\).

There are \(O_L(N^3)\) edges. Hence MA6 yields a numerator of order at most
\(N^3\chi_{\lceil N\rceil}^2\), whereas the variance squared is bounded below by a constant times
\(N^6\chi_{\lceil N\rceil}^2\). The resulting \(O_{f,L}(N^{-3})\) in MA12 is correct and assumes no susceptibility exponent.

The desired fourth deficit in MA13 contains the full ordered double source sum, not just neighboring endpoint pairs. Thus MA12 prevents a direct scale-independent substitution of this local contraction for the desired amplitude. It does not exclude thermal integration supplemented by a new nonlocal comparison. The note retains this distinction.

## 3. Finite forests: joint concavity and signed quadratic tests

The exact subtree summation in MA15 is valid for each finite nonnegative coupling, with \(r=\tanh K\in[0,1)\). Independent differentiation gives the derivatives in MA16, including the factor \(1-r^2\) and the squared denominator. On \(x\ge0\), the transfer function \(A_r\) is nondecreasing and concave.

Every message is nonnegative on the nonnegative field orthant. Induction from the leaves is therefore legitimate: composition with \(A_r\), summation over children, and addition of the local field preserve joint concavity. The root's final composition with \(\tanh\) preserves it again. Components disconnected from the root make no contribution. This proves MA14 without an external general concavity theorem.

The signed-test step is substantive and correct. On the interior of the orthant, ordinary joint concavity gives
\[
 \operatorname{Hess}m_o
 =[\kappa_3(\sigma_o,\sigma_i,\sigma_j)]_{ij}\preceq0
\]
as a quadratic-form statement. Finite analyticity extends it to the boundary. For \(w\ge0\), every real signed \(q\) then satisfies
\[
 \frac d{dt}q^TC_{h+tw}q
 =\sum_ow_o\,q^T(\operatorname{Hess}m_o)(h+tw)q\le0.
\]
Only the field direction is restricted in sign. Integration proves
\(C_{h'}\preceq C_h\) for \(h'\ge h\ge0\), and every covariance matrix is itself positive semidefinite. This verifies MA17--MA18.

At zero field, \(C_{tw}\) is even in \(t\). Its second coefficient is
\(\kappa_4(M,M,\sigma_i,\sigma_j)/2\). Dividing
\(q^T(C_0-C_{tw})q\ge0\) by \(t^2\) and taking \(t\downarrow0\) proves MA19 with the correct sign. A finite remainder suffices here; no uniform magnetic window is being inferred.

The one-site source identity \(D_{ij}=2G_{ai}G_{aj}\) follows from \(\sigma_a^2=1\). It correctly explains why a single-site source cannot test the general-graph extension. The forest restriction and \(w\ge0\) hypothesis remain necessary to the proof supplied.

## 4. The 605 count and the regular-tree intercept

### Four-step count and high-temperature extraction

After any nonempty self-avoiding prefix, let its last direction be \(d\). There are \(5^4\) four-step nonbacktracking continuations. The choices
\[
 a\ne-d,\qquad b\perp a,\qquad(a,b,-a,-b)
\]
give \(5\cdot4=20\) distinct continuations. Each has no immediate reversal and returns to the current endpoint, so each fails self-avoidance. Earlier intersections with the prefix do not affect that conclusion. Thus every valid prefix has at most \(605\) self-avoiding four-step extensions. Iteration and at most five choices for each final step prove MA20.

In the finite high-temperature expansion, removing a deterministically selected simple path from an odd-boundary edge set leaves an even-boundary edge set disjoint from that path. The selected path and remainder reconstruct the original edge set, so the extraction is injective. Enlarging the allowed remainders to all even sets proves MA21. The empty path handles \(x=0\).

As a check on the summation and inequality direction, with \(t=\tanh\beta\),
\[
 \chi_\beta
 \le1+\sum_{k\ge0}\sum_{r=0}^3 6\,605^k5^r t^{1+4k+r}
 =1+\frac{6t(1+5t+25t^2+125t^3)}{1-605t^4}
\]
whenever \(605t^4<1\). Monotone free-volume convergence justifies the same bound in the original infinite free state.

The existing critical susceptibility divergence is enough to force
\(\tanh\beta_c\ge605^{-1/4}\). Since \(605<5^4\), the comparison with \(1/5\) is strict in the direction written in MA22. No numerical estimate of \(\beta_c\), connective-constant theorem, or additional critical exponent is required.

### Positive field before infinite depth

For a six-regular tree the cavity vertex has five descendants and the root has six. Thus MA23 and MA24 have the correct respective factors. The iteration is increasing from \(u_0=\tanh h>0\) and bounded by one. Its limit is a positive fixed point.

At the prescribed cubic \(\beta_c\), the zero-field cavity map has derivative \(5\tanh\beta_c>1\) at zero. Its difference from \(u\) is consequently positive on some interval \(0<u\le\epsilon\). Increasing \(h\) only increases the map, so no positive fixed point at any \(h>0\) can lie in that interval. This proves the uniform lower intercept in MA24. Monotonicity of the finite iterations in \(h\) also guarantees the one-sided \(h\downarrow0\) limit.

The limits are in the right order: depth tends to infinity at fixed positive field, then the field tends to zero. At zero field every finite free ball instead has zero magnetization. No interchange is made.

Finally the previously accepted bounds \(W_N\asymp_fN^3\) and \(V_N\le C_fN^5\) imply
\[
 W_Nm_*/\sqrt{V_N}\ge c_f\sqrt N.
\]
This applies to the stated hypothetical upper response even at a positive field depending on \(N\), because the tree lower intercept holds for every positive field. Smaller finite-free variance only increases the quotient. MA25 is a valid obstruction to this particular upper bound being useful after normalization; it proves neither an actual cubic/tree comparison nor a divergent actual cubic response.

## 5. Actual-tilt cumulant calibration

Using \(\partial_h=(1-m^2)\partial_m\), repeated differentiation of \(\log\cosh h\) reproduces
\[
 \kappa_6(h)=(1-m^2)(16-120m^2+120m^4).
\]
At \(m=1/2\), the second factor is \(-13/2\), and multiplication by \(3/4\) gives \(-39/8\). The fourth cumulant has the stated zero at \(m^2=1/3\). MA26 therefore supplies the claimed finite counterexample to carrying a zero-field higher-cumulant sign throughout a positive-field interpolation. It does not contradict GHS or address the critical cubic amplitude.

## 6. Primary-source scope audit

The following sources were reopened directly. Their screening decisions are checked; no unreviewed theorem from them is needed by the finite proofs above.

1. **Sylvester (1983), DOI 10.1007/BF01009750.** The [publisher page](https://link.springer.com/article/10.1007/BF01009750), retrieval `turn174view0`, supplies the complete abstract and bibliographic data. The abstract presents joint magnetization concavity as a conjecture and reports partial evidence. The page is a subscription preview; the full article was not available in this review. The note correctly makes neither a general-graph theorem claim nor a claim about the conjecture's current status. The forest argument is self-contained.

2. **Aizenman--Fernández (1986).** The [author-hosted 62-page PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) was read over its introduction and Sections 2.1--2.3, printed pages 393--404, and the statements and surrounding hypotheses of Theorems 5.6--5.7, printed pages 431 and 435. Retrievals: `turn174view1`, `turn175view0`--`turn175view3`, `turn176view0`--`turn176view1`, `turn177view0`--`turn177view1`. The bubble assumptions in (1.8)--(1.13) and the finite translation-invariant/periodic hypothesis at Theorem 5.6 support the stated scope restriction. Theorem 5.7 also states finite translation invariance. The source uses \(\beta\) and the exponential field coefficient \(\beta h\) as its independent coordinates. Its full random-current and extrapolation dependency proofs were not audited here; no new finite-free three-dimensional upper amplitude is imported. This is an audit of nonadoption, not a certification of all 62 pages.

3. **Borgnia--Chung--Shapiro, arXiv:2609.25348v1.** The [primary HTML](https://arxiv.org/html/2609.25348v1), retrievals `turn174view2`, `turn175view4`--`turn175view5`, `turn176view2`, `turn177view2` and `turn178view0`, was read through its full first section, including the model, principal planar theorem and higher-dimensional paragraph. The model uses finite free domains and physical field term \(\beta hM\). The higher-dimensional paragraph separately requires block mixing for its lower-gap route and both a near-critical susceptibility lower bound and a critical magnetic upper estimate for its matching upper-gap route. Thus the required magnetic estimate is an additional input, as the note says. The full proof and Appendix A were not audited or adopted.

The handoff's Monroe title-only lead and peer discussions of higher Ursell signs are not premises of MA1--MA26. Their unavailable or conditional claims need not be supplied to validate these finite arguments. The existing susceptibility, infrared and boundary theorems retain their earlier source/review status; this review checked their use and hypotheses, without repeating their proofs.

## 7. Acceptance limits and process record

The accepted results concern the actual spin law with its exponential field tilt. The current insertion is an integer-current estimate; it is not a substitute for a geometric amplitude in the physical FK law. The matrix inequalities are proved on finite forests, and the tree calculation concerns the stated order of limits. The local fourth contraction has an explicit vanishing normalization on the controlled fixed-depth-ratio cubic boxes.

No uniform normalized-field deficit, bounded variance-normalized first zero, or positive double-source contraction for growing critical free cubes follows from this review. A new estimate connecting the local thermal expression to the global source contraction remains necessary. The original field-limit, all-real-mesh, moments, non-Gaussianity and conformal requirements are not weakened.

Only this review record was created. No passing check was rerun, no numerical scan was enlarged, and no source failure was repeated without new evidence. Root separately owns the checker static review and the overall integration/quantifier review.
