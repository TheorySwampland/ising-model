# Microscopic bond energy is not automatically the Wick square on a Gaussian candidate

Research date: 2026-10-04. Remote baseline: `13fb0448ffbdd40e7627c33f506bc4b407d79aae`; the previous delivered sparse-bond batch has original local commit `0ad6d0b140a112a181f9357a16dd43853c3fb47d`. This note combines its proved finite dilution inequality with `thermal-curvature-kernel.md`. The first result controls all smooth positive-source statistics of bare bond energy. Under an EXPLICIT Gaussian tangent it strengthens to zero conditional mean given the whole local limiting spin field. In contrast, a same-replica mesoscopic Wick square has a nonzero source response and can be constructed at a specified shrinking resolution. These statements do not exclude the Gaussian candidate: the missing input is a nondegenerate microscopic-to-continuum energy-operator correspondence, or another positive defect mechanism.

## 1. Scales and an audited finite input

Let H_N be finite, zero-field, free nearest-neighbor Ising graphs in Z^3, large enough to contain every fixed compact region used below. They may be much larger than the observation window. Let f>=0 be fixed, smooth and compactly supported, and set

\[
 a_N=(N^3\chi_N)^{-1/2},\quad w_{N,i}=a_N f(i/N),\quad
 M_N=\sum_iw_{N,i}\sigma_i,\quad V_N=E M_N^2,\quad
 D_N^{(4)}=3V_N^2-E M_N^4,\quad \delta_N=D_N^{(4)}/(2V_N^2).
                                                               \tag{1}
\]

Assume 0<v_-<=V_N<=v_+ and f>=m_0>0 on a buffer around an open bounded region O. All energy tests and the mollifications considered below are supported inside that buffer. Chi_N is a positive normalization, held FIXED when differentiating couplings at a given N.

Choose actual bonds E_N in this region with endpoint set D_N (D_N is a vertex set, distinct from D_N^(4)). Their maximum degree is at most Delta_*, and their couplings are all at least a fixed positive a_0. Assume

\[
 |D_N|\le C_D N^3,\quad
 u_{N,i}:={1\over\chi_N}\sum_jG_N(i,j)f(j/N)\in[u_-,u_+],\quad
 B_N:=\|(G_N(i,j)^2)_{i,j\in D_N}\|\le C_B m_N,\quad
 m_N={\chi_N^2\over N^3},\qquad B_N\longrightarrow\infty.     \tag{2}
\]

These hypotheses are supplied by the earlier selected-scale/source results under their stated strict-growth and covariance assumptions, not proved here for every critical scale. Notice the EXACT relation

\[
 F_{N,i}:=E[M_N\sigma_i]=\sqrt{\chi_N/N^3}\,u_{N,i},\qquad
 A_N=\sum_{i\in D_N}F_{N,i}^4\le C_Du_+^4m_N.                \tag{3}
\]

The previous finite sparse-bond theorem, for constant weakening amplitude a_0 on E_N, states

\[
 D_N^{(4)}\ge D_{site,N}+2p\mathcal A_N
                    -16p^2 k_N^2 B_N A_N\quad(0\le p\le1),
\]
\[
 \mathcal A_N=\sum_{e=ij\in E_N}a_0\max(F_{N,i}^2,F_{N,j}^2)Q_{N,e},
 \quad Q_{N,e}=\operatorname{Cov}(M_N^2,\sigma_i\sigma_j),
 \quad k_N=\max_i\sum_{e\ni i}a_0\le\Delta_*a_0.             \tag{4}
\]

Here D_site,N=2 sum_i w_(N,i)^2 F_(N,i)^2>=0. This is the localized extension in `sparse-bond-response.md` of the dilution argument of Liu--Panis--Slade, Appendix B, with the explicitly identified CJN Ursell-monotonicity input. The old delivered checker was rerun from its archived bytes in this batch. Its output FILE, rather than its stdout (which prints one extra newline), reproduces the archived report byte for byte. The analytic inequality, not the finite test count, is the dependency.

Since Acal_N<=2k_N A_N and B_N->infinity, eventually its quadratic optimizer is in [0,1]. Thus

\[
 \mathcal A_N\le4k_N\sqrt{B_NA_N(D_N^{(4)}-D_{site,N})}.
\]

Using the lower potential bound in (2),

\[
 \boxed{{1\over\chi_N}\sum_{e\in E_N}Q_{N,e}
       \le C_0\sqrt{D_N^{(4)}},\qquad
 C_0=4\Delta_*{u_+^2\over u_-^2}\sqrt{C_BC_D}.}               \tag{5}
\]

The sharper square root with the site subtraction is also valid. Equation (5) is an implication from the finite theorem plus (2), with no Gaussian assumption. It needs no new positive LOWER bound on the efficiency gamma from the sparse-bond note.

## 2. A full scalar score bound, and local energy tightness

