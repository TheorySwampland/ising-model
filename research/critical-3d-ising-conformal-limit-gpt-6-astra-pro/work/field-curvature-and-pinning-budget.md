# Field curvature, one-spin transport, and a pinning budget

Research date: 2026-10-04. Starting remote main: `ed1abd7d30fbaea51de92e8444493e873ccae8d7`. Original obligation: O3. This continuation examines whether the nonnegative one-spin-pinned remainder in [the macroscopic-defect note](pinned-ghs-macroscopic-defect.md) can be amplified by pinning further spins. All graphs and external fields below are genuine pair-ferromagnetic Ising models. The predecessor is read-only.

The main new project deductions are a positive-semidefinite fourth-cumulant slice, a matrix version of GHS, a sharp small-one-site-field comparison, and a defect-controlled budget for deterministic magnetic perturbations. They follow from the established arbitrary-field covariance maximum of Ding--Song--Sun (DSS). No proof or literature-priority claim for that external theorem is made. The budget rules out one proposed amplification regime; it does not prove a positive limiting fourth defect, any critical exponent, uniqueness, or conformal covariance. All five complete original obligations remain open.

## 1. Input and notation

Let the finite graph have finite couplings K_ij >= 0 and no initial external field. Let E_g be expectation with Gibbs factor exp(sum K_ij sigma_i sigma_j + sum g_i sigma_i), with dimensionless real fields g. Infinite values g_i = +/-infinity mean fixed spins and are obtained by limits. Write G_ij = E_0 sigma_i sigma_j and

\[
 U(a,b,i,j)=\kappa_{4,0}(\sigma_a,\sigma_b,\sigma_i,\sigma_j).
 \tag{1}
\]

Repeated indices are retained. Fix a nonzero finite source w >= 0, including possible hidden vertices with w_x = 0, and put

\[
 M=\sum_iw_i\sigma_i,\quad V=E_0M^2>0,\quad
 F_x=E_0[\sigma_xM],\quad
 D=-\kappa_{4,0}(M),\quad D_x=-\kappa_{4,0}(\sigma_x,M,M,M),
 \qquad \delta=\frac{D}{2V^2}.
 \tag{2}
\]

At nonzero field, D_g will always mean -kappa_{4,g}(M), the CENTRAL fourth cumulant with its minus sign, not 3(E_g M^2)^2 - E_g M^4. In particular D_g can be negative.

The external theorem used is [DSS, arXiv:2107.09243v3, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1): for every signed field vector g,

\[
 \operatorname{Cov}_g(\sigma_a,\sigma_b)\le G_{ab}.
 \tag{3}
\]

Its finite-graph and arbitrary-sign quantifiers are essential. Section 3 of that source derives the corollary from its boundary-influence theorem. The source had already been recorded in this unit's `input/dss-binary-bochner-source.json`; its use here is a different deduction, not the discovery of a new primary input. The [new source record](../input/sources/field-curvature-pinning.json) distinguishes (3) from the conclusions proved below. No CJN cumulant coupling-monotonicity assertion is used.

## 2. A fourth-cumulant slice is positive semidefinite

For each fixed pair a,b define the matrix T^(ab) with entries -U(a,b,i,j). Then

\[
 \boxed{T^{ab}\succeq0.}                                  \tag{4}
\]

Indeed the scalar analytic function g -> Cov_g(sigma_a,sigma_b) has a global maximum at g = 0 by (3). Its Hessian at zero is U(a,b,i,j). Testing the Hessian on EVERY real vector v gives v^T T^(ab) v >= 0. This step uses arbitrary signed perturbation fields; the classical GHS assertion only on nonnegative directions would not justify it.

For any two nonnegative source vectors p,q, the positive combination sum_ab p_a q_b T^(ab) is also positive semidefinite. The two remaining source legs can therefore be signed. In particular

\[
 K^{w}_{ij}:=-\kappa_{4,0}(\sigma_i,\sigma_j,M,M)\succeq0,
 \qquad K^w_{xx}=2F_x^2,\quad K^w w=(D_x)_x,\quad
 w^TK^ww=D.
 \tag{5}
\]

