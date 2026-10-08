# Quantitative Schwartz covariance paths and a logarithmic-dose integral

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's coordinating investigator. This note composes the peer DV product-variance estimate, the separately frozen DC actual dose derivative and common-mark construction, and the older SD Schwartz envelope. The stronger covariance bounds do not assume a vanishing Binder deficit. The all-moment consequence still requires that hypothesis. Every predecessor and peer manuscript is unchanged; this is new author work, not a nonauthor review or a completed publication. This candidate-stage sentence is preserved as preparation history. The canonical links the [complete nonauthor review](review-schwartz-dose-concentration-and-logarithmic-integral.md), which found no required mathematical or scope correction. The reviewer discloses its DC antecedent authorship and earlier source-intake role.

The actual independent rational plane masks are used throughout. In particular the derivative below is not the derivative of the annealed law. A retained Bernoulli factor gives a variance bound by the actual dose response and an integrable fluctuation budget over the whole logarithmic dose axis. These estimates concern centered covariance functions; the large-dose mean screen remains open.

## 1. Finite laws, positive envelopes and exact derivative

Let H be a finite zero-field free pair-ferromagnetic graph, I a fixed eligible vertex set and q_i>=0. For real coefficient arrays c,d define the true deleted covariance C_B(c,d), padding the deleted spin coordinates by zero, and keep the full original covariance G_H in the deterministic potentials. Set
\[
 \begin{gathered}
 p_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},\qquad
 B_\alpha=\{i:U_i\le p_i(\alpha)\},\qquad
 X(\alpha)=C_{B_\alpha}(c,d),\\
 \ell_i=F_{|c|}^H(i)F_{|d|}^H(i),\qquad
 L_*=\sup_i\ell_i,\qquad
 K=\sum_iq_i\ell_i,\qquad
 m_+(\alpha)=E C_{B_\alpha}(|c|,|d|).
 \tag{QD1}
\]
Here one family of independent uniform marks U is drawn for all doses. Zero rates are omitted or remain deterministic absent flags. For an empty eligible set define L_*=0. The sources and their normalization do not change with the mask.

The already established all-label one-hole DSS comparison on each actual remaining free graph is
0<=G_A(x,y)-G_{A\setminus i}(x,y)<=G_A(x,i)G_A(y,i).
It includes x=i or y=i by zero extension, and includes repeated x=y. GKS and coefficient positivity therefore give, for i notin B,
\[
 \begin{split}
 \Delta_i^+(B)&:=C_B(|c|,|d|)
                    -C_{B\cup i}(|c|,|d|)\in[0,\ell_i],\\
 |\Delta_i(B)|&:=
 |C_B(c,d)-C_{B\cup i}(c,d)|
                    \le\Delta_i^+(B).
 \end{split}
 \tag{QD2}
\]
The second inequality keeps the same positive deletion kernel before taking absolute coefficients. It is stronger for this purpose than replacing the signed loss immediately by the constant ell_i. It assigns no sign to a signed covariance path and no Loewner order to a covariance difference.

Let B_alpha^{-i} have the actual product law of the other flags. Pairing absent/present terms when differentiating the finite product probabilities gives the DC Russo identity
\[
 -m_+'(\alpha)
 =\sum_i\frac{q_i}{(1+\alpha q_i)^2}
       E\Delta_i^+(B_\alpha^{-i}),\qquad
 0\le -m_+'(\alpha)\le K .
 \tag{QD3}
\]
This is the original independent dose, including its right derivative at zero. The coefficient is p_i', not the conditional arrival hazard. The same computation gives the signed derivative, whose absolute value is at most K.

## 2. A response-weighted product variance inequality

