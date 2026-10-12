# Fixed local even observables at the plane and bulk spin scales

Ising **3.3.7**, batch **033**, 2026-10-12 UTC. Mathematical contributors: **root + audit_response**. Author version **v1**; a new complete noncontributor review is **pending**. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Original model, hypotheses and complete statement

Let the law be the original zero-field, unit nearest-neighbor critical free state on the cubic lattice, with each unordered physical edge counted once:
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \quad c>0,\quad \tfrac12<\Delta<1.
 \tag{LES1}
\]
The normalization constants are fixed. The sufficient original-model hypothesis is the full-real-mesh two-point limit
\[
 \mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
 \iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(f,g\in C_c^\infty(\mathbb R^3;\mathbb R)),\qquad a\downarrow0.
 \tag{H2}
\]
This remains an assumption. The existing BS7–8/16 theorem, credited in §8, proves from H2 that
\[
 0\le G(x)\le C_E(1+|x|_2)^{-2\Delta},\qquad x\in\mathbb Z^3.
 \tag{LES2}
\]
In fact LES2 alone suffices for every conclusion below. There is no additional Gaussian branch, independently imposed envelope under H2, infrared input or use of a bubble theorem.

Fix a finite set \(K\subset\mathbb Z^3\) and a real function \(F\) of its spins satisfying \(F(-\sigma)=F(\sigma)\). Its support, coefficients and sup norm remain fixed as \(a\) varies. For the two geometries \(k=2,3\), set
\[
 \iota_2z=(0,z_1,z_2),\quad \iota_3z=z,\qquad
 F_{z,k}=F((\sigma_{x+\iota_kz})_{x\in K}),\qquad
 \overline F_{z,k}=F_{z,k}-\mu F,
 \quad z\in\mathbb Z^k.
 \tag{LES3}
\]
For k=2 the local observable may involve a fixed finite normal thickness; it need not depend only on spins of one lattice plane. For k=3 it is translated through the full original bulk. Translation invariance gives the common mean in both cases. A constant F, including empty K, has identically zero centered fields and is covered separately whenever a support diameter is used.

Define the distributions and their Schwartz tests by
\[
 Y_{a,k}=c a^{k-\Delta}\sum_{z\in\mathbb Z^k}\overline F_{z,k}\delta_{az},
 \qquad
 Y_{a,k}(h)=c a^{k-\Delta}\sum_z h(az)\overline F_{z,k},
 \quad h\in\mathcal S(\mathbb R^k;\mathbb R).
 \tag{LES4}
\]
Every fixed-a test sum is absolutely convergent, uniformly over spin configurations. These are the original plane and bulk spin normalizations applied to a centered local even observable, with no variance renormalization.

**Theorem LES.** Under LES1–2, for k=2,3 and finite constants depending on the fixed F and the displayed envelope,
\[
 C_{F,k}(y):=\operatorname{Cov}_\mu(F_{0,k},F_{y,k}),\qquad
 |C_{F,k}(y)|\le C_F^*(1+|y|_2)^{-4\Delta},\qquad
 A_{F,2}:=\sum_{y\in\mathbb Z^2}|C_{F,2}(y)|<\infty.
 \tag{LES5}
\]
Define, for \(0<a\le1\),
\[
 \mathfrak r_k(a)=
 \begin{cases}
 a^{k-2\Delta},&4\Delta>k,\\
 a^{2\Delta}\log(e/a),&4\Delta=k,\\
 a^{2\Delta},&4\Delta<k.
 \end{cases}
\]
For every real Schwartz h,
\[
 \mu|Y_{a,k}(h)|^2\le C_{F,h,k}\mathfrak r_k(a).
 \quad\text{For }k=2:\quad
 \mu|Y_{a,2}(h)|^2
 \le c^2 A_{F,2}a^{4-2\Delta}\sum_z|h(az)|^2.
 \tag{LES6}
\]
Thus the plane rate is \(a^{2-2\Delta}\). The bulk rates are \(a^{2\Delta}\) for \(\Delta<3/4\), \(a^{3/2}\log(e/a)\) for \(\Delta=3/4\), and \(a^{3-2\Delta}\) for \(\Delta>3/4\). All tend to zero. These are upper rates, not asymptotic equivalences or claims about the sharp energy exponent.

