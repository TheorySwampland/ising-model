# Augmented current intersection stays bounded along a cooled block hierarchy

Date: 2026-10-06. Author: Lacia, four-current lane, with the fiber-probe branch. Status: complete proof; [fresh independent full-proof review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-augmentation-review.md) passed.

For each sufficiently large stage of the [cooled critical block construction](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md), the actual augmented-current intersection probability has an upper bound determined by the same probability in the base block. A quartic moment inequality makes the ratio to the physical fourth defect stay below six along finite hierarchies built from one spin, with block counts chosen sufficiently large at each stage. The source is uniform and unchanged between the two current experiments, and repeated endpoint labels are retained throughout.

The same finite hierarchies can simultaneously make the nonlinear replica-prediction ratio \(\mathbb E m(\zeta)^2/\kappa\) arbitrarily large while keeping the augmentation ratio below six, as proved in (28). Thus failure of that stronger overlap criterion does not force failure of augmented-current transfer on these models.

This is a bound for the displayed hierarchical construction. It does not prove a universal factor-six comparison for arbitrary finite ferromagnets, and six is not claimed to be optimal for the actual current probabilities. The result is separate from the inverse-bubble coefficient ceiling \(1/3\).

## Model and statement

Let \(H\) be a finite weighted vertex-transitive zero-field ferromagnetic Ising graph with \(m\) vertices and finite nonnegative pair couplings. Put

\[
M_H=\sum_{i\in H}\sigma_i,\qquad
V=\mathbb E_H M_H^2,\qquad
\kappa=\frac{3V^2-\mathbb E_HM_H^4}{2}>0,
\qquad d=\frac\kappa{V^2}.
\tag{1}
\]

The augmented cluster law \(Q_H\) is the following original source average. Draw ordered endpoints \((a,b)\), including \(a=b\), with probability \(G_H(a,b)/V\). Given them, draw an independent current with sources \(a\mathbin\triangle b\) and a sourceless current, and retain the full component \(C\) of the marked vertex \(a\) in their union. Define