The finite product conditional-variance inequality gives
\[
 \operatorname{Var}X(\alpha)
 \le\sum_i p_i(\alpha)(1-p_i(\alpha))
         E[\Delta_i(B_\alpha^{-i})^2].
 \tag{QD4}
\]
For completeness this inequality follows by induction on the number of independent flags. Split off the last flag in the variance decomposition. Apply the inductive inequality to the conditional mean in the remaining flags; conditional Jensen bounds each difference of those means by the mean squared difference of the original function. The last conditional-variance term has its exact Bernoulli coefficient. This proves QD4 with coefficient one, including unequal success probabilities. Equivalently a two-value resampling identity cancels the conventional one-half factor.

The original rational probabilities satisfy the exact identity
p_i(1-p_i)=alpha p_i'. By QD2,
Delta_i^2<=ell_i Delta_i^+<=L_* Delta_i^+.
Consequently
\[
 \boxed{\qquad
 \operatorname{Var}C_{B_\alpha}(c,d)
 \le-\alpha L_* m_+'(\alpha)
 \le\alpha L_*K,\qquad \alpha>0 .
 \qquad}
 \tag{QD5}
\]
When c,d are nonnegative, m_+ is their own covariance mean. For signed sources it is the absolute-source mean defined in QD1, not their signed mean. The first inequality retains the actual response; the last is the coarser DV product bound after sup_i ell_i is taken.

Integrating the first inequality over 0<a<b<infinity gives
\[
 \boxed{\qquad
 \int_a^b\operatorname{Var}C_{B_\alpha}(c,d)\,\frac{d\alpha}{\alpha}
 \le L_*[m_+(a)-m_+(b)] .
 \qquad}
 \tag{QD6}
\]
The endpoint a=0 follows by continuity of m_+ and monotone convergence of the nonnegative integral. Since m_+ is nonnegative and decreasing, its numerical limit m_+(infinity) exists. Sending b to infinity then proves
\[
 \int_0^\infty\operatorname{Var}C_{B_\alpha}(c,d)\,
             \frac{d\alpha}{\alpha}
 \le L_*[m_+(0)-m_+(\infty)]
 \le L_* C_\varnothing(|c|,|d|).
 \tag{QD7}
\]
At this stage m_+(infinity) is only the monotone limit of scalar means. It has not been identified with a model on a fully removed infinite plane. No interchange of an infinite-dose limit and a free exhaustion is required or asserted.

## 3. Countable masks at a fixed scale

The same conclusions hold for summable c,d on Z3 and summable q on its plane, with each finite B evaluated in the actual critical free state on Z3\B. Prove the one-hole comparison with finite sources and outer boxes first. At fixed finite B, exhaust the free box and then remove the summable source cutoff. Original GKS domination and the l1 bounds pass QD2.

For a fixed M, E|B_M|<=M sum_i q_i<infinity. Hence B_M is finite almost surely and the common-mask covariance path has finitely many jumps on [0,M]. Under finite plane windows I_n increasing to the plane, B_alpha intersect I_n eventually equals B_alpha simultaneously for all alpha<=M on each realization. The uniform deterministic l1 bound on every covariance passes the single-dose variances in QD4. Their sums are dominated by M sum q_i ell_i^2<infinity.

The mean and derivative passage can also be quantified. The covariance telescope gives an L1 uniform-path error at most M sum_{i outside I_n}q_i ell_i. The missing derivative terms are at most that tail sum without M; the retained derivative terms differ by at most 2 K M sum_{i outside I_n}q_i, because the two other-flag masks agree unless an outside flag has arrived by time M. Therefore finite-window derivatives converge uniformly on [0,M], and their means do also. The limiting mean is C1, one-sided at zero, with precisely QD3.

This proves QD5--QD6 for every fixed finite interval, after the actual fixed-scale construction. The increasing integral limit proves QD7 directly; its numerical mean limit is bounded between zero and the undeleted covariance. No uniform-in-scale total-variation approximation, infinite flag dynamics or annealed conditional is used.

## 4. Direct Schwartz budgets on the original SQ list

