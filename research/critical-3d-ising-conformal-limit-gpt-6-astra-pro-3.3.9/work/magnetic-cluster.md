# Magnetic cluster tilt and its uncompensated variance

Date: 2026-10-09 (Asia/Shanghai). Unit: Ising 3.3.9. Author branch: `magnetic_intake`.
Read-only repository checkpoint: `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`.

## Result and scope

The physical FK cluster coupling supplies a field effect that survives the small independent-even-current action in [field-screening.md](field-screening.md): a whole physical cluster of source mass \(W_C\) attaches to the magnetic ghost with conditional probability \(\tanh(hW_C)\). Its physical-cluster law must simultaneously be tilted by \(\prod_C\cosh(hW_C)\).

This note gives two useful bounds under the actual source normalization, and identifies why they do not supply a non-Gaussian amplitude:

* the largest physical FK source mass has a dimension-independent Gaussian upper tail on the scale \(\sqrt V\), also under a fixed variance-normalized magnetic tilt;
* attachment in the double-current experiment whose marks use the **same-field raw two-point function** already has a universal positive lower bound at any fixed normalized field. It does not imply a response loss relative to zero field. Independent-spin sums give an exact counterexample to that inference.

The exact cluster saturation contribution is offset by a nonnegative change of cluster law. The finite formulas below expose that cost, but no independent upper control of it was obtained for the prescribed three-dimensional critical source. They do not prove \(B^2/v\) is small at a fixed enclosing-domain ratio, nor a positive limiting fourth deficit.

## 1. Finite graph and exact field coupling

Let \(H=(\mathcal V,\mathcal E)\) be any finite free Ising graph with finite couplings \(J_e\ge0\). Fix a nonzero finite source \(w_x\ge0\), with zeros allowed, and put

\[
M=\sum_xw_x\sigma_x,\quad
V=E_0M^2>0,\quad L(h)=E_0e^{hM},\quad
m(h)=\partial_h\log L(h),\quad
\chi(h)=\partial_h^2\log L(h).
\tag{MC1}
\]

All fields are dimensionless Gibbs-exponent coefficients. The actual field is \(g_x=hw_x\). The physical zero-field FK law \(\phi_0\) has edge probabilities \(p_e=1-e^{-2J_e}\), cluster weight two and free boundary. For a physical FK component \(C\), including isolated vertices, set

\[
W_C=\sum_{x\in C}w_x,\quad
S_2=\sum_CW_C^2,\quad S_4=\sum_CW_C^4.
\tag{MC2}
\]

The physical FK components here use only edges in \(\mathcal E\). They are neither integer-current components nor the colored components of a two-replica agreement graph.

Conditional independent fair signs at zero field give

\[
L(h)=E_{\phi_0}\prod_C\cosh(hW_C).
\tag{MC3}
\]

For the physical-edge marginal \(\phi_h\) of the actual positive-field FK law,

\[
\boxed{
\frac{d\phi_h}{d\phi_0}(\omega)
=\frac{\prod_C\cosh(hW_C)}{L(h)}.
}
\tag{MC4}
\]

After sampling these physical edges, distinct physical clusters attach to the ghost independently with

\[
\boxed{
P_h(C\leftrightarrow\mathfrak g\mid\omega)=\tanh(hW_C).
}
\tag{MC5}
\]

