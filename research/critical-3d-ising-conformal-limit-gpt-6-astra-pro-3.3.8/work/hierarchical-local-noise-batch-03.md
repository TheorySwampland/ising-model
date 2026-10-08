# Conditional innovation kernels and local Gaussian noise for a whole grid hierarchy

Ising 3.3.8, batch 03. The model, original normalization and limit quantifiers are those in [the complete problem](../input/problem.md). This manuscript concerns the actual conditional laws in that model. It does not prove a critical relative gain, a limiting exponent, or uniqueness under physical dilation.

## 1. Result and the distinction between two scales

Fix a finite divisibility chain
\[
 1=r_0\mid r_1\mid\cdots\mid r_J=s,
 \qquad
 \mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),
 \qquad
 P_r=E[\cdot\mid\mathcal F_r].
 \tag{HL1}
\]
Repeated consecutive radii may be removed; \(P_1=I\). The physical source scale \(L\) is a separate positive real variable. The terminal grid is held fixed when differentiating that variable.

For any such chain, the actual spin predictors have orthogonal reverse-martingale increments
\[
 \zeta_i(x)=P_{r_i}\sigma_x-P_{r_{i+1}}\sigma_x,
 \qquad 0\le i<J.
 \tag{HL2}
\]
The following kernels retain their dependence on the actual coarsest boundary spins:
\[
 K_i^{(s)}(x,y)
 =E[\zeta_i(x)\zeta_i(y)\mid\mathcal F_s],
 \qquad
 \lambda_i^{(s)}(x)=\sum_yK_i^{(s)}(x,y).
 \tag{HL3}
\]

The first theorem proves, almost surely, that every \(K_i^{(s)}\) is positive semidefinite and entrywise nonnegative, is supported within a single \(r_{i+1}\)-cell, and that
\[
 \sum_{i=0}^{J-1}K_i^{(s)}(x,y)
 =Q_s(x,y):=\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_s),
 \qquad
 0\le\sum_i\lambda_i^{(s)}(x)\le\chi_s.
 \tag{HL4}
\]
These are conditional identities, stronger in scope than replacing the kernels by their expectations. They do not assert that a difference of two realized conditional covariance matrices is positive.

The second theorem gives a simultaneous local-noise replacement of the entire predictor hierarchy. Conditional on \(\mathcal F_s\), take independent standard normal variables \(\xi_{i,x}\), for every level and site, and set
\[
 \mathcal W_i(f)
 =P_sX_L(f)+\Gamma_L^{-1}
   \sum_{j=i}^{J-1}\sum_x
      \sqrt{\lambda_j^{(s)}(x)}\,\xi_{j,x}f(x/L),
 \qquad
 X_L(f)=\Gamma_L^{-1}\sum_x\sigma_xf(x/L).
 \tag{HL5}
\]
Here \(\Gamma_L^2=\operatorname{Var}\sum_x\psi(x/L)\sigma_x\) is the unchanged original reference variance from batch 01. In particular \(\mathcal W_J(f)=P_sX_L(f)\). The \(\lambda_j^{(s)}\) are not averaged, and the same normal variables serve every probe.

For any fixed finite family of real Schwartz probes, and bounded smooth functions of the whole hierarchy, the comparison has the uniform form
\[
 \left|E F((P_{r_i}X_L)_i)-E F((\mathcal W_i)_i)\right|
 \le
 C\|D^3F\|_\infty q^{3/2}(s/L)^{3/2}
 +C\|D^2F\|_\infty q(s/L)^2,
 \qquad q=\chi_s/\chi_{\lfloor L\rfloor},
 \tag{HL6}
\]
for \(2\le s\le\lfloor L\rfloor\). Derivative norms use the maximum over levels and the Euclidean norm on the fixed probe vector. Thus the constants do not grow with \(J\). The comparison is stable under any bounded \(\mathcal F_s\)-measurable insertion.

The colored hierarchy preceding HL5 matches all original conditional two-level covariances exactly. Spatial whitening in HL5 has the explicit positive covariance correction proved below. Thus HL5 itself is an approximation, not an exact covariance identity.

