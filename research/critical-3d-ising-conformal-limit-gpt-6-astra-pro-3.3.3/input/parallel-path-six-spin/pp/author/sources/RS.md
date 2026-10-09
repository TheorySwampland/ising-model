# Regression signs and the remaining full-target fourth moment

Ising 3.3.3, 2026-10-09 UTC. Author /root/new_unit_intake. This is a frozen exploratory checkpoint, not an adopted theorem or an independent review. Root supplied the question and source/scope coordination only. No old source, repository file, remote object or other unit is modified. The original problem remains OPEN.

The new point is a precise separation of three routes. Actual ferromagnetic monotonicity does apply to nonlinear conditional means. A covariance inverse-M property, if established for the actual critical marginals, would additionally pay the positive omitted-source linear predictor uniformly in every observer and finite strength. That property cannot be replaced by a claim that all signed Ising linear forms have an own-variance Gaussian bound: the latter already fails in an exact zero-field two-spin ferromagnet whose covariance inverse is an M-matrix. None of this proves a counterexample or a sign theorem for the original critical cubic covariance.

## 1. The actual quantity and the existing paid frontiers

Keep FUI/BW/NQ's original state, w_R, X=sum w_R sigma, V=EX², lambda=(G*w_R)_0, q=w_R/lambda and S=sqrt(q) sigma. For deterministic I, Z_I=sqrt(t)S_I+N_I is the original noisy record at finite t. The positive omitted target is X_o=sum_{I^c}w_R sigma. Its projection onto the closed linear output span is

\[
D=P_{\mathrm{lin}(Z_I)}X_o=L^{\rm full}-L^{\rm in},\qquad ED^2\le r_I V,\quad r_I=EX_o^2/V.
\tag{RS1}
\]

FUI pays `ED⁴/V²≤16 r_I²(1+t)log(e(1+t))`; BW pays the same interface with `(1+t)` replaced by `max(1,B_I/c_beta)`, B_I the original spin row sum. Own114 FWQ independently states the identical spatial moment bound and keeps the unrestricted near-complete question open. Their exact original objects and completed reviews are retained inputs. This checkpoint does not re-prove them or create a new review vote.

The task is to pay ED⁴/V² uniformly from r_I→0 alone, with all finite strengths and arbitrary deterministic finite/countable I, before invoking the old same-SQ collapse posterior theorem. Neither the required uniform constant nor the stipulated collapse branch is assumed established.

## 2. What actual monotonicity supplies

In a finite free ferromagnetic Ising model, conditioning on a realized Gaussian output z only adds real fields h_i=sqrt(tq_i) z_i: the quadratic spin likelihood term is constant because sigma_i²=1. For any nonnegative linear target Y=sum c_x sigma_x,

\[
\partial_{z_i}E[Y\mid Z=z]
=\sqrt{tq_i}\sum_x c_x\operatorname{Cov}_{h}(\sigma_x,\sigma_i)\ge0.
\tag{RS2}
\]

Here FKG holds also for real fields of mixed signs. The same conclusion follows for finite output/target marginals of the prescribed free-state limit, by passage of the finite likelihood reweighting. This is genuine monotonicity of the nonlinear posterior mean in each observed coordinate.

It is not a proof about the sign of the least-squares coefficients. Such a coefficient is a covariance with a linear residual after projecting that output on the other outputs; that residual is not a coordinatewise increasing function merely because the outputs are positively associated. Thus the direct FKG application stops precisely at this residual. No assertion that negative coefficients occur in the critical model follows from this failure of the argument.

## 3. The precise inverse-M condition that would suffice

Let G be the positive definite covariance matrix of a finite collection of zero-mean spins, and let M mean a symmetric positive definite matrix with nonpositive off-diagonal entries. Consider the additional hypothesis

\[
G^{-1}\text{ is an M-matrix for every finite marginal of the actual state.}
\tag{RS3, unpaid}
\]

For clarity, this is a hypothesis about the Ising covariance, not the Ising interaction matrix and not a deduction from the Gaussian characterization of MTP2. Finite cubic marginals are nonsingular by the already paid checkerboard covariance floor; nonsingularity alone supplies no off-diagonal signs.

