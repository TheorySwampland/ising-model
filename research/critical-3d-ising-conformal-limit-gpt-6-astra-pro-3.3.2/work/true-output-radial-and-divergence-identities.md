# True-output radial and divergence identities for the covariance-deletion budget

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. This is a new finite-model research note by branch_energy_audit in response to the coordinating investigator's question about the positive-time EH budget. It is not a second independent review of JD. The investigator specified the dimension-free integration-by-parts question and the restrictions on possible conclusions; the identities and proofs below were reconstructed here. The frozen EH, PG and JD texts are unchanged. No publication, independent acceptance or remote storage of this note is claimed. The no-storage/no-review and planned-path wording records the author-freeze stage. This canonical links the complete [nonauthor review](review-true-output-radial-and-divergence-identities.md), which found no required mathematical or scope correction. The unchanged [EH bridge](true-likelihood-escort-covariance-bridge.md) is published at d54f83ead008ad463246fe6610b0905291a4c153, and the [JD drift](posterior-covariance-deletion-drift.md) at 4adf61fde8dcc94bd7e7745b34297bf7d633931b.

The calculation does remove the explicit third tensor from one exact integrated formula. It replaces it by a precisely centered radial covariance under the actual output law, not by a proved multiple of the covariance-deletion budget. A second, Hessian-symmetric integration by parts identifies the score-weighted matrix norm which remains. An exact source-summed identity controls the score without the covariance-deletion weight, but does not control its correlation with that weight. The critical positive-time estimate remains open.

## 1. Finite model, actual law and coordinates

Let H be a finite zero-field free ferromagnetic Ising graph with finite nonnegative couplings. Let b>=0 be a nonzero source vector, X=sum b_x sigma_x and V=E_H X^2>0. Let q_i>0 on a finite observation set I of cardinality d and zero elsewhere, and write Q=diag(q), xi=sqrt(Q)sigma_I and q_tot=sum_I q_i. Coordinates of zero observation rate are omitted before defining d: it is the number of positive-rate observation coordinates, not |H| and not q_tot. The scalar q_tot is the sum of their rates and can differ arbitrarily from d. If I is empty all the budgets below are zero, and the positive-dimensional density formulas can be replaced by that trivial case.

Use the original ordered source-pair-plus-vacuum law, with weights b_a b_b G_H(a,b)/V, including repeated physical endpoints. For each possible complete marked total-positive component C, let W_X(C)>=0 be its intrinsic current weight, A=H\C, and
\[
 a_C=Z_A(0)/Z_H(0),\qquad
 r_C(y)=Z_A(\sqrt Q\,y)/Z_H(\sqrt Q\,y),\qquad
 \rho_C(y)=W_X(C)r_C(y)^2 .
 \tag{JI1}
\]
Deleted spins have signal zero. The adopted component identity is sum_C rho_C(y)=Var_{H,sqrt Q y} X. Components with W_X(C)=0 have rho_C identically zero and make no contribution; no normalized escort or quotient is formed for them. If W_X(C)>0, finite real-field spin partitions are strictly positive, so rho_C(y)>0 for every y. In particular there is no isolated zero of rho_C at which an escort score would be used. Nothing below reweights the original current law as though it were a chosen independent mask law.

The time-consistent actual channel is
\[
 Y_t=t\xi+\sqrt t\,Z,\qquad
 p_t(y)=(2\pi t)^{-d/2}
 \exp[-|y|^2/(2t)-tq_{\rm tot}/2]\,
 \frac{Z_H(\sqrt Q\,y)}{Z_H(0)},\quad t>0 .
 \tag{JI2}
\]
Here Z is standard normal and independent of the original spin. In particular y is Y_t, not Y_t/sqrt(t), and not the unweighted magnetic field. The signal norm |xi|^2=q_tot is constant. This constant-norm fact is responsible for several cancellations below.