Use the unchanged CA/DC/DV plane calibration and the unchanged original Gaussian bulk normalizer:
\[
 \begin{gathered}
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_x w_R(x)G(x),\quad
 V_R=E X_{w_R}^2,\quad
 q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G},\\
 V_R\asymp R^3\lambda_R,\qquad
 \sum_{i\in P}q_{R,i}\le C R^3/\lambda_R,\qquad
 \sup_z F_{w_R}(z)\le C\lambda_R,\qquad
 \varepsilon_R:=\lambda_R/R^3\le C/R .
 \end{gathered}
 \tag{QD8}
\]
These combined comparisons hold on the inherited sufficiently large SQ tail. The last inequality follows from the retained original infrared bound. The global potential supremum includes all bulk centers, not just the plane. No selected list, plane norm or normalizer is changed.

Fix ell>3 and p_ell(f)=sup_u(1+|u|)^ell |f(u)|. The SD integer-translate positive envelope gives
|f(x/R)|<=sum_k a_{R,k} w_R(x-floor(R)k), with nonnegative coefficients of sum at most A_ell p_ell(f), uniformly for real R>=1. Applying the original global potential bound at each translated center and using original translation invariance gives, for c_{R,f}(x)=f(x/R)/sqrt(V_R),
\[
 \begin{split}
 \sup_i F_{|c_{R,f}|}(i)&\le
       C A_\ell p_\ell(f)\lambda_R/\sqrt{V_R},\\
 L_{*,R}(f,h)&\le C_\ell p_\ell(f)p_\ell(h)\varepsilon_R,\\
 K_R(f,h)&\le C_\ell p_\ell(f)p_\ell(h),\\
 \sup_B|C_{R,B}(f,h)|&\le A_\ell^2p_\ell(f)p_\ell(h).
 \end{split}
 \tag{QD9}
\]
The last line is SD's original variance envelope plus domain comparison. All these statements also apply to absolute coefficient arrays, whether or not |f| is smooth. The calculation needs its weighted supremum and summability; it does not require |f| to be a Schwartz test function. The punctured state itself is not declared translation invariant.

QD5 and QD7 now prove for every fixed real Schwartz pair
\[
 \begin{split}
 \sup_{\alpha\le M}\operatorname{Var}C_{R,B_\alpha}(f,h)
 &\le C_\ell M[p_\ell(f)p_\ell(h)]^2\varepsilon_R,\\
 \int_0^\infty\operatorname{Var}C_{R,B_\alpha}(f,h)
                  \frac{d\alpha}{\alpha}
 &\le C_\ell[p_\ell(f)p_\ell(h)]^2\varepsilon_R .
 \end{split}
 \tag{QD10}
\]
The first holds for every finite M; the second covers the whole positive dose axis. Neither assumes delta_R tends to zero. Unlike a compact-support approximation, these direct bounds keep an explicit rate for every fixed Schwartz pair.

With the common marking already constructed, Tonelli gives an equivalent random-function statement:
\[
 E\int_{-\infty}^{\infty}
 \left|C_{R,B_{e^s}}(f,h)-E C_{R,B_{e^s}}(f,h)\right|^2 ds
 \le C_{\ell,f,h}\varepsilon_R .
 \tag{QD11}
\]
Joint measurability follows from the right-continuous finite-jump paths on bounded dose intervals. Thus the centered covariance paths converge to zero in L2 of the joint probability/log-dose measure. This is an integral norm, not a supremum in dose or a norm of the uncentered mean.

## 5. A bounded-variation grid for a growing dose interval

A small refinement of the DC grid lemma avoids an unnecessary factor M in the mesh error. Let X(alpha), 0<=alpha<=M, be nonincreasing paths with values in [0,D], continuous mean m, and sup_alpha Var X(alpha)<=v. For any integer N>=1 choose deterministic doses at the successive levels of m separated by D/N, and include 0 and M. Continuity of m ensures that all levels between m(0) and m(M) are hit. First hitting times, with duplicate endpoints removed, give at most N+2 grid points and mean oscillation at most D/N between consecutive points. If m has flat intervals, the same upper/lower endpoint argument still applies.

