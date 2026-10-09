# Complete nonauthor review: all-strength centered raw source Hessians

Ising 3.3.3, 2026-10-09 UTC. Reviewer: foundation_audit. Author: transport_review. This is a complete, nonblind, nonauthor review of the exact AH-v1 freeze, not another review of RH, PAT, PFT or any other inherited theorem.

**PASS for AH1–AH20 and all intervening proof, limit, attribution and boundary prose. Mandatory mathematical amendments: zero. Mandatory scope or provenance amendments: zero.** The candidate proves its stated finite-strength actual-output inequality, the complete-bulk centered-Hessian bound, and the all-finite-strength vanishing conclusion on the specified original SQ branch with defect tending to zero. It does not prove existence of that branch, uniform smallness of the absolute Hessian or raw even posterior, general WA0, a positive Binder amplitude or the original conformal-limit conjunction.

## 1. Exact reviewed object and independence

The complete reviewed main is `all-strength-raw-hessian-via-innovations.md`, 18,821 UTF-8 bytes / 257 literal LF / 0 CR, SHA256 `477b8c99a1fd291dcf8ce47311d298c621587ac685204bcb4b134bfce04e231e`, Git blob `27abea27cef30988eb1aad055a1e213b0ea0e4af`. The author freeze is 5,125 bytes / 165 LF, SHA256 `e5bcad8ddbe899c9eb078cb591f07698d5cf11e93806249d30e334a11fca42ca`, blob `db04dbae9ed720aa77be243b4741b05bfe446f5a`. Its 19 bound objects and the freeze itself are preserved exactly in this review packet. No author object was edited.

I first read AH's main, request, source ledger and author checks after receipt of that final freeze. Before then, root assigned source preparation only. I fully read RH/PAT/WS and the already published CM main/review, and froze an independent preparation packet. The AH freeze notice arrived after those eight source bodies had been read, while the preparation packet was being assembled; the candidate body remained unread until after the preparation freeze. This ordering is recorded explicitly rather than treating the preparation freeze as predating the notice.

I previously issued the full nonauthor RH review and earlier RG/BS reviews. I am also an author of SFN/DH/IF and native-history descendants, a UG coauthor and the DG author. None of those roles is a contribution to AH's innovation-diffusion proof or its variance tail. In this task I supplied no candidate construction, repair, formula or proof suggestion before or after the author freeze. Transport independently authored AH; root supplied the research direction and old WS locator, not the new derivation. Root's separate DG review and my history work are not premises of AH. There is one new AH review vote, zero new ancestor votes.

## 2. Original signal, arbitrary fields and the actual innovation law: AH1–AH7

For the finite model, each observation coordinate is a rate-weighted physical Ising spin. Thus
\[
 |S|^2=\sum_i\nu_i
\]
is deterministic even when physical sites repeat, and noises at different copies remain independent. A zero-rate coordinate is harmless independent noise. This constant norm is essential to the autonomous drift used below.

For a bounded static signal, the observation-path likelihood relative to Brownian noise is proportional to
\[
 \exp\{S\cdot Y_t-t|S|^2/2\}.
\]
It depends on the path through its endpoint. Since the last term is a spin-independent constant, the conditional spin law is precisely the original Gibbs law tilted by `Y_t·S`. At a repeated physical site, its field is the sum of the corresponding coordinate fields. It follows that the conditional drift is `m(Y_t)`, with `m = grad log Z` independent of t, and that `Dm` is the tilted covariance. No product prior or Gaussian spin prior appears.

The inherited finite DSS arbitrary-real-field comparison and FKG give nonnegative covariance entries bounded by their zero-field counterparts. For a signed vector v,
\[
 0\le v^T Dm(y)v
 \le |v|^T A|v|\le\rho|v|^2.
\]
The upper step uses the absolute vector and the positive operator A. It does not assert `Dm <= A` as a Loewner inequality. The finite signal also makes m bounded and smooth, with globally bounded derivatives of every fixed order. Consequently the drift is globally Lipschitz with constant rho.

