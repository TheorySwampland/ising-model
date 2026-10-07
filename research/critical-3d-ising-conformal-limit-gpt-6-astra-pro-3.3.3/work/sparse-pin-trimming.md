# Sparse pin trimming with a true marginal Dobrushin bound

Reviewed research note, Ising 3.3.3, 2026-10-07. [Complete non-author review](review-sparse-pin-trimming.md) accepted TR1–TR29, including the explicit open status of TR27; the root read all 444 author and 477 review lines. This note proves a finite-graph pin-removal estimate and, under the actual critical two-point upper hypothesis (P), a sparse-plane trimming theorem. It does not assume a Gaussian scaling law, the Riesz limit (R), full-plane sufficiency, or a nonlinear posterior limit. No peer or frozen unit file is modified.

The main point is target-specific: one may discard all nearby pairs of observed sites at vanishing squared posterior cost, while the retained **actual Ising marginal**, with all hidden spins integrated out, has a uniformly small conditional-influence matrix. This is not a comparison of its full record law with product measure.

## 1. Primary correlation input and exact normalization

Let \(\Gamma=(V,E)\) be a finite graph, with finite ferromagnetic couplings \(K_{xy}\ge0\), zero-field law \(\mu_0\), and
\[
G_\Gamma(x,y)=E_{\mu_0}[\sigma_x\sigma_y].
\]
All spin patterns have positive probability. An arbitrary pattern fixed on a subset is realized as a limit of fields with signs \(\pm\infty\).

The input is Ding–Song–Sun, *A new correlation inequality for Ising models with external fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), Theorem 1.1, equation (1.3). The original v3 theorem and its complete §2 induction and Lemma 2.1 were directly read; §3, equations (3.1)–(3.2), explicitly uses its single-pin specialization. We use that original proof, not the later simplified Appendix C argument mentioned in the 2026 correction.

Put the theorem's nonnegative perturbing field equal to \(+\infty\) at \(j\) and zero elsewhere, and its arbitrary background field equal to the fields/pins already present, with a finite value at \(j\). FKG gives the lower inequality. Spin-flip symmetry of the original zero-field law gives the right side:
\[
0\le
\frac{E[\sigma_x\mid \sigma_j=+1,\mathcal P]
      -E[\sigma_x\mid \sigma_j=-1,\mathcal P]}2
\le G_\Gamma(x,j).
\tag{TR1}
\]
Here \(\mathcal P\) is **any** fixed pattern on sites other than \(j\), and may mix signs. The same formula holds for additional finite fields. If \(x\) itself is pinned, the left side is zero. If \(x=j\), it is one and \(G_\Gamma(j,j)=1\).

For a real linear source \(X=\sum_x w_x\sigma_x\), define
\[
F_j^{\rm abs}=\sum_x |w_x|G_\Gamma(x,j).
\]
Then the half-jump \(d_j(\mathcal P)\) of \(E[X\mid\mathcal P,\sigma_j]\) obeys
\[
|d_j(\mathcal P)|\le F_j^{\rm abs}.
\tag{TR2}
\]
For \(w_x\ge0\), write \(F_j=F_j^{\rm abs}=E[X\sigma_j]\), and \(0\le d_j\le F_j\). Positivity of \(w\) is needed only for this identification.

The binary conditional regression is exact:
\[
E[X\mid\mathcal P,\sigma_j]-E[X\mid\mathcal P]
=d_j(\mathcal P)(\sigma_j-m_j(\mathcal P)),
\]
\[
E\!\left[
\left|E[X\mid\mathcal P,\sigma_j]-E[X\mid\mathcal P]\right|^2
\mid\mathcal P\right]
=v_j(\mathcal P)d_j(\mathcal P)^2
\le (F_j^{\rm abs})^2,
\tag{TR3}
\]
where \(m_j=E[\sigma_j\mid\mathcal P]\) and \(v_j=1-m_j^2\le1\). This uses the normalized pin influence, not the weaker unnormalized covariance bound divided by a possibly small variance.

## 2. A finite pin-removal theorem

For deterministic finite \(T\subset S\subset V\), let
\[
M_S=E[X\mid\sigma_S],\qquad M_T=E[X\mid\sigma_T].
\]
Reveal \(S\setminus T\) in any deterministic order after \(\sigma_T\). Orthogonality of the successive martingale increments and TR3 give
\[
E|M_S-M_T|^2
=E M_S^2-E M_T^2
\le \sum_{j\in S\setminus T}(F_j^{\rm abs})^2.
\tag{TR4}
\]
All conditional patterns generated during this filtration are covered by TR1. The first equality does not require \(EX=0\).

