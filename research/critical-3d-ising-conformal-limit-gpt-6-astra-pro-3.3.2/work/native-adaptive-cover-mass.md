# Native odd-component mass in adaptive small-diameter covers

Research batch 31, **Ising 3.3.2**, 2026-10-08. Prepared by occupied_proof_review, with root contributions to adaptive unions and the conditional power-envelope evaluation. The [complete non-author review](review-native-adaptive-cover-mass.md) is by branch_energy_audit. The [source index](../input/batch31-source-index.json) binds the full author text, this single provenance-only replacement and the final proof. The original native source-current law is retained throughout; the complete fixed-lattice conformal-limit target remains open.

## 1. Statement and credited inputs

At the prescribed infinite critical free nearest-neighbor Ising state on Z^3, the original native odd component cannot carry susceptibility-scale Gaussian weight inside a bounded number of sufficiently small sets with nonvanishing probability along the existing SQ sequence. The estimate is an upper concentration bound. It supplies no positive native-mass, native-capacity, collision or Binder estimate.

Write
\[
G(x-y)=E(\sigma_x\sigma_y),\qquad
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
w_N(z)=e^{-|z|_2^2/(2N^2)},
\]
\[
W_N=\sum_z w_N(z),\quad
F_N=G*w_N,\quad \lambda_N=F_N(0),\quad
V_N=\sum_{a,b}w_N(a)G(a-b)w_N(b).
\tag{NC1}
\]
Real N>=1 is allowed; the closed lattice inequality defines chi_N, equivalently chi_floor(N).

The proof adopts the following published results from Ising 3.3.3, fetched at the exact repository commit 8da58aa6c594e7e3999ab5d0dd57234a5d518b85:

