# General physical marks and whole-record natural-input approximation

Ising 3.3.3. GN-v1. Sole author: foundation_audit. Author manuscript requiring a complete nonauthor review. Root supplied the research question, old SSW navigation and review coordination, but no new formula, construction or proof. The prospective reviewer's old-source preparation was independently frozen before receiving this manuscript. The original non-Gaussian conformal-limit problem remains OPEN.

This note continues NA's positive natural input for general four physical marks, and FKM's whole-record calculation for repeated pairs. It gives an exact overlap criterion for the declared full colored-FK input, an attained error region, and its unchanged full Gaussian mixture. A simple common kernel preserves the proper-Q record exactly and approximates the original-P record, including all nonrepeated marks, with all-real error O(R^(-2/3)). This uses complete input events and arbitrary probability kernels. It does not give a physical selected-spin construction, an online coupling, or an error small relative to the original deficit. The elementary measure optimization is an application of overlap/total-variation algebra, not a claim of a new general statistical comparison theorem.

## 1. Actual experiments and the positive input for every mark tuple

Keep the prescribed infinite critical free zero-field nearest-neighbor Ising state on Z³. At a real R>=1 use its full Gaussian w_R(v)=exp(-|v|²/(2R²)), X_R=sum_v w_R(v) sigma_v, V_R=E X_R², lambda_R=E[X_R sigma_0], and c_R=E X_R⁴/V_R² in [1,3]. Throughout, physical marks remain ordered and may coincide. Only their source sets are reduced modulo two. For U=(a,b,x,y), put
\[
 A=a\triangle b,\quad X=x\triangle y,\quad C=A\triangle X,
 \qquad s=g(A)=G(a,b),\quad u=g(X)=G(x,y),\quad z=g(C).
 \tag{GN1}
\]
Here X in a source-set position is distinct from the observable X_R. Every s,u,z is strictly positive: finite positive-coupling paths and GKS give s,u>0 and z>=su. Empty sources have correlation one. No uniform lower bound in the mark locations is asserted.

Let P^U and Q^U be the actual original and proper first-shift whole-record probabilities at these fixed marks. The raw current laws are respectively (mu_A,mu_empty) and (mu_C,mu_empty), with the identical original nominal policy initialized at (A,empty). T is ordinary nominal completion or the instant before the next graph deletion would separate x,y. The ordinary-completion answer is retained; the target-separating answer is excluded. The same ancillary queried integer magnitudes may be kept. No unread current counts or success-conditioned response law enter the record. NFK/PCC's proper normalization and terminal UI contract give
\[
 \ell_U=\frac{dQ^U}{dP^U}=\frac{s}{z}\,r_T,
 \qquad r_T=\frac{g_{H_T}(S_{1,T}\triangle X)}{g_{H_T}(S_{1,T})},
 \qquad r_0=z/s,\quad E_{P^U}\ell_U=1.
 \tag{GN2}
\]
All denominators are on supported nominal histories. This statement uses the already proved proper experiment, rather than inferring terminal probability from a local martingale. Actual finite lifetimes and padding make the full record measurable in the increasing union of finite stopped-record sigma-fields. A=empty gives immediate nominal completion and identical constant output records, even when C is nonempty.

Use exactly NFK/NA's base natural colored-FK law B on (q,Omega). It comes from two original independent spin replicas and their physical eligible-edge coins. For a finite even source set S, let F_S be the event that every complete Omega component meets S evenly. Conditional on (q,Omega), the first-spin component signs are independent fair signs, so the established positive input is
\[
 B(F_S)=g(S),\qquad B_S=\frac{\mathbf1_{F_S}}{g(S)}B.
 \tag{GN3}
\]
These are full component events on the infinite input space. For finite S they are measurable through the complete connectivity relation of its finitely many marked vertices. GN3 is a conditional spin-sign identity; it does not assume an arbitrary-source integer-current disintegration, stochastic ordering of union supports, or current FKG.

The general input pair is alpha_U=B_A and beta_U=B_C, as already defined in NA. Write E=F_A, F=F_C, and
\[
 h=B(E\cap F),\qquad B(E)=s,\quad B(F)=z,
 \qquad 0\le h\le\min(s,z,u).
 \tag{GN4}
\]
Indeed parity in each component gives F_A intersection F_C = F_A intersection F_X. Since A and X are two-point boundaries, h is B{a connected to b and x connected to y}, with self-connection interpreted as certain. This does not factor the two connections. In particular the bound h<=z uses only event inclusion.

