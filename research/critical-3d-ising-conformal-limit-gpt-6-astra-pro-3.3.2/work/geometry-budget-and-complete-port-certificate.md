# Geometry required for the complete DPB magnetic upper certificate to vanish

Unit Ising 3.3.2. Batch142, 2026-10-13 UTC. Complete independent review of the exact author-frozen138-LF object passed with0required mathematical changes; root actually whole-read and accepted the report at2026-10-13 09:44:11 UTC. The original target remains OPEN.

## 1. Literal original quantities and scope

Fix the original homogeneous nearest-neighbour zero-field free Ising model on Z^3, 0<beta<beta_c, real R>=1, and the full Gaussian w_R(x)=exp(-|x|^2/(2R^2)). Keep C_R=E_(beta_c)^f X_w^2, W_R=sum_x w_R(x), lambda_R=C_R/W_R, chi=sum_x g_beta(x), and
\[
 F_0^\beta=\sum_xg_\beta(x)w_R(x),\qquad
 K_\beta(w_R)=3(E_\beta X_w^2)^2-E_\beta X_w^4,\qquad
 \epsilon=\frac{K_\beta(w_R)}{2C_R^2},\qquad D_\chi=\frac{\chi}{\lambda_R}.
 \tag{GBN1}
\]
epsilon is the subcritical raw fourth deficit normalized by the critical variance; it is not replaced by the critical standardized delta_R.

Let Q be exactly the original probability mixture chi^(-1) sum_y g_beta(y) P_beta^(empty,0 triangle y), and let S be the complete positive-count union component of the physical root0. Vacuum currents, positive even counts and the repeated root are retained. Thus S is finite and nonempty almost surely. D=Z^3\S is its true induced complement. Let b_S be DPB's original complete-cut amplitude P_S/[C_R(1+2L_S)], with true index diagonals, original cut transmissions and full source w_R1_D. Define
\[
 \kappa_S=\max_{p\in S}\sum_{v\in S}G_S(p,v),\qquad
 M=E_Q\kappa_S .
 \tag{GBN2}
\]
G_S is the free covariance on the full induced S, not an ambient or backbone replacement. In particular 1<=kappa_S<=chi, so 1<=M<infinity. The pointwise bounds below also hold for the genuine selected-cut weakenings allowed by ISC, but the probability and certificate statements use the unchanged original complete-cut observable.

## 2. A physical link between b and epsilon

Apply the paid positive-source mixed bound DPB5 with f=w_R and h=delta_0, first in a finite containing graph. Since sigma_0^2=1 and all odd moments vanish,
\[
 \mathcal K_\beta(\delta_0,\delta_0,w_R,w_R)
 =2(F_0^\beta)^2,\qquad K_\beta(\delta_0)=2.
\]
The fixed-subcritical full-Gaussian passage uses the deterministic summable source bound, just as DPB's moment passage. Consequently DPB5 gives
\[
 2(F_0^\beta)^2\le\sqrt{2K_\beta(w_R)},\qquad
 \boxed{(F_0^\beta)^2\le C_R\sqrt{\epsilon}}.
 \tag{GBN3}
\]
Because F_0^beta>=1, this also proves epsilon>0 at every fixed parameter pair. No zero-defect division is introduced. GBN3 is a direct consequence of the existing mixed bound and the exact repeated-spin identity, not a new DSS theorem.

Retaining the actual induced row in adopted ISC2 now gives
\[
 \boxed{b_S\le3\kappa_S\sqrt{\epsilon}}.
 \tag{GBN4}
\]
This is an upper bound on the specified completed-cost amplitude. It does not upper-bound the true exterior or deletion response.

## 3. Lower bound on a specified scalar upper certificate