The diagonal identity uses sigma_x^2 = 1 and zero-field spin flip; it is not an estimate. Positive-semidefinite Cauchy--Schwarz consequently gives

\[
 \boxed{D_x^2\le2F_x^2D.}                                 \tag{6}
\]

For F_x = 0 the x row of K^w is zero, so D_x = 0 and no division is required. The source w need not have a positive coefficient at x.

This is positivity of a slice with TWO FIXED spin legs, or two nonnegative frozen source legs. It does not assert positivity of the flattened four-index tensor on arbitrary pair coefficients. On one edge with tanh K = 1/2, the flattened matrix indexed by (00),(01),(11) is

\[
 \begin{pmatrix}2&1&1/2\\1&1/2&1\\1/2&1&2\end{pmatrix},
 \qquad \det=-9/8<0.                                     \tag{7}
\]

The earlier source-resolved channel note already warns about this distinct flattening. Likewise w >= 0 in (5) cannot be dropped: for M = sigma_0 - sigma_1 on that same edge, V = 1 and kappa_4(M) = 1 > 0.

## 3. Matrix GHS by adding one ghost spin

For g >= 0, write m_i = E_g sigma_i and C_g = Cov_g(sigma_i,sigma_j). For each b,

\[
 \boxed{[-\kappa_{3,g}(\sigma_b,\sigma_i,\sigma_j)]_{ij}
         \succeq0.}                                      \tag{8}
\]

To prove it, first take finite g. Add a spin sigma_* to a zero-field graph, with ferromagnetic couplings g_i from * to i. Conditional on sigma_* = +1 the original graph has exactly field g. Apply (4) on this enlarged zero-field graph with fixed pair (*,b). Its * column and diagonal are, by repeated-label cumulant identities,

\[
 T^{*b}_{*i}=2\widehat G_{*b}\widehat G_{*i},\qquad
 T^{*b}_{**}=2\widehat G_{*b}.
\]

Here the hat denotes the enlarged zero-field state, with Ghat_*i = m_i. If m_b > 0, the Schur complement at * is

\[
 [T^{*b}_{ij}-2m_bm_im_j]_{ij}\succeq0.                    \tag{9}
\]

If m_b = 0, the subtracted matrix is zero and positivity follows by taking a principal submatrix. Spin flip in the enlarged state gives the exact identity

\[
 \kappa_{3,g}(\sigma_b,\sigma_i,\sigma_j)
 =\widehat U(*,b,i,j)+2m_bm_im_j.
\]

Thus (9) is (8). Limits allow any subset of spins to be fixed plus; their rows vanish because a cumulant containing a constant is zero.

Consequently each m_b(g) is jointly concave on the nonnegative field orthant, in the usual sense of a negative-semidefinite Hessian. Also, for entrywise ordered nonnegative fields 0 <= g <= h,

\[
 \boxed{C_h\preceq C_g\preceq G.}                         \tag{10}
\]

Integrate partial_gb C_g = kappa_{3,g}(sigma_b,.,.) along the segment from g to h and use (8). This is a covariance order under MAGNETIC fields. It is not an order under changing bonds, an assertion about uncentered second moments, or a Loewner comparison with a zero-field vertex-deleted graph.

Nor does (10) hold for arbitrary signed fields. On a single edge with tanh K = 1/2 and tanh g = (1/2,-1/2),

\[
 C_g=\frac1{49}\begin{pmatrix}45&18\\18&45\end{pmatrix},
 \qquad \operatorname{Var}_g(\sigma_0-\sigma_1)=54/49>1
 =\operatorname{Var}_0(\sigma_0-\sigma_1).
 \tag{11}
\]

Every individual covariance in (11) still obeys DSS (3). This explicitly separates the external entrywise theorem, its zero-field Hessian consequence (4), and the nonnegative-field matrix consequence (10).

## 4. A hidden pin is controlled by the original fourth defect

