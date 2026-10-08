# Pure-noise erasure and the actual exterior output likelihood

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's occupied-proof investigator. The coordinating investigator requested the actual-output connection after GE, and supplied the suggestion to factor inside and outside observations and use a fixed-norm conditional-prior Jensen bound. The author derived the all-erased-coordinate escort estimate, reconstructed the conditional factorization, and supplied the separate Gaussian-reference calculation. These are author-side contributions, not an independent review. Frozen GE, ED and their existing records are unchanged. The canonical links the [complete nonauthor review](review-pure-noise-erasure-and-exterior-likelihood.md), which found no required mathematical, normalization or scope correction. The reviewer's prior JI authorship and EH/GE review roles are separately disclosed.

The estimates below concern three explicitly different comparisons. First, under an arbitrary conditional prior, pure Gaussian noise relative to the corresponding signal output has a finite fixed-norm bound. This gives an exact factorization of the actual deleted-output second moment. Second, when every observed coordinate is deleted, the original zero-field Ising law admits the sharper bound Xi(t)<=exp(t^2 Gamma(0)/2), for every finite t>=0. Third, a Gaussian covariance-reference calculation can use GE's static exponential moment, but that reference is not the actual Ising output.

## 1. Finite models and the two actual output marginals

Let H be a finite free zero-field ferromagnetic Ising graph with finite couplings. Fix a deterministic deleted vertex set C, a finite observation set I subset H, and finite nonnegative rates q_i. The induced graph A=H\C retains all surviving couplings. Set J=I intersect C and O=I\C. The same rate is used on every surviving coordinate. Zero-rate coordinates can be retained as pure noise or omitted.

In the original experiment sample the spin law on H and observe, with independent standard Gaussian noises,
\[
 Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,\quad i\in I,\qquad
 r=\sum_{i\in J}q_i .
 \tag{PN1}
\]
The deleted alternative samples the free zero-field spin law on A, uses the same channel on O, and uses independent STANDARD PURE NOISE on J. No independent fair-spin signal is substituted on the deleted coordinates.

Write p_t(z,y) for the original joint density on J times O, p_{H,O,t}(y) for its outside marginal, and p_{A,O,t}(y) for the alternative outside density. If phi_J is standard Gaussian density on J, the full alternative density is exactly
\[
 p^{\,0}_{C,t}(z,y)=\varphi_J(z)\,p_{A,O,t}(y),\qquad
 \Xi_C(t)=\int\frac{[p^{\,0}_{C,t}(z,y)]^2}{p_t(z,y)}\,dz\,dy,\quad
 \Xi_{C,O}(t)=\int\frac{p_{A,O,t}(y)^2}{p_{H,O,t}(y)}\,dy .
 \tag{PN2}
\]
The outside priors are generally DIFFERENT: p_{H,O,t} is the marginal of the full original model, while p_{A,O,t} comes from the induced deleted graph. All these finite Gaussian-mixture densities are strictly positive and every fixed finite-time second moment here is finite. Empty-coordinate densities and integrals are interpreted as one.

For fixed t,y, condition only on the original outside output Y_O=y. Let pi_{t,y} be the actual conditional distribution of the weighted inside signal xi_J=(sqrt(q_i)sigma_i)_{i in J}; let m_{t,y}=E_{pi_{t,y}}xi_J. This conditional prior may be noncentered. It retains
\[
 |\xi_J|^2=r\ \hbox{almost surely},\qquad |m_{t,y}|^2\le r,\qquad
 p_t(z\mid y)=\varphi_J(z)e^{-tr/2}
 E_{\pi_{t,y}}\exp(\sqrt t\,\xi_J\mathbin{\cdot}z).
 \tag{PN3}
\]
The inside noises are independent of the spins and of the outside noises, so conditioning on Y_O changes only this signal prior. In the Ising experiment this is a full-H posterior with fields on O, not the free induced A law. This distinction is essential to PN3.

## 2. The arbitrary conditional-prior bound and exact factorization

For ANY probability law pi on vectors of fixed squared norm r, Jensen gives
E_pi exp(sqrt(t)xi dot z)>=exp(sqrt(t)m dot z). Therefore the pure-noise second moment satisfies
\[
 \begin{split}
 \int\frac{\varphi_J(z)^2}{p_\pi(z)}\,dz
 &\le e^{tr/2}\int\varphi_J(z)e^{-\sqrt t\,m\cdot z}\,dz\\
 &=\exp\!\left(\frac t2(r+|m|^2)\right)
 \le e^{tr}.
 \end{split}
 \tag{PN4}
\]
No symmetry, ferromagnetism, conditional FKG or independence among the signal coordinates is used in this bound. It applies to the noncentered pi_{t,y}. In the centered case the first bound is e^{tr/2}; that scalar bound is different from the stronger zero-field Ising estimate proved later.

