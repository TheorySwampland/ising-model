# A collective restoration across distinct complement components

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
2026-10-12 UTC. Final author-v2; complete independent review PASS, actual author acceptance, reviewer verification and root reception complete ([reception reader](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-distinct-complement-components-collective-restoration.md)).
This memo follows the frozen OR and ORX without editing either body.
Root has supplied no formula or proof step for this construction.

## 1. A joint comparison whose contributions really can be added

Let H be a finite zero-field ferromagnetic Ising graph with finite
nonnegative couplings, S a nonempty deterministic vertex set, and
D=H minus S its full induced complement. Choose distinct connected
components D_1,...,D_m of D and, for each i, one actual cut edge
p_i--a_i with p_i in S and a_i in D_i. The p_i may coincide. Retain
all internal couplings of S and of every D component, but retain only
these selected cut edges between S and D. Call the resulting graph H_*.

For a nonnegative source f set
\[
F_i=E_{D_i}\!\left[\sigma_{a_i}\sum_{x\in D_i}f_x\sigma_x\right],
\qquad t_i=\tanh J_{p_i a_i}.
\tag{CS1}
\]
All expectations are in the actual zero-field free internal graph
indicated by the subscript. Write V_U(g)=E_U[(sum_{x in U}g_x sigma_x)^2]
and Z_U=2^{-|U|} sum_sigma exp(sum_{e in E(U)} J_e sigma_{e-}sigma_{e+}).
With these normalized spin sums, spin flip in each D_i gives the exact
normalization
\[
E_{D_i}e^{J_{p_i a_i}\sigma_{p_i}\sigma_{a_i}}
=\cosh J_{p_i a_i},\qquad
\frac{Z_{H_*}}{Z_S Z_D}=\prod_{i=1}^m\cosh J_{p_i a_i}.
\tag{CS2}
\]
In particular the marginal of sigma_S is exactly its original internal
free law. Conditional on sigma_S, the selected D_i states are independent,
with true densities
\[
1+t_i\sigma_{p_i}\sigma_{a_i}
\quad\hbox{relative to }\mu_{D_i}.
\tag{CS3}
\]
Each density is already normalized; its denominator is one because the
one-point zero-field mean on D_i is zero. This is the cancellation of
the explicit cosh factors in CS2, not an omitted partition denominator.

Write X_i=sum_{x in D_i} f_x sigma_x. Equation CS3 gives
E(X_i | sigma_S)=t_i sigma_{p_i} F_i. The marginal of each entire D_i
is still mu_{D_i}, since the marginal mean of sigma_{p_i} is zero.
Therefore every within-component second moment remains unchanged, while
the cross moment of two selected components is exactly
\[
E_{H_*}(X_i X_j)=t_i t_j G_S(p_i,p_j)F_iF_j\quad(i\ne j).
\]
Unselected components contribute no new cross moment. It follows that
\[
V_{H_*}(f1_D)-V_D(f_D)
=\sum_{i\ne j}t_i t_jG_S(p_i,p_j)F_iF_j.
\tag{CS4}
\]
Restoring all other cut couplings and applying GKS separately to the
ordered nonnegative source terms gives the genuine joint lower bound
\[
\boxed{\quad
d_{H,S}(f)\ge
\sum_{i\ne j}t_i t_jG_S(p_i,p_j)F_iF_j.
\quad}
\tag{CS5}
\]
Here d_{H,S}=sum_{u,v in D} f_u f_v[G_H(u,v)-G_D(u,v)] is the true
surviving-pair loss. No arbitrary sum of separately proved two-edge
inequalities has been substituted for CS5: the complete jointly restored
graph and its exact law have been evaluated first. This closes the
additivity issue for this precise distinct-component geometry only.

## 2. The original fixed hole and full-source passage

Return to the nearest-neighbor Z^3 model at the actual fixed
beta=beta_R(s)=beta_c-s/(6lambda_R) in (0,beta_c), where R>=1 is real,
s>0, w_R(x)=exp(-|x|^2/(2R^2)), W_R=sum w_R,
C_R=E_{beta_c}^{free}X_{w_R}^2 and lambda_R=C_R/W_R.
For a fixed finite S containing 0, let m(S) be the number of components
of Z^3 minus S. It is finite: every such component has a cut edge to S,
and there are at most 6|S| such edges. Select one edge into each component.
Let c_S(f) be the maximum of the right side of CS5 over these choices.
For m(S)=1 this maximum is zero.

The relevant component partition at the finitely many exterior cut-edge
endpoints stabilizes under free containing-box exhaustion. Endpoints in
the same infinite-hole component are joined by a finite path in that
component; there are only finitely many endpoint pairs. Once all these
paths are present, their finite-box component partition is exactly the
infinite one. Endpoints in distinct infinite components never become
joined in a box. Thus no spurious boundary splitting of the infinite
component survives in the finite maximization.