Now let \(S\) be any spin-independent random set and let \(T=T(S)\subset S\) be any measurable function of the **entire** original set. No independence of the retained indicators is assumed. Since masks are independent of spins,
\[
E[X\mid S,\sigma_T]=E[X\mid T,\sigma_T]=M_T.
\]
Thus the original mask flags do not secretly restore discarded spin information. Averaging TR4 gives
\[
\boxed{\quad
E_{S,\mu_0}|M_S-M_{T(S)}|^2
\le \sum_j(F_j^{\rm abs})^2\,P\{j\in S\setminus T(S)\}.
\quad}
\tag{TR5}
\]
The right side uses only deletion probabilities; the deletion rule may have arbitrarily dependent geometric decisions.

For independent indicators \(\xi_j\) with probabilities \(\pi_j\), fix a symmetric neighbor relation \(j\sim_r k\), excluding \(j=k\), and retain only isolated observed sites:
\[
S^\circ=\{j:\xi_j=1,\ \xi_k=0\text{ for every }k\sim_r j\}.
\]
By a union bound and independence of the **original** mask,
\[
P\{j\in S\setminus S^\circ\}
\le\pi_j\sum_{k\sim_r j}\pi_k,
\]
\[
E|M_S-M_{S^\circ}|^2
\le \sum_j(F_j^{\rm abs})^2\pi_j\sum_{k\sim_r j}\pi_k.
\tag{TR6}
\]
There is no conditioning on a selected row or on a spin value in this estimate.

## 3. Conditional influences of the actual observed marginal

For deterministic \(T\subset V\), let \(\nu_T\) be the marginal of \(\mu_0\) on \(\{\pm1\}^T\). Hidden spins are integrated out; \(\nu_T\) is generally not a pair-interaction Ising measure.

For \(i\ne j\) in \(T\), define its Dobrushin coefficient by total variation of the one-spin conditional distributions:
\[
c^T_{ij}
=\sup_{\eta\in\{\pm1\}^{T\setminus\{i,j\}}}
\left\|
\nu_T(\sigma_i\in\cdot\mid\eta,\sigma_j=+1)
-\nu_T(\sigma_i\in\cdot\mid\eta,\sigma_j=-1)
\right\|_{\rm TV}.
\]
For a spin taking values \(\pm1\), this TV distance is half the magnetization jump. Consequently TR1 gives the exact entrywise majorization
\[
0\le c^T_{ij}\le G_\Gamma(i,j),\qquad c^T_{ii}=0.
\tag{TR7}
\]
No ferromagnetic effective pair Hamiltonian for \(\nu_T\) is being assumed. The arbitrary signs in its conditioning are precisely why the original DSS theorem is needed.

For later use, the target posterior \(m_T(\eta)=E[X\mid\sigma_T=\eta]\) has half-oscillation
\[
\delta_i m_T:=
\frac12\sup_{\eta_{T\setminus i}}
|m_T(\eta_{T\setminus i},+1)-m_T(\eta_{T\setminus i},-1)|
\le F_i^{\rm abs}.
\tag{TR8}
\]
For the rate-one-per-site heat-bath generator
\[
L_T f=\sum_{i\in T}\big(E_{\nu_T}[f\mid\sigma_{T\setminus i}]-f\big),
\]
the exact reversible Dirichlet form and its target bound are
\[
\mathcal E_T(m_T,m_T)
=-E_{\nu_T}[m_TL_Tm_T]
=\sum_{i\in T}E_{\nu_T}\operatorname{Var}_{\nu_T}
       (m_T\mid\sigma_{T\setminus i})
\le \sum_{i\in T}(F_i^{\rm abs})^2.
\tag{TR9}
\]
This statement is finite and does not require a Dobrushin condition.

## 4. Actual critical plane, explicit hypotheses and constants

Let \(\mu_N\) be the zero-field nearest-neighbor Ising law at \(\beta_c\) in a finite free outer box containing all sites under consideration. Let \(G_\infty\) be its free infinite-volume limit. We assume only the following actual critical two-point bound, written with the \(\ell^\infty\) norm after changing its constant:
\[
0\le G_N(x,y)\le G_\infty(x-y)
\le C_G(1+\|x-y\|_\infty)^{-p},
\qquad 1<p<2.
\tag{TR10-P}
\]
This is a hypothesis of the theorem, not a proved three-dimensional critical power law. Neither the Riesz limit nor a field limit is used.

