# Strong local field transport and asymptotic independence after random deletion

Research date: 2026-10-03. Baseline: `aa6de53198603e75c4e556fab0224e9d1cd417b4`. This uses the companion `source-martingale-deletion-coupling.md`. Earlier random-deletion results controlled full covariance operators but expressly did not identify a field-law limit. The source-adapted FK coupling now gives a conditional full local field-law transfer, with a rate in negative Sobolev spaces. It does not identify deletion with Gaussian conditioning or prove a Dirichlet limit on a random occupied set.

## 1. Normalizations and precise assumptions

Let H_N be finite free zero-field ferromagnetic graphs in Z^3 containing a fixed compact observation window D_N/N and the support of a nonnegative reference source f. Set

\[
 a_N=(N^3\chi_N)^{-1/2},\quad v_{N,i}=a_N f(i/N),\quad
 V_N=\mathbb E M_{v_N}^2\le V_*.
\]

Assume f(i/N)>=m>0 on D_N. Work on a fixed three-dimensional torus E containing all the observation cells. Fields are zero outside those cells; periodicity is only a choice of function-space norm, NOT a periodic Ising boundary condition. Let B_i=i/N+[0,1/N)^3 and define the step fields

\[
 \Psi_N(x)=\frac{N^{3/2}}{\sqrt{\chi_N}}\sum_{i\in D_N}\sigma_i\mathbf1_{B_i}(x),
 \qquad
 \Psi_N^S(x)=\frac{N^{3/2}}{\sqrt{\chi_N}}\sum_{i\in D_N}\tau_i\mathbf1_{B_i}(x).
 \tag{1}
\]

A fixed smooth cutoff 0<=zeta<=1 supported within the positive plateau may multiply both fields throughout; the covariance and transport bounds are unchanged up to fixed constants. Statements about local field limits use such cutoffs whenever multiplication of a limiting distribution by a sharp boundary indicator has not separately been defined. The tau marginal is the freshly sampled free model on H_N minus S, padded by zero. This is an actual random-deleted-graph field, not a masked original sample. Pairing (1) with a smooth test uses its cell average in place of its grid value. The difference from the usual atomic field on a fixed smooth test is bounded in L2 by C/N using the positive-source covariance bound and the uniform source variance. Both conventions therefore have the same already assumed distributional tangent; atomic fields themselves are not placed in H^(-s) below s=3/2.

Put ell_N(S)=1-V_N^S/V_N. The finite coupling is available for every S without spatial assumptions. Its covariance of field errors,

\[
 d_{N,S}(x,y)=\mathbb E[(\Psi_N(x)-\Psi_N^S(x))(\Psi_N(y)-\Psi_N^S(y))\mid S],
\]

is individually a positive-semidefinite covariance kernel and is also pointwise nonnegative. The exact finite theorem gives

\[
 \boxed{0\le d_{N,S}(x,y)\le2h_N(x,y),\qquad
          \iint_{E^2}d_{N,S}(x,y)\,dx\,dy
          \le\frac{V_*}{m^2}\ell_N(S),}
 \tag{2}
\]

where h_N(x,y)=N^3 G_N(i,j)/chi_N on the corresponding cells. Notice that d_(N,S) is the covariance of the COUPLED difference, not h_N-h_N^S. The latter need not be PSD. The L1 estimate in (2) follows by bounding the signed constant probe on D_N by f/m and using the single-coupling theorem; equivalently use the pointwise nonnegative error covariance and its exact source contraction.

For the stronger regularity result additionally assume, with 0<a<3 fixed,

\[
 h_N(x,y)\le K\,\operatorname{dist}_E(x,y)^{a-3},\qquad x\ne y,
 \tag{3}
\]

uniformly in N and the containing outer graph. The previous selected-scale construction supplies the case 3/2<a<2 under its stated growth assumptions. The present transport theorem does not prove those assumptions. The cell majorant includes the entire lattice diagonal: the lattice estimate with (1+|i-j|)/N implies its continuum distance majorant inside and between cells.

## 2. A quantitative Sobolev transport theorem

Use the norm ||u||_(-s)^2=<u,(1-Delta_E)^(-s)u> for s>0. Let K_s be its periodic Bessel kernel. The kernel is positive: spectrally,

\[
 (1-\Delta_E)^{-s}=\frac1{\Gamma(s)}\int_0^\infty t^{s-1}e^{-t}e^{t\Delta_E}\,dt,
 \tag{4}
\]

and the periodic heat kernel is the sum of translated positive Gaussian densities. Splitting the t integral at t=dist_E(x,y)^2 and at one gives

