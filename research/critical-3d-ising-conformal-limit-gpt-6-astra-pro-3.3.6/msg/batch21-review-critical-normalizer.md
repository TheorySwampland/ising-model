# Independent complete review of HC21

Unit Ising 3.3.6. Reviewer: `/root/own_unit_audit`. Date: 2026-10-12 UTC. The reviewed author object is `/workspace/scratch/99a2c69f634e/homogeneous-loss-investigation/pressure-component-row.md`, 26663 bytes, SHA256 `673825db494a836fbbb9534de19146b6c1e8d01cde2fc287bc4a9a070682ae02`. The complete body, HC1–HC35 and both source/formation sections, was read before this review was formed.

**Verdict: PASS for adoption in its stated scope. No mathematical blocking issue was found.** The exact critical passage, subsequent fixed-source finiteness and full vertex-set total variation are valid in the order stated. The subcritical pressure-volume obstruction has the correct susceptibility factor, field change of variables and thermal denominator. The critical integral is correctly allowed to be infinite. The singleton construction is an actual critical Gaussian-source obstruction to an unrestricted all-amplitude quadratic replacement. None of these conclusions solves the original scaling-limit problem.

## 1. Reviewer role and the independence boundary

The author is `/root/peer_survey_recent`; `/root/peer_survey_early` developed the local cavity/residual and critical singleton arguments and checked the critical passage during development. Neither is the present reviewer.

Before the author's freeze, the present reviewer communicated the already retained EFNR18 one-visit switching consequence `E^chi |C|=chi`, and its standard Jensen consequence for a volume-Laplace kernel, which is already present in ZCC20. The author had independently formed the susceptibility calculation. The reviewer also received the author's preliminary integrated-obstruction messages. The reviewer did not supply or repair the local cavity identity, the positive-field cardinality-cutoff passage, the critical finiteness argument, the all-s rational integral lower bound, the MUI obstruction, or the critical singleton construction. Those developments were reviewed only after the frozen full author body was supplied.

The reviewer's separate OC21 source-mixture joint-moment and one-dimensional work is not used in HC21. Its optional volume-Laplace *upper* deduction was communicated to the author but is not used in HC21 either. It supplies no additional review vote for the present result. These communications are disclosed so that a coordinator can distinguish discussion of credited inputs from authorship of the new proof.

No author manuscript, earlier freeze, repository file or Forum record was edited by this review. The mathematical audit below was analytic. A `uv run python` invocation computed only byte count and SHA256 of the reviewed author object; no graph scan, symbolic checker or mathematical simulation was executed for HC21.

## 2. Finite ratio and the local cavity identity, HC6–HC10

The normalized partition convention is consistent. Removing every edge incident to A, including edges with both endpoints in A, leaves exactly the induced graph D together with |A| isolated spins. Therefore

\[
\langle e^{-\mathcal E_A}\rangle_{H,h}
=\frac{(\cosh h)^{|A|}Z_D(h)}{Z_H(h)},\qquad
\langle e^{-\mathcal E_A}\rangle_{H,0}
=\frac{Z_D(0)}{Z_H(0)}.
\]

Dividing these equalities proves HC9 with the displayed *inverse* cosh factor. The denominator is the genuine original zero-field local expectation. No factor of 2 from normalized spin partitions survives, and no source-current normalizer is involved in this deterministic identity.

For the derivative in HC7, vertices of A can be added to D as isolated spins at the actual field h, and then all missing nonnegative bonds can be restored. GKS orders each magnetization in this operation. This proves both the surviving-vertex sign and the isolated-spin lower bound `m_H,h(x)>=tanh h`. The proof orders means; it never differentiates an unproved positive-field covariance order in the coupling.

At zero field, deleting bonds decreases the partition function because its coupling derivative is a nonnegative spin correlation. Thus the zero-field expectation in HC9 is at most one. The positive-field expectation is at least `exp(-J_A)` by the deterministic energy bound. Together these prove the upper half of HC10. The lower half follows independently by integrating HC7. All bounds are valid for arbitrary finite deterministic A, disconnected A, A=V, and A empty.