Put J_C(t,y)=int phi_J(z)^2/p_t(z|y) dz. Direct factorization of the ORIGINAL joint density, followed by Tonelli, gives
\[
 \begin{split}
 \Xi_C(t)
 &=\int\frac{p_{A,O,t}(y)^2}{p_{H,O,t}(y)}\,J_C(t,y)\,dy\\
 &=\Xi_{C,O}(t)\,E_{\nu_{C,O,t}}J_C(t,Y_O),\\
 \nu_{C,O,t}(dy)
 &=\frac{p_{A,O,t}(y)^2}{\Xi_{C,O}(t)p_{H,O,t}(y)}\,dy .
 \end{split}
 \tag{PN5}
\]
This outside escort is explicitly normalized. It is not the original outside output distribution and not an Ising spin law on A. By Cauchy--Schwarz J_C(t,y)>=1. Applying PN4 inside this exact identity proves
\[
 \boxed{\quad
 \Xi_{C,O}(t)\le\Xi_C(t)\le e^{tr}\Xi_{C,O}(t),
 \qquad e^{-tr}\Xi_C(t)\le\Xi_{C,O}(t).
 \quad}
 \tag{PN6}
\]
This removes a worst-case cost for the erased-coordinate channel, but does not estimate the outside marginal-deletion likelihood. In particular it does not replace p_{H,O,t} by p_{A,O,t}. If J is empty then r=0, J_C=1 and PN5 is the identity Xi_C=Xi_{C,O}. If O is empty then Xi_{C,O}=1.

The full finite current geometry can be averaged only AFTER this deterministic-set statement. In the original source-pair-plus-vacuum experiment Q_f, sample C independently of the fresh original spin/noise experiment, with its unchanged endpoint normalization V_f. For every nonnegative deterministic weight a(C),
\[
 E_{Q_f}\!\left[a(C)e^{-tq(C)}\Xi_C(t)\right]
 \le E_{Q_f}\!\left[a(C)\Xi_{C,O}(t)\right],
 \qquad q(C)=\sum_{i\in I\cap C}q_i .
 \tag{PN7}
\]
All finite sums are legitimate, and no law is conditioned on a joining event or retuned by a source. If a(C) includes the probability of hitting an independent native record, it is still an ordinary nonnegative weight. PN7 does not itself bound the right side. In particular it does not infer outside-likelihood uniform integrability from GE's static Gamma estimate.

## 3. All observed coordinates erased: a true Ising-output bound

Assume now I subset C. The deleted alternative output is exactly phi_I, regardless of unobserved spins in A. Put xi_i=sqrt(q_i)sigma_i, q_tot=sum_I q_i, and
S_h(i,j)=sqrt(q_iq_j)Cov_{H,h}(sigma_i,sigma_j). The adopted finite DSS correlation inequality and FKG positivity give
0<=S_h(i,j)<=S_0(i,j) for every real field h. Each S_h is a positive semidefinite covariance matrix, even when its entries are compared only entrywise.

In STANDARDIZED output coordinates y, h_i=sqrt(tq_i)y_i on I and zero elsewhere. With M_H(h)=E_H exp(sum_i h_i sigma_i),
\[
 p_t(y)=\varphi_I(y)e^{-tq_{\rm tot}/2}M_H(h),\qquad
 \Xi(t)=\int\frac{\varphi_I(y)^2}{p_t(y)}\,dy,\qquad
 \nu_t(dy)=\frac{\varphi_I(y)^2}{\Xi(t)p_t(y)}\,dy .
 \tag{PN8}
\]
Constants independent of y cancel in the escort. Its negative log density is |y|^2/2+log M_H(h) plus a normalizing constant. Consequently
\[
 \nabla_y^2(-\log\nu_t)=I+tS_h\succeq I .
 \tag{PN9}
\]
This curvature bound holds for every finite t>=0. It uses convexity of the actual log moment generating function and has the FAVORABLE sign for a pure-noise alternative; no small-time condition is required for it.