Under the actual output law, subtracting the integral of the conditional drift produces a continuous observation-filtration martingale. Its quadratic covariation is `t Id`; finite-variation drift terms do not alter it. The martingale characterization gives the innovation Brownian motion. Therefore the actual observed process satisfies the SDE in AH7, starting from zero. Global Lipschitz uniqueness identifies this law with the Markov diffusion with that drift. This justifies using its semigroup without replacing the physical output law. The starting points introduced for differentiating the semigroup are auxiliary deterministic starts of the same SDE, not different physical signal priors used to average the theorem.

## 3. Endpoint Poincare constant and the coefficient one: AH8–AH9

For the same additive Brownian path, the derivative with respect to the initial position satisfies
\[
 \frac{d}{ds}J_s=Dm(Y_s)J_s,\qquad J_0=\mathrm{Id}.
\]
Bounded derivatives justify differentiating the flow; equivalently difference quotients and Gronwall give the same result. The operator ceiling implies `||J_s|| <= exp(rho s)`. Differentiating the expectation of a smooth bounded test function and applying Jensen therefore yields
\[
 |\nabla P_s g|^2\le e^{2\rho s}P_s|\nabla g|^2.
\]
This is a finite-time expansion estimate. No contracting invariant law or positive output curvature is needed.

The generator is `L = (1/2) Delta + m·grad`. Its carré-du-champ product identity is
\[
 L(g^2)-2gLg=|\nabla g|^2,
\]
with coefficient one. Differentiating `P_s[(P_{t-s}g)^2](0)` and integrating from zero to t gives exactly
\[
 \operatorname{Var}g(Y_t)
 =\int_0^t P_s|\nabla P_{t-s}g|^2(0)\,ds
 \le\left(\int_0^t e^{2\rho(t-s)}ds\right)
                      P_t|\nabla g|^2(0).
\]
At the two endpoints of the differentiated expression one obtains `P_t g²(0)` and `(P_t g(0))²`, respectively. The integral coefficient is `(exp(2 rho t)-1)/(2 rho)` for positive rho and t for rho zero. In particular there is no extra factor two from the old invariant diffusion with Brownian coefficient square-root two.

Set `g(y)=f(y/sqrt(t))`. Its gradient square supplies the factor `1/t`, proving AH6 with
\[
 \mathcal P(t,\rho)=\int_0^1 e^{2\rho t u}\,du.
\]
This representation also gives the continuous value one when `rho t=0` and monotonicity in rho. The bound is finite at every finite strength, including `t rho=1` and greater strengths. Its exponential growth is retained. Bounded smooth posterior functions and their derivatives already satisfy the class needed below; the stated Sobolev extension can be obtained by ordinary cutoffs using the finite Gaussian-mixture tails. No extension beyond that class is necessary for the main result.

## 4. Source-tilt Hessian, symmetry and two tensor slots: AH10–AH11

Under the source tilt `exp(hX)/E exp(hX)`, the ratio of output densities is `E[exp(hX)|z]/E exp(hX)`. Its logarithmic second derivative at zero is exactly `Var(X|z)-V`, since the original zero-field source is centered. This verifies that AH10 is the actual source-tilt Hessian and retains the original V.

Global spin flip simultaneously reverses the finite output and the conditional source mean. It leaves the conditional source variance unchanged. Thus H is even, the output law is even, and each first coordinate derivative of H is odd with zero output expectation. Total variance gives `EH = -P` with `P=E mu²`.

The standardized-channel posterior has natural parameter `sqrt(t) z` in the S coordinates. Differentiating a conditional cumulant adds one corresponding signal slot and one factor square-root t. Consequently
\[
 \partial_{ij}H=t\kappa_4(X,X,S_i,S_j\mid Z_t).
\]
Repeated physical arguments pose no exception; cumulants are occurrence-labelled and multilinear. Applying AH6 first to H and then separately to each centered odd derivative gives
\[
 \operatorname{Var}H
 \le\mathcal P(t,\rho)^2 E\|\nabla^2H\|_{\rm HS}^2,
\]
which is precisely AH11. There are two original X slots, an ordered double sum, and the squared derivative factor `t²`. No posterior fourth-cumulant sign or mean-gradient term is dropped. At strength zero, the observation is independent noise and H vanishes.