Let \(\rho_k(u)=(1+|u|_2^2)^{-2}\). For every fixed \(s>k/2\), the full field has a measurable weighted Hilbert realization with
\[
 \mu\|\rho_kY_{a,k}\|_{H^{-s}(\mathbb R^k)}^2
 \le C_{F,k,s}\mathfrak r_k(a)\longrightarrow0.
 \tag{LES7}
\]
Consequently both fields converge to zero in probability in their respective **strong** tempered-distribution topologies along all positive real meshes. Scalar tests also satisfy
\[
 \begin{array}{ll}
 \|Y_{a,k}(h)\|_{L^p(\mu)}\le C\mathfrak r_k(a)^{1/2},&1\le p\le2,\\
 \mu|Y_{a,k}(h)|^p\le C a^{-\Delta(p-2)}\mathfrak r_k(a),&2\le p<\infty.
 \end{array}
 \tag{LES8}
\]
The proved Lp convergence windows and their endpoints are stated explicitly in §6; they do not include all finite p. No independent bulk covariance-summability premise is used when \(4\Delta\le3\).

## 2. Finite currents: normalization and the switching identity

All graphical arguments are first made in a finite connected free NN box V at a positive finite inverse temperature \(\beta\), eventually \(\beta=\beta_c\). Its internal edges have exponent coupling \(J_e=\beta\). There are no boundary ghosts, external fields or source tilts. For a current \(n\in\mathbb N^{E(V)}\), set
\[
 w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 \partial n=\{x:\textstyle\sum_{e\ni x}n_e\text{ is odd}\},\qquad
 Z_A=\sum_{\partial n=A}w(n).
 \tag{LES9}
\]
Expansion of each edge exponential and summation of every free spin gives the exact formulas
\[
 Z_{\mathrm{spin}}=2^{|V|}Z_\varnothing,\qquad
 G_A:=\mu_V(\sigma_A)=Z_A/Z_\varnothing,
 \qquad \sigma_A=\prod_{x\in A}\sigma_x.
 \tag{LES10}
\]
For every even A, \(Z_A>0\): pair its sites and choose paths in the connected positive-edge graph; their edge multiplicities supply a current with boundary A. Also \(0\le G_A\le1\), the upper bound following from the spin representation, and \(G_\varnothing=1\). All probability denominators below are therefore positive. We do not introduce normalized source laws at a zero source partition function on an arbitrary disconnected graph.

For a total current N, let \(\mathcal F_T(N)\) mean that some subcurrent \(m\le N\) has boundary T. Equivalently, every component of the positive-edge graph of N meets T in an even number of vertices. Necessity follows by summing degrees in a component. For sufficiency, pair the T vertices within each component, join them by paths and retain edges of odd path multiplicity. This 0–1 subcurrent is bounded by N and has boundary T. In particular \(\mathcal F_{\{i,j\}}=\{i\leftrightarrow j\}\) for distinct i,j.

Here is the finite switching proof used twice below. Give the \(N_e\) copies of each total edge distinct labels. For a fixed total N, a red subset of these copies encodes a split \(n_1+n_2=N\). The sum of \(w(n_1)w(n_2)\) over splits with a prescribed red boundary equals \(w(N)\) times the number of such subsets: the binomial factors choose the red copies. Boundary is a linear map over \(\mathbb F_2\). Any nonempty prescribed-boundary fiber is a translate, by symmetric difference with one fixed solution, of its zero-boundary fiber. All nonempty fibers have the same size.