## 3. Fixed-hole thermodynamic limit and the surviving cost, HC11–HC14

Once a containing box contains every neighbor of A, the cavity observable is the same bounded finite-spin function in every later box. Its expectations stay uniformly away from zero. Local free zero-field convergence and positive-field uniqueness therefore pass its logarithm and ratio. This is enough to define the actual infinite-volume ratio at fixed A,h; no infinite partition quotient is required.

For the removed-site term in HC8, the sum over A is finite and `0<=m_H,t(x)<=1`. Pointwise convergence for every t>0 and dominated convergence on [0,h] give `|A| int_0^h M_beta(t) dt`. A possible issue at the single endpoint t=0 is irrelevant to that Lebesgue integral. The pressure convention in MUI identifies this integral with the actual pressure difference per lattice site. Hence HC11 has exactly the factor |A|, and squaring the ratio gives HC1 with exponent `-2|A|P_beta(h)`.

HC13 defines the integrated surviving-vertex residual through a limit of finite integrated sums. That limit exists because each finite integral is *exactly* the difference between F_H,A and the finite removed-site integral, and both terms have already been passed. There is no claim that the unintegrated infinite sum converges or may be differentiated. Its nonnegative sign passes from finite boxes. HC10 and `P_beta(h)>=log cosh h` then give `0<=S_beta(A,h)<=J_A`.

At and below criticality, the retained critical continuity and FKG consequences give a unique zero-field state and convergence of the positive-field state to it as h decreases to zero. In the fixed local cavity formula both expectations consequently tend to the same positive number. This proves HC12. It also gives HC14's final limit, since pressure tends to zero. These are fixed-A statements; the manuscript correctly claims no uniformity for growing holes.

## 4. The exact critical current passage, HC15–HC19

This is the most substantial passage in the draft. Its order is sound.

For fixed y and beta>0, the current source denominator has a positive lower bound from a fixed positive-coupling path. The local generating function HC15 is a finite-spin expectation divided by that denominator. One may use the formula on the unit polytorus, where the finite exponential is uniformly bounded. Pointwise local-spin convergence and Fourier inversion then pass each count-vector atom. Alternatively the real generating function and tightness identify the same count-vector limit. The first-moment edge-count bound gives tightness on the finite set of count coordinates, so these atom limits give local total variation. No susceptibility estimate enters this construction.

The complete-component atom `{C=A}` is indeed a finite-edge event on the locally finite lattice: positive union edges connect all vertices of A internally, and every incident cut edge has count zero in both colors. Thus these atom probabilities converge. A finite root component contains y by summing parity over the component. The repeated-root case y=0 retains root 0 even though the source set is empty.

Next, fix a strictly positive h. HC8 bounds the contribution of all finite-box components of cardinality greater than N by `cosh(h)^(-2N)`, uniformly in the outer box. Among components of cardinality at most N there are only finitely many rooted nearest-neighbor connected sets, because all their vertices lie at graph distance at most N-1 from the root. Every term in that finite sum has both its current atom and its cavity ratio converging. Therefore one may pass the finite identity on that sum, then let N increase. The limiting infinite component is assigned zero contribution by this argument; a ratio on an infinite deleted set is never introduced.

This gives HC17 exactly, with the indicator of finite cardinality. It does **not** use HC18 or HC19 as a premise. The large-cardinality estimate is a bound on the integrand, so no prior tightness of the complete component is needed.

Only after HC17 is established does h decrease to zero. Positive-field local convergence gives `Gamma_beta,h(0,y)->G_beta(0,y)` in the unique zero-field state. For each fixed finite component its ratio tends to one by HC12; the integrand lies in [0,1]. Dominated convergence therefore gives

\[
G_\beta(0,y)=G_\beta(0,y)P_\beta^{\varnothing,0y}(|C|<\infty).
\]

The correlation is strictly positive at fixed beta>0 and fixed y, including y=0. Dividing proves HC18. No finite expectation follows at criticality, and the manuscript does not assert one.

