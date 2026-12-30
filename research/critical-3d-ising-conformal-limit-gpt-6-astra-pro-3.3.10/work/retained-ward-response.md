# Retained-field Ward response with the actual conditional noise paid

Date: 2026-10-09. Unit Ising 3.3.10, fifth batch.
Author: /root/retained_ward. Initial remote ref: 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde.
Status: RW1–RW30 independently reconstructed and approved by /root; see [review-retained-ward-response.md](review-retained-ward-response.md). The full target and RW30 vanishing remain open.

The new estimate pays the previously unclosed replacement of the exact checkerboard conditional characteristic product by the phase of its conditional mean, **with the raw same-tensor stress inserted**. Its deterministic quadratic noise factor is retained. All fixed polynomial orders are treated by an explicit deterministic Gaussian subtraction, while the underlying conditional kernel remains the non-Gaussian Bernoulli kernel of the original Ising law. The resulting Ward equation is entirely on the original retained marginal and has the same unknown common amplitude Z. No matching amplitude or vanishing of this last equation is proved.

The all-order centered-even-source bound used below is prior work of unit 3.3.5. Its full proof has been read at a fixed source. The present contribution is its application at the raw tensor normalization, the exact conditional source algebra and the consequent original-law Ward equivalence.

## 1. Original retained action, field and actual tensor