Fix \(c>0\), a nonnegative \(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\) whose support has normal distance at least \(d>0\) from the plane, and nonnegative \(\rho\in C_c^\infty(\mathbb R^2)\). Choose \(R\ge1\) with \(\operatorname{supp}\rho\subset[-R,R]^2\). For real \(0<a\le1/2\), set
\[
X_a=ca^{3-p/2}\sum_{x\in\mathbb Z^3} f(ax)\sigma_x,\quad
F_{a,N,z}=E_N[X_a\sigma_{(0,z)}],
\]
\[
\Lambda_a=\{z\in\mathbb Z^2:\rho(az)>0\},\qquad
\pi_{a,z}=1-e^{-\alpha c^2a^{2-p}\rho(az)}.
\tag{TR11}
\]
The mask \(\xi_z\) is independent across \(\Lambda_a\) and independent of the spins. Its strength \(\alpha>0\) will be fixed before \(a\downarrow0\). Put
\[
C_\pi=c^2\|\rho\|_\infty,\quad
K_E=(2R+1)^2,\quad D=2R+2.
\]
Then
\[
|\Lambda_a|\le K_Ea^{-2},\qquad
\pi_{a,z}\le\alpha C_\pi a^{2-p},\qquad
\operatorname{diam}_\infty\Lambda_a\le D/a.
\tag{TR12}
\]
The constants are deliberately nonoptimal and independent of \(a,N,\alpha\).

Separation of the bulk source from the plane gives a constant \(C_F\), depending only on \(c,f,d,C_G,p\), such that
\[
0\le F_{a,N,z}\le F_{a,\infty,z}\le C_F a^{p/2}
\quad(z\in\Lambda_a).
\tag{TR13}
\]
Indeed, every nonzero source term has \(\|x-(0,z)\|_\infty\ge d/a\); its correlation is at most \(C_Gd^{-p}a^p\), and \(a^3\sum_x f(ax)\) is uniformly bounded for \(0<a\le1/2\). This argument is uniform in the outer box.

Choose once and for all
\[
0<\gamma<(2-p)/2,\qquad r_a=\lceil a^{-\gamma}\rceil.
\tag{TR14}
\]
Retain
\[
B_a^\circ=\{z\in B_a:\text{no }w\in B_a\setminus\{z\}
                \text{ has }\|w-z\|_\infty\le r_a\}.
\]
In particular every distinct pair in \(B_a^\circ\) has distance strictly greater than \(r_a\). The retained set is defined entirely from the original mask.