## 5. All-real normalization and genuine free limits: AH12–AH14

I freshly read WS4–5 and the full existing spatial review. The full original Gaussian source satisfies `w_x lambda <= F_x <= lambda` at every real R at least one. The lower bound pairs opposite displacements to produce a cosh. The upper bound uses the nonnegative spectral multiplier of the sampled Gaussian against the positive spectral measure of the actual stationary covariance; radial monotonicity is not required. Summing against w gives
\[
 \lambda W_{R/\sqrt2}\le V\le\lambda W_R.
\]
Thus `1 <= L_R = lambda W/V <= W_R/W_(R/sqrt2) <= L_*`, with a numerical all-real constant. The final comparison follows from ordinary lattice Gaussian sums, including the bounded small-R range. It is not restricted to the SQ application in PAT.

The positive Schur vector `sqrt(w)` gives norm at most one for every finite compression of `K=sqrt(q) G sqrt(q)`. Positivity and density of finitely supported vectors yield the bounded full operator. This normalization is unchanged when the observed set is finite.

For the infinite free spin state with a finite observation set, exhaust genuine finite free boxes while holding the actual finite physical field fixed. The zero-field covariance bounds pass by finite-marginal convergence; bounded local tilts pass the tilted expectations. A full source is then treated by its uniformly bounded summable tail. This supplies both the finite-output covariance ceiling and `0 <= Var(X|finite record) <= V`. In particular the spin prior is the marginal of the actual infinite free state, not a free law placed only on the observation set.

For the source-slot contraction, decompose `X=X_I+(X-X_I)` under the same finite record. With `u_k=w_k/sqrt(q_k)`,
\[
 \sum_{k\in I}u_k^2\le\lambda W,
 \quad
 \kappa_4(X,X_I,S_i,S_j)
   =\sum_{k\in I}u_k\kappa_4(X,S_k,S_i,S_j).
\]
Cauchy in k and then the ordered i,j sum gives `6 V lambda W Q4(t;I)` as the squared tensor cost. For the missing source, the fourth-cumulant partition bound gives `26 W W_tail sqrt(q_i q_j)` for each entry. Its ordered double Hilbert norm is `26 W W_tail Q_I`. The L2 triangle inequality proves AH14 with exactly the stated constant and with no premise that the entire source is already observed.

## 6. Strong complete-record passage and AH15

At fixed real R and fixed finite t, conditional expectations of the bounded X and X² converge in L2 along an increasing deterministic observation exhaustion. The posterior means are uniformly bounded by W, so their squares also converge in L2. Hence `H_I -> H_all` in L2 and their means and variances converge.

I freshly read PFT's complete main and review and independently rechecked the self-contained completion used here. Normalized fourth-cumulant partition coefficients have absolute sum `1+7+12+6=26`. Telescoping each product of conditional moments gives `1+14+36+24=75`. The conditional extra-channel martingale bound is valid under an arbitrary bounded conditional prior. It supplies the inside-triple L2 increment; the outside triples have the deterministic 26 envelope. Disjoint coordinate supports make their squared costs add, without an extra cross term. Thus PFT3–4 supply strong L2 tensor convergence and actual convergence of Q4 for every fixed finite t, not merely a lower limit. The small-strength DO/SHF part of PFT is not needed to establish this completion.