For deterministic real bond coefficients b_(N,e), define the centered, bare energy statistic at the overlap normalization

\[
 \mathcal E_N(b)={1\over\chi_N}\sum_{e=ij\in E_N}
                  b_{N,e}[\sigma_i\sigma_j-G_N(i,j)].        \tag{6}
\]

There is no growing multiplicative energy-renormalization factor in (6). It is not a Wick square by definition.

For every nonnegative source h_(N,i)<=c w_(N,i), every real or complex C^2 phi, and bounded coefficients b, Theorem 1 of the companion gives

\[
 \boxed{|E[\mathcal E_N(b)\phi(M_h)]|
       \le {C_0\over2}c^2\|b\|_\infty\|\phi''\|_\infty
                                           \sqrt{D_N^{(4)}}.} \tag{7}
\]

For phi(x)=exp(itx), the bound is C_0 c^2 ||b||_infinity t^2 sqrt(D_N^(4))/2 for EVERY fixed real t. Thus small quadratic energy response cannot hide an order-one response in some other fixed smooth scalar function of a positive source. This does not estimate arbitrary microscopic sigma-fields or source-dependent tests with an exploding derivative bound.

Independently, (11) of the companion yields

\[
 \boxed{\operatorname{Var}\mathcal E_N(b)
       \le2\Delta_*^2 C_D C_B\|b\|_\infty^2.}               \tag{8}
\]

These bounds permit any deterministic bounded signs in b. The source h in (7), in contrast, is nonnegative. That restriction is not silently removed before the limiting argument below.

For a single lattice direction nu, (6) with b_(i,i+nu)=the cell average of g is the distributional pairing of

\[
 \mathcal E_{N,\nu}(x)={N^3\over\chi_N}
          [\sigma_i\sigma_{i+\nu}-G_N(i,i+\nu)]
       \quad(x\text{ in cell }i),                           \tag{9}
\]

with a fixed smooth local cutoff when needed. Assume additionally the selected covariance envelope

\[
 h_N(x,y):={N^3\over\chi_N}G_N(i,j)
       \le K|x-y|^{a-3},\qquad3/2<a<2,                      \tag{10}
\]

including diagonal cells, on each needed compact enlargement. If the bonds in direction nu have tanh K>=t_0>0, GKS gives G_(i+nu,j)<=G_(i,j)/t_0, and then G_(i+nu,j+nu)<=G_(i,j)/t_0^2. Consequently

\[
 0\le\operatorname{Cov}(\sigma_i\sigma_{i+\nu},\sigma_j\sigma_{j+\nu})
                         \le2t_0^{-2}G_N(i,j)^2.            \tag{11}
\]

Thus the covariance kernel of (9) is bounded by 2t_0^(-2) h_N^2. First take 3-a<s<3/2. The positive local Bessel-kernel estimate gives uniformly bounded squared H^(-s) norms: near the diagonal the radial integral is int_0^1 r^(2a+2s-7)dr. Larger Sobolev exponents follow by continuous embedding. Choose 3-a<s'<min(s,3/2) and use compact embedding from H^(-s') to H^(-s) on a fixed torus containing the cutoff. This proves local energy tightness in H^(-s). Periodicity here is a norm convention, NOT an Ising boundary condition. No limit law or nonzero limiting energy variance is asserted.

## 3. Conditional mean zero given an assumed Gaussian spin tangent

Now suppose D_N^(4)->0 and the local spin fields, jointly with M_N, converge to a centered Gaussian field Phi with covariance C and all smooth mixed moments, as in the earlier Gaussian candidate. Assume the scale hypotheses (2). Take any joint subsequential limit of Phi_N and finitely many energy tests (6), and write E(b) for one of the limiting energy variables. It is square integrable by (8) and lower semicontinuity.

**Theorem 2.** For every such limit,

\[
 \boxed{E[E(b)\mid\sigma(\Phi|_O,\Phi(f))]=0.}              \tag{12}
\]

This is zero conditional MEAN, not independence of energy and spin. There is no assumed energy-operator identification in its proof.

**Proof.** For every fixed nonnegative smooth h<=c f, use (7) with phi=exp(itx). Joint convergence and the uniform second moment (8) permit passage in E_N(b) times this bounded function, giving E[E(b)exp(it Phi(h))]=0. Cell-average and lattice-point source conventions have the same fixed-test limit; alternatively take all h coefficients directly on the lattice.

For arbitrary real smooth h_1,...,h_p supported in O, each |h_j| is bounded by some c_j f. Set X_0=Phi(f), X_j=Phi(h_j). The function

\[
 F(z_0,\ldots,z_p)=E[E(b)\exp(i\sum_j z_j X_j)]              \tag{13}
\]

