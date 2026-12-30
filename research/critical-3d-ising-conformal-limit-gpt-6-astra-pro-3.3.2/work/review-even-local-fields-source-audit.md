# Independent source audit: even-window decay and projection of all local observables

Reviewed file: [even and all-local projection](even-and-all-local-projection.md).

Reviewed final SHA-256: `01b906a1fd73100423b9becf510521e5ab2246149fc65d3740d373eed84fdd78`.

Reviewer: the source-audit agent, 2026-10-06. This review is separate from the convex-moment and growing-block audits. The entire initial proof was read, and the final clarification defining the unnormalized reference variance was checked. Existing research units remained read only.

## Verdict

The complete proof passes. For any two fixed local even spin functions, their connected covariance is \(O(G(x)^2)\). This conclusion follows from finite-current switching, GKS, and ordinary pairing; it needs no current-IIC convergence. At the prescribed three-dimensional critical point, it gives the global covariance envelope \(C_E(1+|x|)^{-2}\), and therefore

\[
\operatorname{Var}\mathcal E_N(f)
\le C_{E,s,\psi}\frac{N}{\chi_{\lfloor N/4\rfloor}}p_s(f)^2
=o(1/\log N)\,p_s(f)^2
\]

for each fixed centered local even observable, uniformly over the corresponding bounded test seminorm and all sufficiently large real \(N\).