- [record-scale-occupied-energy.md](https://github.com/TheorySwampland/ising-model/blob/8da58aa6c594e7e3999ab5d0dd57234a5d518b85/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/record-scale-occupied-energy.md), abbreviated OE: blob f6baaca18bf2b7159fca03ac3fe4b31ac9e5527d, 20,716 bytes / 297 lines, SHA256 48a484b479d04f8e34ab3583ae5bfbb758fb9053df11f0818a6f087f7006c986. OE1–OE8 and §6 specify the actual Gaussian endpoint law, actual augmented component, exact near-pair estimates and limit order.
- [square-root-plane-contacts.md](https://github.com/TheorySwampland/ising-model/blob/8da58aa6c594e7e3999ab5d0dd57234a5d518b85/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), abbreviated SQ: blob 77a199ed444beac95363118679e9e1748b455c94, 12,087 bytes / 245 lines, SHA256 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5. Its selected scales are reused through OE4–OE5.
- [occupied-energy-and-native-prediction-interface.md](https://github.com/TheorySwampland/ising-model/blob/8da58aa6c594e7e3999ab5d0dd57234a5d518b85/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/occupied-energy-and-native-prediction-interface.md), abbreviated OI: blob bf4bbfe71cf89deeeff27189ce5060a77aa0820f, 25,116 bytes / 240 lines, SHA256 c92ffcf98caf6b4445b0b6f3d16432d2b591d60e5b00381da8aab56fe6d43352. Its native-law distinctions and §6 localization clarify the coupling used below. Its capacity interface is comparison context, not an input to the new upper bound.

All three complete primary manuscripts were read in the preceding source intake; the new proof depends on the stated OE/SQ formulas, not on their review labels. The present step is the pathwise passage to native adaptive covers, followed by Markov's inequality.

For the conditional clump comparison only, this note uses the already published [signed-native-energy-geometric-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/3697a11d80889fd7528b783d0475c0cf00db55ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-native-energy-geometric-obstruction.md), abbreviated SE, at 3697a11d80889fd7528b783d0475c0cf00db55ff, Git blob 14084a4d111471ea6214b54fd8a2af88fd424c72, 22,229 bytes / 307 lines, SHA256 698d7c7fc0e6d2c107d1fcdd844c3e1fd699bfd234a4e29d148c296fbc295368. Its complete §§1–7 were freshly reopened, particularly the native clump construction in §6 and its radius choice in §7. Only those geometric facts and its explicit conditional power assumption are used; the signed-energy theorem is not needed for NC1–NC17.

## 2. Native law, augmentation and existing near-pair budget

The probability Q_N^native samples an ordered pair (a,b) with mass
\[
\pi_N(a,b)=\frac{w_N(a)w_N(b)G(a-b)}{V_N},
\tag{NC2}
\]
then one actual original integer current n_1 of source boundary a triangle b. Terms with zero correlation have zero mixture weight and require no divided current law.

Let odd(n_1) contain exactly the edges carrying an odd integer count. Define
\[
S=C_a(\operatorname{odd}(n_1)).
\tag{NC3}
\]
The physical marked vertex a is retained even when a=b cancels from the source set. If it has no incident odd edge its component is the singleton {a}; if it lies on odd cycles, take its entire marked odd component. The adopted fixed-source localization makes the complete augmented component below finite almost surely. For distinct endpoints, parity in its finite odd subcomponents then forces a and b to belong to the same odd-edge component.

Given the same endpoints and first current, add one independent original sourceless integer current n_2. This produces exactly OE's augmented law Q_N. Its component
\[
K=C_a(\{e:n_1(e)+n_2(e)>0\})
\]
uses the full positive union support, including every vacuum attachment. Thus S is contained in K samplewise. Define
\[
\xi_N=\frac1{\chi_N}\sum_{z\in S}w_N(z)\delta_{z/N},
\qquad
\mu_N=\frac1{\chi_N}\sum_{z\in K}w_N(z)\delta_{z/N}.
\tag{NC4}
\]
Both measures are finite and 0<=xi_N<=mu_N under this coupling. The marginal law of S remains Q_N^native. No current is conditioned on a source collision or on an occupied-branch event.

OE3 and OE6 give, in this original infinite critical state,
\[
W_N\asymp N^3,\quad \lambda_N\asymp\chi_N,\quad
V_N\asymp W_N\chi_N,\quad 0\le F_N(z)\le\lambda_N,
\]
\[
Q_N(z,u\in K)\le\frac{2F_N(z)G(z-u)F_N(u)}{V_N}.
\tag{NC5}
\]
All repeated query sites are included. For
\[
A_r=\{(x,y):|x-y|_\infty\le r\},\qquad 0\le r\le1,
\]
Tonelli and w_N<=1 consequently give the existing OE7 bound
\[
\begin{aligned}
E_{Q_N}[(\mu_N\otimes\mu_N)(A_r)]
&\le\frac{2\lambda_N^2}{V_N\chi_N^2}
 \sum_z w_N(z)\sum_{|u-z|_\infty\le rN}w_N(u)G(u-z)\\
&\le\frac{2\lambda_N^2W_N}{V_N\chi_N^2}\,
 \chi_{\lfloor rN\rfloor}
 \le C\frac{\chi_{\lfloor rN\rfloor}}{\chi_N}.
\end{aligned}
\tag{NC6}
\]
The endpoint Gaussian in NC2 is unchanged; the radius r is only an observer restriction.

Retain exactly the deterministic SQ radii N_j=floor(n_j/16), after deleting zeros, repetitions and a fixed finite beginning, as specified in OE4–OE5. On these scales,
\[
\frac{\chi_m}{\chi_N}
 \le C\left(\frac{m+1}{N+1}\right)^{3/2},
 \qquad 0\le m\le N,\qquad N=N_j.
\]
Hence OE8 is
\[
E_{Q_N}[(\mu_N\otimes\mu_N)(A_r)]
 \le C(r+N^{-1})^{3/2},\qquad
0\le r\le1,\quad N=N_j.
\tag{NC7}
\]
At r=0 the diagonal lattice atoms remain present. The exponent 3/2 here is a near-diagonal pair-mass exponent. NC7 is not a uniform bound for critical-order Riesz energy.

## 3. Adaptive cover theorem

Let epsilon>0, let k>=1 be a deterministic integer, and let 0<=r<=1 be deterministic. The parameters may depend on N. Let D_1,...,D_k be any subsets of Z^3 satisfying
\[
\operatorname{diam}_\infty(D_i/N)\le r.
\tag{NC8}
\]
Empty sets are allowed. The sets may be selected after seeing the complete native record; there is no independence assumption and no restriction on their locations. Put A=union_i D_i.

The following inequality holds for every coupled record and every such choice:
\[
\xi_N(A/N)^2
 \le k\,(\mu_N\otimes\mu_N)(A_r).
\tag{NC9}
\]
To prove it, disjointize in the given order:
\[
D'_1=D_1,\qquad D'_i=D_i\setminus\bigcup_{h<i}D_h.
\]
The D'_i have the same union, remain of diameter at most rN and are mutually disjoint. If x_i=xi_N(D'_i/N), then
\[
\left(\sum_i x_i\right)^2\le k\sum_i x_i^2.
\]
Moreover,
\[
\begin{aligned}
\sum_i x_i^2
&=\sum_i(\xi_N\otimes\xi_N)
       ((D'_i/N)\times(D'_i/N))\\
&\le(\xi_N\otimes\xi_N)(A_r)
 \le(\mu_N\otimes\mu_N)(A_r).
\end{aligned}
\]
The first inequality uses disjoint pair sets contained in A_r. Without disjointization it would count some pairs repeatedly. This proves NC9.

Define the largest native weighted mass coverable in this way by
\[
\mathcal C_{N,k,r}(S)
=\sup_{\substack{D_1,\ldots,D_k\subset\mathbb Z^3\\
                 \operatorname{diam}_\infty(D_i)\le rN}}
 \frac1{\chi_N}\sum_{z\in S\cap(\bigcup_iD_i)}w_N(z).
\tag{NC10}
\]
The supremum is measurable: each nonempty finite-diameter lattice subset is finite, there are countably many such finite subsets, and k is finite. All quantities are bounded above by W_N/chi_N. An optimizer need not be chosen. Taking the supremum in the pathwise NC9, followed by expectation and Markov, proves
\[
\boxed{
E_{Q_N^{\rm native}}\mathcal C_{N,k,r}^2
 \le Ck\,\frac{\chi_{\lfloor rN\rfloor}}{\chi_N},
\qquad
Q_N^{\rm native}(\mathcal C_{N,k,r}\ge\varepsilon)
 \le\min\left\{1,\frac{Ck}{\varepsilon^2}
                   \frac{\chi_{\lfloor rN\rfloor}}{\chi_N}\right\}.
}
\tag{NC11}
\]
This susceptibility-ratio version holds for every real N>=1 covered by NC6. On the SQ sequence it becomes
\[
\boxed{
E_{Q_N^{\rm native}}\mathcal C_{N,k,r}^2
 \le Ck(r+N^{-1})^{3/2},
\qquad
Q_N^{\rm native}(\mathcal C_{N,k,r}\ge\varepsilon)
 \le\min\{1,Ck\varepsilon^{-2}(r+N^{-1})^{3/2}\}.
}
\tag{NC12}
\]
Constants are independent of the locations and adaptive selection rule. There is no spatial grid union bound.

In particular, for any native-measurable D_N with deterministic diameter bound diam_infinity(D_N/N)<=r_N and any epsilon>0,
\[
Q_N^{\rm native}
 \left(\sum_{z\in S\cap D_N}w_N(z)\ge\varepsilon\chi_N\right)
 \le\min\{1,C\varepsilon^{-2}(r_N+N^{-1})^{3/2}\},
 \quad N=N_j.
\tag{NC13}
\]
If k_N(r_N+N^{-1})^{3/2}->0, NC12 says that the maximum susceptibility-normalized native weight carried by at most k_N such sets tends to zero in L^2 and in probability along these selected scales. This conclusion is about covered weight, not total native weight.

## 4. Mesoscopic clumps and the deterministic-record calibration

For fixed A_0,epsilon>0, take r_N=A_0 N^{-1/2}, for all sufficiently large N. NC13 gives
\[
Q_N^{\rm native}
 \left(
 \begin{array}{c}
 \text{some lattice set D of diameter at most }A_0N^{1/2}\\
 \text{satisfies }\sum_{z\in S\cap D}w_N(z)\ge\varepsilon\chi_N
 \end{array}
 \right)
 \le C_{A_0,\varepsilon}N^{-3/4},
 \qquad N=N_j.
\tag{NC14}
\]
The phrase "some set" is the countable supremum event of NC10. Its center may depend on the native record. For k_N such clumps the bound is C_{A_0,epsilon} k_N N^{-3/4}, capped at one.

For a separate conditional evaluation, now assume the additional two-sided power envelope used in SE:
\[
c(1+|x|_\infty)^{-p}\le G(x)\le C(1+|x|_\infty)^{-p},
\qquad 1<p\le3/2.
\tag{NC15}
\]
This assumption is not a conclusion of OE or the present note. Shell summation gives chi_L asymp (L+1)^(3-p) for all real L>=0. Therefore NC11, without restriction to SQ, proves
\[
Q_N^{\rm native}(\mathcal C_{N,k,r}\ge\varepsilon)
 \le\min\{1,Ck\varepsilon^{-2}(r+N^{-1})^{3-p}\},
\quad 0\le r\le1,\quad N\ge1.
\tag{NC16}
\]
The constants may depend on the fixed power-envelope constants and p.

The already published SE §6 constructs a connected Eulerian clump with asymptotically k_0^3 vertices inside a cube of diameter O(k_0), then attaches a path of length floor(N). The only odd-degree vertices are the attachment point and the other endpoint. Assigning one current unit to the chosen graph and zero to its other incident edges verifies that it is an admissible native odd-component record in every containing finite free box. SE §7 takes k_0 asymp N^(p/3).

Consequently its clump lies in a fixed macroscopic core, has at least c_0 N^p vertices and diameter at most A_0 N^(p/3). On |z|_infinity<=MN, the Gaussian satisfies w_N(z)>=exp(-3M^2/2). Such a clump therefore carries Gaussian weight at least c_1 N^p. Since chi_N asymp N^(3-p), this is normalized mass at least c_2 N^(2p-3).

More generally, take any fixed A_0,c_1>0 and any deterministic integer k>=1. In NC16 put r=A_0 N^(p/3-1), for sufficiently large N, and epsilon=c_2 N^(2p-3), choosing c_2 from the upper bound for chi_N. It follows that
\[
\boxed{
Q_N^{\rm native}\left(
\begin{array}{c}
\text{there are at most k sets D_i of diameter }\le A_0N^{p/3}\\
\text{with }\sum_{z\in S\cap(\bigcup_iD_i)}w_N(z)\ge c_1N^p
\end{array}\right)
\le\min\{1,CkN^{\,3-2p-p^2/3}\}.
}
\tag{NC17}
\]
Indeed the exponent is
\[
-2(2p-3)+(p/3-1)(3-p)=3-2p-p^2/3.
\]
This is a bound on an adaptive cover event and hence on any family of SE-type records with the displayed mass and diameter properties.

For p=3/2, NC17 gives CkN^(-3/4), capped at one, for every sufficiently large real N under NC15. No SQ restriction is needed for this conditional conclusion. For fixed k the exponent is negative precisely when p>3(sqrt(2)-1); in the lower part of SE's stated interval this budget may give no decay. In contrast, the unconditional SQ assertion NC12 remains valid without any power envelope.

The geometric construction and its native admissibility belong to SE and its credited predecessor; NC17 is the new original-law probability upper bound obtained from OE's actual-law near-pair estimate. No optimal prediction-energy calculation is used. The conditional size and power premises do not assert that the actual native component realizes a clump. The probability bound is compatible with SE's strictly positive weight of each admissible record in each containing finite free box, which supplies no probability lower bound uniform in N.

## 5. Limit order and remaining gate

All coupling and estimates are statements about actual currents at fixed N. The adopted OE/OI construction first fixes a finite source cutoff, exhausts true free outer boxes at the prescribed critical coupling, retains complete augmented component records and the first-current parity information, and removes the endpoint cutoff by the original mixture total-variation bound. Summable Gaussian observer tails are controlled separately. It does not condition on infinite parity data or assume a convergence rate uniform in N.

After this actual infinite law is constructed, NC9 is a pointwise set inequality in its coupled components, and NC6–NC7 are already infinite-law expectation estimates. No limit of adaptively chosen finite-volume sets or interchange with a supremum is required. Only then is N sent along the fixed SQ sequence.

The theorem controls an upper concentration tail for the native odd component. It does not supply a susceptibility-scale lower bound for its total Gaussian mass. Even a large augmented measure can coexist with a small native one. In particular, neither NC12 nor NC17 gives a probability bounded away from zero that a native set supports a probability measure with uniformly bounded regularized 3/2-energy. That native critical-energy event remains the missing premise in OE19 and the stronger credited NP/OI capacity interface. No four-source collision-conditioned law is substituted, and no positive Binder amplitude or conformal field-limit claim is made.
