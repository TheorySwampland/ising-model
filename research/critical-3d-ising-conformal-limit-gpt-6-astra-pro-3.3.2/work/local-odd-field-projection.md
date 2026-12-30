# Local odd fields and fixed microscopic amplitude ratios

Research record for the new independent unit `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/`. Read-only repository baseline: `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`. All statements below concern the critical free infinite-volume nearest-neighbor Ising state on \(\mathbb Z^3\), unless a comparison or an unproved estimate is explicitly named. No other unit is treated as authoritative merely because it has an internal review label.

## 1. What this pass establishes

The normalization problem has a useful exact-model microscopic counterpart. Every fixed finite odd spin monomial has a direction-independent far-field amplitude relative to one spin. Every fixed finite strictly positive bond perturbation has a finite, strictly positive far-field amplitude ratio. These are actual consequences of the three-dimensional current IIC theorem and the finite-graph switching algebra; they do not presume a scaling exponent, regular variation, a limiting covariance, or a field limit.

The two-window current argument also proves that every fixed local odd observable, after subtraction of its spin amplitude, vanishes under the spin variance normalization along all real meshes in every finite L^p and in law in strong S′. Section 10 gives the complete theorem and the direct composite-observable moment bound. No spin-field limit is assumed.

There is also a quantitative consequence of the inherited, separately inspected two-point estimates: translations by any fixed multiple of \(\log |x|\) have vanishing relative effect on \(G(x)\), uniformly in direction. This controls a growing microscopic window, while a dilation moves sites by order \(|x|\).

The attempt to turn current IIC mixing into an estimate at a fixed ratio of scales stops at an explicit backbone entrance bound. Replacing its boundary count by a susceptibility denominator would require a lower bound after deleting explored backbone edges. The available correlation monotonicity has the opposite direction. This is a concrete missing geometric estimate, distinct from restating convergence as a Cauchy criterion.

## 2. Native current input and its quantifiers

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
g(B)=\Big\langle\prod_{z\in B}\sigma_z\Big\rangle_{\beta_c}^{\mathrm f}
\]

for finite even \(B\), with \(g(\varnothing)=1\). Let \(\mathbf P^{0x}\) denote the free infinite-volume random-current law with sources \(\{0,x\}\), at \(\beta_c\).

The primary probabilistic input is Panis, *The incipient infinite cluster of the FK-Ising model in dimensions \(d\ge3\) and the susceptibility of the high-dimensional Ising model*, arXiv:2406.15243v1, Theorem 3.1, obtained from Theorem 2.4 and proved in Section 3.1. It states convergence of the current law on every fixed local event, independently of how the distant endpoints go to infinity. Its single-current specialization is

\[
\mathbf P^{0x}\restriction_{F}\ \Longrightarrow\
\mathbf P^{0\infty}\restriction_F
\qquad (|x|\longrightarrow\infty)
\tag{2.1}
\]

for each fixed finite edge set \(F\). Theorem 2.4 is qualitative in dimension three. The discussion directly following equations (2.8)–(2.10) explicitly says that the quantitative higher-dimensional statement is lost. The radius of the local event is fixed before the large endpoint radius is chosen. In particular, (2.1) supplies neither uniformity for \(F=F_x\) growing proportionally to \(|x|\), nor a rate of convergence.

Source links:

