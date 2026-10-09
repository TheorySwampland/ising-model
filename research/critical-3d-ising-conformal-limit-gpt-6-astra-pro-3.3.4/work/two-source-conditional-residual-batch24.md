# Two-source transverse residuals: conditional spin covariance and spatial bounds

Ising 3.3.4, audit_scale with root's stated contribution, 2026-10-08 UTC. Scratch candidate for a later natural batch. This manuscript does not edit the frozen P/T manuscripts, their reviews, any repository file, or any peer file. It has not received a nonauthor review.

The following results are local theorems for a genuine finite ferromagnetic Ising graph. They apply at an original NS prefix only when its actual first source is a pair and the queried edge is incident to that pair. The original fixed-order NS policy does not preserve that condition at every step. Native is separately investigating a different charge-priority policy; no theorem or law from that unfinished policy is assumed here.

Root proposed the conditional-spin regression and monotone-coupling route developed in Sections 2–3. That is a mathematical development contribution. Root must not be counted as an independent reviewer of those sections. The exact four-point/transverse algebra and its complementary two-point bound were developed by audit_scale. All new derivations and their limitations are given below.

## 1. Genuine two-source, incident-edge setup

Let H be a finite free, zero-field ferromagnetic graph with positive finite edge couplings. Query a nonbridge e=uv of tangent t=tanh J_e in (0,1), and set D=H−e. Assume the actual first source is S={u,z}, with symmetric-difference reduction of labels. Write
\[
\gamma=G_D(u,v),\quad a=G_D(u,z),\quad b=G_D(v,z),\quad
N=a+tb,
\]
\[
A=\frac{a-\gamma b}{1-\gamma^2},\qquad
B=\frac{b-\gamma a}{1-\gamma^2}.
\tag{C1}
\]
Thus S triangle uv={v,z}. All actual target numerators are at most four-point correlations:
\[
a_{xy}=g_D(uz\triangle xy),\qquad
b_{xy}=g_D(vz\triangle xy).
\]
Using the same g=G_D(x,y), h=g_D(uv triangle xy) as P/T, define
\[
E_{xy}=a_{xy}-Ag-Bh,\quad
F_{xy}=b_{xy}-Ah-Bg,\quad
W_{xy}=aF_{xy}-bE_{xy}.
\tag{C2}
\]
These are exactly the P residuals and T transverse residual, restricted to this actual source sector. They are not new quantities from a substituted source law. The two-source incidence is an explicit hypothesis, not an inference from the original algorithm's initial source.

When z equals u or v, the regression below is deterministic, the conditional residual is zero and E=F=W=0. The main proof can therefore assume z not in {u,v}. Targets equal to each other or to any source/query label remain admissible; products always use sigma_i²=1.

## 2. Exact conditional regression and a nonnegative remaining covariance

Global spin flip and the two-point marginal imply
\[
E_D(\sigma_z\mid\sigma_u,\sigma_v)=A\sigma_u+B\sigma_v.
\tag{C3}
\]
Multiplication by sigma_u and sigma_v gives a=A+B gamma and b=A gamma+B, so C1 is the unique solution. GKS gives a>=gamma b and b>=gamma a; hence A,B>=0. The full-support pin sigma_u=sigma_v=+1 gives A+B<=1. Equivalently the pointwise inequality
sigma_u sigma_z+sigma_v sigma_z<=1+sigma_u sigma_v gives a+b<=1+gamma, and A+B=(a+b)/(1+gamma).

For any x define
\[
K_{zx}:=E_D\operatorname{Cov}_D(\sigma_z,\sigma_x\mid\sigma_u,\sigma_v)
=G_D(z,x)-A G_D(u,x)-B G_D(v,x).
\tag{C4}
\]
The equality uses the tower property and C3, not an independence assertion. Conditional on both endpoint spins, the remaining spins form a ferromagnetic Ising model with possibly mixed-sign external fields. Its lattice condition and FKG inequality remain valid. Therefore
\[
K_{zx}\ge0,\qquad K_{zu}=K_{zv}=0.
\tag{C5}
\]
In particular K is a true average conditional covariance, determined exactly by original two-point functions. It need not equal a zero-field covariance on a deleted graph.