Let μ be the prescribed critical zero-field free Ising state, β=β_c, E and O its even and odd checkerboard sites, ν=μ|_O and Π=E_μ[·|O]. For each even x put
$$
H_x=\sum_{y\sim x}\sigma_y,\qquad
m_x=\tanh(\beta H_x),\qquad v_x=1-m_x^2.
\tag{RW1}
$$
Given O, the even spins are independent Bernoulli variables of means m_x. A finite change of odd spins has the exact retained Gibbs action difference
$$
K_{\rm ret}(\omega')-K_{\rm ret}(\omega)
=
\sum_{\substack{x\in E:\\
\{y:y\sim x\}\ {\rm touches\ the\ change}}}
\left\{
\log[2\cosh(\beta\sum_{y\sim x}\omega'_y)]
-\log[2\cosh(\beta\sum_{y\sim x}\omega_y)]
\right\}.
\tag{RW2}
$$
There are only finitely many terms. This identifies the genuine finite-range, many-spin conditional specification of ν. No translation by an odd-parity vector, no new reflection-positive tilted measure, and no continuum action are assumed for ν.

Write Φ_a(f)=b_aΣ_xσ_x f(ax), and define its exact conditional mean
$$
\Psi_a(f)=\Pi\Phi_a(f)
=b_a\sum_{x\in O}\sigma_x f(ax)+b_a\sum_{x\in E}m_xf(ax).
\tag{RW3}
$$
The field Ψ_a is an explicit nonlinear function of the retained original spins. It has not been identified with one critical scalar operator.

Use precisely the actual Q^0 of the third batch and its fourth-batch projection:
$$
\widehat Q^0_{ii}(x)=\frac\beta2[1-\tau_{x-e_i}\tau_{x+e_i}],
$$
$$
\widehat Q^0_{ij}\!\left(x+\frac{e_i+e_j}2\right)
=\frac\beta2[\tau_{x+e_i}\tau_{x+e_j}
-\tau_x\tau_{x+e_i+e_j}],\qquad
\tau_x=\begin{cases}m_x&x\in E,\\ \sigma_x&x\in O.\end{cases}
\tag{RW4}
$$
For a fixed real smooth compact symmetric source k, with Σ_i k_ii=0 pointwise, its full symmetric contraction uses the actual vertex and half-grid positions, with off-diagonal factor two:
$$
X_a=\widehat T_a^0(k)=\Pi T_a^0(k),\qquad
\|X_a\|_2\le C_k a^{-3/2}.
\tag{RW5}
$$
RW5 is the established ordinary signed tensor variance and conditional L² contraction. It is not an OS norm bound.

Throughout, fixed real Schwartz probes are allowed to overlap. For uniform statements assume |b_a|≤1 and b_a²a^{-3}≤C_0. This includes every sufficiently small mesh for the target b_a=c a^{3-Δ}, 1/2<Δ<1. Constants may depend on C_0 and on fixed probes and sources, not on a. No assertion that this target normalization has bounded spin-field moments is made.

## 2. The centered conditional covariance has the needed moment scale

For two probes define
$$
V_a(f,g)=b_a^2\sum_{x\in E}v_x f(ax)g(ax),\qquad
\bar q_a(f,g)=\mu V_a(f,g),\qquad
D_a(f,g)=V_a(f,g)-\bar q_a(f,g).
\tag{RW6}
$$
Full μ translation invariance gives a fixed number \bar v=μ(v_0), so
\bar q_a(f,g)=\bar v b_a²Σ_{x∈E}f(ax)g(ax).
The deterministic positive quadratic form \bar q_a is a finite-mesh contact; it is not a continuum covariance. Its diagonal is nonnegative and
$$
|\bar q_a(f,g)|+\|V_a(f,g)\|_\infty
\le C_{f,g}b_a^2a^{-3}.
\tag{RW7}
$$

The needed prior theorem is unit 3.3.5, even-moment-response.md, EM10–EM21: for any fixed bounded spin-even local cylinder w, any fixed-period sublattice restriction, and coefficients
|c_{N,x}|≤L N^{-3}(1+|x|/N)^{-8},
$$
\left\|\sum_x c_{N,x}(w_x-\mu w_x)\right\|_p
\le C_{p,w}L N^{-1}\qquad(2\le p<\infty).
\tag{RW8}
$$
The source also gives a sharper dependence on the moment order, which is unnecessary here.

**Verification of the adopted scope.** Its finite Percus–Lebowitz duplication writes each centered even insertion as a difference of two replicas. Every resulting insertion has an odd number of each color. The finite allocation FKG inequality bounds the opposite colors by independent marginal Wick sums, preserving repeated labels and finite graph boundaries. After internal pairs are discarded, each insertion vertex has positive even cross degree. Cycle summation with the actual three-dimensional G(x)≤C/(1+|x|) gives N^{-2m} for 2m insertion blocks. This proves the fixed-order RW8 without Gaussian hypercontractivity. The source's independent Gaussian-chaos refinement is not needed. Restriction of the deterministic coefficients to E is explicitly allowed; the measure used throughout remains μ.

For v_x in RW1 the local spin support is the six neighbors, the function is even, and its Walsh degree is at most six. Apply RW8 with N=a^{-1}, coefficient envelope for f g, and L=C_{f,g}b_a²a^{-3}. It gives
$$
\boxed{\quad
\|D_a(f,g)\|_p\le C_{p,f,g}b_a^2a^{-2},
\qquad 2\le p<\infty .
\quad}
\tag{RW9}
$$
Only p=2 is needed for the characteristic theorem; p=4 suffices for the fixed-degree polynomial argument below after bounded factors are removed. Constants may grow with the fixed degree; no joint unbounded-order assertion is made.

At second order the same scale can be obtained without the all-order theorem: the original finite switching argument bounds the connected covariance of two fixed spin-even clusters by a finite sum of products of two cross-cluster G factors. Expanding v in its finite even Walsh basis therefore gives
|Cov(v_x,v_y)|≤C(1+|x-y|)^{-2}.
The weighted double sum is O(a^{-4}). This route is separately checked by the root; RW8 retains its peer attribution.

## 3. Unconditional characteristic bridge with raw stress weight

For a real f put c_x=b_af(ax), q=\bar q_a(f,f), and
$$
C_a(f;O)=\Pi e^{i\Phi_a(f)}
=
e^{ib_a\sum_{x\in O}\sigma_xf(ax)}
\prod_{x\in E}[\cos c_x+i m_x\sin c_x].
\tag{RW10}
$$
At each fixed a the source is absolutely summable. All following products can first be finite and then passed by deterministic tail domination.

For every m∈[-1,1] and real c,
$$
\left|\cos c+i m\sin c
-\exp\{i mc-\tfrac12(1-m^2)c^2\}\right|
\le C|c|^3.
\tag{RW11}
$$
For |c|≤1 this is Taylor's formula through order two, with a uniform third derivative bound; for |c|>1 both terms have modulus at most one. Both factors on the left before subtraction have modulus at most one. Telescoping their products hence proves
$$
C_a(f;O)=
e^{i\Psi_a(f)}e^{-V_a(f,f)/2}+r_a(O),\qquad
\|r_a\|_\infty\le C_f|b_a|^3a^{-3}.
\tag{RW12}
$$
No logarithm of a conditional factor is taken and no possibly zero factor is divided out.

Since V_a(f,f)≥0, the exponential map on the interval between
(q−V_a)/2 and zero has derivative at most e^{q/2}. RW7, RW9 and RW12 give, for every fixed 2≤p<∞,
$$
\boxed{
\|e^{q/2}C_a(f;O)-e^{i\Psi_a(f)}\|_{L^p(\nu)}
\le C_{p,f}\,[b_a^2a^{-2}+|b_a|^3a^{-3}].
}
\tag{RW13}
$$

For any O-measurable X_a∈L² and any O-measurable multiplier |H_a|≤1,
$$
\boxed{
\left|e^{q/2}\mu[X_aH_a e^{i\Phi_a(f)}]
-\nu[X_aH_a e^{i\Psi_a(f)}]\right|
\le C_f\|X_a\|_2
[b_a^2a^{-2}+|b_a|^3a^{-3}].
}
\tag{RW14}
$$
This is ordinary Hölder applied under ν. H_a may depend on a and on the entire retained record. No field moment premise M, source-separation hypothesis, or residual uniform integrability enters.

In particular the very same raw tensor RW5 satisfies
$$
\boxed{
\left|e^{q/2}\mu[\widehat T_a^0(k)H_a e^{i\Phi_a(f)}]
-\nu[\widehat T_a^0(k)H_a e^{i\Psi_a(f)}]\right|
\le C_{k,f}\delta_a,
\quad
\delta_a=b_a^2a^{-7/2}+|b_a|^3a^{-9/2}.
}
\tag{RW15}
$$
For the prescribed power this is
O(a^{5/2-2Δ}+a^{9/2-3Δ})→0 throughout 1/2<Δ<1.

The fourth-batch innovation bound also gives, with
ε_a=|b_a|a^{-3/2}sqrt(log(2/a))+b_a²a^{-3},
$$
\left|e^{q/2}\mu[T_a^0(k)H_a e^{i\Phi_a(f)}]
-\nu[\widehat T_a^0(k)H_a e^{i\Psi_a(f)}]\right|
\le C_{k,f}(\epsilon_a+\delta_a).
\tag{RW16}
$$
The deterministic factor e^{q/2} stays in RW14–RW16. The crude unweighted phase estimate would cost
b_a²a^{-3}\|X_a\|_2=O(b_a²a^{-9/2});
its target power a^{3/2-2Δ} does not vanish over the full requested interval. Centering V_a before multiplying by raw stress is the improvement. Nothing here supplies an unconditional bound on the stress response itself that would permit deleting q merely because q→0.

## 4. All fixed polynomial orders and explicit non-Gaussian contact partitions

Let f_1,...,f_n be fixed real Schwartz functions. Write Φ_r=Φ_a(f_r), Ψ_r=Ψ_a(f_r), \bar q_rs=\bar q_a(f_r,f_s). Define the deterministic Gaussian subtraction polynomial by the multilinear coefficient
$$
\mathcal H_a(f_1,\ldots,f_n)
=
\left.\partial_{t_1}\cdots\partial_{t_n}
\exp\left\{\sum_rt_r\Phi_r-\frac12\sum_{r,s}t_rt_s\bar q_{rs}\right\}
\right|_{t=0}.
\tag{RW17}
$$
Thus \mathcal H_2=Φ_1Φ_2-\bar q_12; its general expansion is the sum over partial pairings, with one factor -\bar q for each paired pair and Φ on unpaired labels. It is only a finite polynomial convention. The Ising field and its conditional noise have not been asserted Gaussian.

For a subset B of distinct insertion labels, set
$$
K_B(O)=
\begin{cases}
\Psi_r,&B=\{r\},\\
D_a(f_r,f_s),&B=\{r,s\},\\
b_a^{|B|}\displaystyle\sum_{x\in E}
\kappa_{|B|}(m_x)\prod_{r\in B}f_r(ax),&|B|\ge3,
\end{cases}
\tag{RW18}
$$
where κ_j(m) is the j-th cumulant of a ±1 Bernoulli variable of mean m. For instance
κ_2=1−m², κ_3=−2m(1−m²), and κ_4=−2(1−m²)(1−3m²).
Conditional independence gives the **exact** finite identity
$$
\boxed{\quad
\Pi\mathcal H_a(f_1,\ldots,f_n)
=
\sum_{\pi\in\mathcal P(\{1,\ldots,n\})}
\prod_{B\in\pi}K_B(O).
\quad}
\tag{RW19}
$$
The singleton partition is Π_rΨ_r. Every other term contains a centered pair D_a or at least one genuine higher Bernoulli cumulant. Repeated probes or overlapping physical sites cause no exception: the labels remain distinct in the partition formula and the local factors keep their true sample positions.

For each fixed j≥3,
$$
\|K_B\|_\infty\le C_{\mathbf f,j}|b_a|^j a^{-3}.
\tag{RW20}
$$
Also \|D_a\|_\infty≤C b_a²a^{-3}, so all nonsingleton factors are uniformly bounded in the present regime.

Assume the original fixed-field moment condition M through the orders used. Conditional Jensen gives all corresponding Ψ moments with exactly the same Schwartz seminorm control. In every error term of RW19, select one pair D_a when present. Pair
X_a in L², that D_a in L⁴ using RW9, and the product of singleton Ψ factors in L⁴ using M; all other nonsingleton blocks use their deterministic bound. If no pair is present, select one block of size at least three, use RW20 and pair X_a with the remaining singleton product by Cauchy–Schwarz. The finite partition count then gives
$$
\boxed{
\left|\mu[X_aH_a\mathcal H_a(\mathbf f)]
-\nu[X_aH_a\prod_r\Psi_a(f_r)]\right|
\le C_{\mathbf f,n,M}\|X_a\|_2
[b_a^2a^{-2}+|b_a|^3a^{-3}].
}
\tag{RW21}
$$
Again |H_a(O)|≤1 is allowed. For X_a=\widehat T_a^0(k), the error is Cδ_a, with the same powers as RW15, at every fixed degree. With the fourth-batch innovation estimate the unprojected T_a^0 version has error C(ε_a+δ_a). The coefficients of RW17 are uniformly bounded because of RW7.

For this last polynomial assertion with H_a present, the proof of TC6 extends directly: its single- and double-even-spin flips leave H_a unchanged, and the remaining Hölder bounds only use |H_a|≤1. Thus no invariance of H_a under a plaquette loop is being assumed here.

For n=2 no M is needed: RW19 is exactly
Π(Φ_1Φ_2-\bar q_12)=Ψ_1Ψ_2+D_a(f_1,f_2);
RW21 then uses only X_a,D_a in L², with no spectator field. The centered tensor has μX_a=0, so the deterministic subtraction has no effect on its unweighted second spin response. For n≥4 the corresponding unweighted ordinary full-product comparison cannot be inferred by silently dropping deterministic contractions times unknown lower tensor responses.

## 5. Exact original-loop transport on the retained field

Use the actual finite plaquette source \mathcal A_a(h), matrix M_a=\mathsf A_h/(2a²), divergence-free
v_h=(∂_jh)e_i−(∂_ih)e_j, and continuous strain e=e(v_h) fixed in the preceding batches. The original change-of-variable identity, with the exact matrix source, is
$$
\mu[\mathcal A_a(h)e^{i\Phi_a(f)}]
=i\mu[\Phi_a(M_af)e^{i\Phi_a(f)}]+O_{h,f}(b_a²a^{-3}).
\tag{RW22}
$$
This is G28 of gaussian-loop-bridge.md / the exact finite-cycle identity. It needs no M; its quadratic remainder uses the actual cycle source change O(|b_a|a), O(a^{-3}) active cycles and the prefactor a^{-2}. The notation M_af means the grid vector M_a f_a. It has a uniformly bounded smooth Schwartz extension g_a, and
g_a=v_h·∇f+O_S(a²).

The original signed-source bound, or ordinary Wick with the infrared two-point estimate, gives
$$
\|\Phi_a(g_a)\|_2+\|\Psi_a(g_a)\|_2
\le C_{h,f}|b_a|a^{-5/2}.
\tag{RW23}
$$
No target moment bound is used in RW23.

For any fixed uniformly Schwartz g, direct single-site conditional calculation yields
$$
\left|\Pi[\Phi_a(g)e^{i\Phi_a(f)}]-\Psi_a(g)C_a(f;O)\right|
\le b_a²\sum_{x\in E}|g(ax)f(ax)|
\le C_{f,g}b_a²a^{-3}.
\tag{RW24}
$$
Indeed E[(σ_x−m_x)e^{ic_xσ_x}|O]=i v_x sin c_x; all the other conditional factors have modulus at most one. RW24 holds pointwise in O.

Combining RW13 at p=2, RW22–RW24 and Cauchy–Schwarz gives
$$
\begin{split}
&\left|e^{q/2}\mu[\mathcal A_a(h)e^{i\Phi_a(f)}]
-i\nu[\Psi_a(g_a)e^{i\Psi_a(f)}]\right|\\
&\qquad\le C_{h,f}\gamma_a,\qquad
\gamma_a=b_a²a^{-3}+|b_a|³a^{-9/2}+b_a^4a^{-11/2}.
\end{split}
\tag{RW25}
$$
The real positive q is the same q in RW15; it is not a new factor chosen for the loop. Replacing g_a by v_h·∇f costs at most C|b_a|a^{-1/2} by the O_S(a²) source difference and the same original L² estimate.

For every fixed finite real Z this proves the explicit retained Ward comparison
$$
\boxed{
\begin{split}
&e^{q/2}\mu\!\left[
(\mathcal A_a(h)+Z\widehat T_a^0(e))
e^{i\Phi_a(f)}\right]\\
&\quad=
\nu\!\left[
\left(i\Psi_a(v_h\cdot\nabla f)+Z\widehat T_a^0(e)\right)
e^{i\Psi_a(f)}\right]
+O_{h,f,Z}\left(|b_a|a^{-1/2}+\gamma_a+|Z|\delta_a\right).
\end{split}
}
\tag{RW26}
$$
All errors vanish under the target power for every 1/2<Δ<1. The statement is unconditional on M. Finite joint characteristic sources are obtained by a fixed real linear combination of f's. Arbitrary record multipliers remain allowed in RW14–RW21, but are not inserted in RW22–RW26: applying a microscopic loop to an arbitrary H_a(O) would produce its own unbounded-by-smoothness finite differences.

Because e^{q/2}→1 and is uniformly bounded above and below, vanishing of the original characteristic Ward response for the same fixed Z is equivalent to vanishing of the right side of RW26. No a priori bound on either raw response is needed for this equivalence. It holds for the complete family of h and f with one common Z if it holds pointwise for each such source. It establishes neither the vanishing nor a nonzero universal Z.

### 5.1 Polynomial Ward interface under M

For every fixed n, the finite-cycle product identity and the bounded deterministic coefficients of RW17 imply
$$
\mu[\mathcal A_a(h)\mathcal H_a(\mathbf f)]
=
\sum_{r=1}^n
\mu[\Phi_a(g_{a,r})\mathcal H_a(\mathbf f_{\ne r})]
+O_{\mathbf f,h,n,M}(b_a²a^{-3}),
\tag{RW27}
$$
where g_{a,r}=M_af_r. Each finite difference differentiates only the spin-field variables of the fixed polynomial; its deterministic \bar q coefficients stay fixed.

Conditioning the summands in RW27 proves
$$
\mu[\Phi_a(g_{a,r})\mathcal H_a(\mathbf f_{\ne r})]
=
\nu[\Psi_a(g_{a,r})\prod_{s\ne r}\Psi_a(f_s)]
+O_{\mathbf f,h,n,M}(b_a²a^{-3}).
\tag{RW28}
$$
For detail, first use the exact Gaussian polynomial identity
Φ(g)\mathcal H(\mathbf f_{\ne r})
=\mathcal H(g,\mathbf f_{\ne r})
+Σ_{s\ne r}\bar q_a(g,f_s)\mathcal H(\mathbf f_{\ne r,s}).
Apply RW19 to the first term and each lower term. Centered pair errors use RW9 and fixed Ψ moments; every deterministic contraction and every uncentered conditional pair costs O(b_a²a^{-3}), and higher cumulants are smaller because |b_a|≤1. This is an expectation estimate without raw stress, so there is no missing a^{-3/2} weight. M also controls the g_a source family.

Combining RW21 and replacing g_a by v_h·∇f under M gives
$$
\boxed{
\begin{split}
&\mu[(\mathcal A_a(h)+Z\widehat T_a^0(e))
\mathcal H_a(\mathbf f)]\\
&\quad=
\sum_{r=1}^n
\nu[\Psi_a(v_h\cdot\nabla f_r)\prod_{s\ne r}\Psi_a(f_s)]
+Z\nu[\widehat T_a^0(e)\prod_r\Psi_a(f_r)]\\
&\qquad\quad+O_{\mathbf f,h,n,M,Z}
(a²+b_a²a^{-3}+|Z|\delta_a).
\end{split}
}
\tag{RW29}
$$
The full hierarchy of ordinary original-field Ward responses vanishes if and only if this hierarchy of subtracted-polynomial responses vanishes: RW17 and its inverse are finite triangular partial-pairing transforms with bounded coefficients. The zeroth response is exactly zero because both A and the trace-free tensor are centered. This statement concerns all fixed degrees together; it does not erase an individual unknown lower-order response. Under M, RW29 therefore supplies a concrete equivalent hierarchy on ν.

## 6. What changed, remaining estimate and failure record

The next characteristic estimate is now an actual original-retained-law statement:
$$
\nu\!\left[
\left(i\Psi_a(v_h\cdot\nabla f)
+Z_T\widehat T_a^0(e(v_h))\right)e^{i\Psi_a(f)}
\right]\longrightarrow0
\tag{RW30}
$$
for the same finite nonzero Z_T and all fixed h,f. Both fields in RW30 have explicit spin formulas under the exact action RW2. The passage from the original loop/tensor response has its full error budget RW26. This closes the characteristic-weight issue identified in the fourth-batch open-estimate §10.2.

It does not make RW30 a Ward identity: neither a symmetry of ν nor an infinitesimal change of odd binary variables generating Ψ(v·∇f) has been proved. The retained action changes under generic permutations, and the conditional-mean field is nonlinear. Substituting a continuous chain rule into log cosh at neighboring random spin configurations would discard an unestimated term.

The following boundaries are substantive:
- Ordinary small conditional noise cannot be multiplied by raw stress without paying its fluctuation scale. RW15 uses centering and keeps the deterministic factor.
- The fixed-moment even-source theorem is at μ. It does not give the same estimate along a changed retained law e^Uν.
- The higher Bernoulli cumulants survive exactly in RW18–RW19. They are estimated only at fixed source degree or fixed bounded real characteristic parameters.
- The same-amplitude condition, its nonzero value, the scalar trace/Weyl source, canonical contact normalization and SCT connecting region remain unproved.
- The target pure-power field moments, all-real-mesh uniqueness, nonzero non-Gaussian law and full Möbius-domain covariance remain unproved.

A possible next use of RW30 is a true finite-range odd-spin transport with its score computed from RW2, or a retained block identity whose remainder is tested directly against the scalar mean field. Such a construction must preserve or estimate the actual law, rather than assume RP for a deformed retained action.

## 7. Source pin, check and review boundary

The root AGENTS, complete owned ENTRY, input/problem.md and input/README.md were read for this batch. Only this branch's work, msg and check files are written.

Adopted peer input, fetched and read in full at ref 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde:
- [unit 3.3.5 even-moment-response.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/even-moment-response.md), blob 15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141. RW8 uses EM10–EM21's fixed even local function, signed coefficient envelope, sublattice and fixed-order scope. The finite allocation and cycle proof was checked; its other raw-response claims are not additional premises.

Owned adopted input:
- [tensor-conditional-response.md](tensor-conditional-response.md), TC1–TC27 and [its review](review-tensor-conditional-response.md): exact same Q^0, full trace-free variance and ε_a innovation.
- [loop-action-response.md](loop-action-response.md), L15–L25: real loop, matrix, actual stress positions and continuous strain.
- [gaussian-loop-bridge.md](gaussian-loop-bridge.md), G28 and its source discussion: the no-M exact-matrix characteristic loop action.
- [moment-transfer.md](moment-transfer.md), complete finite pairing proof: fixed Schwartz moments under M. The no-M L² estimate RW23 needs only the original critical inverse-distance upper bound already audited there and in the fourth-batch source chain.

The new finite [check](../check/retained_ward_response.py) and [output](../check/retained_ward_response.json) passed on a genuine free 2×2×2 three-dimensional NN Ising cube, with exp(2β)=2 and exact rational weights. Direct enumeration of all 256 original Gibbs configurations is compared with a separate conditional-cumulant recurrence on 16 odd records. It verifies 1024 conditional partition identities through six labelled source legs, 64 identities retaining an actual plaquette predictor and a bounded odd-record multiplier, and 15 exact two-leg centered-contact formulas. Its 670 nonzero higher conditional blocks and 230 nonzero centered pair blocks ensure that neither source of contact was absent from the test. It does not rerun the old tensor-projection or plaquette-source check and cannot prove a critical estimate.

Independent review should reconstruct the power b_a²a^{-7/2}, the exact factor e^{+\bar q/2}, the centered pair rather than uncentered V in RW18, all higher blocks and repeated labels, the exact-source normalization and the restriction on arbitrary H in the loop interface. The uniform nonzero amplitude is a remaining problem, not a conclusion of this manuscript.