* [Panis v1, Theorem 3.1 and Section 3.1](https://arxiv.org/html/2406.15243v1#S3.SS1).
* [Panis v1, Theorem 2.4 and its scope discussion](https://arxiv.org/html/2406.15243v1#S2.SS1).
* [Panis v1, Section 5, complete mixing proof](https://arxiv.org/html/2406.15243v1#S5).

The finite-graph current identity used next is proved directly, so no unbounded observable is silently inserted into a theorem stated for cylinder events.

## 3. Uniform current factorial bounds

Fix a finite edge set \(F\), and let \(k=(k_e)_{e\in F}\) be a vector of nonnegative integers. Put

\[
|k|=\sum_{e\in F}k_e,\qquad
B(k)=\{v:\sum_{e\ni v}k_e\text{ is odd}\},\qquad
(n)_j=n(n-1)\cdots(n-j+1).
\]

The exact identity is

\[
\mathbf E^{0x}\prod_{e\in F}(n_e)_{k_e}
=\beta_c^{|k|}\frac{g(\{0,x\}\triangle B(k))}{G(x)}.
\tag{3.1}
\]

To prove it in a finite graph, write the current weight as \(w(n)=\prod_e\beta_c^{n_e}/n_e!\). Multiplication by \(\prod_e(n_e)_{k_e}\) and the change of variables \(m=n-k\) gives \(\beta_c^{|k|}w(m)\). The source set changes by \(B(k)\), and every current with that new source set occurs once. Division by the original source partition function proves (3.1). The same bounds below are uniform in finite free boxes, so the infinite-volume identity follows by convergence and uniform integrability.

Both GKS inequalities give

\[
g(B)\le\frac{g(S\triangle B)}{g(S)}\le g(B)^{-1}
\tag{3.2}
\]

for even \(B,S\) with \(g(S)>0\). The lower inequality is GKS2 applied to \(\sigma_S\) and \(\sigma_B\). For the upper inequality, apply GKS2 to \(\sigma_{S\triangle B}\) and \(\sigma_B\), whose product is \(\sigma_S\).

Every even correlation in this connected ferromagnet at \(\beta_c>0\) is strictly positive. Indeed, pair the vertices of \(B\), apply GKS successively to the pair monomials, and compare each pair correlation with the correlation on a finite positive-coupling path joining its endpoints. Thus \(g(B)\ge (\tanh\beta_c)^{L_B}>0\) for a finite path-length sum \(L_B\).

For the preliminary finite-volume passage, use the positive path lower bounds just given in boxes containing those fixed paths; equivalently, for large enough boxes the finitely many even correlations are at least half their infinite-volume minimum. Thus all exponential bounds needed for that passage are uniform in the boxes. After passage, as \(B(k)\) ranges over subsets of the finite vertex set incident to \(F\), there is one number

\[
c_F=\min_{B\subset V(F),\ |B|\text{ even}}g(B)>0
\]

such that

\[
\mathbf E^{0x}\prod_{e\in F}(n_e)_{k_e}
\le c_F^{-1}\beta_c^{|k|}
\tag{3.3}
\]

for every multiindex and every sufficiently distant \(x\). In fact it holds whenever the source partition function is defined and positive.

For \(\theta_e\ge0\), expand \(e^{\theta_e n_e}=(1+(e^{\theta_e}-1))^{n_e}\) in falling factorials and use Tonelli. The result is

\[
\sup_x\mathbf E^{0x}
\exp\Big(\sum_{e\in F}\theta_e n_e\Big)
\le c_F^{-1}
\exp\Big(\beta_c\sum_{e\in F}(e^{\theta_e}-1)\Big).
\tag{3.4}
\]

This establishes uniform integrability of every fixed polynomial and every fixed exponential of the edge counts. It justifies passing such observables through (2.1). The constant depends on \(F\); no uniform growing-support estimate is claimed.

## 4. An exact-model local odd-source amplitude theorem

**Proposition.** For each fixed finite odd set \(A\subset\mathbb Z^3\), there is \(L_A\in(0,\infty)\) such that

\[
\frac{\langle\sigma_A\sigma_x\rangle_{\beta_c}^{\mathrm f}}{G(x)}
\longrightarrow L_A
\qquad (|x|\longrightarrow\infty),
\tag{4.1}
\]

independently of the direction and of the sequence of distant endpoints. More precisely,

\[
g(A\triangle\{0\})\le L_A\le g(A\triangle\{0\})^{-1}.
\tag{4.2}
\]

**Proof.** The set \(B=A\triangle\{0\}\) has even cardinality. Connect its vertices in pairs by finitely many lattice paths. Their sum gives a finite nonnegative integer edge vector \(k\) with \(B(k)=B\). For \(x\) outside this fixed support, (3.1) gives

\[
\frac{\langle\sigma_A\sigma_x\rangle}{G(x)}
=\beta_c^{-|k|}\mathbf E^{0x}\prod_e(n_e)_{k_e}.
\]

Local IIC convergence and (3.4) give the limit. Inequality (3.2) gives the positive lower and finite upper bounds. Different choices of the connecting paths produce the same limit because they represent exactly the same finite-distance correlation ratio. \(\square\)

Every fixed local odd function \(F\) is a finite linear combination of odd spin monomials. Consequently

\[
\frac{\langle F\sigma_x\rangle}{G(x)}\longrightarrow L(F)
\tag{4.3}
\]

for a linear functional \(L\). Positivity in (4.2) applies to monomials; it does not make \(L\) an ordinary probability-state expectation on all local functions. The insertion \(\sigma_0\sigma_x\) is signed at the spin level.

### Single spins and translations

For a fixed lattice vector \(v\), (4.1) gives a finite positive limit

\[
r_v=\lim_{|x|\to\infty}\frac{G(x-v)}{G(x)}.
\]

The full endpoint quantifier is essential. It implies

\[
r_{v+w}=r_vr_w,
\]

by inserting \(G(x-w)\) between numerator and denominator. Inversion symmetry \(G(-x)=G(x)\) gives \(r_{-v}=r_v\), while the cocycle gives \(r_{-v}r_v=1\). Positivity therefore forces

\[
\boxed{\lim_{|x|\to\infty}\frac{G(x-v)}{G(x)}=1}
\tag{4.4}
\]

for every fixed \(v\), without using the suspect printed relative coefficient in ADC equation (5.45). It follows that \(L(\sigma_v)=1\) and \(L(F(\cdot-v))=L(F)\) for any fixed local odd function.

### Two fixed local odd groups factor through the same amplitude

For local functions, use \(\tau_x H(\sigma)=H((\sigma_{x+z})_z)\). There is a stronger consequence of the same native current mixing:

\[
\boxed{
\frac{\langle F\,\tau_xH\rangle}{G(x)}
\longrightarrow L(F)L(H)
\qquad (|x|\to\infty)
}
\tag{4.5}
\]

for every pair of fixed local odd observables \(F,H\). Thus the far-field correlation of fixed microscopic odd operators has one leading spin amplitude channel. This statement does not concern supports growing with \(|x|\).

It suffices to prove (4.5) for monomials on odd sets \(A,B\). Choose finite edge vectors \(k_A,k_B\) whose boundaries are \(A\triangle\{0\}\) and \(B\triangle\{0\}\). For large \(x\), their supports and their translate by \(x\) are disjoint. Define their factorial polynomials \(P_A(n)=\prod_e(n_e)_{(k_A)_e}\) and \(P_{B,x}(n)=\prod_e(n_{x+e})_{(k_B)_e}\). The source toggle identity gives

\[
\frac{\langle\sigma_A\sigma_{x+B}\rangle}{G(x)}
=\beta_c^{-|k_A|-|k_B|}\mathbf E^{0x}[P_AP_{B,x}].
\tag{4.6}
\]

Theorem 2.4 equation (2.8) is uniform over an event in the fixed inner edge window and any event outside its sufficiently large separating box. Hence it applies to the translated fixed window around the distant endpoint. Truncating \(P_A,P_{B,x}\), writing bounded functions as linear combinations or integrals of event indicators, and using that mixing estimate shows that their covariance tends to zero. The truncations can be removed uniformly in \(x\): for any factorial multiindex on the union of the two windows, its parity boundary splits into an even set in each window, and GKS gives

\[
g(B_1\cup(x+B_2))\ge g(B_1)g(B_2)\ge c_{F_A}c_{F_B}>0.
\]

The argument of (3.4) therefore supplies a joint exponential-moment bound independent of \(x\). It controls the product tails as well as each marginal tail. Local IIC convergence gives \(\beta_c^{-|k_A|}\mathbf E^{0x}P_A\to L_A\). Translating the second window by \(-x\) identifies its current law with \(\mathbf P^{0,-x}\), so \(\beta_c^{-|k_B|}\mathbf E^{0x}P_{B,x}\to L_B\). Equation (4.6) proves (4.5); finite linearity handles arbitrary local odd functions.

## 5. The source-edge Poisson law, with an exact error

Let \(e=\{0,v\}\) be an edge incident to the marked source, with \(|v|_1=1\), and put

\[
r_x(v)=\frac{G(x-v)}{G(x)}.
\]

Even and odd factorial moments of \(n_e\) in (3.1) are respectively \(\beta_c^k\) and \(\beta_c^k r_x(v)\). The exponential bound makes their entire generating series legitimate. Hence

\[
\mathbf E^{0x}z^{n_e}
=\cosh\big(\beta_c(z-1)\big)
+r_x(v)\sinh\big(\beta_c(z-1)\big)
\tag{5.1}
\]

for all complex \(z\). Equation (4.4) proves

\[
\boxed{n_{\{0,v\}}\ \Longrightarrow\ \operatorname{Poisson}(\beta_c)
\quad\text{under }\mathbf P^{0x},\quad |x|\to\infty.}
\tag{5.2}
\]

This is a one-edge marginal statement. Joint incident-edge independence is not asserted; their total parity remains odd at the marked source.

The total variation error is exactly

\[
d_{\mathrm{TV}}\!\left(\operatorname{Law}_{\mathbf P^{0x}}n_e,
\operatorname{Poisson}(\beta_c)\right)
=\sinh\beta_c\cosh\beta_c\,|r_x(v)-1|.
\tag{5.3}
\]

Indeed, in the coefficient expansion of \(\sinh(\beta_c(z-1))\), the even coefficients are \(-\sinh\beta_c\,\beta_c^{2j}/(2j)!\), and the odd coefficients are \(\cosh\beta_c\,\beta_c^{2j+1}/(2j+1)!\). Summing their absolute values and dividing by two gives (5.3).

The positive backward-edge deficiency along the axis is

\[
h_n=1-\frac{\mathbf E^{0,ne_1}n_{\{0,-e_1\}}}{\beta_c}
=1-\frac{q(n+1)}{q(n)}\ge0.
\tag{5.4}
\]

Axial transfer positivity makes \(h_n\) nonincreasing, and the IIC conclusion makes \(h_n\to0\). The exponent would occur in the next asymptotic coefficient, \(h_n\sim p/n\), while a factor \((\log n)^\gamma\) changes it by \(-\gamma/(n\log n)\). Thus even identification of the leading Poisson law, or of \(nh_n\to p\), does not fix the pure-power amplitude. No sign inequality retained here controls that correction.

## 6. Finite bond perturbations have true far-field amplitude ratios

Fix finite \(F\), and replace \(\beta_c\) on each \(e\in F\) by a fixed \(J_e>0\). Let \(G_J(0,x)\) be the corresponding free infinite-state correlation, obtained by the same finite-volume exhaustion; equivalently this is the finite positive Gibbs reweighting of the original critical state. Put

\[
R_J(n)=\prod_{e\in F}(J_e/\beta_c)^{n_e}.
\]

Comparison of source and sourceless partition functions gives the exact identity

\[
\frac{G_J(0,x)}{G(x)}
=\frac{\mathbf E^{0x}R_J}{\mathbf E^{\varnothing}R_J}.
\tag{6.1}
\]

Equation (3.4) handles all factors above one, while factors at most one are bounded. Therefore IIC convergence gives

\[
\boxed{
\frac{G_J(0,x)}{G(x)}
\longrightarrow
\frac{\mathbf E^{0\infty}R_J}{\mathbf E^{\varnothing}R_J}
\in(0,\infty).
}
\tag{6.2}
\]

Strict positivity of each \(J_e\) makes \(R_J\) strictly positive on every finite current configuration, so both limiting expectations are positive. If zero couplings are allowed, a finite cut isolating the source gives zero amplitude; that case must not be folded into the positive conclusion.

For one edge \(e=\{0,v\}\), set \(s=J_e-\beta_c\) and \(g_e=G(v)\). A direct spin expansion or (5.1) gives the explicit formula

\[
\frac{G_J(0,x)}{G(x)}
=\frac{\cosh s+r_x(v)\sinh s}{\cosh s+g_e\sinh s}
\longrightarrow
\frac{e^s}{\cosh s+g_e\sinh s}.
\tag{6.3}
\]

The finite-distance error in (6.3) is exactly \((r_x(v)-1)\sinh s/(\cosh s+g_e\sinh s)\). This proves an amplitude ratio for a microscopic change in the actual model. A rescaling of a block changes a growing number of bonds and coordinates, so (6.2) cannot be applied to that operation without a separate uniform estimate.

## 7. A growing translation window from the inspected critical bounds

Two retained inputs at the read-only baseline were inspected directly:

* [two-point-regularity.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md): the proof uses the positive transverse spectral measure and explicit diagonal MMS reflections to establish
  \[
  |G(x\pm e_i)-G(x)|\le\frac{16}{|x|_\infty}q(\lfloor |x|_\infty/4\rfloor).
  \tag{7.1}
  \]
  Its source is ADC arXiv:1912.07973v4, Propositions 5.1 and 5.3 and the proof of Proposition 5.9. The displayed relative ratio in (5.45) appears inverted relative to that proof; (7.1) avoids it.
* [axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md): its spectral cutoff proof combines DCP arXiv:2404.05700v2, Theorem 1.3, with the critical sliding infrared bound and gives
  \[
  N^2q(N)/\log N\longrightarrow\infty.
  \tag{7.2}
  \]
  It requires no exponent or covariance limit. The all-scale critical applicability of DCP follows from \(L(\beta_c)=\infty\), stated after its Definition 1.1.

By the usual infrared bound, (7.1) is at most \(C/|x|_\infty^2\). Define

\[
B(R)=\inf_{n\ge R}\frac{n^2q(n)}{\log n}
\]

for large integer \(R\). Equation (7.2) says \(B(R)\to\infty\).

Let \(|x|_\infty=R\) and \(|h|_1\le R/2\). A nearest-neighbor path from \(x\) to \(x+h\) stays at distance at least \(R/2\). Telescoping (7.1), applying infrared at each step, and using MMS \(G(x)\ge q(3R)\), yield

\[
\left|\frac{G(x+h)}{G(x)}-1\right|
\le\frac{C|h|_1}{R^2q(3R)}
\le\frac{C'|h|_1}{B(3R)\log R}.
\tag{7.3}
\]

Consequently, for every fixed \(C_0<\infty\),

\[
\boxed{
\sup_{|x|_\infty\ge R}\ \sup_{|h|_1\le C_0\log|x|_\infty}
\left|\frac{G(x+h)}{G(x)}-1\right|
\longrightarrow0.
}
\tag{7.4}
\]

In particular, (5.3) and (6.3) have uniform \(o(1/\log|x|)\) errors for a single source-incident edge. Along the axis, complete monotonicity also gives the stronger elementary bound \(|q(n+1)/q(n)-1|=O(\log n/n)\); (7.4) is useful because it is uniform in arbitrary lattice direction and controls a growing displacement.

The logarithmic window in (7.4) is far smaller than a fixed proportion of \(R\). It does not imply that \(G(2x)/G(x)\) has a limit.

## 8. The current mixing budget, and where capacity would enter

Define the critical FK annular crossing probability

\[
A(r,R)=\phi_{\beta_c}[\partial\Lambda_r\leftrightarrow\partial\Lambda_R].
\]

Consider the intermediate currents used in Panis Section 5: a bounded number \(s\) of source pairs \((x_i,u_i)\), \((u_i,y_i)\), with \(x_i\in\Lambda_n\), \(u_i\in\operatorname{Ann}(m,M)\), and \(y_i\notin\Lambda_N\). The endpoints \(u_i\) are chosen from the admissible regular-annulus sets \(\mathbb A_{y_i}(2^{k_i})\) in that proof. Assume \(n\le r\le m/(4d)\), \(m\le M\), and \(N\ge 2dM\).

Let \(\mathcal G\) be its switching-decoupling good event (Definition 5.5). At \(\beta_c\), the proof gives the explicit bound

\[
\boxed{
\mathbf P^{\mathbf{xu},\mathbf{uy}}[\mathcal G^c]
\le C_s\left[
\frac{r^2}{m}+A(n,r)+\frac{A(M,N)}{q(6M)}
\right].
}
\tag{8.1}
\]

Constants and harmless integer roundings can be enlarged. The quantity on the right may of course exceed one.

Here is the derivation and the scope of each term.

1. A current from \(u_i\) to \(y_i\) can cross the inner annulus either through its backbone or through the remaining sourceless loops. The backbone chain rule and Griffiths' upper comparison give the entrance sum
   \[
   \mathbf P^{u_i y_i}[\Gamma\text{ hits }\Lambda_r]
   \le \sum_{v\in\partial\Lambda_r}
   \frac{G(u_i-v)G(y_i-v)}{G(y_i-u_i)}.
   \tag{8.2}
   \]
   Since \(u_i\) is admissible, the second-to-denominator ratio is bounded. The first factor is \(O(1/m)\) by infrared and \(|\partial\Lambda_r|=O(r^2)\). This gives \(Cr^2/m\), exactly the origin of Panis (5.15)–(5.17).
2. After conditioning on the explored backbone, the remaining current is sourceless on a graph with some edges deleted. Sprinkling by independent Bernoulli edges gives an FK configuration, and FK monotonicity bounds the loop crossing by \(A(n,r)\). This is the comparison in Panis (5.18)–(5.20).
3. For a current from \(x_i\) to \(u_i\), the outer crossing is dominated by the corresponding FK crossing conditioned on \(x_i\leftrightarrow u_i\). The probability is at most \(A(M,N)/G(u_i-x_i)\). MMS and \(|u_i-x_i|_1\le6M\) give the last term of (8.1). This uses the actual critical correlation in the denominator, in place of the source proof's coarser comparison at \(\beta_c/2\). The sprinkling relation gives domination for the un-sprinkled current crossing event; equality need not be asserted.
4. The sourceless-current crossings are bounded by the same FK probabilities, and a union bound over the finitely many currents finishes (8.1).

The polynomial lower bound already gives \(q(6M)^{-1}\le CM^2\). The inspected logarithmic lower bound improves this to

\[
q(6M)^{-1}=o(M^2/\log M).
\tag{8.3}
\]

The concentration step in Panis Lemma 5.4 additionally costs \(C_s/\sqrt K\), where \(K\) is the number of chosen separated regular scales between \(m\) and \(M\). Combining it with the switching identity produces the factorization approximation in its (5.30), with \(\varepsilon/2\) replaced by the bound in (8.1). To obtain arbitrary-endpoint mixing one must also handle the endpoint-dependent intermediate weights as in (5.32)–(5.36); this does not remove the inner entrance cost.

### Why the existing proof does not reach fixed-ratio dilation

For \(n\) large, an attempted chain of radii all proportional to \(n\) has \(r\ge n\), \(m\le Cn\), and hence \(r^2/m\ge n/C\). The estimate cannot even supply a uniform contraction below one. Choosing \(m\gg n^2\) resolves that term, but moves to a diverging ratio of scales. This is a defect of the available entrance estimate, not a proof that fixed-ratio current mixing or a weaker contraction is false.

A capacity argument might replace (8.2) by a bound involving the cost of the first or last entrance, rather than every boundary vertex. For example, a useful sufficient geometric theorem would bound the entrance sum after its true first-entrance weights by \(C(r/m)^\alpha\), with \(\alpha>0\), uniformly for suitable marked source currents. That statement is not established here.

Dividing the occupation sum by \(\chi_r\) is not justified by the existing chain rule. In a backbone decomposition,

\[
\rho(\gamma\circ\gamma')
=\rho(\gamma)\rho_{\overline\gamma^{,c}}(\gamma'),
\]

so conditioning on an initial path removes its explored edges from the future graph. The standard Griffiths comparison is \(G_{\overline\gamma^{,c}}\le G\). To obtain a susceptibility denominator by conditional residence time would require a lower bound on correlations or occupation after these deletions, uniformly in the explored path. No such lower comparison follows. The future path can immediately turn away after a first boundary contact, so even deterministic residence time in the inner ball is unavailable without a second enclosing shell.

Using FK first entrance recovers a domain Markov description, but the marked cluster's occupation numerator becomes a three-point FK connectivity conditioned on \(u\leftrightarrow y\). It is not the current product \(G(u-v)G(v-y)/G(u-y)\). FKG/GKS do not identify those quantities. That substitution therefore opens another estimate rather than closing the existing one.

## 9. Relation to the original normalization target

The original problem requires one \(c>0\), one exponent \(\Delta_\sigma\in(1/2,1)\), and convergence along all meshes with the fixed normalization \(c a^{3-\Delta_\sigma}\). The inspected normalization-flow and scale-drift notes already separate exponent existence, regular variation, and convergence of the slowly varying amplitude. Those distinctions remain intact.

The present positive results establish microscopic far-field amplitudes and a controlled growing translation window. They do not assert a non-Gaussian field limit, pure-power normalization, or a fixed-ratio renormalization map contraction. A successful continuation must connect the exact-model current information to a scale-uniform entrance/exit or normalized block response estimate. In particular, a local IIC limit cannot be applied with a macroscopic observation region merely because it holds for every fixed finite region.

The factorial identities, GKS uniform integrability, translation-character argument, and single-edge Poisson law received an independent algebraic review from the source-audit agent. That agent then read Panis v1 Theorem 3.1, the free-current definition after (2.7), Theorem 2.4 equation (2.9), and the Section 3.1 proof, and confirmed the exact \(s=t=1\), \(d\ge3\), full distant-endpoint quantifiers used here. The theorem remains a named primary-source dependency, not an independent proof reproduced here. Proposition 3.2's nonlocal connectivity assertions have a stronger dimension restriction and are not used. The all-direction gradient and logarithmic lower-growth proofs were read directly at the recorded baseline; their old review labels were not used as substitutes for that inspection.

## 10. Every fixed local odd field has the same normalized scaling family

The two-window result has a consequence directly for random fields, without assuming that any scaling limit is unique or that the normalization is a pure power.

Fix the nonnegative compact smooth normalization test \(\psi\) with \(\psi\ge1\) on \([0,1]^3\). For every positive real \(N\), set

\[
V_\psi(N)=\Big\langle\Big(\sum_x\sigma_x\psi(x/N)\Big)^2\Big\rangle,
\quad b_N=V_\psi(N)^{-1/2},\quad
X_N(f)=b_N\sum_x\sigma_x f(x/N).
\tag{10.1}
\]

For a fixed real local odd function \(F\), define

\[
R_x=\tau_xF-L(F)\sigma_x,\qquad
\mathcal R_N(f)=b_N\sum_xR_x f(x/N).
\tag{10.2}
\]

**Theorem.** Along the full family of positive real \(N\to\infty\),

\[
\boxed{\mathcal R_N(f)\longrightarrow0\text{ in }L^p
\quad\text{for every }f\in\mathcal S(\mathbb R^3),\ 1\le p<\infty.}
\tag{10.3}
\]

All mixed residual moments vanish. In addition, \(\mathcal R_N\) converges in law to the zero distribution in the strong dual \(\mathcal S'(\mathbb R^3)\). Thus every fixed local odd field differs from its spin projection by a field that vanishes under the spin variance normalization, along all meshes. The result does not suppose a limiting law for \(X_N\).

### Covariance cancellation gives the full-family \(L^2\) limit

Spin-flip symmetry makes \(R_x\) centered. Equation (4.5), applied to \(F,F\), \(F,\sigma_0\), and \(\sigma_0,F\), gives

\[
C_R(z):=\langle R_0R_z\rangle=o(G(z))
\quad (|z|\to\infty)
\tag{10.4}
\]

uniformly in direction. Consequently

\[
\varepsilon_K:=\sup_{|z|_\infty>K}|C_R(z)|/G(z)\longrightarrow0.
\]

Expand the variance in (10.2) and split displacements at the fixed integer \(K\). The near part has absolute value at most

\[
b_N^2\sum_{|z|_\infty\le K}|C_R(z)|
\sum_x|f(x/N)f((x+z)/N)|
\le C_{K,f}b_N^2N^3.
\tag{10.5}
\]

The last step is discrete Cauchy–Schwarz and a Schwartz lattice-sum bound. Positivity and the plateau of \(\psi\) imply

\[
V_\psi(N)\ge cN^3\chi_{\lfloor N/4\rfloor}
\tag{10.6}
\]

for large real \(N\): use pairs inside the lattice cube contained in \(N[0,1]^3\), of each displacement \(|z|_\infty\le N/4\); each has at least \(cN^3\) such pairs. At criticality \(\chi_M\to\infty\). Hence (10.5) tends to zero.

The far part is at most

\[
\varepsilon_K Q_N^+(f),\qquad
Q_N^+(f)=b_N^2\sum_{x,y}|f(x/N)||f(y/N)|G(x-y).
\tag{10.7}
\]

The one-test block comparison in [compactness-route.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/compactness-route.md), equation (5), gives for every fixed \(s>3\)

\[
\sup_{N\ge2}Q_N^+(f)\le C_s p_s(f)^2,
\qquad p_s(f)=\sup_u(1+|u|)^s|f(u)|.
\tag{10.8}
\]

This is an absolutely convergent lattice sum, so it does not require \(|f|\) to be smooth. First take \(N\to\infty\) with \(K\) fixed and then \(K\to\infty\). Equations (10.5)–(10.8) prove the full-family \(L^2\) convergence.

### A direct local-odd moment bound

The following additional proof, supplied by the full-sequence reviewer, avoids assuming a Wick bound for composite observables.

Expand a fixed local odd function as

\[
H=\sum_{A\text{ odd}}c_A\sigma_A,\qquad
D_H=\sum_{A\text{ odd}}\frac{|c_A|}{g(A\triangle\{0\})}<\infty.
\]

For \(2m\) translated odd monomials on sets \(x_i+A_i\), put \(B_i=x_i+(A_i\triangle\{0\})\). Their total parity set equals \(\{x_1\}\triangle\cdots\triangle\{x_{2m}\}\triangle B_1\triangle\cdots\triangle B_{2m}\). Repeatedly applying (3.2), and using translation invariance for each \(g(B_i)\), yields

\[
0\le\Big\langle\prod_{i=1}^{2m}\sigma_{x_i+A_i}\Big\rangle
\le\Big[\prod_{i=1}^{2m}g(A_i\triangle\{0\})^{-1}\Big]
\Big\langle\prod_{i=1}^{2m}\sigma_{x_i}\Big\rangle.
\tag{10.9}
\]

All products are reduced by symmetric difference, so repeated sites and overlapping local supports cause no exception. Expanding the local functions and applying the ordinary Ising pairing inequality only to the anchor spins gives, for every finitely supported real sequence \(w\),

\[
\Big\langle\Big|\sum_xw_x\tau_xH\Big|^{2m}\Big\rangle
\le D_H^{2m}(2m-1)!!
\Big(\sum_{x,y}|w_x||w_y|G(x-y)\Big)^m.
\tag{10.10}
\]

Absolute summability extends this to the Schwartz weights. In particular, apply (10.10) to the local odd residual \(H=F-L(F)\sigma_0\), with \(w_x=b_Nf(x/N)\). Equation (10.8) provides every uniform even moment. Interpolation with the already proved \(L^2\) limit gives (10.3), and Hölder proves convergence of every mixed residual moment. The same bound also gives uniform Gaussian moment-generating-function envelopes; no uncontrolled composite-operator tail is being assumed.

### Strong-distribution convergence and normalization independence

The \(m=1\) case of (10.10) gives one common Schwartz covariance seminorm for \(\mathcal R_N\). Its characteristic functionals are therefore equicontinuous. The \(L^2\) conclusion gives pointwise convergence of those functionals to one. The strong-dual Schwartz-space Lévy theorem used in the original compactness route (Biermé–Durieu–Wang, Theorem 5.1) proves convergence in law to zero in strong \(\mathcal S'\).

If \(L(F)\ne0\), define the normalizer of \(F\) using its own \(\psi\)-variance. Since \(\operatorname{Var}X_N(\psi)=1\), (10.3) and Cauchy–Schwarz imply

\[
b_N^2\operatorname{Var}\Big(\sum_x\tau_xF\,\psi(x/N)\Big)
\longrightarrow L(F)^2.
\tag{10.11}
\]

Its positive normalizer is consequently \(b_N/|L(F)|\,(1+o(1))\). Its variance-normalized field has the same asymptotic family as \(\operatorname{sgn}(L(F))X_N\), both in the coupled \(L^p\) sense on each test and in its subsequential distribution laws. For a single odd monomial \(L_A>0\). If \(L(F)=0\), (10.3) says only that the observable disappears at the spin normalization; another normalization may expose a subleading field.

The local support of \(F\) remains fixed in this theorem. Allowing block observables \(F_N\) with support of order \(N\) is precisely the missing uniformity needed to use this result as a dilation argument. None of (10.3)–(10.11) establishes a pure-power normalizer or convergence of the spin field itself.

## Subsequent improvement of the local-spin moment constant

The [convex-moment theorem](lipschitz-local-odd-moment-comparison.md) replaces the inverse-correlation Walsh constant in (10.10) by the sum of half coordinate oscillations A_H, preserving the exact factor (2m−1)!!. It also proves |L(H)|≤A_H. For block majority this yields polynomial constants. The original bound and proof remain valid, while the newer estimate is sharper for growing observables. This improvement concerns smeared local spin functions; the factorial-current exponential bounds in Section 3 remain necessary for the IIC insertion argument.
