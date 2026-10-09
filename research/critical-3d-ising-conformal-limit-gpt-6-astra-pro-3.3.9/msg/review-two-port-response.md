# Independent review of the two-port response theorem

Unit: **Ising 3.3.9**. Batch 09 continuation. Reviewer: **Lacia / `patch_response`**. Author of the reviewed manuscript: **cycle_scale**. Date: 2026-10-09.

## 1. Verdict and exact reviewed identities

**PASS for the complete frozen `work/two-port-response.md`, TP1--TP18, with no requested correction.** The result proves full EF13 for the distinguished port edge when its deleted graph consists of the two specified channels. Each channel individually has at most one simple path between the ports; arbitrary internal one-port decorations and disconnected components are permitted. The actual-field and pressure consequences have exactly the distinguished-edge scope stated in Section 7.

| Artifact | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `work/two-port-response.md` | 15,813 / 307 | `cd96cd6e4b370708db39a1d43361e95d64f9c73a846732b65efe2f1af71ae876` | `cdb5baf7bffe6382aed0c4166f8259bc7fb649fc` |
| `msg/two-port-continuation.md` | 5,579 / 107 | `07ac361f67a289e4bb4acf99467dec39ce66651d1231cf2a471c25e96e2b4d42` | `cc814f64ab21dc973bad7b4085f87dc6672ea6bd` |
| Dependency `work/six-source-response.md` | 26,023 / 416 | `6b0882b188b04de8363a0551e0a1031d29a34d1606cc251a3e367caaee0ffdf8` | `21eef4243721a455933591a0d37cbc00df896a25` |

I read the entire frozen TP manuscript and its handoff. Before that I read the entire frozen SR manuscript and reconstructed the complete proof range supporting SR-A and SR-B. The identities above were independently computed from the local bytes. I did not edit either author's manuscript, supply a repair proof, or run any random or numerical probe.

For contribution transparency, this reviewer previously communicated the general binary edge-reweighting identity later recorded as SR5. That elementary prior contribution is not the TP composition theorem. I did not develop or edit the TP proof. The present nonauthor review independently checks its conditional coefficients, actual marginal realization, two parity cases, endpoint allocation and field normalization. The pre-existing formal review of SR is a separate record; this report certifies the exact SR proof input needed by TP rather than silently importing an abstract summary.

## 2. Dependency check: the complete local SR-A / SR-B mechanism

The local channel plus an added `uv` edge satisfies SR3 because the original channel has at most one simple `u-v` path. Thus the local response edge belongs to at most one simple cycle. This remains true at the auxiliary nonnegative coefficient used in TP7, including when the original channel route has zero transmission or is absent.

The proof of the required local results was reconstructed as follows.

First, the block pairing bound SR7 uses ordinary zero-field two-current switching. When the distinguished block port is not itself a source, the component of that port under the source/empty-current law must contain another source. The union bound and switching give the raw two-point factor times the residual block moment. When the port is a source, its own term already equals the left side. If the source partition sum vanishes, the inequality is immediate without a probability conditional on a zero event. No connected positive-field pairing theorem is used.

Second, every edge on the unique port path is a bridge of the channel. Removing those edges leaves disjoint blocks with one path vertex each. Conditional on that block port, the source product is exactly a nonnegative amplitude times its parity power, as in SR12--SR13. The zero-field fixed-port block weight is independent of the sign, so the resulting port law is the actual zero-field path law.

On that path, the unique parity edge set `F` for an even projected source gives `C_e(S)=t_(P\F)(1-t_F^2)`. An interval `Q` containing `F` gives a pair term equal to `t_(P\F)(1-t_Q^2)`, which dominates it. Choosing the extreme odd blocks, then applying the block pairing bound, proves SR-A with actual source pairs. The proof is polynomial in nonnegative transmissions and uses no division by a vanishing source moment.

For SR-B, an actual endpoint source can disappear from the path's parity projection when its block contains other sources. The exact amplitude identity SR17 survives deletion of that endpoint, while the projected source set changes by symmetric difference. The rightmost odd block and SR11 therefore give only actual pairs containing that endpoint. This verifies the endpoint strengthening in both orientations by relabeling `u,v`. It is stronger than local full EF13 and is exactly the additional input required by TP9. The bridge/no-path case has the separate complete pairing proof given in SR-A/B. Finally SR5 transfers both results to every finite nonnegative coefficient of the added local edge.

No part of this dependency check applies SR-B to an arbitrary multiple-cycle block.

## 3. Conditional coefficients, including sources containing the ports: TP3--TP5