For each component, the weight of no ghost edge is \(2e^{-2hW_C}\), and the summed weight of at least one ghost edge is \(1-e^{-2hW_C}\). Their ratio proves MC5; their sum is \(2e^{-hW_C}\cosh(hW_C)\). The product of the exponential factors is \(e^{-h\sum_xw_x}\), independent of \(\omega\), proving MC4. This is exactly the finite, inhomogeneous coupling in Camia–Jiang–Newman, [arXiv:1709.00582v2](https://arxiv.org/html/1709.00582v2), Appendix, Propositions A and B. That appendix and the complete preceding Proposition 1–2 proofs were read. No planar exponent is used here.

The signs on physical clusters are independent under the conditional law, with mean \(\tanh(hW_C)\). Consequently

\[
\boxed{
m(h)=E_{\phi_h}F_h,\qquad
F_h=\sum_C W_C\tanh(hW_C),
}
\tag{MC6}
\]

and differentiation of the actual tilted law gives

\[
\boxed{
\chi(h)=E_{\phi_h}\sum_CW_C^2\operatorname{sech}^2(hW_C)
+\operatorname{Var}_{\phi_h}(F_h).
}
\tag{MC7}
\]

The second term is part of the actual response. Taking only the first term would give a lower bound on \(\chi(h)\), with the wrong direction for proving saturation of the full response.

## 2. Freezing the physical clusters underestimates magnetization

The law \(\phi_h\) stochastically dominates \(\phi_0\). A finite proof compares their single-edge conditional probabilities. For an edge joining distinct physical components of source masses \(a,b\), the opening odds under \(\phi_h\), relative to the zero-field odds, are multiplied by

\[
\frac{\cosh(h(a+b))}{\cosh(ha)\cosh(hb)}
=1+\tanh(ha)\tanh(hb)\ge1.
\tag{MC8}
\]

If the endpoints are already connected, the odds are unchanged. For two ordered edge configurations, a connected pair in the lower configuration is connected in the upper one; otherwise its zero-field odds are the smaller disconnected odds. Thus ordered heat-bath updates preserve a coupling of the two laws. Finite positive couplings have strictly positive transition probabilities; a stationary limit gives the claimed domination. Zero couplings can be omitted.

For fixed \(h\ge0\), \(F_h\) is increasing when edges are opened. Indeed merging source masses \(a,b\ge0\) increases its contribution, because

\[
(a+b)\tanh(h(a+b))
\ge a\tanh(ha)+b\tanh(hb).
\]

Therefore

\[
\boxed{m(h)\ge E_{\phi_0}F_h.}
\tag{MC9}
\]

A proposed upper response estimate obtained by leaving \(\phi_0\) frozen reverses this inequality.

An exact induced-edge calibration already makes the inequality strict. Take two spins, weights one, \(\tanh J=1/2\), and \(\tanh h=1/2\). Under \(\phi_0\), the edge is open with probability \(1/2\); MC4 changes that probability to \(5/9\). The closed/open values of \(F_h\) are respectively \(1\) and \(8/5\). Hence

\[
m(h)=\frac43,\qquad
E_{\phi_0}F_h=\frac{13}{10},\qquad
m(h)-E_{\phi_0}F_h=\frac1{30}>0.
\tag{MC10}
\]

This is an exact finite ferromagnet calculation, not an assertion about the growth of a critical three-dimensional source.

## 3. Quantitative upper control of physical source mass

Let \(A=\max_CW_C/\sqrt V\) and \(Q=S_2/V\). The standard positive-source Ising moment bound gives

\[
E_0M^{2k}\le(2k-1)!!V^k,\qquad
L(s/\sqrt V)\le e^{s^2/2}.
\tag{MC11}
\]

These are the same ordinary Lee–Yang/GHS inputs already proved and sourced in [real-response.md](real-response.md). They do not use any monotonicity of the fourth cumulant with couplings.

Given \(\omega\), the spin source has conditional variance \(S_2\). Jensen applied to its squared value gives \(S_2^k\le E(M^{2k}\mid\omega)\), so

\[
\boxed{
E_{\phi_0}Q^k\le(2k-1)!!,
\qquad
E_{\phi_0}e^{\lambda Q}\le(1-2\lambda)^{-1/2}
\quad(0\le\lambda<1/2).
}
\tag{MC12}
\]

The series interchange uses nonnegative terms. In particular \(E Q=1\) and \(E Q^2\le3\). These are upper bounds; they do not show concentration of \(Q\) around one.

Since \(e^{sA}\le2\prod_C\cosh(sW_C/\sqrt V)\), MC3 and MC11 also give

\[
\boxed{
E_{\phi_0}e^{sA}\le2e^{s^2/2},\qquad
\phi_0(A\ge r)\le\min\{1,2e^{-r^2/2}\}.
}
\tag{MC13}
\]

For \(\phi_{t/\sqrt V}\), the elementary inequalities
\(e^{sa}\cosh(ta)\le2\cosh((s+t)a)\) and
\(\cosh(tb)\le\cosh((s+t)b)\), for \(a,b,s,t\ge0\), imply

\[
\boxed{
E_{\phi_{t/\sqrt V}}e^{sA}
\le \frac{2L((t+s)/\sqrt V)}{L(t/\sqrt V)}
\le\frac{2e^{(t+s)^2/2}}{1+t^2/2}.
}
\tag{MC14}
\]

The denominator uses \(L(t/\sqrt V)\ge1+t^2/2\). For \(r>t\), exponential Markov and \(s=r-t\) give

\[
\phi_{t/\sqrt V}(A\ge r)
\le\min\left\{1,
\frac{2e^{-r^2/2+tr}}{1+t^2/2}\right\}.
\tag{MC15}
\]

This argument is the source-weighted, variance-normalized version of the finite cluster-mgf method in Camia–Jiang–Newman, Propositions 5–6 and the proof of Theorem 3; those proofs were read. The paper's stronger planar powers depend on separately proved planar magnetization-field bounds. They are not imported to \(d=3\).

MC13–MC15 give useful tight upper source-mass control without a conjectured critical exponent. They do not provide a positive chance that a physical component has mass comparable with \(\sqrt V\), and an independent bound on cluster reweighting would still be necessary even after finding large clusters.

## 4. The exact saturation and change-of-law balance

Set

\[
Y_h=\sum_C\log\cosh(hW_C),\qquad
\mathcal A_h=\sum_C\left[\frac{h^2W_C^2}{2}
-\log\cosh(hW_C)\right]\ge0.
\tag{MC16}
\]

The reverse relative entropy of the physical FK law is

\[
\mathcal H_h=D_{\rm KL}(\phi_0\Vert\phi_h)
=\log L(h)-E_{\phi_0}Y_h.
\tag{MC17}
\]

Since \(E_{\phi_0}S_2=V\), the exact identity is

\[
\boxed{
\frac{Vh^2}{2}-\log L(h)
=E_{\phi_0}\mathcal A_h-\mathcal H_h.
}
\tag{MC18}
\]

In particular \(0\le\mathcal H_h\le E\mathcal A_h\), by the actual Ising sub-Gaussian bound. The upper bound is not a strict uniform fraction; replacing it by one would be a new input.

At fourth order the same cost is visible without entropy notation:

\[
E_0M^4=3E_{\phi_0}S_2^2-2E_{\phi_0}S_4,
\]

\[
\boxed{
3V^2-E_0M^4=2E_{\phi_0}S_4
-3\operatorname{Var}_{\phi_0}(S_2).
}
\tag{MC19}
\]

Indeed the conditional fourth moment of independent fair signs is \(3S_2^2-2S_4\). Equivalently, \(E\mathcal A_h=h^4 E S_4/12+O(h^6)\) and \(\mathcal H_h=h^4\operatorname{Var}(S_2)/8+O(h^6)\) in each finite graph. No assertion uniform over source size is based on those last Taylor remainders.

The positive fourth cluster mass therefore pays for a real fluctuation term. The related fourth-mass minus variance decomposition is already developed for the distinct colored two-replica FK construction in [Ising 3.3.6, fk-fourth-geometry.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-fourth-geometry.md), blob `ba88f645fb378c56c22c4420c8fd65858e53e2f3`. Its complete text was read, but its separate infinite colored-current completion is not a premise of MC19.

The results of this section expose the exact unpaid term. They are not offered as another equivalent solution criterion or as an independent positive amplitude.

## 5. A positive ghost-attachment probability that is already automatic

Return to the augmented integer-current graph with ghost couplings \(hw_x\), and write \(G_h(x,y)=E_h\sigma_x\sigma_y\). Define the **same-field raw pair law**

\[
\pi_h(x,y)=\frac{w_xw_yG_h(x,y)}{R(h)},\qquad
R(h)=E_hM^2=\chi(h)+m(h)^2.
\tag{MC20}
\]

Given the ordered marks, sample independent currents with sources \(x\triangle y\) and \(\varnothing\). The marked vertex is retained for \(x=y\). The switching identity says

\[
G_h(x,y)P_h^{x\triangle y,\varnothing}
(x\leftrightarrow\mathfrak g)
=E_h\sigma_x\,E_h\sigma_y.
\tag{MC21}
\]

For repeated marks this follows by switching \(\{x,\mathfrak g\}\) with itself; no diagonal term is discarded. Zero source partitions have zero weight before division. The identity is the complement of Ott's finite covariance representation in [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), §2.4. The precise source convention and switching passage were reopened for this normalization check.

Summing MC21 yields the exact attachment probability

\[
\boxed{p_h=\frac{m(h)^2}{R(h)}.}
\tag{MC22}
\]

Put \(h=t/\sqrt V\), with \(t>0\). The Lee–Yang lower response from [real-response.md](real-response.md), and \(K=3-E_0M^4/V^2\in[0,2]\), give

\[
\frac{m(h)}{\sqrt V}\ge\frac{t}{1+Kt^2/6}
\ge\frac{t}{1+t^2/3}.
\]

GHS gives \(0\le\chi(h)\le V\). Therefore

\[
\boxed{
p_{t/\sqrt V}
\ge\frac{t^2}{(1+t^2/3)^2+t^2}>0.
}
\tag{MC23}
\]

For example \(p_{1/\sqrt V}\ge9/25\), without any critical or geometric hypothesis. This is a useful exclusion of an insufficient research target: positivity of this particular attachment average cannot be the missing scale estimate.

The response loss is instead

\[
\boxed{
V-\chi(h)=m(h)^2-[R(h)-V].
}
\tag{MC24}
\]

GKS implies \(R(h)\ge V\), while GHS says that its increase is at most \(m(h)^2\). A positive part of the ghost contribution can be entirely absorbed by the change in the raw pair mass. Neither MC22 nor MC23 separates these two terms.

### An exact Gaussianizing calibration

Take \(n\) independent spins, all weights one. Then \(V=n\), \(K=2/n\), and at \(h=t/\sqrt n\),

\[
m(h)=n\tanh h,\qquad
\chi(h)=n\operatorname{sech}^2h,
\]

\[
p_h=\frac{n\tanh^2h}{1+(n-1)\tanh^2h}
\longrightarrow\frac{t^2}{1+t^2},
\qquad
\frac{V-\chi(h)}V=\tanh^2h\longrightarrow0.
\tag{MC25}
\]

The normalized mgf is \(\cosh^n(t/\sqrt n)\to e^{t^2/2}\). The zero-field pair law has only diagonal marks, whereas the same-field pair law places a macroscopic fraction on distinct marks. More exactly,

\[
\|\pi_h-\pi_0\|_{\rm TV}
=\frac{(n-1)\tanh^2h}{1+(n-1)\tanh^2h}
\longrightarrow\frac{t^2}{1+t^2}.
\tag{MC26}
\]

This finite-graph example refutes a universal implication from MC23 to a fourth-amplitude lower bound. It is not a counterexample to the prescribed cubic critical model, and says nothing about attachment under its original **zero-field** pair weights or about a single-current component.

The more suitable existing two-current zero-field-source formula retains a deletion partition ratio: [Ising 3.3.4, ghost-critical-geometry.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md), GG8, blob `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`. For its original source-plus-vacuum complete component \(K\),
\(\chi(h)L_H(h)^2=V E_Q L_{H\setminus K}(h)^2\).
Its complete finite derivation and explicit exterior normalizer were checked. This note does not claim that formula anew, nor adopt the further higher-order or coupling-monotonicity statements in neighboring files.

## 6. Original-state order of limits

For the original source \(w_{N,x}=f(x/N)\), fix each real \(N\) and \(t\) first. Exhaust the lattice by genuine outer free boxes \(H\) containing its finite support. Apply MC1–MC26 with \(V_H\) and \(h_H=t/\sqrt{V_H}\); \(V_H\to V_N>0\). All spin quantities converge because the source has fixed finite support. In particular MC23 and the response identities have direct limits for the prescribed tilted infinite state.

The FK quantities need only the induced partition of the finite source support. Under the monotone coupling of increasing free FK volumes, each pair-connectivity indicator is nondecreasing, hence converges; the resulting partition of a finite set stabilizes almost surely. All \(W_C\)-expressions at a fixed source depend only on that partition and are bounded by a function of \(\sum_xw_x\). The tilt factor in MC4 is bounded at each fixed \(N,t\) as well. Thus its moment, entropy and field-coupling identities pass by bounded convergence. No statement about independent signs under an arbitrary infinite boundary conditioning is substituted for this finite proof, and no complete-current limit is assumed.

Only after that outer limit is a sequence of real source scales considered. The constants in MC12–MC15 and MC23 are already independent of \(H,N\). They give upper source-mass control and the automatic attachment bound, respectively. They do not improve the unknown three-dimensional boundary amplitude or establish a positive lower cluster saturation after its change-of-law cost.

## 7. Research consequence

The surviving magnetic geometry must distinguish three actual laws: physical FK clusters with their cosh tilt, a same-field raw-pair current law, and the original zero-field pair-current law. Their components and normalizers cannot be interchanged. The normalized field can have a substantial effect on a physical cluster of mass \(\sqrt V\), but neither the existence of such a cluster nor a strict bound on its reweighting cost follows from the elementary coupling.

The independently proved bounds here close two smaller issues: the physical source masses have uniform integrability without an assumed critical exponent, and same-field raw-pair attachment is demonstrably too weak an input. A productive next estimate must control the deletion ratio or the additional alternating connection under the **original** source experiment, or pay the cluster-law variance/entropy cost with a strict margin. No such estimate was found in this source window.
