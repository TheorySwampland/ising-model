# EB80: complete independent nonauthor mathematical review

**Unit:** Ising 3.3.5. **Reviewer:** /root/resume_cdf_reception.
**Authors of the reviewed manuscript:** /root/resume_slp_reception and /root.
**Decision:** PASS for the entire frozen finite scope, with 0 required mathematical,
source, or scope corrections and **1 new nonauthor, nonblind review vote**.
This decision is not an author acceptance or a publication. The original critical 3D
non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Object, independence, and actual reading

The reviewed main is endpoint-bochner-local-taylor-payment-boundaries.md,
28789 bytes / 722 LF, SHA256
70a8714d732e2b7c8aa333d11978e31035046f99fd77a5c4a7fe9c746c3591f2.
Its source and author freeze are respectively 15919 bytes / 183 LF and 3107 bytes / 70 LF;
their exact identities, formation gate, necessary inputs, and administrative replay are
bound in the accompanying evidence. The frozen three total 47815 bytes / 975 LF.

I actually read the final main FULL in ranges 1–240 (93535c), 241–480 (a3c8da),
and 481–722 (9d2384). I also read the final source FULL183, freeze FULL70, and
formation gate FULL96 (f2f2a6). None of these outputs was truncated.
All EB1–42, all 14 sections, and the unnumbered assertions were covered.

I did not participate in this manuscript's new endpoint/Bochner/Taylor derivation and did
not read its SB/TW working predecessors before this review. Those two historical objects
are byte-checked, not imported as mathematical premises. I am a coauthor of accepted
BSR76 and DTH78, the nonauthor reviewer of MM77 v2, and a reviewer of other adjacent
manuscripts. These old roles supply **0 transferred votes**. My separate heat/Hermite/trace
working note is related research, not a premise or contribution to the present proof;
the authors' last scope clarification permits stronger trace identities without using
that note. This is consequently nonblind review, not an assertion of unrelated expertise.

## 2. EB1–7: original law and exact endpoint residual

The finite original weights, all rates, ordered physical coincidences, and single Gram
normalization are retained. The distinction between independent Q copies before marking
and their generally dependent Pi0 law is explicit. The active model has T0>0 and rho>0;
the no-active model is raw zero without division. Exact source-free factorization is the
accepted BSR cancellation, not an assumed cap on an unrelated complete observation block.

Multiplying the original endpoint density by R_C²R_D² gives exactly the two complement
partition functions squared over the full partition function cubed, including the common
Gaussian and exp(-t q_Sigma/2). The original Pi0 coefficient remains outside that density.
Differentiation therefore gives
\[
 \nabla V=z/t-\mu+2S,\qquad
 Q_t=\nabla^2V=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D.
\]
The separate covariance caps imply the stated lower lambda and upper Lambda bounds.
They neither imply that a deletion matrix is PSD nor lose a factor 2 in its operator norm.

For phi_E=log R_E, grad phi_E=-d_E and Hess phi_E=-Delta_E.
The spin-length identity gives
\(\Delta\phi_E=-M_E+|\mu|^2-|\mu_E|^2\).
With the endpoint generator \(\mathcal L_\nu=\Delta-\nabla V\cdot\nabla\), whose
second-order coefficient is **1**, the terms reduce to
\[
 g_E=-M_E+(z/t+\mu_E+2S)\cdot d_E.
\]
In particular the remaining mean is mu_E, not mu. This verifies EB4–7 including the
mean-zero residual identity. For each fixed finite model, finite-spin derivatives are
bounded and partition ratios have at most exponential-linear growth, so Gaussian tails
justify cutoff integration by parts. No uniform finite-model constant is inferred.

## 3. EB8–13: Bochner identity and equivalence of the unpaid fee

Differentiating the reversible generator yields
\(\nabla\mathcal L_\nu\psi=\mathcal L_\nu\nabla\psi-Q_t\nabla\psi\).
Integration by parts first against phi and then componentwise proves the polarized
identity with coefficient 1 on the Hessian contraction and the positive Q_t term.
Applying it to phi_E proves EB9 without third cumulants.

After the original unnormalized pair average, it gives
\[
 \mathscr G=H_d+\mathfrak E_t[
 d_C^TQ_td_C+d_D^TQ_td_D].
\]
For \(0<t<1/(4\rho)\), the lower and upper Hessian bounds give EB11. The density is even
and each d_E is odd, so the accepted Poincare estimate gives
\(\mathfrak E_tY\le H_d/\lambda\). Consequently
\[
 H_d\le\mathscr G\le
 \frac{2-\rho t}{1-4\rho t}H_d .
\]
The ratio is increasing in rho t (its derivative is \(7/(1-4\rho t)^2\)), justifying
the uniform bound on rho t<=a<1/4. Division by the strictly positive Ubar is legitimate.
This equivalence retains, rather than estimates, the residual variance.

