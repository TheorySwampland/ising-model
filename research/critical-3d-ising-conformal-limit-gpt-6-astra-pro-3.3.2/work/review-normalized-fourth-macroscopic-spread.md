# Independent review: macroscopic spread of the normalized fourth defect

Unit: Ising 3.3.2. Research batch 22. Reviewer: independent non-author agent `early_unit_audit`.

**PASS for MS1–MS19 and the stated off-full-diagonal tangent consequence.** The complete [main manuscript](normalized-fourth-macroscopic-spread.md) was read at **15413 bytes**, SHA-256 **`f047ea493edce954fb42ea079de8446dd004d58236955dd31993ae8931809f1c`**, Git blob **`8e7b30a201b60e074f42aa5628c495d289e46b01`**. The actual-law common-center identity, both logarithmic-mean endpoints, the lower-density calculation, tail cutoff, and weak-limit direction were independently reconstructed. No mathematical correction is required.

The theorem yields macroscopic relative spread for the **defect-normalized four-endpoint probability** on a positive density of scales and at least one corresponding normalized fourth-kernel tangent. It does not yield a nonzero unnormalized fourth amplitude or exclude partial diagonals.

## 1. Source boundary and what was reread

The pre-batch-21 inputs are frozen at actual main `18cfbfb38e5737cf6ed73278376a59634ab1a7a2`. The batch-21 Schwartz theorem is bound separately. The local exact bytes were independently rehashed against all displayed own-source Git blobs:

| Source | Git blob | This review's direct reading |
|---|---|---|
| `gaussian-law-flow-gradient-energy.md` | `40df2e0064ab7415e42bf4893a81209dc0cc439c` | Complete §§5–6, especially (5.1), (5.2), (6.1), (6.2a), (6.3) |
| `uniform-real-tilt-cumulant-control.md` | `270f374874618814535de6ba772aaec37ca1dda6` | Definitions and input sign; complete UD1–UD7 and their mean/density context |
| `signed-cumulant-current-response.md` | `fafd932a14bc0fdf3802e24edbad2d1cff3b8357` | Complete finite repeated-label switching argument (1.1)–(1.5); common-center (5.1)–(5.7) and differentiated-error justification |
| 3.3.3 `gaussian-heat-scale-bridge.md` | `e6ef035f99f0058436c54cf3563d6a8c9a8a991e` | GHSC5–GHSC10 were read and reconstructed in the immediately preceding AL review, within its complete reading through GHSC20 |
| `schwartz-defect-tangent.md` | `27ef8230523c78b41ca443801188119f90d42d78` | Positive envelope and original normalization in §§1–2; complete §5, SD18–SD20, plus the correction/scale scope through SD23 |
| `complete-source-separation.md` | `88943b1c8af6720db554adff6dc7441f037b48b7` | Statement and equation-location check of existing mesoscopic/separation scope; not a fresh full proof audit and not used to prove MS5–MS8 |

The Schwartz file's SHA-256 is `119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79`, agreeing with the manuscript. The original susceptibility and inherited Binder lower estimate are retained inputs of the old flow theorem. This review recalculates their use in its numerical mean interval; it does not claim a fresh audit of the entire historical native-capacity chain. Likewise the author's bounded priority check is recorded as its own check, not adopted as a proof or repeated here.

## 2. Original probability, repeated labels and current-law scope

The finite switching proof treats a repeated pair as an empty parity source but retains its marked vertex. Its total-current coloring argument gives

\[
-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
=2G_{ab}G_{cd}\,P^{ab,cd}(a\leftrightarrow c),
\]

including coincidences. Thus `0≤K_4≤2` and the fully repeated coefficient equals 2. Passing fixed spin tuples through free volume produces the actual critical tensor. No global current event is passed under local convergence in the new proof.

The Gaussian weights in MS2 sum to exactly `\mathcal K_N=V_N²B_N>0`; diagonal terms ensure positivity at each fixed N. Therefore Π is a genuine ordered-endpoint probability with every repeated tuple retained. It is the fourth-defect weighted law. Neither `Q_w`, an IIC law, nor the component law in the weighted-clock result is substituted for it.

The relative radius identity is algebraic:

\[
\sum_{i=1}^4|x_i-\bar x|^2
=\frac14\sum_{i<j}|x_i-x_j|^2.
\]

