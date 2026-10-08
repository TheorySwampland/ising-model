# Independent review of exchange and plaquette response

Date: 2026-10-09. Reviewer: /root/weyl_contact. Reviewed the complete first ready version of [exchange-stress.md](exchange-stress.md), then reread the author's strengthening of §6 to arbitrary overlapping Schwartz probes. No changes were made to the author file. This review independently derives the finite variable-change directions, the physical normalization, the source collision orders, the stress-residual sign, and the finite-volume passage. It does not independently prove the one-bump moment premise.

## Verdict

The claims E4–E28 used in the branch's stated scope are correct. In particular the plaquette sign and the factor 1/(2a²) are fixed consistently by the definition of the forward spin permutation; its limit is the stated divergence-free first-order source action. No actual response is proved to vanish. The revised §6 derives the required collision budget before extending E26 and E28 to arbitrary fixed overlapping Schwartz probes; that strengthening is valid under the same uniform seminorm bound M.

The independent checks below do not use the author's rational enumerations as proof. No repeated finite test run was needed after these derivations resolved the concrete sign and normalization risks.

## 1. Radon–Nikodym directions

For a map T on configurations, the pushforward law has density μ(T^{-1}σ)/μ(σ). Consequently

$$
\left\langle\frac{\mu(T^{-1}\sigma)}{\mu(\sigma)}F(\sigma)\right\rangle
=\langle F(T\sigma)\rangle.
$$

This reproduces E19 with its displayed sign. In the author's convention
(T_\pi\sigma)_{p_k}=\sigma_{p_{k-1}},
so the inverse configuration used in the density has spin σ_{p_{k+1}} at p_k. The four interior square edges are permuted as a set. Only the external energy changes, giving
βΣ_kA_k(σ_{p_{k+1}}−σ_{p_k}), exactly E18. Reversing the convention for T without reversing the density would flip the advection; the manuscript does neither.

For a transposition T=T^{-1}, the internal bond product stays fixed and the external change is
β[(σ_y−σ_x)A_e+(σ_x−σ_y)B_e].
This gives E4–E5. On the opposite-spin fiber, with m=tanh β(A_e−B_e),

$$
R_e-1=-\frac{2\sigma_xm}{1+\sigma_xm}
=-2m\frac{\sigma_x-m}{1-m^2},
$$

while same-spin fibers give zero. Thus E6 is correct, including the zero-field fiber. No division by m is justified or used.

The two adjacent three-dimensional stars have twelve distinct vertices; the four plaquette vertices have sixteen distinct external nearest neighbors, hence twenty vertices in total. These support counts concern the infinite cubic local geometry, and the stipulated free box contains those complete neighborhoods.

## 2. The swap gives a weighted Laplacian at a^{-2}

One swap changes a linear probe by
b(σ_y−σ_x)(f_x−f_y).
The coefficient of σ_x in its undirected edge sum is
c_{x,i}(f_{x+e_i}−f_x)+c_{x-e_i,i}(f_{x-e_i}−f_x).
This is exactly L_{c,a} in E9, with no orientation sign ambiguity.

The plus and minus midpoint terms are exchanged under a↦−a. Their sum is therefore even in a. Expanding the second-order term gives

$$
L_{c,a}f=a^2\sum_i(c_i\partial_i^2f+
\partial_ic_i\partial_if)+O_{\mathcal S}(a^4).
$$

This independently gives E11 and the single-source part of E13. The stated continuous Schwartz seminorm moment bound controls Φ_a of the O_{\mathcal S}(a^4) function, so after a^{-s} the error is O(a^{4−s}). A merely fixed-probe moment bound without that seminorm control would not be enough for this specific rate, but the manuscript explicitly assumes the stronger M and points to its derivation.

Every changed linear probe is bounded by C|b_a|a because f is smooth and the swap displacement is a. An n-fold product term with k≥2 changed probes has O(a^{-3}) possible weighted edges and prefactor a^{-s}. Its expectation is bounded by
C a^{-s-3}(|b_a|a)^k
using Hölder on the unchanged probes. Under |b_a|a≤1 this is bounded by the k=2 term, giving b_a²a^{-s-1}. Thus both rates E13 and E14, and the comparison with the old a^{-1} translation score, have the correct powers. Overlapping probes cause no exception.

## 3. Independent plaquette coefficient derivation

Fix physical z and abbreviate
h_{\pm\pm}=h(z±ae_i/2±ae_j/2).
The four plaquettes containing z place its spin successively in slots p_0,p_1,p_2,p_3. Their contribution to its test-function coefficient is

$$
\begin{aligned}
(A_{h,a}f)(z)={}&
h_{++}(f_{+i}-f_{+j})
+h_{-+}(f_{+j}-f_{-i})\\
&+h_{--}(f_{-i}-f_{-j})
+h_{+-}(f_{-j}-f_{+i}).
\end{aligned}
$$