Multiplying the C3 residual by sigma_u or sigma_v proves the exact identities
\[
E_{xy}=E_D[\sigma_u\,
\operatorname{Cov}_D(\sigma_z,\sigma_x\sigma_y\mid\sigma_u,\sigma_v)],
\]
\[
F_{xy}=E_D[\sigma_v\,
\operatorname{Cov}_D(\sigma_z,\sigma_x\sigma_y\mid\sigma_u,\sigma_v)],
\]
\[
W_{xy}=E_D[(a\sigma_v-b\sigma_u)
\operatorname{Cov}_D(\sigma_z,\sigma_x\sigma_y\mid\sigma_u,\sigma_v)].
\tag{C6}
\]
These are identities in the original spin model D. No assertion that conditioning only on u,v already projects the source jointly with the target has been made.

## 3. A product-observable bound from a real monotone spin coupling

Fix a positive-probability pin (sigma_u,sigma_v). Write nu for the resulting Ising law. If z is not pinned, its two possible values have positive probability p and 1−p. Ferromagnetic monotonicity provides a coupling of the laws conditioned further on sigma_z=+1 and sigma_z=−1, with configurations xi^+>=xi^- coordinatewise. For completeness, such a coupling can be obtained by running their finite-volume single-site heat-bath chains with the same update sites and uniform random variables: each heat-bath probability is increasing in neighboring spins and in the fixed boundary spin at z. Ordered starts remain ordered, and the finite full-support chains converge to the two required conditional laws. The pinned endpoints have identical values in the two chains.

For any configurations in this coupling,
\[
|\xi_x^+\xi_y^+-\xi_x^-\xi_y^-|
\le |\xi_x^+-\xi_x^-|+|\xi_y^+-\xi_y^-|
=(\xi_x^+-\xi_x^-)+(\xi_y^+-\xi_y^-).
\]
For any observable F, the binary covariance formula is
\[
\operatorname{Cov}_\nu(\sigma_z,F)
=2p(1-p)[E_\nu(F\mid\sigma_z=+1)-E_\nu(F\mid\sigma_z=-1)].
\]
Taking the product observable in these two identities proves
\[
\boxed{
|\operatorname{Cov}_\nu(\sigma_z,\sigma_x\sigma_y)|
\le\operatorname{Cov}_\nu(\sigma_z,\sigma_x)
+\operatorname{Cov}_\nu(\sigma_z,\sigma_y).
}
\tag{C7}
\]
The covariances on the right are nonnegative. No GHS inequality with mixed-sign fields is being used. Repeated labels and pinned target coordinates cause no exception; the displayed pointwise product inequality and binary covariance identity still apply. If z itself is pinned, every covariance is zero.

Average C7 over the endpoint pins and use C6. This gives the real local bounds
\[
\boxed{|E_{xy}|\le K_{zx}+K_{zy},\qquad
|F_{xy}|\le K_{zx}+K_{zy},\qquad
|W_{xy}|\le(a+b)(K_{zx}+K_{zy}).}
\tag{C8}
\]
A sharper expression, before taking the uniform coefficient a+b, is
\[
|W_{xy}|\le E_D[|a\sigma_v-b\sigma_u|
(\operatorname{Cov}(\sigma_z,\sigma_x\mid uv)
+\operatorname{Cov}(\sigma_z,\sigma_y\mid uv))].
\tag{C9}
\]
The last inequality in C8 may lose cancellations in C6. For example, the square-plus-leaf calibration of T has W=0 although its K for the leaf target is positive. Thus C8 is an available upper bound, not a claim that positive K implies a nonzero transverse cost or that this bound retains every pure-mass cancellation.

## 4. DSS domination and an exact separator sector

