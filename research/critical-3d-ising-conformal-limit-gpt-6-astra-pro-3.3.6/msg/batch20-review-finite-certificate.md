# Independent review of the finite magnetic certificate and its finite Ising boundary

Reviewer: `/root/peer_survey_recent`. Date: 2026-10-12 UTC. Unit: **Ising 3.3.6**, batch **20**.

## 1. Subjects, formation, and current disposition

The complete mathematical subjects are:

1. `work/batch20-finite-magnetic-certificate.md`, FC1–FC20 and all accompanying proof and scope paragraphs.
2. `work/batch20-certificate-sharpness.md`, CB1–CB12 and all accompanying proof and scope paragraphs. Its author's earlier complete scratch body was `response-investigation/certificate_boundary.md`.

The complete FC and CB bodies were read, and every displayed formula, field normalization, maximization, grid endpoint and limiting quantifier was independently checked. The final FC Section 7 with `D_S=r^2 delta_S` and the common original `q_R` grid was checked from its actual replacement text. The added finite-box passage in FC Section 6 and the final CB integration text were also read.

**Final disposition: PASS for both complete subjects, with zero outstanding mandatory changes.** All mathematical conclusions are supported by the stated finite inputs and the explicitly inherited critical inputs. One precise analytic terminology correction was requested in FC Section 3: replace “even of exponential type at most one” by “even of order at most one, with `|Z(h)| <= exp(W_R |h|)`.” The exponential type constant need not be at most one. The coordinator made the correction, and this reviewer directly read the revised sentence and bound the final file below. This changes no formula or Hadamard argument. Two other review suggestions were incorporated and checked: the explicit integer range in FC15 and the explicit fixed-parameter finite-box passage in Section 6.

This reviewer did not author FC1–FC20 or CB1–CB12. Before receiving the complete manuscripts, the reviewer had received the coordinator's square-root-deficit certificate formula and had investigated a different response-error route and the separate LNR inverse-loss window. Thus this is a nonauthor review with disclosed prior mathematical discussion, not a blind review or a new independent review of the inherited predecessors. The integer-radius and explicit passage suggestions recorded below are review comments, not retrospectively independent author contributions.

Final subject identities (SHA-256):

- Final FC: `42d05f3de9f050931d32eb3d6fc9f5b8130c37bd88ce12c94d7d30f9c07f81e7`.
- Integrated CB: `106ac5c5b2299493301783c23235fc20c8f3bc4c423f761058f0109956da1037`.
- Author's earlier CB scratch body: `f2ce39a6ab7e9a8c57aa4dbb3b3eb999e201ac4532fa47eade24a092f6db78f5`.

The immediately preceding FC checkpoint, already including the integer-radius and limit-order clarifications, had SHA-256 `7977eb31198087fac13e22ac460adab04e48b30de6d7ba9efc23a06ece28fd14`. Its remaining terminology correction is resolved in the final hash. All displayed FC1–FC20 and CB1–CB12 mathematical conclusions were unchanged by those last clarifications.

## 2. FC1–FC11: the finite comparison

The required ordering is for the **raw** fourth remainder `K=-kappa_4(X)/2`, on a common finite graph with fixed nonnegative source coefficients. Consequently `Khat >= K` and `Chat=(1+epsilon)C` imply exactly

\[
\widehat\delta\ge\frac{\delta}{(1+\epsilon)^2}.
\]

No order of standardized Binder deficits is inferred. The source change visible after exterior compression is justified by the preceding common-graph star-wiring limit in NB, rather than by applying a same-source inequality directly to two different final source formulas.

For the weighted Lee–Yang product, coefficient comparison gives `sum p=1` and `sum p^2=2 delta/3`. Hence `p_* <= sqrt(2 delta/3)`. At `t=u^2/2`, the probability-weighted identity

\[
f=\sum_j\frac{p_j}{1+t p_j},\qquad
1-f=t\sum_j\frac{p_j^2}{1+t p_j}
\]

has all constants as stated. Jensen gives `f >= 1/(1+delta u^2/3)`, and therefore the upper certificate bound `F_C(M) <= delta`. For the lower estimate,

\[
\mathcal F_C(M)=\frac32\frac{\sum_jp_j^2/(1+t p_j)}f
\ge\frac{\delta}{1+t p_*}
\ge\frac{\delta}{1+u^2\sqrt{\delta/6}}.
\]

Here division by `f<=1` goes in the correct direction. This is an all-amplitude product identity and inequality, so no unproved uniform Taylor remainder is present. A bounded nonconstant source has at least one zero and positive deficit; the upper bound `delta<=1` follows from `EX^4>=C^2`.

FC10 is an exact positive-part identity because the comparator's own reciprocal expression is nonnegative. Its shift is

\[
\frac{3\epsilon}{(1+\epsilon)u^2},
\]

not `3 epsilon/u^2`. Applying the monotonicity of `x/(1+a sqrt(x))` to the lower bound on `deltahat` cancels the extra comparator scale inside the square root, giving precisely FC3. GKS orders the positive source means; the certificate decreases when its response argument increases, giving the other half of FC3.