For a dose between two grid points, monotonicity bounds X by its endpoint values and the mean by its endpoint values. Thus, exactly as in DC but with this mean-level grid,
\[
 \sup_{\alpha\le M}|X(\alpha)-m(\alpha)|
 \le\max_{\alpha_j}|X(\alpha_j)-m(\alpha_j)|+\frac DN,
 \qquad
 \left\|\sup_{\alpha\le M}|X-m|\right\|_2
 \le\sqrt{(N+2)v}+\frac DN .
 \tag{QD12}
\]
The grid depends on the deterministic mean, not on a sampled path. Consequently each grid variance is bounded by v without optional-sampling or selection costs. The supremum is measurable by right continuity and a countable dense dose set. If D=0 the path is identically zero.

For nonnegative normalized Schwartz coefficient arrays, QD9 gives a uniform D and QD10 gives v<=C M epsilon_R. Taking N=ceil((M epsilon_R)^(-1/3)) when 0<M epsilon_R<=1, and using the deterministic bound when M epsilon_R>1, proves
\[
 \left\|\sup_{\alpha\le M}
    |C_{R,B_\alpha}(f,h)-E C_{R,B_\alpha}(f,h)|\right\|_2
 \le C_{\ell,f,h}\min\{1,(M\varepsilon_R)^{1/3}\}.
 \tag{QD13}
\]
For arbitrary real f,h, split the two coefficient arrays into their positive and negative parts. QD13 applies to each of the four positive-pair covariances with the SAME marks; the triangle inequality proves QD13 for their signed sum. Their possibly nonsmooth absolute/positive profiles satisfy precisely the same QD9 envelope. The proof does not assign monotonicity to a signed diagonal variance or to an entire matrix in Loewner order. At M=0 there are no holes and the centered process is zero.

For a fixed finite Schwartz family, a finite maximum of the entry errors obeys the corresponding estimate with a family-dependent constant. Therefore for every declared deterministic finite dose range M_R satisfying M_R epsilon_R->0 on the same SQ list,
\[
 \left\|\max_{i,j}\sup_{0\le\alpha\le M_R}
   |C_{R,B_\alpha}(f_i,f_j)-E C_{R,B_\alpha}(f_i,f_j)|
 \right\|_2\longrightarrow0 .
 \tag{QD14}
\]
The direct sufficient condition M_R=o(R) follows from epsilon_R<=C/R; the sharper condition M_R lambda_R/R^3->0 is retained. This is an explicit growing-dose regime, not an unspecified interchange of limits. Uniform deterministic covariance bounds also give convergence in every fixed finite Lp; L-infinity convergence is not inferred.

For each fixed bounded interval the actual mean matrices are uniformly Lipschitz by QD3 and QD9. They are bounded and positive semidefinite at each dose. Their uniformly convergent subsequences are therefore deterministic continuous covariance-matrix curves, and QD13 concentrates the common-mask covariances around them. The means of the whole original scale list need not converge. Increasing M_R in QD14 does not identify any mean or prove that its tail is zero.

## 6. A quantitative all-moment consequence on a Gaussianizing branch

This part alone additionally assumes the unchanged SQ subsequence has B_R=2delta_R->0, with B_R the original normalized Gaussian-source fourth defect. For each finite mask B sample a fresh zero-field free spin field on its complement and define
Psi_R^B(f)=V_R^(-1/2)sum_{x notin B}f(x/R)sigma_x.
The conditional field is the one in the published CG manuscript, with its original normalizer.

For a fixed real Schwartz family f_1,...,f_k, z in a fixed compact K subset C^k, and F_z=sum_i z_i f_i, the CG conditional all-order argument gives
\[
 \sup_{\text{finite }B,\ z\in K}
 \left|E_B e^{\sum_i z_i\Psi_R^B(f_i)}
       -\exp\!\left(\tfrac12 C_{R,B}(F_z,F_z)\right)\right|
 \le C_{K,f}B_R
 \tag{QD15}
\]
on an eventual tail of that branch. Its proof uses finite fourth-kernel deletion comparison, the positive-source Lee--Yang power sum and explicit signed polarization. It is uniform over all finite masks; no observation conditioning is being imposed. The limiting analytic radius increases as B_R decreases, which is why every fixed compact K is eventually allowed.

