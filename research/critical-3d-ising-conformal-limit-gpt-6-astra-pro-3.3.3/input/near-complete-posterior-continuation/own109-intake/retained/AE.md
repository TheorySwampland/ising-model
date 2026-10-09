# The actual raw even posterior as a centered quadratic linear prediction

Ising 3.3.3. AE-v1, 2026-10-09 UTC. Author: foundation_audit. Author candidate requiring complete independent nonauthor review. Root assigned the research question and provided current-source navigation; root supplied no construction or repair in this proof. The older UT all-strength odd theorem and the older AH centered-Hessian theorem are inputs, not new conclusions of this note. All earlier frozen objects remain unchanged.

The new conclusion concerns the actual complete bulk Gaussian record and the original full Gaussian spin source. On the already specified SQ branch with Binder defect tending to zero, its raw even posterior is uniformly over all finite strengths approximated in normalized L2 by the centered square of the actual best linear source predictor. Its energy is consequently twice the squared linear explained-variance fraction, up to an error tending uniformly to zero. This is a nonvanishing quadratic description, not an even-information upper bound tending to zero. Conditional projection to a legitimate allocation quotient is retained explicitly.

## 1. Original experiment, paid inputs and precise claim

Use the original critical zero-field nearest-neighbor free Ising state on Z^3. At every fixed real R>=1 put
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 F_x=EX\sigma_x,\quad\lambda=F_0,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
 \tag{AE1}
\]
Every sum uses the full prescribed source. Write nu_x=w_x/lambda, S_x=sqrt(nu_x)sigma_x and u_x=sqrt(lambda w_x), so X=u dot S and u is in ell2. The original spin-covariance operator and its source vector are
\[
 K=D_{\sqrt\nu}G D_{\sqrt\nu},\qquad d=Ku,
 \qquad 0\preceq K\preceq I,\qquad
 Ku\le u\ \hbox{entrywise},\qquad V=\langle u,Ku\rangle.
 \tag{AE2}
\]
Here and below I in operator formulas denotes the identity. WS4--5 give, for all these real radii,
\[
 w_x\lambda\le F_x\le\lambda,\qquad
 \lambda\sum_xw_x^2\le V\le\lambda W,\qquad
 1\le\ell_R:=\lambda W/V\le\ell_*<\infty.
 \tag{AE3}
\]
The last constant is numerical by lattice Gaussian sums. Positivity of K and weighted Schur with sqrt(nu) give its norm bound. These are the existing WS/PAT calibrations, not new decay or exponent assumptions.

At a finite strength t>=0 the actual complete record is the countable coordinate family
\[
 Z_t=\sqrt t\,S+N,
 \quad\mu_t=E[X\mid Z_t],\quad P_t=E\mu_t^2,
 \quad H_t=\operatorname{Var}(X\mid Z_t)-V,
 \quad Q_t=E[X^2\mid Z_t]-V.
 \tag{AE4}
\]
The noises are independent standard Gaussians independent of the original spins. They are not an ell2 random vector. All linear series below are defined in L2. Define the actual best linear predictor and its explained variance by
\[
 b_t=(I+tK)^{-1}Ku,\qquad
 \mathcal L_t=\sqrt t\,b_t\cdot Z_t
       =t b_t\cdot S+\sqrt t\,b_t\cdot N,\qquad
 p_t=E\mathcal L_t^2=t\langle d,(I+tK)^{-1}d\rangle.
 \tag{AE5}
\]
This is the projection of X on the closed span of the actual coordinate outputs. In particular 0<=p_t<=P_t<=V. No independent Gaussian spin field has been substituted in AE5.

