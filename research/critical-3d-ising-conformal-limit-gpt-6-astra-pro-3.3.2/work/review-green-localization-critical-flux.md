# Independent review: critical free-box flux and masswise Green localization

Research batch 14, 2026-10-06 UTC. Reviewer: the complete-source/radial investigator of the independent 3.3.2 unit. The complete author manuscript, DF1–DF30 and every source and limitation section, was read and reconstructed. The complete retained source-normalized finite-current proof and the complete peer finite-cube manuscript were also read; only the latter's critical finite-domain criterion is a premise here.

**Decision: accepted in its stated scope.** The exact killed-walk flux identity, its atomless-mixture limit, the quantitative \(15/2\) comparison, the actual critical free-box enhancement bound, and its persistence after sitewise variance normalization are correct. The fixed-box Neumann mixture and the specified cutoff-first limit are also correctly distinguished. The singleton case of the final spectral argument is explicit in the final author snapshot and is checked below.

## 1. Exact reviewed object and mathematical boundary

| Object | Exact value |
| --- | --- |
| Author scratch file | `batch14-amplitude-dirichlet-flux-obstruction.md` |
| Final bytes | 18,070 |
| Final SHA256 | 698229120b6ef7200dd29cc923ca8b6ad1c5191f0e96e0822ad14bc4896b939a |
| Final Git blob identity | 0ee68f1b3872c0d65120749bebb7ef6cfe340a3a |
| Initially reviewed bytes | 17,961 |
| Initially reviewed SHA256 | af5ceda588dc0498e4264e53ab92f0f82ea6f8280da4cbde87373fce6747eb9c |

The initial complete reconstruction found that the Neumann spectral-gap sentence should explicitly separate a singleton graph, whose nonconstant subspace is zero. The author added that elementary case and limited the positive-gap sentence to \(|S|\ge2\), at the root investigator's request. The final changed paragraph was read back. Reversing exactly those two textual replacements reproduces the initially reviewed SHA256; the companion record retains that check. All other proof text is unchanged.

The result obstructs one precisely defined finite-domain extension of a positive full-space Green mixture. It is not a theorem that every possible finite-domain realization of that covariance fails, or that the covariance cannot equal an Ising bulk covariance. The distinction between an infinite-volume covariance and the actual free Ising family is an essential part of the result.

The root investigator suggested the quantitative exit estimate, uniform diagonal comparison, and Neumann zero-mode check to the author after the initial qualitative obstruction was communicated. This disclosed collaboration does not replace the independent reconstructions below.

## 2. Native finite-domain criterion with its exact normalization

The Ising object is the fixed critical zero-field nearest-neighbor model. For a finite induced set \(S\ni0\), write \(G_{\rm I}^S\) for its free correlation and put \(t_c=\tanh\beta_c\). The directed cut is

\[
\partial_E S=\{(u,v):u\in S,\ v\notin S,\ u\sim v\},
\qquad d_S^{\rm out}(u)=\#\{v:(u,v)\in\partial_E S\}.
\]

Each unoriented nearest-neighbor edge crossing the cut occurs once, with its internal endpoint first. A corner has several contributions, one for each outward edge. The native criterion is

\[
\boxed{t_c\sum_{(u,v)\in\partial_E S}G_{\rm I}^S(0,u)\ge1.}
\tag{DR1}
\]

The fully read own source-normalized flux review proves the exact finite Simon–Lieb inequality used here. Its current weights contain every nonnegative integer edge count, \(w(n)=\prod_eJ_e^{n_e}/n_e!\). Its backbone expansion retains the complete source and vacuum partitions; its first-exit decomposition preserves the second current on the full graph. The unused-edge monotonicity follows from GKS at the partition level. The leaf-domain comparison yields the coefficient \(\tanh J_e\), including the case of a previously visited departure vertex. In the same two-source case the connection event is automatic, so the normalized conclusion is

\[
G_{\rm I}(0,z)
\le t_c\sum_{(u,v)\in\partial_E S}
G_{\rm I}^S(0,u)G_{\rm I}(v,z),\qquad z\notin S.
\tag{DR2}
\]

No probability on an altered source set or vacuum law is substituted before cancellation. In particular the first correlation is the actual free correlation on the original induced graph \(S\), not a restriction of a bulk matrix.