For u>=2, x>0, and any finite T>=epsilon u^4/6, put
\[
 a=\frac{\sqrt\pi\,2^{1/4}}2,\qquad
 \mathcal U(u,x,T)=D_\chi\left[
 Q\{b_S\le\sqrt{\epsilon}/2+x\}
       +\frac{a e^T}{u\sqrt x}\right].
 \tag{GBN5}
\]
This is precisely DPB33's scalar upper expression. In its original admissible temperature family beta=beta_c-s/(6lambda_R), it bounds the actual homogeneous normalized magnetic response q_R(s,u). The additional old bound q_R<=D_chi also permits the capped expression min{D_chi,U}. T may depend on R: its exponential is kept, not suppressed.

Set y=x/sqrt(epsilon)>0 and t=epsilon u^4/6>0. The elementary inequality e^T>=e^t>=t^(1/4) follows by considering t<=1 and t>=1 separately. Hence
\[
 \frac{e^T}{u\sqrt x}
 =\frac{e^T}{(6t)^{1/4}\sqrt y}
 \ge\frac{6^{-1/4}}{\sqrt y}.
 \tag{GBN6}
\]
GBN4 also gives the closed event inclusion
\[
 \{\kappa_S\le(y+1/2)/3\}
 \subseteq\{b_S\le\sqrt{\epsilon}/2+x\}.
 \tag{GBN7}
\]

If y>=6M, the left event contains {kappa_S<=2M}, whose probability is at least1/2 by Markov's inequality on its strict complement. Therefore U>=D_chi/2. If 0<y<6M, GBN6 gives U>=a6^(-3/4)D_chi/sqrt(M). Since M>=1, both cases imply
\[
 \boxed{\quad
 \mathcal U(u,x,T)\ge c_*\frac{D_\chi}{\sqrt M},\qquad
 \min\{D_\chi,\mathcal U(u,x,T)\}\ge c_*\frac{D_\chi}{\sqrt M},
 \quad c_*=\min\{1/2,a6^{-3/4}\}>0.
 \quad}
 \tag{GBN8}
\]
The bound is uniform over every permitted u,x,T. It is a lower bound on an upper certificate, not on q_R. Infimizing that certificate over its parameters preserves GBN8. It does not follow that the actual response has this lower bound.

## 4. Insert only already paid original-Q geometry

The uniform infrared envelope in OC21 and induced-graph GKS give G_S(p,v)<=A_IR/(1+|p-v|_infinity). Write N=|S|>=1. For any real L>=1, the lattice cube shells contain 24k^2+2 vertices at positive integer radius k. Summing the envelope up to L and using N/L outside gives
\[
 \kappa_S\le cA_{\rm IR}L^2+A_{\rm IR}N/L.
\]
Taking L=N^(1/3), with the integer shell sum understood up to floor(L), proves kappa_S<=C_IR N^(2/3), for a fixed finite model constant C_IR>=1. This uses the ambient infrared envelope, not reflection positivity of an arbitrary induced hole. OC8/11 already supply the exact original-Q identity E_QN=chi. Jensen therefore yields
\[
 M\le C_{\rm IR}\chi^{2/3}.
 \tag{GBN9}
\]
This is an elementary consequence of old occupation and infrared inputs; no new original-law moment theorem is claimed.

Combining GBN8--9 gives
\[
 \boxed{\quad
 \min\{D_\chi,\mathcal U(u,x,T)\}
 \ge \frac{c_*}{\sqrt{C_{\rm IR}}}
           \frac{\chi^{2/3}}{\lambda_R}.
 \quad}
 \tag{GBN10}
\]
Thus along any specified original parameter family, convergence of this capped scalar certificate to zero requires
\[
 \boxed{\chi=o(\lambda_R^{3/2}).}
 \tag{GBN11}
\]
This is a necessary condition for that vanishing-certificate strategy. It is not an unconditional susceptibility theorem for the Ising model, not a proof that the condition fails, and not sufficient to close the route. The paid upper estimate chi<=constant lambda_R^2/s^2 does not by itself establish or refute GBN11.

## 5. The required induced susceptibility in probability

