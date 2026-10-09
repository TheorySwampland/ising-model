# Reciprocal source potentials on the original deletion history

Ising 3.3.3; foundation_audit; 2026-10-09 UTC. Author candidate, not yet independently reviewed. All existing frozen packages and repository files are unchanged.

This note starts from the actual finite parity transition and retains N22's original marked P/Q laws and common pre-separation stop. It identifies an exact compensated reciprocal potential, its common killed-reference measure, and an explicit original-source bound for the first N nonbridge queries in LB's regular sector. The compensator has an exponential cost in that query count. Neither IF23's full cost-weighted inverse factor nor the full LB regular occupation is paid.

## 1. The actual sources and one-step partition recurrence

Use a finite connected free zero-field ferromagnetic graph with a common finite coupling J>0, t=tanh J in (0,1), and nonzero nonnegative source w. Retain all vertices and source weights under deletion. Let W0=sum_x w_x, V=E_G X_w², delta=−kappa4(X_w)/(2V²), c=3−2delta, and
\[
 \pi_{ab}=w_aw_bG_G(a,b)/V,\qquad \alpha_w=W_0^2/V. \tag{DH1}
\]
P is the original synchronous sourced-plus-vacuum NS record with marks (a,b) drawn from pi, and an independent indexing pair (x,y) drawn from pi. Q has the actual four-source prior w_aw_bw_xw_y g_G(abxy)/(cV²), changed first current ab triangle xy, unchanged second current and unchanged nominal query policy. The common stop T is normal nominal extinction or the prefix immediately before target separation. These are N22's laws, not the selected terminal response law K/m.

At a live prefix let H be the remaining graph, S the entire nominal first-color boundary, e=uv the predictable next edge, D=H−e, and
\[
 a=g_D(S),\quad b_1=g_D(S\triangle uv),\quad
 \gamma=G_D(u,v),\quad N=a+tb_1,\quad
 v=g_H(S)=N/(1+t\gamma). \tag{DH2}
\]
The new symbol v is the **global** source correlation. It is distinguished from SFN's local correlation s in the queried component. Component factorization gives 0<v<=s<=1. No external source factor is discarded when defining the potential.

SE3's parity recurrence, with the original second-color conditional kernel retained, gives
\[
 P(\eta=0\mid\mathcal F)=a/N,\qquad
 P(\eta=1\mid\mathcal F)=tb_1/N,\qquad
 v_{\rm next}=a\ \hbox{or}\ b_1. \tag{DH3}
\]
Zero-probability branches are not assigned reciprocal values. On a nonbridge both a and b_1 are positive. On a bridge exactly one branch is feasible, gamma=0, and its forced parity eta gives v_next=v/t^eta. Adaptivity does not change DH3 because the edge is chosen from the prefix before either color's answer.