For completeness, choose an integer \(D_0\) containing \(S\) and every external endpoint of its cut in \(\Lambda_{D_0}\). If the coefficient sum in (DR1) were \(\varphi<1\), translation invariance and (DR2) would give

\[
F(r)\le\varphi F(r-D_0),\qquad
F(r)=\sup_{|z|_\infty\ge r}G_{\rm I}(0,z),\quad r>D_0.
\]

Since \(F\le1\), iteration gives an exponential upper bound. The retained critical lower bound \(G_{\rm I}(0,z)\ge c(1+|z|_\infty)^{-2}\) contradicts it. This proves (DR1) for arbitrary finite \(S\ni0\), not only cubes. The exact same deduction, with the \(\tanh\) coefficient, was independently checked in Section 3 of the complete peer finite-cube manuscript and its review through the end of that section.

The peer finite-cap identity, reflected cube comparisons, exterior-hole chain, and polynomial current-density theorem were read, but they are not additional premises of the present Green calculation. Their higher-level conclusions are unnecessary for (DR1).

## 3. Walk convention, positive mixture, and finite Dirichlet operator

The walk generator is

\[
(\Delta f)(x)=\sum_{|e|_1=1}[f(x+e)-f(x)].
\]

Thus each neighbor jump has rate one, the total rate is six, and \(\mathbb E_0|X_s|^2=6s\). The covariance kernel at mass \(m\ge0\) is

\[
C_m(x,y)=\int_0^\infty e^{-m^2s}p_s(y-x)\,ds.
\tag{DR3}
\]

In dimension three the bound \(p_s(0)\le C(1+s)^{-3/2}\) is integrable. It follows either by the product Fourier representation or the standard quadratic lower bound on \(2\sum_j(1-\cos p_j)\) on the torus. Fourier inversion also gives \(p_s(x)\le p_s(0)\), so all entries are bounded by the finite massless diagonal. Consequently, for every finite nonzero positive measure \(\mu\) on \([0,\infty)\),

\[
Q(x,y)=\int C_m(x,y)\mu(dm),\quad
D=Q(0,0)\in(0,\infty),\quad G_*(x-y)=Q(x,y)/D
\tag{DR4}
\]

are well defined. The mass parameter appears as \(m^2\), and no probability normalization of \(\mu\) is imposed.

For \(\tau_S=\inf\{s:X_s\notin S\}\), the specified finite kernel is

\[
C_{m,{\rm D}}^S(x,y)
=\mathbb E_x\int_0^{\tau_S}e^{-m^2s}\mathbf1_{\{X_s=y\}}\,ds.
\tag{DR5}
\]

The associated restricted generator has diagonal \(-6\) at every interior site, with an off-diagonal entry \(1\) only for a retained internal edge. Missing neighbors therefore cause killing. The finite matrix \(m^2-\Delta_S\) is invertible even at zero mass. For fixed sites, domain exhaustion increases (DR5) to (DR3); positivity and the uniform massless diagonal bound justify mixture exhaustion. This is a killed-walk family, not yet a spin Gibbs family.

## 4. Exact exit flux and the order of the mass limit

At time \(s\), before exit, a walk located at \(u\in S\) leaves at total rate \(d_S^{\rm out}(u)\). Hence its exit-time distribution has density

\[
\sum_{u\in S}p_s^S(0,u)d_S^{\rm out}(u)\,ds.
\]

The walk exits any finite subset of the lattice almost surely. Weighting the density by \(e^{-m^2s}\), then using Tonelli, gives

\[
\boxed{\sum_{u\in S}d_S^{\rm out}(u)C_{m,{\rm D}}^S(0,u)
=\mathbb E_0e^{-m^2\tau_S}.}
\tag{DR6}
\]

The factor six must not be inserted again: the directed cut already counts the unit-rate outward jumps. At \(m=0\), both sides equal one. The operator calculation checks the same convention: \((m^2-\Delta_S)\mathbf1=m^2\mathbf1+d_S^{\rm out}\), so application of the inverse gives the flux as \(1-m^2\sum_u C_{m,{\rm D}}^S(0,u)\). The exit-time formula covers zero mass without dividing by \(m^2\).

After integration against the fixed positive measure,

