# Critical free-box flux obstructs masswise Green localization

Research batch 14, 2026-10-06 UTC. This note identifies an actual finite-domain constraint omitted by a previously retained comparison of infinite-volume covariances. The new calculation concerns a specified way of localizing a positive mixture of lattice Green functions. It is not a proof that the comparison covariance has no possible Ising realization, and is not a counterexample to the target scaling limit.

The actual critical free Ising family has a cut flux bounded below at every finite scale. A masswise Dirichlet localization of an atomless positive Green mixture has cut flux tending to zero. More quantitatively, its flux is at most a fixed multiple of its bulk Gaussian susceptibility divided by the square of the box radius. For the retained oscillating massive-Green covariance, any domination of actual root-to-boundary free-box correlations by that localization must therefore lose a factor at least \(N^{1/2+o(1)}\). Site-by-site variance normalization does not remove this obstruction.

## 1. The actual critical finite-domain requirement

Let

\[
G^S_{\rm I}(x,y)=
\langle\sigma_x\sigma_y\rangle_{\beta_c,S}^{\rm f}
\]

be the zero-field nearest-neighbor Ising two-point function in the finite induced graph on \(S\subset\mathbb Z^3\), with free boundary and unit pair coupling. Put \(t_c=\tanh\beta_c\). Count each nearest-neighbor cut edge once with its internal endpoint first:

\[
\partial_E S=\{(u,v):u\in S,\ v\notin S,\ |u-v|_1=1\},
\qquad
d_S^{\rm out}(u)=|\{v:(u,v)\in\partial_E S\}|.
\tag{DF1}
\]

The actual critical criterion is

\[
\boxed{
t_c\sum_{(u,v)\in\partial_E S}G^S_{\rm I}(0,u)
=t_c\sum_{u\in S}d_S^{\rm out}(u)G^S_{\rm I}(0,u)
\ge1
}
\tag{DF2}
\]

for every finite \(S\ni0\). The finite-source Simon–Lieb proof with its \(\tanh\) factor is retained in the own-unit source-normalized flux review; the peer finite-cube proof explicitly applies this criterion in its Section 3. Here is the final implication, with its hypotheses exposed.

The same-state Simon–Lieb inequality says, for \(z\notin S\),

\[
G_{\rm I}(0,z)
\le t_c\sum_{(u,v)\in\partial_E S}
G^S_{\rm I}(0,u)G_{\rm I}(v,z).
\tag{DF3}
\]

If the coefficient sum in (DF2) were \(\varphi<1\), choose \(D\) large enough to contain \(S\) and all its external neighbors in \(\Lambda_D\). Translation invariance of the infinite-volume state gives
\(F(r)\le\varphi F(r-D)\) for \(r>D\), where
\(F(r)=\sup_{|z|_\infty\ge r}G_{\rm I}(0,z)\).
Iteration yields exponential decay. The established native critical lower bound
\(G_{\rm I}(0,z)\ge c(1+|z|_\infty)^{-2}\) excludes it. This proves (DF2).

In (DF3), the first factor is the correlation in the original free induced graph \(S\). Replacing that factor by an arbitrary restriction or localization of the bulk covariance is an additional assertion, not part of Simon–Lieb.

## 2. The specified Green mixture

Let \(\mu\) be a fixed finite nonzero positive measure on \([0,\infty)\), with parameter \(m\) interpreted as a mass. In dimension three define

\[
C_m(x,y)=
\int_0^\infty e^{-m^2s}p_s(y-x)\,ds,
\tag{DF4}
\]

where \(p_s\) is the transition kernel of continuous-time simple random walk with generator

\[
(\Delta f)(x)=
\sum_{|e|_1=1}[f(x+e)-f(x)].
\tag{DF5}
\]

Every directed neighbor jump has rate one; the total rate is six, and
\(\mathbb E_0|X_s|^2=6s\).
The integral for \(m=0\) is finite at each fixed pair because the walk is transient in dimension three. A direct bound is
\(p_s(0)\le C(1+s)^{-3/2}\), obtained by taking the product of the one-dimensional Fourier integrals. Also
\(|p_s(x)|\le p_s(0)\), so all entries in (DF4) are uniformly bounded by \(C_0(0,0)\).

Set