Fix the same SQ list and the same specified branch with delta_R to zero used in UT and AH. UT1 records that list's normalized covariance envelope, infrared bound and full-source calibrations. No new subsequence or existence of such a branch is asserted here. The paid old inputs, specialized to this source and full bulk, are
\[
 n_R:=\sup_{0\le t<\infty}\frac{E|\mu_t-\mathcal L_t|^2}{V}\longrightarrow0
 \quad\hbox{(UT5)},\qquad
 h_R:=\sup_{0\le t<\infty}\frac{\operatorname{Var}(H_t)}{V^2}\longrightarrow0
 \quad\hbox{(AH18)}.
 \tag{AE6}
\]
The exact old decomposition, including its centering, is
\[
 Q_t=(\mu_t^2-P_t)+(H_t+P_t),\qquad EH_t=-P_t.
 \tag{AE7}
\]
The new quantitative comparison at every radius is
\[
 \boxed{\quad
 a_R:=\sup_{0\le t<\infty}
 \frac{E|Q_t-(\mathcal L_t^2-p_t)|^2}{V^2}
 \le 2h_R+C_{\ell_*}\sqrt{n_R}.
 \quad}\tag{AE8}
\]
Thus a_R tends to zero on that branch. A further consequence proved below is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 \left|\frac{EQ_t^2}{V^2}-2\left(\frac{p_t}{V}\right)^2\right|
 \longrightarrow0 .\quad}
 \tag{AE9}
\]
Both are suprema of deterministic expected errors; neither is an expectation of a pathwise supremum. They allow a deterministic finite t depending on R, without defining a channel at infinite strength. The all-strength assertions concern the complete bulk record, not arbitrary partial windows, planes or general operator-normalized weights.

## 2. Uniform moments of the actual predictor at all strengths

The finite arbitrary-real-field DSS covariance ceiling, used with its precise scope in RH6--7, is
\(0\le\operatorname{Cov}_h(\sigma_x,\sigma_y)\le G_{xy}\).
For a signed finitely supported vector a, this gives
\[
 \operatorname{Var}_h(a\cdot S)
 \le |a|^T K|a|\le\|a\|^2,
 \qquad \operatorname{Var}_h X\le V.
 \tag{AE10}
\]
The second inequality uses the nonnegative original source. Integrating the second derivative of the tilted log moment generating function gives, in the original zero-field law,
\[
 E e^{z a\cdot S}\le e^{z^2\|a\|^2/2},\qquad
 E e^{zX}\le e^{z^2V/2},\qquad z\in\mathbb R.
 \tag{AE11}
\]
These variables have mean zero. For finite coefficients and fields one first passes genuine finite free boxes to the original state. The nonnegative source inequality passes by its deterministic summable tail. For any a in ell2, the physical coefficients sqrt(nu_x)a_x are absolutely summable: their absolute sum is at most ||a|| sqrt(sum nu). Thus a dot S is bounded at this fixed radius, and finite coefficient truncation extends AE11 by bounded convergence. This does not introduce an infinite external field in an unproved posterior calculation. We use no false Loewner claim Cov_h(S)<=K; AE10 is an absolute-vector bound followed by ||K||<=1.

Jensen applied to the actual conditional expectation shows that mu_t is centered subGaussian with proxy V at every t. For the predictor in AE5, the signal and noise terms are independent, so AE11 gives the proxy
\[
 (t^2+t)\|b_t\|^2\le\|u\|^2=\lambda W\le\ell_*V.
 \tag{AE12}
\]
Indeed the spectral multiplier of the left side relative to u is
\[
 \frac{t(t+1)k^2}{(1+tk)^2}\le1\qquad(0\le k\le1,t\ge0),
\]
because the denominator minus the numerator is 1+t k(2-k)>=1. This calculation uses the full-bulk vector d=Ku, rather than an arbitrary partial-observer coefficient. Zero eigenvalues require no inversion of K. The independent Gaussian series b_t dot N is defined by its ell2 coefficients.

Integrating the subGaussian tail proves, for every fixed positive integer j,
\[
 \sup_{R\ge1,\ 0\le t<\infty}
 E\left(\frac{|\mu_t|+|\mathcal L_t|}{\sqrt V}\right)^{2j}
 \le C_{j,\ell_*},\qquad
 E|X/\sqrt V|^{2j}\le C_j.
 \tag{AE13}
\]
Only j=2,3 is needed. This is a moment estimate in the original physical output law, including arbitrarily large finite strengths.

## 3. Paying the square, rather than inferring it from L2 alone