Apply (8), or its scalar contraction, in the state with sigma_x fixed plus. The spin-flip pinning identity reconstructed in the preceding note is

\[
 \kappa_{3,x}^+(M,M,M)=-D_x+2F_x^3\le0.
\]

Together with (6) and F_x >= 0 this proves

\[
 \boxed{2F_x^3\le D_x\le F_x\sqrt{2D},\qquad
        F_x^4\le D/2,\qquad F_xD_x\le D.}                 \tag{12}
\]

If F_x > 0 divide 2F_x^3 <= F_x sqrt(2D) and square; if F_x = 0 all statements have their zero interpretation. The final bound follows from the previous two. In dimensionless form, for EVERY site, including sites outside the source support,

\[
 a_x:=F_x/\sqrt V\le\delta^{1/4},\qquad
 0\le-\frac{\kappa_{3,x}^+(M,M,M)}{V^{3/2}}
 \le 2a_x(\sqrt\delta-a_x^2).
 \tag{13}
\]

No maximum-norm bound on G, graph size, or critical exponent enters. For a nonzero positive source, D > 0: sum D_x >= 2F_x^3 against w_x and use V = sum w_x F_x > 0. Moreover delta <= 1 follows from E M^4 >= V^2.

The estimate controls the pinned remainder FROM ABOVE on a small-defect branch. It does not prove that remainder is of order V^2. On summing its exact defining identity, the same D reappears; this is not a collection of independent positive contributions that can be added repeatedly.

## 5. Exact and sharp one-site magnetic transport

Put a field h at one site x and set r = tanh h, s = r^2. The exact Radon--Nikodym derivative relative to the original zero-field state is 1+r sigma_x. Thus all even raw moments of M are unchanged, while E_h M = r F_x and E_h M^3 = r(3VF_x-D_x). Expanding the CENTRAL fourth cumulant yields

\[
 \boxed{D_{h e_x}=D-4sF_xD_x+6s^2F_x^4,\qquad
        \operatorname{Var}_{h e_x}M=V-sF_x^2.}             \tag{14}
\]

For s in [0,1], define

\[
 L(s)=\begin{cases}(1-s)(1-3s),&0\le s\le2/3,\\
                   -1/3,&2/3\le s\le1.
       \end{cases}
\]

Then

\[
 \boxed{L(s)D\le D_{h e_x}\le D,
        \qquad |D_{h e_x}|\le D.}                         \tag{15}
\]

Here is the optimization with no unstated field monotonicity. Put u = F_x^2 sqrt(2/D), v = F_x D_x/D. Equation (12) gives 0 <= u <= 1 and u^2 <= v <= u. Equation (14), divided by D, is 1-4sv+3s^2u^2. Its upper bound is at most 1 since -4s+3s^2 <= 0. For the lower bound minimize 1-4su+3s^2u^2 over u in [0,1]. The minimum is at u = 1 for s <= 2/3, and at u = 2/(3s) otherwise, giving (15).

For M = sigma_x, equality holds in the first lower bound for every s <= 2/3; s = 2/3 also attains the universal lower constant -1/3. The interval s <= 1/3 on which a nonnegative D_h is guaranteed cannot be enlarged, as this same one-spin example shows. No pointwise sharpness of the constant -1/3 for every fixed s > 2/3 is asserted.

If delta < 1, (12)--(15) give uniformly in x and h, including complete pinning,

\[
 1-s\sqrt\delta\le\frac{\operatorname{Var}_{h e_x}M}{V}\le1,
 \qquad
 \frac{|\kappa_{4,h e_x}(M)|}{2(\operatorname{Var}_{h e_x}M)^2}
 \le\frac{\delta}{(1-s\sqrt\delta)^2}.                    \tag{16}
\]

This is a genuine original-defect comparison, obtained without CJN. It is restricted to a ONE-SITE field added to a ZERO-FIELD reference. It does not repair raw-defect domination along a bond-weakening path.

### Why the one-site factors cannot be multiplied

