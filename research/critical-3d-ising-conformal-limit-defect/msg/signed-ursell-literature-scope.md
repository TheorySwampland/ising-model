# Signed Ursell comparison: literature scope

Research date: 2026-10-08. A bounded primary-source check did not identify an applicable theorem proving

\[
|U_4^\kappa(x_1,x_2,x_3,x_4)|\le -U_4^{|\kappa|}(x_1,x_2,x_3,x_4)
\tag{1}
\]

for arbitrary finite zero-field signed pair couplings with free boundary. This is a scope exclusion for the sources checked, not a claim that the literature contains no such theorem. No numerical scan was performed.

**Subsequent resolution in this unit.** The self-contained [four-state clock comparison](../work/signed-energy-product.md) proves (1) and the coefficient-one signed energy bound. The source discussion below records what the bounded literature check did and did not establish; it is not the current mathematical frontier.

## Primary result

Camia–Jiang–Newman, *Monotonicity of Ursell functions in the Ising model*, arXiv:2207.12247v2, defines its coupling domain by \(J_e\ge0\). Theorem 1 states coupling monotonicity on that domain; Lemma 2 also explicitly assumes ferromagnetic interactions. Neither statement compares a frustrated system to its absolute-coupling reference. Integrating the stated derivative inequality through negative couplings would leave its stated domain. [Primary text, Theorem 1 and Lemma 2](https://arxiv.org/html/2207.12247v2).

This identifies the theorem's stated scope, not a full-proof validation. A separately checked [peer-unit source audit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/cjn-restricted-colouring-counterexample.md) supplies a finite counterexample to the auxiliary restricted-colour claim in Proposition 2, equation (43), under its displayed hypotheses. It does not refute Theorem 1 or the unrestricted coefficient statement. The examined full proof is consequently not adopted here as a validated input without a repair or an independent proof. The signed-comparison scope exclusion above is independent of that qualification; Sylvester's weighted result and the four-point current identity below do not use the disputed auxiliary claim.

Sylvester, *Representations and inequalities for Ising model Ursell functions*, Communications in Mathematical Physics **42** (1975), 209–220, Theorem 3.1 on pp. 213–214, proves nonnegativity of coupling derivatives of \((-1)^{n/2+1}Z^{n/2}U_n\) for \(n=2,4,6\) in the ferromagnetic model. In particular, all Taylor coefficients at zero of \(-Z^2U_4\) are nonnegative. The theorem and its proof were inspected in the author-uploaded full text; the publisher abstract independently identifies the partition-weighted statement. [Publisher record](https://link.springer.com/article/10.1007/BF01608973), [author-uploaded primary text](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions).

For four distinct insertions, \(-Z^2U_4\) is an entire finite sum of products of unnormalized spin sums. Applying the triangle inequality to its absolutely convergent coupling series therefore gives the following consequence of Sylvester's result:

\[
Z_\kappa^2|U_4^\kappa|
\le Z_{|\kappa|}^2(-U_4^{|\kappa|}).
\tag{2}
\]

Dividing by \(Z_\kappa^2\) retains the factor \((Z_{|\kappa|}/Z_\kappa)^2\). Equation (2) is weaker than (1); the partition factor cannot be dropped from this argument.

## Normalization gap

Aizenman–Duminil-Copin–Tassion–Warzel, *Emergent planarity in two-dimensional Ising models with finite-range interactions*, equation (1.5), expresses the fourth Ursell function through a source-connected double-current sum. The identity is the relevant algebraic input, rather than a signed comparison theorem. [Primary paper, equation (1.5) and Section 2](https://arxiv.org/pdf/1801.04960).

The following finite-graph deduction makes the missing step explicit. Set \(J=|\kappa|\), \(r=Z_\kappa/Z_J>0\), and \(S=\{x_1,x_2,x_3,x_4\}\). Normalize the positive double-current weights with sources \((S,\varnothing)\), restricted to all four sources being connected, to define \(\mathbb E_{\mathrm{conn},J}\). Let

\[
\chi(n_1+n_2)=\prod_{e:\,J_e>0}(\operatorname{sgn}\kappa_e)^{n_{1,e}+n_{2,e}}.
\]

The signed-weight extension of the switching identity gives

\[
\frac{|U_4^\kappa|}{-U_4^J}
=r^{-2}\left|\mathbb E_{\mathrm{conn},J}\chi\right|.
\tag{3}
\]

This formula assumes a nonzero positive connected-current sum. If that sum is zero, the signed sum is also zero and (1) holds trivially. In the nonzero case, (1) is exactly the additional estimate \(|\mathbb E_{\mathrm{conn},J}\chi|\le r^2\). Absolute values of the current weights give only the upper bound \(1\), recovering (2). None of the checked primary statements supplies the stronger normalized phase estimate.

This literature check alone did not prove the normalized signed Ursell comparison. The later [clock theorem](../work/signed-energy-product.md) supplies an independent proof with the required normalization and gives the coefficient-one energy inequality directly. The qualification of the examined general-order CJN proof remains distinct from this new self-contained fourth-order argument.