The replacement works for every \(s(L)=o(L)\), without assuming \(q\to0\). It controls the complete dependence among arbitrarily many nested observation scales inside one physical sample. It gives no comparison of the retained law at \(L\) with its law at \(2L\).

## 2. Locality, association and the conditional kernel identity

Write \(C_r(z)=rz+\{1,\ldots,r-1\}^3\). Conditional on \(\mathcal F_r\), the original spins in distinct \(r\)-cells are independent finite ferromagnetic Ising systems with the induced, possibly signed, boundary fields. The finite-union DLR justification and the arbitrary-field covariance bound were proved and source-audited in [amplitude-mechanism.md](amplitude-mechanism.md), Sections 2–3, and [cell-gaussianization.md](cell-gaussianization.md), Section 2.

For \(r\mid t\), the function \(P_r\sigma_x\) is an increasing function of the spins on the fine grid bordering the \(r\)-cell containing \(x\); when \(x\in\Sigma_r\), it is just \(\sigma_x\). This is the usual ferromagnetic boundary monotonicity, which remains valid with signed fixed boundary fields. Within one \(t\)-cell, these fine-grid spins are coordinates of an associated conditional Gibbs measure. Therefore
\[
 \operatorname{Cov}(P_r\sigma_x,P_r\sigma_y\mid\mathcal F_t)\ge0
 \quad\hbox{for all }x,y.
 \tag{HL7}
\]
If \(x,y\) lie in distinct \(t\)-cells, this covariance is zero by conditional product structure. If either lies on \(\Sigma_t\), that predictor is fixed by \(\mathcal F_t\), so the covariance is again zero.

The tower identity gives
\[
 E[\zeta_i(x)\mid\mathcal F_{r_{i+1}}]=0,
\]
\[
 K_i^{(s)}(x,y)
 =E\!\left[
  \operatorname{Cov}(P_{r_i}\sigma_x,P_{r_i}\sigma_y
                    \mid\mathcal F_{r_{i+1}})
       \,\middle|\,\mathcal F_s\right].
 \tag{HL8}
\]
Taking conditional expectation in HL7 proves entrywise nonnegativity and the stated support. Positive semidefiniteness follows either from HL3 or from conditional expectation of a covariance matrix.

For \(i<j\), the variable \(\zeta_j(y)\) is \(\mathcal F_{r_{i+1}}\)-measurable. Thus
\[
 E[\zeta_i(x)\zeta_j(y)\mid\mathcal F_s]=0.
 \tag{HL9}
\]
The sum of the increments is \(\sigma_x-P_s\sigma_x\), so expansion and HL9 prove the kernel equality in HL4. These arguments may first be carried out for a finite collection of sites. There are countably many sites and finitely many levels; a common almost-sure version therefore suffices for all the displayed kernel identities.

Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3), gives
\[
 0\le Q_s(x,y)\le G(x-y)
\]
within one \(s\)-cell, and the kernel is zero between distinct cells. Hence
\[
 \sum_yQ_s(x,y)\le\chi_s.
 \tag{HL10}
\]
The support range in the infinity norm is at most \(s-2\); using \(\chi_s\) avoids floor exceptions. Combining HL4, positivity and HL10 gives the row budget. No estimate on a critical exponent enters this step.

## 3. Abstract Hilbert-space weights and the exact covariance charge

Let \(H\) be a real separable Hilbert space and \(v_x\in H\) deterministic weights. Initially take finite support. The applications below extend by the indicated square-summability and moment bounds. Put
\[
 X=\sum_xv_x\sigma_x,\qquad
 a_C=\chi_s\sum_{x\in C}\|v_x\|_H^2,\qquad
 A=\sum_Ca_C,\qquad S=\sum_Ca_C^{3/2}.
 \tag{HL11}
\]
For each \(i\), construct a centered Gaussian site field \(g_i\), with covariance \(K_i^{(s)}\), conditionally independent over the levels given \(\mathcal F_s\). Finite-cell square roots give measurable versions. The colored hierarchy is
\[
 \mathcal Z_i=P_sX+\sum_{j=i}^{J-1}\sum_xv_xg_j(x).
 \tag{HL12}
\]
By HL9, this hierarchy has exactly the conditional mean and every two-level covariance of \((P_{r_i}X)_i\). The Gaussian increments are independent conditional on \(\mathcal F_s\); the original increments are only orthogonal and are not claimed independent.