is entire on C^(p+1): by Cauchy--Schwarz, the Gaussian exponential moments dominate it and its derivatives uniformly on complex compact sets. It vanishes on the nonempty real open cone t_0>sum_j c_j |t_j|, because t_0 f+sum_j t_j h_j is nonnegative and bounded by a finite multiple of f. Real-analytic uniqueness therefore makes (13) zero everywhere on R^(p+1), and Fourier uniqueness gives E[E(b)|X_0,...,X_p]=0. A countable determining collection of local smooth tests and martingale convergence proves (12). QED.

The analyticity step is essential; no finite signed-source convex order is claimed. It uses only Gaussian exponential moments of the LIMIT, so it supplies no quantitative finite rate for arbitrary nonpositive combinations. Likewise (12) does not imply independence. For example, Z Phi(h) with an independent fair sign Z has zero conditional mean given Phi, but its conditional second moment is Phi(h)^2 and it is not independent of Phi.

## 4. An explicit mesoscopic same-replica Wick-square construction

Assume (10), local uniform separated covariance convergence, and the stated Gaussian spin tangent. On a compact enlargement, they imply h_N->C in L2 because 2(3-a)<3; the near-diagonal integral is O(r^(2a-3)). Retain all diagonal cells.

Let rho be a fixed nonnegative smooth compactly supported unit mollifier, and let g be smooth and compactly supported strictly within O. Define the centered SAME-replica square

\[
 \mathcal W_{N,\varepsilon}(g)=\int g(x)
  [ (\Phi_N*\rho_\varepsilon)(x)^2
                    -E(\Phi_N*\rho_\varepsilon)(x)^2]dx.    \tag{14}
\]

Use the step spin field Phi_N=N^(3/2) chi_N^(-1/2) sigma_i on cell i and a fixed cutoff equal to one around all tests. For a local field this avoids multiplying an unknown limiting distribution by a sharp indicator.

Its quadratic spin coefficients are A_(ij)^epsilon=a_N^2 int g(x) r_(i,epsilon)(x) r_(j,epsilon)(x)dx, where r_(i,epsilon)=N^3 int_(cell_i) rho_epsilon(x-y)dy. Since int r_(i,epsilon)=1, sup r_(i,epsilon)<=C epsilon^(-3), and f>=m_0 on the contributing cells,

\[
 |A_{ij}^{\varepsilon}|\le C_g\varepsilon^{-3}w_{N,i}w_{N,j}.
                                                               \tag{15}
\]

This bound also holds below the mesh and retains repeated indices. It is important to integrate the TWO mollifiers first; bounding each separately would lose an unnecessary epsilon^(-3).

For any two such quadratic kernels A,B, their covariance is a Gaussian Wick pairing using the ACTUAL G_N, plus sum_(ijkl) A_ij B_kl u_(4,N)(i,j,k,l). Since -u_4>=0 and its full contraction with w_N^tensor4 is D_N^(4), the latter term has absolute value at most

\[
 C_{g,h}\varepsilon^{-3}\eta^{-3}D_N^{(4)}.                \tag{16}
\]

In particular the mean-square difference between (14) at epsilon and eta is bounded by its Gaussian covariance counterpart plus C_g D_N^(4)(epsilon^(-3)+eta^(-3))^2. This is an absolute connected-error estimate, not an assumption that every microscopic four-point function is Gaussian.

**Theorem 3.** For ANY deterministic epsilon_N->0 such that

\[
 \boxed{D_N^{(4)}\varepsilon_N^{-6}\longrightarrow0,}        \tag{17}
\]

one has, jointly with the spin field and any tight local-energy subsequence,

\[
 \boxed{\mathcal W_{N,\varepsilon_N}(g)
        \Longrightarrow :\!\Phi^2\!:(g),}                  \tag{18}
\]

with convergence of second moments. For example, epsilon_N=(D_N^(4))^(1/12), eventually capped by a fixed buffer radius, obeys (17). No rate of convergence of h_N to C is needed for this choice.

**Proof.** First fix eta>0. Then W_(N,eta) converges by the assumed Gaussian field law, smoothing, and finite pairing moment bounds. To compare epsilon_N with eta, use (16). Its connected error vanishes by (17). The Gaussian mean-square difference is twice the integral of g(x)g(y) times

\[
 h_{N,\varepsilon_N,\varepsilon_N}(x,y)^2
 -2h_{N,\varepsilon_N,\eta}(x,y)^2+h_{N,\eta,\eta}(x,y)^2,
\]

where the indices indicate convolution in the two coordinates. Convolution is L2-contracting on a fixed compact enlargement. Thus h_N->C in L2 controls these expressions uniformly in epsilon_N; letting epsilon_N->0 identifies the limit with the usual Gaussian comparison between the unsmoothed Wick square and its eta approximation. That comparison tends to zero as eta->0 because C is locally L2. The approximation theorem proves (18), its joint version, and convergence of second moments. No product-continuity claim for unsmoothed distribution spaces is made. QED.