\[
 K_s(x,y)\le C_s\begin{cases}
 \operatorname{dist}_E(x,y)^{-(3-2s)},&0<s<3/2,\\
 1+|\log\operatorname{dist}_E(x,y)|,&s=3/2,\\
 1,&s>3/2.
 \end{cases}
 \tag{5}
\]

For distances bounded away from zero these are just fixed bounds. This standard heat-kernel argument is spelled out to identify the positive kernel and the endpoint logarithm. No continuum boundary law of Ising is used in it.

**Theorem 2.** There are couplings with the exact spin marginals for which, if (3) holds and (3-a)/2<s<3/2,

\[
 \boxed{\mathbb E[\|\Psi_N-\Psi_N^S\|_{H^{-s}(E)}^2\mid S]
       \le C_{a,s}\ell_N(S)^{\eta},\qquad
       \eta=\frac{a+2s-3}{a}\in(0,1).}
 \tag{6}
\]

At s=3/2 the bound is C ell_N(S) log(e/ell_N(S)), with value zero at ell=0. For s>3/2 it is C_s ell_N(S), and this last assertion needs NO envelope (3). Constants retain the positive plateau and variance bound of Section 1.

**Proof.** For every finite N the fields are step functions, so Tonelli and (2), or the Fourier definition followed by (4), give

\[
 \mathbb E[\|\Psi_N-\Psi_N^S\|_{-s}^2\mid S]
 =\iint K_s(x,y)d_{N,S}(x,y)\,dx\,dy.
 \tag{7}
\]

The equality concerns the actual coupling error covariance, not a difference of two field norms. For s<3/2 split at distance epsilon. The near-diagonal part, using (3)--(5), is at most C epsilon^(a+2s-3). The far part is at most C ell epsilon^(-(3-2s)) by (2). Set epsilon=ell^(1/a), with a fixed cutoff adjustment for large ell. Both bounds become C ell^eta. At ell=0, (2) and nonnegativity give d=0 almost everywhere. The logarithmic case gives C[epsilon^a(1+|log epsilon|)+ell(1+|log epsilon|)] and the same cutoff proves the stated bound. When s>3/2, boundedness of K_s and the L1 part of (2) prove the linear estimate without (3). QED.

This is a rate for the expected SQUARED field norm. The Wasserstein-2 distance itself is at most the square root of the right side. No unjustified insertion of a random unbounded L2 test into operator-norm convergence occurs.

## 3. Averaging a current deletion and conditional field-law convergence

Let the deletion set have its actual source-current distribution Q_(v_N), including the sourced plus independent sourceless current and the marked endpoint mixture. With

\[
 \delta_N=\frac{3V_N^2-\mathbb E M_{v_N}^4}{2V_N^2},
\]

the already checked deletion identity is E_Q ell_N=delta_N. Concavity of ell^eta (and of ell log(e/ell)) therefore gives from (6)

\[
 \boxed{\mathbb E\|\Psi_N-\Psi_N^{\mathcal C_N}\|_{H^{-s}}^2
       \le C\delta_N^\eta,\qquad (3-a)/2<s<3/2.}
 \tag{8}
\]

The upper field is independent of the COMPLETE chosen geometry because its conditional law is mu_HN for every S. One may include extra marks or random variables measurable in the sourced-current experiment; condition on all of them when selecting the coupling. They do not change either conditional spin marginal.

For a bounded measurable geometry observable Z_N and a bounded Lipschitz functional F on H^(-s), Cauchy--Schwarz yields the quantitative conditional-independence statement

\[
 \boxed{\left|\mathbb E[F(\Psi_N^{\mathcal C_N})Z_N]
       -\mathbb E[F(\Psi_N)]\mathbb E Z_N\right|
 \le C\|Z_N\|_\infty\operatorname{Lip}(F)\delta_N^{\eta/2}.}
 \tag{9}
\]

Thus the annealed law of the fresh deleted field and any such geometry observable asymptotically factors whenever delta_N tends to zero. The stronger formulation is convergence, in mean bounded-Lipschitz distance, of the conditional deleted field law to the deterministic undeleted field law. It is NOT a statement that the original source-biased replica already has that independent joint law.

If the undeleted local fields converge to a law Phi and the selected geometry observable (for example the restricted cell occupation measure of the preceding batch) converges to a law Z, then

\[
 (\Psi_N^{\mathcal C_N},Z_N)\ \Longrightarrow\ (\Phi,Z),
 \qquad\Phi\text{ and }Z\text{ independent}.
 \tag{10}
\]