Finally, the limiting component measure now has total mass one on finite rooted sets. Its individual atoms already converge. Selecting a finite collection with limiting mass at least `1-epsilon`, passing its atoms and bounding the complements proves total variation of the full vertex-set law. This justifies HC19. It is fixed in beta and y; it yields no uniform estimate on a moving endpoint or on critical component tails.

## 5. Critical row and the integral at zero, HC20–HC22

For a finite component containing 0 and y, cardinality is at least `|y|_1+1`. HC18 makes this applicable almost surely in every fixed-source law. Since G<=1,

\[
\Xi_\beta(p)\le e^{-p}\left(\sum_{n\in\mathbb Z}e^{-p|n|}\right)^3
=e^{-p}\coth(p/2)^3,
\]

which verifies HC20. The familiar critical infrared bound improves the shell sum to order `p^-2` in dimension three, as stated. This improvement does not control the integral as its field variable approaches zero.

For HC22, integrate the actual finite susceptibility identity on a field interval `[epsilon,h]`, epsilon>0. The finite ratio bound supplies a row majorant

\[
\exp[-2\log\cosh(\epsilon)(|y|_1+1)],
\]

summable over y and uniform in the outer box and in the displayed field interval. It passes both the volume limit and the field integral. The resulting row is bounded by the infinite Xi-pressure row. Letting epsilon decrease to zero uses the nonnegative integral and the zero-field limit of the magnetization. This proves HC22 with an extended nonnegative integral.

At subcritical beta, Xi<=chi supplies integrability on [0,h]. At beta_c, HC20 alone does not do so, and the draft explicitly permits an infinite result. The argument never exchanges a near-critical limit with an integral through t=0. This distinction is essential and is correctly retained.

## 6. Susceptibility mixture and the integral obstruction, HC23–HC32

The endpoint prior and both current denominators in HC23 are correct. For a finite free box the one-site formula would contain `chi_H(z)/chi_H(0)`; this disappears only in the translation-invariant full-lattice limit. HC24 performs that passage first and then sums the actual source row. Tonelli gives `E^chi |C|=chi` at the fixed subcritical beta. The law is neither the FK root cluster nor the Gaussian two-endpoint mixture.

Jensen gives `Xi_beta(p)>=chi exp(-p chi)`. Finite GHS, followed by the fixed-subcritical limit, gives `P_beta(t)<=chi t^2/2`. Thus the original certificate obeys

\[
\mathfrak B\ge\frac1{h\lambda_R}\int_0^h\chi e^{-\chi^2t^2}\,dt
=\frac1{h\lambda_R}\int_0^{h\chi}e^{-v^2}\,dv.
\]

The chi in front of the finite t integral cancels the Jacobian exactly. HC26 is correct.

The integral lower bound HC27 is conservative but valid for every x>=0. On [0,1], integrating `exp(-v^2)>=1-v^2` and multiplying by `1+2x` leaves `x^2(2-x/3-2x^2/3)>=0`. For x>=1 the integral is at least 2/3, whereas `x/(1+2x)<=1/2`.

Writing `a=h lambda_R`, `D=chi/lambda_R` gives `h chi=aD`. The inherited susceptibility inequality is `D>=1/s`, with the exact `s=6(beta_c-beta)lambda_R`. Hence

\[
\mathfrak B\ge\frac{D}{1+2aD}
=\frac1{D^{-1}+2a}\ge\frac1{s+2a}.
\]

All quantities are positive, and no assumption that s is small or bounded was used. This confirms HC28.

The MUI map `x/(1-sx)` is increasing on `[0,1/s)`. If `s B<1`, replacing the actual upper-bounded response Q by B is valid, but its resulting bound is at least

\[
\frac{1/(s+2a)}{1-s/(s+2a)}=\frac1{2a}.
\]

If `s B>=1`, B itself cannot validate the sufficient transfer condition. This proves HC29 and exhausts the endpoints considered by the draft. It does not show that the physical response diverges or that its own thermal denominator is nonpositive.