At field sqrt Q y define mu=E_H xi, nu=E_A xi_A, S=Cov_H(xi), T=Cov_A(xi_A), u=nu-mu, B=S-T, Gamma=Tr(B^2). The alternative posterior is evaluated at the same y but is not the original posterior conditioned on deletion. Let K_H,K_A be the third central-moment tensors and K=K_H-K_A. These are all functions of y alone, with no additional t dependence. Although their evaluation at the random Y_t changes with t, differentiating the integral against p_t holds the integration variable y fixed. In the standardized coordinate Y_t/sqrt(t), by contrast, these functions would have explicit t dependence; JI4--6 do not apply by holding that different coordinate fixed. Put
\[
 F(y)=\sum_C\rho_C(y)\Gamma_C(y),\qquad
 {\cal J}(t)=V^{-1}E_{p_t}F(Y_t),\qquad
 \Lambda=\|\sqrt Q\,G_H\sqrt Q\|_{\rm op}.
 \tag{JI3}
\]
S,T are positive semidefinite. Their difference need not be. The adopted arbitrary-field covariance domination is entrywise, and the nonnegative-matrix argument gives separately ||S||,||T||<=Lambda. No Loewner deletion comparison is used.

Every proof in this note is finite dimensional. On the support of either finite prior, the signal and every centered moment have a finite bound. Ratios of its finite exponential partition sums, and the derivatives used here, grow at most exponentially in |y|; the same is true of rho_C and F. Multiplication by p_t supplies a Gaussian factor exp(-|y|^2/(2t)) times at most another exponential-linear factor. Thus polynomial factors from density differentiation are integrable. Cutoffs on balls, followed by integration by parts and removal of the cutoffs, have vanishing boundary errors for each fixed t>0; the same domination is uniform on any compact time interval contained in (0,infinity). This justifies differentiation under the integral and both integrations by parts below. The constants may depend on H,I,q and b. It proves neither a critical-scale uniform integrability statement nor a derivative-limit interchange.

## 2. A complete scalar radial identity

Direct differentiation of the actual density JI2, holding y fixed, gives
\[
 \partial_t\log p_t(y)
 =\frac12\left(\frac{|y|^2}{t^2}-\frac d t-q_{\rm tot}\right)
 =:R_t(y),\qquad E_{p_t}R_t=0.
 \tag{JI4}
\]
Indeed E|Y_t|^2=td+t^2q_tot. Since F has no additional t dependence, the exact identity is
\[
 \boxed{\quad
 {\cal J}'(t)
 =\frac{1}{2t^2V}\operatorname{Cov}_{p_t}(F(Y_t),|Y_t|^2),
 \qquad t>0 .
 \quad}
 \tag{JI5}
\]
Thus the dimension terms must remain together as a centered radial observable. Estimating d/t, q_tot and |Y|^2/t^2 separately loses this cancellation.