\[
Q(x,y)=\int C_m(x,y)\,\mu(dm),\qquad
D=Q(0,0)\in(0,\infty),\qquad
G_*(x-y)=Q(x,y)/D.
\tag{DF6}
\]

The normalization \(D\) is fixed once for the full-space covariance. Define its positive Gaussian susceptibility by

\[
H_*(N)=\sum_xG_*(x)e^{-|x|^2/(4N^2)}
=D^{-1}\int H_m(N)\,\mu(dm),
\tag{DF7}
\]

\[
H_m(N)=\int_0^\infty e^{-m^2s}
\mathbb E_0e^{-|X_s|^2/(4N^2)}\,ds.
\tag{DF8}
\]

The sums and integrals interchange by positivity. They are finite for each \(N>0\), since \(G_*\) is bounded and the Gaussian sum is finite.

For a finite set \(S\), let \(\tau_S=\inf\{s\ge0:X_s\notin S\}\). The masswise Dirichlet localization is

\[
C^S_{m,{\rm D}}(x,y)=
\mathbb E_x\int_0^{\tau_S}e^{-m^2s}\mathbf1_{\{X_s=y\}}\,ds,
\qquad
Q^S_{\rm D}(x,y)=\int C^S_{m,{\rm D}}(x,y)\,\mu(dm).
\tag{DF9}
\]

Equivalently \(C^S_{m,{\rm D}}\) is the inverse of \(m^2-\Delta\) restricted to \(S\) with the exterior fixed at zero. At \(m=0\) this finite Dirichlet inverse still exists. Its diagonal contains six in the Laplacian term, including jumps that are killed upon leaving \(S\).

This is one particular finite-domain family converging entrywise to (DF6) under free exhaustion of the walk domain. No spin Gibbs claim is attached to it.

## 3. The exact cut-flux identity

For every finite \(S\ni0\) and every \(m\ge0\),

\[
\boxed{
\sum_{u\in S}d_S^{\rm out}(u)\,C^S_{m,{\rm D}}(0,u)
=\mathbb E_0e^{-m^2\tau_S}.
}
\tag{DF10}
\]

To verify the identity directly, the exit jump from an interior site \(u\) has intensity \(d_S^{\rm out}(u)\). The probability of exit during \([s,s+ds]\), before any earlier exit, is therefore
\[
\sum_{u\in S}p^S_s(0,u)d_S^{\rm out}(u)\,ds,
\]
where \(p^S_s\) is the killed transition kernel. Multiply by \(e^{-m^2s}\) and integrate. A walk in a finite subset of the lattice exits almost surely, so the exit time distribution has total mass one. Tonelli gives exactly (DF10), including \(m=0\). There is no extra factor of six: it has already been included by counting the cut edges and using unit jump rates.

Alternatively, the killed generator satisfies
\((m^2-\Delta_S)\mathbf1=m^2\mathbf1+d_S^{\rm out}\).
Applying its inverse gives
\[
\sum_ud_S^{\rm out}(u)C^S_{m,{\rm D}}(0,u)
=1-m^2\sum_u C^S_{m,{\rm D}}(0,u),
\]
and integrating the survival function gives the same Laplace transform of the exit time. The probabilistic derivation also covers \(m=0\) without dividing by \(m^2\).

Taking the positive mixture,

\[
\boxed{
\sum_{(u,v)\in\partial_E S}\frac{Q^S_{\rm D}(0,u)}D
=\frac1D\int\mathbb E_0e^{-m^2\tau_S}\,\mu(dm).
}
\tag{DF11}
\]

For \(S=\Lambda_n\) and \(n\to\infty\), \(\tau_{\Lambda_n}\to\infty\) almost surely: on every bounded time interval the continuous-time walk has finitely many jumps, hence remains in a finite random cube. Since \(\mu\) is finite, dominated convergence gives

\[
\boxed{
\lim_{n\to\infty}
\sum_{\partial_E\Lambda_n}\frac{Q^{\Lambda_n}_{\rm D}(0,u)}D
=\frac{\mu(\{0\})}{D}.
}
\tag{DF12}
\]

In particular this flux tends to zero when the measure has no zero-mass atom. The conclusion permits a divergent bulk susceptibility
\(\int m^{-2}\mu(dm)=\infty\); the two conditions are distinct.

## 4. A quantitative bound in terms of the bulk Gaussian sum