Set e_t=mu_t-mathcal L_t and A_t=|mu_t|+|mathcal L_t|. Since |e_t| and |mu_t+mathcal L_t| are each at most A_t, Cauchy--Schwarz and AE13 give
\[
 \begin{aligned}
 E|\mu_t^2-\mathcal L_t^2|^2
 &=E[e_t^2(\mu_t+\mathcal L_t)^2]\\
 &\le (Ee_t^2)^{1/2}
       \{E[e_t^2(\mu_t+\mathcal L_t)^4]\}^{1/2}\\
 &\le (Ee_t^2)^{1/2}(EA_t^6)^{1/2}
 \le C_{\ell_*}V^2\sqrt{n_R}.
 \end{aligned}\tag{AE14}
\]
Centering is an orthogonal contraction in L2. Hence the same upper bound applies to the squared norm of
\((\mu_t^2-P_t)-(\mathcal L_t^2-p_t)\).
Combining this with AE7 and the elementary two-term square inequality proves AE8. In particular the former RG warning is respected: an L2 estimate for mu_t-mathcal L_t alone would not give this squared-error statement for their squares. The uniform sixth moment in AE13 is the additional payment.

## 4. The centered quadratic has the Gaussian fourth-moment calibration

It remains to show
\[
 c_R:=\sup_{0\le t<\infty}
              |\kappa_4(\mathcal L_t)|/V^2\longrightarrow0 .
 \tag{AE15}
\]
This does not assert that the full actual output becomes a product Gaussian. The proof separates compact strengths from the full-bulk large-strength tail.

Fix 0<T<infinity. Use exactly the scalar resolvent polynomial already employed in PAT20:
\[
 p_{n,t}(x)=\frac1{1+t}\sum_{j=0}^{n}
       \left(\frac t{1+t}\right)^j(1-x)^j,
 \qquad r_T=\frac T{1+T},\qquad
 \sup_{x\in[0,1]}|p_{n,t}(x)-(1+tx)^{-1}|\le r_T^{n+1}.
 \tag{AE16}
\]
Put v_t=t b_t and v_{n,t}=t p_{n,t}(K)Ku. Since K^2<=K,
\[
 \|v_t-v_{n,t}\|\le T r_T^{n+1}\sqrt V.
 \tag{AE17}
\]
Entrywise nonnegativity of K and Ku<=u give
\(|(I-K)^jKu|\le(I+K)^jKu\le2^j u\).
Therefore the physical spin coefficients c_{n,t,x}=sqrt(nu_x)(v_{n,t})_x obey
\[
 |c_{n,t,x}|\le B_{n,T}w_x,\qquad
 B_{n,T}=T(2^{n+1}-1),\qquad 0\le t\le T.
 \tag{AE18}
\]
This is a deterministic coefficient bound with n,T fixed; it is not a pointwise Gaussian envelope for the exact resolvent at unbounded t.

Use the old zero-field, all-label Lebowitz inequality
\(-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0\).
It includes repetitions: a double label reduces the cumulant to -2G_ij G_ik, a triple label to -2G_ij, and four identical labels give -2. Its four-distinct-label form is the standard original ferromagnetic input already used in PAI12 and PQC18. Absolute summability and AE18 yield
\[
 |\kappa_4(v_{n,t}\cdot S)|
 \le B_{n,T}^4[-\kappa_4(X)]
 =2B_{n,T}^4\delta_R V^2.
 \tag{AE19}
\]
Define the comparison variable
\(\mathcal L_t^{(n)}=v_{n,t}\cdot S+\sqrt t\,b_t\cdot N\)
on the same original spin/noise probability space. The noise coefficient is unchanged. This is a proof approximation to a random variable, not a replacement experiment or target. Independent Gaussian noise has zero fourth cumulant, so AE19 bounds kappa4(mathcal L_t^(n)).

AE11 and AE17 bound the L4 norm of mathcal L_t-mathcal L_t^(n) by C T r_T^(n+1) sqrt(V). AE12 and the triangle inequality bound the L4 norms of both variables by C_(T,ell*) sqrt(V), uniformly in n. Using the factorization of a^4-b^4 and Holder, then the analogous difference of squared second moments, gives
\[
 \sup_{0\le t\le T}\frac{|\kappa_4(\mathcal L_t)|}{V^2}
 \le2B_{n,T}^4\delta_R+C_{T,\ell_*}r_T^{n+1}.
 \tag{AE20}
\]
Take R along the stated branch with n,T fixed, then n to infinity. The compact-strength supremum tends to zero. No bound with n growing with R, and no algebraic rate in delta_R, has been assumed.