Here is the complete covariance algebra implication. For a finite union of observation and target sites assume its covariance inverse has the sign in RS3. Introduce a fictitious centered Gaussian vector with exactly that covariance only as a matrix device. Adjoin observations Z=A sigma+N, where A has one nonnegative entry in each row at its observed site and N has independent unit variances. Its block precision is

\[
\begin{pmatrix}G^{-1}+A^{\mathsf T}A&-A^{\mathsf T}\\-A&\mathrm{Id}\end{pmatrix}.
\tag{RS4}
\]

A^T A is diagonal, so this precision has nonpositive off-diagonal entries. Every principal block is a positive definite M-matrix, whose inverse is entrywise nonnegative: write it as s Id−B with B≥0 and spectral radius(B)<s, then expand its inverse in a convergent nonnegative geometric series. Its Schur complements again have nonpositive off-diagonal entries, because the subtracted product has two nonpositive cross blocks and a nonnegative middle inverse. They are positive definite by the usual quadratic minimization characterization. Therefore every marginal precision also has the M sign.

Apply this to the marginal containing one target spin and Z. In a covariance matrix C with inverse J, the regression coefficient row of coordinate 0 on the others is −J_{00}^{−1}J_{0,-0}; it is nonnegative under this sign condition. Least-squares coefficients depend only on covariance, so these are exactly the coefficients in the original Ising/noise law, not only in the auxiliary Gaussian calculation. Summing target coordinates with nonnegative c_x preserves nonnegativity. This proves that RS3 implies nonnegative physical-output regression coefficients for every positive linear target and every finite observation precision, including the original q calibration.

Conversely, fix a finite marginal G and a site j. Observe the remaining spins through Z_i=sqrt(tq_i) sigma_i+N_i with fixed q_i>0 and target sigma_j. Rescale the outputs by positive sqrt(tq_i). The coefficients' signs are unchanged, and as t→infinity their coefficient vector converges to G_{-j,-j}^{−1}G_{-j,j}. If all these coefficients were nonnegative for every finite t and every j, the block inverse formula gives (G^{-1})_{ij}≤0 for i≠j. Thus the all-target/all-strength sign property is essentially the same unpaid covariance sign assertion; adding independent noise does not remove the obligation when all finite strengths are required. This uses a coefficient limit, not a t=infinity observation theorem.

## 4. Why that sign would actually pay the original positive-source gap

Assume RS3 for the actual state, solely for this conditional implication. For finite I and a finite nonnegative target, write its actual linear projection as D=a·sigma+c·N. Nonnegative output coefficients and positive observation scalings imply a≥0 and c≥0. The old zero-field Lebowitz fourth-cumulant inequality with repeated labels included then gives κ4(a·sigma)≤0. The independent Gaussian summand has zero fourth cumulant. Therefore

\[
ED^4\le3(ED^2)^2\le3(EX_o^2)^2,
\qquad ED^4/V^2\le3r_I^2.
\tag{RS5, conditional on RS3}
\]

For the full Gaussian omitted source at fixed R and finite I, its nonnegative summable truncations converge uniformly over spins, hence their covariance vectors and finite-dimensional regression coefficients converge. This passes RS5. For countable deterministic I, project the fixed completed X_o onto increasing finite subsets of its output coordinates. The projections converge in L² to D; a subsequence converges almost surely, and Fatou passes the common fourth-moment bound. The target X_o remains the complement of the final I throughout this approximation; it is not silently replaced by the complement of each finite subset. This avoids a source-law change. No infinite matrix inversion is used.

With the already paid E(Lin)^4≤16 ell_*² V², the same centered-square algebra gives

\[
\frac{\|[(L^{\rm full})^2-p^{\rm full}]-[(L^{\rm in})^2-p^{\rm in}]\|_2^2}{V^2}
\le32\sqrt3\,\ell_* r_I+6r_I^2.
\tag{RS6, conditional}
\]

Adding old NQ on its unchanged stipulated SQ branch would bound the full-target error by `2a_R(epsilon_R)+64 sqrt(3) ell_* epsilon_R+12 epsilon_R²`, uniformly over all deterministic I with r_I≤epsilon_R and all finite t. RS3 is not paid, so this conclusion is not adopted. It identifies the substantive sign input required; it is not an unconditional new all-strength result.