For any fixed nonnegative summable f, all F_i and all original and hole
second moments converge by bounded source expansion. The finite maximum
also converges, because its stabilized choice set is finite. Consequently
\[
0\le c_S(f)\le d_S(f),\qquad
\Delta_S(f)\ge T_S(f)+c_S(f)
\tag{CS6}
\]
hold in the actual infinite free-hole laws. With f=w_R and original
nu=lambda_R^(-1) sum_y G_beta(0,y) P^{empty,0 triangle y}, define
\[
\mathcal B_{\rm comp}
=\nu\!\left(\sqrt{\frac {C_R}{T_S(w_R)+c_S(w_R)}}\right).
\tag{CS7}
\]
Then the actual inverse row is at most mathcal B_comp. The physical-root
diagonal bounds the inverse observable by sqrt(C_R). The [accepted EFNR20](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md)
complete-component total variation and the summable endpoint majorant
sqrt(C_R)G_beta(0,y)/lambda_R pass the entire finite row at these fixed
parameters. The probability Q is nu divided by its original mass
D_chi=chi_beta/lambda_R; positive even currents and y=0 are unchanged.

## 3. What is, and is not, paid for the original component law

The pointwise full-Gaussian potential bound F_x<=F_0 and GKS imply
F_i<=F_0, while every transmission and internal correlation is at most
one. Hence
\[
c_S(w_R)\le m(S)[m(S)-1]F_0^2.
\tag{CS8}
\]
This is only an upper ceiling on a true lower score. It shows how the
joint graph can escape a single-pair ceiling when the number of distinct
complement components grows. It does not prove that enough components,
potentials, or internal correlations actually occur under Q.

One exact restricted implication records the missing event issue. Put
E_M={m(S)<=M}, p_M=Q(E_M), for an integer M>=1. The original one-visit
identity and Gaussian maximum give E_Q T_S<=2F_0^2, as proved directly
in the separate [ORX formation](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/maximum-two-cut-edge-certificate-scale-obstruction.md). Conditional Jensen therefore yields
\[
\nu\!\left(1_{E_M}\sqrt{\frac C{T_S+c_S}}\right)
\ge\frac{D_\chi p_M^{3/2}\sqrt C}
          {F_0\sqrt{2+M(M-1)p_M}}.
\tag{CS9}
\]
For p_M=0 the bound is zero and no conditional law is required. For
p_M>0, its proof is simply E_Q[1_{E_M}(T_S+c_S)]<=
[2+M(M-1)p_M]F_0^2 followed by Jensen under Q conditioned on E_M.

Using the same [already accepted GT5/29 constants](https://github.com/TheorySwampland/ising-model/blob/4c14d330620cd5d8a42b44c25f04377767e7d44c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md) and the explicit
susceptibility normalization proved in ORX, CS9 has a scale cost of
at least a constant times sqrt(R)/M on a fixed-s tail if p_M stays
bounded away from zero. In particular a positive uniform mass of original
S with connected complement would defeat this specific certificate.
No such probability lower bound is proved here. Conversely, no growing
favorable mass with m(S) large is proved either. The positive fixed-shell
atom in OR supplies neither assertion; its original nu mass tends to zero.

## 4. Formation and source boundary

CS1-6 are the new finite and fixed-hole analytic construction in this
memo. They require only zero-field spin flip, exact finite partitioning,
GKS and nonnegative summable source passage. EFNR's already personally
read and accepted complete-component theorem supplies CS7's original-row
limit. The source and reading ledger in the frozen OR and ORX objects
retains exact direct-body identities; no fresh whole source reading or
ancestor audit is claimed for this short memo.

CS8-9 use the explicitly proved ORX elementary Gaussian maximum and
original one-visit calculation. [ORX](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/maximum-two-cut-edge-certificate-scale-obstruction.md) has now received [complete independent review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-maximum-two-cut-edge-certificate-scale-obstruction.md), actual author
acceptance and reviewer verification; its earlier pending state is
preserved in the exact formation record. Those proofs, rather than an inherited verdict, specify
the intended conditional interface. The core CS1-7 joint comparison
does not require OR or ORX as an accepted theorem.

For the central same-complement-component geometry, distinct D blocks
remain conditionally independent given sigma_S, even with multiple ports.
Each block instead has an exponential conditional tilt with its own true
normalizer. The single-edge linear density in CS3 and this proof of the
unchanged S marginal do not extend in general; special multiple-port
configurations can still have a constant normalizer.
This memo does not extend CS5 to that situation. No actual-scale small-
loss bound, uniformly bounded inverse row, paid joint magnetic remainder,
Binder margin or conformal-limit solution is claimed. No mathematical
program or numerical probe was executed. Only a new file in the
authorized original_loss_response_successor directory was written.