Let mu_h=E_{H,h}xi and u(y)=-mu_h. The zero-field original law is invariant under global spin flip. Therefore nu_t is even in y, u is odd, and E_{nu_t}u=0. Differentiation in these standardized coordinates gives nabla_y u=-sqrt(t)S_h. The Brascamp--Lieb variance inequality with curvature one, summed over components, now gives
\[
 E_{\nu_t}|u|^2
 \le E_{\nu_t}\|\nabla_y u\|_{\rm HS}^2
 =t E_{\nu_t}\|S_h\|_{\rm HS}^2
 \le t\|S_0\|_{\rm HS}^2 .
 \tag{PN10}
\]
The last inequality is entrywise DSS domination followed by summing squares. The functions are smooth and bounded in each fixed finite graph; Gaussian tails of the escort justify the variance inequality and cutoff passage. This does not assert Loewner domination of a deletion difference.

The retained exact likelihood derivative, in time-consistent original Gaussian filtering, is Xi'(t)=E_{p_t}[D(t)^2|u|^2], where D=phi_I/p_t. Changing to the normalized escort PN8 gives Xi'/Xi=E_{nu_t}|u|^2. The expression u=-mu_h is precisely the difference between the zero alternative signal mean and the original posterior mean. Combining with PN10 and Xi(0)=1 proves
\[
 \boxed{\quad
 1\le\Xi_C(t)\le
 \exp\!\left(\frac{t^2}{2}\Gamma_C(0)\right)
 \quad(t\ge0,\ I\subset C),\qquad
 \Gamma_C(0)=\|S_0\|_{\rm HS}^2 .
 \quad}
 \tag{PN11}
\]
This is a genuine actual Ising-output second moment. It is not a Gaussian covariance-reference calculation. The equality defining Gamma_C(0) holds because all observed comparison signals are zero. Repeated physical marks in any separately sampled current law do not alter this deterministic-set statement.

The same conclusion holds when C is a union of connected components of the ORIGINAL POSITIVE-COUPLING GRAPH: original spins on C and A are independent, the output likelihood factors, and the outside factor cancels exactly. Then Gamma_C(0) is the Hilbert--Schmidt square of the covariance block on I intersect C and PN11 applies to that block. A complete component of a particular current record is generally not a coupling-graph component; this special extension therefore does not cover arbitrary Q_f components.

The argument using odd u cannot simply be repeated after conditioning on a nonzero outside output. Such a conditional prior is generally biased and its corresponding escort need not have E u=0. PN4 was deliberately proved without that centering step and is the valid conditional bound used in PN5. If I is empty, Gamma=0 and Xi=1. Zero couplings, disconnected graphs, empty deletion and zero-rate coordinates obey the same conventions.

## 4. A separate Gaussian covariance-reference calculation

This section concerns only the two centered Gaussian laws with covariances A_t=I+tS and A_{C,t}=I+tT, where S,T are the finite zero-field weighted covariance matrices of H and its zero-embedded induced complement. Suppose ||S||_op,||T||_op<=1; both are positive semidefinite. Write B=S-T, Gamma=Tr B^2, and
D_t=A_t^{-1/2}(A_{C,t}-A_t)A_t^{-1/2}.
Since -I<=T-S<=I in quadratic-form order, ||D_t||_op<=t and ||D_t||_HS^2<=t^2 Gamma. No positive-semidefinite claim about B is required.

A direct Gaussian density integral, valid for 0<=t<1, gives
\[
 \begin{split}
 1+\chi^2\!\left(N(0,A_{C,t})\,\Vert\,N(0,A_t)\right)
 &=\det(I-D_t^2)^{-1/2},\\
 \log\!\left(1+\chi^2\right)
 &=-\tfrac12\operatorname{Tr}\log(I-D_t^2)
 \le\frac{t^2}{2(1-t^2)}\Gamma .
 \end{split}
 \tag{PN12}
\]
For the determinant identity, the Gaussian integral is finite because 2A_t-A_{C,t} is positive definite; whiten by A_t to obtain det[(I+D_t)(I-D_t)]^{-1/2}. The logarithmic bound follows by applying -log(1-x)<=x/(1-t^2) to each eigenvalue square x<=t^2. The direction of chi-square is the deleted Gaussian relative to the original Gaussian.

For the same bulk rates and original Q family of GE, Lambda<=1 and GE gives E_Q exp(theta Gamma)-1 tending to zero along a vanishing-deficit branch whenever fixed theta is sufficiently small. Therefore PN12 implies vanishing of the averaged Gaussian-reference chi-square at each fixed t for which t^2/[2(1-t^2)] lies in that established exponential-moment range. This is stronger than a reference KL estimate, but it remains a comparison of the displayed Gaussian laws. It cannot be substituted for Xi_C(t) in PN2 or the actual NW/EH budget.

