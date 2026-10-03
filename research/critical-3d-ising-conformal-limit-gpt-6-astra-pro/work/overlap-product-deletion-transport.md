# Transport of the complete replica product under source-current deletion

Research date: 2026-10-03. Read remote baseline: `8abc022c79eab4309fd08ca8fe20f97de3aa03cf`. The concurrently published boundary-screening result is retained. This note supplies the product-field step needed in `source-occupation-resolvent.md`. Convergence of two rough fields by itself does not imply convergence of their product. The estimate below uses two conditionally independent copies of the existing source-adapted FK coupling and its positive error covariance.

## 1. Assumptions and the finite coupling used

Let H_N be finite, free, zero-field ferromagnetic graphs in Z^3, with normalization chi_N>0. They can be much larger than the compact source/observation region. Let

\[
 M_N=(N^3\chi_N)^{-1/2}\sum_i f(i/N)\sigma_i,
 \qquad 0<v_-\le V_N=E M_N^2\le v_+,
\]

where f is one fixed nonnegative compact smooth source with f>=m>0 on a neighborhood of the compact observation region D. For an arbitrary vertex set S, recompute the free Ising model on the induced H_N minus S and pad removed sites by zero. Define ell_N(S)=1-V_N^S/V_N in [0,1]. This is genuine graph deletion, not masking a sample from H_N.

On the relevant cell region suppose, for one fixed 3/2<a<2,

\[
 h_N(x,y)={N^3\over\chi_N}G_N(i,j)
 \le K|x-y|^{-b},\qquad b=3-a\in(1,3/2),\quad x\ne y.
 \tag{1}
\]

The estimate includes diagonal cells. These are the preceding selected-scale hypotheses, not newly proved statements on every critical scale.

The finite construction in `source-martingale-deletion-coupling.md` is used with the SAME positive source. It gives upper and lower fields phi_N,psi_N^S with exact original and induced-graph spin laws. Their difference covariance d_N,S satisfies

\[
 0\le d_{N,S}(x,y)\le2h_N(x,y),\qquad
 \iint_{D^2}d_{N,S}(x,y)\,dxdy\le C\ell_N(S).
 \tag{2}
\]

For completeness, that coupling nests the FK bonds, independently colors surviving lower clusters, and lets an upper cluster inherit a child color with probability equal to its share of positive source mass. Deleted source mass uses a fresh fair color. The mean source conditioned on the lower colors equals the lower source. Its exact squared source cost is V_N-V_N^S. The fiber error covariance is 1+1_same-child-p_child(i)-p_child(j) within one upper cluster and zero between upper clusters. It is nonnegative and bounded by twice upper connectivity. This proves (2) after the plateau contraction and checks exactly which earlier lemma is reused.

## 2. Two independent couplings and the product estimate

Conditional on S, take two independent copies (phi_1,psi_1) and (phi_2,psi_2) of that coupling. In each marginal the two replicas are independent. For a real bounded compact test g in D, define the step-product fields

\[
 Z_N(g)=\int g\,\phi_1\phi_2,
 \qquad Z_N^S(g)=\int g\,\psi_1\psi_2.
 \tag{3}
\]

Equivalently Z_N(g)=chi_N^{-1} sum_i gbar_i sigma_i sigma'_i, where gbar_i is the average of g on its cell. There is no Wick subtraction: the two replicas are independent and centered.

**Theorem 1.** Uniformly over every deleted set S,

\[
 \boxed{E[|Z_N(g)-Z_N^S(g)|^2\mid S]
       \le C_g\ell_N(S)^\beta,\qquad
       \beta={2a-3\over a}>0.}
 \tag{4}
\]

The same coupling handles every finite collection of such tests. No product-continuity claim in negative Sobolev spaces is used.

**Proof.** Decompose phi_1 phi_2-psi_1 psi_2=(phi_1-psi_1)phi_2+psi_1(phi_2-psi_2). Conditional independence of the two copies and the inequality (A+B)^2<=2A^2+2B^2 give

\[
 E|Z_N(g)-Z_N^S(g)|^2
 \le4\iint |g(x)g(y)|\,d_{N,S}(x,y)h_N(x,y)\,dxdy.
 \tag{5}
\]