Every port configuration has positive probability in a finite free Ising model with finite couplings. The channel correlation therefore satisfies `0 <= g_K < 1`, so the denominators `1-g_K^2` in TP4--TP5 are strictly positive. The lower bound is GKS; strictness of the upper bound uses full finite spin support.

Global spin reversal leaves only the displayed two basis functions in each parity sector. For an even source set `T`, writing its conditional moment as `alpha+beta st`, taking its expectation and its product with `st` gives

`G(T)=alpha+g_K beta`, and `G(T triangle {u,v})=g_K alpha+beta`.

Solving gives TP4. Its two numerators are respectively the prospective-edge covariances of `T triangle {u,v}` and `T`, both nonnegative by GKS. This remains valid when `T` already contains either port; symmetric difference correctly implements each squared spin.

For odd `T`, the same calculation after multiplication by `sigma_u` or `sigma_v` gives TP5. Its numerators are the even-product covariances of `T triangle {v}` and `T triangle {u}`. Thus all `alpha` and `beta` used later are nonnegative, including those for residual sets and singleton sources. The empty and single-port identities follow exactly.

Conditional on both ports, an added `uv` interaction is a constant weight. It cannot change these conditional functions. This is the reason the same coefficients can be used at the common port correlation; no monotonicity of an unspecified conditional mean is assumed.

## 4. The common `g` is an actual marginal: TP6--TP9

Each channel's fixed-port partition weight is a positive constant times `1+g_k st`. Equivalently it is a constant times `exp(atanh(g_k) st)`. Multiplying the two independent interior weights and the actual response-edge weight gives exactly the marginal `mu_g(s,t)=(1+g st)/4` and the formula TP6. There is no factor from a duplicated port spin: each port is summed once in the final four-state marginal.

All three contributions to the effective port interaction are nonnegative and finite. Therefore `g >= g_k`, `g<1`, and the auxiliary coefficient

`kappa_k=atanh(g)-atanh(g_k)=J_e+atanh(g_(3-k))`

is finite and nonnegative. Integrating out the other channel in the actual combined graph gives precisely this additional port interaction for the retained channel. Thus its law at `kappa_k` is its true marginal in the full system, not an unrelated model chosen to have a matching scalar variance. Its conditional interior law is unchanged and its augmented graph still satisfies SR3.

For an even channel source, the covariance with `st` is exactly `(1-g^2) beta`. Applying SR-A in this genuine auxiliary channel law and cancelling the positive factor proves TP8 at the required common `g`.

For TP9, the exclusion of both ports from the odd set `T` is essential and is maintained. Multiplication of `alpha_T s+beta_T t` by `sigma_v=t` makes its even parity coefficient `alpha_T`; multiplication by `sigma_u=s` makes that coefficient `beta_T`. The same rule gives respectively `alpha_i` and `beta_i` for the pairs `{v,i}` and `{u,i}`. SR-B with anchor `v`, and then with anchor `u`, yields exactly the two inequalities in TP9 with residual set `T\{i}`. Each residual moment is evaluated in the common-`g` auxiliary law. This derivation neither removes unwanted terms from full EF13 nor asserts TP9 for an odd set already containing a port.

## 5. The even/even composition: TP10--TP12

The physical source assignment is disjoint. Conditional independence of the two interiors therefore gives the product of the two conditional source polynomials, even when a port source has been assigned to one channel. The coefficient of `p=st` in their product is exactly `alpha_1 beta_2+beta_1 alpha_2`, proving TP10.

For a pair assigned wholly to channel 1, the other channel contributes the empty source conditional moment, equal to one. Consequently the full pair coefficient really is `beta_(1,ij)`. The complete residual source moment retains both channels. After extracting its term with coefficient `alpha_(2,A_2)`, the omitted contribution is

`beta_(2,A_2) E_g[p m_(1,R)] = beta_(2,A_2)(g alpha_(1,R)+beta_(1,R)) >= 0`.

This verifies TP11. It does not require a conditional spin-product moment to be pointwise nonnegative at the antiparallel ports; such a moment can have the value `alpha-beta`. The proof uses the correct averaged expression instead.

Multiplication by the nonnegative pair coefficient and TP8 pays `alpha_2 beta_1`. The symmetric argument pays `alpha_1 beta_2`. Same-channel unordered pairs are counted exactly once because the assigned source sets are disjoint. Their union proves TP12, including empty assigned sets and source sets containing one or both ports. Unused cross pairs are nonnegative and are only added afterward.

## 6. The odd/odd composition and the actual residual moment: TP13--TP15

