# Exact drift of the posterior-weighted covariance deletion budget

2026-10-08 UTC. Ising 3.3.2. Authors: frontier_intake and the coordinating investigator. After the frozen EH and PG manuscripts, frontier_intake derived the repeated-pin initial-slope calculation and the full positive-time filtering drift. The investigator independently supplied the equivalent trace form of the initial contraction, checked the sign conventions in the alternative filtering covariance and the likelihood cross term, and requested a complete statement. Those exchanges are mathematical author contributions, not an independent review. This is a separate frozen author candidate: EH and PG are unchanged, and no remote storage, independent acceptance or publication of this text is claimed. The preceding candidate/no-review/no-storage sentence records the original author-freeze stage. The complete [nonauthor review](review-posterior-covariance-deletion-drift.md) found no necessary mathematical or scope correction. The unchanged [EH bridge](true-likelihood-escort-covariance-bridge.md) and [PG obstruction](pointwise-field-covariance-obstruction.md) are now separately published at research commit d54f83ead008ad463246fe6610b0905291a4c153.

The exact drift below identifies all terms which a positive-time estimate must control. Its initial derivative is nonpositive. Neither fact proves uniform positive-time stability or the same-SQ critical budget in EH.

## 1. Finite graphs, original source law and actual observations

Let H be a finite loopless free ferromagnetic Ising graph, with finite nonnegative pair couplings and zero base field. Choose an observation set I and rates q_i>=0, extended by zero outside I. Let Q=diag(q_i). Spins deleted from a graph have value zero; they are never replaced by fair spins. Choose nonnegative coefficients b on H, set X=sum_x b_x sigma_x and V=E_H X^2>0, and use the actual source-pair-plus-vacuum law of EH/NW.

For completeness its component weights can be defined without a field. For nonempty C subset H and ordered a,b in C, W_ab(C) is the sum of the products of the two current weights on H[C], with sources {a} symmetric-difference {b} and empty set respectively, restricted to the event that their total positive support is connected and spans C. A singleton C with a=b and both currents empty is permitted. Put
\[
 W_X(C)=\sum_{a,b\in C}b_ab_bW_{ab}(C),\quad
 a_C=\frac{Z_{H\setminus C}(0)}{Z_H(0)},\quad
 {\cal Q}_X(C)=\frac{W_X(C)a_C^2}{V}.
 \tag{JD1}
\]
Z denotes the normalized spin partition, equivalently the current partition at zero field. Repeated physical endpoints remain in this sum. Complete-component factorization leaves two independent vacuum currents on H\C and zero cross-boundary currents, giving exactly JD1. The original source distribution has weights b_ab_b G_H(a,b)/V. Thus Q_X is the original normalized component law, not a separately chosen mask distribution.

At real field h, with h=0 outside I, let
\[
 r_C(h)=\frac{Z_{H\setminus C}(h)}{Z_H(h)},\qquad
 \rho_C(h)=W_X(C)r_C(h)^2.
 \tag{JD2}
\]
These are positive ratios of genuine spin partitions. The adopted EH/NW algebraic component identity is sum_C rho_C(h)=Var_h X. No probability is assigned to signed ghost currents. The new drift calculation below only needs the explicit ratios JD2; its differentiation does not assume any further field-current monotonicity.

Write xi=sqrt(Q)sigma_I for the original signal, and observe the time-consistent channel
dY_t=xi dt+dB_t, with independent standard Brownian B. The posterior field is h_t=sqrt(Q)Y_t. For t>0, Y_t/sqrt(t) has the usual finite-time density of sqrt(tQ)sigma+Z used in EH. The Gaussian observation and current sampling are separate experiments; the weights rho_C below are deterministic functions of the observed field.

For each fixed C let A=H\C. Its alternative prior has signal xi_A=sqrt(Q)sigma_A with zero coordinates at deleted sites. The signal squared norms are the constants sum_I q_i and sum_I q_i-q(C), respectively, where q(C)=sum_{i in C}q_i. Therefore the likelihood ratio of alternative to original output is exactly
\[
 D_C(t,Y_t)=e^{tq(C)/2}\frac{r_C(h_t)}{a_C},
 \qquad
 \rho_C(h_t)=W_X(C)a_C^2 e^{-tq(C)}D_C(t,Y_t)^2.
 \tag{JD3}
\]
There is no omitted partition normalization or additional exponential factor.

## 2. Weighted posterior means, covariances and tensors