TR6 and the elementary bound
\(\#\{w:0<\|w-z\|_\infty\le r\}=4r(r+1)\le8r^2\)
give, using the looser constant \(16r^2\) without optimizing,
\[
\boxed{
E_B E_N|M_{a,N,B_a}-M_{a,N,B_a^\circ}|^2
\le16K_E C_F^2 C_\pi^2\alpha^2
       a^{2-p}r_a^2
\le C_{\rm trim}\alpha^2a^{2-p-2\gamma}.
}
\tag{TR15}
\]
Here \(M_{a,N,T}=E_N[X_a\mid\sigma_T]\), and \(r_a\le2a^{-\gamma}\). Thus the cost tends to zero, uniformly in the outer box.

## 5. One mask event controls every retained row and every outer box

For every potential row \(z\in\Lambda_a\), define
\[
V_{a,z}=\sum_{\substack{w\in\Lambda_a\\\|w-z\|_\infty>r_a}}
       \xi_w\,G_\infty((0,z-w)).
\tag{TR16}
\]
This is a sum of independent Bernoulli variables with deterministic weights. We do **not** condition on \(z\) being selected or retained. For every realization of the full mask and every \(N\),
\[
\max_{z\in B_a^\circ}
 \sum_{\substack{w\in B_a^\circ\\w\ne z}}G_N((0,z),(0,w))
\le \max_{z\in\Lambda_a} V_{a,z}.
\tag{TR17}
\]
The symmetric majorant also bounds columns. This pathwise domination is the device that handles the dependence introduced by trimming.

The \(\ell^\infty\) shell of radius \(k\ge1\) in \(\mathbb Z^2\) has \(8k\) sites. Take
\[
A_0=\frac{8C_\pi C_GD^{2-p}}{2-p},\qquad
A_1=C_G,\qquad
A_2=\frac{8C_\pi C_G^2}{2p-2}.
\]
Summing shells, for all potential rows,
\[
E_B V_{a,z}\le A_0\alpha,\qquad
\max_{\|w-z\|_\infty>r_a}G_\infty((0,z-w))
\le A_1r_a^{-p},
\]
\[
\operatorname{Var}_B V_{a,z}
\le A_2\alpha a^{2-p}r_a^{2-2p}.
\tag{TR18}
\]
For the first bound use
\(\sum_{k=1}^L k^{1-p}\le L^{2-p}/(2-p)\);
for the variance use
\(\sum_{k>r} k^{1-2p}\le r^{2-2p}/(2p-2)\).
The diagonal is excluded throughout.

For completeness, if \(Y=\sum_j w_j(\xi_j-\pi_j)\), \(0\le w_j\le b\), and \(v=\sum_j\pi_j(1-\pi_j)w_j^2\), then the exponential series and
\(E|\xi_j-\pi_j|^k\le E|\xi_j-\pi_j|^2\) give
\[
\log E e^{tY}\le \frac{t^2v}{2(1-tb/3)}
\quad(0<t<3/b).
\]
Here \(1/k!\le1/(2\,3^{k-2})\) for \(k\ge2\). Chernoff optimization at \(t=\varepsilon/(v+b\varepsilon/3)\) yields the Bernstein bound. Applied to every potential row and unioned over \(\Lambda_a\), it gives
\[
\boxed{
P_B\!\left\{\max_z V_{a,z}>A_0\alpha+\varepsilon\right\}
\le K_Ea^{-2}
\exp\!\left[
-\frac{\varepsilon^2}
 {2A_2\alpha a^{2-p}r_a^{2-2p}
  +(2/3)A_1r_a^{-p}\varepsilon}
\right].
}
\tag{TR19}
\]
There is no selected-row independence assumption.

For any fixed upper strength \(\bar\alpha<\infty\) and fixed \(\varepsilon>0\),
\[
a^{2-p}r_a^{2-2p}
=r_a^{-p}(a r_a)^{2-p},
\qquad a r_a\longrightarrow0.
\]
Thus for all sufficiently small \(a\), uniformly \(0<\alpha\le\bar\alpha\), the variance term in the denominator is at most the displayed linear term. For example TR19 then implies
\[
P_B\{\max_z V_{a,z}>A_0\alpha+\varepsilon\}
\le K_Ea^{-2}
  \exp\{-3\varepsilon r_a^p/(4A_1)\}.
\tag{TR20}
\]

If \(\rho\equiv0\), there is no observation and all assertions are trivial. Otherwise set
\[
\alpha_0=(4A_0)^{-1},\qquad \varepsilon_0=1/4.
\]
For every fixed \(0<\alpha\le\alpha_0\), define
\(\mathcal G_a=\{\max_z V_{a,z}\le A_0\alpha+1/4\}\).
Then on this single mask event, simultaneously in every outer box,
\[
\boxed{
\max_i\sum_j c^{B_a^\circ,N}_{ij}\le\tfrac12,\qquad
\max_j\sum_i c^{B_a^\circ,N}_{ij}\le\tfrac12.
}
\tag{TR21}
\]
Moreover
\[
P_B(\mathcal G_a^c)
\le K_Ea^{-2}e^{-3r_a^p/(16C_G)}
\]
for all sufficiently small \(a\), uniformly in \(0<\alpha\le\alpha_0\).
The empty retained set satisfies TR21 by convention.

## 6. Target energy, limiting order, and the retained conclusion

From TR9 and TR13,
\[
\mathcal E_{B_a^\circ,N}(M_{a,N,B_a^\circ},M_{a,N,B_a^\circ})
\le C_F^2a^p|B_a^\circ|
\le C_F^2a^p|B_a|.
\]
Averaging the original mask gives
\[
\boxed{
E_B\mathcal E_{B_a^\circ,N}(M_{a,N,B_a^\circ},M_{a,N,B_a^\circ})
\le C_F^2K_EC_\pi\alpha.
}
\tag{TR22}
\]
No Dobrushin theorem is needed for this bound. For each fixed \(\alpha>0\), the elementary Bernoulli counting bound also gives
\[
P_B\{a^p|B_a|>2K_EC_\pi\alpha\}
\le \exp\{-(2\log2-1)K_EC_\pi\alpha a^{-p}\}.
\tag{TR23}
\]
To see this, use \(Ee^{t|B|}\le\exp((e^t-1)K_EC_\pi\alpha a^{-p})\) and \(t=\log2\). Thus TR22 has an \(O(\alpha)\) pathwise counterpart outside another vanishing mask event.

At each fixed \(a\), the source and observation supports are finite. As free outer boxes exhaust \(\mathbb Z^3\), all their joint spin probabilities converge. Every limiting fixed finite pattern still has positive probability by finite energy at finite \(\beta_c\). Consequently each finite conditional mean, conditional marginal influence, and posterior norm above converges. There are only finitely many masks at fixed \(a\). Passing \(N\to\infty\) in TR15, TR21, and TR22 is therefore legitimate. Their constants are already uniform in \(N\). Afterwards take arbitrary real \(a\downarrow0\), at fixed \(\alpha\).

The resulting statement is stronger than a merely averaged row estimate: one can replace the full sparse posterior by a posterior of a genuine weak-influence observed marginal at vanishing target cost. It does not establish that this marginal is close in total variation to independent spins, or that all its microscopic information is generated by finitely many macroscopic tests.

### 6.1. The fixed smooth records and their moments are unchanged

This additional interface was proposed by the root investigator. Write
\(b_a=a^{p/2}/c\), \(D_a=B_a\setminus B_a^\circ\), and
\[
Z_{B,a}=b_a^2|B_a|,\qquad Z_{D,a}=b_a^2|D_a|.
\]
The deletion count calculation already used in TR15 gives
\[
E_B Z_{D,a}\le C\alpha^2a^{2-p-2\gamma}\longrightarrow0,
\qquad 0\le Z_{D,a}\le Z_{B,a}.
\tag{TR24}
\]
The published sparse-row estimate SR8, under exactly (P) and \(1<p<2\), gives every fixed moment of
\(g_{B,N}=\|G_{N,B_a}\|_{\rm op}\), uniformly in the outer box and small mesh, at each fixed \(\alpha\). Bernoulli counting gives the same assertion for \(Z_{B,a}\). One may use the infinite-state row majorant in SR, so the constants here are uniform in \(N\).

For any fixed bounded plane test \(h\), the deleted part of the unrescaled-strength record is
\[
R_{a,N}(h)=b_a\sum_{z\in D_a}h(az)\sigma_{(0,z)}.
\]
For each deterministic mask its exact spin variance is bounded by
\(\|h\|_\infty^2g_{B,N}Z_{D,a}\). Therefore Cauchy–Schwarz with the factors
\(\sqrt{Z_{D,a}}\) and \(g_{B,N}\sqrt{Z_{D,a}}\) proves
\[
E_BE_N|R_{a,N}(h)|^2
\le \|h\|_\infty^2
 (E_B Z_{D,a})^{1/2}
 (E_B[g_{B,N}^2Z_{D,a}])^{1/2}
\le C_{\alpha,h}(E_B Z_{D,a})^{1/2}
\longrightarrow0.
\tag{TR25}
\]
The last factor is uniformly bounded since \(Z_{D,a}\le Z_{B,a}\) and the cited fixed moments are bounded. Nothing here treats the deleted indicators as independent.

The zero-field Ising absolute Wick bound, applied after fixing the mask, gives for every fixed integer \(m\ge1\)
\[
E_NE_B|R_{a,N}(h)|^{2m}
\le (2m-1)!!\,\|h\|_\infty^{2m}
 E_B(g_{B,N}Z_{D,a})^m
\le C_{\alpha,h,m}.
\tag{TR26}
\]
Here \(E_NE_B\) denotes the same joint expectation as \(E_BE_N\). Interpolation of TR25 with TR26 for a larger fixed \(m\) proves convergence to zero in every finite \(L^q\), uniformly in the outer box. This notation does not indicate a change of the volume/mesh order.

Thus the full record \(b_a\sum_{B_a}h(az)\sigma_{(0,z)}\) and its trimmed version have the same limits, whenever such limits exist, jointly for any finite fixed list of tests, including all fixed mixed moments. Division by the fixed strength \(\alpha\) gives the identical conclusion for the original SL record \(Z_a(h)\). Products of any fixed degree follow by telescoping their difference and using Hölder with the available higher moments. Joint bulk observables with uniformly bounded fixed moments may be included in the same argument.

This proves a transfer for **fixed smooth trial observables**. It does not bound the loss of the complete degree-\(\le3\) optimum by the full posterior loss in TR15. Deleted features might improve a low-degree approximation of information already measurable from retained spins. The nesting of full information sigma-fields alone does not compare those two polynomial subspaces.

## 7. Why the heat-bath energy is not yet a polynomial-degree theorem

Let \(\mathcal P_{\le d}(T)\) denote all multilinear spin polynomials of degree at most \(d\) on the retained sites. The target-specific bound that would be useful next is, for example,
\[
\inf_{P\in\mathcal P_{\le d}(B_a^\circ)}
 E_N|M_{a,N,B_a^\circ}-P|^2
\ \le\ \frac{C}{d+1}
 \sum_{i\in B_a^\circ}F_{a,N,i}^2.
\tag{TR27-question}
\]
No such assertion is proved here. A Poincaré inequality controls the gap above constants. A high spectral cutoff for \(-L_T\) controls heat-bath eigenvalues. Neither statement identifies the low spectral subspace with raw polynomial degree.

This failure of invariant subspaces already occurs in a genuine finite nearest-neighbor Ising graph. Embed four disjoint coordinate arms of length \(L\) from one central vertex in \(\mathbb Z^3\), using the four directions \(\pm e_1,\pm e_2\), and retain just their endpoints. The graph is the induced cross-shaped finite subset, with free boundary and a fixed coupling \(K_0>0\) on every edge; \(K_0=\beta_c\) is allowed. Summing each chain gives an effective center-to-endpoint coupling \(k>0\) with
\[
t=\tanh k=(\tanh K_0)^L.
\]
All pairs of endpoints are at lattice distance at least \(L\), and their zero-field pair correlations are \(t^2\). TR7 bounds the marginal Dobrushin row sums by \(3t^2\), as small as desired when \(L\) increases.

Nevertheless, for the four-endpoint marginal,
\[
E[\sigma_1\mid\sigma_2,\sigma_3,\sigma_4]
=t\tanh\big(k(\sigma_2+\sigma_3+\sigma_4)\big)
=A(\sigma_2+\sigma_3+\sigma_4)+B\sigma_2\sigma_3\sigma_4,
\]
\[
A=\frac{t^2(1+t^2)}{1+3t^2},\qquad
B=-\frac{2t^4}{1+3t^2}\ne0.
\tag{TR28}
\]
Indeed the values with sum \(3\) and sum \(1\) determine \(3A+B=t\tanh(3k)\) and \(A-B=t^2\). The heat-bath generator on this observed marginal therefore satisfies
\[
L_T\sigma_1
=-\sigma_1+A(\sigma_2+\sigma_3+\sigma_4)
+B\sigma_2\sigma_3\sigma_4.
\tag{TR29}
\]
Degree one is not preserved, even with large geometric separation, very small Dobrushin constant, zero field, and a nearest-neighbor ferromagnetic origin. This is an exact objection to equating heat-bath spectral degree with polynomial degree. It does **not** disprove TR27-question, does not describe a full cubic critical box, and does not imply failure of the original scaling-limit conjecture.

## 8. Relation to independent reveal stages and the current non-Gaussian gap

At a fixed mesh, independent reveal stages with probabilities
\(1-e^{-\alpha_\ell c^2a^{2-p}\rho(az)}\)
have union probability
\(1-e^{-(\sum_\ell\alpha_\ell)c^2a^{2-p}\rho(az)}\).
The stage flags are independent of the spin configuration conditional on their union; duplicated observations of a spin give its same value. Therefore the posterior from all stages equals the posterior from the union record. A fixed total strength does not give more information by subdivision.

TR15 and TR21 are proved at every fixed small total strength. They do not allow one to keep adding small-strength stages and reuse the zero-background small-row condition without checking the accumulated set. In particular, as total strength grows, \(A_0\alpha\) in TR19 grows as well. No exchange of \(\alpha\to\infty\) with \(a\downarrow0\) has been proved.

Under a hypothetical same-law Gaussian bulk/trace limit, complete linear prediction from the limiting trace-plus-noise field has its known value \(Q_\alpha\). Every fixed cubic continuum predictor then gives no improvement over complete linear prediction, because the Gaussian conditional mean is linear. The analogous statement for the complete lattice cubic optimum additionally requires its own proved transfer theorem; this note does not supply it. The present theorem does not identify the full microscopic sparse posterior with either one. It gives a new actual finite posterior reduction and its energy budget; an approximation theorem such as TR27-question, together with control of all required fixed-degree lattice-to-limit problems, would still be needed to pass from it to a full posterior identification. Even that identification at fixed strength alone would not prove full-plane sufficiency or the original non-Gaussian conclusion.

## 9. Source and self-audit record

- Primary DSS source: arXiv:2107.09243v3, submitted 2021-07-20 and revised 2022-03-28; direct original Theorem 1.1 and §2 proof, plus its §3 single-pin specialization. Browser source references for this scratch session: turn122view0/turn122view1, turn123view0, turn124view0. Mathematical dependency is the original theorem, not these transient IDs.
- Own already published sparse-plane note, SL1–SL8, supplies the earlier untrimmed dose bound and defines (P)/(R). Its actual byte identity read in this branch is SHA256 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19, Git blob 7fc53abfeee95250f5fd8c4670724ccffe7121cc.
- Own complete-linear note SM1–SM8 fixes the normalization and distinguishes the complete maskwise linear optimizer from the full nonlinear posterior. Read identity: SHA256 3136ae73105e64c16e8a10f17ad9010a63d6b462e975310b58cb3bdf4dc279b1, blob 55e1aebcdd1b824d8db30dbae972cb45411ad440.
- The only additional input for §6.1 is own SR8 in sparse-row-norm.md at published commit b26971f2a0304ebd52324a9b2f9514b03d0babca, blob c9e9e7eb50a441dd914eb8ece2d5d3829bce50ae. Its full original proof and the publication's status-only difference were previously directly checked in this branch. Its all-fixed-moment conclusion is used only at fixed strength. The root investigator supplied the \(Z_{D,a}\)-weighted Cauchy–Schwarz step; the remaining fixed-moment passage is written out above.
- Unit 3.3.4 at fixed commit 7836e7516166b4fda2a4a293a7bea261830cfa1e: sparse-observation-equivalence.md, blob ce911f807040958e116d17113ce1d529c4325006, and noisy-record-singularity.md, blob 9e192fd313a1b1140d2716f9977feda09c9b0648, with both corresponding reviews. All four were directly read in full. They concern complete linear/fixed-degree transfers and full-record Gaussian-versus-white singularity, respectively; neither supplies a full nonlinear posterior limit. They are contextual comparisons, not proof inputs to TR1–TR23.
- Unit 2 at fixed commit 240b360649f468716071ad53cf954038372e038c: plane-erasure-prediction.md, blob c3d27434ab2d4ad7bb91d3eaa2633e26bb521464. Its finite baseline supplement already treats multiple independent reveal stages and obtains positive increments at small cumulative strength. The union observation in §8 does not claim that earlier result anew. Newer Unit 2 growing-strength manuscripts have not been imported into this theorem.
- Self-audit checks: arbitrary signed pins occur only under primary DSS; deletion is spin-independent; original-mask Bernoulli independence is used only before trimming; potential rows remove all selected-row dependence; the same \(G_\infty\)-based event works for every finite outer box; the bulk separation is used explicitly in TR13; \(\gamma<(2-p)/2\) gives positive deletion exponent; \(p>1\) is used for the far-row square sum; \(p<2\) is used for bounded expected rows; all mesh statements specify \(0<a\le1/2\), then \(a\downarrow0\); the high-degree step is expressly unproved.

End of scratch note. No full-boundary sufficiency, non-Gaussian lower bound, full-grid limit, or conformal invariance is inferred.



## Publication and scope record

The mathematical text above is the unchanged frozen author object, SHA256 17bcb925de009fdec8d42203f2e5a1196990dc201784110a198efd6dc82cbe5b, Git blob 21baddce4f0f620eb4f27846fa2a6cbf25c699dc. Only the opening review status changed and this note was appended. The complete independent review required no repair. The record-moment input is the published [SR theorem](sparse-row-norm.md); the primary pin influence is the original Ding–Song–Sun theorem and proof identified in §1.

The related [finite degree caution TP](trim-polynomial-caution.md) separately shows that vanishing full-posterior deletion loss need not control a complete fixed-degree projection loss for a general target. Its fifth-degree leaf target is not the separated linear magnetization target of TR. Neither caution disproves a suitably established quantitative polynomial approximation bound. The covariance-based all-scale pruning route was still being independently reviewed when this natural TR/TP batch was prepared and is not used in this proof.