The explicit resolution (17) is one sufficient condition, not an optimal exponent. The microscopic on-site square is exactly constant; (18) occurs at a substantially different resolution. There is no contradiction in their differing limits.

## 5. A nonzero form factor and the required renormalization gap

For C(x-y)=c/|x-y|, the Wick square above is locally well defined in dimension three and

\[
 \operatorname{Var}(:\!\Phi^2\!:(g))
       =2\iint g(x)C(x-y)^2g(y)dxdy,\qquad
 \operatorname{Cov}(\Phi(f)^2,:\!\Phi^2\!:(g))
       =2\int g(x)u_f(x)^2dx,\quad u_f=C*f.                  \tag{19}
\]

For nonzero g>=0 in O both expressions are positive. These are Wick calculations for the ASSUMED Gaussian limit, not additional Ising inputs.

There is also a finite lattice version of the second identity. From (15) and the fourth-Ursell sign,

\[
 \boxed{0\le 2\int g\,u_{N,\varepsilon}^2
    -\operatorname{Cov}(M_N^2,\mathcal W_{N,\varepsilon}(g))
       \le C_g\varepsilon^{-3}D_N^{(4)}\quad(g\ge0),}        \tag{20}
\]

where u_(N,epsilon)=E[M_N(Phi_N*rho_epsilon)]. Under the uniform potential convergence already assumed in the occupation theorem, this tends to u_f uniformly at any vanishing epsilon. In particular (17) guarantees the nonzero form-factor limit in (19).

The contrast with bare bond energy is now exact. Equation (12) makes its limiting variable orthogonal to every square-integrable local functional of Phi, in particular to the Wick square. Hence

\[
 \boxed{E|E_\nu(g)-:\!\Phi^2\!:(g)|^2
       =E|E_\nu(g)|^2+\operatorname{Var}(:\!\Phi^2\!:(g))
       \ge\operatorname{Var}(:\!\Phi^2\!:(g))>0.}            \tag{21}
\]

A similar finite lower bound needs no analytic continuation: subtract (7) with phi=x^2 from (20) and use Var(M_N^2)<=2V_N^2 in Cauchy--Schwarz. For any real z,

\[
 \|\mathcal W_{N,\varepsilon}(g)-z\mathcal E_N(b)\|_2
 \ge { [2\int g u_{N,\varepsilon}^2-C_g\varepsilon^{-3}D_N^{(4)}
                  -|z|C_0\|b\|_\infty\sqrt{D_N^{(4)}}]_+
          \over \sqrt2 V_N}.                              \tag{22}
\]

All observables in (22) are centered. This does not use or assert an absorbing boundary condition.

Finally, suppose a multiplicative renormalization z_N of a bare energy statistic is claimed to recover a nonzero Wick-square source form factor, i.e. Cov(M_N^2,z_N E_N(b)) tends to a nonzero constant with uniformly bounded b. Then (5) forces

\[
 \boxed{|z_N|\ge c (D_N^{(4)})^{-1/2}
                    \ge c'\delta_N^{-1/2}}                \tag{23}
\]

eventually. The last constant uses V_N<=v_+. This is a necessary condition for that asserted form-factor convergence, not proof that such a renormalization exists. The same conclusion applies to the total absolute coefficient size of a fixed finite family of bond directions. Centering constants cannot repair the form factor.

## 6. Interpretation and the remaining research problem

The sparse-bond lower bound previously isolated a response efficiency gamma_N. A Gaussian spin tangent does NOT imply that a fixed microscopic bond observable has the canonical Wick-square normalization. Equations (7), (12), (18) and (21) locate this issue precisely: under the stated small-defect and scale hypotheses the bare energy has zero conditional mean given the macroscopic Gaussian spin field, while a genuinely mesoscopic same-replica square has the nonzero Wick-square response. The latter construction does not identify a microscopic thermal perturbation with that composite field.

No contradiction has been derived. Bare energy may disappear at this normalization, or a joint energy limit may retain additional fluctuations with zero conditional mean. Even existence of the latter does not imply independence. To use this route to exclude the candidate, one needs a nondegenerate finite-normalization operator correspondence, a lower thermal-response estimate, or another mechanism preventing (23). Those are new estimates, not consequences of smooth spin convergence, marginal Gaussianity, or the local algebraic identity sigma_i^2=1.

All lattice assertions preserve free finite outer graphs, nonnegative reference sources, fixed normalization under derivatives and actual nearest-neighbor bonds. The unit's pure-power normalization, full spin-limit uniqueness, non-Gaussianity and special conformal covariance obligations remain unproved. General results here rest on the written proofs and stated inputs; the standalone exact checker verifies finite response kernels, both FK spin marginals, energy covariance bounds and Wick form factors, not a critical limit or operator-product theorem.