All the following quantities are evaluated at the same actual field h_t. Let mu=E_{H,h_t} xi and nu=E_{A,h_t} xi_A, and define
\[
 \begin{split}
 u&=\nu-\mu,&
 S&=\operatorname{Cov}_{H,h_t}(\xi),&
 T_C&=\operatorname{Cov}_{A,h_t}(\xi_A),\\
 B_C&=S-T_C,&
 \Gamma_C&=\operatorname{Tr}(B_C^2),&
 K_C&=K_H-K_A.
 \end{split}
 \tag{JD4}
\]
Here K_H and K_A are the symmetric weighted third central-moment tensors of xi and xi_A in their respective tilted spin laws. These are third cumulants. The subscript C on u,nu,K_A is suppressed only to keep the formulas readable. The alternative nu is NOT asserted to be the conditional expectation of the original signal under the original law.

For a third-order tensor K and vector v write (K dot v)_ij=sum_k K_ijk v_k; write K dot dW for the matrix-valued stochastic integral. The tensor Hilbert--Schmidt norm is sum_ijk K_ijk^2; matrix inner products are <B,D>=Tr(B^T D). All covariances S,T_C are positive semidefinite. Their difference B_C need not be positive semidefinite.

The actual posterior-weighted field budget is
\[
 {\cal J}(t)=\frac1V E_H^Y\sum_C\rho_C(h_t)\Gamma_C(h_t).
 \tag{JD5}
\]
At zero field, rho_C(0)/V=Q_X(C), so J(0)=E_Q Gamma_C(0). This is exactly EH12 and the NW zero-field weighted covariance-deletion budget. The new result concerns JD5 with its actual likelihood weights.

There are finitely many sets C and finite signal values. On each fixed bounded time interval, the posterior means, covariance matrices and third tensors are bounded by constants depending only on this finite model and the rates. Gaussian-mixture likelihoods have all the moments needed below. These elementary finite bounds justify the stochastic integrals, expectation of the drift, differentiation and the right derivative at zero. They are NOT claimed uniform in the critical scale, observation set or outer graph.

## 3. Filtering equations with the correct alternative drift

Under the original output law, W_t=Y_t-integral_0^t mu_s ds is the innovation Brownian motion. For a finite prior, direct Ito differentiation of its normalized Bayes weights gives
d<E F>=Cov(F,xi) dot (dY-<xi>dt).
Applying this first to xi_i and then to xi_i xi_j and subtracting the product of the means gives the covariance equations below. For the alternative prior, its innovation in that finite Bayes identity is
dY-nu dt=dW-u dt, not dW.

Consequently, with every C fixed,
\[
 \begin{split}
 d\mu&=S\,dW,&
 d\nu&=T_C\,dW-T_Cu\,dt,\\
 dS&=K_H\mathbin{\cdot}dW-S^2\,dt,&
 dT_C&=K_A\mathbin{\cdot}dW-T_C^2\,dt
                  -(K_A\mathbin{\cdot}u)\,dt,\\
 dB_C&=K_C\mathbin{\cdot}dW-(S^2-T_C^2)\,dt
                  +(K_A\mathbin{\cdot}u)\,dt.
 \end{split}
 \tag{JD6}
\]
The product of means in the covariance calculation contributes the negative matrix square. This derivation uses finite Bayes differentiation, not a claim that the two priors share the same conditional distribution.

The true likelihood satisfies dD_C=D_C u dot dW. Using JD3 and Ito's product rule gives
\[
 d\rho_C=\rho_C\{2u\mathbin{\cdot}dW+
                   [\|u\|^2-q(C)]\,dt\}.
 \tag{JD7}
\]
In particular, at time zero the rho drift is -q(C)rho_C because both means vanish. Treating rho_C as constant, or forgetting the deterministic damping in JD3, would miss this term.

## 4. Exact positive-time drift and the retained third-order terms

Ito applied to Gamma_C=Tr(B_C^2), using JD6, yields
\[
 \begin{split}
 d\Gamma_C={}&2\langle B_C,K_C\mathbin{\cdot}dW\rangle\\
 &+\{\|K_C\|_{\rm HS}^2
       -2\operatorname{Tr}[B_C(S^2-T_C^2)]
       +2\langle B_C,K_A\mathbin{\cdot}u\rangle\}\,dt .
 \end{split}
 \tag{JD8}
\]
For symmetric S,T_C and B_C=S-T_C, cyclicity of trace gives the exact identity
Tr[B_C(S^2-T_C^2)]=Tr[B_C^2(S+T_C)].
No commutation is assumed. Since B_C^2 and S+T_C are both positive semidefinite, that trace is nonnegative.