## 4. EB14–17: marked variance and marked mean both survive

The marked coefficient convention in this paper keeps Q inside its expectation.
Expanding Xi squared recovers the original marked ordered pair law with the stated T0
factor. A zero label has no conditional quotient; a nonzero label remains positive at
every real field. Independent conditional draws exist only after fixing that label and
endpoint, not as a replacement for the original Pi0.

The usual two-copy variance identity verifies
\(H_{\rm var}=\mathfrak E_t\|\Delta_C-\Delta_D\|_{HS}^2\).
Apply the same polarized Bochner identity to phi_C-phi_D to get EB15.
Since \(\mu_C\cdot d_C-\mu_D\cdot d_D=(\mu-S)\cdot(d_C-d_D)\),
the residual difference is exactly
\(-M_C+M_D+(z/t+\mu+S)\cdot(d_C-d_D)\), as in EB16.
Subtracting this variance from H_d gives both the scalar cross representation in EB17
and the nonnegative squared marked mean. No sign is assigned to that cross integrand
pointwise, and neither half of the marked curvature energy is discarded.

## 5. EB18–25: a genuine uniform real-field ball theorem

The hierarchy and scalar constants in EB18–19 are the accepted DTH statements, including
the internal higher-order deletion premise. This review introduces no new external
all-order theorem or low-order priority. The signed derivative expansion in EB20 has
the correct degree 2r-2 and factorial.

Cauchy–Schwarz contracts a tensor against z to bound the L2(Pi0) norm by its HS norm
times |z|^(2r-2). The scalar bound and
\(\sqrt{(4r)!}\le2^{2r}(2r)!\) then bound a summand by
\((2\sec^2a/a^2)(2r)(2r-1)x^{r-1}\), where \(x=2R^2/a^2<1\).
Summing the differentiated geometric series yields exactly
\(F_a(R)=4\sec^2a(1+3x)/(a^2(1-x)^3)\).

The manuscript also pays the identification with the actual real covariance difference.
For one finite model, each supported record has positive Pi0 mass and there are finitely
many component records; the L2 bound implies uniform convergence for each such record.
On each real radial line the convergent series is real analytic, agrees with the actual
finite-spin covariance near zero, and extends to the asserted interval by uniqueness of
real analytic continuation. Positivity of real partition functions supplies actual real
analyticity. This does not claim a uniform complex zero-free ball or exchange an
unbounded Gaussian integral with the series. EB23's stated uniform ball bound follows.

The separate PSD caps imply \(\|\Delta_E\|_{\rm op}\le\rho\).
Twice integrating log R_E along a real segment from its zero value and gradient gives
\(|\log R_E|\le\rho|z|^2/2\), hence EB24 for K. Using its upper bound on h and its lower
bound on u gives the factor \(2e^{4\rho R^2}F_a(R)^2\) in EB25.
Only the ball-restricted part of the actual endpoint integral has been paid.

## 6. EB26–28: failure of fixed-ball coverage under the actual weighted law

The actual observation is a Gaussian mixture with covariance tI, regardless of spin
dependence. Its density supremum and the exponential bound on ball volume give EB26;
optimizing the elementary parameter gives \(eR^2/(Nt)\), while R=0 is handled separately.

For the weighted density, evenness and lambda>0 make zero a minimizer of V. The upper
Hessian bound supplies a lower bound on its normalizing integral; the lower bound
V>=V(0) supplies the numerator supremum. Thus
\(\sup\nu_{CD,t}\le(\Lambda/(2\pi))^{N/2}\), proving EB28 with the stated constant.
Averaging with the actual positive weights Pi0 u_CD/Ubar preserves the inequality.
The connected symmetric ferromagnetic example with w=1 and q=1/chi is adapted and has
rho=1 by its nonnegative constant covariance row sums. It permits growing active N
without adding source-free noise. No susceptibility asymptotic is needed.
The conclusion is about the mass of a fixed ball, not a lower bound or divergence of
the HS integrand on its complement.

## 7. EB29–32: growth of the explicit hierarchy certificate, including all moments

The coefficient recursion for tan follows from tan'=1+tan². The induction
\(b_n\ge3^{-n}\) uses \(n/(2n+1)\ge1/3\). Positivity of coefficients then gives
\(D_n^{sc}\ge(2n)!(2n+1)/6^n\). Stirling's leading terms in A_rm give
\((2r+1)m\log m+O_r(m)\) for fixed r, as stated.