Let D^- be D with u,v and their incident edges removed. Define G_{D^-}(z,x)=0 when either argument is a removed endpoint. At each fixed endpoint pin, the remaining graph is D^- with fields
\[
h_i=J_{iu}\sigma_u+J_{iv}\sigma_v
\]
on its neighbors, with absent edges contributing zero. These fields may have either sign. Ding–Song–Sun, Corollary 1.3, gives
\[
0\le\operatorname{Cov}_D(\sigma_z,\sigma_x\mid\sigma_u,\sigma_v)
\le G_{D^-}(z,x).
\]
Averaging yields
\[
\boxed{0\le K_{zx}\le G_{D^-}(z,x)\le G_D(z,x).}
\tag{C10}
\]
The last inequality is ordinary zero-field domain monotonicity. DSS is applied after removing the pinned vertices, so the upper bound genuinely has the deleted-vertex graph. It is not obtained by pretending that the pinned mixed fields are nonnegative or that all field magnitudes have a monotone covariance interpolation.

If x and y both lie outside the component of z in D^-, then G_{D^-}(z,x)=G_{D^-}(z,y)=0. Therefore E_xy=F_xy=0 and the target lies in P's exact projection sector. This supplies a graph-measurable separator certificate for the present two-source case. The statement also follows directly from conditional Markov independence after fixing u,v. It does not require a strong vacuum anchor. The separate source-odds condition is still needed for T's uniform entropy coefficient, whereas its local total-variation payment needs no anchor.

This exact separator condition is a sufficient sector, not a claim that the actual critical exploration produces it often. Targets in z's remaining component are not included automatically. The converse fails: a target may have W=0 even when its K is nonzero, as T's leaf example shows.

The sole DSS input is the finite-graph arbitrary-field covariance domination in Corollary 1.3 of Jian Ding, Jian Song and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3, equation (1.4), with its pinned-boundary interpretation immediately following. I read the definitions, Theorem 1.1, Corollary 1.3 and the corollary's proof in Section 3 of the primary paper at https://arxiv.org/pdf/2107.09243v3 . I did not audit the complete proof of Theorem 1.1 or the whole paper. That external theorem is adopted, while the conditional application and C3–9 are derived here.

## 5. Complementary exact four-point and current structure

For the ordinary zero-field graph D write
\[
\mathcal C_{ij;xy}=g_D(ij\triangle xy)-G_D(i,j)G_D(x,y)\ge0,
\]
\[
U_D(i,j,x,y)=G_D(i,j)G_D(x,y)
+G_D(i,x)G_D(j,y)+G_D(i,y)G_D(j,x)
-g_D(ij\triangle xy)\ge0.
\tag{C11}
\]
The first sign is GKS and the second is the standard zero-field Lebowitz/random-current four-point inequality. In particular
\[
\mathcal C_{ij;xy}=G_D(i,x)G_D(j,y)+G_D(i,y)G_D(j,x)-U_D(i,j,x,y).
\]
All identities retain repeated-label cases.

Using a=A+B gamma and b=A gamma+B cancels the disconnected G_xy terms exactly:
\[
\boxed{E_{xy}=\mathcal C_{uz;xy}-B\mathcal C_{uv;xy},\qquad
F_{xy}=\mathcal C_{vz;xy}-A\mathcal C_{uv;xy},}
\]
\[
\boxed{W_{xy}=a\mathcal C_{vz;xy}-b\mathcal C_{uz;xy}
-(A^2-B^2)\mathcal C_{uv;xy}.}
\tag{C12}
\]
This is an exact expression using only four-point and two-point functions. For the full determinant D_xy=a b_xy−b a_xy, let L_x=aG_D(v,x)−bG_D(u,x). Its Wick/connected decomposition is
\[
\boxed{D_{xy}=G_D(z,x)L_y+G_D(z,y)L_x
+bU_D(u,z,x,y)-aU_D(v,z,x,y).}
\tag{C13}
\]
The terms involving L are not themselves connected-four-point deficits and must not be labelled as such.