\[
\sum_{\partial_E S}Q_{\rm D}^S(0,u)/D
=D^{-1}\int\mathbb E_0e^{-m^2\tau_S}\mu(dm).
\tag{DR7}
\]

For \(S=\Lambda_n\), nonexplosion implies \(\tau_{\Lambda_n}\to\infty\) almost surely: on each bounded time interval there are only finitely many jumps. At every fixed positive \(m\), the integrand tends to zero; at \(m=0\), it equals one. It is bounded by one, and \(\mu\) is finite. Dominated convergence therefore gives

\[
\boxed{\lim_{n\to\infty}\sum_{\partial_E\Lambda_n}Q_{\rm D}^{\Lambda_n}(0,u)/D
=\mu(\{0\})/D.}
\tag{DR8}
\]

There is no interchange involving \(m^{-2}\). Thus a zero limit when \(\mu(\{0\})=0\) is fully compatible with infinite bulk susceptibility \(\int m^{-2}\mu(dm)=\infty\). Finiteness of total mass, rather than susceptibility, is the hypothesis needed for this dominated-convergence step.

## 5. The quantitative \(15/2\) bound

For \(m>0\), let \(T_m\) be independent exponential time with mean \(m^{-2}\). Then

\[
\Psi_m(n):=\mathbb E_0e^{-m^2\tau_{\Lambda_n}}
=\mathbb P_0(\tau_{\Lambda_n}<T_m).
\]

For fixed \(s\), exit from \(\Lambda_n\) requires a Euclidean displacement at least \(n+1\). Since \(Y_s=|X_s|^2\) is a nonnegative integrable submartingale, its maximal inequality gives

\[
\mathbb P(\tau_{\Lambda_n}\le s)
\le\frac{\mathbb E Y_s}{(n+1)^2}
=\frac{6s}{(n+1)^2}.
\]

One may check the inequality directly by stopping at the first crossing, conditioning at that bounded stopping time, and using nonnegativity on the complement. Finite mean and truncation justify the calculation; no Brownian approximation is used. Integration against \(T_m\) yields

\[
\Psi_m(n)\le\min\{1,6/[m^2(n+1)^2]\}
\le\min\{1,6/(m^2n^2)\}.
\tag{DR9}
\]

The mass-zero convention is \(\Psi_0(n)=1\).

The bulk Gaussian sum at fixed mass is

\[
H_m(n)=\int_0^\infty e^{-m^2s}
\mathbb E_0e^{-|X_s|^2/(4n^2)}\,ds.
\]

The function \(r\mapsto e^{-r/(4n^2)}\) is convex. Jensen and the exact second moment therefore give

\[
H_m(n)\ge\int_0^\infty e^{-[m^2+3/(2n^2)]s}\,ds
=\frac1{m^2+3/(2n^2)}.
\tag{DR10}
\]

Writing \(x=m^2n^2\), the sharp constant needed for this particular elementary comparison is

\[
\sup_{x\ge0}(x+3/2)\min\{1,6/x\}=15/2.
\]

On \(x\le6\), the expression is \(x+3/2\le15/2\). On \(x\ge6\), it is \(6+9/x\le15/2\). Thus (DR9)–(DR10), including \(x=0\), imply

\[
\boxed{\Psi_m(n)\le\frac{15}{2}\frac{H_m(n)}{n^2}.}
\tag{DR11}
\]

Since \(H_*(n)=D^{-1}\int H_m(n)\mu(dm)\), positive integration gives exactly

\[
\boxed{\sum_{\partial_E\Lambda_n}Q_{\rm D}^{\Lambda_n}(0,u)/D
\le\frac{15}{2}\frac{H_*(n)}{n^2}.}
\tag{DR12}
\]

Every constant is uniform in the mass, and the same estimate holds in the presence of a zero-mass atom. No off-diagonal heat-kernel asymptotic is needed.

## 6. Actual Ising boundary enhancement and unit diagonal

For every boundary site \(u\) of a cube, \(Q_{\rm D}^{\Lambda_n}(0,u)>0\): the walk has positive probability to follow a retained path to \(u\) before exit and then spend a positive time there, for every finite mass. Integration against a nonzero positive measure preserves positivity. Therefore

\[
A_n=\max_{u\in\partial\Lambda_n}
\frac{G_{\rm I}^{\Lambda_n}(0,u)}{Q_{\rm D}^{\Lambda_n}(0,u)/D}
\]