Here convergence of the first coordinate is in strong H^(-s)(E), and Z may take values in any Polish space with tight laws. To identify the undeleted tangent from a previously known distributional limit, choose r with (3-a)/2<r<s. Positivity of the Bessel kernel and (3) give a uniform second moment in H^(-r). The compact embedding H^(-r)(E) into H^(-s)(E) gives tightness. Smooth tests identify any subsequential limit with the assumed tangent. The coupling then gives tightness and identification for the deleted field and (9) gives independence in every joint subsequence. No Gaussianity is used by this transport implication beyond any separate input ensuring delta_N->0.

For smooth tests supported within the positive plateau, all mixed moment statements also transfer. The finite Ising pairing inequality bounds their even moments uniformly under the undeleted and every deleted model. For a product of k tests, telescope its difference under the coupling, apply Cauchy--Schwarz to each one-factor difference and Holder to the other factors. Their sufficiently high moments are uniformly bounded, so the expectation difference tends to zero. The same proof permits an additional bounded geometry observable. The cited input is the finite pairing bound, e.g. (6.44) in Aizenman--Duminil-Copin, not that paper's four-dimensional limiting theorem.

For a Coulomb candidate tangent, the selected envelope can take each fixed a<2 sufficiently close to two. Consequently every s>1/2 can be covered by choosing a>3-2s, and (8)--(10) give strong local H^(-s) stability and geometry-independence on that CANDIDATE vanishing-defect branch. Neither existence of that branch in the actual model nor its exclusion is proved.

## 4. Extending the tested region without changing the deletion-source law

Suppose the deletion is sampled using a fixed source w_N, while v_N is a different positive envelope with w_N<=c v_N and a positive plateau on a larger compact observation region. Let V_(w,N) stay bounded below and V_(v,N) stay bounded above. The change-of-source estimate in the finite note implies

\[
 \mathbb E_{Q_{w_N}}\ell_{v,N}(\mathcal C_N)
 \le c^2\frac{D_4(v_N)}{2V_{w,N}V_{v,N}}.
 \tag{11}
\]

Apply Theorem 2 using reference v_N but average with Q_(w_N). If the right side tends to zero, the same field and conditional-law transfer holds on the larger region. Under a hypothesized Gaussian field branch with all smooth moments converging, each fixed positive compact envelope has vanishing fourth defect and a positive limiting variance, so this applies successively on every compact region. Standard countable compact exhaustion and tightness give the corresponding local-distribution joint statement. No claim of a single compact source controlling every Schwartz tail without further input is made.

## 5. Boundary conclusions and what still cannot be inferred

The deterministic separating-support bound in the finite note proves a real boundary effect. If h_+,h_- are two fixed nonnegative smooth probes dominated by the reference source and their undeleted limiting cross covariance is c_{+-}>0, then the probability that the COMPLETE deleted outer graph disconnects their supports is at most

\[
 \frac{V_N\delta_N}{2\mathbb E[M_{h_+,N}M_{h_-,N}]},
 \tag{12}
\]

and tends to zero on a vanishing-defect branch. A Coulomb covariance gives a positive cross covariance for any such nonzero probes. Routes outside the observation window count when deciding this event. The result is not about separation by a set after those outside routes are artificially removed.

Positive Newtonian capacity is much weaker than disconnecting two fixed macroscopic supports. In particular the positive-capacity occupation laws of the preceding batch are compatible with (12). The new full field-law transfer and independence do not yet rule out those laws.

The exact finite pairing of the fresh deleted step field with its occupied-cell density is zero, but this is not a continuous pairing of the two limiting random distributions. On the Coulomb branch the field has negative Sobolev regularity, while finite Newtonian energy of the occupation measure is a negative-order energy condition, not membership in the positive-order dual required to pair continuously with H^(-s). Even independence of the two limiting laws does not allow exchanging the microscopic charge regularization and field limit. A boundary-sensitive trace or energy-topology estimate is still needed to compare actual deletion with an absorbing/Dirichlet effect.

The original main problem remains the full fixed-lattice non-Gaussian conformal scaling limit. This batch strengthens the CONSEQUENCES of a small-deletion-loss or vanishing-defect hypothesis to full local laws, not just covariance operators. It does not supply a positive lower bound on the loss, a conformal Ward identity, pure-power normalization or full-limit uniqueness.

## 6. Checks and evidence

The standalone finite checker verifies actual FK marginals and exact monotone transports, the source-martingale cost, entrywise bounds on the coupled error covariance, every signed corner in the tested source boxes, and the current-averaged cost. It also checks source changes, graph-separation lower bounds, the non-Loewner warning and the algebra of the Sobolev rate balance. It does not discretize a singular Bessel kernel and claim a continuum certificate. The all-size Sobolev and joint-law conclusions follow from (2), the heat-kernel representation, and the written cutoff proof.

No external computation service or GitHub Actions is used. Evidence is written proof, self-review and reproduced exact checks. No independent-agent, proof-assistant or literature-wide novelty claim is made.