The quadratic variation of the two stochastic parts in JD7 and JD8 is
4rho_C <B_C,K_C dot u> dt. Combining it with the K_A term gives the factor 2K_H-K_A, not K_H-K_A alone. Taking expectations proves the main identity, valid for every finite t>=0 (a right derivative at zero):
\[
 \boxed{\begin{split}
 {\cal J}'(t)=\frac1V E_H^Y\sum_C\rho_C\big\{&
  \|K_H-K_A\|_{\rm HS}^2
  +2\langle B_C,(2K_H-K_A)\mathbin{\cdot}u\rangle\\
  &+\|u\|^2\Gamma_C
  -q(C)\Gamma_C
  -2\operatorname{Tr}[B_C^2(S+T_C)]\big\}.
 \end{split}}
 \tag{JD9}
\]
Unlike the escort estimate in EH, JD9 itself has no small-time curvature restriction. It is an exact finite-model identity. It does not estimate the displayed positive third-tensor square or the signed tensor-score cross term.

## 5. Initial contraction: filtering proof and a separate static check

At t=0, both base priors are invariant under global spin flip. Thus u=0 and K_H=K_A=0. Write S_0=sqrt(Q)G_H sqrt(Q), T_{C,0}=sqrt(Q)G_A sqrt(Q), and B_{C,0}=S_0-T_{C,0}, using zero extension of G_A. JD9 reduces to
\[
 \boxed{\quad
 {\cal J}'(0)
 =-E_{{\cal Q}_X}\left[
 q(C)\Gamma_C(0)
 +2\operatorname{Tr}\{B_{C,0}^2(S_0+T_{C,0})\}\right]\le0.
 \quad}
 \tag{JD10}
\]
Only covariance positivity is needed for the trace sign. In particular B_{C,0} is not presumed positive semidefinite. This proves an exact nonpositive INITIAL slope for the original-current weighted budget.

Here is an independent check by direct static field expansion. For a zero-field spin model and all labels, including repetitions,
kappa_4(sigma_a,sigma_b,sigma_i,sigma_i)=-2G(a,i)G(b,i):
the first raw fourth-moment term equals G(a,b), which cancels G(a,b)G(i,i), and the other two pairings are equal. The same identity holds with zero-embedded deleted spins: if a required coordinate is deleted, both sides vanish; otherwise sigma_i^2=1. Hence, with DeltaSigma=Sigma_H-Sigma_A,
\[
 \begin{split}
 \partial_i\Delta\Sigma(0)&=0,&
 \tfrac12\sum_iq_i\partial_{ii}\Delta\Sigma(0)
       &=-(G_HQG_H-G_AQG_A),\\
 \partial_i\rho_C(0)&=0,&
 \tfrac12\sum_iq_i\partial_{ii}\rho_C(0)
       &=-q(C)\rho_C(0).
 \end{split}
 \tag{JD11}
\]
The last line follows from Hess_h log rho_C(0)=-2(G_H-G_A) and the diagonal identity
G_H(i,i)-G_A(i,i)=1_{i in C}. All statements include repeated physical source endpoints because those endpoints enter only W_X(C).

At a fixed time t, the actual field has the representation h_t=tQ sigma+sqrt(tQ)Z. For each smooth finite-model function F appearing here, Gaussian differentiation at zero therefore gives
(d/dt)E F(h_t)|_{0+}=(1/2)sum_i q_i partial_ii F(0):
the order-t signal-mean term vanishes by global flip symmetry, and the Brownian variance supplies the displayed second derivatives. Finite mixture domination justifies this calculation.

Apply that identity to F=rho_C Gamma_C. Both first derivatives at zero vanish, so there is no product-gradient term. Multiplying the first line of JD11 by sqrt(Q) on both sides shows that the corresponding derivative of B_C is -(S_0^2-T_{C,0}^2). Differentiating its squared Hilbert--Schmidt norm produces
-2Tr[B_{C,0}^2(S_0+T_{C,0})]. The second line of JD11 produces -q(C)Gamma_C(0). Dividing by V and summing gives exactly JD10 again, with the same signs and factors.

## 6. A precise sufficient condition, still unproved

Define the local retained expression
\[
 {\cal R}_C=
 \|K_H-K_A\|_{\rm HS}^2+
 2\langle B_C,(2K_H-K_A)\mathbin{\cdot}u\rangle+
 \|u\|^2\Gamma_C .
 \tag{JD12}
\]
It is not assumed nonnegative because of its cross term. The two terms omitted from JD12 are nonpositive contributions to JD9. Thus
J'(t)<=V^{-1}E sum_C rho_C [R_C]_+.
In particular, a sufficient additional estimate on [0,t_0] would be
\[
 \frac1V E_H^Y\sum_C\rho_C[{\cal R}_C]_+
       \le L(t){\cal J}(t),\qquad
 \int_0^{t_0}L(t)\,dt<\infty .
 \tag{JD13}
\]
Here L must be nonnegative, and a critical application would require control uniform in the outer graph, finite observation cutoff and scale R on the specified same-SQ sequence. JD13 is a new explicit UNPAID condition, not a theorem in this manuscript. The exact signed expectation of R_C would also suffice if directly bounded by L(t)J(t); taking the positive part is a stronger convenient sufficient condition.