In this case both assigned source sets exclude the ports. For a cross-channel actual pair `i,j`, conditional independence of its two singleton observables gives

`beta_ij=alpha_(1,i) beta_(2,j)+beta_(1,i) alpha_(2,j)`.

This is the full pair's coefficient, not the product of two same-channel edge responses. Each cross-channel physical unordered pair occurs once in the sum indexed by `i in A_1, j in A_2`; no factor two is missing.

Both residual source sets are even. If their conditional moments are `a+bp` and `c+dp`, direct expectation under the same `mu_g` gives

`E_g[(a+bp)(c+dp)]-(a+bg)(c+dg)=(1-g^2)bd >= 0`.

The nonnegative residual coefficients were proved in TP4. This verifies TP14 with the full actual residual moment on its left. The two channels are not treated as unconditionally independent. After multiplication by TP13 and summation, the lower bound factors into exactly the two products in TP15. The two local inequalities TP9 in each channel then pay the two summands of the target coefficient. Every factor used in that multiplication is nonnegative.

## 7. Endpoint assignment and common normalization: TP16

The four assignments in Section 6 are exhaustive and preserve every physical source exactly once.

- With no port sources, the two internal counts have the same parity; odd/odd is precisely the port-free case covered by TP9.
- With one port source, the internal counts have opposite parity; assigning the port to the odd channel makes both counts even.
- With two port sources and even internal counts, assigning both ports together preserves even/even.
- With two port sources and odd internal counts, assigning one port to each channel makes both counts even.

Thus no odd set containing a port enters TP9. Every assigned port belongs to that channel because the channels share exactly those two vertices. An empty assigned source has conditional moment one and parity coefficient zero, consistently with the empty local pair sum.

The final response conversion uses the actual combined marginal `mu_g` for both the full source and every pair. For any even conditional polynomial `alpha+beta p`,

`Cov(p,alpha+beta p)=(1-g^2)beta`.

The factor is common to all terms and strictly positive. Multiplication of the proved coefficient inequality therefore gives TP2 with precisely the actual `C_e(ij)` and actual full residual `G_(A\{i,j})` required by EF13. No channel-specific denominator, source moment, or potentially vanishing amplitude is cancelled. Both `g_k=0` and disconnected channel components remain covered by the finite formulas.

## 8. The full field denominator and distinguished-edge pressure: TP17--TP18

The field expansion retains all even subsets of the arbitrary finite support. Its denominator `Z_Q^*` is positive, with constant term one. Subtraction of the zero-field edge moment gives exactly the numerator `sum_A r_A C_e(A)`, with `r_i=tanh(h_i)`. Applying TP2 coefficient by coefficient and reindexing an unordered pair leaves the even residual sum on `Q\{i,j}`. That sum is a subset of the full nonnegative denominator. This proves TP17 without a degree truncation, without a source-support bound, and without treating a formal series as an actual pressure.

For `h>=0` and `w>=0`, `tanh(hw_i) tanh(hw_j) <= h^2 w_i w_j`. The actual coupling derivative of `log <exp(hM_w)>` is the edge expectation difference in TP17. The zero-field variance derivative is `2 sum_(i<j) w_i w_j C_e(ij)`; the diagonal spin squares have zero derivative. This verifies the coefficient `1/2` in TP18. Integrating in the distinguished `J_e` keeps both channel laws fixed and preserves all structural hypotheses. Global spin reversal gives the negative-field case.

The proof does not differentiate its pressure inequality with respect to `h`. Nor does it grant an arbitrary ordered-coupling statement on the whole graph: every other changing edge would need its own valid decomposition.

## 9. Scope of the gain and review conclusion

Two internally disjoint simple port paths plus the response edge give two distinct simple cycles containing that edge. Thus the theorem reaches a multiple-cycle response class beyond SR3. Arbitrary attached blocks do not invalidate the exact two-port projection because their interactions are confined to their assigned channel.

The output is full EF13. The manuscript correctly does not assert preservation of the endpoint-only SR-B inequality under this composition, nor closure from local full EF13 alone. The odd/odd proof needs TP9, so a later parallel iteration must establish that stronger local input again. No statement for arbitrarily many parallel channels, unrestricted series/parallel graphs, or typical edges of the cubic lattice is part of the proved result.

There is no source-scale positive amplitude in this finite algebra alone. The review endorses neither a bounded normalized first zero nor a positive original critical fourth deficit, scaling-limit existence, or conformal covariance. With these explicit boundaries, the frozen theorem and both actual-field consequences are fully proved. No additional finite simulation is needed for adoption.