At that same fixed R, both W and `Q=sum q` are finite. Therefore the missing-source term in AH14 tends to zero. Since `rho_I <= 1`, the monotone integral representation of the Poincare constant permits the common value `P(t,1)`. Dividing the resulting inequality by V² yields
\[
 \frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
 \le 6\frac{\lambda W}{V}\,t^2
       \left(\frac{e^{2t}-1}{2t}\right)^2
       \mathcal Q_4^{\rm all}(t)
 =\frac32 L_R(e^{2t}-1)^2\mathcal Q_4^{\rm all}(t).
\]
This checks the coefficient three-halves and all powers of V and t in AH15. Centering is `H+P`, not H. This argument never passes an infinite external field through DSS or constructs a countable-dimensional innovation diffusion. The observation exhaustion precedes both the scale limit and the later strength split.

## 7. Complete-bulk variance tail and the all-strength split: AH16–AH18

The same finite-record DSS bound, followed by the conditional-moment limit, gives `0 <= v_t=Var(X|O_all(t)) <= V` almost surely. Therefore
\[
 \operatorname{Var}H=\operatorname{Var}v_t
 \le E v_t^2\le V E v_t.
\]
The last inequality needs the original positive-source variance ceiling; a merely bounded spin source would not give that V-normalized inequality for free.

The complete observation has coefficients `u_x=sqrt(lambda w_x)` with `||u||²=lambda W`. For finitely supported coefficient vectors a,
\[
 E|a\cdot Z(t)|^2=|a|^2+t\langle a,Ka\rangle.
\]
The bounded K therefore extends this map to square-summable coefficients. The resulting series is an L2 random variable measurable with respect to the complete record, without treating a white-noise sequence as an ell2 vector. Its signal part is the uniformly convergent sum `sum w_x sigma_x=X`; its independent-noise error after division by square-root t has variance `lambda W/t`.

Optimality of the actual conditional expectation gives `E v_t <= lambda W/t`. Combining with the previous inequality proves AH16. This is a complete-bulk estimate; an arbitrary partial window lacks the signal reconstruction used here. Its constant is independent of scale by WS, and no defect assumption is involved.

For t in `[0,T]`, AH15 is bounded by `3 L_R (exp(2T)-1)² epsilon_R(T)/2`. For t greater than T, AH16 gives `L_R/T`. Taking the larger of these two numbers proves AH17 exactly. It is a maximum, not a sum, and overestimating the zero-strength value is harmless.

PAT5 supplies `epsilon_R(T)->0` for each fixed finite T on the already specified original SQ/defect-zero branch. I read the whole PAT main and its independent review; its quantifiers retain the original full source, all finite windows and the complete record, with a fixed source-envelope approximation parameter before the scale limit. AH uses this paid compact-strength consequence. It does not optimize that approximation with T or R to invent a rate.

Taking the limsup along the stated branch in AH17 gives at most `L_*/T`, and letting T increase gives AH18. This order is legitimate and proves a supremum over all finite t of deterministic L2 errors. It does not prove `E sup_t`, introduce an experiment at infinite strength, require PAT7's stronger full-strength tensor result, construct a defect-zero branch or supply an explicit delta/J3 rate.

## 8. Retained quadratic term and fixed-scale strong-observation limits: AH19–AH20

The exact conditional-moment identity is
\[
 Q_t=E[X^2\mid O]-V=\mu_t^2+H_t.
\]
Subtracting `mu_t²-P_t` therefore gives `H_t+P_t`, proving AH19 without any replacement of the posterior mean. Centered Hessian smallness cannot be read as smallness of the raw even density by changing notation.

At a fixed R, the complete linear estimator has squared error at most `lambda W/t`. Hence `mu_t -> X` in L2. The uniform bound W gives `mu_t² -> X²` in L2. To control the separate posterior of X², clipping the same source estimator to `[-W,W]` cannot increase its squared source error. Squaring the clipped estimator has squared-target error at most `4 W² lambda W/t`. Conditional optimality then gives `E[X²|O] -> X²` in L2. These are valid endpoint-law statements even if one does not couple different standardized strengths by a single increasing endpoint sigma-field.