is finite and well defined. Apply the comparison at every directed cut edge. Equations (DR1) and (DR12) give

\[
1\le t_cA_n\sum_{\partial_E\Lambda_n}Q_{\rm D}^{\Lambda_n}(0,u)/D
\le\frac{15t_c}{2}A_n\frac{H_*(n)}{n^2},
\]

so

\[
\boxed{A_n\ge\frac2{15t_c}\frac{n^2}{H_*(n)}.}
\tag{DR13}
\]

This is a necessary cost of any such one-sided domination. It uses neither equality of \(G_*\) with the actual bulk covariance nor an assumed finite-volume comparison. If \(H_*=o(n^2)\), it directly rules out a uniformly bounded comparison for this particular family.

For sitewise normalization, the initial holding time at every lattice site has rate six, regardless of which neighbors remain in \(S\). Keeping only the trajectory before the first attempted jump yields

\[
C_{m,{\rm D}}^S(x,x)\ge\int_0^\infty e^{-(m^2+6)s}\,ds
=1/(m^2+6).
\]

Thus

\[
0<d_\mu:=\int\frac{\mu(dm)}{m^2+6}
\le Q_{\rm D}^S(x,x)\le D.
\tag{DR14}
\]

The lower constant is positive for every finite nonzero positive measure, even with unbounded mass support; the strictly positive integrand cannot vanish almost everywhere under a nonzero measure. It is uniform in \(S\) and \(x\), including corners and singleton domains.

Since all entries are nonnegative, the unit-diagonal kernel

\[
\widetilde G_{\rm D}^S(x,y)
=\frac{Q_{\rm D}^S(x,y)}{\sqrt{Q_{\rm D}^S(x,x)Q_{\rm D}^S(y,y)}}
\]

obeys

\[
Q_{\rm D}^S(x,y)/D\le\widetilde G_{\rm D}^S(x,y)
\le Q_{\rm D}^S(x,y)/d_\mu.
\tag{DR15}
\]

For fixed sites under exhaustion, numerator and diagonals tend to \(Q(x,y)\) and \(D\), respectively, so both normalizations converge to \(G_*\). For the maximum \(\widetilde A_n\) defined with \(\widetilde G_{\rm D}\), the upper bound in (DR15) and (DR12) give

\[
\boxed{\widetilde A_n\ge\frac{2d_\mu}{15t_cD}\frac{n^2}{H_*(n)}.}
\tag{DR16}
\]

This verifies the exact extra ratio \(d_\mu/D\); unit diagonal removes no diverging scale factor.

## 7. Retained oscillating mixture and the lower exponent of the loss

The complete earlier massive-Green proof was reread. Its coefficients are

\[
\mu=\sum_{j\ge1}a_j\delta_{R_j^{-1}},\qquad
a_j=e^{-t_j/2},\quad R_j=e^{t_j+2j},\quad
t_j=2j^2+O(j).
\]

The total mass is finite because \(a_j=e^{-j^2+O(j)}\). Every atom has strictly positive mass parameter, so \(\mu(\{0\})=0\), despite accumulation of the mass parameters at zero. The previous proof establishes \(\log H_*(n)/\log n\to3/2\) for all sufficiently large real widths, hence also at integers.

Equations (DR13) and (DR16) therefore imply a lower bound with logarithmic exponent \(1/2\) for both comparison constants. More explicitly, for every \(\varepsilon>0\),

\[
A_n,\widetilde A_n\ge c_\varepsilon n^{1/2-\varepsilon}
\]

on a full integer tail. This verifies the author's interpretation of \(c n^{1/2+o(1)}\) as the behavior of the explicit lower bound, not an asymptotic evaluation of the maxima themselves.

The finite-domain criterion adds a real constraint to the earlier listed infinite-volume covariance conditions. The conclusion remains about the chosen masswise localization. It does not disprove any hypothetical, different free-Ising family with the same bulk covariance.

## 8. Neumann localization, divergent diagonal, and cutoff-first limit

The Gaussian internal-edge quadratic form has operator

\[
(-\Delta_{{\rm N},S}f)(x)=\sum_{y\in S:y\sim x}[f(x)-f(y)].
\]