For the lower bound uniform in m, write the factorial coefficient as
\(((2r)!)^m/(2r)\), use the lower bound on D_(2rm), and apply
\(n!\ge(n/e)^n\) and \((2rm-1)!\le(2rm)^{2rm}\).
The exact resulting r-exponential constant is \(c=64/(9e^6)\).
The remaining first prefactors are at least 1/(4r), and the remaining m factors are at
least 1. This proves \(B_r^*\ge c^r r^{4r}/(4r)\) even when the optimizing m varies with r.
The upper bound B_r^*<=A_r1 is immediate. These are properties of available certificate
constants, not lower bounds on the actual tensor moments.

## 8. EB33–40: genuine Hermite coefficients versus the specified majorants

The exponential Gaussian generating identity gives ordered symmetric tensor Hermite
orthogonality with factor k!, including repeated coordinates. It proves the exact
finite-partial-sum norm formula EB35 for the auxiliary initial-jet Wick series.
Substitution of D_(2r) gives the positive certificate EB36; the factorial lower bound
makes its terms fail to tend to zero at every t>0. The bound on B_r^* shows that Jensen
optimization over all published moments does not repair that particular certificate.

For the actual finite-model function Delta(sqrt(t)G), Gaussian integration by parts
instead gives the heat-shifted derivative coefficients EB37.
Bounded finite-spin derivatives and Gaussian decay justify this calculation for each
fixed order; the bounded covariance ensures L2 membership in fixed dimension.
These coefficients are not the zero-field derivatives. Nor is Gaussian orthogonality
available under the original weighted endpoint without retaining that weight.

Pairing j internal pairs in an ordered tensor gives exactly
\(k!/[2^j j!(k-2j)!]\); orthogonality then yields the denominator
\(4^j(j!)^2(k-2j)!\) in EB39. Repeated trace Cauchy–Schwarz costs N^(j/2).
Minkowski and the DTH bounds give exactly EB40. Its j=0 term already has the failed
positive-time term test, also after B_r^* substitution.
Different Taylor degrees can contribute with cancellation to the same lower chaos:
the upper majorant loses that information. Stronger Ising trace identities remain
allowed. Neither failed certificate proves divergence of the actual Wick series,
the actual covariance function, or the true original weighted HS fee.

## 9. EB41–42 and every remaining boundary

Spin flip gives \(d_E(z)=B_E^0z+O(|z|^3)\), and the zero-field trace identity is
tr B_E^0=M_E. Substitution z=sqrt(t)y proves the pointwise residual limit.
The global caps give the stated domination
\(M_E+(\rho+5\rho^2t)|y|^2\), while the scaled p_tK density is bounded by
\(\varphi(y)\exp((5/2)\rho t|y|^2)\).
For fixed t0<1/(5rho), that envelope times the necessary fourth-degree polynomial is
integrable in the fixed finite dimension. The component sum is finite. Dominated
convergence and the Gaussian quadratic variance \(2\operatorname{tr}(B^2)\), valid for
indefinite symmetric B as well, prove \(\mathscr G(t)\to2H_d(0)\).
No model-uniform window follows from this limit.

I also checked the unnumbered active/zero conventions, finite-coupling positivity,
conditional normalization, source-component cap, accepted-priority statements,
fixed-radius quantifiers, real-versus-complex analytic boundary, arbitrary moment
optimization, repeated Hermite slots, and all exclusions in sections 13–14.
The initial formation-status sentences are historical text preserved in the frozen main;
the actual later source/freeze/formation records supply its present formation state.

## 10. Sources, byte protection, and final decision

Necessary BSR proofs, DTH hierarchy statements and accepted decision, and MM v2 marked
algebra and accepted decision were actually read; exact ranges and retained prior reading
are distinguished in the evidence. Own administrative replay verifies 11 direct objects,
6 literal original JSON descriptor nodes, 3 actual acceptance decisions, and the
source/freeze/formation protection manifests. The two working predecessors are only
identity-bound historical objects. No recursive ancestor proof or read is claimed.

The sole final scope replacement reconstructs the previous 720-line manuscript exactly;
the final 722-line manuscript itself was fully read in this review. All 15 input objects,
including the final formation gate, are protected. Final saved review/evidence readback
and the fresh end gate are recorded separately after they actually occur.

**PASS: 1 new complete nonauthor vote; 0 required fixes; 0 old votes transferred.**
The result consists of the exact original endpoint scalar-variance identities, the
uniform real-field ball estimate, its actual weighted coverage limitation, the explicit
certificate growth and zero-radius boundaries, and the fixed-model normalization check.
It does **not** pay a uniform positive-time H_d/Ubar bound, the original exit fee,
or the original 3D non-Gaussian conformal scaling limit. Author acceptance and publication
remain the next actors' pending actions, not this reviewer's completed actions.
