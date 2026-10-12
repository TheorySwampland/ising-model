# The unclosed cross term in adding a degree-two spin

Ising 3.3.2, 2026-10-12 UTC. Author: /root/same_width_independent_review, in formation. This separate exploratory note does not modify the frozen CR or TB manuscripts and does not assert a new graph theorem. All algebra here is analytical; no mathematical program or numerical search was run.

The frozen TB successor proves the strong raw covariance property S on finite forests and unicycles, and the edge property P on finite graphs whose blocks have cycle rank at most two. This note identifies exactly why its leaf proof is not automatically a degree-two-vertex proof. The diagonal cases are controlled by S and the ordinary pointed Gaussian inequality, but an additional mixed-anchor term is left without a sign.

## 1. The genuine marginal and the coefficients

Add a new spin x to a finite zero-field ferromagnet through two distinct old vertices u,v, with couplings J_1,J_2 at least zero. Summing over x adds the nonnegative effective coupling

\[
 \lambda=\tfrac12\log\frac{\cosh(J_1+J_2)}{\cosh(J_1-J_2)}
          =\operatorname{arctanh}(\tanh J_1\tanh J_2)
\]

to the old u-v coupling, with a spin-independent partition factor. Let G and D denote correlations and pair covariances in this **actual effective old marginal**, including that added coupling. They are not correlations in the graph with x simply deleted. The exact conditional mean is

\[
 E[\sigma_x\mid\sigma_{\rm old}]=\alpha\sigma_u+\beta\sigma_v,
 \qquad
 \alpha=\tfrac12\{\tanh(J_1+J_2)+\tanh(J_1-J_2)\},
 \quad
 \beta=\tfrac12\{\tanh(J_1+J_2)-\tanh(J_1-J_2)\}.
 \tag{DX1}
\]

Both coefficients are nonnegative and alpha+beta=tanh(J_1+J_2)<1 for finite couplings. Suppose as a hypothesis that this effective old graph has S. For source/probe cases in which at most one of them contains x, expand DX1. Each anchor u or v is paid by the source-parity lift used for a leaf in TB Section 4, and the nonnegative coefficients permit summation. This observation does not resolve the case where x occurs in both the source set and the probe.

## 2. Exact full residue when x is in both slots

Take an odd old source set B, A=B union {x}, and probe x,b, where b is old. Put M=G(B triangle {b}) and define the ordinary pointed slack

\[
 D_0=\sum_{i\in B}G(i,b)G(B\setminus\{i\})-M\ge0.
 \tag{DX2}
\]

For anchors k,l in {u,v}, with all physical-label reductions understood, set

\[
 \begin{aligned}
 T_{kl}={}&\sum_{i\in B}
      \{G(i,b)-G(k,i)G(l,b)\}G(B\setminus\{i\})\\
 &+\sum_{\{i,j\}\subset B}D_{lb}(i,j)
                  G((B\setminus\{i,j\})\mathbin\triangle\{k\})\\
 &-\{M-G(B\mathbin\triangle\{k\})G(l,b)\}.
 \end{aligned}
 \tag{DX3}
\]

Let R be the complete raw right side minus left side in the full graph with x for this A and probe. Expanding each occurrence of the conditional mean, and using sigma_x squared equal to one in products where x occurs twice, yields the exact identity

\[
 R=\{1-(\alpha+\beta)^2\}D_0
         +\alpha^2T_{uu}+\beta^2T_{vv}
         +\alpha\beta(T_{uv}+T_{vu}).
 \tag{DX4}
\]

To check it directly, the pair {x,i} contributes covariance G(i,b)-(alpha G(u,i)+beta G(v,i))(alpha G(u,b)+beta G(v,b)), multiplied by G(B\setminus{i}). An old pair {i,j} contributes (alpha D_ub(i,j)+beta D_vb(i,j))(alpha G((B\setminus{i,j}) triangle {u})+beta G((B\setminus{i,j}) triangle {v})). The left covariance is M-(alpha G(B triangle {u})+beta G(B triangle {v}))(alpha G(u,b)+beta G(v,b)). These three exact expressions give DX4.

The old S property gives T_kk at least zero: if k is not in B, DX3 is exactly its raw slack for source B union {k} and probe k,b; if k belongs to B, the same source reduction as in TB14–16 leaves the required old slack plus nonnegative extra terms. The coefficient of D_0 in DX4 is nonnegative. The mixed-anchor sum is the unclosed part.

## 3. The mixed term in the no-anchor-source case

To isolate it without collision notation, suppose u,v do not belong to B. Let S_kl be the genuine old S slack for even source B union {k} and probe l,b. It is nonnegative under the stated hypothesis. Direct subtraction from DX3 gives, for k not equal to l,

\[
 T_{kl}=S_{kl}+U_{uv},
 \quad
 U_{uv}=\sum_{i\in B}\{G(i,b)-G(u,v,i,b)\}G(B\setminus\{i\})
                -\{G(B\mathbin\triangle\{b\})
                       -G(B\mathbin\triangle\{u\}\mathbin\triangle\{v\}
                                      \mathbin\triangle\{b\})\}.
 \tag{DX5}
\]

Here b may still coincide with a source or an anchor. The common remainder can be written

\[
 U_{uv}=\sum_{i\in B}E[(1-\sigma_u\sigma_v)\sigma_i\sigma_b]
                         G(B\setminus\{i\})
             -E[(1-\sigma_u\sigma_v)\sigma_B\sigma_b].
 \tag{DX6}
\]

The factor 1-sigma_u sigma_v is nonnegative, but this is not an ordinary ferromagnetic pointed Gaussian inequality: conditioning u and v to have opposite signs changes the boundary problem, and the remaining raw moments are still those of the unconditioned effective graph. No sign for U_uv is established here. The three-boundary coefficient obstruction in QP is another reason not to infer a positive conditional-polynomial representation beyond its paid scope.

Equations DX4–6 show that it would suffice, in this no-anchor-source case, to prove

\[
 \{1-(\alpha+\beta)^2\}D_0+2\alpha\beta U_{uv}\ge0,
 \tag{DX7: unproved}
\]

because all remaining terms would then be nonnegative old S slacks. This is sufficient, not necessary: some positive old slacks may also pay a negative remainder. For J_1,J_2 strictly positive, the coefficient ratio is exactly

\[
 \frac{1-(\alpha+\beta)^2}{2\alpha\beta}
        =\frac{2}{e^{4\lambda}-1}.
 \tag{DX8}
\]

Zero coupling at either new edge makes alpha beta zero and reduces the situation to the already paid leaf or disconnected case; DX8 is not used there. The effective positive u-v coupling in the old marginal might matter in a future proof of DX7, but it has not supplied one in this note. In particular no closure of S under degree-two attachment, edge subdivision, theta extension, or all series-parallel constructions is claimed.

## 4. Source and review boundaries

This is an analytical continuation after the freeze of `intake/six_point_recursion_route/two-boundary-projection-unicycle-recursion-and-bicyclic-block-laplace.md`, 39,843 bytes / 403 LF, blob `7f66592ba72233c9ebf038e6732eff7011674919`, SHA-256 `96009fd83257adc1ce0350292ac57e3fae54b4657c75ae7659dd5714c4385656`. No statement from this exploratory note is a premise of that frozen TB theorem. Ordinary S is used as an explicit hypothesis for the actual effective marginal throughout. The original general-graph recursion and cubic scalar comparison remain open.