Define the matrix
\[
 D_i=\operatorname{diag}\lambda_i^{(s)}-K_i^{(s)}.
\]
Its quadratic form is
\[
 \sum_{x,y}b_xD_i(x,y)b_y
  =\frac12\sum_{x,y}K_i^{(s)}(x,y)(b_x-b_y)^2\ge0.
 \tag{HL13}
\]
Take centered Gaussian fields \(h_i\) with covariance \(D_i\), independent of all \(g_j\), and independent between levels, conditional on \(\mathcal F_s\). Then \(g_i+h_i\) has diagonal covariance \(\operatorname{diag}\lambda_i^{(s)}\). This realizes the local independent normal noises in HL5 by a coupling.

For the weighted increment \(H_i=\sum_xv_xh_i(x)\), its total conditional second-moment charge is exactly
\[
 \mathscr D(v,\mathcal R)
 :=\sum_iE[\|H_i\|_H^2\mid\mathcal F_s]
 =\frac12\sum_i\sum_{x,y}
    K_i^{(s)}(x,y)\|v_x-v_y\|_H^2.
 \tag{HL14}
\]
It is a positive, random, original-model quantity. In particular it can be bounded before averaging and without summing one common worst-case error separately over the levels.

The reversed partial sums \(\sum_{j=i}^{J-1}H_j\) form a Hilbert-valued Gaussian martingale conditional on \(\mathcal F_s\). The \(L^2\) maximal inequality gives
\[
 E\!\left[\max_i
   \left\|\mathcal W_i-\mathcal Z_i\right\|_H^2
         \,\middle|\,\mathcal F_s\right]
 \le4\mathscr D(v,\mathcal R).
 \tag{HL15}
\]
Let \(E_J=H^{J+1}\) with its maximum norm. The linear term in Taylor's formula for \(F(\mathcal Z+\mathcal W-\mathcal Z)\) has zero conditional expectation given \(\mathcal F_s,\mathcal Z\). Consequently
\[
 \left|E[F(\mathcal W)-F(\mathcal Z)\mid\mathcal F_s]\right|
 \le2\|D^2F\|_\infty\mathscr D(v,\mathcal R).
 \tag{HL16}
\]
This proof uses independence of the added noises from the entire colored hierarchy, not just pairwise orthogonality.

For a bounded \(\mathcal F_s\)-measurable \(B\), multiplication by \(B\) gives the same estimate with the factor \(\|B\|_\infty\). A bounded insertion measurable only on a finer grid is not covered by this argument.

## 4. Why the hierarchy Gaussianization also has no level count

The accompanying [hierarchy theorem](hierarchy-gaussianization-batch-03.md) supplies the first term in HL6. The key proof is included here to specify exactly what is used.

Condition on \(\mathcal F_s\). In each \(s\)-cell \(C\), let
\[
 U_C=\sum_{x\in C}v_x(\sigma_x-P_s\sigma_x).
\]
The finite-vector Schur bound at every real signed tilt gives
\[
 E[e^{\langle h,U_C\rangle_H}\mid\mathcal F_s]
 \le\exp\!\left(
  \frac{\chi_s}{2}\sum_{x\in C}\langle h,v_x\rangle_H^2\right).
 \tag{HL17}
\]
As in the Hilbert moment proof of batch 02, an auxiliary Gaussian integration gives
\(E[\|U_C\|_H^p\mid\mathcal F_s]\le C_pa_C^{p/2}\)
for every fixed \(p\ge1\). It does not give sharp Gaussian coefficients by comparison of moment-generating functions.