For the optimization, the expression divided by `delta` is `[A/(1+z)-B/z]_+`. Direct differentiation gives its positive maximum `(sqrt(A)-sqrt(B))^2` for `0<B<A`, at `z=sqrt(B)/(sqrt(A)-sqrt(B))`. The manuscript correctly handles both `B=0` (a supremum at the limiting endpoint) and `B>=A` (zero). The positivity condition is exactly `delta>(3/2)epsilon^2(1+epsilon)^2`. Thus FC4 and FC11 follow with the stated constants, and `epsilon=o(sqrt(delta))` gives relative recovery tending to one. The argument does not use or prove a bound on `Mhat-M`.

## 3. FC12–FC16: finite fields and the actual full source

For `0<q<=delta<=1`, the target squared amplitude

\[
v_*=q^{1/4}\delta^{-3/4}
\]

lies in `[q^{1/4},q^{-1/2}]`. With `J=ceil((3/4)log_2(1/q))`, the last grid value is at least `q^{-1/2}`, so a grid point lies between `v_*` and `2v_*`. The lower endpoint, the possible exact upper endpoint, and `q=1` are all covered. There is no appeal to a grid extending beyond its displayed last index.

At this selected point, `v_j sqrt(delta/6)<=sqrt(2/3)(q/delta)^{1/4}`. Under `epsilon<=sqrt(q)`, the normalized variance penalty is at most `3(q/delta)^{1/4}/(1+epsilon)`. These are FC13, so the grid uses only `q` while its proof is permitted to choose the successful index using the unknown deficit. The theorem claims a maximum over a known finite list, not prior knowledge of that successful index.

FC14 is exactly NB21 with `m=floor(L/2)`. The boundary bracket `q_R^{3/4}` yields `epsilon<=q_R^{1/2}` after squaring and dividing by `q_R`. The revised FC15 explicitly minimizes over positive integers. For fixed `R`, the two bracket terms tend to zero as that integer tends to infinity, which proves existence without a quantitative decay rate or a monotonicity assumption about the whole displayed bracket.

The added order-of-limits paragraph is correct. For each fixed `R,L,h`, perform the finite star-wiring comparison on a containing free box, then let the box grow. Physical crossing bonds stabilize, the aggregate source tail on the exterior sign converges, and bounded-source moments and transforms pass the comparison. Selecting `L_R` and the finite list of fields afterward invokes a theorem already established for every fixed parameter triple. It does not require a uniform-in-growing-field thermodynamic estimate.

For the fixed full Gaussian source, the deterministic bound `|X_R|<=W_R` gives locally uniform transform convergence from finite source/free-box approximants. The transforms cannot tend to zero identically because their value at zero is one. Hurwitz therefore retains half-plane nonvanishing; evenness and entire order at most one give the paired product without a quadratic exponential factor. This concerns fixed `R`; it does not exclude a Gaussian factor in a hypothetical rescaled continuum limit.

The only scale assertions used for FC16 are the inherited all-real conclusions `q_R->0` and `delta_R/q_R->infinity`. The chosen grid fields obey

\[
\max_j h_j\le\sqrt2q_R^{-1/4}C_R^{-1/2}
=\sqrt2W_R^{1/2}C_R^{-3/4}=O(R^{-3/4}),
\]

using `W_R asymp R^3` and the diagonal lower bound `C_R>=sum_x w_R(x)^2 asymp R^3`. Since `w_R(x)<=1`, every original site field tends uniformly to zero. This calculation imposes no small-field condition on the artificial aggregate sign's field `h_j T`; the manuscript states that distinction explicitly.

## 4. FC17–FC20: the native domain and the unchanged normalization

Let `r=C_S/C_R>=eta`, `e=(Chat_S-C_S)/C_R`, and `epsilon_S=e/r`. The physical field is `h=u/sqrt(C_R)`, so its native squared normalized amplitude is `r u^2`. Multiplying FC3 for that source by `r^2`, and setting `D=r^2 delta_S`, gives

\[
\left[
\frac{D}{(1+e/r)^2(1+u^2\sqrt{D/6})}
-\frac{3re}{(r+e)u^2}
\right]_+
\le E(u)\le D.
\]

Both the denominator and variance penalty in FC19 are therefore exact. The additional comparison `D<=delta_R` is the explicit deterministic MR4 raw-remainder comparison for every finite induced set, not a bound on the Binder deficit of a mixed domain law. It can also be understood by appending the omitted finite-box vertices as independent spins with their full source weights, then restoring couplings and passing the fixed summable-source limit.

For `q_R<=D<=1`, the same `q_R` grid selects a squared amplitude within factor two of `q_R^{1/4}D^{-3/4}`. Its first term uses `e/r<=sqrt(q_R)/eta`. For the penalty,

\[
\frac{3re}{(r+e)D v_j}
\le\frac{3\sqrt{q_R}}{D v_*}
=3(q_R/D)^{1/4}.
\]