Take two spins on one edge with tanh K = 1/2, M = sigma_0+sigma_1, and tanh h_0 = tanh h_1 = 1/2. Direct enumeration gives

\[
 D_0=15,\qquad D_{(h,0)}=723/128>0,\qquad
 D_{(h,h)}=-100/27<0.                                    \tag{17}
\]

Each individual field has s = 1/4, for which the one-site retention factor is 3/16. Multiplying two such factors would incorrectly give D_(h,h) >= (3/16)^2*15 = 135/256 > 0. After the first step the reference is no longer zero field, so (14) no longer has its asserted form. The fields act on two DIFFERENT sites, not on a repeatedly counted single site. This is an actual finite pair-Ising counterexample to that iteration, not a counterexample to the critical CFT problem.

## 6. A safely accumulated magnetic pinning budget

Let g have finite support and arbitrary signs, allowing complete pins. Define

\[
 r_i=\tanh|g_i|\in[0,1],\qquad
 A(g)=\sum_i r_i,\qquad
 b_w(g)=\frac1{\sqrt V}\sum_i r_i F_i
       \le A(g)\delta^{1/4}.                              \tag{18}
\]

The weights in b_w are evaluated in the ORIGINAL zero-field model. Let X_g denote M/sqrt(V) under the perturbed state, using the original variance. For the ordinary Wasserstein-1 distance on the real line,

\[
 \boxed{|E_gX_g|\le b_w(g),\qquad
 W_1(\mathcal L_g(X_g),\mathcal L_0(X_0))\le2b_w(g).}      \tag{19}
\]

For a field of one sign, the factor 2 can be replaced by 1 and the distance equals the absolute mean shift.

For clarity, the budget does not follow by iteration of (15). Start instead with a nonnegative background q and add a nonnegative field h at i. The binary reweighting identity gives, exactly,

\[
 E_{q+h e_i}\sigma_j-E_q\sigma_j
 =\frac{(\tanh h)\operatorname{Cov}_q(\sigma_i,\sigma_j)}
        {1+(\tanh h)E_q\sigma_i}
 \le (\tanh h)G_{ij}.                                   \tag{20}
\]

The denominator is at least one because q >= 0. DSS bounds the covariance, and ferromagnetic field monotonicity makes the increment nonnegative. Add each coordinate of |g| once to get 0 <= E_|g| sigma_j <= sum_i r_i G_ij. Spin flip gives the lower field -|g|. Ferromagnetic monotonicity sandwiches both the g state and the zero-field state between those two states.

One may couple all four finite spin systems by common-uniform heat-bath updates; their one-site conditional plus probabilities are increasing in neighbour spins and in the site field. Starting ordered preserves the two bounding orders. A stationary subsequential coupling has sigma^- <= sigma^g,sigma^0 <= sigma^+. Since w >= 0,

\[
 |M(\sigma^g)-M(\sigma^0)|\le M(\sigma^+)-M(\sigma^-).
\]

Taking expectations proves (19). For a nonnegative g the two relevant laws themselves are ordered, so their increasing coupling has cost E_g M - E_0 M and is optimal; every coupling has at least that cost by the mean inequality. Complete pins follow from finite-field limits. No random-current-dependent conditioning is used.

There is adequate uniform integrability to use this budget at a scaling limit. For ANY signed g and every real t,

\[
 \boxed{E_g\exp\!\left[t\left(X_g-E_gX_g\right)\right]
       \le e^{t^2/2}.}                                   \tag{21}
\]

Indeed the second derivative of the centered log moment-generating function is V^(-1) Var_(g+t w/sqrt(V)) M. By DSS and nonnegative w this is at most V^(-1) sum_ij w_iw_j G_ij = 1. Its value and first derivative vanish at t = 0; integration gives (21), for both signs of t. Boundary pins are again limits. This argument is entrywise DSS after positive source contraction; it does NOT infer an arbitrary-signed-field matrix domination from (10).