Put bar C_R(alpha;i,j)=E C_{R,B_alpha}(f_i,f_j), its actual independent-mask mean. Let
W=(C_{R,B_alpha}(F_z,F_z)-bar C_R(alpha;F_z,F_z))/2.
Then EW=0, |W| is bounded by a fixed compact-dependent constant from QD9, and
E|W|^2<=C_{K,f}sum_{ij}Var C_{R,B_alpha}(f_i,f_j).
The elementary bound |e^W-1-W|<=exp(|W|)|W|^2/2 and QD10 imply
\[
 \boxed{\quad
 \sup_{\substack{0\le\alpha\le M\\z\in K}}
 \left|E e^{\sum_i z_i\Psi_R^{B_\alpha}(f_i)}
       -e^{\frac12\sum_{ij}z_i z_j\bar C_R(\alpha;i,j)}\right|
 \le C_{K,\ell,f}\,[B_R+M\varepsilon_R] .
 \quad}
 \tag{QD16}
\]
The constant is independent of M. Conditional error QD15 is mask-uniform, and the means and conditional covariances are bounded independently of dose. Consequently QD16 remains useful on every declared M_R with M_R epsilon_R->0. No extra Schwartz cutoff error or qualitative CA cavity error enters this new rate.

Cauchy estimates on a fixed complex polydisk about zero give, for every fixed multi-index n=(n_1,...,n_k),
\[
 \sup_{\alpha\le M_R}
 \left| E\prod_i\Psi_R^{B_\alpha}(f_i)^{n_i}
       -\operatorname{Wick}_{\bar C_R(\alpha)}
                     (f_1^{[n_1]},\ldots,f_k^{[n_k]})\right|
 \le C_{n,\ell,f}[B_R+M_R\varepsilon_R]\longrightarrow0 .
 \tag{QD17}
\]
Here Wick denotes the sum over pairings of the repeated indexed list, zero at odd total order and one for the empty list. At total order two the difference is exactly zero by the definition of the actual mean covariance; every odd moment is exactly zero by spin flip. At each fixed R the generating functions are entire, since the fixed summable source bounds the random spin sum uniformly over all masks. No formal series or unsigned-only Lee--Yang assertion is applied directly to signed probes.

The CG negative-Hermite tightness estimate is unchanged and already uniform over all finite-mask mixtures. QD16--QD17 refine its moment-error statement, including the declared growing-dose range; they do not specify a joint spin-field process across doses. The common marks specify covariance paths only. They also do not prove that a vanishing-defect branch exists or identify its covariance means.

## 7. Sources, authorship and remaining original obligations

The elementary conditional-variance and monotone-grid mechanisms are not claimed as new general probability theorems. The new deduction here retains their exact original rational factors to obtain QD5--QD7 and QD11, pays all Schwartz constants directly in QD9--QD10, and combines the mean-level grid and conditional cumulant estimate in QD13--QD17. The antecedents retain their source credit and frozen scopes.