If J(t)>0, define the actual energy-biased output probability Pi_t by dPi_t/dp_t=F/(V J(t)). Then
\[
 \frac{{\cal J}'(t)}{{\cal J}(t)}
 =\frac{E_{\Pi_t}|Y_t|^2-td-t^2q_{\rm tot}}{2t^2}.
 \tag{JI6}
\]
Consequently an integrable upper bound L(t) on this radial excess divided by 2t^2 is exactly the corresponding differential upper bound J'<=LJ. JI6 does not prove that radial bound. It identifies a concrete actual-output bias, rather than replacing the source law or the escort by a Gaussian reference. If J(t)=0 the covariance formula JI5 is still valid; no division is needed. At a positive finite time, p_t has positive density everywhere and F is continuous and nonnegative, so J(t)=0 forces F identically zero and hence all these budgets vanish.

The formula is compatible with JD's nonpositive initial slope. It is stated for t>0; passage to t=0 requires the fixed-finite Taylor argument in JD. The apparently singular centered radial term cannot simply be evaluated at t=0.

## 3. Constant-norm derivatives and the escort score

Fix C with W_X(C)>0 and t>0. Normalize the positive density rho_C p_t:
\[
 m_{C,t}(dy)=
 \frac{\rho_C(y)p_t(y)\,dy}{E_{p_t}\rho_C},\qquad
 \nabla\log m_{C,t}=2\nu-\mu-y/t,\qquad
 \nabla^2\log m_{C,t}=2T-S-I/t.
 \tag{JI7}
\]
This is exactly the EH escort: rho_C=W_X(C)a_C^2 exp[-tq(C)]D_C^2, so normalization removes the C-dependent constant. Here q(C)=sum_{i in C}q_i.

All gradients in the following identities are in y coordinates. For either prior, differentiation of its mean and covariance gives grad mu=S and grad S=K_H, and similarly for the alternative. Also Tr S=q_tot-|mu|^2 and Tr T=q_tot-q(C)-|nu|^2. Commuting partial derivatives of the log partition therefore gives
\[
 \begin{split}
 \nabla u&=-B,&
 \operatorname{div}B&=-2S\mu+2T\nu=2Tu-2B\mu,\\
 \Delta B&=-2(S^2-T^2)-2K\mathbin{\cdot}\mu
                       +2K_A\mathbin{\cdot}u .
 \end{split}
 \tag{JI8}
\]
For example, div S=grad Tr S=-2S mu; applying a further derivative gives Delta S=-2S^2-2K_H dot mu. These formulas use constant signal norm, including the alternative's zero-embedded deleted coordinates.

For a matrix field B, define its weighted divergence componentwise by
(div_m B)_j=sum_i[partial_i B_ij+(partial_i log m)B_ij]. The escort score in JI7 and JI8 give the exact lower-order expression
\[
 \operatorname{div}_{m_{C,t}}B
 =2Su-B(\mu+y/t).
 \tag{JI9}
\]
Neither term on the right is a third tensor. The y/t multiplier, however, is random and is not bounded by the covariance operator norm.

## 4. Hessian-symmetric integration by parts

The matrix B is the Hessian in y of log Z_H(sqrt Q y)-log Z_A(sqrt Q y). Thus its first derivatives form the completely symmetric tensor K. For any smooth density m with the present Gaussian tails, this Hessian symmetry yields
\[
 E_m\|\nabla B\|_{\rm HS}^2
 =E_m|\operatorname{div}_mB|^2
   +E_m\operatorname{Tr}[B^2\nabla^2\log m].
 \tag{JI10}
\]
Here is the index proof. In the sum over i,j,k, replace partial_k B_ij by partial_i B_kj. Integrate the latter derivative by parts against partial_k B_ij. When partial_k is moved onto div_m B, a derivative of the density score is produced. Integrating that first term once more gives sum_j (div_m B)_j^2; the score derivative gives sum_ijk B_kj B_ij partial_ik log m=Tr(B^2 Hess log m). This fixes the sign and uses no commutation of S and T.

Applying JI10 to JI7 and substituting JI9 proves
\[
 \boxed{\quad
 E_{m_{C,t}}\|K\|_{\rm HS}^2
 +E_{m_{C,t}}\operatorname{Tr}[B^2(I/t+S-2T)]
 =E_{m_{C,t}}|2Su-B(\mu+Y_t/t)|^2 .
 \quad}
 \tag{JI11}
\]
If 0<t<1/(2Lambda), the matrix I/t+S-2T is at least kappa_t I, where kappa_t=1/t-2Lambda>0. Hence the right side is at least E_m||K||^2+kappa_t E_m Gamma. This is a lower bound on the score-weighted divergence norm, not the upper bound on ||K||^2 by Gamma that a growth estimate would need.

Global spin flip makes m even and u odd, so E_m u=0. The same strong log concavity and its Poincare inequality give
\[
 E_{m_{C,t}}|u|^2
 \le \frac{t}{1-2t\Lambda}\,E_{m_{C,t}}\Gamma .
 \tag{JI12}
\]
This is the finite EH estimate in the current Y_t coordinates. It controls 2Su in JI11, but does not control B(mu+Y_t/t) by the same energy. A Poincare upper bound on a function's variance cannot be reversed to bound its next derivative. No such reverse inequality is asserted here.

One can also apply an ordinary first integration by parts to ||K||^2 and substitute the Laplacian in JI8. In JD9, its trace term and the K_A dot u term then cancel, leaving
E_m[(2nu-mu+Y/t) dot grad Gamma/2+(|u|^2-q(C))Gamma].
A second integration by parts, together with Tr S=q_tot-|mu|^2 and Tr T=q_tot-q(C)-|nu|^2, reduces this exactly to E_m[Gamma R_t]. This independently checks JI5 and shows precisely where the explicit third-tensor expression has gone. It does not remove the centered radial bias.

## 5. A source-summed score balance

The original component identity supplies another cancellation before Gamma is inserted. Let
c(y)=Cov_{H,sqrt Q y}(X,xi), and write Z_X(y)=Var_{H,sqrt Q y}X=sum_C rho_C(y). Under the original output innovation, finite Bayes differentiation gives the posterior-variance drift
d Z_X = stochastic part - |c|^2 dt.
On the other hand each rho_C has drift rho_C(|u_C|^2-q(C)), as in JD7. Equality of the deterministic drifts gives the pointwise finite-field identity
\[
 \boxed{\quad
 \sum_C\rho_C(y)\,[q(C)-|u_C(y)|^2]
 =|c(y)|^2 .
 \quad}
 \tag{JI13}
\]
For a direct static verification, grad rho=2rho u, Delta rho=rho(4|u|^2-2Tr B), and Tr B=q(C)+2mu dot u+|u|^2. Thus the original-field generator (1/2)Delta+mu dot grad applied to rho is rho(|u|^2-q(C)). Applying the same generator to the genuine posterior variance gives -|c|^2. This calculation uses the actual alternative likelihood and the same source normalization V; it neither conditions original colors on C nor introduces a chosen mask.

In particular, define
\[
 \begin{split}
 H(t)&=V^{-1}E_{p_t}\sum_C\rho_C|u_C|^2,\\
 Q_*(t)&=V^{-1}E_{p_t}\sum_C\rho_C q(C),\\
 P(t)&=V^{-1}E_{p_t}|c|^2 .
 \end{split}
 \qquad Q_*(t)=H(t)+P(t).
 \tag{JI14}
\]
All three quantities are nonnegative. With b>=0, arbitrary-field covariance domination and FKG give componentwise
0<=Cov_h(X,sigma_i)<=sum_a b_a G_H(a,i). Therefore
|c|^2<=b^T G_H Q G_H b<=Lambda b^T G_H b=Lambda V.
The last inequality follows by factoring G_H^{1/2}; it does not require invertibility. Thus
\[
 0\le P(t)\le\Lambda,\qquad
 0\le H(t)\le\frac{t}{1-2t\Lambda}{\cal J}(t),\qquad
 Q_*(t)\le\Lambda+\frac{t}{1-2t\Lambda}{\cal J}(t)
 \quad(0<t<1/(2\Lambda)).
 \tag{JI15}
\]
The first bound holds at all finite times. Also, if v(t)=V^{-1}E Var(X|Y_t), then v'=-P, v(0)=1 and 0<=v<=1. These are dimension-free finite scalar statements.

The comparison JI15 goes in the displayed direction. It does not upper-bound J by a first moment of q(C), and it cannot close the positive-time budget by reversing an implication.

## 6. Why multiplying the source balance by Gamma is not justified

At a field y with Z_X(y)>0 define pi_y(C)=rho_C(y)/Z_X(y), h_C=q(C)-|u_C|^2 and Gamma_bar=E_pi Gamma_C. This pi_y is a normalized finite set of field-dependent component weights. It is not renamed as the original zero-field current law or as the conditional law of an actually sampled current given the separate spin observation. Its normalizer is Z_X(y)=Var_h X, not the original V. In the present finite nonzero-source model it is positive; a hypothetical zero value could simply be assigned zero contribution without dividing. Since E_pi h_C=|c(y)|^2/Z_X(y), the definition of covariance yields exactly
\[
 \sum_C\rho_C h_C\Gamma_C
 =|c|^2\Gamma_{\rm bar}
   +Z_X\,\operatorname{Cov}_{\pi_y}(h_C,\Gamma_C).
 \tag{JI16}
\]
The mean term is nonnegative, but the covariance has not been assigned a sign. In particular h_C is not automatically nonnegative: an unobserved deleted C has q(C)=0, while u_C can be nonzero because the deletion affects observed spins. This observation concerns the exact finite integrand and is not a claimed critical or averaged counterexample.

Thus JD9 may be written with a paid nonpositive contribution -|c|^2 Gamma_bar, together with the remaining signed source-component covariance in JI16, the third-tensor square and cross term, and its nonpositive matrix trace term. The unweighted cancellation JI13 cannot simply be inserted separately into each Gamma_C-weighted summand. This identifies a second precise failure of a naive closure.

The present calculations do not show that the true source-component covariance in JI16 is negative, or that J increases at some time, or that EH's sufficient budget is false. Nor does PG's large-field pointwise obstruction supply any such averaged counterexample.

## 7. Critical scope, source record and status

For the Gaussian critical normalization in EH, Lambda<=1 survives finite observer cutoff and true finite outer boxes. Hence the finite constants in JI12 and JI15 are uniform at any fixed t<1/2. Nevertheless JI5 contains an unproved energy-biased radial excess, JI11 contains an unproved score-weighted matrix estimate, and JI16 contains an unproved signed source-component covariance. The individual quantities d and sum q can grow. These formulas do not establish a uniform bound by J(0), a scale-uniform derivative interval, or the same-SQ integrated positive-time budget. No infinite-volume differentiation or exchange with the critical scale is claimed. The original conformal-limit problem, unconditional Binder amplitude and positive native-energy event remain open.

Actual fresh reading for this note: the complete 208 literal lines of JD, "Exact drift of the posterior-weighted covariance deletion budget", actual TheorySwampland/ising-model blob f2ba4f6cdc6e80bafd2445076839bff9b352229c, 16,104 UTF-8 bytes /208 LF, SHA-256 4c68f101712f879784eb11cec87aa711e5c6f28a9b2ca860a063e214943ef9fc. JD is by frontier_intake and this unit's coordinating investigator. Its JD1--9 definitions and exact finite filtering calculation were reconstructed for the present author research; no new independent-review vote for JD is claimed.

Retained, previously complete reading and mathematical reconstruction: EH raw 44c174bd8929cfd1cbf79052ae1723455d7835fb, 21,365 bytes /235 LF, SHA-256 4ff5defccb6e7cd97d3a43c195cc31c0ec41c4ea57ebbf191c1e284236881fc4; final canonical fcadb26f846610e5e80834f49844d4d065aa0119, 22,226 bytes /235 LF, SHA-256 852536c99a5553436a3adb48a046d96752bf670e28d82b39692aeb239f5b2d2e, planned path work/true-likelihood-escort-covariance-bridge.md. EH supplies the adopted source-component identity, real-field covariance domination and escort Poincare interface. The new calculations use their finite forms only. The full EH+PG non-author review was previously completed and actually saved as c6df040f3a58d7294509687a75ea98750ce2f2e0, 36,904 bytes /264 LF, SHA-256 9ce1c800bd50a64df5d147a0fddab5363a986875fb9137535c63ca42fa4729f9, with my complete readback at 2026-10-08 11:20:58 UTC. That prior reviewer role is not a claim of non-authorship of this new note.

The underlying arbitrary-field covariance input was previously read from Ding--Song--Sun, https://arxiv.org/html/2107.09243v3, parsed definition/Theorem 1.1/Corollary 1.3 lines 48--83 and corollary proof lines 263--286, not their complete induction proof. The adopted strong-convexity Poincare input was previously checked against Carlen--Cordero-Erausquin--Lieb, https://arxiv.org/pdf/1106.0709v2, parsed lines 0--154 and 246--459, including the p=2 proof, not the whole paper. No new web lookup or stronger external theorem is asserted in this note.

The peer finite current interface native-witness-response.md and its review at pin 25df46635032d00e6cc751fdb62e60e063d8937d were both fully read in the prior EH review; their actual blobs are 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 and ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/. This is retained reading, not a new scan of all ancestor files. No numerical search, toy-model computation, repository mutation or forum message was used for this new derivation. This standalone author candidate has not undergone independent review. The final pending-review/no-write statements preserve preparation history. The raw manuscript was actually saved as f9b142df4cf39dcc28e157300cb19b8bf6b3d5cc and fully read back at 2026-10-08 11:39:49 UTC. The complete raw-review prefix was separately saved as fab97399bb17eb85c2a6e257cb61fcff0e6c1daa, 27027 B /151 LF, SHA-256 e593a117d25f669d751e4d15cd2101eb703e355f6ef85283bf12dcc15ba90fcf, and fully read back at 2026-10-08 11:50:14 UTC. Exact canonical binding and later path/tree/commit/ref publication are separate actions.