The kernel K_U may use the complete (q,Omega), the fixed marks and auxiliary randomness to output the declared actual record space. It is common to both hypotheses and retains U. No physical locality, chronological access, computational construction or selected-spin constraint is imposed. These restrictions would define a smaller class. Let P_hat=alpha_U K_U, Q_hat=beta_U K_U and e_P=TV(P^U,P_hat), e_Q=TV(Q^U,Q_hat), with TV the supremum over events.

## 2. Exact criterion and all degeneracies

For finite positive measures M,N on the record space, denote their greatest common submeasure by M wedge N; its density against M+N is the pointwise minimum. Put I(P_*,Q_*)=(s P_* wedge z Q_*)(Records). The exact attainable-pair criterion is
\[
 (P_*,Q_*)\text{ is attainable}\quad\Longleftrightarrow\quad
 I(P_*,Q_*)\ge h.
 \tag{GN5}
\]
To prove necessity, restrict B K_U to E intersection F. This is a positive measure of mass h dominated by both s P_* and z Q_*. For sufficiency, choose a common submeasure mu_0 of mass h below s P_* wedge z Q_* (rescale the wedge if needed). If h>0, output mu_0/h on E intersection F. On E outside F output (s P_*-mu_0)/(s-h) when s>h, and on F outside E output (z Q_*-mu_0)/(z-h) when z>h. Outside E union F assign any fixed record probability. Each numerator is positive with the indicated mass. When one denominator vanishes its input set is B-null and an arbitrary probability is assigned there. When h=0 the intersection is null and mu_0=0. If I=0 and h=0 no division by I is taken. This constructs an actual measurable probability kernel and covers coinciding events, nested events and empty source sets. No nonatomicity assumption is required.

Define the scalar record deficiency
\[
 I_U=\int\min(s\,dP^U,z\,dQ^U)
       =s E_{P^U}\min(1,r_T),\qquad d_U=(h-I_U)_+.
 \tag{GN6}
\]
Equivalently d_U=[s E_{P^U}(1-r_T)_+-(s-h)]_+. The exclusive input mass s-h pays part of the terminal source-ratio deficit before a positive error is forced. This term must not be dropped for nonrepeated marks. For finite stopped records, proper conditional expectation gives ell_n=E[ell_U|F_(n wedge T)]. The corresponding overlaps decrease by concavity of the minimum, and converge to I_U by terminal L1 convergence; thus their deficiencies increase to d_U. This proves the whole-record limit without exchanging an infinite event with a merely local weak limit.

For any common kernel, overlap is at least h by GN5. The identity I(P,Q)=(s+z-||sP-zQ||_variation)/2 and the triangle inequality give
\[
 s e_P+z e_Q\ge d_U.
 \tag{GN7}
\]
Here variation is the full variation norm, whereas TV is its half for differences of probabilities; hence no extra factor two appears.

This inequality is sharp. If d=d_U>0, set M=s P^U, N=z Q^U, mu=M wedge N, nu=(M-N)_+, omega=(N-M)_+, L=nu(Records)=s-I_U, J=omega(Records)=z-I_U. Then L,J>0 and d<=min(L,J) because h<=min(s,z). For 0<=theta<=1 set
\[
 M_\theta=M+\theta d\left(\frac{\omega}{J}-\frac{\nu}{L}\right),
 \quad N_\theta=N+(1-\theta)d\left(\frac{\nu}{L}-\frac{\omega}{J}\right).
 \tag{GN8}
\]
These are positive measures of masses s,z: in the decomposition M=mu+nu, N=mu+omega, all remaining coefficients are nonnegative. Their difference is (1-d/L)nu-(1-d/J)omega, whose two parts remain singular. Consequently (M_theta wedge N_theta)(Records)=I_U+d=h. GN5 constructs a kernel with outputs M_theta/s,N_theta/z and precisely
\[
 (e_P,e_Q)=\left(\frac{\theta d_U}{s},\frac{(1-\theta)d_U}{z}\right).
 \tag{GN9}
\]
If d_U=0, GN5 directly gives exact outputs and no L or J division is used. It follows that nonnegative error budgets epsilon_P,epsilon_Q are feasible if and only if s epsilon_P+z epsilon_Q>=d_U. For arbitrary nonnegative cost coefficients a_0,b_0,
\[
 \inf_K(a_0 e_P+b_0 e_Q)=\min(a_0/s,b_0/z)d_U,
 \qquad \inf_K\max(e_P,e_Q)=\frac{d_U}{s+z}.
 \tag{GN10}
\]
The weighted optimum chooses an endpoint of GN9, and the minimax chooses theta=s/(s+z). These are attained optima in the declared class. Budgets describe upper bounds on errors, not exact realization of every larger coordinate pair.