The same statements hold under Q for its actual residual boundary S'=S triangle xy and correlation v'=g_H(S'). Before T the nominal and shifted sectors have the same branch support. At an allowed bridge their forced parity is the same. Write b0=G_G(x,y)>0 for the original target correlation. N22's exact likelihood is
\[
 Z_k=\frac{v'_k}{c b_0v_k},\qquad Z_0\ge1/c\ge1/3. \tag{DH4}
\]
Here b0, b_1 and the initial physical label b are different objects.

## 2. The necessary compensator and exact bridge factors

For a nonbridge put
\[
 \kappa_e=\log\frac{1+t}{1+t\gamma},\qquad
 C_k=\sum_{\substack{i<k\wedge T\\e_i\ {\rm nonbridge}}}\kappa_{e_i}.
 \tag{DH5}
\]
Hold all quantities fixed after T. Directly from DH3,
\[
 E_P(v_{\rm next}^{-1}\mid\mathcal F)
   =\frac{1+t}{N}
   =e^{\kappa_e}v^{-1}\quad\hbox{on a nonbridge}. \tag{DH6}
\]
Thus the reciprocal itself is generally not harmonic. Its correct compensated version is
\[
 K_k=e^{-C_k}/v_k,\qquad
 K'_k=c b_0e^{-C_k}/v'_k. \tag{DH7}
\]
K is a nonnegative P-supermartingale; K' is a nonnegative Q-supermartingale. They are martingales across every nonbridge answer. At an allowed bridge they are multiplied deterministically by t^eta, so an even bridge preserves them and an odd bridge kills a fraction 1−t. There is no need to compensate bridge queries at all.

These assertions are conditional on the complete four marks and both preceding parity records. The second-color kernel factors out of the conditional expectation, but it still determines subsequent policy choices through its actual source updates. It has not been replaced by a fresh vacuum after each query.

For every 0<p<=1, K^p and (K')^p are also nonnegative supermartingales by conditional concavity. This observation gives no upper-moment estimate for p>1. The exact second-moment production on a nonbridge illustrates the missing term. Put q*=t/(1+t), p_e=tb_1/N, and z=b_1/a. Then
\[
 \frac{K_{\rm next}}K=
 \begin{cases}
 (1-q_*)/(1-p_e),&\eta=0,\\
 q_*/p_e,&\eta=1,
 \end{cases}
\]
\[
 \frac{E_P(K_{\rm next}^2\mid\mathcal F)}{K^2}
 =1+\frac{(p_e-q_*)^2}{p_e(1-p_e)}
 =1+\frac{t(z-1)^2}{(1+t)^2z}. \tag{DH8}
\]
The shifted-source version holds under Q. This is an actual conditional chi-square production, not a new defect estimate. A bound for its occupation would require an additional control of real source odds or an equivalent quantity.

There is also an exact logarithmic balance. With 0 log 0=0,
\[
 E_P[-\log v_{\rm next}\mid\mathcal F]+\log v
 =\log\frac{1+t}{1+t\gamma}
  -D(\operatorname{Ber}p_e\Vert\operatorname{Ber}q_*). \tag{DH9}
\]
Unlike C_k, the first term in this one-step formula is retained at bridges as well. If the forced bit is even the two terms cancel; if it is odd their difference is log t, agreeing with v_next=v/t. This entropy is relative to the Bernoulli reference q*, not the target-shift discrepancy D(Ber q_k||Ber p_k) in IF23.

## 3. Exact common finite measure and original-prior cancellation

At every common prefix, not merely in a band,
\[
 \boxed{\quad Z_kK'_k=K_k.\quad} \tag{DH10}
\]
Consequently K_k dP and K'_k dQ are the same finite killed measure on that prefix sigma field. Their initial mass is alpha_w, so division by alpha_w makes a probability at time zero and a subprobability thereafter. In the finite graph, or across bounded query horizons, its one-step mass loss is exactly the allowed odd-bridge killing in DH7. No absence of additional loss at an unbounded limiting stop is asserted.

The initial means cancel the original source normalizers exactly:
\[
 E_PK_0=\sum_{a,b}\pi_{ab}/G_G(a,b)=W_0^2/V=\alpha_w,
\]
\[
 E_QK'_0
 =\sum_{a,b,x,y}\frac{w_aw_bw_xw_y\,g_G(abxy)}{cV^2}
                  \frac{cG_G(x,y)}{g_G(abxy)}
 =\alpha_w. \tag{DH11}
\]
All ordered and repeated marks are retained. Initial connectedness and positive couplings ensure positive even-source correlations; zero w coefficients contribute zero prior mass. These are exact all-source identities, not H-only inverse-moment estimates.

For clarity this auxiliary killed measure can be described completely. Its initial marks, after division by alpha_w, have law
\[
 (w_a/W_0)(w_b/W_0)\,\pi_{xy}.
\]
At a nonbridge the first answer has the independent reference Bernoulli probability q*, because multiplying its true P probability by the factor in DH8 gives q*_eta. The second answer keeps its genuine conditional second-color law. At a bridge the only feasible first answer is retained with mass t^eta; missing mass is sent to a cemetery state. Query choices and the common stop are still the original functions of the nominal observed history. The corresponding construction from Q is identical, using DH10 and the same forced bridge parity.

This reference is a comparison device with an explicitly different initial mark law and killed kernels. It is **not** asserted to be the original NS probability, an independent random-current law, or a replacement source experiment. All final costs below remain under the actual Q law.

The usual fixed-source ratio supermartingales in SE and RHC instead have numerators with fixed spin-source insertions, so numerator and denominator satisfy the same edge recurrence. Here the numerator 1 of 1/g_H(S) does not follow that recurrence; DH5 is its exact repair. Standard Doob-transform and likelihood facts are not claimed as new mechanisms. The displayed normalizer and killed reference are the specific finite calculation needed for this inverse-source attempt.

## 4. What the likelihood band actually pays

Let sigma be LB's original first-exit stop, including its initial good-mark flag, two likelihood barriers, prospective Gaussian clock and original common stop. In particular k<sigma implies Z_k<M. Its other restrictions are not needed for the following upper estimate. The overshoot answer at the last k<sigma remains counted.

Let theta_j be the prefix immediately before the j-th nonbridge query retained before sigma, when it exists. It is a stopping-time selection from the same prefix filtration: after seeing the previous answer, the next edge type and all stop flags are already known. For an absent j-th query cap its selection at sigma and omit its contribution. Finite-horizon optional sampling of the nonnegative supermartingale K', followed by Fatou, gives
\[
 E_Q[K'_{\theta_j};\theta_j<\sigma]\le\alpha_w .
\]
There have been j−1 nonbridge queries, so C_theta_j<= (j−1)log(1+t). Since DH4 and DH7 give
\(v_k^{-1}=Z_ke^{C_k}K'_k\), and s_k>=v_k, it follows that
\[
 \boxed{\quad
 E_Q[s_{\theta_j}^{-1};\theta_j<\sigma]
 \le M\alpha_w(1+t)^{j-1}.
 \quad} \tag{DH12}
\]
The inequality is about actual selected pre-query prefixes. It is not obtained by assigning IF's initial law to them. It requires no source-odds bound, no finite expected lifetime and no after-query likelihood bound. The same argument, using concavity and the initial mass, yields
\[
 E_Q[s_{\theta_j}^{-p};\theta_j<\sigma]
 \le (M\alpha_w)^p(1+t)^{p(j-1)}
 \quad(0<p\le1).
\]
Here one may apply Jensen to E_Q[(K'_theta_j)^p] after optional sampling; no uniform higher initial moment is inserted.

There is a concrete but limited finite-occupation consequence. Set d_k=|q_k-p_k|, where q_k is the actual Q odd probability and p_k the actual P odd probability. Let
\[
 J_N=E_Q\sum_{\substack{k<\sigma,\ e_k\ {\rm nonbridge}\\
                        \text{nonbridge ordinal}\le N}}d_k,
 \qquad
 B_N=E_Q\sum_{\text{same }k}s_k^2d_k.
\]
The inherited SFN11 and predictable restriction give B_N<=delta/c. Also d_k<=1 and DH12 give
\[
 E_Q\sum_{\text{same }k}s_k^{-1}d_k
 \le M\alpha_w\sum_{j=0}^{N-1}(1+t)^j
 =\frac{M\alpha_w}{t}[(1+t)^N-1].
\]
Apply Holder on the genuine marked-prefix cost measure
\(E_Q\sum d_k\): \(1=(s_k^2)^{1/3}(s_k^{-1})^{2/3}\). Hence
\[
 \boxed{\quad
 J_N\le\min\left\{N,\
    \left(\frac{\delta}{c}\right)^{1/3}
    \left(\frac{M\alpha_w}{t}[(1+t)^N-1]\right)^{2/3}
                 \right\}.
 \quad} \tag{DH13}
\]
N=0 gives zero. All formulas are homogeneous in the physical source w, and V and pi are unchanged.

If the final counted answer causes the LB upper or lower exit, it contributes its full d_k to DH13. No post-answer Z bound appears in the proof. Stopping before every possible overshoot is neither performed nor justified. For the actual KL cost, the unbounded entropy-secant factor C(p_k) remains; the estimate d_k<=1 cannot be silently substituted for D_k.

## 5. Why this does not close the original occupation problem

The compensator is quantitatively substantial in the original cubic model. For a queried nearest-neighbor edge in any actual edge-deleted cubic graph at J=beta_c, D=H−e leaves each endpoint with at most five neighbors. Conditioning on all other spins gives
\[
 0\le\gamma=E_D(\sigma_u\sigma_v)
 \le\tanh(5\beta_c)<1.
\]
This elementary finite-energy estimate passes to the free infinite state on the fixed deleted graph. Therefore every nonbridge summand satisfies
\[
 0<\kappa_*=
 \log\frac{1+t}{1+t\tanh(5\beta_c)}
 \le\kappa_e\le\log(1+t),\qquad
 \kappa_*\,n_{\rm nb}(k)\le C_k
 \le\log(1+t)\,n_{\rm nb}(k). \tag{DH14}
\]
Thus a uniform removal of exp(C_k) is a substantive new occupation estimate, not optional sampling of the compensated process.

At fixed full Gaussian width, W0 is of order R³; where the accepted V_R≈R³lambda_R normalization holds, alpha_w≈R³/lambda_R=g_R^{-1}. DH13 then carries the explicit factor \((\delta/g_R^2)^{1/3}\) as well as exponential dependence on N. Even a fixed N does not produce a scale-independent O(delta) estimate. It gives no positive critical amplitude. No optimization over N or initial reciprocal moment is claimed to remove those factors.

LB's clock bounds a sum of Gaussian origin weights and, in its proof, supplies a tail only on the terminal separating response. It is not a uniform nonbridge-count moment or an exponential moment of C_k under the measure entering DH12. Since Gaussian weights can be arbitrarily small, the displayed weighted-clock bound alone supplies no deterministic bound for all query counts. This observation is a limit of the available inequalities; no new rare-record or actual-model counterexample is asserted.

The exact residual problem can be stated without losing the cost law. On a finite portion of LB's regular sector write
\[
 B=E_Q\sum s_k^2d_k\le\delta/c,\qquad
 \Pi=\frac{s_k^2d_k\,Q(d\hbox{prefix})}{B}
 \quad(B>0).
\]
Then
\[
 E_Q\sum d_k=B\,E_\Pi[s_k^{-2}]. \tag{DH15}
\]
When B=0 strict source positivity gives zero cost. IF23 is the KL counterpart, with C(p_k)/s_k² and its actual KL-weighted law. DH7–13 control a different compensated one-time/killed-reference measure. They do not bound either reciprocal under these cost-biased occupation laws. DH8 displays an additional genuine odds-production term when trying to raise the reciprocal supermartingale to the power two.

The exact finite estimates do not exclude a stronger law-preserving comparison or a cancellation in the transverse signed account. They identify what this direct reciprocal/Doob route proves, and where its unremoved factors enter. Transport_review's concurrently developing source-weighted transverse comparison was communicated as an unfrozen candidate; it is not a proof input here. SFN11 alone is the reviewed payment used in DH13.

## 6. Fixed-source passage, attribution and execution

The finite derivation uses SE3's parity recurrence and N22's exact common-stop likelihood. For the actual infinite critical model, define v_k, v'_k and gamma_k by free correlations on each actual finite deleted prefix; no infinite parity partition is assigned a value. There are finitely many residual source sites at every finite prefix and their feasible correlations are positive. The edge identities and local finite-energy estimate pass through genuine free outer boxes, or follow directly from the finite-edge Gibbs identity. Conditional source kernels and fixed-source finite lifetime are the adopted NS/KS/N22 inputs.

For a fixed finite set of physical marks, optional sampling is first done at bounded query horizons. Nonnegative potentials permit Fatou at later a.s.-finite stops; no no-loss equality or UI of K/K' is asserted. Restore the complete summable Gaussian at each fixed real R. DH11's source sums are positive and cancel exactly, giving finite initial mass W0²/V, so countable mark mixtures preserve the supermartingale estimates. Define LB's flags directly in this actual law, as its theorem does; do not pass threshold indicators through a weak limit. Only afterward study R on the same H/SQ family when invoking its spatial scale relations or LB's compulsory lower bound.

The ancestor law and partition recurrence belong to NS/SE; N22 supplies the common stopped likelihood; SFN supplies the source-weighted TV payment; IF supplies the existing initial/history distinction; TV/LB supply the compulsory transverse cost and its first-exit sector. RHC already records the uncancelled source denominator in response-height occupations. This note does not rename those results or claim a repository-wide novelty audit. Its specific additions are DH5–14's reciprocal dynamics, the exact common killed measure and source-prior cancellation, and the stated finite-nonbridge occupation bound with its cost retained.

The source ledger records full and selected fresh reads separately from retained author or earlier intake reading. No external primary source was newly consulted. Root requested this route and received candidate formulas but supplied no derivation. Transport_review received the reciprocal formulas and sent its separate unfrozen transverse candidate; that candidate is not used. No mathematical program, numerical scan, graph enumeration, symbolic checker or test replay was written or run. File operations only preserve source bytes and record identities. A complete nonauthor review of this new candidate remains required. The actual full-history payment and all original non-Gaussian conformal-limit obligations remain open.