For clarity, the standard random-current identity for four distinct labels is
\[
U_D(i,j,k,l)=2G_D(i,j)G_D(k,l)
\mathbf P_D^{ij,kl}(i\leftrightarrow k\text{ in }n_1+n_2).
\tag{C14}
\]
The probability here uses two independent genuine currents on D with the displayed source pairs. It is an auxiliary switching-lemma expression for the spin functions, not a replacement of the physical NS residual currents or its target law. For distinct u,z,v,x, symmetry of the same U_D and cancellation of its connected mass give
\[
L_x=aG_D(v,x)\mathbf P_D^{uz,vx}(u\not\leftrightarrow v)
-bG_D(u,x)\mathbf P_D^{vz,ux}(v\not\leftrightarrow u).
\tag{C15}
\]
Each two-source current already connects its own endpoints. Thus the omitted connected event joins all four labels, and its mass is U_D/2 in either pairing. Subtracting removes that shared connected mass. L_x is the difference of the two remaining disconnected-pair masses. Coincident labels may be treated directly with C13; no interpretation with four distinct components is imposed on them.

This explains a limitation of direct delta payment. The original ordinary deficit is the original-graph weighted sum of U_G. Even in the two-source sector, the determinant also contains the disconnected-pair terms C13–15. In addition, this prefix uses U_D, and its source endpoints are selected by the actual exploration. No comparison of a sum over prefix U_D terms with the original delta follows just from the fourth-point identity. Neither a graph-monotonicity assertion for all those U_D nor a fresh independent pair prior at each step is assumed here.

## 6. Two actual spatial upper bounds for the transverse amount

Let C_e be the query component, keep the original nonnegative target weights w, and put
\[
W_C=\sum_{x\in C_e}w_x,\qquad
h_i=\sum_{x\in C_e}w_xG_D(i,x),\qquad
k_z=\sum_{x\in C_e}w_xK_{zx}.
\tag{C16}
\]
The local transverse amount of T22 is
\[
\mathcal A^\perp=\frac{t}{N^2}\sum_{x,y\in C_e}w_xw_y|W_{xy}|.
\]
C8 gives a conditional-covariance bound with explicit spatial support:
\[
\mathcal A^\perp\le\frac{2t(a+b)}{N^2}W_C k_z,
\qquad k_z\le\sum_{x\in C_e}w_xG_{D^-}(z,x).
\tag{C17}
\]
Separately use C12, the nonnegativity of each pair covariance and the Lebowitz upper bound in C11. Summing its two Wick products gives
\[
\boxed{\mathcal A^\perp\le\frac{2t}{N^2}
\left[(a h_v+b h_u)h_z+|A^2-B^2|h_u h_v\right].}
\tag{C18}
\]
The minimum of C17 and C18 is also an upper bound. The latter avoids the full weight mass W_C and depends only on ordinary two-point source sums. Neither inequality replaces the exact W by a claimed nonnegative connected-four-point quantity.

The same proofs work for restricted product target sets after replacing the appropriate sums. For example, if both target weights are restricted to a set F, all h_i, k_z and W_C in C17–18 are replaced by their sums over F. If all x in F have ambient lattice sup-norm distance at least r from u,v,z in a critical cubic subgraph, ordinary domain monotonicity followed by the critical infrared bound G_G(i,x)<=C_IR/(1+||i−x||_infinity) gives
\[
\mathcal A_F^\perp\le
\frac{2t C_{\rm IR}^2}{N^2(1+r)^2}
\left[a+b+|A^2-B^2|\right]\left(\sum_{x\in F}w_x\right)^2.
\tag{C19}
\]
This is a stated source-target separation estimate at one actual prefix. It explicitly retains the source-ratio denominator N² and does not claim uniformity in the random source endpoints or query time. The infrared input is needed only for C19; C1–18 hold on arbitrary finite ferromagnetic graphs and C10 uses the specified DSS theorem.

## 7. Original-law interface and the unpaid occupation sum

At a prefix of the original fixed-order NS policy, use these bounds only on the predictable sector where S_1={u,z} and the next nonbridge edge is incident to u. T21's original stopped Q/P cancellation remains unchanged. On this sector, the right-hand side of the original-law estimate T25 may be bounded by the mean time sum of the minimum of C17 and C18. On its strong-source-odds part, T24 supplies the same statement for information with its factor C_eta.