The path of conditional expectations of \(U_C\) as the fine grid is successively revealed is a Hilbert-valued martingale ending at \(U_C\). Conditional Doob inequalities give, for \(p>1\),
\[
 E\!\left[
   \max_i\|E[U_C\mid\mathcal F_{r_i}]\|_H^p
     \,\middle|\,\mathcal F_s\right]
 \le C_pa_C^{p/2}.
 \tag{HL18}
\]
Here the conditional expectations are taken under the fixed coarse boundary. Local DLR and the tower property identify them with the cell contribution to \(P_{r_i}X-P_sX\). Distinct coarse cells give independent paths.

The matching centered Gaussian path in a cell has orthogonal, hence independent, level increments. Its endpoint covariance equals that of \(U_C\), whose trace is at most \(a_C\). Gaussian Hilbert moments and the same maximal inequality therefore prove HL18 for that path as well.

A conditional Lindeberg replacement of each whole cell path cancels its constant, linear and quadratic Taylor terms. The cubic remainder is at most a universal constant times \(\|D^3F\|_\infty a_C^{3/2}\). Summing over cells gives
\[
 |E[F((P_{r_i}X)_i)-F(\mathcal Z)\mid\mathcal F_s]|
 \le C\|D^3F\|_\infty S.
 \tag{HL19}
\]
The finite-dimensional vector of levels may grow, because the derivative norm is taken in \(E_J\) and HL18 already controls its maximum norm. A coordinatewise union bound or a sum of single-level replacement errors would lose this property.

Equations HL16 and HL19 give the abstract theorem. The proof uses no sign restriction on the weights \(v_x\). Positive association is used for the site kernels before they are paired with those weights.

## 5. Smooth sources, distributions and physical scale paths

For a fixed finite family of real Schwartz functions, take
\[
 v_x=\Gamma_L^{-1}(f_1(x/L),\ldots,f_m(x/L)).
\]
The original variance comparison \(\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}\), lattice Schwartz sums, and the cell volume give
\[
 A\le Cq,\qquad
 \max_Ca_C\le Cq(s/L)^3,\qquad
 S\le A\sqrt{\max_Ca_C}
       \le Cq^{3/2}(s/L)^{3/2}.
 \tag{HL20}
\]
Whenever \(K_i^{(s)}(x,y)\ne0\), the sites are within one \(r_{i+1}\)-cell and hence within distance \(Cs\). The mean value theorem, a decaying Schwartz envelope for the gradients, and HL4–HL10 yield
\[
 \mathscr D(v,\mathcal R)
 \le C\frac{\chi_sL^3}{\Gamma_L^2}(s/L)^2
 \le Cq(s/L)^2
 \quad\hbox{almost surely}.
 \tag{HL21}
\]
For example, along a segment of length at most \(Cs/L\le C\), any fixed polynomial decay envelope at its endpoints is comparable up to a constant. Summing that envelope over \(x\) costs \(CL^3\). It is the sum of all kernels in HL4, not \(J\chi_s\), that appears. This proves HL6.

There is also a whole-distribution version. Fix \(h>5/2\) and
\[
 \rho(u)=(1+|u|^2)^{-2},\qquad
 \|T\|_{\mathcal H_h}=\|\rho T\|_{H^{-h}(\mathbb R^3)}.
\]
Use \(v_x=\Gamma_L^{-1}\rho(x/L)\delta_{x/L}\) in \(H^{-h}\). The Fourier estimate
\[
 \|\delta_u-\delta_v\|_{H^{-h}}^2
 \le |u-v|^2\int_{\mathbb R^3}
      |k|^2(1+|k|^2)^{-h}\,dk
\]
has a finite constant precisely in the stated range. Together with the derivative and decay of \(\rho\), it gives HL20–HL21 for these weights. Thus the same maximum-over-levels comparison holds for \(C_b^3\) functionals of the entire hierarchy in \(\mathcal H_h\). The weaker threshold \(h>3/2\) suffices for the colored theorem, but is not silently substituted in this Lipschitz spatial-whitening estimate.