Also `0 <= v_t <= V` and `E v_t <= lambda W/t` give L2 convergence of v_t to zero. Thus H tends to `-V`, while Q tends to `X²-V`. The final energy is
\[
 \frac{E X^4-V^2}{V^2}=2-2\delta_R,
 \qquad \delta_R=\frac{3V^2-E X^4}{2V^2}.
\]
All these strong-observation limits fix R first. No exchange with the scale limit is used. The nonzero deterministic mean of H and the retained raw quadratic term are compatible with the all-strength centered conclusion. The quotient paragraph only applies the already legitimate conditional-expectation contraction to the error; it retains the projected quadratic comparator and asserts no reverse information inequality, extra binary-time power or WA0 budget.

## 9. Provenance, current frontier and actual source reading

The old RH source-Hessian definition, DSS scope, source-slot contraction and fixed-R tail are credited. GLM3–4 supplies the earlier invariant-diffusion gradient-flow/Poincare and twice-used-evenness mechanism; LG3 supplies the earlier scalar innovation. AH reconstructs the nonstationary finite-time actual-output argument. This is an appropriate bounded attribution, not a claim that the general semigroup idea is new.

PAT supplies the substantive paid compact-strength tensor result. PFT supplies the complete tensor construction. WS supplies the all-real normalization, including the numerical uniform bound for `lambda W/V`. CM's newly published main and full independent review were freshly read during source preparation. They concern the moving terminal source, complete integrated tensor and relative Gaussian observation cutoff; their conversion retains a subunit-strength curvature denominator and their relative budget remains open. Neither their completion/cutoff nor an uninspected native-history statement is a premise for AH's new endpoint or variance-tail proof.

| Actual source reading in this review plus its preparation | Range |
|---|---|
| RH main and existing full review | Complete 232 and 205 LF |
| PAT canonical main and existing full review | Complete 262 and 289 LF; raw 260/287 exact inverse maps verified, not recounted |
| WS main and existing full review | Complete 210 and 104 LF |
| Published CM main and existing full review | Complete 320 and 307 LF |
| PFT canonical main and existing full review | Complete 288 and 219 LF |
| GLM main | Selected LF1–185 of 248 |
| LG main | Selected LF1–170 of 206 |

The total is 2,436 LF across ten freshly complete source bodies plus 355 selected LF, for 2,791 distinct source LF. The AH main's 257 LF, review request21, author checks24, execution ledger28, source ledger293 and freeze165 were also read completely and are separate from that source total. CM's batch report is identity-bound in the author packet but was not semantically read by me and is not an input. The author's complete reading of it is an author-scope record, not my own reading.

No new complete audit of UT/DO/SHF/HC or the full DSS primary paper is claimed. The prior RH primary inspection and exact source scopes remain retained; whole reading of PFT/PAT and their reviews does not turn their deeper ancestral proofs into new review objects. All units have equal standing, and inputs are adopted for their actual law, hypotheses and proof. The packet makes no whole-repository priority claim.

## 10. Identity checks and final disposition

My new metadata script verifies every author-bound object's byte count, LF/CR counts, SHA256 and Git blob before copying it. It also verifies and preserves all 19 files of the separate source-preparation packet. Identical RH/PAT/WS/CM source copies across those packets are checked byte for byte. PAT's canonical/raw mapping and four embedded original identities were already independently checked in the preparation. No author helper, embedded archive program or received executable was run.

Mathematical programs, symbolic checkers, simulation, finite enumeration, quadrature and mathematical replays: zero. All proof checks above are analytic. Python is used only through `uv run --no-project python` for original reviewer metadata/copy/freeze operations. There were no remote requests or mutations, repository changes, edits to old packets or external person-directed messages in this review. Only the new reviewer directory and its previously authorized preparation directory were written.

The final verdict is **PASS, with zero required amendments and one new complete AH nonauthor review**. AH's accepted gain is the removal of the strength threshold for the centered full-bulk source-Hessian conclusion, under the already stated SQ/defect hypothesis. The uncentered quantities and every unresolved original-model conclusion remain explicitly outside that result.