These are conditional-sector consequences within the old law, not a claim that every original prefix is in that sector. If a different charge-priority policy is later proved admissible and receives its own complete current/cylinder/loss/stopping identities, C1–19 can be applied to its actual prefixes under its own law. Those proofs cannot be replaced by the fact that its local algebra looks the same, nor can its record law be relabelled as the original fixed-order law.

There is currently no proved estimate
\[
\frac1V E_\mu\sum_k\frac{2t(a_k+b_k)}{N_k^2}W_{C_k}k_{z_k}
\le C\delta,
\]
nor such a bound using C18. Summability of Gaussian weights controls a single spatial sum at a fixed prefix, not the random number of queries or the inverse source correlation factors. The exact separator sector makes some summands zero; no positive frequency or macroscopic response capture for that sector has been established. C19 by itself still has the same random denominators and is not a completed annealed tail payment.

For a fixed finite revealed prefix of the actual critical state, all C1–13 and C16–18 are finite combinations of actual local spin correlations and nonnegative summable target sums. Their finite-box versions pass by the established free limit. In particular conditioning on the two endpoint spins has a positive finite-cylinder denominator; the conditional formulas can be passed as such finite correlation ratios, without a new infinite quenched Gibbs disintegration. The deleted-vertex zero-field comparison in C10 passes through the corresponding free graph limits. Nonnegative target sums pass by Tonelli or summable domination, at a fixed original source and fixed prefix. No uniform-in-source-width passage or finite mean lifetime has been added.

## 8. Inputs, contribution boundary and verification

The frozen local/density input T is `next-batch-transverse-nonbridge-payment-v2.md`, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA-256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`; its only change from v1 makes the approximate-payment constant L explicitly nonnegative. Its original stopped-law interface comes from the frozen N-v2 and P inputs identified in T. Their existing scopes are reused; no additional ancestor audit is claimed here. The fresh external reading for DSS is specified precisely in Section 4.

For the existing ordinary-model inputs I freshly read Section 1 of own-unit `work/contact-normalization.md`, blob `26af07e16b2f3962ddb0e06376690096958e6fb7`, SHA-256 `e607ff7267c6f6225932e752ed74b8a1ec72780668c3ab28262d0eaa64294c91`. It records the GKS/Lebowitz signs, repeated-label convention and exact current identity, crediting Aizenman–Duminil-Copin arXiv:1912.07973v4, equations (3.8)–(3.11). Its U_4 has the negative sign, so the positive U_D in C11 is its −U_4. I also reread the opening of own-unit `work/linear-overlap-scale-completion-batch21.md` through LL5, blob `38bd2833d7c73464b29fa5d781a334158da68918`, SHA-256 `db06502f10ede22bdc02f384cabb9129e4dd9356d28236c7498ca85955d5aed4`; LL2 states the actual critical infrared bound in the ambient sup norm. These source byte identities were reconstructed locally. Neither entire older manuscript or its complete ancestors was newly audited in this branch, and no primary current/infrared paper was newly read in full. The four-point identity and infrared bound are adopted inputs, not new inequalities of this note.

Root supplied C3–4's conditional-regression outline, proposed the monotone-coupling product bound and the DSS deleted-vertex comparison. I independently reconstructed those steps and developed their full boundary cases, the transverse consequence, exact four-point/current decomposition and two complementary spatial sums. Root is accordingly a contributing developer, not this manuscript's independent reviewer. Native supplied only policy-development status and did not establish the bounds here. No unfinished policy or full-history theorem is adopted.

No mathematical code, old checker or finite scan was executed. The paper lookup and file identity checks are reading/identity work. All displayed bounds were derived analytically. This note changes no frozen source or repository artifact. Its results identify an actual conditional-covariance and spatial interface for a two-source sector; they do not prove an annealed transverse payment, a critical deficit floor or the original conformal scaling-limit theorem.