For a fixed interval \(I=[0,\log b]\), \(b>1\), and fixed integer \(K\ge0\), one may instead take
\[
 H=H^{K+1}(I;\mathbb R^m),\qquad
 v_x(t)=\Gamma_{Re^t}^{-1}
       (f_1(x/(Re^t)),\ldots,f_m(x/(Re^t))).
 \tag{HL22}
\]
The normalization jets and spatial-gradient bounds were proved in [the physical path corollary](cell-scale-path-corollary.md), Sections 2–4. They give HL20–HL21 with \(L\) replaced by \(R\) and \(q=\chi_s/\chi_{\lfloor R\rfloor}\). Sobolev embedding then controls every fixed physical-time derivative through order \(K\), simultaneously over all hierarchy levels. All \(r_i\) and all conditional Gaussian variables are held fixed on that interval.

For compactly supported weights the constructions are finite sums. For Schwartz weights, the Hilbert square sums and the conditional moment bounds give the limits of the sums over coarse cells. The conditional means converge in \(L^p\); maximal bounds make this passage uniform over the finite hierarchy. In the distribution version, the original pairing bound and the Gaussian row budget give the required weighted-Hilbert moments. No bounded Hilbert ball is declared compact in itself. If tightness is needed, use the stronger-weight/weaker-Sobolev compact embedding already proved in batch 02.

For a fixed-degree product of probe values at any chosen levels, Taylor's formula has polynomially growing derivatives. Conditional maximal moments of the independent centered paths, and annealed Jensen/Doob moments of the common \(P_sX\), justify the same two error orders. The number of factors and the fixed probe seminorms enter the constant; the number of unused hierarchy levels does not.

More explicitly, in each Lindeberg background use the product of the reveal filtrations of its original cell paths and its independent Gaussian cell paths. Their sum is a Hilbert martingale in the reversed level order. The centered terminal directional subgaussian proxies add, with total trace at most \(A\). The Hilbert moment bound followed by Doob therefore controls every fixed maximal moment of that background uniformly in \(J\). For the whitening coupling the same reasoning applies to the added Gaussian increments, with total trace \(\mathscr D\). Conditional independence supplies the Taylor cancellations; annealed Jensen controls the common \(P_sX\) when the derivatives grow polynomially. This proves the claimed moment extension without assuming a uniform conditional bound on the random predictor itself.

## 6. Coarsening consistency and the exact annealed mass account

Within a fixed terminal grid, forget any subset of intermediate levels. Each increment on the shortened chain is a sum of the omitted consecutive original increments. By HL9,
\[
 K_{r,t}^{(s)}
 =\sum_{\{i:\,r\le r_i<r_{i+1}\le t\}}K_i^{(s)}
 \quad\hbox{for two retained levels }r\mid t.
 \tag{HL23}
\]
The corresponding \(\lambda\)'s add exactly. Sums of the independent Gaussian increments consequently give the same colored and white laws on the retained levels as the construction on the shortened chain. This is a precise consistency statement; it does not compare two incomparable grids, or two constructions conditioned on different terminal grids.

Let \(m_r\) be the original deterministic contact mass from [curvature-batch-02.md](curvature-batch-02.md), Section 7. Averaging HL8 gives exactly that manuscript's innovation kernel. Periodicity and subdivision of an \(s\)-cell then give
\[
 \frac1{s^3}\sum_{x\in C_s(0)}
     E\,\lambda_i^{(s)}(x)=m_{r_{i+1}}-m_{r_i},
 \qquad
 \sum_i(m_{r_{i+1}}-m_{r_i})=m_s,
 \quad m_1=0.
 \tag{HL24}
\]
The conditional kernels need not be translation invariant. Translation invariance is used only after taking the actual original-state expectation. Equation HL24 records the mean of the random local intensities; it does not replace the intensities by those means.

The retained finer information is the exact radius-sensitive charge HL14. Bounding every increment separately by \(\chi_{r_{i+1}}\) and summing would erase both HL4 and HL24. The proved estimate charges the spatial replacement only once to the total conditional covariance.

