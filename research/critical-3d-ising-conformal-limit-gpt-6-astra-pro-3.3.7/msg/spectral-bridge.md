# Spectral bridge handoff

**Unit:** Ising 3.3.7, batch 004.  
**Author:** spectral_bridge.  
**Snapshot:** `3a3508a4335e81173eb42b3517cce6b2e4fddad2`.  
**Status:** the complete [independent root review](spectral-bridge-review.md) returned **PASS** for the final manuscript and exact checker. The SB30 orthogonality explanation below was added for clarity; its inequality was unchanged.  
**Inputs:** ENTRY.md, input/problem.md and input/README.md read completely. AGENTS.md read; AGENTS2.md not read. Only the assigned four new own-unit files were written. No remote operation was performed.

## Main retained result

On the exact full critical cubic lattice, for every fixed real `ℓ¹` source,
\[
 \langle F_a,HF_a\rangle=\nu\sum a_x^2,\qquad
 \|HF_a\|_2^2=(\nu-6q)\sum a_x^2+q\sum_{x,j}(a_{x+e_j}-a_x)^2,
\]
and the bulk coefficient is strictly positive:
\[
 \nu-6q\ge k_*=3c_5^2\operatorname{sech}^{10}(6\beta_c)>0,
\qquad
 c_5=\frac{\tanh^5(2\beta_c)}{2(1+\tanh^2(2\beta_c))(1+3\tanh^2(2\beta_c))}.
\]
The proof conditions on one parity, uses conditional independence of the other parity, and retains degree-five orthogonal products. Distinct centers share at most two neighbors; hence their five-neighbor products cannot cancel. The third spectral moment is at most `(1+6 tanh βc)^2 sum a_x^2`, directly by the conditional Dirichlet form of the local force.

For the original variance-normalized Gaussian source, `S_N=sum a_N,x^2→0` and `d_N=νS_N`. The energy-weighted source spectral measure has a fixed positive mass in a fixed compact microscopic-rate interval. Its ordinary source mass is of order `d_N`, while its contribution to the squared norm of `HY_N/d_N` diverges as `1/d_N`.

The exact minimization
\[
 \inf_{\lambda>0}\frac{\|HY_N-\lambda Y_N\|_2^2}{\lambda^2}
 =1-\frac{d_N^2}{\|HY_N\|_2^2}\longrightarrow1
\]
rules out strong relative `L²` eigenfunction approximation of the **unfiltered source under the actual generator**, at every deterministic change of clock. It does not rule out a static Gaussian law, a Gaussian process limit, or a corrected source/different limiting operator.

## Scalar interface and the remaining gap

The actual carré du champ is `Γ_N=R_N,0=sum a_N,x^2(1−σ_x m_x)`. Tail triviality gives local covariance decay; the Gaussian coefficient square weights then give `Γ_N/d_N→1` in `L²`, without a rate. Conditional integration plus the trapezoid error yields
\[
 |E[(HY_N/d_N)g(Y_N)]-Eg'(Y_N)|
 \le\gamma_N\|g'(Y_N)\|_2+\frac{r_N}{3}\|g'''\|_\infty,
\]
where `γ_N=||Γ_N/d_N−1||_2→0`, and `r_N=sum a_N,x^4/S_N→0`.

The cubic jump correction is exact, giving
\[
 E[(HY_N/d_N-Y_N)(Y_N^3-3Y_N)]
 =D_N+3\operatorname{Cov}(\Gamma_N/d_N,Y_N^2)-2r_N.
\]
Thus the cubic pairing equals `D_N+o(1)` and, via retained RS18, is minus three times the late response configuration bias on the record scales. It still has no proved positive amplitude. The strong-force divergence must not be confused with a lower bound on this scalar pairing or on the nonlinear conditional projection `E[HY_N/d_N | Y_N]−Y_N`.

## Exact finite check

Command run once:

```sh
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/spectral_bridge.py
```

Outcome: PASS, using only Fraction arithmetic.