The factor `1/4` in U is consequently correct. It vanishes exactly on the full four-point diagonal. An event `U≥1` means that at least one pair separates; it says nothing about every pair separating.

## 3. Exact conditional center and the rooted-law distinction

The ordered change of variables `x_i=a+v_i`, `v_1=0`, has multiplicity one. Translation invariance places the cumulant at `(0,v_2,v_3,v_4)`. Completing the Gaussian product gives the full lattice center factor

\[
\Theta_N(\bar v)=\sum_{a\in\mathbb Z^3}
e^{-2|a+\bar v|^2/N^2}.
\]

Its Poisson series has prefactor `(π/2)^{3/2}N³` and nonzero-mode decay `exp(−π²N²|m|²/2)`, as stated. The logarithmic derivative of this series has an additional polynomial N factor, absorbed into a smaller exponential. A uniform denominator lower bound at sufficiently large N makes the logarithmic derivative `3+O(e^{-cN²})`, uniformly in the lattice phase.

On the original discrete conditional-center law, the same derivative is exactly the mean of `4|a+\bar v|²/N²`. Direct differentiation of the original source sum, justified by `K_4≤2` and Gaussian absolute summability, gives its total radial moment. Splitting total radius into common center plus relative radius proves MS12 with the **actual** relative-tuple marginal. The uniform phase error may be averaged under that law without loss and without a reciprocal Binder factor.

MS12a correctly records why the old rooted relative law is not identical to this marginal. Its Radon–Nikodym derivative is `(1+a_N(v))/(1+E_hat a_N)`, and its supremum deviation from one is exponentially small. The rooted normalization is at least 2; the nine-dimensional Gaussian quadratic form has a positive minimum eigenvalue. Hence its relative-radius first moment is bounded by `CN⁹`. That bound is deliberately crude but sufficient to absorb the density discrepancy into a smaller exponential. The actual mean q and the UD7 rooted mean therefore differ negligibly. The new direct center proof would also establish the needed identity without this comparison; no change of law is hidden.

## 4. Old mean interval and the exact density computation

The response d is the negative cumulant with two signed Gaussian-gradient slots and two positive Gaussian slots. Its nonnegativity comes from the adopted fixed-pair Hessian: differentiate the scalar covariance maximum in an arbitrary signed field direction, then contract the two marked sites against positive source coefficients. Entrywise four-point negativity alone would not give this sign after multiplying signed gradient coefficients. MS13 keeps the correct source-normalized d and the original `B_N`.

In the old flow, `\dot B=4cB−12d+e`, `\dot{\log V}=2k`, and `c+k=3`. Therefore

\[
\dot{\log(V^2B)}=12-12d/B+e/B,
\]

exactly MS13. The inherited `N^{3/4}log(2+N)B_N→∞` makes `e/B` absolutely integrable in logarithmic scale because e is exponentially small.

The retained primitive identity is

\[
\int_{t_0}^{T}d_{e^t}/B_{e^t}\,dt
=(T-t_0)-\frac16\log(V_{e^T}/V_{e^{t_0}})
-\frac1{12}\log(B_{e^T}/B_{e^{t_0}})+O_{t_0}(1).
\]

Using `V_N≤CN⁵`, `B_N≤2` gives the lower mean `1/6`. Using the strict all-scale variance lower exponent `13/3` and the retained Binder lower exponent `−3/4`, with their sublinear logarithmic remainders, gives
`1−13/18+1/16=49/144`. Neither endpoint is improved or newly asserted by MS.

Combining this with the actual-law center identity yields

\[
q_N=9-12d_N/B_N+\eta_N,
\qquad\int|\eta_N|\,dN/N<\infty.
\]

Thus q is nonnegative by its probability definition, bounded above by `9+|η|`, and its limiting average lies between `9−12(49/144)=59/12` and `9−12(1/6)=7`. The sign of the integrable error is not assumed.

For `0<a<59/12`, the pointwise upper bound

\[
q_N\le a+(9-a)1_{\{q_N\ge a\}}+|\eta_N|
\]

gives the lower-density statement after averaging. More explicitly the finite-interval density is at least the averaged q minus a and the averaged error, divided by `9−a`; taking the lower limit preserves the required inequality. With a=2 this is `(59/12−2)/7=5/12`. Changing the finite starting point leaves that density unchanged. Locally dominated positive Gaussian sums and the positive denominator make q continuous, so the selected set is measurable. There is no inference that every large scale belongs to it.