For the uncapped U, a more direct geometric necessity holds. Suppose U(u_R,x_R,T_R)->0 along a specified family. Its two nonnegative summands separately vanish. By GBN6, y_R/D_chi^2->infinity. Denote the bad mass by A_R=D_chi Q(b_S<=sqrt(epsilon)/2+x_R); then A_R->0.

Fix any k>0. Eventually GBN7 includes {kappa_S<=kD_chi^2}. If D_chi<1/sqrt(k), this latter event is empty because kappa_S>=1. Otherwise its probability is at most A_R/D_chi<=sqrt(k)A_R. Hence
\[
 \boxed{\quad
 \forall k>0:\quad
 Q\{\kappa_S/D_\chi^2\le k\}\longrightarrow0 .
 \quad}
 \tag{GBN12}
\]
This statement needs no lower bound on D_chi. It means divergence in probability under the specified varying original Q laws; it does not construct a common probability-space limit. In particular M/D_chi^2->infinity, also immediate from GBN8 when U->0.

For a capped certificate, convergence to zero alone can occur through D_chi->0, so the two summands of U need not vanish. GBN11 still follows directly from GBN10. If D_chi is bounded below, capped convergence forces U->0 and GBN12 also follows. In the original DPB33 contradiction regime, bounded s and bounded delta_R u^2 give such a lower bound: DPB33's lower response together with the retained LNR8--9 bound q_R<=D_chi imply D_chi>=1/(1+sup s+sup(delta_Ru^2)/3). No identification of the homogeneous q_R with a Gaussian variance is made.

## 6. Exact boundaries and source history

This batch concerns the literal DPB33 split certificate and its optional old D_chi cap. It does not cover arbitrary response representations, sharper port denominators, different integrations, or a strategy in which a nonzero limiting error already suffices for a contradiction. No original-Q lower tail, magnetic schedule, positive Binder amplitude, fixed pure-power normalization, unique full-real-mesh field, or OS/Mobius hierarchy has been supplied.

Root formed GBN1--12 after adopting DPC/ISC141. /root/forest_response_frontier supplied complete forming scrutiny, actually whole-read and accepted by root at2026-10-13 09:18:35 UTC, with0independentvotes. /root/cfr137_focused_review independently reviewed the entire frozen object during2026-10-13 09:21:24--09:37:29 UTC; root actually whole-read and accepted its complete PASS at2026-10-13 09:44:11 UTC. Both reports require0mathematical changes and are preserved in [the complete review/reception record](review-geometry-budget-and-complete-port-certificate.md). Canonical edits affect only this status/reception prose. Old DPB33 budget diagnostics are not an original-model counterexample and remain separately labelled.

Root had freshly read all579 LF of DPB133, blob1d3db48d713b9cbd7d89d598a394e9e390e3a3fd atcommit1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3, and reread its exact finite inputs/DPB5 and DPB30--33 while forming this argument. Adopted ISC141 is commitcb6ac170586b41d62db4dd30f15ae24826f19ec0, work/internal-susceptibility-and-complete-port-amplitude.md, blob73973571ae8b8daa88e8ce306e1c371be21aa6c1; only its retained-row ISC2 is needed for GBN4, not its GT5 critical-growth input.

Root had freshly read all477 LF of OC, blobc4cbc0c1d3b02cab35718207508a6427d76f2d9a atcommitb8cbfc36d31b0a551570f10b459fee0027ed3ecc. OC8/11 and OC21 are the exact old moment/envelope inputs. Root newly read only LNR1--150, including LNR8--9, atcommita55f101d6bedfb2343391a50de0b8e6659af19f8, work/log-normalizer-inverse-deletion-loss.md, blobcb700ef91476b08e23c8a2c00dae50aa509c39f6. LNR's historical author-draft status is not rewritten; its retained contract is the one already imported by accepted DPB33. No fresh complete LNR review, primary DSS induction proof or full ancestor audit is claimed.

Other units remain equal and read-only. No mathematical program, numerical work, simulation, graph/current enumeration, CAS or formal checker was used; only text/JSON/native Git identity operations. Original target OPEN.