For t>0 the actual full-bulk unbiased linear estimator t^(-1/2)u dot Z_t has error u dot N/sqrt(t). Orthogonal projection therefore gives the old UT24--25 tail
\[
 E|X-\mathcal L_t|^2=V-p_t\le\lambda W/t\le\ell_*V/t.
 \tag{AE21}
\]
The sixth moments in AE13 and Cauchy--Schwarz applied to
\(|a^4-b^4|\le|a-b|(|a|+|b|)^3\)
give
\[
 |E\mathcal L_t^4-EX^4|/V^2\le C_{\ell_*}t^{-1/2},\qquad
 |p_t^2-V^2|/V^2\le2\ell_*/t.
\]
Since kappa4(X)/V^2=-2delta_R, it follows that
\[
 \sup_{t>T}|\kappa_4(\mathcal L_t)|/V^2
 \le2\delta_R+C_{\ell_*}(T^{-1/2}+T^{-1}).
 \tag{AE22}
\]
First take the scale limit with T fixed and use AE20, then let T tend to infinity. This proves AE15 with the claimed full-strength quantifiers.

For a centered scalar, Var(mathcal L_t^2)=2p_t^2+kappa4(mathcal L_t). Also the original Lebowitz sign and projection give
\(EQ_t^2\le\operatorname{Var}(X^2)=2(1-\delta_R)V^2\le2V^2\).
AE13 bounds Var(mathcal L_t^2) by C V^2 uniformly. The norm comparison in AE8 thus yields the explicit reduction
\[
 \sup_{t<\infty}
 \left|EQ_t^2/V^2-2(p_t/V)^2\right|
 \le C_{\ell_*}\sqrt{a_R}+c_R.
 \tag{AE23}
\]
This proves AE9. At each fixed radius AE21 implies p_t/V tends to one as t tends to infinity. The raw even energy there tends to 2-2delta_R, consistently with AH20. Neither AE8 nor AE9 says that the raw even source disappears.

## 5. What genuinely passes to the original allocation quotient