Consequently, for any sequence of these models and sources, if b_wN(g_N) -> 0, the perturbed and original normalized scalar laws have the same subsequential weak limits, their differences in every fixed moment tend to zero, and their entire moment-generating functions differ locally uniformly by a quantity tending to zero. To justify the last two statements, (19) gives convergence in Wasserstein-1, the mean bounds and (21) give a common sub-Gaussian tail, and truncation first handles bounded continuous functions and then powers or exponentials. For complex arguments use |exp(zx)| <= exp(|z||x|) and normal-family compactness, identified on the imaginary axis.

In particular the sufficient small-budget condition is

\[
 \boxed{A(g_N)\delta_N^{1/4}\longrightarrow0.}             \tag{22}
\]

On a candidate branch with Gaussian normalized law and delta_N -> 0, no such deterministic finite-support magnetic perturbations can create an order-one non-Gaussian limiting marginal. Complete pinning of k_N prescribed spins has A = k_N. Conversely a fixed W_1 response >= epsilon requires A >= epsilon/(2 delta^(1/4)). This is a necessary budget, not a sufficient mechanism for a response at that larger budget. The sharper b_w condition may hold when A delta^(1/4) does not.

## 7. Exact critical-state scope and route consequence

All finite identities above pass to finite-source observables of the specified critical infinite-volume FREE state. First hold w, all tested labels, and the finite support of g fixed and exhaust by free boxes. The finitely many spin probabilities converge. Finite fields reweight a bounded local observable with a positive denominator; complete prescribed pins have positive probability by finite energy at finite nearest-neighbour coupling and can be treated by conditioning directly. Covariances, finite cumulant matrices, (14)--(21), and their constants therefore pass. The Wasserstein bounds may also be passed using the finite marginal distributions. No infinite-dimensional covariance inverse, current-limit theorem, or uniqueness of a nonzero-field infinite Gibbs state is needed for this local reweighting convention.

After that passage, w_N, the location of each prescribed pin, the number of pins, and their strengths may vary with N. In particular w_N(x) = f(x/N) is the same fixed-shape source as in the earlier notes; delta_N and V_N are its actual infinite-state quantities. No exponent or lower bound on delta_N is substituted into (22): a LOWER certificate for delta_N does not give an upper bound on the perturbation error.

The result settles the attempted low-budget deterministic pin amplification in the negative. The one-site remainder is controlled by the original defect; the sharp one-site factor cannot be multiplied; and the valid multi-site law budget vanishes whenever (22) holds. More pins, an order-one distributed normalized field, or a current-dependent adaptive exploration remain outside this exclusion and need genuinely new estimates. Conditioning on a coarse block sign is not a single Ising-spin field. A configuration-dependent choice of pins is not the deterministic perturbation in (18), and (19) cannot be applied to it by ignoring its likelihood.

This batch does not improve the magnitude of the preceding macroscopic lower certificate. It replaces a proposed amplification step by proved constraints and a precise counterexample. Do not continue with another constant improvement or another self-adjoint insertion refinement. A next O3 advance needs actual scale information about a high-budget/native-current mechanism; the independent scale-normalization/uniqueness challenger remains available.

## 8. Verification and source boundary

The [checker](../checks/check_field_curvature_pinning.py) uses exact integer spin weights and rational Schur complements. It checks the fixed-pair slices, their source contractions and hidden-pin bounds, the ghost-spin identity and matrix GHS at finite positive fields, ordered-field covariance matrices, the central one-site cumulant formula and its bounds, and the magnetic-budget mean and Wasserstein inequalities. The two-site iteration failure, mixed-sign Loewner failure, signed-source failure and pair-flattening failure are explicit negative controls. The symbolic bound minimization is also checked algebraically. These finite calculations support the stated identities; they do not prove the universal DSS input.

The written proof was self-reviewed for the direction of the covariance maximum, signed Hessian directions, zero Schur pivots, ghost field signs, hidden source labels, central versus raw fourth cumulants, the non-iterability of (15), source normalization and the order of limits. No independent-agent, proof-assistant or literature-wide novelty certification is asserted. The earlier pending front overlay is reconciled separately in the live registry; its immutable historical pending record is retained.