| Source | Actual Git blob; UTF-8 B / LF; SHA-256 | Exact author-side reading and use |
| --- | --- | --- |
| Peer3.3.3 DV, work/vacancy-influence-and-covariance-concentration.md at 6a4306a791464512516a26009cb71b9800b322c5 | 9449ed6acda3b817c8e9f01a33c257e10e9cea57; 24669 /344; 4076ec612f786f57abfbfe4570974b95aa140e0e7d78e7a854bdc007fe9061ca | Fresh complete 1--344, including adoption banner. The actual independent product inequality and source calibration are used; no annealed heatbath gap is needed in QD. |
| DV complete nonauthor review at the same commit | 680ebe0a24e90a90e9ffe1fb39b57365d0227785; 30403 /373; 15b4da87ed0360ec60606fa93b0f04de435fbcc6ce98d104fb862ca6b3ae801d | Fresh complete 1--373. The all-real shell versus same-SQ decay clarification, actual laws and fixed-scale order are retained. The reviewer's own AV authorship remains distinct. |
| DC frozen author manuscript, A common-mark dose process for independent-vacancy covariances | b48b4b56ad2e8923520668475db8887d9f4ee363; 24933 /283; ca76d8bd676eda39a5813a673b396186b77681ae806a64dc898cbe558df77865 | Root coauthor; complete actual 1--283 read after freeze. Actual product derivative, countable construction, direct Schwartz mean budget and grid mechanism are reconstructed above. DC's independent review/publication is a separate process; it is not pre-certified by this author record. |
| Own SD, work/schwartz-defect-tangent.md at 24d83b0cf1733542643f25404c0ed8aa1cc61afe | 27ef8230523c78b41ca443801188119f90d42d78; 20416 /294; 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 | Retained complete 294-LF reading and actual path check from CG. Its positive integer-translate and variance envelope, specifically SD3--SD4, are the inputs. The complete 108-LF SD review was also previously read; no new full rereading is claimed. |
| Own CG canonical, work/independent-vacancy-schwartz-gaussianization.md at 456e79d7e1481c766cd131cf5f619b15e44b152f | 43cd03ff6469e6d6a080ee5e6ff96d0a24c3226e; 26726 /276; 54b5fa33e40c582715bf4a7d7e9606b6fb4cf759513860bffaa804a1f715c484 | Root author, complete actual publication readback and retained author reconstruction. QD15 adopts the all-finite-mask conditional bound, not a false unconditional Gaussian premise. |
| CG complete nonauthor review at that actual publication | db765a109c814805b85802b61cf5f689fd3a797d; 33157 /150; b2ded067475298f276206f40e9bf95ba033de063c905c290b1a8fc88082c0d28 | Complete actual 134-LF prefix and 16-LF final appendix read. The append-only CA12/CG12 label clarification is retained. This reviewer is not yet a reviewer of QD. |

The CA 350-LF source and 322-LF review underlying the plane/global-potential calibration were completely read and exact-path-bound in the preceding CG work, as recorded there. The original DSS finite covariance interface and infrared bound retain those earlier precisely limited sources; there is no new external-paper retrieval, full original infrared proof audit or broad novelty search in this note. Complete DV and DC source texts do not state the response-weighted logarithmic-dose conclusion; that bounded overlap check is not a repository-wide or literature-wide absence claim.

QD7 and QD11 bound centered fluctuations after subtracting the actual mean at every dose. A deterministic positive covariance curve has zero centered fluctuation and is compatible with those conclusions. This logical observation is not a critical Ising counterexample. Growing-dose concentration in QD14 and moment comparison in QD17 also retain their means. They cannot replace the R-first, then large-dose zero-tail with fixed-R convergence or with a different normalization.

The original non-Gaussian conformal-limit problem remains OPEN, including its fixed pure-power scaling, full real-mesh convergence, non-Gaussian amplitude and full conformal covariance. No susceptibility-scale native lower event, actual native-versus-Gaussian gain lower bound, EH/JD positive-time estimate or mean-screen identification is proved here. Finite algebra and analytic estimates supply this manuscript; no numerical experiment, current enumeration or simulation is used. The new author text requires its own complete nonauthor review and separately actual preservation/publication. The raw manuscript was subsequently saved as 9402b9262cf09f208a1a5f3e82d6525e9d93d739 and fully read back at 2026-10-08 12:35:55 UTC. Its complete separately actual raw-review prefix is c6a0eb8966ed607e535f22bac364375d10607301, 31881 B /157 LF, SHA-256 2408fe0e6b5c67717b014c3105da53dd8f193e5c91b0ddc80139a8d252df3099, read back at 2026-10-08 12:47:53 UTC. Canonical binding and path/tree/commit/ref publication are later distinct operations.