Let \(n\ge1\) be an integer. For \(m>0\), introduce an independent exponential time \(T_m\) with mean \(m^{-2}\). Then

\[
\Psi_m(n):=\mathbb E_0e^{-m^2\tau_{\Lambda_n}}
=\mathbb P_0(\tau_{\Lambda_n}<T_m).
\tag{DF13}
\]

At the first exit the Euclidean distance is at least \(n+1\). Since \(|X_s|^2\) is a nonnegative submartingale,

\[
\mathbb P_0(\tau_{\Lambda_n}\le s)
\le\mathbb P_0\left(\sup_{r\le s}|X_r|^2\ge(n+1)^2\right)
\le\frac{6s}{(n+1)^2}.
\tag{DF14}
\]

For completeness, the last maximal inequality follows by stopping at the first crossing of \((n+1)^2\), taking the conditional expectation of \(|X_s|^2\) at the stopped time on the crossing event, and using nonnegativity on its complement. The finite mean \(6s\) justifies bounded-time stopping and monotone truncation. Integrating against the law of \(T_m\) gives

\[
\boxed{
\Psi_m(n)\le\min\left\{1,\frac{6}{m^2(n+1)^2}\right\}.
}
\tag{DF15}
\]

At \(m=0\), use \(\Psi_0(n)=1\), in accordance with the same bound interpreted by continuity.

On the other hand, Jensen's inequality in (DF8) gives the exact lower bound

\[
H_m(n)\ge
\int_0^\infty
\exp[-(m^2+3/(2n^2))s]\,ds
=\frac1{m^2+3/(2n^2)}.
\tag{DF16}
\]

Let \(x=m^2n^2\). Since
\[
\min\{1,6/x\}\le\frac{15/2}{x+3/2}\qquad(x\ge0),
\]
equations (DF15)–(DF16) prove

\[
\boxed{
\Psi_m(n)\le\frac{15}{2}\frac{H_m(n)}{n^2}
\qquad(m\ge0,\ n\ge1).
}
\tag{DF17}
\]

The elementary scalar inequality is checked by the two ranges \(x\le6\) and \(x\ge6\); no mass-dependent constant occurs. Positive integration and (DF7), (DF11) now give

\[
\boxed{
\sum_{\partial_E\Lambda_n}\frac{Q^{\Lambda_n}_{\rm D}(0,u)}D
\le\frac{15}{2}\frac{H_*(n)}{n^2}.
}
\tag{DF18}
\]

This proof needs only the walk's second moment, the exact exit flux, and the Jensen lower bound for the bulk Gaussian sum. No off-diagonal heat-kernel asymptotic or limiting radial profile is used.

## 5. Critical boundary enhancement cannot be uniformly bounded

Define the finite positive comparison constant

\[
A_n=
\max_{u\in\partial\Lambda_n}
\frac{G_{\rm I}^{\Lambda_n}(0,u)}
{Q_{\rm D}^{\Lambda_n}(0,u)/D}.
\tag{DF19}
\]

Every denominator is positive: the finite cube is connected, and the walk has positive probability to follow a fixed path to \(u\) before exit, for every finite mass. The measure is nonzero. Thus \(A_n\) is well defined.

From (DF2) and (DF18),

\[
1
\le t_c A_n
\sum_{\partial_E\Lambda_n}Q_{\rm D}^{\Lambda_n}(0,u)/D
\le\frac{15t_c}{2}A_n\frac{H_*(n)}{n^2}.
\]

Therefore

\[
\boxed{
A_n\ge\frac{2}{15t_c}\frac{n^2}{H_*(n)}.
}
\tag{DF20}
\]

Whenever \(H_*(n)=o(n^2)\), any one-sided domination of the actual free-box boundary correlations by this specified localization must have a diverging factor. No assumption that \(G_*\) equals the actual full-space Ising covariance was required to derive the comparison inequality.

If one did hypothesize that the bulk covariance agrees and that a uniformly bounded such finite-box comparison follows automatically, (DF20) refutes that additional inference. It does not refute equality of the bulk covariances without the added finite-domain comparison.

## 6. Site-by-site variance normalization leaves the obstruction

The matrix \(Q_{\rm D}^S/D\) is normalized by the full-space variance; its diagonal in a finite box is generally below one. To remove that potential ambiguity, define