Therefore the +i edge coefficient is h_{++}−h_{+-} and the +j coefficient is −h_{++}+h_{-+}, as in E22. The four coefficients sum to zero. The coefficient of each directed edge is opposite to that of the reversed edge, because its two plaquette contributions exchange orientation. Thus A1=0 and A is skew with respect to counting measure.

The i contribution has second-order expansion
2a² h_j f_i+a²h_{ij}f.
The j contribution has expansion
−2a² h_i f_j−a²h_{ij}f.
The mixed terms cancel. The full expression is even under a↦−a, so no cubic term remains. Hence

$$
A_{h,a}f=2a^2(h_jf_i-h_if_j)+O_{\mathcal S}(a^4).
$$

This establishes the sign and factor 1/(2a²) in E20–E24 independently of a finite enumeration. The simple witness h=z_j,f=z_i gives A/(2a²)=1. The nonzero truncation witness h=z_iz_j,f=z_i² gives 2z_i²+a²/2; expanding the four terms above reproduces the author's value.

For the product source, each finite forward or backward four-cycle changes a linear smear by O(|b_a|a). There are O(a^{-3}) weighted plaquettes and the prefactor is a^{-2}/2. The k-fold change bound is therefore C a^{-5}(|b_a|a)^k. Its k=2 value is C b_a²/a³. The single-source Taylor error is O(a²) by M. These prove E25 with its stated full overlap allowance.

## 4. Sign of the old-score matching and the stress residual

For v_h=h_je_i−h_ie_j, div v_h=0. The one-field part of the old score gives
−Σ_r⟨Φ_a(D_a^{sym}·(v_hf_r))Π⟩.
For overlapping probes the author now expands its exact flip action. The k≥2 term has coefficient (−1)^{k+1}2^{k−1}b_a^k and local sum Σ_xg(ax)σ_x^{k+1}(Aσ)_x. When k is even, reversing the bond orientation produces the bounded difference quotient of gv_j multiplying σ_xσ_{x+e_j}; when k is odd, summation by parts moves the difference onto gv_j. Each local sum is therefore O(a^{-3}). The explicit |b_a|≤1 assumption makes the finite higher-k sum O(b_a²a^{-3}). This agrees with the independently derived general overlap formula in the Weyl companion note.

The continuous Schwartz seminorm control changes the single-source discrete derivative to v_h·∇ with error O(a²). E25 therefore implies A_{ij,a}(h)+P_a(v_h) has the E26 error, with the plus sign displayed, for arbitrary fixed overlap as now stated.

For the forward convention E27, exact summation by parts gives

$$
a^{-1}\sum_xv_j(ax)
[Q_{ij}(x)-Q_{ij}(x-e_i)]
=-\sum_x(\partial^+_{i,a}v_j)(ax)Q_{ij}(x).
$$

Thus R=P−ΣQ∂^+v. Substituting P=−A plus the already controlled source error makes R vanish precisely when the pairing of A+ΣQ∂^+v vanishes. The sign in E28 is correct. The author rightly leaves the lattice difference on the uncontrolled stress test: replacing it with a continuum derivative from coefficient smoothness alone would require an unproved stress bound.

## 5. Conserved mass and scope of the conformal obstruction

Each finite spin permutation preserves the total spin and annihilates a linear test function constant on its moved vertices. For the smooth first-order limit here, both A1=0 and A*1=0 persist, so a first-order action v·∇ must have div v=0. This is consistent with E2 and E23. It cannot equal the full scalar-primary SCT test generator, which has a nonzero multiplication term on a locally constant test function.

This inference is limited to the fixed-spin permutation construction and the explicitly controlled smooth stencil. It does not exclude auxiliary degrees of freedom, field-normalization responses, or a different singular coefficient regime. The manuscript explicitly preserves those possibilities and does not infer a counterexample to the original Ising question.

## 6. Free infinite-volume order

At fixed a the nonzero coefficient set of c or h contains finitely many edges or plaquettes. Choose the free box beyond this set and all its one-step neighborhoods. First truncate the Schwartz probes, so every term of the finite variable-change identity is local. The prescribed free Gibbs limit then passes every identity. At fixed a, |Φ_a(f)|≤|b_a|Σ_x|f(ax)| is a finite deterministic bound, so removing the probe truncation is legitimate by domination.

The subsequent estimates use the infinite-volume assumption M uniformly in a; they do not exchange the growing source support with the outer-box limit. Signed weights are only linear combinations of exact responses. The manuscript does not misidentify them as positive Markov rates, nor does it replace an O(1) microscopic energy increment by a linearized Gibbs exponential.

No correctness revision is required for the checked claims. The initial review suggested clarifying the disjoint-source scope in E28 or proving its overlap extension. The author chose the latter, supplied the full parity-dependent collision calculation in §6, and the reviewer read that addition and checked its coefficient and powers. The scope issue is resolved without changing the stated error.