\[
p=p(H)=\mathbb P_{Q_H\otimes Q_H}(C\cap C'\ne\varnothing),
\qquad r(H)=\frac{p(H)}{d(H)}.
\tag{2}
\]

In particular the two clusters use the same uniform positive source. The mark is retained when the source set cancels.

For fixed \(A\ge0\), form \(T_{n,A}(H)\) from \(n\) copies of \(H\) by the spin tilt

\[
\exp\!\left(\frac{J_{n,A}}{2n}M^2\right),
\qquad
J_{n,A}=\frac1{V+A\sqrt\kappa/\sqrt n},
\qquad M=\sum_{\alpha=1}^n\sum_{i\in H}\sigma_{\alpha i}.
\tag{3}
\]

As before, every distinct pair of spins receives additional coupling \(J_{n,A}/n\), including pairs within one block. Write \(p_n,d_n\) for (1)–(2) in this new graph. Define

\[
\nu_A(dx)=\frac{e^{-x^4/12-Ax^2/2}}{\int_{\mathbb R}e^{-y^4/12-Ay^2/2}\,dy}\,dx,
\qquad
q_A=\mathbb E_{\nu_A}X^2,
\qquad
k_A=\frac{3q_A^2-\mathbb E_{\nu_A}X^4}{2},
\qquad b_A=\frac{k_A}{q_A^2}.
\tag{4}
\]

**Theorem.** For every fixed base satisfying (1) and every fixed \(A\ge0\),

\[
\boxed{
\limsup_{n\to\infty}p_n
\le1-\exp\!\left(-q_A^2\frac{p}{d}\right),
\qquad
d_n\longrightarrow b_A>0.}
\tag{5}
\]

Moreover, for every finite \(A\ge0\),

\[
\boxed{1-e^{-6q_A^2}<6b_A.}
\tag{6}
\]

Consequently if \(r(H)\le6\), then \(r(T_{n,A}(H))<6\) for every sufficiently large finite \(n\). Starting from one spin, where \(r=1\), any prescribed finite number of stages, with finite cooling parameters, can be carried out with sufficiently large finite block counts while keeping \(r<6\).

The limit for \(d_n\), and all spin-moment inputs below, are proved in the companion [block hierarchy note](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md), equations (5) and (7)–(12). In particular, for each fixed base and cooling parameter,

\[
V_n:=\mathbb E M^2\sim\frac{q_AV^2}{\sqrt\kappa}n^{3/2},
\qquad
\mathbb E|M|^{2j}=O(n^{3j/2})
\tag{7}
\]

for every fixed integer \(j\). No uniformity in a growing base or in \(A\) is used.

## Block record and exact local cluster law

Let \(H_n\) be the base block with the added within-block coupling \(J_{n,A}/n\) on every distinct pair. Its current partition function is \(Z_n\), its uniform-source variance is \(V'_n\), and its augmented cluster law is \(Q_{H_n}\). Set \(\chi'_n=V'_n/m\) and \(p'_n=p(H_n)\). Since this is a fixed finite graph and the added coupling tends to zero,

\[
V'_n\to V,\qquad \chi'_n\to V/m,
\qquad p'_n\to p.
\tag{8}
\]

The last continuity follows directly from the finite current sums: their absolutely convergent power series are locally uniformly dominated by the unrestricted exponential edge-weight sums, and the denominator stays positive. One may pad the base by edges of zero coupling before taking this limit.

For one augmented current experiment on the full graph, let \(D_\alpha\) count all external links incident to block \(\alpha\), with multiplicity and in both current colors. Call a block exceptional if it contains either marked endpoint or if \(D_\alpha\ge4\). Every other block has even external degree in each color: there is no source inside it, and summing current parity over that block leaves only its external links. Thus a nonexceptional block has total external degree zero or two. In the degree-two case, both external links have the same color.

The following finite factorization keeps microscopic port labels explicit. For each unordered pair of distinct blocks and each color, aggregate all external current multiplicities into a number of links, distinguish those links, and assign their two microscopic endpoints. If the common external coupling is \(K=J_{n,A}/n\), then

\[
\prod_{u,v\in H}\frac{K^{n_{uv}}}{n_{uv}!}
\]

is recovered by giving the aggregate count \(N=\sum_{u,v}n_{uv}\) the weight \((Km^2)^N/N!\) and assigning each distinguished link two independent uniform ports in its endpoint blocks. The multinomial count of assignments with specified multiplicities verifies this equality. Parallel links and repeated ports therefore cause no extra factor.

Reveal the colored external block multigraph, the marked endpoint blocks, their microscopic marks, and the microscopic ports and complete internal current records at every exceptional block. Internal records at external-degree-zero unmarked blocks may be integrated out. Leave the two ports and the internal currents at every degree-two nonexceptional block unrevealed.

At such a remaining block, the two ports \(u,v\) are initially independent uniform vertices. The same-color internal current has sources \(u\mathbin\triangle v\), and the other color is sourceless. Their raw internal partition sum is

\[
Z_n^2G_{H_n}(u,v).
\]

After summing the ports, the normalizing factor is \(Z_n^2V'_n/m^2\), independent of the revealed record. Conditional on that record, the port pair has probability \(G_{H_n}(u,v)/V'_n\), and the internal marked full component has exactly law \(Q_{H_n}\). If the sourced internal color is the second color, exchanging the names of the two currents leaves this union-component law unchanged. When \(u=v\), the boundary cancels and the common port remains the marked vertex.

The resulting local augmented components are independent between the degree-two blocks and independent of the revealed record. The two ports always lie in the same full internal component: distinct sources must belong to one current component, and coincident ports already share a vertex. Consequently the set \(I\) of degree-two nonexceptional blocks visited by the full marked cluster is determined by the revealed record alone. To determine it, connect the two ports through each such block and use the revealed internal connectivity at exceptional blocks. The shape of an unrevealed local component cannot change that membership.

It follows that, conditional on the record, each visited block in \(I\) contributes one independent \(Q_{H_n}\) component. In particular,

\[
\mathbb E|C|=\chi'_n\,\mathbb E|I|+E_n,
\qquad 0\le E_n\le m\,\mathbb E N_{\mathrm{exc}},
\tag{9}
\]

where \(N_{\mathrm{exc}}\) is the total number of exceptional blocks. The mean local size is the exact first-visit identity \(\mathbb E_{Q_{H_n}}|C|=V'_n/m\). The same identity on the full vertex-transitive graph gives \(\mathbb E|C|=V_n/(nm)\). These finite current identities retain repeated marks; see [the inherited first-visit formula](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/collective-loop-compensation.md), equation (5), with its primary locator in Aizenman–Duminil-Copin, Proposition A.3.

## Exceptional block estimate

The expected number of exceptional blocks is bounded independently of \(n\), with a constant allowed to depend on the fixed base and \(A\). This bound concerns all blocks, not merely those visited by the marked component.

For a spin configuration, write \(M_\alpha\) for its magnetization in block \(\alpha\) and

\[
X_\alpha=M_\alpha(M-M_\alpha).
\]

Scale by a variable \(z\) all external edge couplings incident to this block, in both current colors. The raw partition sum for the original uniform-source mixture is \(Z(z)^2V_n(z)\). Four derivatives at \(z=1\) therefore give the exact factorial-current identity

\[
\mathbb E(D_\alpha)_4
=\frac{K^4}{V_n}
\mathbb E_{\sigma,\tau}
\left[M(\sigma)^2
\{X_\alpha(\sigma)+X_\alpha(\tau)\}^4\right],
\qquad (D)_4=D(D-1)(D-2)(D-3),
\tag{10}
\]

where \(\sigma,\tau\) are independent copies of the full spin model. This identity includes the original source-pair mixture through the factor \(M(\sigma)^2/V_n\); it is not a sourceless-current replacement. It counts both colors and every external link multiplicity.

Since \(|M_\alpha|\le m\), equation (10) is bounded by

\[
C_mK^4\left(\frac{\mathbb E M^6}{V_n}+\mathbb E M^4+1\right)
=O(n^{-1})
\tag{11}
\]

using (7), and \(K=O(n^{-1})\). At most two blocks contain marked endpoints. Since \(\mathbf1_{D\ge4}\le(D)_4/24\), summing (11) proves

\[
\mathbb E N_{\mathrm{exc}}=O(1).
\tag{12}
\]

Substituting (7)–(8) and (12) into (9) gives

\[
\boxed{\frac{\mathbb E|I|}{\sqrt n}\longrightarrow
\frac{q_A}{\sqrt d}.}
\tag{13}
\]

Also the expected number of blocks visited by \(C\) is at most \(\mathbb E|C|=O(\sqrt n)\).

## Intersection and finite convexity

Take two independent original augmented experiments, with sets \(I,I'\) from their revealed records. Block permutations preserve each experiment. A union bound, independence between the experiments, and (12) show that the probability of a common visited block which is exceptional in either experiment is at most

\[
\frac{2\,\mathbb E N_{\mathrm{exc}}\,
\mathbb E(\text{number of visited blocks})}{n}
=O(n^{-1/2}).
\tag{14}
\]

Using the total exceptional set in this bound only enlarges the event. No independence within one cluster is needed.

At a common block in \(I\cap I'\), the two local components are independent samples from \(Q_{H_n}\), independently across such blocks and independently of the revealed records. Thus their conditional probability of avoiding at every common nonexceptional block is exactly

\[
(1-p'_n)^{|I\cap I'|}.
\tag{15}
\]

Conditional on their sizes, \(I,I'\) are independent uniform subsets of the \(n\) blocks. For deterministic sizes \(k,l\), define

\[
H_{n,p}(k,l)=\mathbb E(1-p)^{|S_k\cap T_l|},
\tag{16}
\]

where \(S_k,T_l\) are independent uniform subsets of those sizes. This function is symmetric and separately discretely convex. Indeed, retain each point of \(T_l\) independently with probability \(p\). The retained size \(R\) is binomial \(\operatorname{Bin}(l,p)\), and, conditional on \(R\), the retained subset is uniform. Therefore

\[
H_{n,p}(k,l)=\mathbb E_R\frac{\binom{n-k}{R}}{\binom nR}.
\tag{17}
\]

For each fixed \(R\), the second forward difference in \(k\) is \(\binom{n-k-2}{R-2}/\binom nR\ge0\), with the usual zero convention for out-of-range lower arguments. This proves convexity in \(k\), and symmetry proves it in \(l\), including the finite cutoff where ordinary avoidance vanishes.

Let \(\widetilde H_{n,p}\) be bilinear interpolation on the integer grid \([0,n]^2\). It is separately convex, because interpolation in the other variable is a nonnegative combination of convex piecewise-linear functions. Independence of the two experiments permits Jensen in each variable, yielding

\[
\mathbb E(1-p'_n)^{|I\cap I'|}
\ge \widetilde H_{n,p'_n}(\mathbb E|I|,\mathbb E|I|).
\tag{18}
\]

There is also an exact finite bound before taking limits. Write \(\mu_n=\mathbb E|C|=V_n/(nm)\), \(\beta_n=\mathbb E N_{\mathrm{exc}}\), and \(s_n=\min\{n,\mu_n/\chi'_n\}\). Equation (9) gives \(\mathbb E|I|\le s_n\), and soft avoidance decreases in either set size. Thus (14)–(18), with the union bound in its finite form, imply

\[
\boxed{p_n\le1-\widetilde H_{n,p'_n}(s_n,s_n)
+\frac{2\beta_n\mu_n}{n},\qquad
\beta_n\le2+\frac n{24}\mathbb E(D_1)_4.}
\tag{18a}
\]

The factorial moment on the right is the exact spin quantity in (10). This finite inequality does not require the cooling asymptotics.

If \(k/\sqrt n\to x\), \(l/\sqrt n\to y\), and \(p_n'\to p\), the hypergeometric intersection size tends to a Poisson variable of mean \(xy\). Hence

\[
H_{n,p'_n}(k,l)\longrightarrow e^{-pxy}.
\tag{19}
\]

One direct check uses the factorial moments \(\mathbb E(|S_k\cap T_l|)_j=(k)_j(l)_j/(n)_j\to(xy)^j\); for bounded \(x,y\), these moments also give uniformly bounded exponential moments, which justify the Poisson limit and its bounded generating function. Alternatively (17), binomial concentration, and the product formula for ordinary avoidance give the same limit. Equation (19) applies to each of the four integer neighbors used by the interpolation in (18).

Combining (13)–(15) and (18)–(19) proves

\[
\limsup_n p_n\le1-e^{-p q_A^2/d},
\]

the asserted current bound in (5). All random-set independence used here is between the two original experiments or between the exactly factored degree-two local components.

## Quartic barrier at six

For this section write \(q=q_A\), \(b=b_A\). Integration by parts and differentiation under the quartic density give

\[
\mathbb E X^4=3-3Aq,
\qquad
\frac{dq}{dA}=-\frac12\operatorname{Var}(X^2)
=-\frac{3-3Aq-q^2}{2}<0.
\tag{20}
\]

Thus \(A\mapsto q_A\) has a differentiable inverse \(\mathcal A(q)\) on \((0,q_0]\), where \(q_0=q_{A=0}\). The bound (6) is equivalent to

\[
\mathcal A(q)>L(q),\qquad
L(q)=\frac1q-\frac89q-\frac19q e^{-6q^2}.
\tag{21}
\]

First the inequality is strict for small positive \(q\). The controlled Gaussian expansions in the [block hierarchy note](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md), equations (17)–(19), with \(\epsilon=A^{-2}\), give

\[
q_A^2=\epsilon-2\epsilon^2+\frac{19}{3}\epsilon^3+O(\epsilon^4),
\qquad
b_A=\epsilon-5\epsilon^2+\frac{100}{3}\epsilon^3+O(\epsilon^4).
\tag{22}
\]

Consequently

\[
6b_A-(1-e^{-6q_A^2})=54\epsilon^3+O(\epsilon^4)>0
\tag{23}
\]

for sufficiently large \(A\), which proves (21) near zero.

Second this positive gap cannot have a first zero. At a contact \(\mathcal A(q)=L(q)\), equation (20) gives, with \(x=6q^2>0\),

\[
\begin{aligned}
\mathcal A'(q)-L'(q)
&=\frac{8+(1-2x)e^{-x}}9
-\frac{6(1-e^{-x})}{x(5+e^{-x})}>0.
\end{aligned}
\tag{24}
\]

For a complete sign check, multiply the right-hand side by the positive denominator \(9x(5+e^{-x})e^{2x}\). The numerator becomes

\[
P(x)=(40x-54)e^{2x}+(54+13x-10x^2)e^x+x-2x^2.
\tag{25}
\]

Its coefficients through degree two vanish. For degree \(j\ge3\), its coefficient times \(j!\) is

\[
c_j=2^{j-1}(40j-108)-10j^2+23j+54.
\]

Here \(c_3=81>0\). For \(j\ge4\), use \(2^{j-1}\ge j\) and \(40j-108\ge10j\) to obtain \(c_j\ge23j+54>0\). Therefore \(P(x)>0\) for every \(x>0\), proving the strict derivative sign in (24). A differentiable gap positive immediately before its first zero would have derivative at most zero there. This contradiction proves (21), and hence (6), on the full interval \(0<q\le q_0\).

Since the left side of (6) is positive, the same argument also proves \(b_A>0\) for every finite \(A\ge0\). This supplies the positivity assertion in (5) without importing a separate strict quartic GHS statement.

## Finite iteration and scope

Define the increasing function

\[
\Phi_A(r)=\frac{1-e^{-q_A^2r}}{b_A}.
\tag{26}
\]

Equations (5)–(6) give \(\limsup_n r(T_{n,A}(H))\le\Phi_A(r(H))\), and \(\Phi_A(6)<6\). Therefore any fixed finite base with \(r(H)\le6\) has a strictly positive margin below six in the one-level limiting upper bound. For every sufficiently large finite block count, the actual ratio is below six and its physical defect is positive.

Begin with one spin, for which \(p=d=1\). At each of finitely many stages, first fix the finite cooling parameter and the already constructed finite base, and then choose a sufficiently large finite block count. This retains \(r<6\) at every stage. The block count can also be required to satisfy any other finitely many one-level approximation conditions whose limits hold for that same fixed base. There is no bound here uniform in a growing base or in the cooling parameter, and arbitrary small block counts are not covered.

The value six is a property of this uniform barrier argument. For a putative barrier \(c>0\), the same expansion gives

\[
cb_A-(1-e^{-c q_A^2})
=\frac{c(c-6)}2\,A^{-4}+O(A^{-6}).
\tag{27}
\]

Thus a smaller positive constant cannot be invariant under this particular Jensen upper map for all large cooling parameters. This does not rule out a sharper analysis of the actual current probabilities, including a factor-two comparison.

## Simultaneous overlap separation

The same finite graphs can have unbounded nonlinear overlap prediction while keeping the augmentation ratio below six. For independent spin replicas, write \(\zeta_i=\sigma_i\tau_i\), \(m(\zeta)=\mathbb E[M_\sigma M_\tau\mid\zeta]\), and \(\rho=\mathbb E m(\zeta)^2/\kappa\). The [overlap hierarchy obstruction](overlap-hierarchy-obstruction.md), equations (21)–(27), passed its [independent full-proof review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/overlap-hierarchy-review.md) and proves a finite-level growth estimate for \(\rho\) under exactly the tilt (3).

Fix any finite \(R>1\). Choose the finite \(A=A(R)\) and \(\epsilon=A^{-2}\) from equation (25) of that note. Starting from one spin, suppose an already chosen finite base has \(1\le\rho\le R\) and augmentation ratio \(r<6\). The overlap estimate holds for every sufficiently large finite copy number and gives \(\rho_{\mathrm{new}}\ge\rho+\epsilon/2\). The strict buffer following (26) of the present note also holds for every sufficiently large finite copy number and gives \(r_{\mathrm{new}}<6\). Choose one finite copy number above both thresholds. Positive output fourth defect can be imposed at the same time.

If the new overlap ratio exceeds \(R\), stop; otherwise repeat with that entire finite output fixed as the next base. The overlap ratio increases by at least \(\epsilon/2\) until stopping, so only finitely many enlargements are needed. Every chosen model is an actual finite vertex-transitive ferromagnet with the original uniform positive source. Consequently, for every \(R>1\), one and the same finite model can satisfy

\[
\boxed{\frac{\mathbb E m(\zeta)^2}{\kappa}>R,
\qquad \frac{p}{d}<6.}
\tag{28}
\]

The cooling parameter depends on the target \(R\), and no uniform finite-size rate is required. Equation (28) distinguishes the stronger nonlinear-overlap criterion from actual augmented-current intersection. It is not an inverse-bubble counterexample: as explained in equation (28) of the overlap note, the inverse-bubble quadratic form is only the squared norm of the linear-coordinate projection of \(m\), which can be smaller than \(\mathbb E m^2\).

The construction retains the original source law and actual full sourced-plus-sourceless components. It neither treats a fixed-total-current recoloring estimate as an averaged theorem nor replaces the current component by an auxiliary percolation cluster. Within the specified asymptotic block construction, the augmentation ratio stays bounded even though the inverse-bubble ratio can approach \(1/3\). A comparison on every finite ferromagnet, and a positive quartic lower bound for the critical cubic model, remain separate questions.