Uniform moments upgrade this to convergence to zero in every finite \(L^p\) and in law in strong \(\mathcal S'\). Combining it with the separately proved odd projection extends the microscopic spin-projection theorem to every fixed local observable after centering. The normalizer comparison for a nonzero spin coefficient has the correct absolute value and sign.

There is no remaining mathematical correction. The final file now defines \(V_O(N)\) explicitly as an unnormalized reference variance, resolving the only requested presentation clarification.

## 1. Exact primary switching source

The reviewer independently opened both versions of Panis, *The incipient infinite cluster of the FK-Ising model in dimensions \(d\ge3\) and the susceptibility of the high-dimensional Ising model*: [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1) and [v2](https://arxiv.org/html/2406.15243v2). In both, the switching result is **Lemma 2.3**, equations **(2.4)–(2.5)**. Version 2 additionally states the component-even interpretation of the event as **Remark 2.4**. Its local-current mixing theorem is a separate result and is not used for the even-window estimate.

The lemma switches two source sets to their symmetric difference and the empty set, with the indicator that the total current contains a subcurrent having the switched source boundary. The reviewed note proves the needed finite combinatorial statement directly, so no nonlocal infinite-current event limit is hidden inside the citation.

## 2. Finite edge-color counting

Fix a total current \(N\), and distinguish its \(N_e\) copies of each edge. A division into two currents is a red/blue coloring of these copies. If the red current has multiplicities \(n_e\), the number of such colorings is \(\prod_e\binom{N_e}{n_e}\), and

\[
\prod_e\frac{J_e^{N_e}}{N_e!}
\prod_e\binom{N_e}{n_e}
=\prod_e\frac{J_e^{n_e}}{n_e!}
\prod_e\frac{J_e^{N_e-n_e}}{(N_e-n_e)!}.
\]

Thus the coloring count reproduces exactly the product of the current weights, including all factorials. Over the binary field, the admissible red edge sets with a given boundary form either an empty set or an affine translate of the cycle space. Such a boundary is feasible exactly when it intersects every connected component in an even number of vertices. Every feasible boundary has the same number of colorings.

For disjoint even sets \(A,B\), put \(S=A\cup B\) and condition the total current boundary to be \(S\). The red boundary \(S\) is feasible: color every edge copy red. Comparing this boundary with \(A\), then summing over total currents, gives

\[
Z_AZ_B=Z_SZ_\emptyset\,
\mathbf P^{S,\emptyset}(\mathcal F_A),
\]

which is precisely (1.1) after dividing by \(Z_\emptyset^2\). The connected positive-coupling finite graph assumption ensures that all even source partition functions appearing in the probability notation are positive. Empty sets are correctly separated as zero-covariance cases.

If \(\mathcal F_A\) fails, some component has an odd number of \(A\) vertices. Every finite graph component has an even number of vertices of its total source boundary \(S\), by the handshake parity identity. Therefore the same component has an odd number of \(B\) vertices. It contains at least one \(a\in A\) and one \(b\in B\), proving the union inclusion in (1.2).

For a fixed such pair, the switching lemma with source sets \(S\setminus\{a,b\}\) and \(\{a,b\}\) gives

\[
Z_{S\setminus\{a,b\}}Z_{\{a,b\}}
=Z_SZ_\emptyset\,
\mathbf P^{S,\emptyset}(a\leftrightarrow b).
\]

The subcurrent event for the two-point boundary is exactly connection of the two points. Equivalently, in the switched finite product law the pair-sourced current necessarily connects the two points. This proves (1.3) without an extra probability factor. Combining it with the union bound proves (1.4), including its direction and constants.

The infinite-volume passage is correctly taken only after this has become an inequality of finitely many spin correlations. For every fixed pair of sets, those correlations converge in free boxes. The connection event is not claimed to be a local event, and no convergence of its probability under a current-IIC limit is invoked. This is an essential scope distinction in dimension three.

## 3. The \(O(G^2)\) estimate needs no IIC theorem

For a fixed shift \(v\), GKS applied to the two monomials in the note gives exactly

\[
G(x+v)G(v)\le G(x).
\]

The duplicate spin in the product cancels because its square is one. Strict positivity of \(G(v)\) follows by comparison with a finite positive-coupling path. Thus a correlation at any shift from a fixed finite list is bounded by a fixed multiple of \(G(x)\). No asymptotic shift-ratio limit is necessary.

Now take two fixed odd windows \(C,D\). In every perfect matching of their combined spin list, an odd number of spins in the first window forces at least one matching edge to the second window. Its correlation is of the form \(G(x+v)\). All other matching factors are at most one, and there are only finitely many matchings. The ordinary pairing inequality therefore gives

\[
g(C\cup(x+D))\le C_{C,D}G(x)
\]

when the translated windows are disjoint. This is the statement required after removing one point from each of the even windows in the switching inequality.

For example, a completely explicit nonoptimal constant in (2.3) is obtained by taking

\[
M_{A,B}=\max_{a\in A,b\in B}G(b-a)^{-1},
\qquad
C_{A,B}=|A||B|\,(|A|+|B|-3)!!\,M_{A,B}^2.
\]

The first factor counts the selected cross pair in the switching bound, the double factorial counts matchings of the remaining spins, and each of the two cross correlations contributes at most \(M_{A,B}G(x)\). This exhibits finite fixed-window dependence and confirms the claimed order. It is not asserted to be uniform over growing windows.

An arbitrary fixed even function has a finite even Walsh expansion. Constant terms drop from covariances, and absolute values of the remaining finitely many coefficients transfer the estimate to two arbitrary fixed even functions. The ordinary three-dimensional critical infrared bound gives \(G(x)\le C/(1+|x|_\infty)\); finitely many short displacements can be absorbed into a larger constant. This proves the global kernel envelope in (2.5).

The critical infrared scope is stated in [Panis v1, equation (1.11)](https://arxiv.org/html/2406.15243v1), and is among the native two-point inputs checked in the preceding source audit. The present proof uses it at \(\beta_c\), not in a magnetized phase.

## 4. Uniform real-scale kernel summation

The proof of (3.3) is correct. Split lattice sites into the region where \(|x|_\infty\ge|z|_\infty/2\) and its complement, on which \(|x+z|_\infty\ge|z|_\infty/2\). Bound the corresponding large-argument weight in each region and sum the other weight. Exact integer reindexing gives the same lattice sum for either remaining weight. For real \(N\ge2\) and \(s>3\), that sum is at most \(C_sN^3\). Hence

\[
\sum_xw_s(x/N)w_s((x+z)/N)
\le C_sN^3(1+|z|_\infty/N)^{-s}.
\]

The shell count in three dimensions is \(O((1+r)^2)\). Multiplication by \((1+r)^{-2}\) leaves a bounded factor per shell, and
\(\sum_{r\ge0}(1+r/N)^{-s}\le C_sN\). The total weighted double sum is therefore at most \(C_sN^4\), exactly as claimed.

There is also a short independent verification of this power of \(N\). For a fixed \(x\), split the sum against \((1+|x-y|_\infty)^{-2}\) at distance \(N\). Inside, the kernel sum is \(O(N)\) and the test is bounded by \(p_s(f)\). Outside, the kernel is at most \(N^{-2}\), while the absolute test sum is \(O(N^3p_s(f))\). Thus this convolution is uniformly \(O(Np_s(f))\). Multiplying by the other test's \(O(N^3p_s(f))\) sum again gives \(O(N^4p_s(f)^2)\). This verification also makes clear that no integer-scale subsequence or smoothness of \(|f|\) is required.

Dividing by the independently proved reference lower bound

\[
V_\psi(N)\ge c_\psi N^3\chi_{\lfloor N/4\rfloor}
\]

gives (3.2). The support of \(E\) is fixed, and its constant is finite. All dependence on \(f\) is through the displayed fixed seminorm, so the uniform test quantifier is justified.

## 5. Audit of the strict logarithmic susceptibility consequence

The reviewer reread the full pinned [axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md), rather than relying on its previous review label. The needed conclusion is

\[
n^2q(n)/\log n\longrightarrow\infty.
\]

Its source inequality is Duminil-Copin–Panis, [arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2), used at the critical endpoint where the sharp length is infinite. In dimension three, the displayed denominator in that theorem is \(\chi_{4n}+n\sum_{k\le4n}(k+2)q(k)\). The theorem's statement and that denominator were checked directly again. The axial transfer representation and critical sliding infrared comparison are the already reviewed reflection-positive inputs.

The proof of the logarithmic improvement remains sound. The sliding inequality first separates the possibilities that \(\chi_n/n^2\) tends to zero or has a positive lower limit. In the latter case, a fixed-ratio annulus forces \(q(n)\ge c/n\). In the former case, the axial spectral cumulative mass satisfies \(M(s)=o(s)\). A hypothetical bounded subsequence of \(n^2q(n)/\log n\), combined with a Laplace cutoff at \((\log n)/(2n)\), bounds the weighted axial sum by \(o(n/\log n)\), contradicting the critical reflected inequality. The proof keeps a possible zero-transfer atom separate and does not assume a spectral density, exponent, or selected regular scales.

For the present consequence, only MMS is then needed:

\[
\chi_n\ge(2n+1)^3q(3n).
\]

Applying the all-integer axial conclusion at \(3n\) gives
\(\chi_n/(n\log n)\to\infty\). Since \(\lfloor N/4\rfloor\asymp N\) and their logarithms are asymptotic, this implies

\[
N/\chi_{\lfloor N/4\rfloor}=o(1/\log N)
\]

along all real \(N\to\infty\). The little-o coefficient is independent of the test and multiplied by a constant depending on the fixed observable. No claim about uniform onset over growing support sizes is justified or made.

## 6. Moment and strong-dual convergence

For a fixed even local function \(E\), centering does not change its coordinate oscillations. A signed finite spatial sum, after centering, is an arbitrary centered spin function to which the squared-source moment-generating-function bound applies. The convolution estimate for the oscillation majorant therefore gives

\[
\mathbb Ee^{t\mathcal E_N(f)}
\le\exp(t^2A_E^2Q_N^+(f)).
\]

Absolute summability passes this bound to Schwartz lattice weights. The common covariance envelope makes every fixed higher moment uniformly bounded. This is the centered version of the independently audited moment theorem; it does not falsely apply the stronger single-copy odd-function comparison to an even observable. The subsequently checked replica refinement would give exact centered even-moment constants as well, but is not needed for the stated convergence.

The variance tends to zero by (3.2). Norm monotonicity handles \(1\le p\le2\), and interpolation with any fixed higher moment handles every \(p>2\). Hölder gives all fixed mixed residual moment conclusions. Products with other uniformly moment-bounded fixed local test fields also vanish whenever at least one residual factor occurs.

The same covariance seminorm bounds the characteristic functionals at zero uniformly in \(N\). Their pointwise limit is one. The strong-dual conclusion uses the already checked Biermé–Durieu–Wang [Schwartz-space Lévy theorem](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf), Lemma 5.2 and Theorem 5.1. It is therefore a conclusion for the stated strong \(\mathcal S'\) topology, not merely a list of separate one-test convergences.

## 7. All-local projection, covariance, and normalizers

The even/odd decomposition is exact and commutes with spatial translations. The odd part has mean zero. Every even–odd cross correlation vanishes by global spin flip, including at overlapping supports. Thus the centered observable decomposes into its centered even part and its odd part without cross-covariance terms.

The centered even residual vanishes by the new theorem. The odd residual vanishes by the separately reviewed fixed-local IIC projection. Their sum consequently vanishes on every real Schwartz test in all finite \(L^p\). A common covariance seminorm, obtained by summing the two residual bounds, gives the claimed strong-dual field convergence as well.

For two fixed local functions, the odd covariance has the already proved leading coefficient \(L(O_{\rm o})L(P_{\rm o})G(x)\); the even covariance is \(O(G(x)^2)=o(G(x))\) because the critical infrared bound forces \(G(x)\to0\). Exact parity removes the cross terms. This proves (5.3).

The oscillation bound for the odd part follows directly from

\[
D_iO_{\rm o}(\xi)
=\tfrac12[D_iO(\xi)+D_iO(-\xi)],
\]

so \(a_i(O_{\rm o})\le a_i(O)\). Therefore
\(|\ell(O)|=|L(O_{\rm o})|\le A_{O_{\rm o}}\le A_O\), as claimed.

On the reference test, let \(Y_N=b_N\sum_x(\tau_xO-\langle O\rangle)\psi(x/N)\). The proved \(L^2\) residual statement says \(Y_N-\ell(O)X_N(\psi)\to0\), with \(\operatorname{Var}X_N(\psi)=1\). Hence

\[
V_O(N)/V_\psi(N)=\operatorname{Var}Y_N\longrightarrow\ell(O)^2.
\]

If \(\ell(O)\ne0\), the own positive variance normalizer is \(b_N/|\ell(O)|(1+o(1))\). Multiplying the residual relation by this bounded ratio shows that the separately normalized centered field differs from \(\operatorname{sgn}\ell(O)X_N\) by a vanishing field, with the same moment and topology conclusions. If \(\ell(O)=0\), this argument provides no own-normalizer asymptotic. The note correctly limits its assertion in that case.

## 8. Consequence and remaining scope

The new result rules out a second leading fixed-local field at the spin variance normalization: after removing its expectation, every fixed local observable has only the odd spin projection at that scale. A centered even observable vanishes quantitatively there. It may still have a nontrivial field under a different, more appropriate normalization.

These results use the existing spin variance normalizer. They do not determine its dilation ratio or pure-power amplitude. The constants in the even-window argument depend on the fixed observable, and the previously proved macroscopic block residual remains nonzero despite uniformly good moments in the linear example. Thus neither the new quantitative fixed-even rate nor the all-local projection theorem resolves full-sequence spin-field convergence or conformal invariance.