- 192 Walsh states across three rational coupling parameters; 18 degree-five coefficient checks and three degree-six zero checks.
- 1,024 product states for two centers sharing two neighbors, with unequal biased conditional means and center coefficients of opposite sign; all 12 degree-five coefficients, their norms/means, four cross-orthogonality checks, and the positive Bessel bound checked exactly.
- Geometric collision checks over finitely many displacements supplement the complete geometric proof.
- 256 free-cube configurations; all 64 ordered force/spin and force/force pair identities, two source coefficient choices, first three generator moments, and the exact cubic correction checked. The cube has degree three; the six-neighbor lower bound is explicitly not claimed for it.

The checker supports local algebra only. The full-lattice parity proof, the fixed `ℓ¹` passage, the self-averaging argument, and the spectral asymptotic require the manuscript proof. There was no repeated numerical search.

## Source and review point

New candidate source: Azmoodeh–Campese–Poly, *Fourth Moment Theorems for Markov Diffusion Generators*, `https://arxiv.org/pdf/1305.5469`, retrieved PDF marked v1. Read Definition 2.2; the diffusion assumption at the start of Section 3; Theorem 3.2 with proof; Corollary 3.3. Root-usable web refs after opening itself: `turn106view0`, `turn110view0`. No external theorem is applied to Ising; the relevant unproved eigenfunction assumption is excluded here.

Own dependencies: semigroup-stein Section 5 (closed form, tail triviality, positive-source moment bounds), response-scales RS10/RS12/RS18, and time-response TR2 only for the final mixed-spectrum observation. No other unit result was newly imported; the already adopted unit 2 filter was not reconstructed.

Please review especially:

1. The coefficient remains `−a_o c5` after biased centering, because the six-neighbor conditional mean has no degree-six term.
2. Five-neighbor sets from distinct centers cannot coincide; conditioning either parity and averaging the two lower bounds gives the factor three.
3. The fixed-source graph-norm/form-norm truncation justifies `D(H^{3/2})` without a finite-volume dynamics or inverse.
4. SB11 is the third spectral moment, with no unsupported global generator norm.
5. The energy-weighted spectrum differs from the variance and time measures.
6. SB24 uses the actual `Γ_N`, not the different conditional average `sum a²v`; its exact cubic correction is negative.
7. Strong raw-force failure is not a claim against every Gaussian scaling limit or projected generator.

## Frozen artifact hash

During independent review, root asked how the constant `sqrt(15)` in SB30 follows. The manuscript now makes explicit that `E[(B_N−Y_N)Y_N]=0` removes the linear Hermite term before Cauchy-Schwarz, so the tested polynomial is `Y_N³`, with norm at most `sqrt(15)`. Root confirmed this; it was an explanatory clarification, not a changed inequality or a failed mathematical claim.

| File | SHA-256 |
| --- | --- |
| `work/spectral-bridge.md` | `602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5` |
| `check/spectral_bridge.py` | `29390c906a16be95518cb7d4d63da66a4c0d40fef48f3e13719a9110e6374de0` |
| `check/spectral_bridge.json` | `1c447e55552f8681ba816a5186ada0bfc83b207c3c37fe6fec5709c42bf02089` |

### Publication display repair

The publication integrity gate found one form-feed control byte (`U+000C`) at the beginning of the intended LaTeX fraction command in SB24. Root repaired it to the literal command `\frac`, restoring the display of the already reviewed `r_N/3` term. The final manuscript is 21954 bytes, with the hash in the table above. The coefficient, inequality and proof did not change.

The author independently checked that reversing this unique display repair in memory gives the complete preceding 21953-byte manuscript and exactly its mathematical-review freeze hash `0d51e0840a2b375721a81fcff0f59af7ea9b07c09f22fa4bd37e721f6ba02b5b`. The independent root review extends PASS to this repair; its appended version record has SHA-256 `f17a2c856e590a18965542beb7052dc4f8e8667d350e779220cfa1bbae47c590`. The checker and saved output are unchanged, and neither the proof nor the finite checks were rerun.