When \(\partial N=A\triangle B\), the red boundary \(A\triangle B\) is always feasible by taking all copies. Red boundary A is feasible exactly when B is feasible, by complementing the subset. Hence for every bounded function H of the total current,
\[
 \sum_{\partial n_1=A,\,\partial n_2=B}
 H(n_1+n_2)w(n_1)w(n_2)
 =\sum_{\partial n_1=A\triangle B,\,\partial n_2=\varnothing}
 H(n_1+n_2)w(n_1)w(n_2)
 \mathbf1_{\mathcal F_B(n_1+n_2)}.
 \tag{LES11}
\]
The sums converge absolutely; for nonnegative H the same argument uses Tonelli. This is the classical switching lemma with precisely the physical free normalization in LES10, not a new identity.

Write \(\mathbf P^T(n)=w(n)\mathbf1_{\{\partial n=T\}}/Z_T\) and \(\mathbf P^{T,\varnothing}=\mathbf P^T\otimes\mathbf P^\varnothing\). Taking \(H=1\) in LES11 yields
\[
 G_A G_B=G_{A\triangle B}
 \mathbf P^{A\triangle B,\varnothing}(\mathcal F_B).
 \tag{LES12}
\]
No factor of two or extra empty-current partition function remains.

## 3. Two cross correlations for separated even monomials

Let A,B be disjoint nonempty even subsets of the finite box, and set \(S=A\cup B\). A total current with boundary S has even S parity in every component. On such a current \(\mathcal F_A=\mathcal F_B\), so LES12 gives
\[
 \operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 =G_S\mathbf P^{S,\varnothing}(\mathcal F_A^c)\ge0.
 \tag{LES13}
\]
If \(\mathcal F_A\) fails, a component contains an odd number of A vertices. Its even S parity forces an odd number of B vertices as well. It therefore contains some i in A and j in B. Union bound and LES12, now splitting S into \(\{i,j\}\) and \(S\setminus\{i,j\}\), imply
\[
 \operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 \le\sum_{i\in A,j\in B}G_S\mathbf P^{S,\varnothing}(i\leftrightarrow j)
 =\sum_{i\in A,j\in B}G_{\{i,j\}}G_{S\setminus\{i,j\}}.
 \tag{LES14}
\]
For each term put \(C=A\setminus\{i\}\), \(D=B\setminus\{j\}\), \(T=C\cup D\). The two groups C,D are disjoint nonempty odd sets. In every current with boundary T, some component has odd C parity, because the sum of all C parities is odd. Its T parity is even, so its D parity is also odd. Thus a cross connection exists; adding an independent empty current preserves that fact. Another union bound and switching give
\[
 G_T
 \le\sum_{k\in C,\ell\in D}G_T\mathbf P^{T,\varnothing}(k\leftrightarrow\ell)
 =\sum_{k\in C,\ell\in D}G_{\{k,\ell\}}G_{T\setminus\{k,\ell\}}
 \le\sum_{k\in C,\ell\in D}G_{\{k,\ell\}}.
 \tag{LES15}
\]
The residual set can be empty, in which case its moment is exactly one. Distinctness is preserved at both steps; no repeated-source convention is hidden in a connection event.

Combining the two estimates proves the useful finite bound
\[
 \boxed{\quad
 0\le\operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 \le\sum_{\substack{i\in A,j\in B\\k\in A\setminus\{i\},\ell\in B\setminus\{j\}}}
 G_{\{i,j\}}G_{\{k,\ell\}}
 \le\left(\sum_{i\in A,j\in B}G_{\{i,j\}}\right)^2.
 \quad}
 \tag{LES16}
\]
We do not claim the optimal constant, even for two-site A and B; the usual pair Lebowitz inequality is sharper there.

Keep A and B fixed, set \(\beta=\beta_c\), and increase the free boxes. All quantities in LES16 are expectations of finitely many original spins. Their limits are the corresponding moments of the prescribed canonical free state. Hence LES16 passes directly to that state. No infinite current measure, infinite FK coloring, limit of a connection event or simultaneous growth of source supports is invoked.

## 4. Fixed even Walsh expansions, contacts and the two geometries