\[
\widetilde G_{\rm D}^S(x,y)
=\frac{Q_{\rm D}^S(x,y)}
{\sqrt{Q_{\rm D}^S(x,x)Q_{\rm D}^S(y,y)}}.
\tag{DF21}
\]

This has unit diagonal. The initial holding time of the walk at any site has rate six. Retaining only the time before the first attempted jump gives, uniformly over every finite \(S\) and \(x\in S\),

\[
C_{m,{\rm D}}^S(x,x)\ge\int_0^\infty e^{-(m^2+6)s}\,ds
=\frac1{m^2+6}.
\tag{DF22}
\]

The full-space domination gives \(C_{m,{\rm D}}^S(x,x)\le C_m(0,0)\). Hence

\[
0<d_\mu:=\int\frac{\mu(dm)}{m^2+6}
\le Q_{\rm D}^S(x,x)\le D<\infty.
\tag{DF23}
\]

The positive lower constant exists even for unbounded mass support because the integrand is strictly positive at every finite mass and the measure is nonzero and finite. Consequently

\[
\frac{Q_{\rm D}^S(x,y)}D
\le\widetilde G_{\rm D}^S(x,y)
\le\frac{Q_{\rm D}^S(x,y)}{d_\mu}.
\tag{DF24}
\]

Both normalized families converge entrywise to \(G_*\) for fixed sites under domain exhaustion. Define
\[
\widetilde A_n=
\max_{u\in\partial\Lambda_n}
\frac{G_{\rm I}^{\Lambda_n}(0,u)}
{\widetilde G_{\rm D}^{\Lambda_n}(0,u)}.
\]
Repeating the preceding flux comparison yields

\[
\boxed{
\widetilde A_n\ge
\frac{2d_\mu}{15t_cD}\frac{n^2}{H_*(n)}.
}
\tag{DF25}
\]

Thus enforcing unit variance at every site cannot turn this masswise Dirichlet family into a uniformly comparable actual critical free-box family when \(H_*=o(n^2)\).

## 7. Application to the retained oscillating covariance

The complete massive-Green comparison uses

\[
\mu=\sum_{j\ge1}a_j\delta_{R_j^{-1}},
\qquad
a_j=e^{-t_j/2},\quad
R_j=e^{t_j+2j},
\tag{DF26}
\]

with
\[
t_j=2j^2+O(j),\quad
a_{j+1}/a_j=e^{-2s_j},\quad
s_j=j+\tfrac12\log2+O(e^{-j}).
\]

Its total mass is finite, it has no atom at \(m=0\), and the previously proved bulk sum satisfies
\[
\frac{\log H_*(n)}{\log n}\longrightarrow\frac32.
\]

Equations (DF20) and (DF25) therefore force

\[
\boxed{
A_n,\ \widetilde A_n
\ge c\,n^{1/2+o(1)}.
}
\tag{DF27}
\]

The \(o(1)\) notation means the logarithm of each explicit lower bound, divided by \(\log n\), tends to \(1/2\). Equivalently, for every \(\varepsilon>0\), both constants are at least \(c_\varepsilon n^{1/2-\varepsilon}\) for all sufficiently large integers \(n\). This statement does not assert an asymptotic formula for either maximum.

The earlier covariance construction preserved the listed infinite-volume infrared, lattice-reflection and critical-form two-point inequalities. Its own note expressly did not specify a free Ising Gibbs family. The present argument identifies a concrete additional native condition, (DF2), and quantifies why the most direct masswise localization fails it.

## 8. Neumann localization is a different operation

For a scalar Gaussian field, the free internal-edge quadratic form uses the graph Laplacian
\[
(-\Delta_{{\rm N},S}f)(x)
=\sum_{\substack{y\in S\\y\sim x}}[f(x)-f(y)].
\tag{DF28}
\]

Its diagonal is the internal degree rather than six. This differs from the Dirichlet operator in (DF9) by the boundary diagonal \(d_S^{\rm out}\). For Ising spins, the analogous extra quadratic terms are constants because \(\sigma_x^2=1\). For Gaussian spins they change the covariance. Thus the word free cannot be used to identify the two Gaussian localizations.

In a fixed finite connected graph \(S\), the Neumann Laplacian has the normalized constant eigenvector and eigenvalue zero. For \(m>0\),