This proves the stated FC20 bound without an `eta` extension of the grid. MR19 gives `inf_{S:r>=eta}delta_S/q_R->infinity`, hence the same divergence for `D/q_R` because `r^2>=eta^2`. Thus `q_R<=D` eventually holds uniformly, the right side tends to one uniformly, and `E<=D` supplies the matching upper bound. Different domains can select different indices; the maximum is correctly inside the domain infimum. Nonemptiness follows from free-box exhaustion at each fixed `R`.

All current-law limitations stated in FC are necessary and are respected: the finite-domain experiment is a pathwise function, the current stays at zero field, no domain is resampled, and no new probability lower bound or mixed-law Binder identity is inferred.

## 5. CB1–CB12: an actual finite ordered Ising obstruction

The proposed graph is legal for every integer `n>=4`: `m<=N/(n-1)+1<=N/2` permits the disjoint pairs. All original spins are independent, every source weight is strictly positive, and the upper graph adds fixed finite ferromagnetic pair couplings without changing any weight or normalization.

Additivity of the fourth cumulant gives the original `C=1` and `K=delta=d^2+(1-d)^2/N`. For a dimer with correlation `t`, direct enumeration gives variance `2+2t`, fourth moment `8+8t`, and raw fourth remainder `2+8t+6t^2`. At `t=1/2`, replacing two singletons adds `11/2` to the unweighted raw remainder. Thus the bath expressions in CB4 and its bound `K_B<=15/(4N)` are correct.

The ceiling gives `d<=epsilon<d+1/N`, so `V_B>=1` and `epsilon/sqrt(delta)->1`. No normalization change supplies that scaling. The exact dimer response in CB8 has the correct factor `2a(1+t)` and denominator `1+t tanh^2(ah)`.

The credited Lee–Yang cubic loss bound is `0<=V_Bh-M_B(h)<=K_B h^3/3`; it holds for all positive `h`. With `h_0^2=2N/5`, the displayed bound on `K_B` gives `K_B h_0^2/3<=1/2`. Consequently, for `h<=h_0`, `Mhat>=M_B>=h/2` and `h-Mhat<=K_Bh^3/3`. Retaining the positive part proves `F_1<=2K_B<=15/(2N)`.

For `h>=h_0`, monotonicity of the bath mean in its own source field follows from its nonnegative tilted variance and gives `Mhat>=h_0/2`. Thus `F_1<=6/h_0^2=15/N`. These two actual analytic ranges cover every positive field. Dividing by `delta>=1/n^2` yields `sup_h F_1/delta<=15/(2n^2)->0`. The exact `n=10` arithmetic stated in the manuscript is consistent with the defining formulas.

CB therefore disproves a universal positive relative-recovery guarantee based merely on `epsilon<=sqrt(delta)(1+o(1))` for the stated general ordered finite class. It does not give a counterexample to the critical cubic model, the original full Gaussian source, the particular NB exterior compression, or the separate unproved response-difference inequality. The manuscript explicitly retains those scope limits. Its example establishes the order of the universal threshold, not an optimal nonasymptotic constant.

## 6. Direct inputs and evidence boundary

For this review, the directly checked predecessor portions are:

- B15 MR Lemma 2.1's complete arbitrary-positive-real-weight disk-contraction and Hadamard proof; MR4's raw finite-domain comparison statement and source attribution; MR18–MR22's complete uniform/all-real response proof and its stated critical-continuity and susceptibility inputs.
- B19 NB Sections 2–3's exact source definitions, adopted finite scopes, common-graph star wiring and response normalization; its displayed fixed-source/free-box passage and deterministic boundary estimates; NB23–NB24's product/certificate derivation; Section 8's complete native-domain construction and normalization.
- The raw fourth-remainder inequality is the explicit finite, repeated-label, same-source premise in FC5, supplied by Defect's normalized clock argument / the `m=2` Wick-increment case and already retained in NB6. This review does not claim to be an additional complete independent audit of those ancestor manuscripts. The coordinator separately reports reading the complete clock and Wick proofs at the pinned intake.

The classical Lee–Yang and Hadamard results, GKS, and the correctly scoped critical-continuity and susceptibility statements remain credited inputs. No general higher-Ursell monotonicity theorem is substituted for the fourth-order source. No unproved estimate of the positive-field covariance response to a bond change is used.

This review did not rerun the exploratory graph scan concerning `Mhat-M`; absence of a numerical violation would not prove that conjecture. The finite CB arithmetic above was verified directly from its actual singleton and dimer laws. The field-grid and asymptotic conclusions rest on the displayed proofs, not finite numerical fits.

The original non-Gaussian conformal-limit target remains open. FC establishes improved finite detectability and a uniform native finite certificate. CB gives a sharply delimited obstruction to a variance-only guarantee. Neither supplies a positive actual Binder floor, a fixed pure-power normalization, full field-law uniqueness, or complete conformal covariance.