If JD13 were supplied, Gronwall would give J(t)<=J(0)exp(integral_0^t L). In the EH normalization Lambda<=1 and for a fixed t_0<1/2, the already proved finite EH comparison would then yield
\[
 {\cal E}(t_0)\le
 {\cal J}(0)\int_0^{t_0}\frac{s}{1-2s}
       \exp\!\left(\int_0^sL(u)\,du\right)\,ds .
 \tag{JD14}
\]
This is a conditional implication with the original damped likelihood excess E, not a bound on an unweighted chi-square average. A uniform finite multiplier in JD14 would transmit any vanishing NW same-SQ zero-field budget; it is precisely the unproved uniform field response in JD13 that is still needed.

The third tensor difference and tensor-score terms are the concrete positive-time obstruction in JD9. Setting them to zero outside t=0, differentiating a zero-field upper bound as if it were an identity, or using a k-hit chain inequality not proved for the original sourced-plus-vacuum law would not establish JD13. A nonpositive first derivative also gives no scale-uniform Taylor interval or Gronwall estimate.

## 7. Scope, sources and status

The results JD6--JD11 are finite identities proved above. They hold with zero rates, empty deleted sets, arbitrary deterministic C (including all of H), isolated vertices and repeated source endpoints. If all rates vanish, every covariance quantity and both sides of the identities are zero. The field budget and its derivatives are finite at each finite model and time; no infinite-volume interchange of a derivative, uniform integrability at critical scale, or source-uniform current localization is proved here.

The actual source law, damping and covariance-loss notation are the finite EH/NW interfaces. EH is "True Gaussian-output likelihood: an escort covariance bridge", actual TheorySwampland/ising-model blob 44c174bd8929cfd1cbf79052ae1723455d7835fb, 21,365 UTF-8 bytes /235 literal LF, SHA-256 4ff5defccb6e7cd97d3a43c195cc31c0ec41c4ea57ebbf191c1e284236881fc4. It was actually saved and fully read back at 2026-10-08 10:43:33 UTC. Its author is frontier_intake; this reference is not a new independent certification. Sections 1--4 supply the finite likelihood/component definitions; the conditional use of EH in JD14 retains its small-time restriction. The EH text is unchanged.

The exact peer source is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md at commit 25df46635032d00e6cc751fdb62e60e063d8937d, blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 bytes /388 LF, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3. Its sibling native-witness-review.md is blob ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed, 13,614 bytes /273 LF, SHA-256 a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47. Both were fully read in the preceding frontier intake; their adopted finite interfaces were reconstructed in EH and here. This is retained reading, not a claimed second fresh full read of either document.

PG, "A pointwise obstruction for finite-field covariance deletion", is separately frozen and actually stored at blob 7845865144eeec7ad7ca88785cc0a075f1591f29: 10,357 bytes /129 LF, SHA-256 96fb0a5f85f0c8787e825fccb64f52845a5192bf4e1237fda3d0976911369b5a, complete readback at 2026-10-08 10:56:37 UTC. It is not a premise of the proof here. It only rules out a universal pointwise zero-field replacement and explicitly does not refute a field-weighted averaged comparison such as JD13. Neither PG nor EH is edited by the present calculation.

No new numerical search, calibration or experimental conclusion is used. The filtering identities were derived by finite Bayes differentiation, and the static check uses the explicitly proved repeated-pin cumulant identity. No new external theorem is adopted. No unconditional Binder lower bound, first-current native witness, macroscopic field convergence or non-Gaussian conformal scaling limit follows from the initial contraction. The original critical goal and the positive-time estimate JD13 remain open. Complete independent review of this new joint-author manuscript is pending. The pending-review sentence retains the original freeze history. The raw manuscript was actually preserved as f2ba4f6cdc6e80bafd2445076839bff9b352229c and fully read back at 2026-10-08 11:08:07 UTC. The complete nonauthor raw-review prefix was separately saved as edfa7d80171d4801e374ea849853dbfad13ed123, 28763 B /136 LF, SHA-256 5b46ab162a7b93ce2725ba31d66aa3ea56e94884ae81a549332a732abf76e52a, and fully read back at 2026-10-08 11:24:40 UTC. Exact canonical binding and path/tree/commit/ref publication are later separate operations.