Here the lower covariance is entrywise at most h_N. Absolute values on g are explicit; the proof does not turn entrywise domination into a Loewner inequality.

Split at |x-y|=epsilon. By (1)--(2), the near part is at most C_g epsilon^(3-2b). On the far part h_N<=K epsilon^(-b), so (2) gives at most C_g ell epsilon^(-b). The choice epsilon=ell^(1/(3-b))=ell^(1/a), with a fixed upper cutoff when necessary, proves (4). At ell=0, (2) makes d vanish almost everywhere. The continuum singular envelope remains valid within a lattice cell, so no additive mesh error has been omitted. QED.

If S has the actual marked source-current law Q_N, the finite cluster-factorization identity gives

\[
 E_{Q_N}\ell_N(S)=\delta_N,
 \qquad \delta_N={3V_N^2-E M_N^4\over2V_N^2}.
\]

Since beta is in (0,1), Jensen yields

\[
 \boxed{E|Z_N(g)-Z_N^{S_N}(g)|^2\le C_g\delta_N^\beta.}
 \tag{6}
\]

The original pair is independent of the ENTIRE chosen source-current geometry: its conditional marginal is the same product spin law for every S and every retained mark. The deleted pair is freshly sampled on the induced complement, not one of the source-biased original pairs.

Write z_N(g)=E exp(iZ_N(g)) and z_N^S(g)=E_(H_N minus S) exp(iZ_N^S(g)). From (4) and |exp(ix)-exp(iy)|<=|x-y|,

\[
 \boxed{E_{Q_N}|z_N^{S_N}(g)-z_N(g)|\le C_g\delta_N^{\beta/2}.}
 \tag{7}
\]

The same inequality applies to linear combinations of any fixed finite family of tests. This is the uniform conditional-background estimate needed for the occupation transform. It supplies no lower bound on delta_N.

## 3. Product identification and moment hypotheses

For use in the companion theorem, assume additionally that the undeleted spin fields converge locally, with all mixed smooth-test moments, to a centered Gaussian field Phi with covariance C(x-y), and that h_N converges locally uniformly off the diagonal to C. Independent replicas then converge jointly to independent Phi_1,Phi_2.

The envelope (1) with 2b<3 and the separated convergence imply h_N->C in L2 on compact product sets. Mollify each spin field at a fixed scale epsilon. For independent replicas the squared error between an unmollified product test and its mollified version is exactly the integral of g(x)g(y) times

\[
 h_N(x,y)^2-2(h_N*_{2}\varphi_\varepsilon)(x,y)^2
       +(\varphi_\varepsilon*_{1}h_N*_{2}\varphi_\varepsilon)(x,y)^2.
 \tag{8}
\]

Compact enlargements and the L2 convergence justify first N->infinity and then epsilon->0. Thus the full finite-probe product Z_N(g) converges jointly with the source to Z(g)=Phi_1 Phi_2(g). This rechecks the essential ultraviolet step in the predecessor's product-field note; it does not simply infer product convergence from spin convergence.

Finite Ising Wick bounds also imply E|Z_N(g)|^(2k)<=((2k-1)!!)^2 [E Z_N(|g|)^2]^k. They provide the required uniform moments. In particular source-square weighted bounded characteristic functions pass to the Gaussian limit by uniform integrability. A fourth-defect tending to zero for the fixed source follows from the ASSUMED Gaussian moment limit, not from the transport theorem.

All outer-volume limits are taken after fixing the finite source/observation scale, or along a diagonal that preserves its moments. No law of an infinite marked cluster or random-deleted domain is postulated.

## 4. Evidence and scope

`checks/check_source_occupation_resolvent.py` reconstructs monotone FK couplings by exact finite integer max-flow, verifies the original and deleted covariance marginals, and checks (5) for every signed corner on its small models and all their deleted subsets. Other parts independently compute source-current transforms and Gaussian Wick ratios. Tests complement the analytic proof and are not critical-volume evidence.

The mean-square product exponent in (4) is an output of this proof and is not claimed optimal. The theorem upgrades the previous linear field transport to a bilinear replica observable, under the extra integrable-squared-covariance hypothesis a>3/2. The original non-Gaussian conformal-limit problem remains unresolved.