The FC grid bound was checked directly from its finite definition: `2^J<=2q^(-3/4)`, so `u_j<=sqrt(2)q^(-1/4)`. Therefore `a_j<=sqrt(2)q^(1/4)->0` uniformly over the entire stated grid. This confirms HC30 without an assumption on the unknown fourth deficit.

For a hypothetical uniform cost multiplier b, the exponent becomes `-b chi^2 t^2` after GHS. The change of variables consequently introduces exactly `sqrt b` in both the integral endpoint and denominator. Repeating the same calculation gives `1/(s+2a sqrt b)` and, after admissible MUI transfer, `1/(2a sqrt b)`. The necessary size `b>=1/(4M^2u^2q_R)` follows. HC31–HC32 are conditional restrictions on this family of proposed costs; the draft does not claim the amplified cost has been proved.

## 7. The original critical singleton obstruction, HC33–HC35

For A={0}, all ordered pairs with at least one endpoint 0 contribute `2v_R(0)-1`, because the diagonal is counted once and w_R(0)=1. The surviving-pair covariance loss is nonnegative by GKS. Thus HC33 is correct. The weights increase pointwise to one, and critical susceptibility diverges, so `v_R(0)->infinity`. This proves divergence of Delta_R without requiring Delta_R itself to be monotone.

The choice `h_R=Delta_R^(-1/4)` is finite and positive, tends to zero, and has `h_R^2 Delta_R=sqrt(Delta_R)->infinity`. The hole remains the same fixed singleton at every R, so HC12 and HC14 directly imply `F_c,{0}(h_R)->0` and `S_c({0},h_R)->0`. This refutes a uniform lower comparison by any fixed positive constant times `h^2 Delta_R`, both for F and for S, over the unrestricted scales and field schedules specified in the draft.

The argument preserves the genuine critical full Gaussian source for Delta_R and the actual homogeneous field for F and S. Their difference is stated explicitly, and the false proposed comparison would have to bridge precisely these observables. The chosen normalized u_R need not lie in a bounded quartic window; therefore this counterexample does not contradict LNR or IW.

The positive-support comment is also valid. For each vacuum current, requiring all six incident counts to vanish has probability `Z_{H\setminus{0}}/Z_H>=exp(-6 beta_c)` in every sufficiently large box. The product law has lower bound `exp(-12 beta_c)`. This is a fixed finite-edge event, so local count-vector convergence passes it at criticality. It lies only in the y=0 source sector and is not a positive mass statement for a nonexistent normalized critical susceptibility mixture.

## 8. Sources personally read and limits of this vote

The following direct sources were personally read in this actor's current investigation:

* P332 EFNR main, immutable `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`, blob `33db3c7b16e49cdc48149081f70bf2f6e1fd7d93`, complete body.
* P332 ZCC main at the same immutable ref, blob `8eb785064936b2f29383ca6025a00cf3a0e805c0`, complete body after recovering the long display.
* P339 MUI main, local intake `/workspace/scratch/99a2c69f634e/intake/magnetic-upper-input.md`, complete body. Its homogeneous Theorem A, finite proof, pressure definition and susceptibility normalization were used. Its compact-source conversion and its discussion of a high-dimensional paper are not premises of HC21.
* Own B20 FC, the exact grid and its original-scale field bound were read at source lines 174–200 and 244–267 of the local published-unit file. This is a selected source read, not a new complete FC review.

The already adopted standard GKS/GHS inputs, critical continuity/zero-field uniqueness and susceptibility divergence remain explicit assumptions supplied by the retained project source chain. This actor did not freshly reread the complete primary critical-continuity paper or every paired source review. The HP/CL/NW complete-component identity was reviewed here through its explicit finite normalization in the fully read EFNR/ZCC bodies; no new whole review of each earlier ancestor is claimed.

No missing critical tail estimate, pressure-Laplace integrability at zero, macroscopic deletion loss or positive Binder floor was silently adopted. Subject to these explicit credited premises, every new implication HC1–HC35 is mathematically coherent and sufficiently justified for adoption. A different future argument may retain the surviving-vertex cost or otherwise leave the obstructed certificate family; this review does not preclude it.