## 7. Research boundary, failed shortcuts and verification

On a physical dyadic scale \(L_j=2^j\), choose a dyadically rounded \(s_j\asymp L_j/(1+j)\), and include every dyadic divisor from \(1\) to \(s_j\). The hierarchy then has order \(j\) levels, while HL6 still has the summable upper bounds \(C(1+j)^{-3/2}\) and \(C(1+j)^{-2}\). The absence of a level-count loss is useful here: summing a separate static estimate over those levels would not give the same conclusion.

The approximating hierarchy remains a mixture determined by the actual coarse boundary. The quantities \(P_sX\), every \(\lambda_i^{(s)}\), and their joint dependence still vary with the physical scale. Conditional Gaussian independence of the level increments is not unconditional independence, and is not independence of the original Ising increments.

A tempting stronger formula would subtract two realized conditional covariances, \(Q_t-Q_r\), and call that a covariance. The correct identity is
\[
 \operatorname{Cov}(P_r\sigma_x,P_r\sigma_y\mid\mathcal F_t)
 =Q_t(x,y)-E[Q_r(x,y)\mid\mathcal F_t].
 \tag{HL25}
\]
The intervening conditional expectation is indispensable. This distinction also prevents the introduction of an unjustified independent Gaussian noise between two differently conditioned original grid laws.

There is a direct obstruction in the prescribed critical cubic model itself. Let \(x=(1,1,1)\) in \(C_4(0)=\{1,2,3\}^3\). Fix its 54 external nearest-neighbor boundary sites to plus, and fix the three internal fine-grid sites \((2,1,1),(1,2,1),(1,1,2)\) to minus. These are 57 distinct prescribed spins. Conditional on \(\mathcal F_2\), the cell containing \(x\) is a single site with three plus and three minus neighbors, so \(P_2\sigma_x=0\) and \(Q_2(x,x)=1\). Conditional on \(\mathcal F_4\), the same site belongs to a finite box with all-plus boundary; its mean \(m_x^+\) is strictly positive. Thus on this event
\[
 Q_4(x,x)-Q_2(x,x)=-(m_x^+)^2<0.
 \tag{HL26}
\]
Strict positivity follows, for example, from ferromagnetic monotonicity in the nonnegative boundary fields and the positive field on this corner site. Finite energy in the original nearest-neighbor Gibbs state assigns this event probability at least \(p_*^{57}>0\), where \(p_*=(1+e^{12\beta_c})^{-1}\). The bound follows by revealing the 57 prescribed spins successively and using the uniform one-site conditional bound; averaging over the unrevealed sites preserves it. No change in coupling, temperature, state, lattice or source is made. This refutes the proposed realized-kernel positivity, not the averaged identity HL25 or the target continuum field.

The construction leaves open a quantitative critical lower bound on \(m_{2r}-m_r\), comparison of \(m_r\) with the physical susceptibility, and the weighted physical curvature estimate identified in batches 01–02. It proves none of the missing fixed-power, full-sequence, non-Gaussian or complete conformal claims.

A targeted [exact nine-spin path check](../check/check_hierarchical_local_noise.py), with [its result](../check/hierarchical-local-noise-result.json), passed 5,079 exact rational assertions on 512 spin states and four coarse boundary patterns. It checks the conditional tower, support, signs, orthogonality and covariance bookkeeping of HL3–HL25, and the path analogue \(Q_4(1,1)-Q_2(1,1)=-225/1681\). The path has \(\tanh J=1/3\) and is not a numerical substitute for the critical cubic model. The analytic proof, including the actual-cubic event HL26, is the reason the stated model conclusions apply. No Gaussian sampling or asymptotic simulation was used.

The double-positive annealed kernel and contact-mass antecedent are credited to the batch-02 curvature branch. The no-level-count colored hierarchy is credited to the batch-03 source-response branch. The new conditional-kernel, simultaneous spatial-whitening, whole-distribution and coarsening arguments here are root's contribution. A separate full nonauthor review is required before adoption.