Every real local F has the exact finite expansion
\[
 F=\sum_{A\subset K}\widehat F_A\sigma_A,\qquad
 \widehat F_A=2^{-|K|}\sum_{\eta\in\{-1,1\}^K}
 F(\eta)\prod_{x\in A}\eta_x.
 \tag{LES17}
\]
Changing \(\eta\) to \(-\eta\) shows that its odd coefficients vanish when F is globally even. The empty coefficient makes no contribution to a centered covariance. Repeated physical labels in any initial polynomial are first reduced using \(\sigma_x^2=1\); LES17 uses genuine subsets, not lists with multiplicity.

For either k and sufficiently large \(|y|_2\), the fixed sets K and \(K+\iota_ky\) are disjoint, and every cross distance is at least \(|y|_2/2\). Apply the infinite-state version of LES16 to each pair of nonempty even Walsh subsets. LES2 bounds every cross two-point function by \(C'(1+|y|_2)^{-2\Delta}\). Taking absolute values of the finitely many signed Walsh coefficients gives
\[
 |C_{F,k}(y)|\le (C')^2
 \left(\sum_{\substack{A\subset K\\A\ne\varnothing,\ |A|\ \mathrm{even}}}
 |\widehat F_A|\,|A|^2\right)^2
 (1+|y|_2)^{-4\Delta}
 \quad\text{for all sufficiently large }|y|_2.
 \tag{LES18}
\]
The remaining y form a finite set in each geometry. For them the bound \(|C_{F,k}(y)|\le4\|F\|_\infty^2\) enlarges the constant to obtain LES5 everywhere. This handles contacts, equal or overlapping Walsh supports, and y=0 without extending the separated-source event formula to degenerate sources. Covariances of the signed F combination are not asserted nonnegative.

The number of plane lattice sites in a unit-width radial shell is at most a constant times its radius plus one. Thus
\[
 \sum_{y\in\mathbb Z^2}(1+|y|_2)^{-4\Delta}
 \le C\sum_{n\ge0}(1+n)^{1-4\Delta}<\infty,
 \tag{LES19}
\]
because \(4\Delta>2\). This proves the absolute plane sum. In dimension three, the same argument proves absolute summability only when \(4\Delta>3\); no such conclusion is used or asserted for \(4\Delta\le3\). At \(\Delta=1/2\) even the displayed plane summability argument would fail. The bulk field estimate below instead retains its actual finite-distance and long-distance costs.

## 5. Signed Schwartz sums and the exact mean-square costs

We use a uniform elementary sampling bound. For \(0<a\le1\), partition \(\mathbb R^k\) into cubes \(Q_{a,z}=az+[-a/2,a/2)^k\). For u in such a cube, \(|u-az|_2\le\sqrt k/2\), so \(1+|u|_2\) and \(1+|az|_2\) are comparable by a constant independent of a,z. Integrating on each cube gives, for every \(m>k\),
\[
 a^k\sum_z(1+|az|_2)^{-m}
 \le C_{m,k}\int_{\mathbb R^k}(1+|u|_2)^{-m}\,du<\infty.
 \tag{LES20}
\]
In particular, for fixed Schwartz h and for k=2,3,
\[
 \sum_z|h(az)|\le C_h a^{-k},\qquad
 \sum_z|h(az)|^2\le C_h a^{-k},\qquad
 \sum_z\rho_k(az)+\sum_z\rho_k(az)^2\le C_k a^{-k}.
 \tag{LES21}
\]
The weight rho_k decays with power four, which is strictly greater than both allowed dimensions; its square is also integrable. The h constants are bounded by finitely many Schwartz seminorms. These statements cover all real meshes, not just reciprocal integers.

For any complex sequence \(b\in\ell^1(\mathbb Z^k)\), boundedness of \(\overline F\) permits uniform truncation of its spin sum. Its covariance double series is absolutely convergent, since the covariance is bounded and \(\|b\|_1<\infty\). Let \(R\ge1\) and \(S_k(R)=\sum_{|u|_2\le R}(1+|u|_2)^{-4\Delta}\). Cauchy–Schwarz for each near translated coefficient sequence, and the complete l¹ double sum for the far pairs, give
\[
 \begin{split}
 \mu\left|\sum_z b_z\overline F_{z,k}\right|^2
 &\le\sum_u|C_{F,k}(u)|\sum_z|b_z|\,|b_{z+u}|\\
 &\le C_F^*\left[S_k(R)\|b\|_2^2+R^{-4\Delta}\|b\|_1^2\right].
 \end{split}
 \tag{LES22}
\]
The exact covariance identity before taking absolute values follows from finite sums and uniform truncation; \(\mu\overline F_{z,k}=0\). The far-pair double sum is at most \((\sum_z|b_z|)^2\), without a support-size assumption. This proves a bound on the actual centered covariance form, not a matrix order inferred from an entrywise comparison.

A lattice unit-shell count gives at most \(C_k(1+n)^{k-1}\) sites in the nth shell. Summing its product with \((1+n)^{-4\Delta}\), or comparing the corresponding powers with an integral, proves
\[
 S_k(R)\le C_{k,\Delta}
 \begin{cases}
 1,&4\Delta>k,\\
 \log(eR),&4\Delta=k,\\
 R^{k-4\Delta},&4\Delta<k.
 \end{cases}
\]
Use LES22 with \(b_z=h(az)\), \(R=a^{-1}\), and the prefactor \(c^2a^{2k-2\Delta}\). LES21 bounds the near contribution by \(C a^{k-2\Delta}S_k(a^{-1})\) and the far contribution by \(C a^{2\Delta}\). In each of the three cases their sum is at most \(C\mathfrak r_k(a)\), proving LES6, including its logarithmic endpoint. No assumption of three-dimensional summability has been inserted in the two cases where the upper comparison kernel is nonsummable.

For the plane there is additionally the sharper exact coefficient estimate obtained by using its whole absolute covariance sum directly:
\[
 \mu\left|\sum_z b_z\overline F_{z,2}\right|^2
 \le A_{F,2}\sum_z|b_z|^2.
\]
It gives the plane-specific part of LES6. Both derivations apply to signed h and, for later use, complex coefficient phases.

The same fixed-source absolute convergence and LES21 give the deterministic bound
\[
 \|Y_{a,k}(h)\|_\infty
 \le2c\|F\|_\infty a^{k-\Delta}\sum_z|h(az)|
 \le C_{F,h,k}a^{-\Delta}.
 \tag{LES23}
\]
Subtracting the exact mean is necessary. Without it the additional deterministic term is \(c a^{k-\Delta}\mu F\sum_z h(az)\), which is generally of order \(a^{-\Delta}\), rather than zero.

## 6. The finite Lp range and its endpoint

For \(1\le p\le2\), the probability-space Lyapunov inequality and LES6 imply
\[
 \mu|Y_{a,k}(h)|^p\le\bigl(\mu|Y_{a,k}(h)|^2\bigr)^{p/2}
 \le C_{F,h,k,p}\mathfrak r_k(a)^{p/2}.
 \tag{LES24}
\]
For every fixed real \(p\ge2\), the pointwise inequality \(|Y|^p\le\|Y\|_\infty^{p-2}|Y|^2\), together with LES6 and LES23, yields
\[
 \mu|Y_{a,k}(h)|^p
 \le C_{F,h,k,p}a^{-\Delta(p-2)}\mathfrak r_k(a).
 \tag{LES25}
\]
These are exactly LES8. The resulting explicit p≥2 budgets and conclusions are:

| Geometry and exponent | Upper bound for the p-th moment | Proved Lp convergence window, including 1≤p≤2 | Boundary of that window |
|---|---|---|---|
| Plane, \(1/2<\Delta<1\) | \(C a^{2-p\Delta}\) | \(p<2/\Delta\) | \(p=2/\Delta\): uniformly bounded moment only. |
| Bulk, \(1/2<\Delta<3/4\) | \(C a^{(4-p)\Delta}\) | \(p<4\) | \(p=4\): uniformly bounded moment only. |
| Bulk, \(\Delta=3/4\) | \(C a^{(4-p)\Delta}\log(e/a)\) | \(p<4\) | \(p=4\): only \(O(\log(e/a))\), not a uniform bound. |
| Bulk, \(3/4<\Delta<1\) | \(C a^{3-p\Delta}\) | \(p<3/\Delta\) | \(p=3/\Delta\): uniformly bounded moment only. |

Positive powers beat the logarithm in the third row. A bounded endpoint moment does not prove endpoint convergence or uniform integrability of those endpoint powers. A diverging upper bound is not a failure theorem. No higher-order correlation estimate or unproved Gaussian comparison has entered this interpolation. The separate HBW restriction that follows from H2 is not needed to prove any row; the rows state exactly what the envelope argument proves at the originally allowed exponents.

## 7. Weighted Hilbert realization and the strong distribution topology

Use the Fourier convention \(\widehat{\delta_u}(\xi)=e^{-i\xi\cdot u}\) and
\[
 \|T\|_{H^{-s}}^2=(2\pi)^{-k}
 \int_{\mathbb R^k}(1+|\xi|_2^2)^{-s}|\widehat T(\xi)|^2\,d\xi,
 \qquad s>k/2.
 \tag{LES26}
\]
The norm of any \(\delta_u\) is the same finite constant \(d_{k,s}\), since the displayed weight is integrable exactly in the stated range. At each fixed a,
\[
 \rho_kY_{a,k}=c a^{k-\Delta}\sum_z\rho_k(az)\overline F_{z,k}\delta_{az}
 \tag{LES27}
\]
is a finite signed measure with absolutely summable coefficients. Its finite partial sums are measurable H^{-s} random elements, because their random coefficients are cylinder functions of the original spin configuration. The tail H^{-s} norm is at most \(2c d_{k,s}\|F\|_\infty a^{k-\Delta}\sum_{z\text{ in tail}}\rho_k(az)\), which tends to zero deterministically for fixed a by LES20–21. Consequently the limit is a measurable random element of the separable Hilbert space H^{-s}, with the same distributional action as LES4 after multiplication by rho_k. This proves measurability before taking a mesh limit.

Its Fourier series converges absolutely and is jointly measurable in the spin configuration and frequency, as a limit of measurable finite sums. Apply LES22 with \(b_z=\rho_k(az)e^{-i\xi\cdot az}\), whose l¹ and l² norms satisfy LES21 independently of xi. Taking \(R=a^{-1}\) and repeating the same near/far costs gives, uniformly in every real frequency,
\[
 \mu|\widehat{\rho_kY_{a,k}}(\xi)|^2
 \le C_{F,k}\left[a^{k-2\Delta}S_k(a^{-1})+a^{2\Delta}\right]
 \le C_{F,k}\mathfrak r_k(a).
 \tag{LES28}
\]
The covariance can have either sign; the absolute values in LES22 pay the discarded phases. Nonnegative Tonelli in LES26 and the integrable frequency weight prove LES7, including the bulk critical logarithm. No three-dimensional l¹ covariance bound or compactness theorem is needed to obtain this explicit Hilbert mean-square estimate.

For completeness, multiplication by \(\rho_k^{-1}=(1+|u|_2^2)^2\) defines a continuous map from H^{-s} to strong \(\mathcal S'(\mathbb R^k)\). Indeed, for every bounded set \(\mathcal B\subset\mathcal S\),
\[
 \sup_{h\in\mathcal B}|(\rho_k^{-1}T)(h)|
 \le\|T\|_{H^{-s}}
 \sup_{h\in\mathcal B}\|\rho_k^{-1}h\|_{H^s}<\infty.
 \tag{LES29}
\]
The second factor is finite: polynomial multiplication is continuous on Schwartz space, and finitely many sufficiently high Schwartz seminorms bound H^s, for example by first bounding an integer Sobolev norm of order greater than s. These are precisely the bounded-set seminorms of the strong dual topology. Applying this continuous map to LES27 recovers \(Y_{a,k}\). Moreover
\[
 \mu\{\|\rho_kY_{a,k}\|_{H^{-s}}>\varepsilon\}
 \le C_{F,k,s}\varepsilon^{-2}\mathfrak r_k(a)\longrightarrow0.
 \tag{LES30}
\]
By continuity, for every strong neighborhood O of zero there exists a Hilbert radius \(\delta>0\) such that \(\rho_k^{-1}\{T:\|T\|_{H^{-s}}<\delta\}\subset O\). Thus LES30 proves the claimed strong-distribution convergence in probability in each geometry. The underlying probability law is the same original mu at every mesh. No almost-sure all-mesh conclusion or interchange of a mesh limit with a graphical infinite-volume limit is asserted.

## 8. Sources, contribution and the original remaining gap

The H2-to-envelope input is the already existing [BS manuscript](boundary-screening.md), BS1/H2 through BS16, blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, together with its existing complete [review](review-boundary-screening.md), blob **ab372cbba364da1d1064ab5fc91ca874175e9196**. The actual necessary BS proof was read, including the displacement measure, MMS moves, off-axis/zero-coordinate passage, full-mesh quantifiers and unit-sphere argument. LES does not rename that input or derive it merely from a report. The source handoff records the exact local and plugin reading ranges; this attribution is not a new whole-source review vote.

The primary switching reference is Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §§3.1–3.2](https://arxiv.org/html/1912.07973v4#S3.SS1), particularly Definition 3.2, Lemma 3.3 and equations (3.4)–(3.9). The actual source reading for LES covered the necessary web-text lines 286–335. Its finite identity is independently proved in §2 above. No four-dimensional triviality conclusion or infinite-current extension is imported. The earlier route check also read the finite FK expansion in Friedli–Velenik's [author Ising chapter](https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf), extracted lines 6770–6967, and [FSC §5](folded-sector-completion.md). The FV passage is a wired-boundary expansion; it was not described as an infinite free coloring proof. The final LES proof uses only finite currents and does not require this alternate FK route.

The bounded own-source overlap check retains substantial old results. [LPR](local-plane-response.md), blob **12a4cd3bc347641522f3063609d87b4e2466a55e**, already proves plane-edge likelihood costs, true finite weakening and standardized-response invisibility. [TSc](thermal-score.md), blob **996583be3ed60e859e04ef3fff855c8f1757d750**, already contains all-label pair bounds, composite score control and weighted-field transfer. [SR](surface-resolvent-window.md), blob **234cbc45f0e755bf0035b304e54778849f8b6a5d**, already uses square summability of the plane propagator. None of these pair, cost or transfer mechanisms is claimed new. The narrow assembly here is the arbitrary fixed even Walsh covariance estimate, its absolute plane summability and bulk near/far budget, and the resulting original-law centered even fields at the two spin scales. Both the classical switching method and the resulting covariance-bound method are credited without any repository-wide or historical priority claim.

Root proposed the two-cross-correlation route, the finite Lp interpolation and the subsequent two-geometry near/far strengthening; audit_response independently checked them, supplied the second current-only switching step, and wrote the spin-only volume passage, Walsh/contact proof and weighted Hilbert realization in both geometries. Both are contributors. No old review, author reception or neighboring manuscript is an independent vote on this new object. In particular the separate batch 032 odd-observable manuscript is not used, read for formation, or assumed reviewed here; any future combined conclusion requires its actual independently established scope.

The result concerns fixed observables translated along a plane or through the bulk, not arbitrary growing neighborhoods, random or mesh-dependent Walsh coefficients, an energy CLT or all high moments. The constants may depend on the entire fixed local observable and on the fixed exponent; the three bulk rows are not uniform as the exponent crosses 3/4. Vanishing centered even fields at the spin normalizations give no upper bound on all microscopic plane information, no macroscopic positive response and no exclusion of a Gaussian bulk branch. H2 itself remains unproved. The original fixed-c pure-power full-real-mesh scaling limit, every Schwartz mixed moment, non-Gaussianity, complete OS/clustering properties and full Möbius/SCT covariance all remain OPEN. Only the two new LES author files are part of this formation; no mathematical program, CAS, simulation or old checker was used.