For the old repeated pair U=(a,b,a,b), C=empty, z=1 and h=s. GN6 becomes (sP-Q)_+(Records) and GN5 becomes Q_*>=sP_*. Thus FKM1–9 are recovered with precisely their original normalization. If either generating pair is repeated internally, the corresponding source may be empty; GN5–10 already handle this. In particular A=empty or X=empty gives the actual identical output records and d_U=0. No physical mark is discarded from later source sums.

After an arbitrary common preprocessing, GN7 and all necessary lower bounds remain valid by the same inherited common submeasure. Sufficiency and the attaining kernels require that E and F still be measurable. They apply to the full colored-FK input and to extensions retaining it. They are not claimed for the original spin-pair projection, a finite inspection of Omega, an online policy, or a selected-spin response. FKM's strict spin-input lower bound on obstructed repeated tuples remains compatible with this larger-class optimum.

## 3. Exact original-mixture optimum, including the nonrepeated sector

Write W_4(U)=w_a w_b w_x w_y. The original four-mark priors and proper normalized changed priors are, unchanged,
\[
 p_R(U)=\frac{W_4(U)s u}{V_R^2},\qquad
 q_R(U)=\frac{W_4(U)z}{c_R V_R^2}.
 \tag{GN11}
\]
They both have mass one. Define the two natural input experiments on (U,q,Omega) by these priors and conditional laws B_A,B_C, respectively. Define their desired outputs by the same priors and actual P^U,Q^U. K keeps the marks exactly. Thus the two joint TV errors are E_P^K=sum_U p_R(U)e_P^U and E_Q^K=sum_U q_R(U)e_Q^U. The countable mark set permits independent measurable selection of the explicit kernels in GN8–9. Substituting the actual coefficients into GN10 gives the exact whole-mixture result
\[
 \inf_K(E_P^K+E_Q^K)
 =\frac1{V_R^2}\sum_U W_4(U)\min(u,1/c_R)d_U.
 \tag{GN12}
\]
All parameters s,z,h and d_U remain tuple-dependent until after their conditional optimization. No pointwise domination factor is replaced by a uniform constant. The same formula holds for the restricted sum over any deterministic physical-mark sector, by choosing the kernel separately on its complement. In particular it applies to the complement of the repeated-pair sector treated by FKM.

We next give an explicit bound without estimating the individual terminal ratios. For each U define a simpler kernel: on F output the actual Q^U record probability; on E outside F output P^U; elsewhere assign any probability. Its changed output is exactly Q^U. Its original output is (1-h/s)P^U+(h/s)Q^U. It follows that
\[
 E_Q^K=0,\qquad
 E_P^K=\frac1{V_R^2}\sum_U W_4(U)u h_U\operatorname{TV}(P^U,Q^U)
 \le\frac1{V_R^2}\sum_U W_4(U)u z.
 \tag{GN13}
\]
This is a single common kernel on the full marked input, not a change of either mark prior or of its target record. The formula samples the target probabilities using auxiliary randomness; it does not purport to reconstruct the original currents from Omega. Knowing F means access to complete source-component parities, not to a legal finite prefix.

Let F_v=E[X_R sigma_v] and define the full weighted bubble B_R^(w)=sum_(x,y) w_x w_y G(x-y)². The repeated-label Lebowitz inequality, summed against w_a w_b, is
\[
 \sum_{a,b}w_aw_b g(a,b,x,y)
 =E[X_R^2\sigma_x\sigma_y]
 \le V_R G(x-y)+2F_xF_y.
 \tag{GN14}
\]
Multiplying by w_x w_y G(x-y), summing, and using WS's F_v<=lambda_R and sum w_x w_y G=V_R yields
\[
 E_P^K\le\min\left(1,\frac{B_R^{(w)}}{V_R}
                            +\frac{2\lambda_R^2}{V_R}\right).
 \tag{GN15}
\]
This step retains the original full source and V_R. It uses the four-point sign, not a six-point sign or a current support comparison. Coincident labels are included by the same inequality.

## 4. All-real quantitative decay in the actual critical model