Take independent original replicas (sigma,Z_t) and (tau,Z'_t), with their independent noises. Here q^alloc=sigma tau denotes the allocation, not the physical rate nu. Retain the exact PAI source functions
\[
 m(q^{\rm alloc})=E[X^2/V\mid q^{\rm alloc}],\qquad
 d(q^{\rm alloc})=E[XX'/V\mid q^{\rm alloc}].
 \tag{AE24}
\]
Let O_t be the full coordinatewise record
\((|Z_{t,x}|,|Z'_{t,x}|,\operatorname{sgn}(Z_{t,x})\operatorname{sgn}(Z'_{t,x}))_x\),
or any measurable coarsening and source-independent garbling of it. PAI3--4 prove that this actual conditional kernel depends on the two spin configurations only through their original allocation, including for source insertions. The countable version follows from finite-coordinate kernels. Consequently, with all conditionings in the actual coupled law,
\[
 \begin{split}
 E[m-1\mid O_t]&=E[Q_t/V\mid O_t],\\
 E[d\mid O_t]&=E[\mu_t\mu'_t/V\mid O_t].
 \end{split}\tag{AE25}
\]
For the first identity, condition X^2 on the pair of raw records first: independence of the replicas leaves E[X^2|Z_t]. For the second, that conditional expectation factors as mu_t mu'_t. Then use the genuine allocation-only source property. A generic disintegration of raw outputs given allocation alone would not suffice.

Conditional-expectation contraction in AE8 gives the new even comparison
\[
 \sup_{t<\infty}
 E\left|E[m-1\mid O_t]
       -E[(\mathcal L_t^2-p_t)/V\mid O_t]\right|^2\le a_R.
 \tag{AE26}
\]
For clarity the corresponding odd comparison is only a direct old UT product consequence:
\[
 \sup_{t<\infty}
 \left\|E[d\mid O_t]
       -E[\mathcal L_t\mathcal L'_t/V\mid O_t]\right\|_2
 \le2\sqrt{n_R}.
 \tag{AE27}
\]
To prove it, write mu mu'-mathcal L mathcal L' as
(mu-mathcal L)mu'+mathcal L(mu'-mathcal L'), use replica independence and the L2 bounds ||mu||,||mathcal L||<=sqrt(V), then contract. No Gaussian factorization of the spins or of their conditioned common orientations is used.

The conditional quadratic in AE26 remains a conditional quadratic under the actual original law. It is not replaced by a function of independent output bits, nor are its off-diagonal terms dropped after forgetting common signs. This note therefore supplies no small bound on that projection, no additional small-time power, no WA0 spatial coefficient A, and no bound for arbitrary normalized allocation profiles. The sign-only BSC obtainable from this physical quotient is a legitimate coarsening, but its general even budget is not paid by AE26. The already published BS19 separately pays the fixed profile nu on its specified SQ, with the true QAB denominator and a precise same-window coefficient; that result is neither rediscovered nor extended here.

## 6. Limits, overlap and roles

All operator constructions take place at fixed real R in the original infinite free state after finite free-box passage for the spin marginal and finite fields. Restore the full summable Gaussian source with its original normalization before completing observations. On a finite observer, actual posterior projections and linear projections are ordinary Hilbert projections. Exhausting the observer gives their strong L2 limits; coercivity I+tK>=I identifies the complete best linear predictor AE5, as in UT16. The countable Gaussian linear series uses ell2 coefficients, and the physical series uses the summable coefficient estimate below AE11. No white-noise ell2 vector, infinite formal output density, new sampling law or adaptive observer is invoked.

The new estimates AE12--14 and AE17--22 concern well-defined complete-record variables. The older UT5 and AH18 are used only after their own fixed-R completion. The order in the fourth-moment argument is finite T,n, then the original scale branch, then n, then T. At t=0, mathcal L,mu,Q,H and their centered differences are zero. Vanishing or repeated eigenvalues of K cause no difficulty; there is no K inverse. No partial-window all-strength convergence or extra regularity of a scale interpolation follows. The use of every real fixed R for AE3 and moments does not turn the conditional SQ convergence into an all-real scaling theorem.

Before drafting, own104 EGC and its complete review, own105 PQC and its complete review were fully read at fixed commit 1339be86bcfcfd7ab66ad27e6317414d9e514379. EGC compares actual Gaussian and hard-erasure source energies with the same independent native geometry and given clock rates. PQC controls native-informed plane transcripts under a full-spin predictable intensity ceiling. Neither replaces the random variable Q_t by a quadratic of its actual linear predictor, and neither pays an intensity ceiling for an arbitrary NS history. Their statements are credited without claiming repository-wide absence or priority. PAI and BS were fully reread; the stronger already paid restricted quotient budgets are preserved. The original non-Gaussian conformal scaling-limit problem, a positive Binder amplitude, the general allocation even budget and native-history payment remain open here.

The author derived the uniform spectral subGaussian proxy, sixth-moment square payment, compact-strength fourth-cumulant approximation and its large-strength completion, and the new even quotient consequence. The polynomial resolvent and positive-envelope mechanism in AE16--18 belong to PAT20--21; the odd all-strength theorem is UT5; the centered-Hessian result is AH18; the all-field input is RH6--7/DSS; the original all-label Lebowitz input is old and is explicitly used in PAI/PQC. Root supplied this research direction and source locations but no new proof step. Transport supplied only a bounded existing-source overlap report, not a construction or repair. The author previously independently reviewed RH, RG, BS and AH, and authored other current/history/geometry manuscripts; those roles create no new ancestor review votes. The prospective new reviewer prepared only existing sources before this candidate freeze and supplied no step of this proof.

There was no mathematical program, simulation, finite enumeration or numerical integration. New local source copies, source ledgers, acquisition records and identity hashes are metadata work. No existing frozen packet, repository path, other unit, remote ref or external message destination was modified. The source ledger records fresh versus retained reading, exact canonical bytes and the restricted overlap scope. This author candidate has zero new independent review votes until its separately frozen complete review is received.