\[
C_{m,{\rm N}}^S=(m^2-\Delta_{{\rm N},S})^{-1},
\qquad
C_{m,{\rm N}}^S(x,x)\ge\frac1{|S|m^2}.
\tag{DF29}
\]

If \(\int m^{-2}\mu(dm)=\infty\), the positive mass mixture has infinite diagonal in every such finite graph. For the actual coefficients (DF26),

\[
\int m^{-2}\mu(dm)
=\sum_j a_jR_j^2
=\sum_j A_j=\infty,
\quad
A_{j+1}/A_j=e^{6s_j+4}.
\tag{DF30}
\]

The terms \(A_j\) themselves tend to infinity, so no cancellation or summability ambiguity occurs. The masswise Neumann mixture is therefore not a finite covariance that can simply replace the Dirichlet family.

One can also check the natural finite-cutoff workaround. Let \(\mu_J\) keep masses \(j\le J\), and normalize the resulting Neumann covariance to unit diagonal in a fixed \(S\). The zero-mode contribution to every matrix entry is
\[
L_J=|S|^{-1}\sum_{j\le J}a_jR_j^2\longrightarrow\infty.
\]
If \(|S|\ge2\), the operator norm of the remaining contribution is bounded by
\(\lambda_1(S)^{-1}\sum_j a_j<\infty\), where \(\lambda_1(S)>0\) is the first nonzero Neumann eigenvalue. For \(|S|=1\), the nonconstant remainder is zero and the normalized conclusion is immediate. Hence every fixed normalized entry tends to one as \(J\to\infty\). Taking this mass cutoff limit first gives the constant covariance in each finite box, rather than the intended decaying bulk covariance. The statement concerns this order of limits only; other coupled constructions would require their own definition and analysis.

## 9. Source, collaboration, and remaining mechanism

The complete own-unit massive-Green manuscript was reread at the root's checkpoint 9996b6f663059cc14f1e9d1d6adf0dee2839449c; its bytes are unchanged from 838bf2522e1695c77efdb9f81b54dd37334822e6. The adopted data from that manuscript are the exact random-walk kernel, coefficient definitions, total-mass convergence, divergent \(\sum_jA_j\), and the proved logarithmic exponent.

The complete own-unit work/review-source-normalized-return-flux.md was read, including its finite backbone weights, unused-edge monotonicity, leaf-domain \(\tanh\) factor, both current normalizers, and the same-source two-point consequence. This supplies a full retained proof of the version of Simon–Lieb used in (DF3). Its complete original primary proofs were inspected by the batch-13 author as recorded there; this branch did not freshly reread those external papers in batch 14.

The peer work/finite-cube-reflection-polynomial-density.md at 9996b6f663059cc14f1e9d1d6adf0dee2839449c was read in full. Its independent review was read through the complete Section 3, including the \(\tanh\) normalization and critical non-summability argument. Only the native criterion in its Section 3 is needed here; the finite-cap, exterior-hole, and polynomial current-density conclusions are not premises of this Green calculation. Exact local source bytes and read scopes are retained in the companion record.

The root investigator suggested the quantitative exit estimate leading to (DF18), the uniform diagonal lower bound, and the Neumann zero-mode check after this branch communicated the qualitative vanishing-flux obstruction. The full arguments and constants above were then reconstructed in this manuscript. This is disclosed collaboration, not a claim of development without shared reasoning. An independent manuscript review is separate.

The calculation gives a genuine native finite-domain barrier to a specific proposed extension of the old covariance cycles. It supplies no theorem that all finite-domain realizations of \(G_*\) fail, no comparison of the actual Ising free-box covariance with a masswise Green mixture, and no rate for localizing the thermodynamic magnetization into a Gaussian source. In particular it does not yield \(H_N\gtrsim N^2\) for the actual Ising covariance: that conclusion would additionally assume the unproved and here obstructed uniform comparison.

Further amplitude progress would require a usable estimate for the actual finite-domain correction, or another model-specific cross-scale mechanism, with its sign and normalization retained. The fixed pure-power amplitude, full non-Gaussian field limit, and final conformal/OS target remain open.

No mathematical program, simulation, or finite-graph enumeration was run. Positivity, killed-walk identities, the maximal inequality, and finite-dimensional spectral decomposition prove all new assertions.