## 5. Exact signed-target obstruction even with inverse-M covariance

Take the genuine two-site zero-field ferromagnetic Ising law proportional to exp(J sigma_1 sigma_2), J=atanh(1/2)>0. Write g=tanh J=1/2 and Y=sigma_1−sigma_2. Then P(Y=2)=P(Y=−2)=1/8 and P(Y=0)=3/4. Directly,

\[
EY^2=1,\qquad EY^4=4,\qquad\kappa_4(Y)=1>0,
\quad G^{-1}=\tfrac43\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.
\tag{RS7}
\]

Thus this covariance inverse is an M-matrix while Y cannot obey `Ee^{zY}≤exp(z² Var(Y)/2)` for all real z: the second Taylor coefficients agree but the fourth coefficient of the left side is strictly larger. The example is zero-field and pairwise ferromagnetic, not merely an arbitrary MTP2 table.

The obstruction survives the actual Gaussian regression, without any law substitution. Observe Z_i=sqrt(s) sigma_i+N_i, s>0. The antisymmetric covariance eigenvalue is 1−g. The best linear predictor of Y is

\[
L_s=c_s(Z_1-Z_2)=k_sY+c_s(N_1-N_2),\qquad
c_s=\frac{\sqrt s(1-g)}{1+s(1-g)},\quad
k_s=\frac{s(1-g)}{1+s(1-g)}.
\tag{RS8}
\]

Its cumulant is exactly κ4(L_s)=k_s^4 κ4(Y)>0 for every finite s>0. With equal positive source weights w on this finite graph, its analogous original calibration is lambda=w(1+g), q=1/(1+g), and s=tq; the same conclusion holds in that physical normalization. The signed target wY has |b_i|≤w, but it is not the nonnegative omitted source required by RS5. This explains why a sign proof for positive sources, if available, would not automatically settle every signed target via an own-variance MGF.

For general g∈(0,1), EY²=2(1−g), EY⁴=8(1−g), so its fourth/variance-squared ratio is 2/(1−g), unbounded as J increases. This only excludes a universal coupling-independent signed fourth-moment constant over all finite ferromagnets. It says nothing adverse about a constant at fixed beta_c on the homogeneous cubic lattice. The two-site graph is not a critical cubic marginal and is not an averaged source counterexample.

## 6. Primary scope, failed routes and frontier

The limited primary search retained the old cycle proof of Lauritzen–Uhler–Zwiernik v1 §5.2, which uses a two-separator affine conditional mean. No new critical cubic inverse-M theorem was located or adopted. Its general MTP2 warning is not upgraded to a zero-field cubic counterexample. The current v3 PDF and Wermuth–Marchetti hollow-tree paper were read only in the exact ranges recorded separately. Gaussian MTP2 equivalence is never applied directly to a binary spin covariance; nonlinear monotonicity RS2 is kept distinct from least-squares signs.

The already frozen FWQ114 intake checks its identical row-budget mechanism and its sufficient cube threshold. Repeating that row estimate is not a new solution. The present conditional implication genuinely removes that cost only if RS3 is established, which this checkpoint has not done. Exploratory thoughts about nonlinear odd terms on vertices of degree at least three produced no completed counterexample or general sign proof and are not results. No search failure is a theorem of nonexistence.

Strongest proved here: the exact finite-model signed obstruction, the finite covariance equivalence/implication, and the conditional positive-source fourth-moment consequence with its correct full-source/countable passage. Strongest paid original-model result remains FUI/BW/FWQ and the separately reviewed SX extension under their stated budgets. The missing original input is a proof of RS3, a direct positive-source projection fourth-moment estimate that bypasses it, or another actual variance-relative bound uniform in I and t. No original non-Gaussian amplitude, conformal limit or unrestricted signed extension is claimed.

This checkpoint has not received a new independent review. Zero mathematical programs, symbolic scans, enumerations or received helpers were executed. All displayed finite-model calculations are manual algebra; only self-authored source-copy/identity and terminal-freeze metadata run through uv. Exact old-source identities and the bounded external-query/read ledger accompany this packet.