## 5. The uniform exponential tail gives the advertised mass

The GHSC convolution proof retains original unnormalized fourth-source functionals. Positive-cone subadditivity and translation invariance give `q_4(p*w)≤q_4(w)`, while the exact Gaussian square completion gives `w_{√2N}≤3p_N*w_N`. Raising to the fourth power yields `\mathcal K_{√2N}≤81\mathcal K_N`. Multiplying each original Gaussian leg by `exp(|x_i|²/(4N²))` is precisely that widening. Hence MS17 has no factor `B_N^{-1}` and holds for the actual Π at every N≥1.

Since U is at most the total radial energy, `E e^{U/4}≤81`. For `L≥4`, the function `u e^{-u/4}` decreases above L, giving

\[
E[U;U>L]\le81L e^{-L/4}.
\]

At L=64 this is below one half; for instance `e^{16}≥16^6/6!>2·81·64` is already a sufficient exact series comparison. For a selected scale, `EU≥2`. The below-one part contributes at most 1, the middle part at most `64P(U≥1)`, and the far part at most `1/2`. Thus `P(U≥1)≥1/128`. This argument controls the far-tail contribution explicitly and does not infer a probability lower bound from the mean alone.

There are six pair distances. If all six were below `√(2/3)N`, then `U<1`; taking the contrapositive proves the claimed existence of one separated pair, with its exact constant.

## 6. Positive tempered tangent and the Portmanteau direction

Positive lower logarithmic density supplies an unbounded sequence in `E_2`. The already proved SD compactness applies to that sequence. Its uniform polynomial weighted mass bound gives a positive Radon subsequential limit and convergence on all Schwartz tests; the Gaussian product remains normalized to one. This extraction does not assume `B_N` has a positive limit.

The rescaled Π probabilities satisfy exactly

\[
\mu_N=\left(\prod_i g(u_i)\right)\mathfrak T_N.
\]

For compactly supported continuous tests, smooth approximation and the uniform local mass bound identify the vague limit as `(∏g)\mathfrak T`. The exponential radial bound gives uniform tightness and no loss of probability at infinity. Equivalently the preserved Schwartz Gaussian-product integral is one. Thus the passage is weak convergence of probabilities, rather than an unsupported application of a probability theorem to unweighted infinite measures.

The event `{U≥1}` is closed. The closed-set direction is

\[
\mu\{U\ge1\}\ge\limsup_j\mu_{N_j}\{U\ge1\},
\]

which is the direction required for MS8 and retains the lower mass `1/128`. An open-set inequality would not justify the same step. The subsequent compact witness is also valid: choose a fixed cube with omitted mass below `1/256`, use tightness for the limit, and retain positive mass on its compact intersection with `{U≥1}`. A smooth cutoff equal to one there and supported in `{U>1/2}` exists. Multiplying by the Gaussian product gives a Schwartz witness for the unweighted tempered kernel away from the full diagonal.

This is compatible with simultaneous translation invariance of `\mathfrak T`; only its Gaussian-weighted probability is spatially centered. If `B_N→0` on the entire tail, the chosen sequence is Gaussianizing as well and the existing SD first-correction interpretation applies. A previously chosen isolated Gaussianizing subsequence need not intersect the density set. The manuscript explicitly retains that restriction.

## 7. What the conclusion does and does not exclude

The actual theorem excludes concentration on the full four-point diagonal at every large scale and supplies at least one off-full-diagonal normalized fourth tangent. It does not prove that each proper pair diagonal has zero mass, that all four endpoints are distinct in the limit, or that every tangent has this property. Two coincident pairs at separated locations are fully consistent with it.

The older mesoscopic bounds retain their `B_N^{-1}` cost when the radius is a fixed continuum fraction of N; the new density argument does not remove that factor or claim the old separation estimates as new. Likewise source-mass lower tails of augmented components are not inserted into Π. Most importantly, Π and the kernel both divide out the unknown amplitude B. Their macroscopic spread cannot on its own provide a positive unnormalized Binder amplitude, a sign for the radial primitive, a unique field law, or conformal covariance.

Within these limits all constants, source attributions, probability laws and limit orders in the frozen manuscript pass independent review. No numerical checker or simulation was used as proof.