Its diagonal is the internal degree, whereas the Dirichlet operator retains six. Their difference is the boundary diagonal \(d_S^{\rm out}\). For Ising spins the analogous diagonal quadratic addition is constant because \(\sigma_x^2=1\); for Gaussian spins it changes the covariance. Accordingly the word free cannot identify these two Gaussian constructions.

On every finite connected \(S\), the normalized constant vector is a zero eigenvector. For \(m>0\), positive spectral decomposition gives

\[
(m^2-\Delta_{{\rm N},S})^{-1}(x,x)
\ge\frac1{|S|m^2}.
\tag{DR17}
\]

Thus \(\int m^{-2}\mu(dm)=\infty\) makes each mixed finite-volume diagonal infinite. In the retained discrete mixture, writing \(A_j=a_jR_j^2\), the coefficient construction gives \(A_{j+1}/A_j=e^{6s_j+4}\), so in particular \(A_j\to\infty\) and \(\sum_jA_j=\infty\). This is an actual positive divergence, not an exchange of conditionally convergent sums.

For the cutoff \(j\le J\) in a fixed connected \(S\) with at least two vertices, decompose the mixed matrix as

\[
Q_J^S=L_J\mathbf1\mathbf1^{\mathsf T}+B_J,
\qquad L_J=|S|^{-1}\sum_{j\le J}A_j\to\infty.
\tag{DR18}
\]

Here \(\mathbf1\) has unnormalized all-one entries. The projection onto constants contributes \(A_j/|S|\) to every entry. The first nonzero Neumann eigenvalue \(\lambda_1(S)>0\) bounds the remaining inverse, giving

\[
\|B_J\|_{\rm op}\le\lambda_1(S)^{-1}\sum_ja_j<\infty
\]

uniformly in \(J\), for this fixed \(S\). Hence

\[
\frac{Q_J^S(x,y)}{\sqrt{Q_J^S(x,x)Q_J^S(y,y)}}
=\frac{L_J+O_S(1)}{\sqrt{[L_J+O_S(1)][L_J+O_S(1)]}}
\longrightarrow1.
\tag{DR19}
\]

For a singleton \(S\), there is no nonzero eigenvalue. The nonconstant subspace is zero, so \(B_J=0\) exactly, and the only normalized entry equals one for every cutoff. The final author paragraph now states this case explicitly, so its phrase “every fixed finite connected graph” includes no implicit spectral-gap convention. The main cube applications have \(n\ge1\) and already satisfy \(|S|\ge2\).

The order of limits is explicit: hold \(S\) fixed and let \(J\to\infty\), obtaining the constant covariance; any subsequent box exhaustion of those already normalized limits remains constant. The bound on \(B_J\) is not uniform in growing \(S\), and neither manuscript nor this review interchanges these limits. Coupled growth of \(J\) and \(S\) is an unexamined construction, not excluded by this argument.

## 9. Source audit and original open obligations

The companion `batch14-radial-amplitude-review-input.json` records exact bytes and read scope. Complete reads for this review include the author DF manuscript, own ENTRY.md and exact problem, the complete current status, massive-green-covariance-boundary.md, review-source-normalized-return-flux.md, and the peer finite-cube-reflection-polynomial-density.md. The peer independent review was read through the complete critical-criterion Section 3, lines 1–175; its later current-density proof is not claimed as a fresh complete read here.

The parent checkpoint is `9996b6f663059cc14f1e9d1d6adf0dee2839449c`. The own source files are unchanged from `838bf2522e1695c77efdb9f81b54dd37334822e6`. The current review checks the complete retained source-normalized finite proof, including its normalizers and leaf factor; it does not claim a fresh external reread of the primary current papers or critical correlation theorem. The exact peer references are retained as equal-status sources, without modifying them or inferring a stronger theorem than the source supplies.

The result reveals a necessary diverging boundary correction when the chosen mixture has \(H_*=o(n^2)\). It gives no estimate of that correction in the actual Ising family and therefore yields no new actual \(H_N\gtrsim N^2\) bound. The fixed pure-power normalization, amplitude primitive, full-sequence non-Gaussian field limit, final OS properties, and conformal covariance remain open.

No mathematical checker, finite-graph enumeration, current truncation, stochastic simulation, or numerical experiment was run. The only computational work for this review verifies source identity and file provenance; every mathematical conclusion above follows from the displayed analytic argument.