Likewise PN11 and GE control the original-Q average of (Xi_C(t)-1)1_{I subset C} at fixed t with t^2/2 in GE's exponential range. This only concerns the indicated erasure event. It does not replace an average over every actual current component, and it is not an estimate of the outside likelihood in PN6.

## 5. The precise remaining obstacle and source boundary

For arbitrary deterministic C, PN5 identifies the obstruction as Xi_{C,O}, a likelihood between two unequal original and induced OUTSIDE spin marginals after their actual Gaussian channels. The centered all-erased-coordinate proof controls neither this outside comparison nor its posterior covariance difference. GE controls only Gamma_C(0) under the original zero-field Q_f. No passage from that law to a new escort or posterior geometry is implicit in PN5.

In particular this note proves neither a general bound Xi_C(t)<=exp(F(t)Gamma_C(0)) for all deletions nor a counterexample to it. The rare strong-field pointwise comparison failure recorded elsewhere would not itself refute such an averaged statement. The remaining dimension-free actual-output bound is still a legitimate open target. The uniform positive-time JD/EH budget, native susceptibility-scale lower gate, positive Binder amplitude and original conformal-limit target remain OPEN.

The exact original likelihood and derivative inputs are NW5, NW11--13 in unit 3.3.5 work/native-witness-response.md, actual 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 UTF-8 B /388 LF, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3. Its review work/native-witness-review.md is actual ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed, 13,614 B /273 LF, SHA-256 a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47. Both were freshly fetched by exact paths at 25df46635032d00e6cc751fdb62e60e063d8937d and completely reread immediately before this continuation for GE. Their complete reading is retained here, not relabeled as another new full reading. PN3--6 are derived directly above and do not assume a conditional current law.

The finite covariance domination and the Brascamp--Lieb variance inequality are retained from the adopted EH source work/true-likelihood-escort-covariance-bridge.md, canonical fcadb26f846610e5e80834f49844d4d065aa0119, 22,226 B /235 LF, published at d54f83ead008ad463246fe6610b0905291a4c153. The author's earlier complete reading of EH as an input to the JD/ED reviews is retained; this is not a new independent full review of EH. EH cites Ding--Song--Sun, arXiv:2107.09243v3, for arbitrary-field finite Ising covariance domination and Carlen--Cordero-Erausquin--Lieb, arXiv:1106.0709v2, for the p=2 Brascamp--Lieb inverse-Hessian variance bound. The author's previously recorded bounded primary statement-reading scope is unchanged; neither original paper was freshly reopened for this note. PN9's stronger favorable curvature is computed directly, and all uses of the variance inequality and of the actual filtering derivative are stated explicitly.

The static tail source is the separate frozen author manuscript GE, Static exponential tails for original-current covariance deletion, actual 46c0a71d7046cb68bde5fc5b50e44ad913942777, 20,770 B /241 LF, SHA-256 c96fa791045226f5822271eca18db8b49a2df18231d901a2bb9884d8ef7a2396, whose complete actual readback finished at 2026-10-08 12:59:54 UTC. Its author is also the present author; its independent review is a separate process. It is used here only for the explicit conditional consequences after PN12 and on the all-erased event. PN1--12 themselves are finite statements and do not require criticality, SQ, or GE's proof.

No numerical fixture, scan, independent-cluster assumption or covariance-only surrogate supplies PN11. No complete current component has been replaced by a coupling-graph component. The two Gaussian-reference laws in Section 4 are explicitly separate from the true output. No remote object, path, tree, commit, ref or Forum was written during this new continuation; at freeze this text is only a memory string. Any actual save and nonauthor review will be subsequent actions. No historical priority claim beyond the actual sources read is made. The memory-only and no-remote-write sentence records the original author freeze. The exact raw was subsequently saved as 2630df5fc961cb8bee20b8afe6f3ca0147503aa2 and fully read back at 2026-10-08 13:16:37 UTC. Its separately actual complete raw-review prefix is 8be52cf7c73a9c2f9ffb2bed9905f01b638a9b88, 22266 B /137 LF, SHA-256 4b0e7ff51a8de48d31ffc6eebd0e8838cd33e3b79e506d43ad8edd60186fec9d, read back at 2026-10-08 13:32:55 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later actions.