Put b_r=sum_v w_r(v)G(v)². Completing the square, with no continuum replacement of the lattice sum, gives
\[
 \sum_x w_R(x)w_R(x+v)
 =e^{-|v|^2/(4R^2)}\sum_x e^{-|x+v/2|^2/R^2}
 \le C R^3 w_{\sqrt2 R}(v),\qquad R\ge1.
 \tag{GN16}
\]
The shifted one-dimensional lattice Gaussian sum is uniformly at most C R, by partition into unit intervals or a nearest-point comparison. Hence B_R^(w)<=C R³ b_(sqrt2 R). Notice the single weight w_x w_y, rather than w_x²w_y², and the width sqrt2 R. WS and GW4 then give V_R>=c R³ lambda_R and lambda_(sqrt2 R)<=2^(3/2)lambda_R.

The existing infrared/MMS bound is 0<=G(v)<=C/(1+|v|_infty). For any real L>=1, split b_r inside and outside the radius-L cube. The inside sum is at most C(L+1), by the three-dimensional shell count applied to G². Outside, G²<=C G/(L+1), so
\[
 b_r\le C\left(L+1+\frac{\lambda_r}{L+1}\right),
 \qquad b_r\le C\sqrt{\lambda_r}\quad(\lambda_r\ge1).
 \tag{GN17}
\]
The last assertion chooses L comparable to sqrt(lambda_r), and uses G(0)=w_r(0)=1. The same infrared estimate and a Gaussian shell sum give lambda_R<=C R² for R>=1. Combining GN15–17 proves the all-real bound
\[
 E_Q^K=0,\qquad
 E_P^K\le C\left(\lambda_R^{-1/2}+\frac{\lambda_R}{R^3}\right).
 \tag{GN18}
\]

SSW section 5 and its complete review already supply V_R>=c R^(13/3) for this exact state and source, via their previously credited all-integer susceptibility bound. Together with WS's upper comparison V_R<=C R³ lambda_R, this gives lambda_R>=c R^(4/3). We adopt this already paid all-real consequence; we do not claim a new proof or new primary reading of the susceptibility theorem. Therefore
\[
 \boxed{\ E_Q^K=0,\qquad E_P^K\le C R^{-2/3}\quad(R\ge1).\ }
 \tag{GN19}
\]
Constants depend only on the prescribed model and the fixed normalization, not on marks, R, record length or a deficit-collapse subsequence. The same upper bound pays every restricted mark-sector error, including D^c. Combining it with GN12 in particular bounds the exact optimum by this rate. All-real R is retained; there is no new SQ choice, H envelope or Binder-collapse hypothesis. This is not a claim that the rate is sharp.

## 5. Passage and the still missing physical interface

The inputs and desired record laws here are the already constructed infinite critical probabilities. At fixed R all displayed source sums converge absolutely: w_R is summable, 0<=g<=1, and c_R,V_R are the original finite spin moments. One first constructs these moments and the fixed-source proper record laws with their established free-volume/finite-source limits, then sums over all physical marks at fixed R. One does not pass a discontinuous complete-component event through an unspecified local weak limit: GN3 and the proper terminal GN2 are the paid infinite-law inputs. Finite source truncation in the sums uses positive domination and restores the same full-R normalizers. Measurability of the attaining kernels follows from measurable E,F and explicit probability measures on the record space; countably many U can be combined. Taking R large is the last step. The finite-record approximants in GN6 are justified separately by proper terminal L1 convergence, including the stated last-answer convention.

SSW's fixed-current-window and actual online prefix-loss statements remain different. GN19 uses an unrestricted sampler conditional on full FK feasibility events and controls whole-record TV of two simulated experiments; SSW compares the original current records and their online common loss. Neither statement identifies these samplers with the original spin-observation channel. In particular GN19 cannot replace the unanswered late completed response budget, and it does not make the proper-Q and original-P records close to each other under their own priors.

For a bounded measurable score |f|<=B on the entire marked record, GN19 gives only the elementary simulated-original expectation bound |E_P f-E_(P_hat)f|<=2BC R^(-2/3), while the simulated proper-Q expectation is exact. The factor two is retained for signed scores; for 0<=f<=1 it is one. Growing or unbounded completion/likelihood weights require their own uniform-integrability or weighted-error estimate. No such estimate is supplied here. There is no proved comparison of R^(-2/3) with delta_R, and no o(delta_R) assertion.

The exact no-kernel obstruction in NFK and NA's positive local discrepancy persist at every fixed R on their legal tuples. GN19 is compatible with them because it is approximate and their original local mass vanishes. FKM's strict distinction after projecting to the original spin pair also persists. Nothing here proves a causal natural FK-to-NS construction, actual selected-spin posterior control, a positive native response, a non-Gaussian amplitude, a pure-power normalization or conformal covariance.
